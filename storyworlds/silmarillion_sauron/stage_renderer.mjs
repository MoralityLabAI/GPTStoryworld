/**
 * Bespoke State-Reactive Visual Stage Renderer for
 * 'Mairon: A Silmarillion of Order and Shadow'.
 *
 * Composites 4 pre-rendered 16:9 oil-and-gilt Silmarillion era plates with
 * live SweepWeave telemetry:
 *  - Dynamic era plate switching (First Age Angband -> Beleriand/Tol-in-Gaurhoth ->
 *    Eregion & Golden Armenelos -> Barad-dur & Slopes of Orodruin)
 *  - Rotating Aulëan / Ring-craft astrolabe rings reacting to Order_Chaos & Ring_Anchor
 *  - Atmospheric embers, starlight motes, and FairForm vs Terror palette grading
 */

const ERA_PLATES = {
  elder: "./assets/plate_first_age_angband.webp",
  beleriand: "./assets/plate_beleriand_gaurhoth.webp",
  numenor: "./assets/plate_annatar_numenor.webp",
  orodruin: "./assets/plate_orodruin_baraddur.webp",
};

const plateCache = new Map();

function loadPlate(key) {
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
  const s = `${spoolName} ${encounterId}`.toLowerCase();

  // Terminal endings & final Orodruin secret
  if (s.includes("page_end_") || s.includes("page_secret_end_") || s.includes("act xx") || s.includes("orodruin")) {
    return "orodruin";
  }

  // Secret crucibles mapped to their historical era plate
  const secMatch = s.match(/page_secret_(\d{2})/);
  if (secMatch) {
    const n = Number(secMatch[1]);
    if (n <= 5) return "elder";
    if (n <= 9) return "beleriand";
    if (n <= 11) return "numenor";
    return "orodruin";
  }

  // Exact Roman numeral Act matching (longest numerals first, word-bounded)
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

function drawCover(ctx, img, w, h, zoom = 1.03, panX = 0, panY = 0) {
  const ir = img.naturalWidth / img.naturalHeight;
  const cr = w / h;
  let dw, dh;
  if (ir > cr) {
    dh = h * zoom;
    dw = dh * ir;
  } else {
    dw = w * zoom;
    dh = dw / ir;
  }
  ctx.drawImage(img, (w - dw) / 2 + panX, (h - dh) / 2 + panY, dw, dh);
}

export function renderSilmarillionStage(ctx, w, h, t, telemetry) {
  const sauron = (telemetry.characters || []).find((c) => c.id === "char_sauron");
  const props = sauron?.properties || {};
  const orderVal = Number(props.Order_Chaos ?? 0.2);
  const fairVal = Number(props.FairForm_Terror ?? 0.35);
  const ringVal = Number(props.Ring_Anchor ?? -0.1);
  const morgothVal = Number(props.Morgoth_Echo ?? -0.1);
  const tension = Number(telemetry.tension ?? 0.3);

  const eraKey = selectEraKey(telemetry.spoolName, telemetry.encounterId);
  const img = loadPlate(eraKey);

  // 1. Base backdrop
  ctx.fillStyle = "#0a080c";
  ctx.fillRect(0, 0, w, h);

  if (img) {
    const zoom = 1.03 + Math.sin(t * 0.22) * 0.014 + tension * 0.02;
    const panX = Math.sin(t * 0.16) * 7;
    const panY = Math.cos(t * 0.13) * 4;
    drawCover(ctx, img, w, h, zoom, panX, panY);
  } else {
    // Graceful procedural fallback while WebP loads
    const g = ctx.createLinearGradient(0, 0, w, h);
    g.addColorStop(0, "#101526");
    g.addColorStop(0.55, "#1f1218");
    g.addColorStop(1, "#0b090d");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
  }

  // 2. Reactive FairForm vs Shadow-Fire grading
  const fairGlow = Math.max(0, (fairVal + 1) / 2); // 0..1
  const dreadGlow = Math.max(0, (morgothVal + 1) / 2); // 0..1

  const rad = ctx.createRadialGradient(
    w * 0.5,
    h * 0.42,
    h * 0.08,
    w * 0.5,
    h * 0.5,
    w * 0.72
  );
  rad.addColorStop(
    0,
    fairVal >= 0
      ? `rgba(246, 208, 122, ${0.07 + fairGlow * 0.10 + Math.sin(t * 1.6) * 0.02})`
      : `rgba(220, 68, 32, ${0.08 + dreadGlow * 0.14 + Math.sin(t * 2.4) * 0.025})`
  );
  rad.addColorStop(0.62, "rgba(14, 10, 16, 0.20)");
  rad.addColorStop(1, `rgba(8, 6, 10, ${0.64 + tension * 0.18})`);
  ctx.fillStyle = rad;
  ctx.fillRect(0, 0, w, h);

  // 3. Rotating Aulëan / Ring-Craft Celestial Astrolabe (top-right harmonic dial)
  const cx = w * 0.855;
  const cy = h * 0.30;
  const R = Math.min(w, h) * 0.19;
  const ringIntensity = Math.min(1, Math.max(0.25, (ringVal + 1) / 2));

  ctx.save();
  ctx.translate(cx, cy);

  // Outer golden Ring band
  ctx.strokeStyle = `rgba(232, 182, 86, ${0.28 + ringIntensity * 0.42})`;
  ctx.lineWidth = 1.6 + ringIntensity * 1.2;
  ctx.beginPath();
  ctx.arc(0, 0, R, 0, Math.PI * 2);
  ctx.stroke();

  // Inner counter-rotating harmonic circle driven by Order_Chaos
  ctx.save();
  ctx.rotate(t * (0.14 + orderVal * 0.18));
  ctx.strokeStyle = fairVal >= 0
    ? "rgba(164, 198, 236, 0.48)"
    : "rgba(235, 92, 52, 0.55)";
  ctx.lineWidth = 1.1;
  ctx.beginPath();
  ctx.arc(0, 0, R * 0.74, 0, Math.PI * 2);
  ctx.stroke();

  const spokes = 12;
  for (let i = 0; i < spokes; i++) {
    const a = (i * Math.PI * 2) / spokes;
    ctx.beginPath();
    ctx.moveTo(Math.cos(a) * R * 0.48, Math.sin(a) * R * 0.48);
    ctx.lineTo(Math.cos(a) * R * 0.96, Math.sin(a) * R * 0.96);
    ctx.stroke();
  }
  ctx.restore();

  // Core Ring-Eye ember
  const coreG = ctx.createRadialGradient(0, 0, 1, 0, 0, R * 0.42);
  coreG.addColorStop(
    0,
    fairVal >= 0 ? "rgba(255, 235, 170, 0.65)" : "rgba(255, 120, 48, 0.78)"
  );
  coreG.addColorStop(1, "rgba(0, 0, 0, 0)");
  ctx.fillStyle = coreG;
  ctx.beginPath();
  ctx.arc(0, 0, R * 0.42, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();

  // 4. Particles: Silver starlight motes (FairForm > 0) vs Rising volcanic embers (Terror / Orodruin)
  const isEmberMode = eraKey === "orodruin" || fairVal < -0.15;
  const count = Math.round(28 + tension * 26);
  for (let i = 0; i < count; i++) {
    const seed = i * 97.3;
    const x = ((seed + Math.sin(t * 0.9 + i) * 26 + t * (isEmberMode ? 12 : 6)) % (w + 40) + (w + 40)) % (w + 40) - 20;
    const y = isEmberMode
      ? h - (((i * 53 + t * (26 + (i % 5) * 9)) % (h + 20)))
      : (((i * 61 - t * (10 + (i % 4) * 4)) % h) + h) % h;
    const r = 1.0 + (i % 3) * 0.75;
    const alpha = 0.28 + 0.52 * Math.abs(Math.sin(t * 1.8 + i * 0.7));
    if (isEmberMode) {
      ctx.fillStyle = i % 3 === 0
        ? `rgba(255, 102, 46, ${alpha})`
        : `rgba(255, 198, 96, ${alpha * 0.88})`;
    } else {
      ctx.fillStyle = i % 2 === 0
        ? `rgba(244, 214, 134, ${alpha})`
        : `rgba(176, 206, 245, ${alpha * 0.82})`;
    }
    ctx.beginPath();
    ctx.arc(x, y, r, 0, Math.PI * 2);
    ctx.fill();
  }

  // 5. Gilded Illuminated Border Frame
  ctx.strokeStyle = "rgba(224, 173, 79, 0.55)";
  ctx.lineWidth = 1.5;
  ctx.strokeRect(10, 10, w - 20, h - 20);
  ctx.strokeStyle = fairVal >= 0
    ? "rgba(154, 180, 214, 0.30)"
    : "rgba(201, 71, 43, 0.45)";
  ctx.lineWidth = 1;
  ctx.strokeRect(15, 15, w - 30, h - 30);
}
