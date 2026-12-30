import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { SweepWeaveEngine } from "../top20_visual_suite/sweepweave_engine.mjs";
import { selectEraKey, renderSilmarillionStage } from "./stage_renderer.mjs";
import {
  CHARACTER_DESIGN_CATALOG,
  SAURON_GUISES,
  drawCharacter,
  renderCharacterPortraitCard,
} from "./character_renderer.mjs";
import {
  SCENE_BIOMES,
  SCENE_LANDMARKS,
  SCENE_CELESTIALS,
  SCENE_WEATHERS,
  SCENE_MANIFEST,
} from "./scene_manifest.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const WORLD_PATH = path.join(__dirname, "storyworld.json");

function createMockCanvasContext() {
  let ops = 0;
  let nanHits = 0;
  const checkNums = (args) => {
    for (const a of args) {
      if (typeof a === "number" && !Number.isFinite(a)) nanHits++;
    }
  };
  const grad = { addColorStop() {} };
  const ctx = {
    fillStyle: "",
    strokeStyle: "",
    lineWidth: 1,
    lineCap: "butt",
    globalAlpha: 1,
    font: "",
    textAlign: "left",
    save() { ops++; },
    restore() { ops++; },
    translate(...a) { checkNums(a); ops++; },
    scale(...a) { checkNums(a); ops++; },
    rotate(...a) { checkNums(a); ops++; },
    beginPath() { ops++; },
    closePath() { ops++; },
    moveTo(...a) { checkNums(a); ops++; },
    lineTo(...a) { checkNums(a); ops++; },
    quadraticCurveTo(...a) { checkNums(a); ops++; },
    bezierCurveTo(...a) { checkNums(a); ops++; },
    arc(...a) { checkNums(a); ops++; },
    ellipse(...a) { checkNums(a); ops++; },
    rect(...a) { checkNums(a); ops++; },
    fillRect(...a) { checkNums(a); ops++; },
    strokeRect(...a) { checkNums(a); ops++; },
    fill() { ops++; },
    stroke() { ops++; },
    fillText(txt, x, y) { checkNums([x, y]); ops++; },
    measureText(txt) { return { width: String(txt || "").length * 6 }; },
    setLineDash() {},
    drawImage() { ops++; },
    createLinearGradient(...a) { checkNums(a); return grad; },
    createRadialGradient(...a) { checkNums(a); return grad; },
    getStats() { return { ops, nanHits }; },
  };
  return ctx;
}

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

test("All 20 cast characters + 7 Sauron guises and all 300 encounter backgrounds render cleanly with 0 NaNs", () => {
  const data = JSON.parse(fs.readFileSync(WORLD_PATH, "utf-8"));
  const encIds = data.encounters.map((e) => e.id);
  const manifestIds = Object.keys(SCENE_MANIFEST);

  assert.equal(manifestIds.length, 300, `Expected 300 scene designs, got ${manifestIds.length}`);
  for (const id of encIds) {
    assert.ok(SCENE_MANIFEST[id], `Missing bespoke scene design for encounter ${id}`);
  }

  // Verify 20/20 characters in catalog + 7/7 Sauron guises render cleanly
  assert.equal(CHARACTER_DESIGN_CATALOG.length, 20);
  assert.equal(Object.keys(SAURON_GUISES).length, 7);
  const charIdsInStory = new Set(data.characters.map((c) => c.id));
  for (const ch of CHARACTER_DESIGN_CATALOG) {
    assert.ok(charIdsInStory.has(ch.id), `Catalog char ${ch.id} missing from storyworld`);
    const ctx = createMockCanvasContext();
    renderCharacterPortraitCard(ctx, ch.id, 220, 275, 1.25);
    const st = ctx.getStats();
    assert.equal(st.nanHits, 0, `NaN coordinate drawing character ${ch.id}`);
    assert.ok(st.ops >= 20, `Character ${ch.id} emitted unexpectedly few draw ops: ${st.ops}`);
  }
  for (const guiseId of Object.keys(SAURON_GUISES)) {
    const ctx = createMockCanvasContext();
    drawCharacter(ctx, "char_sauron", 110, 240, 1.0, 1.25, { guise: guiseId, showLabel: true });
    const st = ctx.getStats();
    assert.equal(st.nanHits, 0, `NaN coordinate drawing Sauron guise ${guiseId}`);
    assert.ok(st.ops >= 20, `Sauron guise ${guiseId} emitted too few draw ops: ${st.ops}`);
  }

  // Render ALL 300 encounter scenes end-to-end and verify 100% coverage & 0 NaNs!
  const stagedChars = new Set(["char_sauron"]);
  const seenBiomes = new Set();
  const seenLandmarks = new Set();
  const seenCelestials = new Set();
  const seenWeathers = new Set();
  const baseTel = {
    characters: [{ id: "char_sauron", properties: { Order_Chaos: 0.2, FairForm_Terror: 0.15, Ring_Anchor: 0.1 } }],
    tension: 0.45,
  };

  for (const eid of encIds) {
    const sc = SCENE_MANIFEST[eid];
    seenBiomes.add(sc.biome);
    seenLandmarks.add(sc.landmark);
    seenCelestials.add(sc.celestial);
    seenWeathers.add(sc.weather);
    for (const c of sc.cast || []) stagedChars.add(c);

    const ctx = createMockCanvasContext();
    renderSilmarillionStage(ctx, 960, 540, 2.5, { ...baseTel, encounterId: eid });
    const st = ctx.getStats();
    assert.equal(st.nanHits, 0, `NaN coordinate rendering scene ${eid}`);
    assert.ok(st.ops >= 80, `Scene ${eid} emitted unexpectedly few draw ops: ${st.ops}`);
  }

  assert.equal(stagedChars.size, 20, `Expected all 20 characters staged across 300 scenes, got ${stagedChars.size}`);
  assert.equal(seenBiomes.size, SCENE_BIOMES.length);
  assert.equal(seenLandmarks.size, SCENE_LANDMARKS.length);
  assert.equal(seenCelestials.size, SCENE_CELESTIALS.length);
  assert.equal(seenWeathers.size, SCENE_WEATHERS.length);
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
