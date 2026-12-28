/* node tests/withdraw.test.mjs : the withdrawal function never says "received" unless the statement was stored. */
import assert from "node:assert/strict";
import { onRequestPost } from "../functions/api/withdraw.js";

const U = "https://site.example", env = { WITHDRAW_HOOK: "https://hook.example/exec", WITHDRAW_KEY: "k" };
let sent = [], answer = () => new Response('{"ok":true}');
globalThis.fetch = async (u, o) => { sent.push([u, JSON.parse(o.body)]); return answer(); };
const post = (b, e = env, h = {}) => onRequestPost({ env: e, request: new Request(U + "/api/withdraw", { method: "POST", body: typeof b === "string" ? b : JSON.stringify(b), headers: { origin: U, ...h } }) });
const good = { name: "Ann Test", email: "ann@example.com", product: "LBO model template", order: "" };

let r = await post(good), a = await r.json();
assert.equal(r.status, 200); assert.match(a.ref, /^W-\d{8}-[0-9A-F]{6}$/); assert.ok(Math.abs(Date.now() - Date.parse(a.at)) < 5000);
assert.deepEqual(sent[0], [env.WITHDRAW_HOOK, { key: "k", at: a.at, ref: a.ref, ...good }]);
sent = [];
for (const b of ["{", "null", { ...good, name: " " }, { ...good, product: "" }, { ...good, email: "x" }, { ...good, email: "a@b.co, c@d.co" }, "x".repeat(2100)]) assert.equal((await post(b)).status, 400);
assert.equal((await post(good, env, { origin: "https://evil.example" })).status, 403);
assert.equal((await post(good, {})).status, 503);
assert.equal(sent.length, 0);
for (const f of [() => new Response("oops", { status: 500 }), () => new Response('{"ok":false}'), () => new Response("<html>"), () => { throw new Error("down"); }]) { answer = f; assert.equal((await post(good)).status, 502); }
answer = () => new Response('{"ok":true}'); sent = [];
await post({ ...good, name: "Ann\nBcc: x@y.co" }); assert.ok(!sent[0][1].name.includes("\n"));
console.log("withdraw: all checks passed");
