/* Elegant Life: Google Consent Mode v2 + cookie banner + Google Tag Manager.
   Analytics and ad cookies stay off until the visitor taps Accept. */
(function () {
  var GTM = 'GTM-TM2J7J6D', GA = 'G-RWYE5VZVJW', KEY = 'el-consent';
  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  window.gtag = window.gtag || gtag;
  var saved = null;
  try { saved = localStorage.getItem(KEY); } catch (e) {}
  var on = saved === 'granted' ? 'granted' : 'denied';
  gtag('consent', 'default', {
    ad_storage: on, ad_user_data: on, ad_personalization: on,
    analytics_storage: on, functionality_storage: 'granted', security_storage: 'granted',
    wait_for_update: 500
  });
  gtag('set', 'ads_data_redaction', true);
  gtag('js', new Date());
  dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
  var s = document.createElement('script');
  s.async = true; s.src = 'https://www.googletagmanager.com/gtm.js?id=' + GTM;
  document.head.appendChild(s);

  var g = document.createElement('script');
  g.async = true; g.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA;
  document.head.appendChild(g);
  gtag('config', GA);

  /* Events GA4 does not record by itself. Consent Mode above still applies. */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (a && /(^|\.)(awin1\.com|tidd\.ly|sovrn\.co)$/.test(a.hostname))
      window.gtag('event', 'affiliate_click', { link_domain: a.hostname, link_url: a.href });
  }, true);
  document.addEventListener('submit', function (e) {
    if (e.target.action && e.target.action.indexOf('app.kit.com/forms/') !== -1)
      window.gtag('event', 'email_signup_submit', { page_path: location.pathname });
  }, true);
  var used = {};
  function calculatorUse(e) {
    if (!/^\/(calculators\/|wellness\/calorie-calculator)/.test(location.pathname)) return;
    var c = e.target.closest && e.target.closest('main input, main select, main .pick button');
    if (!c) return;
    var s = c.closest('section[id]'), name = s ? s.id : location.pathname.split('/').pop().replace('.html', '') || 'calories';
    if (used[name]) return;
    used[name] = 1;
    window.gtag('event', 'calculator_use', { calculator: name });
  }
  document.addEventListener('input', calculatorUse, true);
  document.addEventListener('click', calculatorUse, true);

  function set(v) {
    try { localStorage.setItem(KEY, v); } catch (e) {}
    gtag('consent', 'update', { ad_storage: v, ad_user_data: v, ad_personalization: v, analytics_storage: v });
    dataLayer.push({ event: 'consent_' + v });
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
