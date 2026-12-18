// On a Facebook Marketplace search you opened: one button saves the listing titles on screen.
(() => {
  const button = document.createElement('button');
  button.style.cssText = 'position:fixed;right:16px;bottom:24px;z-index:99999;padding:10px 16px;border:0;border-radius:999px;background:#4f46e5;color:#fff;font:600 14px sans-serif;cursor:pointer';
  button.textContent = 'Add listings to Keyword Radar';
  button.onclick = () => {
    const price = /^(free|rs\.?|pkr|usd|[$£€₹])|^[\d.,\s]+$/i;
    const titles = KW.unique([...document.querySelectorAll('a[href*="/marketplace/item/"]')]
      .map(a => a.innerText.split('\n').map(KW.clean).find(line => line && !price.test(line))));
    const query = KW.lower(new URLSearchParams(location.search).get('query'));
    chrome.storage.local.set({ market: { query, titles, at: Date.now() } });
    button.textContent = titles.length ? `Saved ${titles.length} listings` : 'No listings on screen yet';
  };
  setInterval(() => {
    const onSearch = location.pathname.startsWith('/marketplace') && location.pathname.includes('/search');
    if (onSearch && !button.isConnected) document.body.appendChild(button);
    if (!onSearch) button.remove();
  }, 1000);
})();
