/* Elegant Life calculators. Everything runs on the visitor's device. */
var DAY = 864e5;
function num(x, dp) {
  if (!isFinite(x)) return '–';
  return x.toLocaleString(undefined, { maximumFractionDigits: dp == null ? 2 : dp });
}
function money(x) {
  return isFinite(x) ? x.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 }) : '–';
}
/* Equal payment on a loan: r is the rate per period, n the number of periods. */
function pmt(amount, r, n) { return r ? amount * r / (1 - Math.pow(1 + r, -n)) : amount / n; }
/* Starting sum plus a payment at the end of each period. */
function grow(start, pay, r, n) { var f = Math.pow(1 + r, n); return start * f + (r ? pay * (f - 1) / r : pay * n); }
var IMP = false, LB = 0.45359237;
/* A weight, or a weight range, in the chosen unit. */
function wt(a, b) {
  var k = IMP ? 1 / LB : 1;
  return num(a * k) + (b == null ? '' : ' to ' + num(b * k)) + (IMP ? ' lb' : ' kg');
}
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a || 1; }
function hms(s) {
  s = Math.round(s);
  var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60;
  return (h ? h + ':' + (m < 10 ? '0' : '') : '') + m + ':' + (x < 10 ? '0' : '') + x;
}
function today() { var d = new Date(); return Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()); }
function date(t) {
  return new Date(t).toLocaleDateString(undefined, { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
}
/* Whole years, months and days from a to b. */
function ymd(a, b) {
  var x = new Date(a), months = 0;
  var add = function (n) {
    var y = x.getUTCFullYear(), m = x.getUTCMonth() + n;
    var last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return Date.UTC(y, m, Math.min(x.getUTCDate(), last));
  };
  while (add(months + 1) <= b) months++;
  return [Math.floor(months / 12), months % 12, Math.round((b - add(months)) / DAY)];
}
function lines(text) {
  return String(text).split(/\n/).map(function (l) { return l.trim().split(/[\s,;]+/); }).filter(function (r) { return r[0]; });
}
/* Fair random whole number from 0 to n - 1. */
function rand(n) {
  if (!(n >= 1 && n <= 4294967296)) throw 0;
  var buf = new Uint32Array(1), limit = 4294967296 - 4294967296 % n;
  do { crypto.getRandomValues(buf); } while (buf[0] >= limit);
  return buf[0] % n;
}

/* Scientific calculator: a small parser, so typed text is never run as code. */
function science(text, degrees) {
  var s = String(text).replace(/\s+/g, '').toLowerCase().replace(/×/g, '*').replace(/÷/g, '/').replace(/π/g, 'pi');
  var i = 0, bad = 'Check your sum';
  var turn = degrees ? Math.PI / 180 : 1;
  var F = {
    sin: function (x) { return Math.sin(x * turn); }, cos: function (x) { return Math.cos(x * turn); },
    tan: function (x) { return Math.abs(Math.cos(x * turn)) < 1e-12 ? NaN : Math.tan(x * turn); }, sqrt: Math.sqrt, log: Math.log10, ln: Math.log
  };
  function eat(c) { if (s[i] === c) { i++; return true; } return false; }
  function sum() { var v = product(); for (;;) { if (eat('+')) v += product(); else if (eat('-')) v -= product(); else return v; } }
  function product() {
    var v = signed();
    for (;;) {
      if (eat('*')) v *= signed(); else if (eat('/')) v /= signed(); else if (eat('%')) v %= signed(); else return v;
    }
  }
  function signed() { if (eat('-')) return -signed(); if (eat('+')) return signed(); return power(); }
  function power() { var v = factorial(); return eat('^') ? Math.pow(v, signed()) : v; }
  function factorial() {
    var v = atom();
    while (eat('!')) {
      if (v < 0 || v % 1 || v > 170) throw 0;
      var r = 1; for (var k = 2; k <= v; k++) r *= k; v = r;
    }
    return v;
  }
  function atom() {
    if (eat('(')) { var v = sum(); if (!eat(')')) throw 0; return v; }
    var m = /^(\d+\.?\d*|\.\d+)/.exec(s.slice(i));
    if (m) { i += m[0].length; return +m[0]; }
    m = /^(sin|cos|tan|sqrt|log|ln|pi|e)/.exec(s.slice(i));
    if (!m) throw 0;
    i += m[0].length;
    if (m[0] === 'pi') return Math.PI;
    if (m[0] === 'e') return Math.E;
    if (!eat('(')) throw 0;
    var a = sum(); if (!eat(')')) throw 0; return F[m[0]](a);
  }
  try {
    var out = sum();
    return i === s.length && isFinite(out) ? String(+out.toPrecision(12)) : bad;
  } catch (e) { return bad; }
}

/* Units: size of one unit in the base unit of its kind. Temperature is handled apart. */
var UNITS = {
  Length: { millimetre: 0.001, centimetre: 0.01, metre: 1, kilometre: 1000, inch: 0.0254, foot: 0.3048, yard: 0.9144, mile: 1609.344 },
  Weight: { gram: 0.001, kilogram: 1, tonne: 1000, ounce: 0.028349523125, pound: 0.45359237, stone: 6.35029318 },
  Temperature: { Celsius: 1, Fahrenheit: 1, Kelvin: 1 },
  Area: { 'square metre': 1, 'square foot': 0.09290304, 'square yard': 0.83612736, acre: 4046.8564224, hectare: 10000 },
  Volume: { millilitre: 0.001, litre: 1, 'US cup': 0.2365882365, 'US pint': 0.473176473, 'US gallon': 3.785411784, 'cubic metre': 1000 },
  Speed: { 'km per hour': 1, 'miles per hour': 1.609344, 'metres per second': 3.6, knot: 1.852 },
  Data: { byte: 1, kilobyte: 1e3, megabyte: 1e6, gigabyte: 1e9, terabyte: 1e12 }
};
function convert(x, from, to) {
  var a = from.split('|'), b = to.split('|');
  if (a[0] !== b[0]) return 'Choose two units of the same kind';
  if (a[0] === 'Temperature') {
    var c = a[1] === 'Celsius' ? x : a[1] === 'Kelvin' ? x - 273.15 : (x - 32) * 5 / 9;
    return num(b[1] === 'Celsius' ? c : b[1] === 'Kelvin' ? c + 273.15 : c * 9 / 5 + 32, 4) + ' ' + b[1];
  }
  var r = x * UNITS[a[0]][a[1]] / UNITS[b[0]][b[1]];
  return (Math.abs(r) >= 1e-4 && Math.abs(r) < 1e15 ? num(r, 6) : r.toPrecision(6)) + ' ' + b[1];
}

/* Binary and hex arithmetic on whole numbers of any length. */
function baseMath(v, base, ok, name, help) {
  var x = String(v.x).trim(), y = String(v.y).trim();
  if (!ok.test(x) || !ok.test(y)) return [['Check your numbers', help]];
  var read = function (t) { return BigInt((base === 2 ? '0b' : '0x') + t); };
  var a = read(x), b = read(y), zero = BigInt(0);
  if (v.op === '/' && b === zero) return [['Check your numbers', 'Cannot divide by zero']];
  var r = v.op === '+' ? a + b : v.op === '-' ? a - b : v.op === '*' ? a * b : a / b;
  var sign = r < zero ? '-' : '', m = r < zero ? -r : r;
  var rows = [[name, sign + m.toString(base).toUpperCase()], ['Decimal', r.toString()]];
  rows.push(base === 2 ? ['Hex', sign + m.toString(16).toUpperCase()] : ['Binary', sign + m.toString(2)]);
  if (v.op === '/') rows.push(['Remainder (decimal)', (a % b).toString()]);
  if (base === 2) {
    var one = BigInt(1), bits = 8;
    while (bits < 256 && (r < zero ? m > (one << BigInt(bits - 1)) : m >= (one << BigInt(bits)))) bits *= 2;
    var full = (r < zero ? (one << BigInt(bits)) - m : m).toString(2);
    while (full.length < bits) full = '0' + full;
    rows.push([r < zero ? "Two's complement (" + bits + ' bits)' : 'Padded to ' + bits + ' bits', full]);
  }
  return rows;
}

/* One value shown in every other unit of a table: id -> [label, size in the base unit]. */
function scale(v, T) {
  var base = v.x * T[v.from][1];
  return Object.keys(T).filter(function (k) { return k !== v.from; }).map(function (k) {
    return [T[k][0], (base / T[k][1]).toLocaleString(undefined, { maximumSignificantDigits: 8 })];
  });
}
/* A wall-clock date and time in one city, read in another. */
function zones(v) {
  var m = /^([01]?\d|2[0-3]):([0-5]\d)$/.exec(String(v.time).trim());
  if (isNaN(v.day)) return [['Pick a date', 'Choose a date']];
  if (!m) return [['Check your time', 'Write the time like 14:30']];
  var wall = function (t, z) {
    var p = {};
    new Intl.DateTimeFormat('en-GB', { timeZone: z, hourCycle: 'h23', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' })
      .formatToParts(new Date(t)).forEach(function (x) { p[x.type] = +x.value; });
    return Date.UTC(p.year, p.month - 1, p.day, p.hour % 24, p.minute);
  };
  var asked = v.day + m[1] * 36e5 + m[2] * 6e4;
  var t = asked - (wall(asked, v.from) - asked);
  t = asked - (wall(t, v.from) - t);
  var there = wall(t, v.to), hours = (there - asked) / 36e5, d = new Date(there);
  var two = function (k) { return (k < 10 ? '0' : '') + k; };
  var diff = hours ? num(Math.abs(hours)) + (Math.abs(hours) === 1 ? ' hour ' : ' hours ') + (hours > 0 ? 'ahead' : 'behind') : 'Same time';
  return [['Time there', two(d.getUTCHours()) + ':' + two(d.getUTCMinutes())], ['Date there', date(there)], ['Difference', diff]];
}

/* Why a number cannot be used, or '' when it can. f holds the field's label and rules. */
function problem(f, x) {
  var say = function (t) { return f.label.replace(/\s*\(.*\)$/, '') + ' ' + t; };
  if (!isFinite(x)) return say('needs a number');
  if (f.gt != null && !(x > f.gt)) return say('must be more than ' + f.gt);
  if (f.min != null && x < f.min) return say(f.min === 0 ? 'cannot be less than 0' : 'must be at least ' + f.min);
  if (f.max != null && x > f.max) return say('must be ' + f.max + ' or less');
  if (f.int && x % 1) return say('must be a whole number');
  return '';
}

/* Check the numbers, then work out the rows. ok is false when the rows are a message, not an answer. */
function answer(calculate, v, fields) {
  var no = function (text) { return { ok: false, rows: [['Check your numbers', text]] }; };
  for (var i = 0; i < fields.length; i++) {
    var why = problem(fields[i], v[fields[i].id]);
    if (why) return no(why);
  }
  var rows;
  try { rows = calculate(v); } catch (e) { return no('This cannot be worked out'); }
  rows = rows.map(function (r) {
    var x = String(r[1]);
    return [r[0], /(^|[^a-z])(NaN|Infinity)/.test(x) || /^–/.test(x) ? 'Cannot be worked out' : x];
  });
  return { ok: !/^(Check|Not a|Pick a|Fill in|This payment)/.test(rows[0][0]), rows: rows };
}

/* The unit converter ships two empty lists. Fields named from and to elsewhere are not touched. */
function fillUnits(from, to) {
  var empty = function (x) { return x && x.tagName === 'SELECT' && !x.options.length; };
  if (!empty(from) || !empty(to)) return;
  [from, to].forEach(function (sel, n) {
    Object.keys(UNITS).forEach(function (kind) {
      var g = document.createElement('optgroup'); g.label = kind;
      Object.keys(UNITS[kind]).forEach(function (u) { g.appendChild(new Option(u, kind + '|' + u)); });
      sel.appendChild(g);
    });
    sel.value = n ? 'Length|foot' : 'Length|metre';
  });
}

function tool(calculate) {
  var form = document.getElementById('calc'), out = document.getElementById('out');
  var from = document.getElementById('from'), to = document.getElementById('to');
  fillUnits(from, to);
  var units = document.getElementById('units');
  function switchUnits() {
    IMP = units.value === 'i';
    [].forEach.call(form.querySelectorAll('input[data-q]'), function (e) {
      var q = e.getAttribute('data-q'), text = e.parentNode.firstChild, v = +e.value;
      if (q === 'height') {
        var ft = document.getElementById('ft'), inch = document.getElementById('inch');
        if (IMP) { var t = Math.round(v / 2.54); ft.value = Math.floor(t / 12); inch.value = t % 12; }
        else e.value = Math.round((+ft.value * 12 + +inch.value) * 2.54);
        return;
      }
      var size = q === 'weight' ? LB : 2.54;
      e.value = Math.round((IMP ? v / size : v * size) * 10) / 10;
      text.textContent = text.textContent.replace(/\((cm|kg|inches|lb)/, '(' + (q === 'weight' ? (IMP ? 'lb' : 'kg') : (IMP ? 'inches' : 'cm')));
    });
    [].forEach.call(form.querySelectorAll('[data-imperial]'), function (l) { l.hidden = !IMP; });
    [].forEach.call(form.querySelectorAll('[data-metric]'), function (l) { l.hidden = IMP; });
  }
  if (units) units.addEventListener('change', switchUnits);
  function rules() {
    return [].map.call(form.querySelectorAll('input[type=number]'), function (e) {
      var l = e.closest('label'), f = { id: e.id, label: l ? l.firstChild.textContent.trim() : e.id };
      ['min', 'max', 'gt'].forEach(function (k) { if (e.hasAttribute('data-' + k)) f[k] = +e.getAttribute('data-' + k); });
      f.int = e.hasAttribute('data-int');
      return f;
    });
  }
  function values() {
    var v = {};
    [].forEach.call(form.querySelectorAll('input,select,textarea'), function (e) {
      if (e.type === 'checkbox') v[e.id] = e.checked;
      else if (e.type === 'number') v[e.id] = e.value === '' ? NaN : +e.value;
      else if (e.type === 'date') v[e.id] = e.value ? Date.parse(e.value + 'T00:00:00Z') : NaN;
      else v[e.id] = e.value;
    });
    if (IMP) {
      [].forEach.call(form.querySelectorAll('input[data-q]'), function (e) {
        var q = e.getAttribute('data-q');
        v[e.id] = q === 'height' ? (v.ft * 12 + v.inch) * 2.54 : v[e.id] * (q === 'weight' ? LB : 2.54);
      });
    }
    return v;
  }
  var last = [];
  function inputRows() {
    var r = [];
    [].forEach.call(form.querySelectorAll('input,select,textarea'), function (e) {
      var l = e.closest('label'), name = e.id, val;
      if (l && l.hidden) return;
      if (l) [].some.call(l.childNodes, function (n) { if (n.nodeType === 3 && n.textContent.trim()) { name = n.textContent.trim(); return true; } });
      if (e.type === 'checkbox') val = e.checked ? 'Yes' : 'No';
      else if (e.tagName === 'SELECT') val = e.options[e.selectedIndex].text;
      else val = e.value.replace(/\n/g, ' / ');
      r.push([name, val]);
    });
    return r;
  }
  function report() {
    var h1 = document.querySelector('h1').textContent, when = new Date().toISOString().slice(0, 10);
    return { title: h1, when: when, ins: inputRows(), outs: last };
  }
  function save(name, type, text) {
    var blob = new Blob(['\ufeff' + text], { type: type + ';charset=utf-8' }), a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }
  function csvCell(x) { x = String(x); return /[",\n]/.test(x) ? '"' + x.replace(/"/g, '""') + '"' : x; }
  var bar = document.getElementById('savebar');
  if (bar) {
    var slug = location.pathname.split('/').pop().replace(/\.html$/, '') || 'result';
    var act = {
      txt: function () {
        var r = report(), t = r.title + ' (Elegant Life)\r\n' + r.when + '\r\n\r\nYOU ENTERED\r\n';
        r.ins.forEach(function (x) { t += x[0] + ': ' + x[1] + '\r\n'; });
        t += '\r\nRESULT\r\n';
        r.outs.forEach(function (x) { t += x[0] + ': ' + x[1] + '\r\n'; });
        save(slug + '-result.txt', 'text/plain', t + '\r\n' + location.href.split('#')[0] + '\r\nEstimate only.\r\n');
      },
      csv: function () {
        var r = report(), t = 'Section,Item,Value\r\n';
        r.ins.forEach(function (x) { t += ['Input', x[0], x[1]].map(csvCell).join(',') + '\r\n'; });
        r.outs.forEach(function (x) { t += ['Result', x[0], x[1]].map(csvCell).join(',') + '\r\n'; });
        save(slug + '-result.csv', 'text/csv', t);
      },
      png: function () {
        var r = report(), W = 1080, pad = 60, c = document.createElement('canvas'), x = c.getContext('2d');
        var SERIF = '"Cormorant Garamond", Georgia, serif', SANS = 'Archivo, Arial, sans-serif';
        function wrap(text, font, width) {
          x.font = font; var words = String(text).split(' '), lines = [], cur = '';
          words.forEach(function (w) { var t = cur ? cur + ' ' + w : w; if (x.measureText(t).width > width && cur) { lines.push(cur); cur = w; } else cur = t; });
          if (cur) lines.push(cur); return lines;
        }
        var blocks = [], y = 150;
        blocks.push(['h', r.title, 64, SERIF, '#d4af37']);
        blocks.push(['t', 'You entered', 30, SANS, '#9aa3b2']);
        r.ins.forEach(function (i) { blocks.push(['row', i[0], i[1], 32]); });
        blocks.push(['t', 'Result', 30, SANS, '#9aa3b2']);
        r.outs.forEach(function (o, n) { blocks.push(['row', o[0], o[1], n ? 32 : 44]); });
        var H = 0; var plan = [];
        blocks.forEach(function (b) {
          if (b[0] === 'row') {
            var l = wrap(b[1] + ': ' + b[2], (b[3] > 40 ? '600 ' : '') + b[3] + 'px ' + SANS, W - pad * 2);
            plan.push([b, l, b[3] + 12]); H += l.length * (b[3] + 12) + 8;
          } else { plan.push([b, [b[1]], b[2] + 18]); H += b[2] + 30; }
        });
        c.width = W; c.height = Math.max(700, 150 + H + 150);
        x.fillStyle = '#05070c'; x.fillRect(0, 0, W, c.height);
        x.fillStyle = '#d4af37'; x.fillRect(0, 0, W, 10);
        y = 110; x.textBaseline = 'alphabetic';
        plan.forEach(function (p) {
          var b = p[0], lines = p[1];
          if (b[0] === 'row') x.font = (b[3] > 40 ? '600 ' : '') + b[3] + 'px ' + SANS, x.fillStyle = b[3] > 40 ? '#f0d77a' : '#f3efe6';
          else x.font = (b[0] === 'h' ? '600 ' : '') + b[2] + 'px ' + b[3], x.fillStyle = b[4];
          lines.forEach(function (ln) { x.fillText(ln, pad, y); y += p[2]; });
          y += b[0] === 'row' ? 8 : 12;
        });
        x.font = '600 30px ' + SERIF; x.fillStyle = '#d4af37'; x.fillText('elegantlifeguides.com', pad, c.height - 70);
        x.font = '22px ' + SANS; x.fillStyle = '#9aa3b2'; x.fillText('Estimate only. ' + r.when, pad, c.height - 34);
        var done = function (blob) {
          var a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = slug + '-result.png';
          document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
        };
        if (c.toBlob) c.toBlob(function (b) { if (b) done(b); }, 'image/png');
      },
      print: function () { window.print(); },
      copy: function (btn) {
        var r = report(), t = r.title + '\n';
        r.outs.forEach(function (x) { t += x[0] + ': ' + x[1] + '\n'; });
        var done = function () { var o = btn.textContent; btn.textContent = 'Copied'; setTimeout(function () { btn.textContent = o; }, 1500); };
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(done, function () {});
      }
    };
    bar.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('button[data-save]') : null;
      if (b) act[b.getAttribute('data-save')](b);
    });
  }
  function run() {
    var empty = [].some.call(form.querySelectorAll('input[type=number]'), function (e) { return e.value === ''; });
    var rows = empty ? [['Fill in every box', 'A number is missing']] : answer(calculate, values(), rules()).rows;
    out.textContent = '';
    last = rows.map(function (r) { return [r[0], String(r[1])]; });
    last.forEach(function (r) {
      var d = document.createElement('div'), dt = document.createElement('dt'), dd = document.createElement('dd');
      dt.textContent = r[0];
      dd.textContent = r[1];
      d.appendChild(dt); d.appendChild(dd); out.appendChild(d);
    });
  }
  /* Reset button: the browser restores the typed values, we restore the units, then work it out again. */
  var names = [].map.call(form.querySelectorAll('input[data-q]'), function (e) { return [e.parentNode.firstChild, e.parentNode.firstChild.textContent]; });
  form.addEventListener('reset', function () {
    setTimeout(function () {
      if (IMP) {
        IMP = false;
        names.forEach(function (x) { x[0].textContent = x[1]; });
        [].forEach.call(form.querySelectorAll('[data-imperial]'), function (l) { l.hidden = true; });
        [].forEach.call(form.querySelectorAll('[data-metric]'), function (l) { l.hidden = false; });
      }
      run();
    });
  });
  form.addEventListener('input', run);
  form.addEventListener('change', run);
  form.addEventListener('click', function (e) {
    var k = e.target.getAttribute && e.target.getAttribute('data-k');
    if (!k) return;
    var x = document.getElementById('x');
    if (k === 'clear') x.value = '';
    else if (k === 'back') x.value = x.value.slice(0, -1);
    else if (k !== 'again') x.value += k;
    run();
  });
  run();
}
