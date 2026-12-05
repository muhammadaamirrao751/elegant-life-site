/* Elegant Life · Room Studio
   Relight a real room photo (WebGL), recolour its surfaces, place real decor, save and share.
   Photo + paint + decor are drawn into one base canvas, then a shader relights it. */
(function () {
  var root = document.getElementById('studio');
  if (!root) return;
  var W = 900, H = 999, BASE = root.getAttribute('data-base') || 'assets/studio/';
  var $ = function (s) { return root.querySelector(s); };
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- rooms ----------
     surf: paintable surfaces (each has a ready-made mask in m/{room}-{i}.webp)
     lamps [x,y,radius], wins [x0,y0,x1,y1], neon segments (a ring is [cx,cy,-r,0])
     slots: where decor goes. at = anchor point, s = pixels per cm at that depth, a = anchor (c centre, b bottom, t top), max = tallest allowed */
  var ROOMS = {
    bedroom: { name: 'Bedroom', guide: '7-ways-to-style-a-bedroom-for-better-sleep',
      surf: ['Headboard', 'Duvet', 'Throw', 'Pillows', 'Curtains', 'Wall', 'Rug', 'Nightstand'],
      lamps: [[130, 510, .30], [660, 497, .30]], wins: [[190, 0, 540, 410], [830, 40, 900, 520]], neon: [[165, 432, 598, 432, 1]],
      tint: [1, .96, .9],
      slots: { wall: [{ at: [95, 250], s: 2.1, a: 'c', max: 330 }, { at: [365, 250], s: 2.5, a: 'c', max: 360 }],
        floor: [{ at: [852, 999], s: 3.1, a: 'b', max: 560 }, { at: [58, 975], s: 2.7, a: 'b', max: 520 }],
        table: [{ at: [150, 650], s: 2.5, a: 'b', max: 200 }, { at: [705, 608], s: 2.2, a: 'b', max: 180 }],
        soft: [{ at: [430, 585], s: 2.5, a: 'c', max: 130 }, { at: [305, 600], s: 2.5, a: 'c', max: 130 }, { at: [560, 585], s: 2.5, a: 'c', max: 130 }],
        ceil: [{ at: [365, 0], s: 2.9, a: 't', max: 260 }] } },
    living: { name: 'Living room', guide: '7-ways-to-style-a-cream-sofa',
      surf: ['Sofa', 'Sage cushions', 'Dark cushions', 'Throw', 'Rug', 'Wall', 'Lampshade'],
      lamps: [[78, 190, .34], [480, 235, .28], [690, 480, .18]], wins: [[580, 0, 690, 390], [830, 0, 900, 380]], neon: [[30, 405, 590, 405, 1]],
      tint: [.8, .7, .58],
      slots: { wall: [{ at: [300, 205], s: 2.3, a: 'c', max: 330 }, { at: [560, 150], s: 1.9, a: 'c', max: 260 }],
        floor: [{ at: [840, 995], s: 3.0, a: 'b', max: 560 }, { at: [665, 610], s: 2.3, a: 'b', max: 400 }],
        table: [{ at: [700, 625], s: 2.4, a: 'b', max: 200 }, { at: [585, 505], s: 2.0, a: 'b', max: 170 }],
        soft: [{ at: [300, 510], s: 2.6, a: 'c', max: 135 }, { at: [470, 505], s: 2.6, a: 'c', max: 135 }, { at: [160, 520], s: 2.6, a: 'c', max: 135 }],
        ceil: [{ at: [300, 0], s: 2.9, a: 't', max: 260 }] } },
    bathroom: { name: 'Bathroom', guide: '7-ways-to-make-your-bathroom-look-expensive',
      surf: ['Stone wall', 'Bathtub', 'Curtain', 'Mirror frame', 'Towels'],
      lamps: [[580, 248, .40], [700, 860, .22]], wins: [[0, 0, 185, 999]], neon: [[580, 248, -226, 0, 2]],
      tint: [.95, .94, .92],
      slots: { wall: [{ at: [582, 250], s: 4.6, a: 'c', max: 500, cover: 1 }, { at: [835, 330], s: 1.8, a: 'c', max: 240 }],
        floor: [{ at: [845, 999], s: 2.7, a: 'b', max: 470 }, { at: [250, 999], s: 2.5, a: 'b', max: 420 }],
        table: [{ at: [690, 852], s: 2.2, a: 'b', max: 170 }, { at: [300, 718], s: 2.0, a: 'b', max: 160 }],
        soft: [{ at: [690, 820], s: 2.2, a: 'c', max: 110 }],
        ceil: [{ at: [250, 0], s: 2.9, a: 't', max: 250 }] } },
    kitchen: { name: 'Kitchen', guide: '7-ways-to-make-your-kitchen-look-expensive',
      surf: ['Island', 'Cabinets', 'Planter', 'Pendants'],
      lamps: [[215, 240, .30], [400, 258, .30], [545, 268, .30]], wins: [[60, 40, 700, 540]], neon: [[4, 935, 866, 935, -1], [0, 596, 760, 596, -1]],
      tint: [1, .97, .92],
      slots: { wall: [{ at: [800, 260], s: 1.9, a: 'c', max: 260 }, { at: [380, 330], s: 2.0, a: 'c', max: 280 }],
        floor: [{ at: [790, 660], s: 2.0, a: 'b', max: 380 }],
        table: [{ at: [640, 648], s: 2.5, a: 'b', max: 210 }, { at: [400, 662], s: 2.5, a: 'b', max: 210 }],
        soft: [{ at: [640, 630], s: 2.2, a: 'c', max: 110 }],
        ceil: [{ at: [730, 0], s: 2.9, a: 't', max: 260 }, { at: [80, 0], s: 2.9, a: 't', max: 260 }] } }
  };

  /* ---------- light scenes ----------
     amb/ambK: light filling the room; win/winK: light through the windows; lmp/lmpK: lamps; neo: neon;
     wb: how much of the photo's own colour cast is removed; bloom: glow around bright things;
     film: filmic tone curve amount; crush: deeper shadows; k: which light the bulb slider controls */
  var SCENES = [
    { id: 'photo', n: 'As photographed', i: '◐', d: 'The original light of the photo.', amb: 1, ambK: 0, win: 0, lmp: 0, neo: 0, wb: 0, expo: 1 },
    { id: 'day', n: 'Daylight', i: '☀', d: '5600K. True colours: whites stay crisp, greens look fresh. Best for choosing paint.', amb: 1.02, ambK: 5600, win: .6, winK: 6500, lmp: 0, neo: 0, wb: 1, expo: 1.1, bloom: .55, film: .35, k: 'amb' },
    { id: 'golden', n: 'Golden hour', i: '☼', d: 'Low sun through the window. Creams turn honey, wood glows amber.', amb: .58, ambK: 3200, win: 1.6, winK: 2300, rays: .6, lmp: .25, lmpK: 2700, neo: 0, wb: .7, expo: 1.08, bloom: 1, film: .6, crush: .08, k: 'win' },
    { id: 'cool', n: 'Cool white LED', i: '❄', d: '6500K office-style light. Crisp but flat; warm colours lose their glow.', amb: 1.08, ambK: 7600, win: .15, winK: 8000, lmp: 0, neo: 0, wb: 1, expo: 1.08, desat: .06, bloom: .3, film: .3, k: 'amb' },
    { id: 'warm', n: 'Warm bulbs', i: '💡', d: '2700K lamps after dark. Cosy and flattering; blues look darker, whites look cream.', amb: .12, ambK: 3000, win: .06, winK: 11000, lmp: 2.0, lmpK: 2700, neo: 0, wb: .8, expo: 1.05, night: .9, bloom: .7, film: .8, crush: .22, k: 'lmp' },
    { id: 'candle', n: 'Candlelight', i: '🕯', d: '1900K flicker. Deep shadows, everything turns gold. Pure romance.', amb: .05, ambK: 2000, win: .02, winK: 12000, lmp: 1.7, lmpK: 1900, flick: 1, neo: 0, wb: .8, expo: 1.02, night: .95, bloom: .9, film: .85, crush: .32, k: 'lmp' },
    { id: 'neon', n: 'Neon night', i: '✦', d: 'Hidden pink and blue LED strips wash the walls. Whites take on the glow; dark colours almost vanish.', amb: .07, ambK: 9000, win: .05, winK: 12000, lmp: 0, neo: 2, neoA: '#ff2bd1', neoB: '#27d9ff', wb: .9, expo: 1.15, night: .9, bloom: .7, film: .8, crush: .25 },
    { id: 'moon', n: 'Moonlight', i: '☾', d: 'Blue night through the window. Colours fade, textures stay.', amb: .07, ambK: 11000, win: .55, winK: 15000, lmp: 0, neo: 0, wb: 1, expo: 1, desat: .4, night: .6, bloom: .5, film: .8, crush: .2 },
    { id: 'party', n: 'Party lights', i: '♫', d: 'Colour-changing lights. Just for fun.', amb: .1, ambK: 8000, win: .03, winK: 12000, lmp: 1.2, lmpK: 0, party: 1, night: .9, neo: 1.6, neoA: '#ff2bd1', neoB: '#27d9ff', wb: .9, expo: 1.15, bloom: .8, film: .8, crush: .2 }
  ];
  var COLORS = [['Sage','#8f9e82'],['Terracotta','#b8674a'],['Midnight Navy','#24304a'],['Blush','#d9a7a0'],['Charcoal','#3b3a3c'],['Mustard','#c9a03a'],['Olive','#6b6a3a'],['Dusty Blue','#7f98ad'],['Warm White','#f1ebe0'],['Forest','#2f4a3a'],['Plum','#5e3550'],['Caramel','#a7754a'],['Clay','#c49a7c'],['Mocha','#6e5244'],['Lilac','#b7a6c6'],['Mint','#a9c9b4'],['Butter','#efd98a'],['Burgundy','#6d2633']];
  var PALETTES = [['Sage Retreat',['#8f9e82','#efe4cf','#6b6a3a','#c9b79a','#5a4a3a','#a7754a','#2f4a3a','#e9e1d3']],['Terracotta Sunset',['#b8674a','#efe4cf','#c9a03a','#d9a7a0','#6e4a35','#8a5a3c','#3b3a3c','#f3e6d6']],['Midnight Navy',['#24304a','#d8d2c4','#7f98ad','#c9a03a','#3b3a3c','#5a6b82','#efe4cf','#2b2730']],['Blush & Brass',['#d9a7a0','#f4ece4','#c9a03a','#a86b6b','#7a5a50','#efe4cf','#5e3550','#e8d5c8']],['Moody Plum',['#5e3550','#2b2730','#a7754a','#8a6a7a','#3b3a3c','#c9a03a','#d9a7a0','#4a3b45']],['Coastal Linen',['#7f98ad','#f1ebe0','#c49a7c','#a9c9b4','#d8d2c4','#5a6b82','#efe4cf','#9fb3bf']]];

  /* ---------- decor: real product photos, several styles each ----------
     [file, label, real height in cm, slot] */
  var CATS = [
    { k: 'mirror', n: 'Mirrors', slot: 'wall', v: [['mirror-round-1', 'Round brass', 90], ['mirror-round-2', 'Round slim', 90], ['mirror-arch-1', 'Arched', 150], ['mirror-arch-2', 'Arched tall', 155], ['mirror-rect-1', 'Oak rectangle', 150], ['mirror-rect-2', 'Oak floor', 160], ['mirror-square-1', 'Rattan square', 80], ['mirror-square-2', 'Cane square', 80]] },
    { k: 'art', n: 'Wall art', slot: 'wall', v: [['art-abstract-1', 'Abstract leaf', 70], ['art-abstract-2', 'Abstract shapes', 70], ['art-botanical-1', 'Olive sketch', 70], ['art-botanical-2', 'Olive study', 72], ['art-coast-1', 'Misty coast', 60], ['art-coast-2', 'Sea fog', 60]] },
    { k: 'lamp', n: 'Lamps', v: [['lamp-floor-1', 'Brass floor lamp', 160, 'floor'], ['lamp-floor-2', 'Linen floor lamp', 160, 'floor'], ['lamp-table-1', 'Stone table lamp', 55, 'table'], ['lamp-table-2', 'Pleated table lamp', 55, 'table']] },
    { k: 'plant', n: 'Plants', v: [['plant-olive-1', 'Olive tree', 175, 'floor'], ['plant-olive-2', 'Olive standard', 175, 'floor'], ['plant-fiddle-1', 'Fiddle leaf fig', 125, 'floor'], ['plant-fiddle-2', 'Fiddle in basket', 130, 'floor'], ['plant-pothos-2', 'Pothos', 30, 'table']] },
    { k: 'cushion', n: 'Cushions', slot: 'soft', v: [['cushion-boucle-1', 'Cream bouclé', 45], ['cushion-boucle-2', 'Bouclé square', 45], ['cushion-velvet-1', 'Sage velvet', 45], ['cushion-velvet-2', 'Moss velvet', 45]] },
    { k: 'vase', n: 'Vases', slot: 'table', v: [['vase-terracotta-1', 'Terracotta pampas', 75], ['vase-terracotta-2', 'Slim terracotta', 75]] },
    { k: 'pendant', n: 'Pendants', slot: 'ceil', v: [['pendant-rattan-1', 'Rattan dome', 75], ['pendant-rattan-2', 'Seagrass dome', 80]] }
  ];
  /* things already in each photo that can be taken out (a clean plate c-{room}.webp shows the room without them) */
  var OBJS = {"bedroom":[{"n":"Left lamp","cat":"lamp","slot":"table","at":[131,648],"a":"b","s":2.7,"lamp":0,"box":[92,490,170,650]},{"n":"Right lamp","cat":"lamp","slot":"table","at":[662,588],"a":"b","s":2.0,"lamp":1,"box":[632,472,692,590]},{"n":"Olive tree","cat":"plant","slot":"floor","at":[70,655],"a":"b","s":2.6,"lamp":-1,"box":[0,200,180,660]},{"n":"Basket","cat":"","slot":"","at":[855,999],"a":"b","s":3,"lamp":-1,"box":[808,815,900,999]}],"living":[{"n":"Front floor lamp","cat":"lamp","slot":"floor","at":[78,900],"a":"b","s":5.2,"lamp":0,"box":[0,55,160,905]},{"n":"Back floor lamp","cat":"lamp","slot":"floor","at":[480,500],"a":"b","s":2.0,"lamp":1,"box":[405,170,555,410]},{"n":"Plant","cat":"plant","slot":"floor","at":[660,620],"a":"b","s":2.6,"lamp":2,"box":[525,175,795,625]},{"n":"Vase","cat":"vase","slot":"table","at":[820,640],"a":"b","s":3.4,"lamp":-1,"box":[735,375,900,645]},{"n":"Books","cat":"","slot":"","at":[760,700],"a":"b","s":3,"lamp":-1,"box":[640,612,882,722]}],"bathroom":[{"n":"Round mirror","cat":"mirror","slot":"wall","at":[585,250],"a":"c","s":5.4,"lamp":-1,"box":[355,0,812,508]},{"n":"Olive plant","cat":"plant","slot":"table","at":[800,915],"a":"b","s":2.2,"lamp":-1,"box":[700,640,900,918]},{"n":"Towels and stool","cat":"","slot":"","at":[710,999],"a":"b","s":3,"lamp":-1,"box":[565,850,858,999]}],"kitchen":[{"n":"Left pendant","cat":"pendant","slot":"ceil","at":[217,0],"a":"t","s":3.2,"lamp":0,"box":[138,0,296,245]},{"n":"Middle pendant","cat":"pendant","slot":"ceil","at":[398,0],"a":"t","s":3.4,"lamp":1,"box":[326,0,470,266]},{"n":"Right pendant","cat":"pendant","slot":"ceil","at":[541,0],"a":"t","s":3.5,"lamp":2,"box":[476,0,606,278]},{"n":"Planter","cat":"plant","slot":"table","at":[244,728],"a":"b","s":2.5,"lamp":-1,"box":[125,372,365,732]}]};
  var VAR = {}; CATS.forEach(function (c) { c.v.forEach(function (v) { VAR[v[0]] = { f: v[0], n: v[1], cm: v[2], slot: v[3] || c.slot, cat: c.k }; }); });
  var pics = {};
  function pic(f) { if (!pics[f]) { var i = new Image(); i.decoding = 'async'; i.onload = function () { if (D()) composeDecor(); }; i.src = BASE + 'd/' + f + '.webp'; pics[f] = i; } return pics[f]; }

  /* ---------- state ---------- */
  var room = 'bedroom', mode = 'light', color = COLORS[0][1], cname = COLORS[0][0], sel = null, sid = 1, surf = 0, cat = 'mirror';
  var data = {}, scene = SCENES[0], kelvin = null, bright = 1, split = 0, touched = false;
  var stage = $('.rs-stage'), glc = $('#rs-gl'), toastEl = $('.rs-toast'), hl = $('.rs-hl');
  var base = document.createElement('canvas'); base.width = W; base.height = H;
  var bx = base.getContext('2d', { willReadFrequently: true });
  var paintCache = bx.createImageData(W, H);
  var tmp = document.createElement('canvas'), tx = tmp.getContext('2d');
  function D() { return data[room]; }
  function toast(t) { toastEl.textContent = t; toastEl.classList.add('on'); clearTimeout(toast.t); toast.t = setTimeout(function () { toastEl.classList.remove('on'); }, 2400); }
  function hex(h) { return [1, 3, 5].map(function (i) { return parseInt(h.slice(i, i + 2), 16); }); }
  function snap() { var d = D(); d.undo.push({ gone: (d.gone || []).slice(), paint: d.paint.slice(), stickers: d.stickers.map(function (s) { return Object.assign({}, s); }), pstk: (d.pstk || []).map(function (s) { return Object.assign({}, s); }) }); if (d.undo.length > 40) d.undo.shift(); $('#rs-undo').disabled = false; }

  /* sRGB <-> linear lookup tables */
  var S2L = new Float32Array(256), L2S = new Uint8ClampedArray(4097), i0;
  for (i0 = 0; i0 < 256; i0++) { var cs = i0 / 255; S2L[i0] = cs <= .04045 ? cs / 12.92 : Math.pow((cs + .055) / 1.055, 2.4); }
  for (i0 = 0; i0 <= 4096; i0++) { var cl = i0 / 4096; L2S[i0] = Math.round(255 * (cl <= .0031308 ? cl * 12.92 : 1.055 * Math.pow(cl, 1 / 2.4) - .055)); }
  function toS(v) { return L2S[v <= 0 ? 0 : v >= 1 ? 4096 : (v * 4096) | 0]; }

  /* ---------- loading ---------- */
  function img(src) { return new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = no; i.src = src; }); }
  function pixels(im, w, h) { tmp.width = w; tmp.height = h; tx.clearRect(0, 0, w, h); tx.drawImage(im, 0, 0, w, h); return tx.getImageData(0, 0, w, h); }
  function loadRoom(k) {
    if (data[k]) return Promise.resolve();
    var R = ROOMS[k];
    return img(BASE + k + '.jpg').then(function (photo) {
      var orig = pixels(photo, W, H), O = orig.data, n = W * H, i, sr = 0, sg = 0, sb = 0;
      var Y = new Float32Array(n);
      for (i = 0; i < n; i++) { var r = S2L[O[i * 4]], g = S2L[O[i * 4 + 1]], b = S2L[O[i * 4 + 2]]; Y[i] = .2126 * r + .7152 * g + .0722 * b; if (!(i & 3)) { sr += r; sg += g; sb += b; } }
      var lum = .2126 * sr + .7152 * sg + .0722 * sb;
      /* small blurred copy for bloom */
      var bw = 225, bh = 250, bi = pixels(photo, bw, bh), bd = bi.data;
      for (var pass = 0; pass < 3; pass++) boxBlur4(bd, bw, bh, 5);
      var d = data[k] = { photo: photo, orig: orig, Y: Y, bloom: bi, paint: R.surf.map(function () { return null; }), masks: [], info: [], stickers: [], undo: [], wb: [sr / lum, sg / lum, sb / lum] };
      /* surface masks arrive in the background; painting waits for them */
      d.ok = false; d.gone = []; d.src = orig; d.objM = []; d.base = [];
      var objs = OBJS[k] || [];
      var extra = [img(BASE + 'c-' + k + '.webp').then(function (c) { d.plate = pixels(c, W, H); }),
        img(BASE + 'o/' + k + '-fill.png').then(function (f) { var fd = pixels(f, W, H).data, F = new Uint8Array(n); for (var q = 0; q < n; q++) F[q] = fd[q * 4]; d.fill = F; })]
        .concat(objs.map(function (o, j) { return img(BASE + 'o/' + k + '-' + j + '.webp').then(function (m) { var md = pixels(m, W, H).data, M = new Uint8Array(n); for (var q = 0; q < n; q++) M[q] = md[q * 4]; d.objM[j] = M; }); }));
      d.ready = Promise.all(extra.concat(R.surf.map(function (nm, j) {
        return img(BASE + 'm/' + k + '-' + j + '.webp').then(function (m) {
          var md = pixels(m, W, H).data, M = new Uint8Array(n), sY = 0, sw = 0, cx = 0, cy = 0, mr = 0, mg = 0, mb = 0;
          for (var q = 0; q < n; q++) { var a = md[q * 4]; M[q] = a; if (a > 8) { var wq = a / 255; sY += Y[q] * wq; sw += wq; cx += (q % W) * wq; cy += ((q / W) | 0) * wq; mr += S2L[O[q * 4]] * wq; mg += S2L[O[q * 4 + 1]] * wq; mb += S2L[O[q * 4 + 2]] * wq; } }
          var my = Math.max(1e-4, sY / Math.max(sw, 1));
          d.base[j] = M; d.masks[j] = M; d.info[j] = { mY: my, c: [cx / Math.max(sw, 1), cy / Math.max(sw, 1)], ch: [mr / sw / my, mg / sw / my, mb / sw / my], area: sw / n };
        });
      }))).then(function () { d.ok = true; });
    });
  }
  function boxBlur4(p, w, h, r) {
    var tmpA = new Float32Array(w * h * 4), x, y, c, s, o;
    for (y = 0; y < h; y++) for (c = 0; c < 3; c++) { s = 0; for (x = -r; x <= r; x++) s += p[(y * w + Math.min(w - 1, Math.max(0, x))) * 4 + c]; for (x = 0; x < w; x++) { tmpA[(y * w + x) * 4 + c] = s / (2 * r + 1); o = Math.max(0, x - r); s += p[(y * w + Math.min(w - 1, x + r + 1)) * 4 + c] - p[(y * w + o) * 4 + c]; } }
    for (x = 0; x < w; x++) for (c = 0; c < 3; c++) { s = 0; for (y = -r; y <= r; y++) s += tmpA[(Math.min(h - 1, Math.max(0, y)) * w + x) * 4 + c]; for (y = 0; y < h; y++) { p[(y * w + x) * 4 + c] = s / (2 * r + 1); o = Math.max(0, y - r); s += tmpA[(Math.min(h - 1, y + r + 1) * w + x) * 4 + c] - tmpA[(o * w + x) * 4 + c]; } }
  }

  /* ---------- recolour: new colour x the photo's own light and shadow (in linear light) ---------- */
  function composePaint() {
    var d = D(), O = d.src.data, P = paintCache.data, Y = d.Y; P.set(O);
    d.paint.forEach(function (col, j) {
      if (!col || !d.masks[j]) return;
      var M = d.masks[j], inf = d.info[j], t = hex(col).map(function (v) { return S2L[v]; }), mY = inf.mY, ch = inf.ch;
      for (var i = 0, q = 0; i < M.length; i++, q += 4) {
        var a = M[i]; if (a < 3) continue;
        var y = Y[i], k = y / mY; k = k > 1.6 ? 1.6 + (k - 1.6) * .3 : k;
        var r0 = S2L[O[q]], g0 = S2L[O[q + 1]], b0 = S2L[O[q + 2]], yy = y + 1e-4;
        /* carry the light's colour (warm lamp glow, cool window) onto the new paint */
        var tr = Math.sqrt(r0 / yy / ch[0]), tg = Math.sqrt(g0 / yy / ch[1]), tb = Math.sqrt(b0 / yy / ch[2]);
        tr = tr < .6 ? .6 : tr > 1.6 ? 1.6 : tr; tg = tg < .6 ? .6 : tg > 1.6 ? 1.6 : tg; tb = tb < .6 ? .6 : tb > 1.6 ? 1.6 : tb;
        var nr = t[0] * k * tr, ng = t[1] * k * tg, nb = t[2] * k * tb;
        /* keep glossy highlights from the original surface */
        var sp = y > .6 ? Math.min(1, (y - .6) / .35) * .55 : 0;
        nr += (r0 - nr) * sp; ng += (g0 - ng) * sp; nb += (b0 - nb) * sp;
        var A = a / 255;
        P[q] = P[q] + (toS(nr) - P[q]) * A; P[q + 1] = P[q + 1] + (toS(ng) - P[q + 1]) * A; P[q + 2] = P[q + 2] + (toS(nb) - P[q + 2]) * A;
      }
    });
    composeDecor();
  }

  /* ---------- taking out what is already in the room ---------- */
  function rebuildSrc() {
    var d = D(), n = W * H, O = d.orig.data, Pl = d.plate.data, src = new ImageData(new Uint8ClampedArray(O), W, H), S2 = src.data, Y = d.Y, q, i;
    var G = new Uint8Array(n);
    d.gone.forEach(function (k) { var M = d.objM[k]; for (i = 0; i < n; i++) if (M[i] > G[i]) G[i] = M[i]; });
    for (i = 0, q = 0; i < n; i++, q += 4) {
      var a = G[i] / 255;
      if (a > 0) { S2[q] += (Pl[q] - S2[q]) * a; S2[q + 1] += (Pl[q + 1] - S2[q + 1]) * a; S2[q + 2] += (Pl[q + 2] - S2[q + 2]) * a; }
      Y[i] = .2126 * S2L[S2[q]] + .7152 * S2L[S2[q + 1]] + .0722 * S2L[S2[q + 2]];
    }
    d.src = src;
    /* surfaces: hidden parts of what was taken out stop being paintable; the revealed wall/sofa/floor joins its surface */
    d.masks = d.base.map(function (B, j) {
      if (!d.gone.length) return B;
      var M = new Uint8Array(n);
      for (i = 0; i < n; i++) { var g = G[i]; M[i] = g ? (d.fill[i] === j + 1 ? Math.max(B[i] * (255 - g) / 255, g) : B[i] * (255 - g) / 255) : B[i]; }
      return M;
    });
    /* glow texture follows the new picture */
    tmp.width = W; tmp.height = H; tx.putImageData(src, 0, 0);
    var bc = document.createElement('canvas'); bc.width = 225; bc.height = 250; var bcx = bc.getContext('2d'); bcx.drawImage(tmp, 0, 0, 225, 250);
    var bi = bcx.getImageData(0, 0, 225, 250); for (var p = 0; p < 3; p++) boxBlur4(bi.data, 225, 250, 5); d.bloom = bi;
    if (gl) { bindTex(3, T.blr); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, d.bloom); }
  }
  function toggleObj(k, from) {
    whenReady(function () {
      var d = D(), o = OBJS[room][k], i = d.gone.indexOf(k); snap();
      if (i < 0) d.gone.push(k); else { d.gone.splice(i, 1); d.stickers = d.stickers.filter(function (s) { return s.obj !== k; }); drawStickers(); }
      rebuildSrc(); composePaintWipe(from || [o.at[0], o.a === 't' ? o.box[3] / 2 : o.a === 'b' ? (o.box[1] + o.box[3]) / 2 : o.at[1]]);
      markObjs();
      if (i < 0) { toast(o.n + ' taken out' + (o.cat ? ' · pick a new one for this spot' : '')); if (o.cat) { var c = CATS.filter(function (x) { return x.k === o.cat; })[0]; if (c) showCat(c.k); } }
      else toast(o.n + ' is back');
    });
  }
  function objAt(px, py) {
    var d = D(), objs = OBJS[room] || [], i = (py | 0) * W + (px | 0), best = -1, bv = 110;
    objs.forEach(function (o, k) { var M = d.objM[k]; if (M && M[i] > bv && d.gone.indexOf(k) < 0) { bv = M[i]; best = k; } });
    return best;
  }
  function markObjs() {
    var d = D(), L = $('.rs-objrow'); if (!L) return; L.innerHTML = '';
    (OBJS[room] || []).forEach(function (o, k) {
      var gone = d && d.gone.indexOf(k) >= 0, b = document.createElement('button'); b.type = 'button'; b.className = 'rs-have' + (gone ? ' gone' : '');
      b.innerHTML = '<i aria-hidden="true">' + (gone ? '↺' : '×') + '</i>' + o.n; b.setAttribute('aria-label', (gone ? 'Bring back ' : 'Take out ') + o.n);
      b.addEventListener('click', function () { stopTour(); toggleObj(k); }); L.appendChild(b);
    });
  }
  function showObjHL(k) {
    var d = D(), M = d.objM[k]; if (!M) return; var x = hl.getContext('2d'), im = x.createImageData(W, H), P = im.data;
    for (var i = 0, q = 0; i < M.length; i++, q += 4) { if (M[i] < 40) continue; P[q] = 255; P[q + 1] = 120; P[q + 2] = 110; P[q + 3] = M[i] * .6; }
    x.putImageData(im, 0, 0); hl.classList.remove('on'); void hl.offsetWidth; hl.classList.add('on');
  }
  function askRemove(k) {
    var o = OBJS[room][k], L = $('.rs-stks'), old = L.querySelector('.rs-rm'); if (old) old.remove();
    var b = document.createElement('button'); b.type = 'button'; b.className = 'rs-rm'; b.textContent = '× Take out ' + o.n.toLowerCase();
    var cx = (o.box[0] + o.box[2]) / 2, cy = (o.box[1] + o.box[3]) / 2;
    b.style.left = Math.max(18, Math.min(82, cx / W * 100)) + '%'; b.style.top = Math.max(8, Math.min(90, cy / H * 100)) + '%';
    b.addEventListener('pointerdown', function (e) { e.stopPropagation(); });
    b.addEventListener('click', function (e) { e.stopPropagation(); b.remove(); toggleObj(k); });
    L.appendChild(b); showObjHL(k); clearTimeout(askRemove.t); askRemove.t = setTimeout(function () { b.remove(); }, 4500);
  }

  /* ---------- decor ---------- */
  function box(s) {
    var v = VAR[s.v], im = pics[s.v], ar = im && im.naturalWidth ? im.naturalWidth / im.naturalHeight : 1, h = s.h, w = h * ar;
    var x = s.x - w / 2, y = s.a === 'b' ? s.y - h : s.a === 't' ? s.y : s.y - h / 2;
    return { x: x, y: y, w: w, h: h, v: v };
  }
  function tinted(im, tint, w, h) {
    tmp.width = Math.max(1, Math.round(w)); tmp.height = Math.max(1, Math.round(h));
    tx.globalCompositeOperation = 'source-over'; tx.clearRect(0, 0, tmp.width, tmp.height); tx.drawImage(im, 0, 0, tmp.width, tmp.height);
    tx.globalCompositeOperation = 'multiply'; tx.fillStyle = 'rgb(' + tint.map(function (v) { return Math.round(Math.min(1, v) * 255); }).join(',') + ')'; tx.fillRect(0, 0, tmp.width, tmp.height);
    tx.globalCompositeOperation = 'destination-in'; tx.drawImage(im, 0, 0, tmp.width, tmp.height); tx.globalCompositeOperation = 'source-over';
    return tmp;
  }
  function composeDecor() {
    var d = D(); bx.putImageData(paintCache, 0, 0);
    var tint = ROOMS[room].tint;
    d.stickers.slice().sort(function (a, b) { return (a.a === 't' ? -1 : 0) - (b.a === 't' ? -1 : 0) || (a.y - b.y); }).forEach(function (s) {
      var im = pic(s.v); if (!im.complete || !im.naturalWidth) return;
      var b = box(s), slot = b.v.slot;
      if (slot === 'floor' || slot === 'table') {
        /* soft contact shadow where it touches the surface */
        var cx = b.x + b.w / 2, cy = b.y + b.h, rw = b.w * (slot === 'floor' ? .5 : .55), g = bx.createRadialGradient(cx, cy, 0, cx, cy, rw);
        g.addColorStop(0, 'rgba(0,0,0,.5)'); g.addColorStop(.5, 'rgba(0,0,0,.22)'); g.addColorStop(1, 'rgba(0,0,0,0)');
        bx.save(); bx.translate(cx, cy); bx.scale(1, .16); bx.translate(-cx, -cy); bx.fillStyle = g; bx.fillRect(cx - rw, cy - rw, rw * 2, rw * 2); bx.restore();
      }
      bx.save();
      if (slot === 'wall') { bx.shadowColor = 'rgba(0,0,0,.42)'; bx.shadowBlur = 16; bx.shadowOffsetX = 5; bx.shadowOffsetY = 9; }
      else if (slot === 'soft') { bx.shadowColor = 'rgba(0,0,0,.35)'; bx.shadowBlur = 12; bx.shadowOffsetY = 6; }
      else if (slot === 'ceil') { bx.shadowColor = 'rgba(0,0,0,.25)'; bx.shadowBlur = 10; bx.shadowOffsetY = 6; }
      bx.drawImage(tinted(im, tint, b.w, b.h), b.x, b.y, b.w, b.h); bx.restore();
    });
    upload();
  }
  function slotFor(v, keep) {
    var R = ROOMS[room], list = R.slots[v.slot] || R.slots.table, d = D();
    var free = (OBJS[room] || []).map(function (o, k) { return [o, k]; }).filter(function (p) { return d.gone.indexOf(p[1]) >= 0 && p[0].cat === v.cat && p[0].slot === v.slot && !d.stickers.some(function (t) { return t !== keep && t.obj === p[1]; }); })[0];
    if (free) { var o = free[0]; return { at: o.at.slice(), s: o.s, a: o.a, max: (o.box[3] - o.box[1]) * 1.15, obj: free[1] }; }
    var used = function (sl) { return d.stickers.some(function (t) { return t !== keep && VAR[t.v].slot === v.slot && Math.abs(t.x - sl.at[0]) < 40 && Math.abs(t.y - sl.at[1]) < 40; }); };
    for (var i = 0; i < list.length; i++) if (!used(list[i])) return list[i];
    var n = d.stickers.filter(function (t) { return VAR[t.v].slot === v.slot; }).length, sl = list[n % list.length];
    return { at: [Math.max(60, Math.min(W - 60, sl.at[0] + (n % 2 ? -1 : 1) * 90 * Math.ceil(n / list.length))), sl.at[1]], s: sl.s, a: sl.a, max: sl.max };
  }
  function fit(s, v, sl) { s.obj = sl.obj; s.a = sl.a; s.x = sl.at[0]; s.y = sl.at[1]; s.h = Math.min(sl.max || 999, v.cm * sl.s); s.cover = sl.cover; }
  function addDecor(key, another) {
    if (inPano) return panoAdd(key, another);
    var v = VAR[key], d = D(), cur = !another && d.stickers.filter(function (t) { return t.id === sel && VAR[t.v].cat === v.cat; })[0];
    pic(key); snap();
    if (cur) { /* swap the style in place; resize to the new piece's real size */
      var same = VAR[cur.v].slot === v.slot, sl = same ? { at: [cur.x, cur.y], s: cur.h / VAR[cur.v].cm, a: cur.a, max: 999 } : slotFor(v, cur);
      cur.v = key; fit(cur, v, same ? { at: sl.at, s: sl.s, a: sl.a, max: (ROOMS[room].slots[v.slot] || [{}])[0].max || 999 } : sl);
      toast(v.n + ' · tap another style to compare');
    } else {
      var s = { id: sid++, v: key }; fit(s, v, slotFor(v)); d.stickers.push(s); sel = s.id;
      toast(v.n + ' found a spot · drag to move');
    }
    drawStickers(); whenPic(key, composeDecor);
  }
  function whenPic(k, fn) { var i = pic(k); if (i.complete && i.naturalWidth) fn(); else i.addEventListener('load', fn, { once: true }); }
  function drawStickers() { var L = $('.rs-stks'); L.innerHTML = ''; D().stickers.forEach(function (s) { L.appendChild(stEl(s)); }); markVars(); }
  function place(e, s) { var b = box(s); e.style.left = b.x / W * 100 + '%'; e.style.top = b.y / H * 100 + '%'; e.style.width = b.w / W * 100 + '%'; e.style.height = b.h / H * 100 + '%'; }
  function stEl(s) {
    var e = document.createElement('div'), nm = VAR[s.v].n; e.className = 'rs-stk' + (sel === s.id ? ' sel' : ''); e.dataset.id = s.id; place(e, s);
    whenPic(s.v, function () { place(e, s); });
    e.innerHTML = '<button type="button" class="x" aria-label="Remove ' + nm + '">×</button><button type="button" class="h" aria-label="Resize ' + nm + '">⤡</button>';
    e.addEventListener('pointerdown', function (ev) {
      if (mode !== 'decor') setMode('decor'); ev.stopPropagation(); select(s.id);
      if (ev.target.closest('.x')) { removeSel(); return; }
      snap(); var b = stage.getBoundingClientRect(), k = W / b.width; e.setPointerCapture(ev.pointerId);
      var sx = ev.clientX, sy = ev.clientY, x0 = s.x, y0 = s.y, h0 = s.h;
      if (ev.target.closest('.h')) e.onpointermove = function (m) { s.h = Math.max(40, Math.min(900, h0 + ((m.clientY - sy) + (m.clientX - sx)) * k)); place(e, s); composeDecor(); };
      else e.onpointermove = function (m) { s.x = Math.max(0, Math.min(W, x0 + (m.clientX - sx) * k)); s.y = Math.max(0, Math.min(H, y0 + (m.clientY - sy) * k)); place(e, s); composeDecor(); };
      e.onpointerup = e.onpointercancel = function () { e.onpointermove = null; };
    });
    return e;
  }
  function select(id) { sel = id; root.querySelectorAll('.rs-stk').forEach(function (e) { e.classList.toggle('sel', +e.dataset.id === id); }); markVars(); }
  function removeSel() { if (!sel) return; snap(); if (inPano) { D().pstk = D().pstk.filter(function (t) { return t.id !== sel; }); sel = null; markVars(); panoCompose(); return; } D().stickers = D().stickers.filter(function (t) { return t.id !== sel; }); sel = null; drawStickers(); composeDecor(); }
  function markVars() {
    var s = D() && (inPano ? D().pstk || [] : D().stickers).filter(function (t) { return t.id === sel; })[0];
    root.querySelectorAll('.rs-var').forEach(function (b) { b.setAttribute('aria-pressed', String(!!s && s.v === b.dataset.v)); });
    $('#rs-del').disabled = !s; $('#rs-sm').disabled = !s; $('#rs-bg').disabled = !s;
  }

  /* ---------- WebGL relighting ---------- */
  var gl = null, prog, U = {}, T = {};
  var VS = 'attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}';
  var FS = [
    'precision highp float;varying vec2 v;uniform sampler2D tex,prv,org,blr;',
    'uniform float amb,win,lmp,neo,rays,desat,wbAmt,expo,split,t,flick,isPhoto,night,bloom,film,crush,wipeR;uniform vec2 wipeC;',
    'uniform vec3 ambC,winC,lmpC,neoA,neoB,wb;uniform vec4 L[8];uniform vec4 Wn[2];uniform vec4 N[2];uniform vec2 NH;',
    'vec2 segD(vec2 p,vec4 s){if(s.z<0.){vec2 q=p-s.xy;return vec2(abs(length(q)+s.z),.5+.5*sin(atan(q.y,q.x)));}',
    ' vec2 pa=p-s.xy,ba=s.zw-s.xy;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return vec2(length(pa-ba*h),h);}',
    'float rectD(vec2 p,vec4 r){vec2 c=(r.xy+r.zw)*.5,e=(r.zw-r.xy)*.5;vec2 d=abs(p-c)-e;return length(max(d,0.));}',
    'vec3 soft(vec3 c){vec3 o=max(c-.78,0.);return min(c,.78)+o/(1.+o/.22);}',
    'vec3 aces(vec3 x){x*=1.08;return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}',
    'float hash(vec2 q){return fract(sin(dot(q,vec2(12.9898,78.233)))*43758.5453);}',
    'void main(){vec2 p=vec2(v.x*.9009,v.y);',
    ' if(v.x<split){gl_FragColor=vec4(texture2D(org,v).rgb,1.);return;}',
    ' vec3 c=texture2D(tex,v).rgb;',
    ' if(wipeR<2.){vec3 o=texture2D(prv,v).rgb;float dw=length(p-wipeC);float ch=step(.004,dot(abs(c-o),vec3(1.)));c=mix(o,c,smoothstep(wipeR,wipeR-.06,dw));c+=vec3(1.,.92,.75)*.35*ch*exp(-pow((dw-wipeR)/.014,2.));}',
    ' if(isPhoto>.5){gl_FragColor=vec4(c,1.);return;}',
    ' vec3 lin=pow(c,vec3(2.2));vec3 n=mix(lin,lin/wb,wbAmt);n=pow(n,vec3(1.+crush));',
    ' vec3 Lt=ambC*amb;vec3 glow=vec3(0.);',
    ' float ws=0.,inW=0.;for(int i=0;i<2;i++){if(Wn[i].z>0.){float d=rectD(p,Wn[i]);ws+=exp(-d*5.)*.7+exp(-d*1.6)*.3;inW=max(inW,smoothstep(.012,0.,d));}}',
    ' float ray=0.;if(rays>0.){float a=dot(p,normalize(vec2(.55,1.)));ray=pow(.5+.5*sin(a*46.+sin(p.x*9.)*1.5),5.)*smoothstep(.95,.15,p.y);}',
    ' Lt+=winC*(win*ws+rays*ray*ws*1.4);',
    ' vec3 Ll=vec3(0.);float near=0.;for(int i=0;i<8;i++){if(L[i].z>0.){vec2 dd=p-L[i].xy;float d2=dot(dd,dd),r=L[i].z,r2=r*r;',
    '  vec2 pq=dd-vec2(0.,r*.5);float f=exp(-d2/r2)*.85+.12/(1.+d2/r2*4.)+.4*exp(-dot(pq,pq)/(r2*.5));near=max(near,exp(-d2/(r2*.035)));',
    '  float fl=1.+flick*(.09*sin(t*13.+float(i)*2.1)+.06*sin(t*29.7+float(i)));',
    '  Ll+=lmpC*lmp*f*fl*L[i].w;glow+=lmpC*lmp*fl*L[i].w*(exp(-d2/(r2*.035))*.55+exp(-d2/(r2*.2))*.14);}}',
    ' for(int i=0;i<2;i++){if(N[i].x+N[i].y+abs(N[i].z)>0.){vec2 sd=segD(p,N[i]);float d=sd.x;vec3 nc=mix(neoA,neoB,sd.y);float h=i==0?NH.x:NH.y;',
    '  if(abs(h)<.5){Lt+=nc*neo*(exp(-d*d/.02)*.9+exp(-d*d/.0016)*.6);glow+=nc*neo*(exp(-d*d/.00004)*1.6+exp(-d*d/.0005)*.5)+vec3(1.)*neo*exp(-d*d/.000009)*.8;}',
    '  else{float side=h>1.5?length(p-N[i].xy)+N[i].z:h>0.?N[i].y-p.y:p.y-N[i].y;float m=smoothstep(-.004,.025,side);',
    '   Lt+=nc*neo*m*(exp(-d*d/.03)*1.1+exp(-d*d/.004)*.9);glow+=nc*neo*m*(exp(-d*d/.0015)*.32+exp(-d*d/.00025)*.25);}}}',
    ' float lu=dot(c,vec3(.3,.59,.11));float wm=night*inW*smoothstep(.06,.4,lu)*(1.-near);vec3 dk=mix(vec3(1.),vec3(.03,.045,.1),wm);n*=dk;Lt+=Ll*(1.-.85*wm);',
    ' vec3 col=n*Lt*expo+glow*.6;',
    ' vec3 b=pow(texture2D(blr,v).rgb,vec3(2.2));col+=max(b*dk-.42,0.)*Lt*expo*bloom*1.6*(1.-night*inW)+glow*bloom*.35;',
    ' float y=dot(col,vec3(.2126,.7152,.0722));col=mix(col,vec3(y),desat);',
    ' col=mix(soft(col),aces(col),film);',
    ' vec2 vc=v-.5;col*=1.-night*.42*pow(dot(vc,vc)*2.,1.3);',
    ' col=pow(clamp(col,0.,1.),vec3(1./2.2));col+=(hash(v*vec2(911.,997.))-.5)*.028*night;',
    ' gl_FragColor=vec4(col,1.);}'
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
    ['a', 'b', 'org', 'blr'].forEach(function (k) {
      var t = T[k] = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t);
      [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T].forEach(function (p) { gl.texParameteri(gl.TEXTURE_2D, p, gl.CLAMP_TO_EDGE); });
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    });
    'tex prv org blr amb win lmp neo rays desat wbAmt expo split t flick isPhoto night bloom film crush wipeR wipeC ambC winC lmpC neoA neoB wb L Wn N NH'.split(' ').forEach(function (k) { U[k] = gl.getUniformLocation(prog, k); });
    gl.uniform1i(U.tex, 0); gl.uniform1i(U.prv, 1); gl.uniform1i(U.org, 2); gl.uniform1i(U.blr, 3);
    gl.viewport(0, 0, W, H); return true;
  }
  var front = 'a', wipe = null;
  function bindTex(unit, t) { gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t); }
  function upload(w) {
    if (!gl) { glc.getContext('2d').drawImage(base, 0, 0); return; }
    if (w && !reduce) { front = front === 'a' ? 'b' : 'a'; wipe = { c: w, t0: performance.now() }; }
    bindTex(0, T[front]); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, base);
    bindTex(1, T[front === 'a' ? 'b' : 'a']);
    kick();
  }
  function uploadRoomTex() {
    if (!gl) return; var d = D();
    bindTex(2, T.org); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, d.orig);
    bindTex(3, T.blr); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, d.bloom);
    /* start both composite buffers equal so the first wipe has a clean "before" */
    bindTex(1, T[front === 'a' ? 'b' : 'a']); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, d.orig);
  }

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
    var s = scene, k = kelvin;
    var o = { amb: s.amb, win: s.win || 0, lmp: s.lmp || 0, neo: s.neo || 0, rays: s.rays || 0, desat: s.desat || 0, wbAmt: s.wb || 0, expo: (s.expo || 1) * bright, flick: s.flick || 0, night: s.night || 0,
      bloom: s.bloom || 0, film: s.film || 0, crush: s.crush || 0,
      ambC: s.ambK ? kRGB(s.k === 'amb' && k ? k : s.ambK) : [1, 1, 1], winC: kRGB(s.k === 'win' && k ? k : s.winK || 6500), lmpC: kRGB(s.k === 'lmp' && k ? k : s.lmpK || 2700).map(function (v) { return v * .72 + .28; }),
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
    var wr = 9;
    if (wipe) { wr = (now - wipe.t0) / 650 * 1.4; if (wr > 1.4) { wipe = null; wr = 9; } else moving = true; }
    if (inPano) drawPano(cur); else draw(cur, t, wr);
    if ((moving || scene.flick || scene.party) && visible) kick();
  }
  function lampList() {
    var r = ROOMS[room], d = D(), off = (OBJS[room] || []).filter(function (o, k) { return o.lamp >= 0 && d.gone.indexOf(k) >= 0; }).map(function (o) { return o.lamp; });
    var out = r.lamps.map(function (l, i) { return [l[0] / H, l[1] / H, off.indexOf(i) >= 0 ? 0 : l[2], 1]; });
    D().stickers.forEach(function (s) {
      var v = VAR[s.v]; if (v.cat !== 'lamp' && v.cat !== 'pendant') return; var b = box(s);
      var sy = v.cat === 'pendant' ? b.y + b.h * .7 : v.slot === 'floor' ? b.y + b.h * .1 : b.y + b.h * .28;
      out.push([(b.x + b.w / 2) / H, sy / H, Math.max(.12, Math.min(.32, b.h / H * (v.slot === 'floor' ? .5 : 1.4))), .9]);
    });
    return out.slice(0, 8);
  }
  function draw(c, t, wr) {
    if (!gl) return;
    var r = ROOMS[room], d = D();
    ['amb', 'win', 'lmp', 'neo', 'rays', 'desat', 'wbAmt', 'expo', 'flick', 'isPhoto', 'night', 'bloom', 'film', 'crush'].forEach(function (k) { gl.uniform1f(U[k], c[k]); });
    gl.uniform1f(U.split, split); gl.uniform1f(U.t, t); gl.uniform1f(U.wipeR, wr == null ? 9 : wr);
    gl.uniform2fv(U.wipeC, wipe ? [wipe.c[0] / H, wipe.c[1] / H] : [0, 0]);
    ['ambC', 'winC', 'lmpC', 'neoA', 'neoB'].forEach(function (k) { gl.uniform3fv(U[k], c[k]); });
    gl.uniform3fv(U.wb, d.wb);
    var L = new Float32Array(32); lampList().forEach(function (l, j) { L.set(l, j * 4); }); gl.uniform4fv(U.L, L);
    var Wn = new Float32Array(8); r.wins.forEach(function (w, j) { Wn.set([w[0] / H, w[1] / H, w[2] / H, w[3] / H], j * 4); }); gl.uniform4fv(U.Wn, Wn);
    var N = new Float32Array(8), NH = [0, 0]; r.neon.forEach(function (s, j) { NH[j] = s[4] || 0; N.set(s[2] < 0 ? [s[0] / H, s[1] / H, s[2] / H, 0] : [s[0] / H, s[1] / H, s[2] / H, s[3] / H], j * 4); }); gl.uniform4fv(U.N, N); gl.uniform2fv(U.NH, NH);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
  }

  /* ---------- painting ---------- */
  function whenReady(fn) { var d = D(); if (d.ok) return fn(); stage.classList.add('loading'); d.ready.then(function () { stage.classList.remove('loading'); fn(); }); }
  function surfAt(px, py) { var d = D(), best = -1, bv = 90, i = (py | 0) * W + (px | 0); d.masks.forEach(function (M, j) { if (M && M[i] > bv) { bv = M[i]; best = j; } }); return best; }
  function applyColor(j, col, from) {
    whenReady(function () {
      var d = D(); if (j < 0 || !d.masks[j]) return;
      if (d.paint[j] === col) return; snap(); d.paint[j] = col;
      var inf = d.info[j]; composePaintWipe(from || inf.c);
      toast((col ? nameOf(col) : 'Original') + ' · ' + ROOMS[room].surf[j]);
      markSurf();
    });
  }
  function composePaintWipe(at) { var keep = upload; upload = function () { keep(at); }; try { composePaint(); } finally { upload = keep; } }
  function nameOf(c) { var f = COLORS.filter(function (x) { return x[1] === c; })[0]; return f ? f[0] : cname; }
  function pickSurf(j, flash) {
    surf = j; markSurf();
    if (flash) whenReady(function () { showHL(j); });
  }
  function markSurf() {
    var d = D(); root.querySelectorAll('.rs-obj').forEach(function (b, j) {
      b.setAttribute('aria-pressed', String(j === surf)); var dot = b.querySelector('i'); dot.style.background = d && d.paint[j] ? d.paint[j] : 'transparent'; dot.classList.toggle('on', !!(d && d.paint[j]));
    });
  }
  function showHL(j) {
    var d = D(), M = d.masks[j]; if (!M) return; var x = hl.getContext('2d'), im = x.createImageData(W, H), P = im.data;
    for (var i = 0, q = 0; i < M.length; i++, q += 4) { if (M[i] < 20) continue; P[q] = 243; P[q + 1] = 220; P[q + 2] = 166; P[q + 3] = M[i] * .55; }
    x.putImageData(im, 0, 0); hl.classList.remove('on'); void hl.offsetWidth; hl.classList.add('on');
  }
  function toImg(e) { var b = stage.getBoundingClientRect(); return [(e.clientX - b.left) / b.width * W, (e.clientY - b.top) / b.height * H]; }
  var down = null;
  stage.addEventListener('pointerdown', function (e) { if (e.target.closest('.rs-stk,.rs-split')) return; down = { x: e.clientX, y: e.clientY }; });
  stage.addEventListener('pointerup', function (e) {
    if (!down || e.target.closest('.rs-stk,.rs-split')) return; var mv = Math.hypot(e.clientX - down.x, e.clientY - down.y); down = null; if (mv > 8) return;
    var p = toImg(e);
    if (mode === 'paint') whenReady(function () { var j = surfAt(p[0], p[1]); if (j < 0) { toast('Tap a wall, the bedding, a sofa…'); return; } pickSurf(j); applyColor(j, color, p); });
    else if (mode === 'decor') { select(null); whenReady(function () { var k = objAt(p[0], p[1]); if (k >= 0) askRemove(k); }); }
    else if (mode === 'light') { stopTour(); setScene(SCENES[(SCENES.indexOf(scene) + 1) % SCENES.length]); }
  });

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


  /* ---------- 360° view: look all around the room and place decor anywhere ---------- */
  var inPano = false, pcv = $('#rs-pano'), pgl = null, pprog, PU = {}, ptex, PW = 3168, PH = 1344, VSPAN = Math.PI * 2 * PH / PW;
  var yaw = 0, pitch = 0, fov = 1.25, pcomp = document.createElement('canvas'), pcx = pcomp.getContext('2d');
  pcomp.width = PW; pcomp.height = PH;
  var PFS = [
    'precision highp float;varying vec2 v;uniform sampler2D tex;uniform float yaw,pitch,fov,asp,amb,lmp,neo,win,expo,desat,night,film,isPhoto,crush;uniform vec3 ambC,lmpC,neoA,neoB,winC;',
    'vec3 soft(vec3 c){vec3 o=max(c-.78,0.);return min(c,.78)+o/(1.+o/.22);}',
    'vec3 aces(vec3 x){x*=1.08;return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}',
    'void main(){vec2 q=vec2((v.x*2.-1.)*asp,1.-v.y*2.)*tan(fov*.5);vec3 d=normalize(vec3(q,1.));',
    ' float cp=cos(pitch),sp=sin(pitch);d=vec3(d.x,d.y*cp+d.z*sp,-d.y*sp+d.z*cp);',
    ' float lon=atan(d.x,d.z)+yaw,lat=asin(clamp(d.y,-1.,1.));vec2 uv=vec2(fract(lon/6.2831853+.5),.5-lat/' + VSPAN.toFixed(5) + ');',
    ' vec3 c=texture2D(tex,uv).rgb;if(isPhoto>.5){gl_FragColor=vec4(c,1.);return;}',
    ' vec3 lin=pow(c,vec3(2.2+crush));float y0=dot(lin,vec3(.2126,.7152,.0722));',
    ' vec3 L=ambC*amb+lmpC*lmp*.3+winC*win*.45+(neoA+neoB)*neo*.12;',
    ' vec3 col=lin*L*expo+max(lin-.55,0.)*lmpC*lmp*.9+max(lin-.55,0.)*(neoA+neoB)*neo*.2;',
    ' col=mix(col,vec3(dot(col,vec3(.2126,.7152,.0722))),desat);col=mix(soft(col),aces(col),film);',
    ' vec2 vc=v-.5;col*=1.-night*.42*pow(dot(vc,vc)*2.,1.3);gl_FragColor=vec4(pow(clamp(col,0.,1.),vec3(1./2.2)),1.);}'
  ].join('\n');
  function panoGL() {
    if (pgl) return true;
    try { pgl = pcv.getContext('webgl', { preserveDrawingBuffer: true, antialias: false }); } catch (e) { pgl = null; }
    if (!pgl) return false;
    var g = pgl;
    function sh(t, src) { var o = g.createShader(t); g.shaderSource(o, src); g.compileShader(o); if (!g.getShaderParameter(o, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(o)); return o; }
    try { pprog = g.createProgram(); g.attachShader(pprog, sh(g.VERTEX_SHADER, VS)); g.attachShader(pprog, sh(g.FRAGMENT_SHADER, PFS)); g.linkProgram(pprog); } catch (e) { console.warn(e); pgl = null; return false; }
    g.useProgram(pprog);
    var b = g.createBuffer(); g.bindBuffer(g.ARRAY_BUFFER, b); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), g.STATIC_DRAW);
    var al = g.getAttribLocation(pprog, 'a'); g.enableVertexAttribArray(al); g.vertexAttribPointer(al, 2, g.FLOAT, false, 0, 0);
    ptex = g.createTexture(); g.bindTexture(g.TEXTURE_2D, ptex);
    [g.TEXTURE_WRAP_S, g.TEXTURE_WRAP_T].forEach(function (q) { g.texParameteri(g.TEXTURE_2D, q, g.CLAMP_TO_EDGE); });
    g.texParameteri(g.TEXTURE_2D, g.TEXTURE_MIN_FILTER, g.LINEAR); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_MAG_FILTER, g.LINEAR);
    'tex yaw pitch fov asp amb lmp neo win expo desat night film isPhoto crush ambC lmpC neoA neoB winC'.split(' ').forEach(function (k) { PU[k] = g.getUniformLocation(pprog, k); });
    return true;
  }
  function panoSize() { var r = stage.getBoundingClientRect(), dpr = Math.min(2, window.devicePixelRatio || 1); pcv.width = Math.round(r.width * dpr); pcv.height = Math.round(r.height * dpr); }
  function panoImg() { var d = D(); if (!d.pimg) { d.pimg = new Image(); d.pimg.src = BASE + 'p-' + room + '.webp'; d.pstk = d.pstk || []; } return d.pimg; }
  function panoCompose() {
    var d = D(), im = panoImg(); if (!im.complete || !im.naturalWidth || !pgl) return;
    pcx.clearRect(0, 0, PW, PH); pcx.drawImage(im, 0, 0, PW, PH);
    var tint = ROOMS[room].tint;
    d.pstk.slice().sort(function (a, b) { return a.y - b.y; }).forEach(function (s) {
      var pi = pic(s.v); if (!pi.complete || !pi.naturalWidth) return; var b = box(s), slot = b.v.slot;
      if (slot === 'floor' || slot === 'table') {
        var cx = b.x + b.w / 2, cy = b.y + b.h, rw = b.w * .55, gr = pcx.createRadialGradient(cx, cy, 0, cx, cy, rw);
        gr.addColorStop(0, 'rgba(0,0,0,.5)'); gr.addColorStop(.5, 'rgba(0,0,0,.2)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
        pcx.save(); pcx.translate(cx, cy); pcx.scale(1, .16); pcx.translate(-cx, -cy); pcx.fillStyle = gr; pcx.fillRect(cx - rw, cy - rw, rw * 2, rw * 2); pcx.restore();
      }
      pcx.save();
      if (slot === 'wall') { pcx.shadowColor = 'rgba(0,0,0,.4)'; pcx.shadowBlur = 14; pcx.shadowOffsetX = 4; pcx.shadowOffsetY = 8; }
      else if (slot !== 'floor' && slot !== 'table') { pcx.shadowColor = 'rgba(0,0,0,.3)'; pcx.shadowBlur = 10; pcx.shadowOffsetY = 5; }
      pcx.drawImage(tinted(pi, tint, b.w, b.h), b.x, b.y, b.w, b.h); pcx.restore();
      if (s.id === sel) { pcx.save(); pcx.strokeStyle = '#f3dca6'; pcx.lineWidth = 3; pcx.setLineDash([10, 8]); pcx.strokeRect(b.x - 6, b.y - 6, b.w + 12, b.h + 12); pcx.restore(); }
    });
    pgl.bindTexture(pgl.TEXTURE_2D, ptex); pgl.texImage2D(pgl.TEXTURE_2D, 0, pgl.RGBA, pgl.RGBA, pgl.UNSIGNED_BYTE, pcomp);
    kick();
  }
  function drawPano(c) {
    if (!pgl) return; var g = pgl; g.viewport(0, 0, pcv.width, pcv.height);
    var maxP = VSPAN / 2 - fov / 2 - .02; pitch = Math.max(-maxP, Math.min(maxP, pitch));
    g.uniform1f(PU.yaw, yaw); g.uniform1f(PU.pitch, pitch); g.uniform1f(PU.fov, fov); g.uniform1f(PU.asp, pcv.width / pcv.height);
    ['amb', 'lmp', 'neo', 'win', 'expo', 'desat', 'night', 'film', 'isPhoto', 'crush'].forEach(function (k) { g.uniform1f(PU[k], c[k] || 0); });
    ['ambC', 'lmpC', 'neoA', 'neoB', 'winC'].forEach(function (k) { g.uniform3fv(PU[k], c[k]); });
    g.drawArrays(g.TRIANGLE_STRIP, 0, 4);
  }
  /* screen point -> panorama pixel */
  function panoUV(cx, cy) {
    var r = pcv.getBoundingClientRect(), asp = r.width / r.height, t = Math.tan(fov / 2);
    var qx = ((cx - r.left) / r.width * 2 - 1) * asp * t, qy = (1 - (cy - r.top) / r.height * 2) * t, l = Math.hypot(qx, qy, 1), dx = qx / l, dy = qy / l, dz = 1 / l;
    var cp = Math.cos(pitch), sp = Math.sin(pitch), ey = dy * cp + dz * sp, ez = -dy * sp + dz * cp;
    var lon = Math.atan2(dx, ez) + yaw, lat = Math.asin(Math.max(-1, Math.min(1, ey)));
    var u = lon / (Math.PI * 2) + .5; u -= Math.floor(u);
    return [u * PW, (.5 - lat / VSPAN) * PH];
  }
  function panoHit(pt) {
    var d = D(); for (var i = d.pstk.length - 1; i >= 0; i--) { var s = d.pstk[i], b = box(s), dx = pt[0] - b.x; if (dx < -PW / 2) dx += PW; if (dx > PW / 2) dx -= PW; if (dx >= 0 && dx <= b.w && pt[1] >= b.y && pt[1] <= b.y + b.h) return s; }
    return null;
  }
  var PANO_AT = { wall: [-.06, 'c', 1.9], floor: [.42, 'b', 1.8], table: [.2, 'b', 1.9], soft: [.24, 'c', 1.9], ceil: [-.62, 't', 1.9] };
  function panoAdd(key, another) {
    var v = VAR[key], d = D(), cur2 = !another && d.pstk.filter(function (t) { return t.id === sel && VAR[t.v].cat === v.cat; })[0];
    pic(key); snap();
    if (cur2) { var k = cur2.h / VAR[cur2.v].cm; cur2.v = key; cur2.h = v.cm * k; if (VAR[cur2.v].slot !== v.slot) cur2.a = PANO_AT[v.slot][1]; toast(v.n + ' · tap another style to compare'); }
    else {
      var P = PANO_AT[v.slot] || PANO_AT.table, u = (yaw / (Math.PI * 2) + .5); u -= Math.floor(u);
      var sObj = { id: sid++, v: key, x: u * PW, y: (.5 + P[0] / VSPAN) * PH, h: v.cm * P[2], a: P[1] };
      d.pstk.push(sObj); sel = sObj.id; toast(v.n + ' added · drag it anywhere in the room');
    }
    markVars(); whenPic(key, panoCompose); panoCompose();
  }
  function setPano(on) {
    if (on === inPano) return;
    if (on && !panoGL()) { toast('360° view needs WebGL'); return; }
    inPano = on; root.classList.toggle('pano', on); sel = null; select(null);
    $('.rs-360').setAttribute('aria-pressed', String(on));
    if (on) {
      if (mode === 'paint') setMode('decor');
      if (split > 0) $('#rs-compare').click();
      panoSize(); var im = panoImg();
      if (im.complete && im.naturalWidth) panoCompose(); else { stage.classList.add('loading'); im.onload = function () { stage.classList.remove('loading'); panoCompose(); }; }
      toast('Drag to look around the whole room');
    }
    markVars(); kick();
  }
  (function () {
    var pts = {}, drag = null;
    pcv.addEventListener('pointerdown', function (e) {
      stopTour(); pcv.setPointerCapture(e.pointerId); pts[e.pointerId] = [e.clientX, e.clientY];
      var ids = Object.keys(pts);
      if (ids.length === 2) { var a = pts[ids[0]], b = pts[ids[1]]; drag = { pinch: Math.hypot(a[0] - b[0], a[1] - b[1]), f0: fov }; return; }
      var hit = panoHit(panoUV(e.clientX, e.clientY));
      if (hit) { snap(); sel = hit.id; markVars(); var uv = panoUV(e.clientX, e.clientY); drag = { s: hit, ox: hit.x - uv[0], oy: hit.y - uv[1] }; if (mode !== 'decor') setMode('decor'); panoCompose(); }
      else { if (sel) { sel = null; markVars(); panoCompose(); } drag = { x: e.clientX, y: e.clientY, yaw: yaw, pitch: pitch, moved: 0 }; }
    });
    pcv.addEventListener('pointermove', function (e) {
      if (!pts[e.pointerId] || !drag) return; pts[e.pointerId] = [e.clientX, e.clientY];
      var ids = Object.keys(pts), r = pcv.getBoundingClientRect();
      if (drag.pinch && ids.length === 2) { var a = pts[ids[0]], b = pts[ids[1]]; fov = Math.max(.6, Math.min(1.7, drag.f0 * drag.pinch / Math.max(20, Math.hypot(a[0] - b[0], a[1] - b[1])))); kick(); return; }
      if (drag.s) { var uv = panoUV(e.clientX, e.clientY), nx = uv[0] + drag.ox; nx = ((nx % PW) + PW) % PW; drag.s.x = nx; drag.s.y = Math.max(0, Math.min(PH, uv[1] + drag.oy)); panoCompose(); return; }
      if (drag.x != null) { var k = fov / r.height; yaw = drag.yaw - (e.clientX - drag.x) * k; pitch = drag.pitch + (e.clientY - drag.y) * k; kick(); }
    });
    function up(e) { delete pts[e.pointerId]; if (!Object.keys(pts).length) drag = null; }
    pcv.addEventListener('pointerup', up); pcv.addEventListener('pointercancel', up);
    pcv.addEventListener('wheel', function (e) { e.preventDefault(); fov = Math.max(.6, Math.min(1.7, fov * Math.exp(e.deltaY * .001))); kick(); }, { passive: false });
    window.addEventListener('resize', function () { if (inPano) { panoSize(); kick(); } });
  })();
  function resizeSel(f) {
    var d = D(), list = inPano ? d.pstk : d.stickers, s0 = list.filter(function (t) { return t.id === sel; })[0]; if (!s0) return;
    snap(); s0.h = Math.max(30, Math.min(inPano ? 1100 : 900, s0.h * f));
    if (inPano) panoCompose(); else { drawStickers(); composeDecor(); }
  }

  /* ---------- modes, rooms, actions ---------- */
  function setMode(m) {
    if (m === 'paint' && inPano) setPano(false);
    mode = m; root.querySelectorAll('.rs-tab').forEach(function (t) { t.setAttribute('aria-selected', String(t.dataset.mode === m)); });
    ['light', 'paint', 'decor'].forEach(function (p) { $('#rs-p-' + p).hidden = p !== m; });
    stage.classList.toggle('painting', m === 'paint'); stage.classList.toggle('decor', m === 'decor'); if (m !== 'decor') select(null);
    if (m === 'paint' && D()) pickSurf(surf, true);
  }
  function buildObjs() {
    var o = $('.rs-objs'); o.innerHTML = '';
    ROOMS[room].surf.forEach(function (nm, j) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'rs-obj'; b.innerHTML = '<i aria-hidden="true"></i>' + nm;
      b.addEventListener('click', function () { pickSurf(j, true); }); o.appendChild(b);
    });
    surf = 0; markSurf();
  }
  function go(k) {
    room = k; sel = null; if (inPano) { inPano = false; root.classList.remove('pano'); } root.querySelectorAll('.rs-room').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.k === k)); });
    stage.classList.add('loading');
    return loadRoom(k).then(function () {
      stage.classList.remove('loading'); uploadRoomTex(); buildObjs(); D().ready.then(markObjs); drawStickers(); composePaint(); $('#rs-undo').disabled = !D().undo.length;
      $('.rs-guide').href = 'guides/' + ROOMS[k].guide + '.html';
      if (mode === 'paint') pickSurf(0, true);
    }).catch(function (e) { console.warn(e); stage.classList.remove('loading'); toast('Could not load this room.'); });
  }
  function showCat(k) {
    cat = k; root.querySelectorAll('.rs-cat').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.k === k)); });
    var g = $('.rs-vars'); g.innerHTML = '';
    CATS.filter(function (c) { return c.k === k; })[0].v.forEach(function (v) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'rs-var'; b.dataset.v = v[0]; b.setAttribute('aria-pressed', 'false');
      b.innerHTML = '<span class="f"><img src="' + BASE + 'd/' + v[0] + '.webp" alt="" loading="lazy" decoding="async"></span><span class="n">' + v[1] + '</span>';
      b.addEventListener('click', function () { stopTour(); addDecor(v[0]); }); g.appendChild(b);
    });
    markVars();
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
    /* colours */
    var sw = $('.rs-sw');
    var orig = document.createElement('button'); orig.type = 'button'; orig.className = 'rs-swatch rs-orig'; orig.setAttribute('aria-label', 'Original colour'); orig.textContent = '↺';
    orig.addEventListener('click', function () { applyColor(surf, null); }); sw.appendChild(orig);
    COLORS.forEach(function (c, i) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'rs-swatch'; b.style.background = c[1]; b.title = c[0]; b.setAttribute('aria-label', c[0]); b.setAttribute('aria-pressed', String(i === 0));
      b.addEventListener('click', function () { color = c[1]; cname = c[0]; sw.querySelectorAll('.rs-swatch').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); }); $('.rs-cname').textContent = c[0]; applyColor(surf, color); });
      sw.appendChild(b);
    });
    $('#rs-custom').addEventListener('change', function (e) { color = e.target.value; cname = 'Your colour'; sw.querySelectorAll('.rs-swatch').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); }); $('.rs-cname').textContent = 'Your colour'; applyColor(surf, color); });
    var pals = $('.rs-pals');
    PALETTES.forEach(function (p) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'rs-pal';
      b.innerHTML = '<span>' + p[1].slice(0, 4).map(function (c) { return '<i style="background:' + c + '"></i>'; }).join('') + '</span>' + p[0];
      b.addEventListener('click', function () { stopTour(); scheme(p); }); pals.appendChild(b);
    });
    /* decor */
    var cats = $('.rs-cats');
    CATS.forEach(function (c) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'rs-cat'; b.dataset.k = c.k; b.setAttribute('aria-pressed', 'false');
      b.innerHTML = '<img src="' + BASE + 'd/' + c.v[0][0] + '.webp" alt="" loading="lazy" decoding="async">' + c.n; b.addEventListener('click', function () { showCat(c.k); }); cats.appendChild(b);
    });
    showCat('mirror');
    $('#rs-more').addEventListener('click', function () { var b = root.querySelector('.rs-var[aria-pressed=true]') || root.querySelector('.rs-var'); addDecor(b.dataset.v, true); });
    $('#rs-del').addEventListener('click', removeSel);
    $('#rs-sm').addEventListener('click', function () { resizeSel(1 / 1.15); });
    $('#rs-bg').addEventListener('click', function () { resizeSel(1.15); });
    $('.rs-360').addEventListener('click', function (e) { e.stopPropagation(); stopTour(); setPano(!inPano); });
    $('.rs-360').addEventListener('pointerdown', function (e) { e.stopPropagation(); });
    var rooms = $('.rs-rooms');
    Object.keys(ROOMS).forEach(function (k) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'rs-room'; b.dataset.k = k; b.setAttribute('aria-pressed', String(k === room));
      b.innerHTML = '<img src="' + BASE + k + '.jpg" alt="" width="40" height="40" loading="lazy">' + ROOMS[k].name; b.addEventListener('click', function () { go(k); }); rooms.appendChild(b);
    });
    root.querySelectorAll('.rs-tab').forEach(function (t) { t.addEventListener('click', function () { stopTour(); setMode(t.dataset.mode); }); });
    $('#rs-undo').addEventListener('click', function () { var d = D(), u = d.undo.pop(); if (!u) return; d.paint = u.paint; d.stickers = u.stickers; if (u.pstk) d.pstk = u.pstk; if (inPano) panoCompose(); if (u.gone && u.gone.join() !== d.gone.join()) { d.gone = u.gone; rebuildSrc(); } markObjs(); sel = null; drawStickers(); composePaint(); markSurf(); $('#rs-undo').disabled = !d.undo.length; });
    $('#rs-reset').addEventListener('click', function () { var d = D(); stopTour(); if (d.paint.some(Boolean) || d.stickers.length || d.gone.length) { snap(); d.paint = d.paint.map(function () { return null; }); d.stickers = []; if (d.gone.length) { d.gone = []; rebuildSrc(); } markObjs(); sel = null; drawStickers(); composePaint(); markSurf(); } setScene(SCENES[0]); bright = 1; $('#rs-b').value = 100; toast('Back to the original. Undo brings it back.'); });
    $('#rs-surprise').addEventListener('click', function () {
      stopTour(); scheme(PALETTES[Math.floor(Math.random() * PALETTES.length)], true);
    });
    /* before / after divider: left side shows the untouched photo */
    var sp = $('.rs-split'), cmp = $('#rs-compare');
    function setSplit(f) { split = f; sp.style.left = f * 100 + '%'; sp.setAttribute('aria-valuenow', Math.round(f * 100)); stage.classList.toggle('comparing', f > 0); cmp.setAttribute('aria-pressed', String(f > 0)); kick(); }
    cmp.addEventListener('click', function () { stopTour(); setSplit(split > 0 ? 0 : .5); });
    sp.addEventListener('pointerdown', function (e) { e.stopPropagation(); sp.setPointerCapture(e.pointerId); sp.onpointermove = function (m) { var b = stage.getBoundingClientRect(); setSplit(Math.max(.02, Math.min(.98, (m.clientX - b.left) / b.width))); }; });
    sp.addEventListener('pointerup', function () { sp.onpointermove = null; });
    sp.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') setSplit(Math.max(.02, split - .05)); if (e.key === 'ArrowRight') setSplit(Math.min(.98, split + .05)); });
    /* save / share */
    var modal = $('.rs-modal'), out = $('#rs-out'), dl = $('#rs-dl'), shareB = $('#rs-share');
    $('#rs-save').addEventListener('click', function () {
      stopTour(); select(null); var ss = split; split = 0; wipe = null; cur = target(); draw(cur, (performance.now() - t0) / 1000, 9);
      var c = document.createElement('canvas'); c.width = W; c.height = H; var x = c.getContext('2d'); if (inPano) { drawPano(cur); x.drawImage(pcv, 0, 0, W, H); } else x.drawImage(gl ? glc : base, 0, 0);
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
      if ((e.key === 'Delete' || e.key === 'Backspace') && sel && mode === 'decor' && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) removeSel();
    });
  }
  function scheme(p, withLight) {
    whenReady(function () {
      var d = D(); snap(); d.paint = ROOMS[room].surf.map(function (n, j) { return p[1][j % p[1].length]; });
      composePaintWipe([W / 2, H / 2]); markSurf();
      if (withLight) { var ls = SCENES.filter(function (s) { return ['day', 'golden', 'warm', 'neon'].indexOf(s.id) >= 0; }); setScene(ls[Math.floor(Math.random() * ls.length)]); toast('✦ ' + p[0] + ' in ' + scene.n.toLowerCase()); }
      else toast('✦ ' + p[0]);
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
    root.addEventListener('pointerdown', function (e) { if (e.target.closest('.rs-scene,.rs-tab,input,.rs-act,.rs-room,.rs-split,.rs-obj,.rs-swatch,.rs-var,.rs-cat,.rs-pal')) stopTour(); }, true);
  }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); start(); } }, { rootMargin: '600px 0px' });
    io.observe(root);
  } else start();
  if (location.hash === '#studio') start();
  window.__rs = { pano: function (on) { setPano(on); }, look: function (y, p) { yaw = y; pitch = p || 0; kick(); }, toggleObj: function (k) { toggleObj(k); }, go: go, setScene: function (id) { setScene(SCENES.filter(function (s) { return s.id === id; })[0]); }, setMode: setMode, addDecor: addDecor, applyColor: applyColor, pickSurf: pickSurf, scheme: function (i) { scheme(PALETTES[i]); }, split: function (f) { $('#rs-compare').click(); } };
})();
