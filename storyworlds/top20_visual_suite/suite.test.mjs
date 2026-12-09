import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

import { TOP20_CATALOG } from "./catalog.mjs";
import { SweepWeaveEngine } from "./sweepweave_engine.mjs";
import { ALL_STYLE_RENDERERS } from "./renderers/index.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));

test("catalog has exactly 20 storyworlds with 20 unique styleIds and registered renderers", () => {
  assert.equal(TOP20_CATALOG.length, 20);
  const styleIds = new Set(TOP20_CATALOG.map((m) => m.styleId));
  assert.equal(styleIds.size, 20, "Every world must have its own distinct graphical styleId");
  const ids = new Set(TOP20_CATALOG.map((m) => m.id));
  assert.equal(ids.size, 20, "Every world must have a unique id");

  for (const meta of TOP20_CATALOG) {
    assert.equal(
      typeof ALL_STYLE_RENDERERS[meta.styleId],
      "function",
      `Missing renderer function for ${meta.styleId}`
    );
    if (meta.styleFamily === "Pre-Rendered") {
      assert.ok(meta.artAsset, `Pre-rendered world ${meta.id} must define artAsset`);
      const artPath = path.resolve(__dirname, meta.artAsset);
      assert.ok(fs.existsSync(artPath), `Missing pre-rendered art file: ${artPath}`);
      assert.ok(fs.statSync(artPath).size > 10_000, `Art asset too small: ${artPath}`);
    }
  }
});

test("all 20 storyworlds load cleanly and play to a valid ending with non-empty prose and telemetry", () => {
  for (const meta of TOP20_CATALOG) {
    const jsonPath = path.resolve(__dirname, meta.jsonPath);
    assert.ok(fs.existsSync(jsonPath), `Missing JSON for ${meta.id}: ${jsonPath}`);
    const data = JSON.parse(fs.readFileSync(jsonPath, "utf8"));
    const engine = new SweepWeaveEngine().load(data);

    const startEnc = engine.getCurrentEncounter();
    assert.ok(startEnc, `${meta.id}: missing starting encounter`);
    const startText = engine.getEncounterText(startEnc).trim();
    assert.ok(startText.length > 0, `${meta.id}: starting encounter text is empty`);

    // Play 3 deterministic branches (first, middle, last option) to endings
    for (const pickMode of [0, 1, 2]) {
      engine.reset();
      let steps = 0;
      const maxSteps = Math.max(40, (data.encounters || []).length + 10);
      while (!engine.isEnding() && steps < maxSteps) {
        const enc = engine.getCurrentEncounter();
        assert.ok(enc, `${meta.id}: null encounter at step ${steps}`);
        const opts = engine.getVisibleOptions(enc);
        assert.ok(opts.length > 0, `${meta.id}: zero visible options at ${enc.id}`);
        const idx = pickMode === 0 ? 0 : pickMode === 1 ? Math.floor(opts.length / 2) : opts.length - 1;
        const res = engine.chooseOption(opts[idx].id);
        assert.ok(res && res.nextEncounter, `${meta.id}: failed to transition from ${enc.id}`);
        steps += 1;
      }
      assert.ok(engine.isEnding(), `${meta.id} (mode ${pickMode}): did not reach ending within ${maxSteps} steps`);
      const tel = engine.getVisualTelemetry();
      assert.ok(Number.isFinite(tel.valence) && Number.isFinite(tel.tension), `${meta.id}: invalid visual telemetry`);
    }
  }
});
