(async () => {
  const $ = id => document.getElementById(id);
  const ext = !!globalThis.chrome?.storage;
  const store = {
    get: async d => (ext ? chrome.storage.local.get(d) : d),
    set: async v => ext && chrome.storage.local.set(v),
  };
  let { sites } = await store.get({ sites: [] });
  let { numbers } = await store.get({ numbers: {} });
  // The country setting is gone. Ratings made under it are redone on google.com.
  if (ext && (await store.get({ country: '' })).country) { await chrome.storage.local.remove('country'); await store.set({ levels: {} }); }
  const googleUrl = p => `https://www.google.com/search?q=${encodeURIComponent(p)}#keywordradar`;
  let report = globalThis.DEMO || null, filter = 'all', running = false;
  if (!ext && report) sites = report.sites;

  const el = (tag, parent, text, cls) => {
    const node = parent.appendChild(document.createElement(tag));
    if (text !== undefined) node.textContent = text;
    if (cls) node.className = cls;
    return node;
  };
  const link = (parent, url, text) => {
    const a = el('a', parent, text);
    if (/^https?:/.test(url)) { a.href = url; a.target = '_blank'; a.rel = 'noopener'; }
    return a;
  };
  const progress = (share, text) => {
    $('progress').hidden = share === null;
    $('progress').firstChild.style.width = `${Math.round((share || 0) * 100)}%`;
    $('progress').lastChild.textContent = text || '';
  };
  const bars = (box, rows) => {
    const top = Math.max(1, ...rows.map(r => r[1]));
    box.textContent = '';
    for (const [name, value] of rows) {
      const row = el('div', box, undefined, 'row');
      el('span', row, name);
      el('i', el('div', row)).style.width = `${(value / top) * 100}%`;
      el('b', row, value);
    }
  };

  async function analyse(job) {
    if (running) return;
    running = true;
    const started = Date.now(), seed = KW.seedOf(job.keyword);
    $('keyword').value = seed;
    $('title').textContent = `Searching for “${seed}”…`;
    try {
      const { phrases, stats } = await KW.collect(seed, share => progress(share, `Asking 7 search services… ${Math.round(share * 100)}%`));
      const add = (name, list) => {
        for (const phrase of KW.unique(list)) KW.merge(phrases, phrase, name);
        stats[name] = { kept: KW.unique(list).length, failed: 0, error: '' };
      };
      // job.queries exists only when the report was started from a ChatGPT chat.
      const fromChat = Array.isArray(job.queries);
      if (fromChat) {
        add('ChatGPT searches', job.queries);
        add('ChatGPT answer', job.topics || []);
      }
      const { market } = await store.get({ market: null });
      if (market && KW.relevant(market.query, seed)) add('Marketplace', market.titles);
      report = { keyword: seed, phrases, stats, fromChat, diag: job.diag || '', queries: job.queries || [], results: job.results || [], seconds: Math.round((Date.now() - started) / 1000) };
      await store.set({ last: report });
      render();
      autoRate();
    } catch (error) {
      $('title').textContent = `Something went wrong: ${error.message}`;
    }
    progress(null);
    running = false;
  }

  let { levels } = await store.get({ levels: {} }), { talk } = await store.get({ talk: {} }), shownTop = [];
  // A rating made on a Google page appears here straight away.
  if (ext) chrome.storage.onChanged.addListener(changes => {
    if (changes.talk) talk = changes.talk.newValue;
    if (changes.levels) levels = changes.levels.newValue;
    if (changes.talk || changes.levels) render();
  });

  const pause = ms => new Promise(r => setTimeout(r, ms));
  const SITES = ['reddit', 'quora'];
  const talkOf = () => (report ? talk[KW.topic(report.keyword)] : undefined);
  const missingTalk = () => (report ? SITES.filter(site => !talkOf()?.[site]) : []);

  // Looking up and rating start by themselves, unless Google asked for a robot check in the last day.
  async function autoRate() {
    if (!ext || ratingAll || !(missingTalk().length || shownTop.some(p => !levels[p]?.seen))) return;
    const { blockedUntil } = await store.get({ blockedUntil: 0 });
    if (Date.now() > blockedUntil) rateAll();
    else $('rateNote').textContent = `Google asked for a robot check, so automatic rating is paused until ${new Date(blockedUntil).toLocaleString()}.`;
  }

  // Opens one Google page in a background tab and waits for serp.js to save what it read.
  async function visit(query, mark, ready) {
    const tab = await chrome.tabs.create({ url: `https://www.google.com/search?q=${encodeURIComponent(query)}#${mark}`, active: false });
    for (let i = 0; i < 30 && !ready(); i++) await pause(1000);
    const now = await chrome.tabs.get(tab.id).catch(() => null);
    // A robot check is for you, not for the tool: stop and show it.
    if (now?.url?.includes('/sorry/')) { await chrome.tabs.update(tab.id, { active: true }); return 'robot'; }
    if (now) await chrome.tabs.remove(tab.id);
    return ready() ? 'read' : 'unread';
  }

  // One page at a time and slowly: first Reddit and Quora for your keyword, then each rating.
  let ratingAll = false;
  async function rateAll() {
    if (ratingAll) { ratingAll = false; return; }
    ratingAll = true;
    $('rateAll').textContent = 'Stop';
    render();
    const tried = new Set();
    let misses = 0, note = '';
    while (ratingAll) {
      const site = missingTalk().find(x => !tried.has(`${report.keyword}:${x}`));
      const p = site ? null : shownTop.find(k => !levels[k]?.seen && !tried.has(k));
      if (!site && !p) break;
      tried.add(site ? `${report.keyword}:${site}` : p);
      $('rateNote').textContent = site ? `Looking on ${site === 'quora' ? 'Quora' : 'Reddit'} for “${KW.topic(report.keyword)}”…`
        : `Rating ${shownTop.filter(k => levels[k]?.seen).length + 1} of ${shownTop.length}: ${p}`;
      const result = site ? await visit(`${KW.topic(report.keyword)} ${site}`, 'keywordradar-talk', () => talkOf()?.[site])
        : await visit(p, 'keywordradar', () => levels[p]?.seen);
      if (result === 'robot') { note = 'Google asked if you are a robot, so rating stopped. It will not start by itself again for a day.'; await store.set({ blockedUntil: Date.now() + 864e5 }); break; }
      misses = result === 'read' ? 0 : misses + 1;
      if (misses === 3) { note = 'Three pages in a row could not be read, so rating stopped. Click one “Check” to see why.'; break; }
      await pause(5000 + Math.random() * 4000);
    }
    ratingAll = false;
    $('rateAll').textContent = 'Rate all with Google';
    render();
    $('rateNote').textContent = note || `${shownTop.filter(p => levels[p]).length} of ${shownTop.length} rated.`;
  }

  function render() {
    renderSites();
    if (!report) return;
    const { stats } = report;
    // Keywords from your own number files join the list when they are about this search.
    const phrases = { ...report.phrases };
    for (const p of Object.keys(numbers)) if (!phrases[p] && KW.relevant(p, report.keyword)) phrases[p] = ['Your numbers'];
    const names = Object.keys(phrases);
    const pages = sites.filter(s => !s.rival).flatMap(s => s.pages);
    const ownTalk = SITES.flatMap(site => talkOf()?.[site] || []);
    const rivals = sites.filter(s => s.rival).map(s => [s.site, KW.compare(names, s.pages)]);
    const covering = p => rivals.filter(([, f]) => f[p].status === 'used').map(([site]) => site);
    const found = pages.length ? KW.compare(names, pages) : null;
    const clusters = KW.cluster(phrases, report.keyword);
    const count = s => (found ? names.filter(p => found[p].status === s).length : 0);
    $('results').hidden = false;
    $('keyword').value = report.keyword;
    $('title').textContent = `Keyword report: ${report.keyword}`;

    $('kpis').textContent = '';
    for (const [label, value] of [['Keywords', names.length], ['Groups', clusters.length],
      ['Found by 2+ services', names.filter(p => phrases[p].length > 1).length],
      ['Missing on your sites', found ? count('missing') : '—'], ['Seconds', report.seconds]]) {
      const box = el('div', $('kpis'), label);
      el('b', box, value);
    }

    $('coverage').textContent = '';
    if (!found) el('p', $('coverage'), 'Add your website above to see this.', 'muted');
    else {
      const wrap = el('div', $('coverage'), undefined, 'donut');
      const used = (count('used') / names.length) * 100, mentioned = (count('mentioned') / names.length) * 100;
      const ring = el('div', wrap, undefined, 'ring');
      ring.style.background = `conic-gradient(var(--used) 0 ${used}%,var(--mentioned) 0 ${used + mentioned}%,var(--missing) 0)`;
      ring.dataset.label = `${Math.round(used)}%`;
      const legend = el('div', wrap);
      for (const [s, text] of [['used', 'In a title or heading'], ['mentioned', 'Only in page text'], ['missing', 'Not found']]) {
        const line = el('div', legend);
        el('span', line, '', `dot ${s}`);
        line.append(`${text}: ${count(s)}`);
      }
    }
    bars($('sources'), Object.entries(stats).map(([n, s]) => [s.failed > 2 && !s.kept ? `${n} (failed)` : n, s.kept]));

    const ranked = names.map(p => ({ p, score: KW.score(p, phrases[p], found?.[p].status, numbers[p]) }))
      .filter(r => found?.[r.p].status !== 'used').sort((a, b) => b.score - a.score || (numbers[b.p] || 0) - (numbers[a.p] || 0) || a.p.length - b.p.length);
    const withNumbers = names.filter(p => numbers[p] !== undefined).length;
    $('next').textContent = '';
    const headRow = el('tr', $('next'));
    ['Keyword', 'Score', 'Difficulty', 'Searcher wants', 'On your site', ...(rivals.length ? ['Competitors'] : []), ...(withNumbers ? ['Searches'] : []), ''].forEach(t => el('th', headRow, t));
    for (const { p, score } of ranked.slice(0, 15)) {
      const tr = el('tr', $('next'));
      el('td', tr, p);
      el('b', el('td', tr), score);
      // "Check" is there from the start, so nothing has to be waited for.
      const level = levels[p], cell = el('td', tr, level ? level.level : ratingAll ? 'Checking…' : 'Not rated yet', level ? level.level.toLowerCase() : 'muted');
      if (level) cell.title = `${level.why}. Top: ${level.top.join(', ')}`;
      else { cell.append(' '); link(cell, googleUrl(p), 'Check'); }
      el('td', tr, KW.intent(p));
      el('td', tr, found ? { missing: 'Missing', mentioned: 'Mentioned only' }[found[p].status] : 'Add your site');
      if (rivals.length) {
        const mentions = rivals.filter(([, f]) => f[p].status === 'mentioned').map(([site]) => site);
        el('td', tr, covering(p).length ? `Has a page: ${covering(p).join(', ')}` : mentions.length ? `Mentions it: ${mentions.join(', ')}` : 'Not covered (your chance)');
      }
      if (withNumbers) el('td', tr, numbers[p] === undefined ? '—' : numbers[p].toLocaleString());
      const button = el('button', el('td', tr), 'Copy outline');
      button.onclick = () => navigator.clipboard.writeText(KW.outline(p, clusters.find(c => c[1].includes(p))[1], report.results, pages, KW.discussions([p], levels, ownTalk)))
        .then(() => { button.textContent = 'Copied'; });
    }
    shownTop = ranked.slice(0, 15).map(r => r.p);
    const gap = names.filter(p => covering(p).length && found?.[p].status !== 'used').sort((a, b) => covering(b).length - covering(a).length || phrases[b].length - phrases[a].length);
    $('gap').textContent = '';
    gap.slice(0, 20).forEach(p => el('li', $('gap'), `${p} (${covering(p).join(', ')})`));
    $('gapNote').textContent = !rivals.length ? 'Add a competitor website under “Your websites” and tick “This is a competitor”.'
      : !found ? 'Add your own website too, to see what you are missing.'
      : gap.length ? `${gap.length} keywords are in a competitor’s titles or headings but not yours.` : 'No gaps found for this keyword.';
    const threads = KW.discussions(names, levels, ownTalk);
    $('talk').textContent = '';
    for (const t of threads.slice(0, 40)) {
      const li = el('li', $('talk'));
      link(li, t.url, t.title);
      el('small', li, ` ${t.site} · ${t.phrase}`, 'muted');
    }
    $('talkNote').textContent = threads.length ? 'Found on Google for your keyword. Each one is a question you could answer.'
      : !missingTalk().length ? `Google showed no Reddit or Quora results for “${KW.topic(report.keyword)}”.`
      : ratingAll ? 'Looking now…' : 'Not looked up yet. The note above the table says why, or click “Rate all with Google”.';
    $('numbersNote').textContent = Object.keys(numbers).length ? `${withNumbers} keywords in this report have search numbers.` : '';

    const text = $('filter').value.toLowerCase();
    $('clusters').textContent = '';
    for (const [name, items] of clusters) {
      const shown = items.filter(p => p.includes(text) && (filter === 'all' || found?.[p].status === filter));
      if (!shown.length) continue;
      const card = el('div', $('clusters'), undefined, 'card');
      const head = el('div', card, undefined, 'head');
      el('span', head, name);
      el('span', head, shown.length);
      if (found) {
        const meter = el('div', card, undefined, 'meter');
        for (const s of ['used', 'mentioned', 'missing']) el('i', meter, undefined, s).style.flex = items.filter(p => found[p].status === s).length;
      }
      const list = el('ul', card, undefined, 'kw');
      for (const phrase of shown) {
        const li = el('li', list);
        li.title = `Suggested by: ${phrases[phrase].join(', ')}`;
        if (found) el('span', li, '', `dot ${found[phrase].status}`);
        el('span', li, phrase);
        const tag = el('small', li);
        if (found?.[phrase].url) link(tag, found[phrase].url, 'page').title = found[phrase].title;
        else tag.textContent = `×${phrases[phrase].length}`;
      }
    }

    $('queries').textContent = '';
    (report.queries.length ? report.queries : [report.fromChat ? 'ChatGPT’s hidden search phrases could not be read for this one. Topics from its answer are included above.' : 'This report was run without ChatGPT.'])
      .forEach(q => el('li', $('queries'), q));
    if (report.diag) {
      const b = el('button', el('li', $('queries')), 'Copy diagnostic (field names only)');
      b.onclick = () => navigator.clipboard.writeText(report.diag).then(() => { b.textContent = 'Copied'; });
    }
    $('pages').textContent = '';
    report.results.forEach(([url, title]) => link(el('li', $('pages')), url, title));
  }

  function renderSites() {
    $('sites').textContent = '';
    sites.forEach((site, n) => {
      const chip = el('span', $('sites'), `${site.rival ? 'Competitor: ' : ''}${site.site} · ${site.type} · ${site.pages.length} pages${site.pages.length < 30 ? ' (very few: remove it and add it again)' : ''}`);
      el('button', chip, '✕').onclick = async () => { sites.splice(n, 1); await store.set({ sites }); render(); };
    });
  }

  $('addSite').onsubmit = async event => {
    event.preventDefault();
    let url;
    try { url = new URL(/^https?:/.test($('site').value) ? $('site').value : `https://${$('site').value.trim()}`); } catch { return alert('That is not a web address.'); }
    // Chrome asks you to allow reading this one website.
    const origins = [`${url.protocol}//${url.hostname}/*`, `${url.protocol}//www.${url.hostname.replace(/^www\./, '')}/*`];
    if (url.hostname.endsWith('.wordpress.com')) origins.push('https://public-api.wordpress.com/*');
    if (ext && !(await chrome.permissions.request({ origins }))) return;
    try {
      progress(0.05, `Scanning ${url.hostname}…`);
      const site = await KW.crawl(url.href, share => progress(share, `Scanning ${url.hostname}… ${Math.round(share * 100)}%`));
      if (!site.pages.length) throw new Error('no pages could be read');
      site.rival = $('rival').checked;
      site.v = 2;
      sites = [...sites.filter(s => s.site !== site.site), site];
      $('rival').checked = false;
      await store.set({ sites });
      $('site').value = '';
      render();
      autoRate();
    } catch (error) {
      alert(`Could not scan ${url.hostname}: ${error.message}`);
    }
    progress(null);
  };

  // One button: ask ChatGPT with web search on; the report then opens by itself.
  $('search').onsubmit = async event => {
    event.preventDefault();
    const keyword = KW.seedOf($('keyword').value);
    if (!ext) return;
    await store.set({ pending: { keyword, at: Date.now() } });
    location.href = `https://chatgpt.com/?hints=search&q=${encodeURIComponent(`Search the web for: ${keyword}`)}`;
  };
  $('quick').onclick = () => { if ($('search').reportValidity()) analyse({ keyword: $('keyword').value }); };
  $('filter').oninput = render;
  $('rateAll').onclick = () => { if (ext) rateAll(); };
  $('numbers').onchange = async event => {
    const file = event.target.files[0];
    if (!file) return;
    const bytes = new Uint8Array(await file.arrayBuffer());
    // Keyword Planner saves UTF-16; Search Console saves UTF-8.
    const added = KW.parseNumbers(new TextDecoder(bytes[0] === 0xff && bytes[1] === 0xfe ? 'utf-16le' : 'utf-8').decode(bytes));
    event.target.value = '';
    if (!Object.keys(added).length) return alert('No keyword and search number columns were found in that file.');
    numbers = { ...numbers, ...added };
    await store.set({ numbers });
    render();
  };
  $('tabs').onclick = event => {
    if (!event.target.dataset.f) return;
    filter = event.target.dataset.f;
    for (const b of $('tabs').children) b.className = b === event.target ? 'on' : '';
    render();
  };
  const table = () => {
    const found = KW.compare(Object.keys(report.phrases), sites.filter(s => !s.rival).flatMap(s => s.pages));
    return KW.cluster(report.phrases, report.keyword).flatMap(([name, items]) => items.map(p =>
      [name, p, report.phrases[p].join(' + '), sites.some(s => !s.rival) ? found[p].status : '', found[p].url,
      KW.score(p, report.phrases[p], sites.some(s => !s.rival) ? found[p].status : undefined, numbers[p]), KW.intent(p), numbers[p] ?? '']));
  };
  $('copy').onclick = () => navigator.clipboard.writeText(table().map(r => `${r[0]}\t${r[1]}`).join('\n')).then(() => { $('copy').textContent = 'Copied'; });
  $('csv').onclick = () => {
    const cell = v => `"${String(v).replace(/^[=+\-@]/, "'$&").replace(/"/g, '""')}"`;
    const rows = [['group', 'keyword', 'services', 'on your site', 'page', 'score', 'searcher wants', 'searches'], ...table()];
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob(['﻿' + rows.map(r => r.map(cell).join(',')).join('\r\n')], { type: 'text/csv' }));
    a.download = `${report.keyword.replace(/\W+/g, '-')}.csv`;
    a.click();
  };
  $('auto').checked = (await store.get({ auto: true })).auto;
  $('auto').onchange = () => store.set({ auto: $('auto').checked });

  const id = new URLSearchParams(location.search).get('id');
  const job = id && (await store.get({ [`job:${id}`]: null }))[`job:${id}`];
  if (!report && !job) report = (await store.get({ last: null })).last;
  render();
  if (job) {
    await chrome.storage.local.remove(`job:${id}`);
    history.replaceState(null, '', 'report.html');
    analyse(job);
  }
  autoRate();
  // Version 1.9.0 could overwrite a full scan with a few pages. Such scans are read again.
  for (const old of ext ? sites.filter(s => s.v === 2 && s.pages.length < 30) : []) {
    try {
      const fresh = await KW.crawl(old.site);
      if (!sites.includes(old) || !KW.better(old, fresh)) continue;
      sites[sites.indexOf(old)] = { ...fresh, rival: old.rival, v: 2 };
      await store.set({ sites });
      render();
    } catch {} // The old scan stays.
  }
})();
