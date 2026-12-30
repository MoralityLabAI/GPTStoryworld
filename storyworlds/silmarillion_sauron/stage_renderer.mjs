/**
 * Bespoke Per-Encounter Scene & Character Stage Renderer for
 * 'Mairon: A Silmarillion of Order and Shadow' (300-Encounter Edition).
 *
 * Looks up each encounter's unique authored scene design in `SCENE_MANIFEST`
 * (300/300 encounters across 24 biomes, 28 focal landmarks, 12 celestials,
 * 12 weather engines, 20 bespoke canvas characters & 7 Sauron guises),
 * blending subtle painterly texture from the 4 WebP era plates underneath
 * the live procedural 9-layer canvas composition.
 */

import { SCENE_MANIFEST } from "./scene_manifest.mjs";
import { renderEncounterScene } from "./scene_renderer.mjs";

const ERA_PLATES = {
  elder: "./assets/plate_first_age_angband.webp",
  beleriand: "./assets/plate_beleriand_gaurhoth.webp",
  numenor: "./assets/plate_annatar_numenor.webp",
  orodruin: "./assets/plate_orodruin_baraddur.webp",
};

const plateCache = new Map();

function loadPlate(key) {
  if (typeof Image === "undefined") return null;
  const src = ERA_PLATES[key] || ERA_PLATES.elder;
  if (!plateCache.has(src)) {
    const img = new Image();
    img.decoding = "async";
    img.src = src;
    plateCache.set(src, img);
  }
  const img = plateCache.get(src);
  return img.complete && img.naturalWidth > 0 ? img : null;
}

export function selectEraKey(spoolName = "", encounterId = "") {
  if (encounterId && SCENE_MANIFEST[encounterId]?.plateKey) {
    return SCENE_MANIFEST[encounterId].plateKey;
  }
  const s = `${spoolName} ${encounterId}`.toLowerCase();

  if (s.includes("page_end_") || s.includes("page_secret_end_") || s.includes("act xx") || s.includes("orodruin")) {
    return "orodruin";
  }

  const secMatch = s.match(/page_secret_(\d{2})/);
  if (secMatch) {
    const n = Number(secMatch[1]);
    if (n <= 5) return "elder";
    if (n <= 9) return "beleriand";
    if (n <= 11) return "numenor";
    return "orodruin";
  }

  const actMatch = s.match(/\bact\s+(xviii|xvii|xvi|xv|xiv|xiii|xii|xi|x|ix|viii|vii|vi|v|iv|iii|ii|i)\b/);
  if (actMatch) {
    const roman = actMatch[1];
    if (roman === "xviii") return "orodruin";
    if (["xii", "xiii", "xiv", "xv", "xvi", "xvii"].includes(roman)) return "numenor";
    if (["vi", "vii", "viii", "ix", "x", "xi"].includes(roman)) return "beleriand";
    return "elder";
  }

  return "elder";
}

export function getSceneDesign(encounterId = "") {
  return SCENE_MANIFEST[encounterId] || SCENE_MANIFEST.enc_001;
}

export function renderSilmarillionStage(ctx, w, h, t, telemetry) {
  const scene = getSceneDesign(telemetry?.encounterId || "enc_001");
  const eraKey = scene?.plateKey || selectEraKey(telemetry?.spoolName, telemetry?.encounterId);
  const plateImg = loadPlate(eraKey);
  renderEncounterScene(ctx, w, h, t, scene, telemetry, plateImg);
}
