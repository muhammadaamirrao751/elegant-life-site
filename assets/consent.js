/* Elegant Life: Google Consent Mode v2 + cookie banner + Google Tag Manager.
   Analytics and ad cookies stay off until the visitor taps Accept. */
(function () {
  // GTM-K267N7FP sends to GA4 G-12CCFNT7K2; the direct tag keeps the earlier property's history.
  var GTM = 'GTM-K267N7FP', GA = 'G-RWYE5VZVJW', CLARITY = 'zvbzwugis8', KEY = 'el-consent';
  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  window.gtag = window.gtag || gtag;
  var saved = null;
  try { saved = localStorage.getItem(KEY); } catch (e) {}
  gtag('consent', 'default', {
    ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied',
    analytics_storage: 'denied', functionality_storage: 'granted', security_storage: 'granted'
  });

  /* Nothing from Google loads until the visitor taps Accept. Advertising signals stay off. */
  var started = false;
  function google() {
    if (started) return;
    started = true;
    gtag('consent', 'update', { analytics_storage: 'granted' });
    gtag('set', 'allow_google_signals', false);
    gtag('set', 'allow_ad_personalization_signals', false);
    gtag('js', new Date());
    dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
    var s = document.createElement('script');
    s.async = true; s.src = 'https://www.googletagmanager.com/gtm.js?id=' + GTM;
    document.head.appendChild(s);
    var g = document.createElement('script');
    g.async = true; g.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA;
    document.head.appendChild(g);
    gtag('config', GA);
  }
  if (saved === 'granted') google();

  /* Events GA4 does not record by itself. Consent Mode above still applies. */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (a && /(^|\.)(awin1\.com|tidd\.ly|sovrn\.co)$/.test(a.hostname))
      if (started) window.gtag('event', 'affiliate_click', { link_domain: a.hostname, link_url: a.href });
  }, true);
  document.addEventListener('submit', function (e) {
    if (e.target.action && e.target.action.indexOf('app.kit.com/forms/') !== -1)
      if (started) window.gtag('event', 'email_signup_submit', { page_path: location.pathname });
  }, true);
  var used = {};
  function calculatorUse(e) {
    if (!/^\/(calculators\/|wellness\/calorie-calculator)/.test(location.pathname)) return;
    var c = e.target.closest && e.target.closest('main input, main select, main .pick button');
    if (!c) return;
    var s = c.closest('section[id]'), name = s ? s.id : location.pathname.split('/').pop().replace('.html', '') || 'calories';
    if (used[name]) return;
    used[name] = 1;
    if (started) window.gtag('event', 'calculator_use', { calculator: name });
  }
  document.addEventListener('input', calculatorUse, true);
  document.addEventListener('click', calculatorUse, true);

  /* Microsoft Clarity: nothing loads until Accept, never on calculator pages, all page text and inputs masked. */
  function clarity() {
    if (window.clarity || /^\/(calculators\/|wellness\/calorie-calculator)/.test(location.pathname)) return;
    function load() {
      if (window.clarity) return;
      document.body.setAttribute('data-clarity-mask', 'true');
      window.clarity = function () { (window.clarity.q = window.clarity.q || []).push(arguments); };
      var c = document.createElement('script');
      c.async = true; c.src = 'https://www.clarity.ms/tag/' + CLARITY;
      document.head.appendChild(c);
      window.clarity('consentv2', { ad_Storage: 'denied', analytics_Storage: 'granted' });
    }
    if (document.body) load(); else document.addEventListener('DOMContentLoaded', load);
  }
  if (saved === 'granted') clarity();

  /* Declining after an earlier Accept: also remove the analytics cookies this site set. */
  function forget() {
    var parts = location.hostname.split('.'), names = document.cookie.split(';').map(function (c) { return c.split('=')[0].trim(); });
    names.forEach(function (n) {
      if (!/^(_ga|_gid|_gat|_cl)/.test(n)) return;
      var gone = n + '=; Max-Age=0; path=/';
      document.cookie = gone;
      for (var i = 0; i < parts.length - 1; i++) document.cookie = gone + '; domain=.' + parts.slice(i).join('.');
    });
  }

  function set(v) {
    try { localStorage.setItem(KEY, v); } catch (e) {}
    if (v === 'granted') google();
    if (started) gtag('consent', 'update', { analytics_storage: v });
    dataLayer.push({ event: 'consent_' + v });
    if (v === 'granted') clarity();
    else { if (window.clarity) window.clarity('consent', false); forget(); }
  }
  function banner() {
    if (saved || document.getElementById('el-cookie')) return;
    var css = document.createElement('style');
    css.textContent =
      '#el-cookie{position:fixed;left:16px;right:16px;bottom:16px;z-index:2147483000;max-width:520px;margin:0 auto;' +
      'background:rgba(22,16,14,.96);color:#efe6dc;border:1px solid rgba(201,169,110,.45);border-radius:18px;' +
      'padding:18px 20px;font:14px/1.5 Inter,system-ui,-apple-system,sans-serif;box-shadow:0 18px 50px rgba(0,0,0,.45);' +
      'backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);transform:translateY(20px);opacity:0;transition:.45s ease}' +
      '#el-cookie.in{transform:none;opacity:1}' +
      '#el-cookie b{display:block;font-family:"Cormorant Garamond",Georgia,serif;font-size:20px;font-weight:500;color:#e8cfa0;margin-bottom:4px}' +
      '#el-cookie p{margin:0 0 14px;color:#cfc3b6}#el-cookie p a{color:#e8cfa0;background:none;padding:0;border-radius:0;text-decoration:underline}' +
      '#el-cookie .r{display:flex;gap:10px;flex-wrap:wrap}' +
      '#el-cookie button{flex:1;min-width:120px;padding:11px 16px;border-radius:999px;font:600 12px/1 Inter,system-ui,sans-serif;' +
      'letter-spacing:.14em;text-transform:uppercase;cursor:pointer;border:1px solid rgba(201,169,110,.6)}' +
      '#el-cookie .y{background:linear-gradient(135deg,#e8cfa0,#c9a96e);color:#1b1310;border-color:transparent}' +
      '#el-cookie .n{background:transparent;color:#efe6dc}';
    document.head.appendChild(css);
    var d = document.createElement('div');
    d.id = 'el-cookie'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', 'Cookie choices');
    d.innerHTML = '<b>A small note on cookies</b><p>We use analytics cookies to see which guides you love, so we can make more of them. ' +
      'Nothing is set unless you agree. <a href="/privacy.html">Privacy</a> · <a href="/cookies.html">Cookie policy</a></p>' +
      '<div class="r"><button class="n" type="button">Decline</button><button class="y" type="button">Accept</button></div>';
    document.body.appendChild(d);
    requestAnimationFrame(function () { requestAnimationFrame(function () { d.classList.add('in'); }); });
    function close(v) { set(v); saved = v; d.classList.remove('in'); setTimeout(function () { d.remove(); }, 450); }
    d.querySelector('.y').onclick = function () { close('granted'); };
    d.querySelector('.n').onclick = function () { close('denied'); };
  }
  window.elCookieSettings = function () { saved = null; try { localStorage.removeItem(KEY); } catch (e) {} banner(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { setTimeout(banner, 1200); });
  else setTimeout(banner, 1200);
})();

/* If this page changed while the visitor had it open, reload it when they come back to the tab.
   Never once they have typed or used a control, so nothing they entered is lost. */
(function () {
  if (!window.fetch) return;
  var url = location.href.split('#')[0], first = null, used = false, away = false;
  function get(mode) {
    return fetch(url, { cache: mode }).then(function (r) { return r.ok ? r.text() : null; }).catch(function () { return null; });
  }
  function mark(e) {
    var t = e.target;
    if (t && t.closest && !t.closest('#el-cookie') && t.closest('input,select,textarea,button')) used = true;
  }
  document.addEventListener('input', mark, true);
  document.addEventListener('click', mark, true);
  get('default').then(function (t) { first = t; });
  document.addEventListener('visibilitychange', function () {
    if (document.visibilityState === 'hidden') { away = true; return; }
    if (!away || used || first === null) return;
    away = false;
    get('no-cache').then(function (t) { if (t !== null && t !== first && !used) location.reload(); });
  });
})();
