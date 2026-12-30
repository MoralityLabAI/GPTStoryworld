/**
 * Unified Multi-Encounter Visual Stage & Full-Viewport Background Orchestrator
 * for The Golden Path: Dune Quartet (1,200 Encounters + 142 Preview = 1,329 Unique Scenes).
 *
 * Composites:
 *   1. Deterministic per-encounter scene design from `scene_atlas.json` + `dune_scenes.mjs`
 *      (22 biomes, 22 focal props, 8 times-of-day, 8 animated weather systems)
 *   2. Animated Golden Path Astrolabe & 6 Dune Power mastery arcs
 *   3. Foreground & Midground bespoke Canvas Character Designs from `dune_characters.mjs`
 *      (6 evolutionary Atreides forms including 7-meter God Emperor Leto II + 11 iconic cast members)
 *   4. Live L1 Metric Distance & 3-Layer Epistemic Discrepancy HUD
 */

import { CHARACTER_CATALOG, drawDuneCharacter, renderCharacterPortraitCard } from "./dune_characters.mjs";
import { renderEncounterSceneBackground } from "./dune_scenes.mjs";

export { CHARACTER_CATALOG, drawDuneCharacter, renderCharacterPortraitCard };

let cachedAtlas = null;

function clamp(v, lo, hi) {
  return Math.max(lo, Math.min(hi, v));
}

function hashStr32(str) {
  let h = 2166136261 >>> 0;
  for (let i = 0; i < str.length; i++) {
    h ^= str.charCodeAt(i);
    h = Math.imul(h, 16777619) >>> 0;
  }
  return h >>> 0;
}

export async function loadSceneAtlas(atlasUrl = "./scene_atlas.json") {
  if (cachedAtlas) return cachedAtlas;
  try {
    const resp = await fetch(atlasUrl);
    if (resp.ok) {
      const json = await resp.json();
      cachedAtlas = json.scenes || {};
      return cachedAtlas;
    }
  } catch (err) {
    console.warn("Dune scene_atlas.json fallback mode:", err);
  }
  cachedAtlas = {};
  return cachedAtlas;
}

export function detectBookEpoch(encounterId = "", spoolName = "", bookHint = 1) {
  const id = String(encounterId || "");
  if (id.startsWith("b1_") || id.includes("_b1_")) return 1;
  if (id.startsWith("b2_") || id.includes("_b2_")) return 2;
  if (id.startsWith("b3_") || id.includes("_b3_")) return 3;
  if (id.startsWith("b4_") || id.includes("_b4_")) return 4;
  if (id.startsWith("page_end_") || id.startsWith("page_secret_")) return Number(bookHint) || 4;
  const s = String(spoolName || "").toLowerCase();
  if (s.includes("book iv")) return 4;
  if (s.includes("book iii")) return 3;
  if (s.includes("book ii")) return 2;
  if (s.includes("book i")) return 1;
  return Number(bookHint) || 1;
}

export function resolveSceneSpec(encounterId = "", title = "", spoolName = "", bookHint = 1) {
  const id = String(encounterId || "");
  const book = detectBookEpoch(id, spoolName, bookHint);
  if (cachedAtlas) {
    if (id === "page_end_fallback" && cachedAtlas[`b${book}_page_end_fallback`]) {
      return cachedAtlas[`b${book}_page_end_fallback`];
    }
    if (cachedAtlas[id]) {
      return cachedAtlas[id];
    }
  }
  // Deterministic fallback if atlas isn't loaded yet
  const seed = hashStr32(`${id}::${title}`);
  const fallbackByBook = {
    1: { biome: "deep_erg_dunes", prop: "shai_hulud", weather: "spice_motes", tod: "dusk", protag: "paul_fremen", npc: "char_stilgar", ally: "char_jessica", label: "Book I · Arrakis" },
    2: { biome: "muaddib_keep", prop: "jihad_ledger", weather: "ember_ash", tod: "dusk", protag: "paul_blind", npc: "char_duncan", ally: "char_alia", label: "Book II · Arrakeen Keep" },
    3: { biome: "alia_bronze_temple", prop: "sandtrout_swarm", weather: "temple_incense", tod: "dawn", protag: "leto_sandtrout", npc: "char_alia", ally: "char_stilgar", label: "Book III · Children of Dune" },
    4: { biome: "sareer_citadel", prop: "royal_cart", weather: "green_rainclouds", tod: "dusk", protag: "leto_god_emperor", npc: "char_moneo", ally: "char_siona", label: "Book IV · Citadel & Sareer" },
  }[book] || { biome: "deep_erg_dunes", prop: "shai_hulud", weather: "spice_motes", tod: "dusk", protag: "paul_fremen", npc: "char_stilgar", ally: "char_jessica", label: "Arrakis" };
  return {
    seed,
    book,
    arc: 1,
    power: "Power_Prescience",
    axis: "Golden_Path",
    hueShift: (seed % 29) - 14,
    horizon: 0.60,
    ...fallbackByBook,
  };
}

export function computeEpistemicMetrics(telemetry) {
  const chars = telemetry?.characters || [];
  const atreides = chars.find((c) => c.id === "char_atreides");
  const props = atreides?.properties || {};
  const coreAxes = [
    "Prescience_Humility",
    "Fremen_Empire",
    "Jihad_Restraint",
    "Golden_Path",
    "Ancestral_Self",
    "Bene_Gesserit_Autonomy",
    "Ecology_Spice",
    "Tyranny_Scattering",
    "Governance_Centralization",
    "Cognitive_Rights",
    "Butlerian_Synthesis",
    "Deliberative_Consent",
  ];
  let l1FromCenter = 0;
  for (const ax of coreAxes) l1FromCenter += Math.abs(Number(props[ax] ?? 0));
  l1FromCenter /= coreAxes.length;

  let epGapSum = 0;
  let epCount = 0;
  for (const ch of chars) {
    if (ch.id === "char_atreides") continue;
    for (const ax of coreAxes) {
      const p1 = Number(ch.properties?.["p" + ax] ?? 0);
      const p2 = Number(ch.properties?.["p2" + ax] ?? 0);
      if (Math.abs(p1) > 1e-4 || Math.abs(p2) > 1e-4) {
        const act = Number(props[ax] ?? 0);
        epGapSum += Math.abs(act - p1) + Math.abs(p1 - p2);
        epCount += 1;
      }
    }
  }
  return {
    l1Norm: l1FromCenter,
    epistemicGap: epCount ? epGapSum / epCount : 0,
  };
}

function drawAstrolabeOverlay(ctx, w, h, t, telemetry, pal) {
  const atreides = (telemetry?.characters || []).find((c) => c.id === "char_atreides");
  const props = atreides?.properties || {};
  const powers = [
    clamp(Number(props.Power_Voice ?? 0), 0, 1),
    clamp(Number(props.Power_Weirding ?? 0), 0, 1),
    clamp(Number(props.Power_Mentat ?? 0), 0, 1),
    clamp(Number(props.Power_Prescience ?? 0), 0, 1),
    clamp(Number(props.Power_OtherMemory ?? 0), 0, 1),
    clamp(Number(props.Power_DesertWay ?? 0), 0, 1),
  ];
  const axes = [
    Number(props.Prescience_Humility ?? 0),
    Number(props.Fremen_Empire ?? 0),
    Number(props.Jihad_Restraint ?? 0),
    Number(props.Golden_Path ?? 0),
    Number(props.Ancestral_Self ?? 0),
    Number(props.Bene_Gesserit_Autonomy ?? 0),
    Number(props.Ecology_Spice ?? 0),
    Number(props.Tyranny_Scattering ?? 0),
  ];
  const cx = w * 0.5;
  const cy = h * 0.30;
  const ar = Math.min(w, h) * 0.17;

  ctx.save();
  ctx.translate(cx, cy);
  ctx.globalAlpha = 0.72;

  for (let p = 0; p < 6; p++) {
    const startA = (p * Math.PI) / 3 - Math.PI / 2;
    const sweep = (Math.PI / 3 - 0.12) * clamp(powers[p], 0.10, 1);
    ctx.strokeStyle = p % 2 === 0 ? "rgba(236, 188, 96, 0.75)" : "rgba(92, 208, 248, 0.75)";
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.arc(0, 0, ar * 1.15, startA, startA + sweep);
    ctx.stroke();
  }

  ctx.strokeStyle = pal.accent + "44";
  ctx.lineWidth = 1.0;
  ctx.beginPath();
  ctx.arc(0, 0, ar, 0, Math.PI * 2);
  ctx.stroke();

  ctx.rotate(t * 0.09);
  for (let i = 0; i < 8; i++) {
    const ang = (i * Math.PI) / 4;
    const mag = ar * (0.42 + ((clamp(axes[i], -1, 1) + 1) / 2) * 0.5);
    const nx = Math.cos(ang) * mag;
    const ny = Math.sin(ang) * mag;
    ctx.fillStyle = axes[i] >= 0 ? pal.accent : "#66d2ff";
    ctx.beginPath();
    ctx.arc(nx, ny, 2.2 + Math.abs(axes[i]) * 1.8, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.restore();
}

/**
 * Full-viewport atmospheric encounter backdrop canvas (runs behind the entire UI page).
 */
export function renderEncounterBackdrop(ctx, width, height, timeSec, telemetry, bookHint = 1) {
  const spec = resolveSceneSpec(telemetry?.encounterId, telemetry?.encounterTitle, telemetry?.spoolName, bookHint);
  const tension = clamp(Number(telemetry?.tension ?? 0.35), 0.1, 1);
  renderEncounterSceneBackground(ctx, width, height, timeSec, spec, {
    tension,
    backdropMode: true,
    drawProp: true,
  });
  // Soft editorial dark veil so cards and serif prose remain crisp over any encounter background
  ctx.save();
  ctx.fillStyle = "rgba(10, 8, 7, 0.48)";
  ctx.fillRect(0, 0, width, height);
  ctx.restore();
  return spec;
}

/**
 * Hero widescreen encounter canvas: per-encounter background scene + focal prop
 * + Golden Path astrolabe + animated Canvas Character Designs + live metric HUD.
 */
export function renderDuneStage(ctx, width, height, timeSec, telemetry, bookHint = 1, opts = {}) {
  const spec = resolveSceneSpec(telemetry?.encounterId, telemetry?.encounterTitle, telemetry?.spoolName, bookHint);
  const tension = clamp(Number(telemetry?.tension ?? 0.35), 0.1, 1);
  const metrics = computeEpistemicMetrics(telemetry);

  const pal = renderEncounterSceneBackground(ctx, width, height, timeSec, spec, {
    tension,
    backdropMode: false,
    drawProp: true,
  });

  if (opts.showAstrolabe !== false) {
    drawAstrolabeOverlay(ctx, width, height, timeSec, telemetry, pal);
  }

  // Extract character-reactive mood & lore states from live SweepWeave telemetry
  const chars = telemetry?.characters || [];
  const atreides = chars.find((c) => c.id === "char_atreides");
  const aProps = atreides?.properties || {};
  const ancestralSelf = Number(aProps.Ancestral_Self ?? 0.2);
  const activeAxisVal = Number(aProps[spec.axis] ?? 0);
  const activePowerVal = clamp(Number(aProps[spec.power] ?? 0.25), 0.18, 1.0);
  const npcObj = chars.find((c) => c.id === spec.npc);
  const npcP1 = Number(npcObj?.properties?.["p" + spec.axis] ?? 0);
  const npcMood = clamp(npcP1 - Math.abs(activeAxisVal - npcP1) * 0.4, -1, 1);

  if (opts.showCharacters !== false) {
    const baseY = height * 0.92;
    const fgScale = clamp(height / 245, 0.62, 1.42);

    // 1. Midground Secondary Ally (when distinct from focal NPC and protagonist)
    if (spec.ally && spec.ally !== spec.npc && spec.ally !== "char_atreides") {
      drawDuneCharacter(ctx, spec.ally, width * 0.66, height * 0.87, fgScale * 0.66, timeSec + 1.3, {
        facing: -1,
        book: spec.book,
        ancestralSelf,
        mood: npcMood * 0.5,
        rimColor: pal.rim,
        alpha: 0.72,
        showNameplate: false,
      });
    }

    // 2. Left Foreground: Evolutionary Protagonist (Paul / Blind Muad'Dib / Sandtrout Leto / 7m God Emperor Leto II)
    const isWorm = spec.protag === "leto_god_emperor";
    drawDuneCharacter(
      ctx,
      spec.protag,
      isWorm ? width * 0.25 : width * 0.21,
      baseY,
      isWorm ? fgScale * 0.96 : fgScale,
      timeSec,
      {
        facing: 1,
        book: spec.book,
        ancestralSelf,
        mood: clamp(activeAxisVal, -1, 1),
        rimColor: pal.rim,
        powerKey: spec.power,
        powerIntensity: clamp(0.38 + activePowerVal * 0.75, 0.38, 1.0),
        showNameplate: true,
      }
    );

    // 3. Right Foreground: Focal Encounter NPC
    if (spec.npc && spec.npc !== "char_atreides") {
      drawDuneCharacter(ctx, spec.npc, width * 0.80, baseY, fgScale * 0.98, timeSec + 0.7, {
        facing: -1,
        book: spec.book,
        ancestralSelf,
        mood: npcMood,
        rimColor: pal.rim,
        showNameplate: true,
      });
    }
  }

  // Top HUD: Scene Design Location Badge + Live Metric Distance & Epistemic Gap
  ctx.save();
  const topGrad = ctx.createLinearGradient(0, 0, 0, 38);
  topGrad.addColorStop(0, "rgba(8, 6, 5, 0.76)");
  topGrad.addColorStop(1, "rgba(8, 6, 5, 0)");
  ctx.fillStyle = topGrad;
  ctx.fillRect(0, 0, width, 38);

  const leftHdr = `BOOK ${spec.book} · ${String(spec.label || "Arrakis").toUpperCase()}  ·  #${(spec.seed >>> 0).toString(16).slice(0, 6).toUpperCase()}`;
  ctx.fillStyle = "rgba(244, 224, 180, 0.90)";
  ctx.font = "600 11px ui-monospace, SFMono-Regular, Menlo, monospace";
  ctx.fillText(leftHdr, 14, 21);

  const metricTxt = `L1 |x|=${metrics.l1Norm.toFixed(2)}  ·  Epistemic d(x,p1,p2)=${metrics.epistemicGap.toFixed(2)}`;
  const tw = ctx.measureText(metricTxt).width;
  ctx.fillStyle = "rgba(114, 218, 255, 0.88)";
  ctx.fillText(metricTxt, Math.max(14, width - tw - 14), 21);
  ctx.restore();

  return spec;
}
