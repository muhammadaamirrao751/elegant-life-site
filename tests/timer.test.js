"use strict";
const test = require("node:test");
const assert = require("node:assert");

const load = () => import("../timer/worker.mjs");
const reply = (status, seen) => async (url, opts) => {
  seen.push({ url, opts });
  return { ok: status < 300, status, text: async () => "no" };
};

test("the outside timer presses Run workflow on main", async () => {
  const seen = [];
  await (await load()).start({ GH_TOKEN: "test-key" }, reply(204, seen));
  assert.strictEqual(seen.length, 1);
  assert.match(seen[0].url, /muhammadaamirrao751\/elegant-life-site\/actions\/workflows\/update\.yml\/dispatches$/);
  assert.strictEqual(seen[0].opts.method, "POST");
  assert.strictEqual(seen[0].opts.headers.Authorization, "Bearer test-key");
  assert.deepStrictEqual(JSON.parse(seen[0].opts.body), { ref: "main" });
});

test("the outside timer reports a refused start", async () => {
  const worker = await load();
  await assert.rejects(worker.start({ GH_TOKEN: "old" }, reply(401, [])), /401/);
});

test("the outside timer says when no key is set", async () => {
  const worker = await load();
  await assert.rejects(worker.start({}, reply(204, [])), /GH_TOKEN/);
});
