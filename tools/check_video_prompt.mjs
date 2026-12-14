// Run with Node against a trusted travelmidwest-app checkout:
// node tools/check_video_prompt.mjs /path/to/travelmidwest-app
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { join } from "node:path";

const app = process.argv[2];
assert.ok(app, "Supply the path to a trusted travelmidwest-app checkout");
// The app's bundler treats this standalone .js module as ES source.
const source = await readFile(join(app, "src/util/VideoLinkUtil.js"));
const { msUntilPause } = await import("data:text/javascript;base64," + source.toString("base64"));

const docs = await readFile(new URL("../gateway-api/show-camera.md", import.meta.url), "utf8");
const partner = docs.split(/\r?\n/).find(line => line.includes("`long_video_allowed`"));
assert.ok(partner?.includes("Still watching?"), "Missing partner prompt timing");
const timing = partner.match(/\bnever\b|(\d+) seconds before (?:the link expires|expiry)/i);
assert.ok(timing, "Expected a prompt lead time in seconds or 'never'");
const documentedLead = timing[1] === undefined ? null : Number(timing[1]) * 1000;

const now = 1795554030000;
const expires = now / 1000 + 4 * 3600;
const delay = msUntilPause(expires, now);
const actualLead = delay === null ? null : expires * 1000 - now - delay;
assert.equal(documentedLead, actualLead, "Partner prompt lead time in ms (null means never)");
console.log("Four-hour partner prompt agrees with the player, lead time (ms)", actualLead);
