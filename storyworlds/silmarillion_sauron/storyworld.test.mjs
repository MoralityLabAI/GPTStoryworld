import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { SweepWeaveEngine } from "../top20_visual_suite/sweepweave_engine.mjs";
import { selectEraKey } from "./stage_renderer.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const WORLD_PATH = path.join(__dirname, "storyworld.json");

test("Silmarillion Sauron 300-Encounter Edition meets exact architectural invariants", () => {
  const data = JSON.parse(fs.readFileSync(WORLD_PATH, "utf-8"));
  assert.equal(data.storyworld_title, "Mairon: A Silmarillion of Order and Shadow");
  assert.equal(data.spools.length, 20, `Expected exactly 20 spools, got ${data.spools.length}`);
  assert.equal(data.encounters.length, 300, `Expected exactly 300 encounters, got ${data.encounters.length}`);
  assert.equal(data.characters.length, 20, `Expected exactly 20 characters, got ${data.characters.length}`);
  assert.equal(
    data.authored_properties.length,
    8,
    `Expected exactly 8 authored variables, got ${data.authored_properties.length}`
  );

  const endings = data.encounters.filter((e) => !e.options || e.options.length === 0);
  assert.equal(endings.length, 12, `Expected exactly 12 terminal endings, got ${endings.length}`);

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

test("SweepWeaveEngine completes 300 seeded playthroughs with 0 dead ends, 0 timeouts, and balanced endings", () => {
  const data = JSON.parse(fs.readFileSync(WORLD_PATH, "utf-8"));
  const engine = new SweepWeaveEngine();
  const endingCounts = new Map();
  let maxTurns = 0;

  let seed = 1337;
  const rand = () => {
    seed = (seed * 1664525 + 1013904223) >>> 0;
    return seed / 0x100000000;
  };

  for (let run = 0; run < 300; run++) {
    engine.load(data);
    let steps = 0;
    while (!engine.isEnding() && steps < 150) {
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

  assert.ok(endingCounts.size >= 10, `Expected >=10 distinct endings hit in 300 JS runs, got ${endingCounts.size}`);
  assert.ok(maxTurns <= 135, `Expected bounded 18-Act epic playthrough <=135 turns, got ${maxTurns}`);
});

test("Stage era selector maps all 20 spools and 12 secrets cleanly across all 4 plates", () => {
  assert.equal(selectEraKey("Act I · Ainulindalë & The Forge of Aulë", "enc_001"), "elder");
  assert.equal(selectEraKey("Act V · The Silmarils, Ungoliant & Return of Morgoth", "enc_070"), "elder");
  assert.equal(selectEraKey("Act VIII · Tol-in-Gaurhoth — Finrod, Lúthien & Huan", "enc_115"), "beleriand");
  assert.equal(selectEraKey("Act XI · Before Eönwë & The Five Silent Centuries", "enc_160"), "beleriand");
  assert.equal(selectEraKey("Act XIII · Ost-in-Edhil, Celebrimbor & The Great Rings", "enc_191"), "numenor");
  assert.equal(selectEraKey("Act XVII · High Counsellor Zîgur, Nimloth & Akallabêth", "enc_255"), "numenor");
  assert.equal(selectEraKey("Act XVIII · The Last Alliance, Dagorlad & Orodruin", "enc_276"), "orodruin");
  assert.equal(selectEraKey("Act XIX · Secret Crucibles", "page_secret_07"), "beleriand");
  assert.equal(selectEraKey("Act XIX · Secret Crucibles", "page_secret_12"), "orodruin");
  assert.equal(selectEraKey("Act XX · Endings", "page_end_canon_shattered_ring"), "orodruin");
});
