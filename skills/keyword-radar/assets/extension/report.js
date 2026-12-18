(async () => {
  const $ = id => document.getElementById(id);
  const ext = !!globalThis.chrome?.storage;
  const store = {
    get: async d => (ext ? chrome.storage.local.get(d) : d),
    set: async v => ext && chrome.storage.local.set(v),
  };
  let { sites } = await store.get({ sites: [] });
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
        for (const phrase of KW.unique(list)) (phrases[phrase] ||= []).push(name);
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
    } catch (error) {
      $('title').textContent = `Something went wrong: ${error.message}`;
    }
    progress(null);
    running = false;
  }

  function render() {
    renderSites();
    if (!report) return;
    const { phrases, stats } = report;
    const names = Object.keys(phrases);
    const pages = sites.flatMap(s => s.pages);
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

    $('nextCard').hidden = !found;
    $('next').textContent = '';
    if (found) {
      names.filter(p => found[p].status === 'missing').sort((a, b) => phrases[b].length - phrases[a].length || a.length - b.length)
        .slice(0, 8).forEach(p => el('li', $('next'), `${p} (suggested by ${phrases[p].length})`));
    }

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
      const chip = el('span', $('sites'), `${site.site} · ${site.type} · ${site.pages.length} pages`);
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
      sites = [...sites.filter(s => s.site !== site.site), site];
      await store.set({ sites });
      $('site').value = '';
      render();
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
  $('tabs').onclick = event => {
    if (!event.target.dataset.f) return;
    filter = event.target.dataset.f;
    for (const b of $('tabs').children) b.className = b === event.target ? 'on' : '';
    render();
  };
  const table = () => {
    const found = KW.compare(Object.keys(report.phrases), sites.flatMap(s => s.pages));
    return KW.cluster(report.phrases, report.keyword).flatMap(([name, items]) => items.map(p =>
      [name, p, report.phrases[p].join(' + '), sites.length ? found[p].status : '', found[p].url]));
  };
  $('copy').onclick = () => navigator.clipboard.writeText(table().map(r => `${r[0]}\t${r[1]}`).join('\n')).then(() => { $('copy').textContent = 'Copied'; });
  $('csv').onclick = () => {
    const cell = v => `"${String(v).replace(/^[=+\-@]/, "'$&").replace(/"/g, '""')}"`;
    const rows = [['group', 'keyword', 'services', 'on your site', 'page'], ...table()];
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
})();
