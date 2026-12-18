// Runs on a Google results page opened by the report. Reads page one and rates the difficulty.
(() => {
  if (!location.hash.startsWith('#keywordradar')) return; // Google may turn it into "#keywordradar="
  const keyword = KW.lower(new URLSearchParams(location.search).get('q'));
  // Google hides real addresses behind its own links, so the site is read from the line under each title.
  const results = [...document.querySelectorAll('#search a h3, #rso a h3')].map(h => {
    let box = h.closest('a');
    for (let i = 0; i < 6 && box && !box.querySelector('cite'); i++) box = box.parentElement;
    const link = h.closest('a');
    const domain = KW.resultDomain(link.innerText, box?.querySelector('cite')?.textContent || '');
    return domain && { domain, title: h.textContent, url: link.href };
  }).filter(Boolean);
  const talkOf = list => list.filter(r => /(^|\.)(reddit|quora)\.com$/.test(r.domain)).map(r => ({ site: r.domain.includes('quora') ? 'Quora' : 'Reddit', title: r.title, url: r.url }));
  const note = text => {
    const box = document.body.appendChild(document.createElement('div'));
    box.textContent = `Keyword Radar: ${text}`;
    box.style.cssText = 'position:fixed;right:20px;bottom:20px;z-index:99999;max-width:320px;background:#111827;color:#fff;padding:14px 16px;border-radius:12px;font:14px/1.4 system-ui,sans-serif;box-shadow:0 8px 30px #0005';
  };

  // The lookup for one keyword: "<keyword> reddit" or "<keyword> quora".
  if (location.hash.startsWith('#keywordradar-talk')) {
    const site = /quora$/.test(keyword) ? 'quora' : 'reddit', key = KW.topic(keyword);
    if (results.length < 3) return note('could not read the results on this page.');
    const found = talkOf(results).filter(t => t.site.toLowerCase() === site).map(t => ({ ...t, phrase: key }));
    chrome.storage.local.get({ talk: {} }).then(({ talk }) => chrome.storage.local.set({ talk: { ...talk, [key]: { ...talk[key], [site]: found } } }));
    return note(`${found.length} ${site} discussions saved to your report.`);
  }
  const top = results.slice(0, 10);
  const level = KW.difficulty(keyword, top);
  if (level) level.seen = talkOf(top);
  note(level ? `${level.level} (${level.why}). Saved to your report.` : 'could not read the results on this page.');
  if (level) chrome.storage.local.get({ levels: {} }).then(({ levels }) => chrome.storage.local.set({ levels: { ...levels, [keyword]: level } }));
})();
