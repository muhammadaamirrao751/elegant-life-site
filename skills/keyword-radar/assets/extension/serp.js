// Runs on a Google results page opened by the report. Reads page one and rates the difficulty.
(() => {
  if (!location.hash.startsWith('#keywordradar')) return; // Google may turn it into "#keywordradar="
  const keyword = KW.lower(new URLSearchParams(location.search).get('q'));
  // Google hides real addresses behind its own links, so the site is read from the line under each title.
  const results = [...document.querySelectorAll('#search a h3, #rso a h3')].map(h => {
    let box = h.closest('a');
    for (let i = 0; i < 6 && box && !box.querySelector('cite'); i++) box = box.parentElement;
    const shown = (box?.querySelector('cite')?.textContent || '').split(/[\s›·]/)[0].toLowerCase().replace(/^https?:\/\//, '').replace(/^www\./, '');
    const domain = /^[\w-]+(\.[\w-]+)+$/.test(shown) ? shown : /^[a-z]{3,}$/.test(shown) ? `${shown}.com` : '';
    return domain && { domain, title: h.textContent };
  }).filter(Boolean).slice(0, 10);
  const level = KW.difficulty(keyword, results);
  const box = document.body.appendChild(document.createElement('div'));
  box.textContent = level ? `Keyword Radar: ${level.level} (${level.why}). Saved to your report.` : 'Keyword Radar: could not read the results on this page.';
  box.style.cssText = 'position:fixed;right:20px;bottom:20px;z-index:99999;max-width:320px;background:#111827;color:#fff;padding:14px 16px;border-radius:12px;font:14px/1.4 system-ui,sans-serif;box-shadow:0 8px 30px #0005';
  if (level) chrome.storage.local.get({ levels: {} }).then(({ levels }) => chrome.storage.local.set({ levels: { ...levels, [keyword]: level } }));
})();
