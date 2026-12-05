/* Elegant Life · Room Studio
   Relight a real room photo (WebGL), repaint surfaces, add decor, save and share.
   Everything is drawn into one base canvas (photo + paint + decor), then a shader relights it. */
(function () {
  var root = document.getElementById('studio');
  if (!root) return;
  var W = 900, H = 999, BASE = root.getAttribute('data-base') || 'assets/studio/';
  var $ = function (s) { return root.querySelector(s); };
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- rooms: tap points (with outlines), and where the lights are ---------- */
  var ROOMS = {
    bedroom: { name: 'Bedroom', guide: '7-ways-to-style-a-bedroom-for-better-sleep',
      lamps: [[130, 510, .30], [660, 497, .30]], wins: [[190, 0, 540, 410], [830, 40, 900, 520]],
      neon: [[165, 428, 598, 428]],
      hot: [
        { x: 337, y: 461, n: 'Headboard', t: 34, p: [[158,428,602,428,602,492,212,492,205,650,158,650]] },
        { x: 700, y: 880, n: 'Duvet', t: 26, yw: 0, ymin: 108, p: [[222,650,470,630,650,617,800,640,900,688,900,999,300,999,222,850]] },
        { x: 360, y: 880, n: 'Throw', t: 26, yw: 0, ymax: 108, p: [[340,676,420,652,500,640,600,630,700,628,800,632,900,640,900,806,800,776,700,746,600,722,540,732,505,770,484,830,472,900,480,999,290,999,298,900,306,800,322,736]] },
        { x: 450, y: 590, n: 'Pillows', t: 40, p: [[198,496,645,494,652,612,222,650]] },
        { x: 225, y: 180, n: 'Curtains', t: 40, p: [[150,0,302,0,292,400,252,432,150,422],[578,0,782,0,842,320,862,560,722,582,600,440]] },
        { x: 60, y: 150, n: 'Wall', t: 36, p: [[0,0,152,0,155,428,158,650,110,600,0,560]] },
        { x: 135, y: 922, n: 'Rug', t: 42, p: [[70,876,312,868,336,999,58,999]] },
        { x: 100, y: 740, n: 'Nightstand', t: 40, p: [[0,648,226,648,226,852,0,852]] }] },
    living: { name: 'Living room', guide: '7-ways-to-style-a-cream-sofa',
      lamps: [[80, 140, .34], [690, 236, .28]], wins: [[580, 0, 690, 390], [830, 0, 900, 380]],
      neon: [[160, 372, 612, 372]],
      hot: [
        { x: 480, y: 600, n: 'Sofa', t: 40, p: [[28,384,602,380,612,470,622,580,612,682,562,722,232,762,232,842,44,842,28,600]] },
        { x: 382, y: 484, n: 'Sage cushions', t: 30, p: [[150,425,475,405,482,600,175,600]] },
        { x: 135, y: 472, n: 'Dark cushions', t: 30, p: [[60,398,522,394,522,545,60,545]] },
        { x: 202, y: 607, n: 'Throw', t: 40, p: [[18,540,232,538,442,598,442,782,330,762,240,702,60,712,18,640]] },
        { x: 450, y: 832, n: 'Rug', t: 56, p: [[96,852,560,760,572,892,900,892,900,999,80,999]] },
        { x: 225, y: 135, n: 'Wall', t: 34, p: [[150,0,900,0,900,372,150,372]] },
        { x: 67, y: 135, n: 'Lampshade', t: 40, p: [[0,58,162,58,162,232,0,232]] }] },
    bathroom: { name: 'Bathroom', guide: '7-ways-to-make-your-bathroom-look-expensive',
      lamps: [[580, 248, .40], [700, 860, .22]], wins: [[0, 0, 185, 999]],
      neon: [[580, 248, -212, 0]],
      hot: [
        { x: 450, y: 562, n: 'Stone wall', t: 40, p: [[310,0,900,0,900,862,782,802,702,722,310,732]] },
        { x: 337, y: 810, n: 'Bathtub', t: 44, p: [[72,712,782,712,792,862,580,862,570,999,98,999,72,780]] },
        { x: 225, y: 337, n: 'Curtain', t: 40, p: [[184,0,316,0,322,722,184,722]] },
        { x: 385, y: 262, n: 'Mirror frame', t: 36, p: [[362,0,798,0,798,498,362,498]] },
        { x: 675, y: 900, n: 'Towels', t: 40, p: [[568,843,802,843,802,987,568,987]] }] },
    kitchen: { name: 'Kitchen', guide: '7-ways-to-make-your-kitchen-look-expensive',
      lamps: [[215, 240, .30], [400, 258, .30], [545, 268, .30]], wins: [[60, 40, 700, 540]],
      neon: [[4, 928, 866, 928], [0, 590, 760, 590]],
      hot: [
        { x: 225, y: 787, n: 'Island', t: 34, p: [[0,648,122,648,122,732,312,732,312,648,872,640,872,999,0,999]] },
        { x: 810, y: 450, n: 'Cabinets', t: 40, p: [[702,0,900,0,900,862,862,862,862,592,742,586,702,560],[0,584,762,584,762,648,0,648]] },
        { x: 225, y: 663, n: 'Planter', t: 44, p: [[128,598,304,598,298,684,272,722,160,724,132,690]] },
        { x: 202, y: 200, n: 'Pendants', t: 30, p: [[146,70,286,70,292,244,140,244],[336,90,462,90,468,262,330,262],[484,110,598,110,604,274,478,274]] }] }
  };

  /* ---------- light scenes ----------
     amb/ambK: light filling the room; win/winK: light through the windows; lmp/lmpK: lamps;
     neo: neon strength; wb: how much of the photo's own warm cast is removed; k: which light the bulb slider controls */
  var SCENES = [
    { id: 'photo', n: 'As photographed', i: '◐', d: 'The original light of the photo.', amb: 1, ambK: 0, win: 0, lmp: 0, neo: 0, wb: 0, expo: 1 },
    { id: 'day', n: 'Daylight', i: '☀', d: '5600K. True colours: whites stay crisp, greens look fresh. Best for choosing paint.', amb: 1.02, ambK: 5600, win: .55, winK: 6500, lmp: 0, neo: 0, wb: 1, expo: 1.12, k: 'amb' },
    { id: 'golden', n: 'Golden hour', i: '☼', d: 'Low sun through the window. Creams turn honey, wood glows amber.', amb: .62, ambK: 3200, win: 1.5, winK: 2300, rays: .55, lmp: .25, lmpK: 2700, neo: 0, wb: .7, expo: 1.05, k: 'win' },
    { id: 'cool', n: 'Cool white LED', i: '❄', d: '6500K office-style light. Crisp but flat; warm colours lose their glow.', amb: 1.08, ambK: 7600, win: .15, winK: 8000, lmp: 0, neo: 0, wb: 1, expo: 1.08, desat: .06, k: 'amb' },
    { id: 'warm', n: 'Warm bulbs', i: '💡', d: '2700K lamps after dark. Cosy and flattering; blues look darker, whites look cream.', amb: .13, ambK: 3000, win: .06, winK: 11000, lmp: 2.3, lmpK: 2700, neo: 0, wb: .8, expo: 1.05, night: .9, k: 'lmp' },
    { id: 'candle', n: 'Candlelight', i: '🕯', d: '1900K flicker. Deep shadows, everything turns gold. Pure romance.', amb: .06, ambK: 2000, win: .02, winK: 12000, lmp: 1.9, lmpK: 1900, flick: 1, neo: 0, wb: .8, expo: 1, night: .95, k: 'lmp' },
    { id: 'neon', n: 'Neon night', i: '✦', d: 'Pink and blue neon. Whites take on the glow colour; dark colours almost vanish.', amb: .08, ambK: 9000, win: .05, winK: 12000, lmp: 0, neo: 2, neoA: '#ff2bd1', neoB: '#27d9ff', wb: .9, expo: 1.15, night: .9 },
    { id: 'moon', n: 'Moonlight', i: '☾', d: 'Blue night through the window. Colours fade, textures stay.', amb: .07, ambK: 11000, win: .5, winK: 15000, lmp: 0, neo: 0, wb: 1, expo: 1, desat: .4, night: .6 },
    { id: 'party', n: 'Party lights', i: '♫', d: 'Colour-changing lights. Just for fun.', amb: .1, ambK: 8000, win: .03, winK: 12000, lmp: 1.2, lmpK: 0, party: 1, night: .9, neo: 1.6, neoA: '#ff2bd1', neoB: '#27d9ff', wb: .9, expo: 1.15 }
  ];
  var COLORS = [['Sage','#8f9e82'],['Terracotta','#b8674a'],['Midnight Navy','#24304a'],['Blush','#d9a7a0'],['Charcoal','#3b3a3c'],['Mustard','#c9a03a'],['Olive','#6b6a3a'],['Dusty Blue','#7f98ad'],['Cream','#efe4cf'],['Forest','#2f4a3a'],['Plum','#5e3550'],['Caramel','#a7754a']];
  var PALETTES = [['Sage Retreat',['#8f9e82','#efe4cf','#6b6a3a','#c9b79a','#5a4a3a','#a7754a','#2f4a3a','#e9e1d3']],['Terracotta Sunset',['#b8674a','#efe4cf','#c9a03a','#d9a7a0','#6e4a35','#8a5a3c','#3b3a3c','#f3e6d6']],['Midnight Navy',['#24304a','#d8d2c4','#7f98ad','#c9a03a','#3b3a3c','#5a6b82','#efe4cf','#2b2730']],['Blush & Brass',['#d9a7a0','#f4ece4','#c9a03a','#a86b6b','#7a5a50','#efe4cf','#5e3550','#e8d5c8']],['Moody Plum',['#5e3550','#2b2730','#a7754a','#8a6a7a','#3b3a3c','#c9a03a','#d9a7a0','#4a3b45']]];

  /* ---------- decor (original illustrations) ---------- */
  var S = {
    plant: ['Olive tree', 100, 160, '<defs><linearGradient id="p" x1="0" x2="1"><stop offset="0" stop-color="#e9dfcf"/><stop offset="1" stop-color="#b9ab96"/></linearGradient></defs><path d="M50 118 C49 90 52 70 48 40" stroke="#5a4632" stroke-width="3" fill="none"/>' + [[30,40,-30],[66,34,30],[38,58,-20],[64,60,25],[50,24,5],[28,78,-35],[72,80,35],[44,44,-10],[58,48,15],[36,26,-25],[64,20,20]].map(function (a) { return '<ellipse cx="' + a[0] + '" cy="' + a[1] + '" rx="15" ry="6" fill="#7d8f6a" transform="rotate(' + a[2] + ' ' + a[0] + ' ' + a[1] + ')"/><ellipse cx="' + (a[0] + 3) + '" cy="' + (a[1] - 2) + '" rx="10" ry="3.5" fill="#9aad85" transform="rotate(' + a[2] + ' ' + a[0] + ' ' + a[1] + ')"/>'; }).join('') + '<path d="M28 116h44l-5 40H33z" fill="url(#p)"/><rect x="25" y="112" width="50" height="8" rx="3" fill="#d6c9b5"/>'],
    mirror: ['Brass mirror', 100, 100, '<defs><linearGradient id="m" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4d892"/><stop offset=".5" stop-color="#b8893f"/><stop offset="1" stop-color="#f0cf80"/></linearGradient><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#dfe6ea"/><stop offset=".55" stop-color="#9aa8b0"/><stop offset="1" stop-color="#c7d0d4"/></linearGradient></defs><circle cx="50" cy="50" r="48" fill="url(#m)"/><circle cx="50" cy="50" r="41" fill="url(#g)"/><path d="M25 32 L38 20" stroke="#fff" stroke-opacity=".6" stroke-width="4" stroke-linecap="round"/>'],
    art: ['Arch art', 80, 100, '<rect width="80" height="100" fill="#c9a96e"/><rect x="5" y="5" width="70" height="90" fill="#f1e8da"/><path d="M18 80V50a14 14 0 0 1 28 0v30z" fill="#b8674a"/><path d="M36 80V58a12 12 0 0 1 24 0v22z" fill="#8f9e82"/><circle cx="56" cy="28" r="8" fill="#d9a7a0"/><path d="M14 80h52" stroke="#3b3a3c" stroke-width="1.4"/>'],
    lamp: ['Floor lamp', 100, 160, '<defs><linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="#f7ecd6"/><stop offset="1" stop-color="#d8c6a4"/></linearGradient></defs><path d="M30 14h40l10 34H20z" fill="url(#l)"/><path d="M50 48v104" stroke="#b8893f" stroke-width="3"/><ellipse cx="50" cy="154" rx="16" ry="4" fill="#9c7432"/>'],
    cushion: ['Velvet cushion', 100, 80, '<defs><radialGradient id="c" cx=".4" cy=".35"><stop offset="0" stop-color="#9aab8a"/><stop offset="1" stop-color="#5f7057"/></radialGradient></defs><path d="M8 12 Q50 2 92 12 Q100 40 92 68 Q50 78 8 68 Q0 40 8 12z" fill="url(#c)"/><path d="M20 20 Q50 14 80 20" stroke="#fff" stroke-opacity=".18" stroke-width="3" fill="none"/>'],
    vase: ['Vase & stems', 60, 120, '<path d="M30 70 C28 40 18 22 10 6 M30 70 C32 42 40 24 50 10 M30 70 C30 46 30 30 31 4" stroke="#6b5440" stroke-width="1.6" fill="none"/>' + [[12,10],[16,22],[48,14],[42,26],[31,8],[29,22]].map(function (a) { return '<circle cx="' + a[0] + '" cy="' + a[1] + '" r="3" fill="#cf9d6a"/>'; }).join('') + '<path d="M22 70h16c8 10 12 22 10 34-2 10-8 14-18 14s-16-4-18-14c-2-12 2-24 10-34z" fill="#e8dfd0"/>'],
    candles: ['Candles', 90, 70, [[20,30,40],[45,18,52],[70,36,34]].map(function (a) { return '<ellipse cx="' + a[0] + '" cy="' + (a[1] - 8) + '" rx="3" ry="7" fill="#ffd27a"/><rect x="' + (a[0] - 10) + '" y="' + a[1] + '" width="20" height="' + a[2] + '" rx="3" fill="#f3ead9"/>'; }).join('') + '<rect x="4" y="66" width="82" height="4" rx="2" fill="#b8893f"/>'],
    rug: ['Jute rug', 200, 90, '<ellipse cx="100" cy="45" rx="98" ry="43" fill="#b99a6c"/>' + [34,26,18,10].map(function (r, i) { return '<ellipse cx="100" cy="45" rx="' + r * 2.6 + '" ry="' + r + '" fill="none" stroke="' + (i % 2 ? '#a6865a' : '#ccb084') + '" stroke-width="3"/>'; }).join('')],
    pendant: ['Pendant', 60, 120, '<defs><linearGradient id="pd" x1="0" x2="1"><stop offset="0" stop-color="#f4d892"/><stop offset=".5" stop-color="#a7782f"/><stop offset="1" stop-color="#e8c27e"/></linearGradient></defs><path d="M30 0v62" stroke="#3b3a3c" stroke-width="1.5"/><path d="M8 92 Q8 62 30 62 Q52 62 52 92z" fill="url(#pd)"/><ellipse cx="30" cy="93" rx="10" ry="3" fill="#fff4d6"/>'],
    books: ['Book stack', 100, 50, '<rect x="10" y="34" width="80" height="14" rx="2" fill="#efe4cf"/><rect x="14" y="20" width="70" height="14" rx="2" fill="#8f9e82"/><rect x="8" y="6" width="74" height="14" rx="2" fill="#24304a"/><path d="M14 41h70M20 27h58M14 13h62" stroke="#c9a03a" stroke-width="1"/>']
  };
  var SIZE = { plant: .26, mirror: .26, art: .2, lamp: .3, cushion: .17, vase: .12, candles: .16, rug: .6, pendant: .13, books: .17 };
  var SPOT = { rug: [.5, .86], lamp: [.82, .58], plant: [.14, .66], pendant: [.5, .12], mirror: [.5, .28], art: [.5, .3] };
  function svgURL(k) { var s = S[k]; return 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + s[1] + ' ' + s[2] + '" width="' + s[1] * 4 + '" height="' + s[2] * 4 + '">' + s[3] + '</svg>'); }
  var svgImg = {};

  /* ---------- state ---------- */
  var room = 'bedroom', mode = 'light', color = COLORS[0][1], cname = COLORS[0][0], sel = null, sid = 1;
  var data = {}, scene = SCENES[0], kelvin = null, bright = 1, split = 0, touched = false;
  var stage = $('.rs-stage'), glc = $('#rs-gl'), toastEl = $('.rs-toast');
  var base = document.createElement('canvas'); base.width = W; base.height = H;
  var bx = base.getContext('2d', { willReadFrequently: true });
  var paintCache = bx.createImageData(W, H);
  function D() { return data[room]; }
  function toast(t) { toastEl.textContent = t; toastEl.classList.add('on'); clearTimeout(toast.t); toast.t = setTimeout(function () { toastEl.classList.remove('on'); }, 2400); }
  function hex(h) { return [1, 3, 5].map(function (i) { return parseInt(h.slice(i, i + 2), 16); }); }
  function snap() { var d = D(); d.undo.push({ regions: d.regions.slice(), stickers: d.stickers.map(function (s) { return Object.assign({}, s); }) }); if (d.undo.length > 40) d.undo.shift(); $('#rs-undo').disabled = false; }

  /* ---------- image analysis ---------- */
  function ycc(r, g, b) { return [.299 * r + .587 * g + .114 * b, -.169 * r - .331 * g + .5 * b, .5 * r - .419 * g - .081 * b]; }
  function boxBlur(src, r) {
    var n = W * H, a = new Float32Array(n * 3), b = new Float32Array(n * 3), i;
    for (i = 0; i < n; i++) { a[i * 3] = src[i * 4]; a[i * 3 + 1] = src[i * 4 + 1]; a[i * 3 + 2] = src[i * 4 + 2]; }
    function pass(inp, out, hz) {
      var L = hz ? W : H, M = hz ? H : W;
      for (var m = 0; m < M; m++) for (var c = 0; c < 3; c++) {
        var s = 0, cnt = 0, t;
        var idx = function (t) { return (hz ? (m * W + t) : (t * W + m)) * 3 + c; };
        for (t = -r; t <= r; t++) if (t >= 0 && t < L) { s += inp[idx(t)]; cnt++; }
        for (t = 0; t < L; t++) { out[idx(t)] = s / cnt; var o = t - r, ii = t + r + 1; if (o >= 0) { s -= inp[idx(o)]; cnt--; } if (ii < L) { s += inp[idx(ii)]; cnt++; } }
      }
    }
    pass(a, b, true); pass(b, a, false); return a;
  }
  function buildPatches(L, O) {
    var n = W * H, id = new Int32Array(n), max = 0, i;
    for (i = 0; i < n; i++) { var v = L[i * 4] + L[i * 4 + 1] * 256; id[i] = v; if (v > max) max = v; }
    var N = max + 1, sum = new Float64Array(N * 3), cnt = new Float64Array(N), nb = [];
    for (i = 0; i < N; i++) nb.push({});
    for (i = 0; i < n; i++) {
      var p = id[i], q = ycc(O[i * 4], O[i * 4 + 1], O[i * 4 + 2]); sum[p * 3] += q[0]; sum[p * 3 + 1] += q[1]; sum[p * 3 + 2] += q[2]; cnt[p]++;
      var x = i % W; if (x < W - 1 && id[i + 1] !== p) { nb[p][id[i + 1]] = 1; nb[id[i + 1]][p] = 1; } if (i < n - W && id[i + W] !== p) { nb[p][id[i + W]] = 1; nb[id[i + W]][p] = 1; }
    }
    var mean = new Float32Array(N * 3); for (p = 0; p < N; p++) for (var c = 0; c < 3; c++) mean[p * 3 + c] = cnt[p] ? sum[p * 3 + c] / cnt[p] : 0;
    return { id: id, mean: mean, cnt: cnt, nb: nb.map(function (o) { return Object.keys(o).map(Number); }), N: N };
  }
  function maskBlur(m, r) {
    var n = W * H, a = new Float32Array(n), b = new Float32Array(n), x, y, s, o, i;
    for (i = 0; i < n; i++) a[i] = m[i];
    for (y = 0; y < H; y++) { s = 0; for (x = -r; x <= r; x++) if (x >= 0 && x < W) s += a[y * W + x]; for (x = 0; x < W; x++) { b[y * W + x] = s / (2 * r + 1); o = x - r; i = x + r + 1; if (o >= 0) s -= a[y * W + o]; if (i < W) s += a[y * W + i]; } }
    for (x = 0; x < W; x++) { s = 0; for (y = -r; y <= r; y++) if (y >= 0 && y < H) s += b[y * W + x]; for (y = 0; y < H; y++) { a[y * W + x] = s / (2 * r + 1); o = y - r; i = y + r + 1; if (o >= 0) s -= b[o * W + x]; if (i < H) s += b[i * W + x]; } }
    return a;
  }
  function fillHoles(bin, maxSize) {
    var n = W * H, lab = new Int32Array(n), st = new Int32Array(n), id = 0;
    for (var s = 0; s < n; s++) {
      if (bin[s] || lab[s]) continue; id++; var sp = 0, sz = 0, edge = false, list = []; st[sp++] = s; lab[s] = id;
      while (sp) {
        var i = st[--sp]; sz++; if (sz <= maxSize) list.push(i); var x = i % W, y = (i / W) | 0;
        if (x === 0 || y === 0 || x === W - 1 || y === H - 1) edge = true;
        var ks = [x > 0 ? i - 1 : -1, x < W - 1 ? i + 1 : -1, y > 0 ? i - W : -1, y < H - 1 ? i + W : -1];
        for (var k = 0; k < 4; k++) { var j = ks[k]; if (j >= 0 && !bin[j] && !lab[j]) { lab[j] = id; st[sp++] = j; } }
      }
      if (!edge && sz <= maxSize) for (var q = 0; q < list.length; q++) bin[list[q]] = 1;
    }
  }
  function polyMask(polys) {
    var c = document.createElement('canvas'); c.width = W; c.height = H; var x = c.getContext('2d'); x.fillStyle = '#fff';
    polys.forEach(function (p) { x.beginPath(); for (var i = 0; i < p.length; i += 2) x[i ? 'lineTo' : 'moveTo'](p[i], p[i + 1]); x.closePath(); x.fill(); });
    var d = x.getImageData(0, 0, W, H).data, m = new Uint8Array(W * H); for (var i = 0; i < m.length; i++) m[i] = d[i * 4 + 3] > 127 ? 1 : 0; return m;
  }
  function finish(bin, r) { var n = W * H, f = maskBlur(bin, r), out = new Uint8Array(n), area = 0; for (var i = 0; i < n; i++) { out[i] = Math.round(Math.min(1, f[i]) * 255); if (bin[i]) area++; } return { mask: out, area: area / n }; }
  function hotFill(h) {
    var P = D().sp; if (!P) return null;
    var n = W * H, inn = polyMask(h.p), i, p;
    if (h.ex) { var ex = polyMask(h.ex); for (i = 0; i < n; i++) if (ex[i]) inn[i] = 0; }
    var inC = new Float64Array(P.N); for (i = 0; i < n; i++) if (inn[i]) inC[P.id[i]]++;
    var s = P.id[h.y * W + h.x], M = P.mean, TS = h.t * h.t, yw = h.yw == null ? .3 : h.yw, y0 = h.ymin || 0, y1 = h.ymax || 999, take = new Uint8Array(P.N);
    for (p = 0; p < P.N; p++) if (P.cnt[p] && inC[p] / P.cnt[p] >= .5 && M[p * 3] >= y0 && M[p * 3] <= y1) { var dy = (M[p * 3] - M[s * 3]) * yw, db = M[p * 3 + 1] - M[s * 3 + 1], dr = M[p * 3 + 2] - M[s * 3 + 2]; if (dy * dy + (db * db + dr * dr) * 2 < TS) take[p] = 1; }
    var bin = new Uint8Array(n), sy = 0, sc = 0; for (p = 0; p < P.N; p++) if (take[p]) { sy += M[p * 3] * P.cnt[p]; sc += P.cnt[p]; }
    for (i = 0; i < n; i++) if (take[P.id[i]]) bin[i] = 1;
    fillHoles(bin, n * .002); var r = finish(bin, 2); r.seedY = sc ? sy / sc : (M[s * 3] || 1); return r;
  }
  function tapFill(px, py, tol) {
    var P = D().sp; if (!P) return null;
    var n = W * H, s = P.id[py * W + px], M = P.mean, TS = Math.pow(tol * 1.5, 2), TL = Math.pow(tol * .5, 2);
    function dd(a, b, w) { var dy = (M[a * 3] - M[b * 3]) * w, db = M[a * 3 + 1] - M[b * 3 + 1], dr = M[a * 3 + 2] - M[b * 3 + 2]; return dy * dy + (db * db + dr * dr) * 2; }
    var take = new Uint8Array(P.N), q = [s]; take[s] = 1;
    while (q.length) { var a = q.pop(), nb = P.nb[a]; for (var k = 0; k < nb.length; k++) { var b = nb[k]; if (!take[b] && dd(b, s, .3) < TS && dd(b, a, .6) < TL) { take[b] = 1; q.push(b); } } }
    var bin = new Uint8Array(n), sy = 0, sc = 0, p; for (p = 0; p < P.N; p++) if (take[p]) { sy += M[p * 3] * P.cnt[p]; sc += P.cnt[p]; }
    for (var i = 0; i < n; i++) if (take[P.id[i]]) bin[i] = 1;
    fillHoles(bin, n * .003); var r = finish(bin, 2); r.seedY = sc ? sy / sc : (M[s * 3] || 1); return r;
  }

  /* ---------- loading ---------- */
  function img(src) { return new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = no; i.src = src; }); }
  function loadRoom(k) {
    if (data[k]) return Promise.resolve();
    return Promise.all([img(BASE + k + '.jpg'), img(BASE + k + '-sp.png').catch(function () { return null; })]).then(function (r) {
      var c = document.createElement('canvas'); c.width = W; c.height = H; var x = c.getContext('2d', { willReadFrequently: true });
      x.drawImage(r[0], 0, 0, W, H); var orig = x.getImageData(0, 0, W, H), O = orig.data, sr = 0, sg = 0, sb = 0, i;
      for (i = 0; i < O.length; i += 16) { sr += Math.pow(O[i] / 255, 2.2); sg += Math.pow(O[i + 1] / 255, 2.2); sb += Math.pow(O[i + 2] / 255, 2.2); }
      var lum = .2126 * sr + .7152 * sg + .0722 * sb;
      var d = data[k] = { orig: orig, regions: [], stickers: [], undo: [], wb: [sr / lum, sg / lum, sb / lum] };
      if (r[1]) { x.clearRect(0, 0, W, H); x.drawImage(r[1], 0, 0, W, H); d.sp = buildPatches(x.getImageData(0, 0, W, H).data, O); }
    });
  }

  /* ---------- compose photo + paint + decor into the base canvas ---------- */
  function composePaint() {
    var d = D(), O = d.orig.data, P = paintCache.data; P.set(O);
    d.regions.forEach(function (r) {
      var c = hex(r.color), M = r.mask, sy = r.seedY;
      for (var i = 0, j = 0; i < M.length; i++, j += 4) {
        var a = M[i]; if (!a) continue;
        var y = .299 * O[j] + .587 * O[j + 1] + .114 * O[j + 2], k = y / sy; k = k < .15 ? .15 : k > 1.7 ? 1.7 : k; var A = a / 255;
        P[j] = P[j] * (1 - A) + Math.min(255, c[0] * k) * A; P[j + 1] = P[j + 1] * (1 - A) + Math.min(255, c[1] * k) * A; P[j + 2] = P[j + 2] * (1 - A) + Math.min(255, c[2] * k) * A;
      }
    });
    composeDecor();
  }
  function composeDecor() {
    bx.putImageData(paintCache, 0, 0);
    D().stickers.forEach(function (s) {
      var sv = S[s.k], pw = s.w * W, ph = pw * sv[2] / sv[1]; bx.save(); bx.translate(s.x * W, s.y * H); bx.rotate(s.r * Math.PI / 180);
      bx.shadowColor = 'rgba(0,0,0,.45)'; bx.shadowBlur = 18; bx.shadowOffsetY = 10; if (svgImg[s.k].complete) bx.drawImage(svgImg[s.k], -pw / 2, -ph / 2, pw, ph); bx.restore();
    });
    upload();
  }

  /* ---------- WebGL relighting ---------- */
  var gl = null, prog, U = {}, tex;
  var VS = 'attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}';
  var FS = [
    'precision highp float;varying vec2 v;uniform sampler2D tex;',
    'uniform float amb,win,lmp,neo,rays,desat,wbAmt,expo,split,t,flick,isPhoto,night;',
    'uniform vec3 ambC,winC,lmpC,neoA,neoB,wb;uniform vec4 L[4];uniform vec4 Wn[2];uniform vec4 N[2];',
    'vec2 segD(vec2 p,vec4 s){if(s.z<0.){vec2 q=p-s.xy;return vec2(abs(length(q)+s.z),.5+.5*sin(atan(q.y,q.x)));}',
    ' vec2 pa=p-s.xy,ba=s.zw-s.xy;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return vec2(length(pa-ba*h),h);}',
    'float rectD(vec2 p,vec4 r){vec2 c=(r.xy+r.zw)*.5,e=(r.zw-r.xy)*.5;vec2 d=abs(p-c)-e;return length(max(d,0.));}',
    'vec3 soft(vec3 c){vec3 o=max(c-.78,0.);return min(c,.78)+o/(1.+o/.22);}',
    'void main(){vec3 c=texture2D(tex,v).rgb;',
    ' if(isPhoto>.5||v.x<split){gl_FragColor=vec4(c,1.);return;}',
    ' vec3 lin=pow(c,vec3(2.2));vec3 n=mix(lin,lin/wb,wbAmt);vec2 p=vec2(v.x*.9009,v.y);',
    ' vec3 Lt=ambC*amb;vec3 glow=vec3(0.);',
    ' float ws=0.,inW=0.;for(int i=0;i<2;i++){if(Wn[i].z>0.){float d=rectD(p,Wn[i]);ws+=exp(-d*5.)*.7+exp(-d*1.6)*.3;inW=max(inW,smoothstep(.012,0.,d));}}',
    ' float ray=0.;if(rays>0.){float a=dot(p,normalize(vec2(.55,1.)));ray=pow(.5+.5*sin(a*46.+sin(p.x*9.)*1.5),5.)*smoothstep(.95,.15,p.y);}',
    ' Lt+=winC*(win*ws+rays*ray*ws*1.4);',
    ' float near=0.;for(int i=0;i<4;i++){if(L[i].z>0.){float d=length(p-L[i].xy),r=L[i].z;float f=exp(-d*d/(r*r))*.9+.12/(1.+d*d/(r*r)*4.);near=max(near,exp(-d*d/(r*r*.035)));',
    '  float fl=1.+flick*(.09*sin(t*13.+float(i)*2.1)+.06*sin(t*29.7+float(i)));vec3 lc=lmpC;',
    '  Lt+=lc*lmp*f*fl*L[i].w;glow+=lc*lmp*fl*L[i].w*(exp(-d*d/(r*r*.035))*.55+exp(-d*d/(r*r*.2))*.12);}}',
    ' for(int i=0;i<2;i++){if(N[i].x+N[i].y+abs(N[i].z)>0.){vec2 sd=segD(p,N[i]);float d=sd.x;vec3 nc=mix(neoA,neoB,sd.y);',
    '  Lt+=nc*neo*(exp(-d*d/.02)*.9+exp(-d*d/.0016)*.6);glow+=nc*neo*(exp(-d*d/.00004)*1.6+exp(-d*d/.0005)*.5)+vec3(1.)*neo*exp(-d*d/.000009)*.8;}}',
    ' float lu=dot(c,vec3(.3,.59,.11));n*=mix(vec3(1.),vec3(.03,.045,.1),night*inW*smoothstep(.22,.62,lu)*(1.-near));\n vec3 col=n*Lt*expo+glow*.6;float y=dot(col,vec3(.2126,.7152,.0722));col=mix(col,vec3(y),desat);',
    ' col=soft(col);gl_FragColor=vec4(pow(clamp(col,0.,1.),vec3(1./2.2)),1.);}'
  ].join('\n');
  function initGL() {
    try { gl = glc.getContext('webgl', { preserveDrawingBuffer: true, antialias: false }); } catch (e) { gl = null; }
    if (!gl) return false;
    function sh(t, s) { var o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); return o; }
    try { prog = gl.createProgram(); gl.attachShader(prog, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(prog); if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw new Error('link'); }
    catch (e) { console.warn('Room Studio lighting unavailable', e); gl = null; return false; }
    gl.useProgram(prog);
    var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
    var al = gl.getAttribLocation(prog, 'a'); gl.enableVertexAttribArray(al); gl.vertexAttribPointer(al, 2, gl.FLOAT, false, 0, 0);
    tex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, tex);
    [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T].forEach(function (p) { gl.texParameteri(gl.TEXTURE_2D, p, gl.CLAMP_TO_EDGE); });
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    'tex amb win lmp neo rays desat wbAmt expo split t flick isPhoto night ambC winC lmpC neoA neoB wb L Wn N'.split(' ').forEach(function (k) { U[k] = gl.getUniformLocation(prog, k); });
    gl.viewport(0, 0, W, H); return true;
  }
  function upload() { if (gl) { gl.bindTexture(gl.TEXTURE_2D, tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, base); } else { glc.getContext('2d').drawImage(base, 0, 0); } kick(); }

  /* colour of a light at a temperature, as linear RGB with luminance 1 */
  function kRGB(k) {
    var t = k / 100, r, g, b;
    r = t <= 66 ? 255 : 329.7 * Math.pow(t - 60, -.1332);
    g = t <= 66 ? 99.47 * Math.log(t) - 161.12 : 288.12 * Math.pow(t - 60, -.0755);
    b = t >= 66 ? 255 : t <= 19 ? 0 : 138.52 * Math.log(t - 10) - 305.04;
    var c = [r, g, b].map(function (v) { return Math.pow(Math.max(0, Math.min(255, v)) / 255, 2.2); });
    var l = .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; return c.map(function (v) { return v / l; });
  }
  function hRGB(h) { var c = hex(h).map(function (v) { return Math.pow(v / 255, 2.2); }); var l = .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; return c.map(function (v) { return v / Math.max(l, .05) * .6; }); }
  function hsl(hu) { var f = function (n) { var k = (n + hu / 30) % 12; return .5 - .5 * Math.max(-1, Math.min(k - 3, 9 - k, 1)); }; var c = [f(0), f(8), f(4)].map(function (v) { return Math.pow(v, 2.2); }); var l = .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; return c.map(function (v) { return v / Math.max(l, .05) * .6; }); }

  /* smooth transition between scenes: every number eases towards the target */
  var cur = null, raf = 0, t0 = performance.now();
  function target() {
    var s = scene, r = ROOMS[room], k = kelvin;
    var o = { amb: s.amb, win: s.win || 0, lmp: s.lmp || 0, neo: s.neo || 0, rays: s.rays || 0, desat: s.desat || 0, wbAmt: s.wb || 0, expo: (s.expo || 1) * bright, flick: s.flick || 0, night: s.night || 0,
      ambC: s.ambK ? kRGB(s.k === 'amb' && k ? k : s.ambK) : [1, 1, 1], winC: kRGB(s.k === 'win' && k ? k : s.winK || 6500), lmpC: kRGB(s.k === 'lmp' && k ? k : s.lmpK || 2700),
      neoA: hRGB(s.neoA || '#ff2bd1'), neoB: hRGB(s.neoB || '#27d9ff'), isPhoto: s.id === 'photo' ? 1 : 0 };
    if (s.id === 'photo') { o.expo = bright; o.wbAmt = 0; }
    return o;
  }
  function lerp(a, b, f) { if (Array.isArray(a)) return a.map(function (v, i) { return v + (b[i] - v) * f; }); return a + (b - a) * f; }
  function kick() { if (!raf) raf = requestAnimationFrame(frame); }
  var visible = true;
  function frame(now) {
    raf = 0; if (!D()) return;
    var tg = target(), moving = false;
    if (!cur || reduce) cur = tg; else for (var k in tg) { var nv = lerp(cur[k], tg[k], .12); if (Math.abs((Array.isArray(nv) ? nv[0] + nv[1] : nv) - (Array.isArray(tg[k]) ? tg[k][0] + tg[k][1] : tg[k])) > .002) moving = true; else nv = tg[k]; cur[k] = nv; }
    cur.isPhoto = tg.isPhoto && !moving ? 1 : 0;
    var t = (now - t0) / 1000;
    if (scene.party) { cur.lmpC = hsl((t * 60) % 360); cur.neoA = hsl((t * 80) % 360); cur.neoB = hsl((t * 80 + 160) % 360); }
    draw(cur, t);
    if ((moving || scene.flick || scene.party) && visible) kick();
  }
  function draw(c, t) {
    if (!gl) return;
    var r = ROOMS[room], d = D();
    gl.uniform1i(U.tex, 0);
    ['amb', 'win', 'lmp', 'neo', 'rays', 'desat', 'wbAmt', 'expo', 'flick', 'isPhoto', 'night'].forEach(function (k) { gl.uniform1f(U[k], c[k]); });
    gl.uniform1f(U.split, split); gl.uniform1f(U.t, t);
    ['ambC', 'winC', 'lmpC', 'neoA', 'neoB'].forEach(function (k) { gl.uniform3fv(U[k], c[k]); });
    gl.uniform3fv(U.wb, d.wb);
    var L = new Float32Array(16), i; r.lamps.forEach(function (l, j) { L.set([l[0] / H, l[1] / H, l[2], 1], j * 4); }); gl.uniform4fv(U.L, L);
    var Wn = new Float32Array(8); r.wins.forEach(function (w, j) { Wn.set([w[0] / H, w[1] / H, w[2] / H, w[3] / H], j * 4); }); gl.uniform4fv(U.Wn, Wn);
    var N = new Float32Array(8); r.neon.forEach(function (s, j) { N.set(s[2] < 0 ? [s[0] / H, s[1] / H, s[2] / H, 0] : [s[0] / H, s[1] / H, s[2] / H, s[3] / H], j * 4); }); gl.uniform4fv(U.N, N);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
  }

  /* ---------- painting ---------- */
  function paintAt(px, py, hot) {
    var d = D(); if (!d.sp) { toast('Painting is still loading…'); return; }
    px = Math.max(0, Math.min(W - 1, px | 0)); py = Math.max(0, Math.min(H - 1, py | 0));
    for (var i = d.regions.length - 1; i >= 0; i--) if (hot ? d.regions[i].name === hot.n : d.regions[i].mask[py * W + px] > 140) {
      snap(); var o = d.regions[i]; d.regions[i] = Object.assign({}, o, { color: color }); composePaint(); toast(cname + ' · ' + (o.name || 'this area')); return;
    }
    var r = hot ? hotFill(hot) : tapFill(px, py, +$('#rs-tol').value);
    if (!r || r.area < .0005) { toast('Too small to paint. Try a bigger area.'); return; }
    if (r.area > .55) { toast('That spilled too far. Lower Spread and try again.'); return; }
    snap(); r.color = color; r.name = hot ? hot.n : ''; d.regions.push(r); composePaint();
    toast(cname + (r.name ? ' · ' + r.name : ''));
  }
  function toImg(e) { var b = stage.getBoundingClientRect(); return [(e.clientX - b.left) / b.width * W, (e.clientY - b.top) / b.height * H]; }
  var down = null;
  stage.addEventListener('pointerdown', function (e) { if (e.target.closest('.rs-stk,.rs-hot,.rs-split')) return; down = { x: e.clientX, y: e.clientY }; if (mode === 'decor') select(null); });
  stage.addEventListener('pointerup', function (e) {
    if (!down || e.target.closest('.rs-stk,.rs-hot,.rs-split')) return; var mv = Math.hypot(e.clientX - down.x, e.clientY - down.y); down = null; if (mv > 8) return;
    if (mode === 'paint') { var p = toImg(e); paintAt(p[0], p[1]); } else if (mode === 'light') { stopTour(); setScene(SCENES[(SCENES.indexOf(scene) + 1) % SCENES.length]); }
  });
  function drawHots() {
    var h = $('.rs-hots'); h.innerHTML = '';
    ROOMS[room].hot.forEach(function (p) {
      var b = document.createElement('button'); b.className = 'rs-hot'; b.type = 'button'; b.style.left = p.x / W * 100 + '%'; b.style.top = p.y / H * 100 + '%';
      b.setAttribute('aria-label', 'Paint the ' + p.n.toLowerCase()); b.innerHTML = '<span>' + p.n + '</span>';
      b.addEventListener('click', function () { paintAt(p.x, p.y, p); }); h.appendChild(b);
    });
  }

  /* ---------- decor ---------- */
  function drawStickers() { var L = $('.rs-stks'); L.innerHTML = ''; D().stickers.forEach(function (s) { L.appendChild(stEl(s)); }); }
  function place(e, s) { var sv = S[s.k]; e.style.left = s.x * 100 + '%'; e.style.top = s.y * 100 + '%'; e.style.width = s.w * 100 + '%'; e.style.aspectRatio = sv[1] + '/' + sv[2]; e.style.transform = 'translate(-50%,-50%) rotate(' + s.r + 'deg)'; }
  function stEl(s) {
    var e = document.createElement('div'), nm = S[s.k][0]; e.className = 'rs-stk' + (sel === s.id ? ' sel' : ''); e.dataset.id = s.id; place(e, s);
    e.innerHTML = '<button type="button" class="x" aria-label="Remove ' + nm + '">×</button><button type="button" class="h" aria-label="Resize or turn ' + nm + '">⤡</button>';
    e.addEventListener('pointerdown', function (ev) {
      if (mode !== 'decor') setMode('decor'); ev.stopPropagation(); select(s.id);
      if (ev.target.closest('.x')) { snap(); D().stickers = D().stickers.filter(function (t) { return t.id !== s.id; }); sel = null; drawStickers(); composeDecor(); return; }
      snap(); var b = stage.getBoundingClientRect(); e.setPointerCapture(ev.pointerId);
      if (ev.target.closest('.h')) {
        var cx = b.left + s.x * b.width, cy = b.top + s.y * b.height, d0 = Math.hypot(ev.clientX - cx, ev.clientY - cy), a0 = Math.atan2(ev.clientY - cy, ev.clientX - cx), w0 = s.w, r0 = s.r;
        e.onpointermove = function (m) { s.w = Math.max(.05, Math.min(1.2, w0 * Math.hypot(m.clientX - cx, m.clientY - cy) / d0)); s.r = r0 + (Math.atan2(m.clientY - cy, m.clientX - cx) - a0) * 180 / Math.PI; place(e, s); composeDecor(); };
      } else {
        var sx = ev.clientX, sy = ev.clientY, x0 = s.x, y0 = s.y;
        e.onpointermove = function (m) { s.x = Math.max(0, Math.min(1, x0 + (m.clientX - sx) / b.width)); s.y = Math.max(0, Math.min(1, y0 + (m.clientY - sy) / b.height)); place(e, s); composeDecor(); };
      }
      e.onpointerup = e.onpointercancel = function () { e.onpointermove = null; };
    });
    return e;
  }
  function select(id) { sel = id; root.querySelectorAll('.rs-stk').forEach(function (e) { e.classList.toggle('sel', +e.dataset.id === id); }); }
  function addSticker(k) { snap(); var sp = SPOT[k] || [.5, .55], s = { id: sid++, k: k, x: sp[0], y: sp[1], w: SIZE[k], r: 0 }; D().stickers.push(s); sel = s.id; drawStickers(); composeDecor(); toast(S[k][0] + ' added. Drag it into place.'); }

  /* ---------- light controls ---------- */
  var tour = null;
  function setScene(s, quiet) {
    scene = s; kelvin = null;
    root.querySelectorAll('.rs-scene').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.id === s.id)); });
    var kb = $('#rs-k'), kw = $('.rs-kwrap');
    if (s.k) { var v = s.k === 'amb' ? s.ambK : s.k === 'win' ? s.winK : s.lmpK; kb.value = v; kw.hidden = false; kLabel(v); } else kw.hidden = true;
    $('.rs-desc').innerHTML = '<b>' + s.i + ' ' + s.n + '</b>' + s.d;
    $('.rs-badge').textContent = s.n;
    var act = root.querySelector('.rs-scene[aria-pressed=true]'); if (act && !quiet) act.scrollIntoView({ block: 'nearest', inline: 'center', behavior: reduce ? 'auto' : 'smooth' });
    kick();
  }
  function kLabel(v) { var n = v < 2200 ? 'Candle' : v < 3100 ? 'Warm white' : v < 4300 ? 'Neutral white' : v < 5800 ? 'Daylight' : v < 7500 ? 'Cool white' : 'Blue sky'; $('.rs-kval').textContent = v + 'K · ' + n; }
  function stopTour() { if (tour) { clearInterval(tour); tour = null; root.classList.remove('touring'); } touched = true; }
  function startTour() {
    if (touched || reduce || tour) return; var seq = ['day', 'golden', 'warm', 'neon', 'candle', 'cool', 'moon', 'photo'], i = 0; root.classList.add('touring');
    tour = setInterval(function () { if (!visible) return; var s = SCENES.filter(function (x) { return x.id === seq[i % seq.length]; })[0]; setScene(s, true); i++; if (i > seq.length) stopTour(); }, 2600);
    setScene(SCENES[1], true); i = 1;
  }

  /* ---------- modes, rooms, actions ---------- */
  function setMode(m) {
    mode = m; root.querySelectorAll('.rs-tab').forEach(function (t) { t.setAttribute('aria-selected', String(t.dataset.mode === m)); });
    ['light', 'paint', 'decor'].forEach(function (p) { $('#rs-p-' + p).hidden = p !== m; });
    stage.classList.toggle('painting', m === 'paint'); stage.classList.toggle('decor', m === 'decor'); if (m !== 'decor') select(null);
  }
  function go(k) {
    room = k; sel = null; root.querySelectorAll('.rs-room').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.k === k)); });
    stage.classList.add('loading');
    return loadRoom(k).then(function () {
      stage.classList.remove('loading'); drawHots(); drawStickers(); composePaint(); $('#rs-undo').disabled = !D().undo.length;
      $('.rs-guide').href = 'guides/' + ROOMS[k].guide + '.html';
    }).catch(function () { stage.classList.remove('loading'); toast('Could not load this room.'); });
  }
  function build() {
    var sc = $('.rs-scenes');
    SCENES.forEach(function (s) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'rs-scene'; b.dataset.id = s.id; b.setAttribute('aria-pressed', 'false');
      b.innerHTML = '<i aria-hidden="true">' + s.i + '</i><span>' + s.n + '</span>';
      b.addEventListener('click', function () { stopTour(); setScene(s); }); sc.appendChild(b);
    });
    $('#rs-k').addEventListener('input', function (e) { stopTour(); kelvin = +e.target.value; kLabel(kelvin); kick(); });
    $('#rs-b').addEventListener('input', function (e) { stopTour(); bright = +e.target.value / 100; kick(); });
    var sw = $('.rs-sw');
    COLORS.forEach(function (c, i) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'rs-swatch'; b.style.background = c[1]; b.setAttribute('aria-label', c[0]); b.setAttribute('aria-pressed', String(i === 0));
      b.addEventListener('click', function () { color = c[1]; cname = c[0]; sw.querySelectorAll('.rs-swatch').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); }); $('.rs-cname').textContent = c[0]; });
      sw.appendChild(b);
    });
    $('#rs-custom').addEventListener('input', function (e) { color = e.target.value; cname = 'Your colour'; sw.querySelectorAll('.rs-swatch').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); }); $('.rs-cname').textContent = 'Your colour'; });
    var tray = $('.rs-tray');
    Object.keys(S).forEach(function (k) {
      svgImg[k] = new Image(); svgImg[k].onload = function () { if (D() && D().stickers.length) composeDecor(); }; svgImg[k].src = svgURL(k);
      var b = document.createElement('button'); b.type = 'button'; b.className = 'rs-item'; b.setAttribute('aria-label', 'Add ' + S[k][0]);
      b.innerHTML = '<img src="' + svgURL(k) + '" alt=""><span>' + S[k][0] + '</span>'; b.addEventListener('click', function () { addSticker(k); }); tray.appendChild(b);
    });
    var rooms = $('.rs-rooms');
    Object.keys(ROOMS).forEach(function (k) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'rs-room'; b.dataset.k = k; b.setAttribute('aria-pressed', String(k === room));
      b.innerHTML = '<img src="' + BASE + k + '.jpg" alt="" width="40" height="40" loading="lazy">' + ROOMS[k].name; b.addEventListener('click', function () { go(k); }); rooms.appendChild(b);
    });
    root.querySelectorAll('.rs-tab').forEach(function (t) { t.addEventListener('click', function () { stopTour(); setMode(t.dataset.mode); }); });
    $('#rs-undo').addEventListener('click', function () { var d = D(), u = d.undo.pop(); if (!u) return; d.regions = u.regions; d.stickers = u.stickers; sel = null; drawStickers(); composePaint(); $('#rs-undo').disabled = !d.undo.length; });
    $('#rs-reset').addEventListener('click', function () { var d = D(); stopTour(); if (d.regions.length || d.stickers.length) { snap(); d.regions = []; d.stickers = []; drawStickers(); composePaint(); } setScene(SCENES[0]); bright = 1; $('#rs-b').value = 100; toast('Back to the original. Undo brings your colours back.'); });
    $('#rs-surprise').addEventListener('click', function () {
      stopTour(); var d = D(); if (!d.sp) return; var pp = PALETTES[Math.floor(Math.random() * PALETTES.length)]; snap(); d.regions = [];
      ROOMS[room].hot.forEach(function (h, i) { var r = hotFill(h); if (r && r.area < .55) { r.color = pp[1][i % pp[1].length]; r.name = h.n; d.regions.push(r); } });
      composePaint(); var ls = SCENES.filter(function (s) { return ['day', 'golden', 'warm', 'neon'].indexOf(s.id) >= 0; }); setScene(ls[Math.floor(Math.random() * ls.length)]); toast('✦ ' + pp[0] + ' in ' + scene.n.toLowerCase());
    });
    /* before / after divider */
    var sp = $('.rs-split'), cmp = $('#rs-compare');
    function setSplit(f) { split = f; sp.style.left = f * 100 + '%'; stage.classList.toggle('comparing', f > 0); cmp.setAttribute('aria-pressed', String(f > 0)); kick(); }
    cmp.addEventListener('click', function () { stopTour(); setSplit(split > 0 ? 0 : .5); });
    sp.addEventListener('pointerdown', function (e) { e.stopPropagation(); sp.setPointerCapture(e.pointerId); sp.onpointermove = function (m) { var b = stage.getBoundingClientRect(); setSplit(Math.max(.02, Math.min(.98, (m.clientX - b.left) / b.width))); }; });
    sp.addEventListener('pointerup', function () { sp.onpointermove = null; });
    sp.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') setSplit(Math.max(.02, split - .05)); if (e.key === 'ArrowRight') setSplit(Math.min(.98, split + .05)); });
    /* save / share */
    var modal = $('.rs-modal'), out = $('#rs-out'), dl = $('#rs-dl'), shareB = $('#rs-share');
    $('#rs-save').addEventListener('click', function () {
      stopTour(); select(null); var ss = split; split = 0; cur = target(); draw(cur, (performance.now() - t0) / 1000);
      var c = document.createElement('canvas'); c.width = W; c.height = H; var x = c.getContext('2d'); x.drawImage(gl ? glc : base, 0, 0);
      x.fillStyle = 'rgba(8,7,12,.6)'; x.fillRect(0, H - 52, W, 52); x.fillStyle = '#f3dca6'; x.font = 'italic 500 27px "Cormorant Garamond",Georgia,serif'; x.textAlign = 'center';
      x.fillText(ROOMS[room].name + ' in ' + scene.n.toLowerCase() + ' · elegantlifeguides.com', W / 2, H - 18);
      split = ss; kick();
      var url = c.toDataURL('image/jpeg', .9); out.src = url; dl.href = url; dl.download = 'elegant-life-' + room + '-' + scene.id + '.jpg';
      c.toBlob(function (b) { shareB._file = b ? new File([b], dl.download, { type: 'image/jpeg' }) : null; shareB.hidden = !(b && navigator.canShare && navigator.canShare({ files: [shareB._file] })); }, 'image/jpeg', .9);
      modal.hidden = false; $('#rs-close').focus();
    });
    shareB.addEventListener('click', function () { if (shareB._file) navigator.share({ files: [shareB._file], title: 'My room · Elegant Life', text: 'Designed in the Elegant Life Room Studio: https://elegantlifeguides.com/#studio' }).catch(function () {}); });
    $('#rs-close').addEventListener('click', function () { modal.hidden = true; });
    modal.addEventListener('click', function (e) { if (e.target === modal) modal.hidden = true; });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') modal.hidden = true;
      if ((e.key === 'Delete' || e.key === 'Backspace') && sel && mode === 'decor' && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { snap(); D().stickers = D().stickers.filter(function (t) { return t.id !== sel; }); sel = null; drawStickers(); composeDecor(); }
    });
  }

  /* ---------- start when the section comes near the screen ---------- */
  var started = false;
  function start() {
    if (started) return; started = true;
    if (!initGL()) { root.classList.add('no-gl'); glc.width = W; glc.height = H; }
    build(); setScene(SCENES[0], true); setMode('light');
    go('bedroom').then(function () { if (!touched) startTour(); });
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting; if (visible) kick(); }, { threshold: .05 }).observe(stage);
    root.addEventListener('pointerdown', function (e) { if (e.target.closest('.rs-scene,.rs-tab,input,.rs-act,.rs-room,.rs-split')) stopTour(); }, true);
  }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); start(); } }, { rootMargin: '600px 0px' });
    io.observe(root);
  } else start();
  if (location.hash === '#studio') start();
})();
