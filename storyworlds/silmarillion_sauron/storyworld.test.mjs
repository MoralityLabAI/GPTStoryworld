import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { SweepWeaveEngine } from "../top20_visual_suite/sweepweave_engine.mjs";
import { selectEraKey } from "./stage_renderer.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const WORLD_PATH = path.join(__dirname, "storyworld.json");

test("Silmarillion Sauron storyworld loads cleanly and meets vast scale invariants", () => {
  const data = JSON.parse(fs.readFileSync(WORLD_PATH, "utf-8"));
  assert.equal(data.storyworld_title, "Mairon: A Silmarillion of Order and Shadow");
  assert.ok(data.encounters.length >= 130, `Expected >=130 encounters, got ${data.encounters.length}`);
  assert.equal(data.characters.length, 12);
  assert.equal(data.spools.length, 10);

  const endings = data.encounters.filter((e) => !e.options || e.options.length === 0);
  assert.equal(endings.length, 16, `Expected 16 terminal endings, got ${endings.length}`);

  const assets = [
    "assets/plate_first_age_angband.webp",
    "assets/plate_beleriand_gaurhoth.webp",
    "assets/plate_annatar_numenor.webp",
    "assets/plate_orodruin_baraddur.webp",
  ];
  for (const rel of assets) {
    const full = path.join(__dirname, rel);
    assert.ok(fs.existsSync(full), `Missing key art WebP plate: ${rel}`);
    assert.ok(fs.statSync(full).size > 20_000, `Art plate looks unexpectedly small: ${rel}`);
  }
});

test("SweepWeaveEngine completes 300 seeded playthroughs with 0 dead ends, 0 timeouts, and rich ending diversity", () => {
  const data = JSON.parse(fs.readFileSync(WORLD_PATH, "utf-8"));
  const engine = new SweepWeaveEngine();
  const endingCounts = new Map();
  let maxTurns = 0;

  // Deterministic LCG PRNG
  let seed = 1337;
  const rand = () => {
    seed = (seed * 1664525 + 1013904223) >>> 0;
    return seed / 0x100000000;
  };

  for (let run = 0; run < 300; run++) {
    engine.load(data);
    let steps = 0;
    while (!engine.isEnding() && steps < 120) {
      const opts = engine.getVisibleOptions();
      assert.ok(opts.length >= 1, `Softlock on run ${run} at ${engine.getCurrentEncounter()?.id}`);
      const choice = opts[Math.floor(rand() * opts.length)];
      const res = engine.chooseOption(choice.id);
      assert.ok(res && res.nextEncounter, `Invalid transition on run ${run}`);
      steps++;
    }
    assert.ok(engine.isEnding(), `Timeout on run ${run} after ${steps} steps`);
    if (steps > maxTurns) maxTurns = steps;
    const eid = engine.getCurrentEncounter().id;
    endingCounts.set(eid, (endingCounts.get(eid) || 0) + 1);
  }

  assert.ok(endingCounts.size >= 12, `Expected >=12 distinct endings hit in 300 JS runs, got ${endingCounts.size}`);
  assert.ok(maxTurns <= 80, `Expected bounded epic playthrough <=80 turns, got ${maxTurns}`);
});

test("Stage era selector maps spools and secrets across all 4 plates", () => {
  assert.equal(selectEraKey("Act I · The Music", "enc_001"), "elder");
  assert.equal(selectEraKey("Act III · Beleriand", "enc_035"), "beleriand");
  assert.equal(selectEraKey("Act VII · Akallabêth", "enc_090"), "numenor");
  assert.equal(selectEraKey("Act VIII · Orodruin", "enc_112"), "orodruin");
});
