// The unit lists belong to the unit converter only. Other pages also use ids "from" and "to".
const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

function load() {
  const ctx = { Option: function (t, v) { this.text = t; this.value = v; }, document: { createElement: () => ({ appendChild() {} }) } };
  vm.createContext(ctx);
  vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'assets', 'toolbox.js'), 'utf8'), ctx);
  return ctx;
}
const box = (tagName, options, value) => ({ tagName, options, value, added: 0, appendChild() { this.added++; } });

test('empty unit selects are filled', () => {
  const from = box('SELECT', [], ''), to = box('SELECT', [], '');
  load().fillUnits(from, to);
  assert.ok(from.added > 0 && to.added > 0);
  assert.equal(from.value, 'Length|metre');
  assert.equal(to.value, 'Length|foot');
});
test('number boxes called from and to are left alone', () => {
  const from = box('INPUT', undefined, '20'), to = box('INPUT', undefined, '80');
  load().fillUnits(from, to);
  assert.deepEqual([from.value, to.value, from.added], ['20', '80', 0]);
});
test('selects that already have choices are left alone', () => {
  const from = box('SELECT', [1, 2], 'Australia/Sydney'), to = box('SELECT', [1, 2], 'Europe/London');
  load().fillUnits(from, to);
  assert.deepEqual([from.value, to.value, to.added], ['Australia/Sydney', 'Europe/London', 0]);
});
