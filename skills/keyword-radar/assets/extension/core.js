// Keyword engine shared by the extension and the tests. No browser-only APIs.
(function (root) {
  const SOURCES = {
    Google: 'https://suggestqueries.google.com/complete/search?client=firefox&hl=en&q=',
    Bing: 'https://www.bing.com/osjson.aspx?market=en-US&query=',
    Yahoo: 'https://search.yahoo.com/sugg/gossip/gossip-us-ura/?output=fxjson&command=',
    DuckDuckGo: 'https://duckduckgo.com/ac/?type=list&q=',
    Brave: 'https://search.brave.com/api/suggest?q=',
    YouTube: 'https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=en&q=',
    Amazon: 'https://completion.amazon.com/api/2017/suggestions?mid=ATVPDKIKX0DER&alias=aps&prefix=',
  };
  // Real words only. No a-z letters: they pull in searches like "cars that start with k".
  const AFTER = ['for', 'for beginners', 'with', 'without', 'on a budget', 'vs', 'cheap', 'reddit', 'quora'];
  const BEFORE = ['how to', 'what', 'why', 'best', 'can'];
  const STOP = new Set('a an and are as at be best by can do does for from how i in is it my of on or our that the to vs what when where which who why with without you your idea ideas way ways reddit quora'.split(' '));
  const GAMES = /\b(minecraft|roblox|toca|bloxburg|sims)\b/;
  const LETTER_GAMES = /\b(start|begin)\w* with (the letter )?[a-z]\b/;

  const clean = s => String(s || '').replace(/\s+/g, ' ').trim();
  const lower = s => clean(s).toLowerCase();
  const words = s => (lower(s).match(/[\p{L}\p{N}]+/gu) || [])
    .filter(w => w.length > 2 && !STOP.has(w))
    .map(w => (w.length > 3 && w.endsWith('s') && !w.endsWith('ss') ? w.slice(0, -1) : w));
  const unique = list => [...new Set(list.map(lower).filter(Boolean))];
  // "rug idea" and "rug ideas" are one keyword.
  const canonical = s => (lower(s).match(/[\p{L}\p{N}]+/gu) || [])
    .map(w => (w.length > 3 && w.endsWith('s') && !w.endsWith('ss') ? w.slice(0, -1) : w)).join(' ');
  // Adds a phrase under the spelling already in the list, if there is one.
  const seenIn = new WeakMap();
  const merge = (phrases, phrase, source) => {
    let seen = seenIn.get(phrases);
    if (!seen) seenIn.set(phrases, seen = new Map(Object.keys(phrases).map(p => [canonical(p), p])));
    const key = canonical(phrase);
    if (!seen.has(key)) seen.set(key, phrase);
    const kept = seen.get(key);
    phrases[kept] ||= [];
    if (!phrases[kept].includes(source)) phrases[kept].push(source);
  };
  const sleep = ms => new Promise(r => setTimeout(r, ms));

  // The address-bar shortcut "k" is not part of what you are searching for.
  const seedOf = s => lower(s).replace(/^(k\s+)+/, '');

  async function getText(url, timeout = 15000) {
    const res = await fetch(url, { credentials: 'omit', signal: AbortSignal.timeout(timeout) });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const charset = (res.headers.get('content-type') || '').match(/charset=([\w-]+)/i);
    return new TextDecoder(charset ? charset[1] : 'utf-8').decode(await res.arrayBuffer());
  }
  const parseSuggest = data => (Array.isArray(data) ? data[1] : data.suggestions.map(s => s.value));
  const relevant = (phrase, seed) => {
    const need = new Set(words(seed)), have = new Set(words(phrase));
    return !GAMES.test(phrase) && !LETTER_GAMES.test(phrase) && [...need].filter(w => have.has(w)).length >= Math.floor(need.size / 2) + 1;
  };

  // Asks every source at once; each source gets one request at a time and is dropped after 3 failures in a row.
  async function collect(seed, onProgress = () => {}, get = getText, pause = 250) {
    const queries = [seed, ...AFTER.map(x => `${seed} ${x}`), ...BEFORE.map(x => `${x} ${seed}`)];
    const phrases = {}, stats = {};
    let done = 0;
    await Promise.all(Object.entries(SOURCES).map(async ([name, base]) => {
      const stat = stats[name] = { kept: 0, failed: 0, error: '' };
      const kept = new Set();
      let streak = 0;
      for (const [n, query] of queries.entries()) {
        const asked = name === 'Amazon' ? clean(query.replace(/\bideas?\b/g, '')) : query;
        try {
          for (const item of parseSuggest(JSON.parse(await get(base + encodeURIComponent(asked))))) {
            const phrase = lower(item);
            if (phrase !== seed && relevant(phrase, seed)) {
              kept.add(canonical(phrase));
              merge(phrases, phrase, name);
            }
          }
          streak = 0;
        } catch (error) {
          stat.failed++;
          stat.error = error.message;
          if (++streak === 3) { done += queries.length - n; break; }
        }
        stat.kept = kept.size;
        onProgress(++done / (queries.length * Object.keys(SOURCES).length));
        await sleep(name === 'Brave' ? pause * 4 : pause); // Brave refuses fast callers.
      }
    }));
    return { phrases, stats };
  }

  // Groups phrases by the most common word they share, ignoring the seed's own words.
  function cluster(phrases, seed, smallest = 3) {
    const skip = new Set(words(seed)), count = {};
    const own = Object.keys(phrases).map(p => [p, [...new Set(words(p))].filter(w => !skip.has(w))]);
    own.forEach(([, list]) => list.forEach(w => { count[w] = (count[w] || 0) + 1; }));
    const groups = {};
    for (const [phrase, list] of own) {
      const top = list.filter(w => count[w] >= smallest).sort((a, b) => count[b] - count[a] || a.localeCompare(b))[0];
      (groups[top || 'other'] ||= []).push(phrase);
    }
    Object.values(groups).forEach(g => g.sort((a, b) => phrases[b].length - phrases[a].length || a.localeCompare(b)));
    return Object.entries(groups).sort((a, b) => (a[0] === 'other') - (b[0] === 'other') || b[1].length - a[1].length);
  }

  // Reads ChatGPT's latest answer: the searches it ran and the pages it got back.
  function readChat(chat) {
    const out = { queries: [], results: new Map(), question: '' };
    const walk = node => {
      if (typeof node === 'string') {
        if (/"(search|image)_query"/.test(node)) { try { walk(JSON.parse(node)); } catch {} }
        // Picture carousels and older search calls keep their queries inside text.
        for (const [, json] of node.matchAll(/image_group[^{]{0,3}(\{[^{}]*\})/g)) {
          try { out.queries.push(...[].concat(JSON.parse(json).query || [])); } catch {}
        }
        for (const [, q] of node.matchAll(/^\s*search\("([^"]+)"\)/gm)) out.queries.push(q);
      } else if (node && typeof node === 'object') {
        if (typeof node.title === 'string' && /^https?:/.test(node.url)) out.results.set(node.url, clean(node.title));
        for (const [key, value] of Object.entries(node)) {
          if (/^(search_query|search_queries|search_model_queries|search_engine_queries|search_engine_querries|image_query|image_queries)$/.test(key)) {
            const list = Array.isArray(value) ? value : (value && value.queries) || [];
            for (const item of list) out.queries.push(typeof item === 'string' ? item : item && (item.q || item.query));
          } else walk(value);
        }
      }
    };
    const turn = [];
    for (let id = chat.current_node; chat.mapping && chat.mapping[id]; id = chat.mapping[id].parent) {
      const message = chat.mapping[id].message;
      if (message?.author?.role === 'user') { out.question = clean((message.content?.parts || []).filter(p => typeof p === 'string').join(' ')); break; }
      turn.unshift(message);
    }
    walk(turn.length ? turn : chat);
    const results = [...out.results].filter(r => r[1]);
    return { question: out.question, queries: unique(out.queries), results, topics: topicsOf(turn, results) };
  }

  // What ChatGPT's answer itself talks about: its headings, bold names and the titles of its source pages.
  function topicsOf(turn, results) {
    const found = [];
    for (const m of turn) {
      if (m?.author?.role !== 'assistant' || (m.recipient && m.recipient !== 'all')) continue;
      const text = (m.content?.parts || []).filter(p => typeof p === 'string').join('\n').replace(/\ue200[\s\S]*?\ue201/g, ' ');
      for (const [, heading, bold] of text.matchAll(/^#{1,4}[ \t]+(.+)$|\*\*([^*\n]+)\*\*/gm)) found.push(heading || bold);
    }
    for (const [, title] of results) found.push(title.split(/\s+[|–—-]\s+/)[0]);
    const tidy = s => lower(s).replace(/[^\p{L}\p{N}&'’ -]+/gu, ' ').replace(/^[\s\d-]+(?=\p{L})/u, '').trim().replace(/\s+/g, ' ');
    return unique(found.map(tidy)).filter(p => { const n = p.split(' ').length; return n >= 2 && n <= 8; }).slice(0, 60);
  }

  // Field names only, never your text: tells the developer where ChatGPT now keeps its searches.
  function shape(chat) {
    const names = new Set(), messages = [];
    const walk = node => {
      if (node && typeof node === 'object') {
        for (const [key, value] of Object.entries(node)) {
          if (/quer|search/i.test(key)) names.add(key);
          walk(value);
        }
      }
    };
    walk(chat);
    for (let id = chat.current_node; chat.mapping && chat.mapping[id]; id = chat.mapping[id].parent) {
      const m = chat.mapping[id].message;
      if (m?.author?.role === 'user') break;
      if (m) messages.unshift({ role: m.author?.role, to: m.recipient, type: m.content?.content_type, metadata: Object.keys(m.metadata || {}) });
    }
    return JSON.stringify({ names: [...names], messages });
  }

  // A short keyword from what you typed; long questions fall back to ChatGPT's first search.
  function pickKeyword(question, queries) {
    const asked = lower(question).replace(/^(please )?(can you )?(search( the web)?( for)?|find( me)?|look up|research)\b[:\s]*/, '').replace(/[?.!]+$/, '');
    if (asked && asked.split(' ').length <= 6) return asked;
    return (queries[0] || asked).split(' ').slice(0, 6).join(' ');
  }

  const decode = s => s.replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(n)).replace(/&#x([\da-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16)))
    .replace(/&amp;/g, '&').replace(/&nbsp;/g, ' ').replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>');
  const textOf = html => clean(decode(String(html).replace(/<(script|style|nav|footer)\b[\s\S]*?<\/\1>/gi, ' ').replace(/<[^>]+>/g, ' ')));
  const page = (url, title, headings, body, meta = '') => ({
    url, title, head: words(`${title} ${headings} ${meta}`).join(' '), body: [...new Set(words(body))].join(' '),
    // Kept apart so a phrase cannot run across a title and a heading.
    exact: [title, headings, meta].map(t => ` ${canonical(t)} `).join('|'),
  });
  const pageFromHtml = (url, html) => {
    const meta = (html.match(/<meta[^>]+name=["']description["'][^>]+content="([^"]*)"/i)
      || html.match(/<meta[^>]+content="([^"]*)"[^>]+name=["']description["']/i) || [])[1] || '';
    const grab = re => [...html.matchAll(re)].map(m => textOf(m[1])).join(' ');
    return page(url, grab(/<title[^>]*>([\s\S]*?)<\/title>/gi) || url, grab(/<h[1-3][^>]*>([\s\S]*?)<\/h[1-3]>/gi), textOf(html), decode(meta));
  };

  async function fromWordPress(site, get, limit) {
    const api = site.hostname.endsWith('.wordpress.com')
      ? `https://public-api.wordpress.com/wp/v2/sites/${site.hostname}`
      : `${site.origin}/wp-json/wp/v2`;
    const pages = [];
    for (const type of ['posts', 'pages']) {
      for (let n = 1; pages.length < limit; n++) {
        let list;
        try { list = JSON.parse(await get(`${api}/${type}?per_page=100&page=${n}&_fields=link,title,content,excerpt`)); } catch { break; }
        if (!Array.isArray(list) || !list.length) break;
        for (const p of list) {
          const html = p.content?.rendered || '';
          const headings = [...html.matchAll(/<h[1-4][^>]*>([\s\S]*?)<\/h[1-4]>/gi)].map(m => textOf(m[1])).join(' ');
          pages.push(page(p.link, textOf(p.title?.rendered || ''), headings, textOf(html), textOf(p.excerpt?.rendered || '')));
        }
        if (list.length < 100) break;
      }
    }
    return pages;
  }

  async function fromSitemap(site, get, limit, onProgress) {
    const urls = [], maps = [new URL('/sitemap.xml', site).href, new URL('/sitemap_index.xml', site).href];
    for (let n = 0; n < maps.length && n < 10; n++) {
      let xml;
      try { xml = await get(maps[n]); } catch { continue; }
      for (const [, raw] of xml.matchAll(/<loc>\s*([\s\S]*?)\s*<\/loc>/g)) {
        const url = decode(raw);
        if (new URL(url).hostname.replace(/^www\./, '') !== site.hostname.replace(/^www\./, '')) continue;
        if (/\.(jpe?g|png|gif|webp|svg|pdf|zip)(\?|$)/i.test(url)) continue;
        const list = /\.xml(\?|$)/.test(url) ? maps : urls;
        if (!list.includes(url)) list.push(url);
      }
    }
    if (!urls.length) urls.push(site.href);
    const list = urls.slice(0, limit), pages = [];
    let next = 0;
    await Promise.all(Array.from({ length: 6 }, async () => {
      while (next < list.length) {
        const url = list[next++];
        try { pages.push(pageFromHtml(url, await get(url))); } catch {}
        onProgress(next / list.length);
      }
    }));
    return pages;
  }

  // WordPress is read through its public API; any other website through its sitemap.
  async function crawl(address, onProgress = () => {}, get = getText, limit = 300) {
    const site = new URL(/^https?:/.test(address) ? address : `https://${address}`);
    const posts = await fromWordPress(site, get, limit);
    const pages = posts.length ? posts : await fromSitemap(site, get, limit, onProgress);
    return { site: site.hostname, type: posts.length ? 'WordPress' : 'Website', pages };
  }

  // A new scan replaces a saved one only if it read nearly as much. Sites often refuse part of a scan.
  const better = (old, fresh) => fresh.pages.length > 0 && fresh.pages.length >= old.pages.length * 0.8;

  // used: the phrase's words are in one page's title or headings. mentioned: only in the page text.
  function compare(phrases, pages) {
    const index = pages.map(p => ({ ...p, h: new Set(p.head.split(' ')), b: new Set(p.body.split(' ')) }));
    const result = {};
    for (const phrase of phrases) {
      const need = words(phrase);
      const inHead = need.length && (index.find(p => p.exact?.includes(` ${canonical(phrase)} `))
        || index.find(p => need.every(w => p.h.has(w))));
      const inBody = !inHead && need.length && index.find(p => need.every(w => p.b.has(w) || p.h.has(w)));
      const hit = inHead || inBody;
      result[phrase] = { status: inHead ? 'used' : inBody ? 'mentioned' : 'missing', url: hit ? hit.url : '', title: hit ? hit.title : '' };
    }
    return result;
  }

  const intent = p => (/^(how|what|why|when|where|which|who|can|is|are|do|does|should)\b/.test(p) ? 'Question'
    : /\b(buy|price|cost|cheap|deals?|sale|shop|near me|under \$?\d+|amazon|ikea)\b/.test(p) ? 'Buy'
    : /\b(best|top|vs|versus|reviews?|compare|alternatives?)\b/.test(p) ? 'Compare' : 'Ideas');

  // 0-100: how worth writing about. Our own estimate, not a ranking difficulty.
  function score(phrase, sources, status, volume) {
    const length = phrase.split(' ').length;
    const points = Math.min(sources.length, 5) * 10 + ({ missing: 25, mentioned: 12, used: 0 }[status] ?? 12)
      + (intent(phrase) === 'Ideas' ? 0 : 10) + (length >= 3 && length <= 6 ? 10 : 0)
      + (sources.some(s => s.startsWith('ChatGPT')) ? 5 : 0) + (volume ? Math.min(40, Math.round(Math.log10(volume + 1) * 10)) : 0);
    return Math.min(100, points);
  }

  // A writing plan from the keywords that belong together.
  function outline(phrase, group, pages = [], own = [], talk = []) {
    const others = group.filter(p => p !== phrase).sort((a, b) => (intent(b) === 'Question') - (intent(a) === 'Question')).slice(0, 8);
    const questions = group.filter(p => intent(p) === 'Question').slice(0, 5);
    // Your pages that share at least two words with the keyword, closest first.
    const need = words(phrase);
    const links = own.map(p => [p, need.filter(w => p.head.split(' ').includes(w)).length])
      .filter(([, n]) => n >= Math.min(2, need.length) && n).sort((a, b) => b[1] - a[1]).slice(0, 3);
    const title = phrase.charAt(0).toUpperCase() + phrase.slice(1);
    return [`Title: ${title}`, `Main keyword: ${phrase}`, `Searcher wants: ${intent(phrase)}`, '',
      'Start with a short, direct answer. Then the detail.', '',
      'Sections to cover:', ...others.map(p => `- ${p}`),
      ...(questions.length ? ['', 'FAQ questions to answer:', ...questions.map(p => `- ${p}?`)] : []),
      ...(talk.length ? ['', 'What people discuss on Reddit and Quora:', ...talk.slice(0, 5).map(t => `- ${t.title}`)] : []),
      ...(links.length ? ['', 'Link to and from your pages:', ...links.map(([p]) => `- ${p.title} (${p.url})`)] : []),
      ...(pages.length ? ['', 'Read before writing:', ...pages.slice(0, 5).map(([url]) => `- ${url}`)] : [])].join('\n');
  }

  // Reads a Google Keyword Planner or Search Console export: { keyword: monthly searches or impressions }.
  function parseNumbers(text) {
    const lines = String(text).replace(/^\ufeff/, '').split(/\r?\n/);
    const split = (line, mark) => {
      const cells = [''];
      let quoted = false;
      for (const ch of line) {
        if (ch === '"') quoted = !quoted;
        else if (ch === mark && !quoted) cells.push('');
        else cells[cells.length - 1] += ch;
      }
      return cells.map(clean);
    };
    let mark, key = -1, value = -1;
    const numbers = {};
    for (const line of lines) {
      if (key < 0) {
        mark = line.includes('\t') ? '\t' : ',';
        const head = split(line, mark).map(lower);
        key = head.findIndex(h => /^(keyword|top queries|query|queries)$/.test(h));
        value = head.findIndex(h => /avg\. monthly searches|search volume|^volume$|^impressions$/.test(h));
        if (value < 0) key = -1;
        continue;
      }
      const cells = split(line, mark);
      // "1K – 10K" counts as its lower end.
      const found = (cells[value] || '').replace(/,/g, '').match(/([\d.]+)\s*([km])?/i);
      if (cells[key] && found) numbers[lower(cells[key])] = Math.round(found[1] * ({ k: 1e3, m: 1e6 }[(found[2] || '').toLowerCase()] || 1));
    }
    return numbers;
  }

  const SERP = 'https://www.bing.com/search?q=';
  const BIG = /(^|\.)(amazon|ikea|pinterest|youtube|wikipedia|walmart|target|wayfair|ebay|etsy|houzz|forbes|nytimes|bhg|thespruce|hgtv|architecturaldigest|goodhousekeeping|elledecor|realsimple|marthastewart|webmd|healthline|allure|vogue|byrdie|instyle|cosmopolitan|homedepot|lowes|overstock|hobbylobby|worldmarket|athome|michaels|bestbuy|macys|kohls|temu|aliexpress|shein|apartmenttherapy|housebeautiful|bunnings|kmart|bigw|myer|davidjones|templeandwebster|fantasticfurniture|harveynorman|adairs|freedom|spotlight|officeworks|realestate|domain|caranddriver|motortrend|edmunds|kbb|facebook|instagram|tiktok)\./;
  const FORUMS = /(^|\.)(reddit|quora|medium|blogspot|wordpress|tumblr|stackexchange)\./;

  // Page one of a Bing results page: [{ domain, title }].
  function parseResults(html) {
    const found = [];
    for (const block of String(html).split(/<li class="b_algo"/).slice(1)) {
      const link = block.match(/<h2[^>]*>\s*<a[^>]*?href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/);
      if (!link) continue;
      let url = decode(link[1]);
      const hidden = url.match(/[?&]u=a1([\w-]+)/);
      if (hidden) { try { url = atob(hidden[1].replace(/-/g, '+').replace(/_/g, '/')); } catch {} }
      try { found.push({ domain: new URL(url).hostname.replace(/^www\./, ''), title: textOf(link[2]) }); } catch {}
    }
    return found.slice(0, 10);
  }

  // Our estimate from page one: big names and exact-word titles make it harder, forums and small blogs easier.
  // The site of a Google result, from the line shown under it. Reddit and Quora show
  // a comment count there, so their name is read from the result itself.
  function resultDomain(text, cite) {
    const talk = String(text).match(/^[^\S\n]*(reddit|quora)[^\S\n]*(·|$)/im); // its own line, with or without a dot
    if (talk) return `${talk[1].toLowerCase()}.com`;
    const shown = String(cite).split(/[\s›·]/)[0].toLowerCase().replace(/^https?:\/\//, '').replace(/^www\./, '');
    return /^[\w-]+(\.[\w-]+)+$/.test(shown) ? shown : /^[a-z]{3,}$/.test(shown) ? `${shown}.com` : '';
  }

  // The keyword without the site names, so "rug ideas reddit" and "rug ideas" share one lookup.
  const topic = s => clean(lower(s).replace(/\b(reddit|quora)\b/g, ' '));
  // Reddit and Quora discussions, each once: the keyword's own lookup first, then ones seen while rating.
  function discussions(phrases, levels, found = []) {
    const seen = new Map(found.map(t => [t.title, t]));
    for (const phrase of phrases) for (const t of levels[phrase]?.seen || []) if (!seen.has(t.title)) seen.set(t.title, { ...t, phrase });
    return [...seen.values()];
  }

  function difficulty(phrase, results) {
    if (results.length < 3) return null;
    const need = words(phrase);
    const exact = results.filter(r => { const have = new Set(words(r.title)); return need.every(w => have.has(w)); }).length;
    const big = results.filter(r => BIG.test(r.domain)).length, small = results.filter(r => FORUMS.test(r.domain)).length;
    const score = Math.max(0, Math.min(100, Math.round(20 + (big / results.length) * 50 + (exact / results.length) * 40 - small * 8)));
    return { score, level: score < 40 ? 'Easier' : score < 62 ? 'Medium' : 'Hard',
      why: `${big} big sites, ${exact} titles use these exact words, ${small} forums or blogs (of ${results.length} results)`,
      top: results.slice(0, 3).map(r => r.domain) };
  }

  // null means "could not check", never a guess. A page with no matching results is also treated as blocked.
  async function checkDifficulty(phrase, get = getText) {
    try {
      const results = parseResults(await get(SERP + encodeURIComponent(phrase)));
      // Search engines sometimes answer automated requests with pages about one word only.
      const onTopic = results.filter(r => relevant(r.title, phrase)).length;
      return onTopic * 10 >= results.length * 6 ? difficulty(phrase, results) : null;
    } catch { return null; }
  }

  root.KW = { topic, resultDomain, discussions, better, canonical, merge, parseResults, difficulty, checkDifficulty, intent, score, outline, parseNumbers, seedOf, shape, SOURCES, words, unique, clean, lower, relevant, parseSuggest, collect, cluster, readChat, pickKeyword, pageFromHtml, crawl, compare };
})(globalThis);
