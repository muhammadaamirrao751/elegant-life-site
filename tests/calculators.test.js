// Run with: node --test tests/
// Runs the same calculator code the pages run. Expected values were worked out by hand or from
// the published formula, not by running our code. Vectors for slugs that do not exist yet are skipped.
const { test } = require('node:test');
const assert = require('node:assert');
const { execFileSync } = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const root = path.join(__dirname, '..');
const python = process.platform === 'win32' ? 'python' : 'python3';
const calcs = JSON.parse(execFileSync(python, [path.join(__dirname, 'dump.py')], { encoding: 'utf8' }));
const vectors = require('./vectors.json');

const ctx = { crypto: require('node:crypto').webcrypto, Uint32Array };
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(root, 'assets', 'toolbox.js'), 'utf8'), ctx);
ctx.date = (t) => new Date(t).toISOString().slice(0, 10); // same output on every computer

function values(calc, given) {
  const v = {};
  for (const f of calc.fields) {
    const x = f.id in given ? given[f.id] : f.kind === 'select' ? f.value[0]?.[0] ?? '' : f.value;
    if (f.kind === 'number') v[f.id] = x === '' ? NaN : +x;
    else if (f.kind === 'date') v[f.id] = x ? Date.parse(x + 'T00:00:00Z') : NaN;
    else v[f.id] = x;
  }
  return v;
}

function run(slug, given) {
  const calc = calcs[slug];
  ctx.__v = values(calc, given);
  ctx.__f = calc.fields.filter((f) => f.kind === 'number').map((f) => ({ id: f.id, label: f.label, ...f.rules }));
  // timeout: a calculator that loops forever must fail, not hang the tests
  return vm.runInContext(`answer(function(v){${calc.code}}, __v, __f)`, ctx, { timeout: 2000 });
}

for (const [i, t] of vectors.answers.entries()) {
  if (!calcs[t.slug]) continue;
  test(`${t.slug} answer ${i}`, () => {
    const got = run(t.slug, t.in);
    assert.ok(got.ok, 'refused: ' + JSON.stringify(got.rows));
    const rows = Object.fromEntries(got.rows);
    for (const [label, expected] of Object.entries(t.out)) assert.strictEqual(rows[label], expected, label);
  });
}

for (const [i, t] of vectors.refused.entries()) {
  if (!calcs[t.slug]) continue;
  test(`${t.slug} refuses ${JSON.stringify(t.in)} (${i})`, () => {
    const got = run(t.slug, t.in);
    assert.strictEqual(got.ok, false, 'accepted: ' + JSON.stringify(got.rows.slice(0, 3)));
    assert.ok(!/NaN|Infinity|-\d/.test(got.rows[0][1]), 'message shows a broken number: ' + got.rows[0][1]);
  });
}

test('every calculator has a worked-answer test', () => {
  const covered = new Set(vectors.answers.map((t) => t.slug));
  assert.deepStrictEqual(Object.keys(calcs).filter((s) => !covered.has(s)), []);
});

test('every calculator accepts its own example values', () => {
  const failed = Object.keys(calcs).filter((s) => {
    const needsInput = calcs[s].fields.some((f) => (f.kind === 'date' && !f.value) || (f.kind === 'select' && !f.value.length));
    return !needsInput && !run(s, {}).ok;
  });
  assert.deepStrictEqual(failed, []);
});

test('scientific: a missing bracket and tan(90) are not answers', () => {
  assert.strictEqual(ctx.science('(2+3', true), 'Check your sum');
  assert.strictEqual(ctx.science('sin(30', true), 'Check your sum');
  assert.strictEqual(ctx.science('tan(90)', true), 'Check your sum');
  assert.strictEqual(ctx.science('(2+3)*4^2', true), '80');
  assert.strictEqual(ctx.science('tan(45)', true), '1');
});
