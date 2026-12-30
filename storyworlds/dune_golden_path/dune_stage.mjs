/**
 * Bespoke Multi-Epoch Procedural Canvas Renderer for The Golden Path: Dune Quartet (1,200 Encounters).
 *
 * Dynamically reflects:
 *   - 4 Frank Herbert Book Epochs + Epilogue atmosphere & architecture silhouettes
 *   - 6 Dune Powers (Voice, Weirding, Mentat, Prescience, Other Memory, Sandrider) as outer power arcs
 *   - 8 Ideological Axes on the inner Golden Path Astrolabe
 *   - Live L1 Metric Distance & 3-Layer Epistemic Discrepancy Gap (|x - p1| + |p1 - p2|)
 *   - Shai-Hulud seismic dunes, twin moons (Muad'Dib shadow), and Siona prescient blind-spot eclipse
 */

function clamp(v, lo, hi) {
  return Math.max(lo, Math.min(hi, v));
}

export function detectBookEpoch(encounterId = "", spoolName = "", bookHint = 1) {
  const id = String(encounterId || "");
  if (id.startsWith("b1_") || id.includes("_b1_")) return 1;
  if (id.startsWith("b2_") || id.includes("_b2_")) return 2;
  if (id.startsWith("b3_") || id.includes("_b3_")) return 3;
  if (id.startsWith("b4_") || id.includes("_b4_")) return 4;
  if (id.startsWith("page_end_") || id.startsWith("page_secret_")) return 5;
  const s = String(spoolName || "").toLowerCase();
  if (s.includes("book iv")) return 4;
  if (s.includes("book iii")) return 3;
  if (s.includes("book ii")) return 2;
  if (s.includes("book i")) return 1;
  if (s.includes("epilogue")) return 5;
  return Number(bookHint) || 1;
}

const EPOCH_PALETTES = {
  1: {
    name: "BOOK I · DUNE (10,191 AG · 300 ENCOUNTERS)",
    skyTop: "#0a1026",
    skyMid: "#2c1d30",
    skyHorizon: "#c96f2d",
    duneFar: "#6c391d",
    duneMid: "#944e23",
    duneNear: "#2d170d",
    accent: "#e8b35a",
    spice: "#66d2ff",
  },
  2: {
    name: "BOOK II · DUNE MESSIAH (10,205 AG · 300 ENCOUNTERS)",
    skyTop: "#14090e",
    skyMid: "#47191d",
    skyHorizon: "#d96c2c",
    duneFar: "#4f211c",
    duneMid: "#7a3322",
    duneNear: "#1f0e0d",
    accent: "#f2a649",
    spice: "#ff8c42",
  },
  3: {
    name: "BOOK III · CHILDREN OF DUNE (10,216 AG · 300 ENCOUNTERS)",
    skyTop: "#0c1b22",
    skyMid: "#1e3a38",
    skyHorizon: "#b88948",
    duneFar: "#454c33",
    duneMid: "#7a6134",
    duneNear: "#1d1a12",
    accent: "#72d6a6",
    spice: "#e6c36c",
  },
  4: {
    name: "BOOK IV · GOD EMPEROR OF DUNE (13,724 AG · 300 ENCOUNTERS)",
    skyTop: "#071418",
    skyMid: "#112f2e",
    skyHorizon: "#c69c4b",
    duneFar: "#1e3a2d",
    duneMid: "#7b5c2c",
    duneNear: "#151a14",
    accent: "#e3c068",
    spice: "#58e0d0",
  },
  5: {
    name: "EPILOGUE · THE GOLDEN PATH METRIC HORIZON",
    skyTop: "#050714",
    skyMid: "#151d38",
    skyHorizon: "#c99244",
    duneFar: "#473522",
    duneMid: "#6f4e28",
    duneNear: "#17110b",
    accent: "#f5cf76",
    spice: "#76d7ff",
  },
};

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
  const epistemicGap = epCount ? epGapSum / epCount : 0;
  return {
    l1Norm: l1FromCenter,
    epistemicGap,
  };
}

export function renderDuneStage(ctx, width, height, timeSec, telemetry, bookHint = 1) {
  const epoch = detectBookEpoch(telemetry?.encounterId, telemetry?.spoolName, bookHint);
  const pal = EPOCH_PALETTES[epoch] || EPOCH_PALETTES[1];

  const atreides = (telemetry?.characters || []).find((c) => c.id === "char_atreides");
  const props = atreides?.properties || {};
  const prescience = clamp(Number(props.Prescience_Humility ?? 0), -1, 1);
  const fremen = clamp(Number(props.Fremen_Empire ?? 0), -1, 1);
  const jihad = clamp(Number(props.Jihad_Restraint ?? 0), -1, 1);
  const goldenPath = clamp(Number(props.Golden_Path ?? 0), -1, 1);
  const ancestral = clamp(Number(props.Ancestral_Self ?? 0), -1, 1);
  const autonomy = clamp(Number(props.Bene_Gesserit_Autonomy ?? 0), -1, 1);
  const ecology = clamp(Number(props.Ecology_Spice ?? 0), -1, 1);
  const scattering = clamp(Number(props.Tyranny_Scattering ?? 0), -1, 1);
  const powers = [
    clamp(Number(props.Power_Voice ?? 0), 0, 1),
    clamp(Number(props.Power_Weirding ?? 0), 0, 1),
    clamp(Number(props.Power_Mentat ?? 0), 0, 1),
    clamp(Number(props.Power_Prescience ?? 0), 0, 1),
    clamp(Number(props.Power_OtherMemory ?? 0), 0, 1),
    clamp(Number(props.Power_DesertWay ?? 0), 0, 1),
  ];
  const tension = clamp(Number(telemetry?.tension ?? 0.3), 0.08, 1);
  const metrics = computeEpistemicMetrics(telemetry);

  ctx.save();

  // 1. Sky gradient
  const sky = ctx.createLinearGradient(0, 0, 0, height * 0.72);
  sky.addColorStop(0, pal.skyTop);
  sky.addColorStop(0.55, pal.skyMid);
  sky.addColorStop(1, pal.skyHorizon);
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, width, height);

  if (jihad > 0.06) {
    ctx.fillStyle = `rgba(180, 38, 24, ${jihad * 0.22})`;
    ctx.fillRect(0, 0, width, height * 0.68);
  }

  // 2. Deep starfield
  const starCount = epoch === 5 ? 115 : 68;
  for (let i = 0; i < starCount; i++) {
    const sx = ((i * 197.3 + (telemetry?.encHash || 7) * 13) % width);
    const sy = ((i * 89.7) % (height * 0.48));
    const twinkle = 0.35 + 0.65 * Math.sin(timeSec * (0.9 + (i % 5) * 0.25) + i);
    ctx.fillStyle = `rgba(255, 243, 214, ${twinkle * (epoch === 5 ? 0.85 : 0.52)})`;
    ctx.beginPath();
    ctx.arc(sx, sy, i % 7 === 0 ? 1.6 : 0.9, 0, Math.PI * 2);
    ctx.fill();
  }

  // 3. Twin Arrakis Moons
  const m1x = width * 0.74;
  const m1y = height * 0.22;
  const m1r = Math.min(width, height) * 0.088;
  const moonGlow = ctx.createRadialGradient(m1x, m1y, m1r * 0.4, m1x, m1y, m1r * 2.5);
  moonGlow.addColorStop(0, "rgba(255, 224, 168, 0.36)");
  moonGlow.addColorStop(1, "rgba(255, 224, 168, 0)");
  ctx.fillStyle = moonGlow;
  ctx.beginPath();
  ctx.arc(m1x, m1y, m1r * 2.5, 0, Math.PI * 2);
  ctx.fill();

  ctx.fillStyle = "#f2dfb9";
  ctx.beginPath();
  ctx.arc(m1x, m1y, m1r, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = "rgba(116, 92, 66, 0.28)";
  ctx.beginPath();
  ctx.ellipse(m1x - m1r * 0.14, m1y + m1r * 0.06, m1r * 0.32, m1r * 0.22, -0.35, 0, Math.PI * 2);
  ctx.fill();
  ctx.beginPath();
  ctx.arc(m1x + m1r * 0.22, m1y - m1r * 0.16, m1r * 0.17, 0, Math.PI * 2);
  ctx.fill();

  ctx.fillStyle = "rgba(218, 228, 240, 0.82)";
  ctx.beginPath();
  ctx.arc(width * 0.85, height * 0.15, m1r * 0.42, 0, Math.PI * 2);
  ctx.fill();

  // 4. Golden Path Astrolabe (8 Ideological Nodes + 6 Outer Dune Power Mastery Arcs)
  const ax = width * 0.5;
  const ay = height * 0.34;
  const ar = Math.min(width, height) * 0.24;
  ctx.save();
  ctx.translate(ax, ay);
  const rotSpeed = 0.07 + tension * 0.14;

  // Outer 6-segment Dune Power mastery ring
  for (let p = 0; p < 6; p++) {
    const startA = (p * Math.PI) / 3 - Math.PI / 2;
    const sweep = (Math.PI / 3 - 0.12) * clamp(powers[p], 0.08, 1);
    ctx.strokeStyle = p % 2 === 0 ? "rgba(232, 184, 92, 0.65)" : "rgba(92, 201, 245, 0.65)";
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.arc(0, 0, ar * 1.12, startA, startA + sweep);
    ctx.stroke();
  }

  ctx.strokeStyle = `rgba(232, 184, 92, ${clamp(0.18 + (prescience + 1) * 0.18, 0.12, 0.55)})`;
  ctx.lineWidth = 1.2;
  ctx.beginPath();
  ctx.arc(0, 0, ar, 0, Math.PI * 2);
  ctx.stroke();

  ctx.save();
  ctx.rotate(timeSec * rotSpeed);
  if (scattering > 0.1 || prescience < -0.1) ctx.setLineDash([7, 9]);
  ctx.strokeStyle = `rgba(102, 210, 255, ${0.22 + Math.abs(goldenPath) * 0.25})`;
  ctx.lineWidth = 1.1;
  ctx.beginPath();
  ctx.arc(0, 0, ar * 0.72, 0, Math.PI * 2);
  ctx.stroke();
  ctx.setLineDash([]);

  const axisVals = [prescience, fremen, jihad, goldenPath, ancestral, autonomy, ecology, scattering];
  for (let i = 0; i < 8; i++) {
    const ang = (i * Math.PI) / 4;
    const mag = ar * (0.42 + ((axisVals[i] + 1) / 2) * 0.52);
    const nx = Math.cos(ang) * mag;
    const ny = Math.sin(ang) * mag;
    ctx.strokeStyle = "rgba(232, 184, 92, 0.20)";
    ctx.beginPath();
    ctx.moveTo(0, 0);
    ctx.lineTo(nx, ny);
    ctx.stroke();
    ctx.fillStyle = axisVals[i] >= 0 ? pal.accent : pal.spice;
    ctx.beginPath();
    ctx.arc(nx, ny, 2.8 + Math.abs(axisVals[i]) * 2.2, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.restore();

  if (epoch >= 4 && (scattering > 0.05 || prescience < 0)) {
    const blindR = ar * (0.20 + clamp(scattering, 0, 1) * 0.18);
    ctx.fillStyle = "rgba(6, 10, 16, 0.62)";
    ctx.beginPath();
    ctx.arc(0, 0, blindR, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "rgba(88, 224, 208, 0.55)";
    ctx.lineWidth = 1.4;
    ctx.stroke();
  }
  ctx.restore();

  // 5. Monumental Horizon Architecture Silhouette
  const horizonY = height * 0.62;
  ctx.fillStyle = "#1a1110";
  ctx.beginPath();
  if (epoch === 1) {
    ctx.moveTo(0, horizonY);
    ctx.lineTo(width * 0.05, horizonY - height * 0.16);
    ctx.lineTo(width * 0.11, horizonY - height * 0.14);
    ctx.lineTo(width * 0.14, horizonY - height * 0.23);
    ctx.lineTo(width * 0.23, horizonY - height * 0.21);
    ctx.lineTo(width * 0.27, horizonY - height * 0.12);
    ctx.lineTo(width * 0.35, horizonY - height * 0.05);
    ctx.lineTo(width * 0.39, horizonY);
  } else if (epoch === 2) {
    ctx.moveTo(0, horizonY);
    ctx.lineTo(width * 0.08, horizonY - height * 0.26);
    ctx.lineTo(width * 0.22, horizonY - height * 0.26);
    ctx.lineTo(width * 0.28, horizonY - height * 0.14);
    ctx.lineTo(width * 0.34, horizonY - height * 0.14);
    ctx.lineTo(width * 0.40, horizonY);
  } else if (epoch === 3) {
    ctx.moveTo(0, horizonY);
    ctx.lineTo(width * 0.07, horizonY - height * 0.18);
    ctx.lineTo(width * 0.13, horizonY - height * 0.28);
    ctx.lineTo(width * 0.19, horizonY - height * 0.18);
    ctx.lineTo(width * 0.25, horizonY - height * 0.22);
    ctx.lineTo(width * 0.33, horizonY - height * 0.09);
    ctx.lineTo(width * 0.42, horizonY);
  } else {
    ctx.moveTo(0, horizonY);
    ctx.lineTo(width * 0.06, horizonY - height * 0.29);
    ctx.lineTo(width * 0.16, horizonY - height * 0.29);
    ctx.lineTo(width * 0.21, horizonY - height * 0.12);
    ctx.lineTo(width * 0.25, horizonY);
  }
  ctx.closePath();
  ctx.fill();

  if (epoch === 4) {
    ctx.strokeStyle = "rgba(227, 192, 104, 0.45)";
    ctx.lineWidth = 1.6;
    const bx1 = width * 0.20;
    const bx2 = width * 0.56;
    const by = horizonY - height * 0.07;
    ctx.beginPath();
    ctx.moveTo(bx1, by);
    ctx.lineTo(bx2, by);
    ctx.moveTo(bx1 + 20, by - 36);
    ctx.quadraticCurveTo((bx1 + bx2) / 2, by + 4, bx2 - 20, by - 34);
    ctx.stroke();
  }

  // 6. Sweeping Sand Dunes & Cresting Shai-Hulud
  const drawDuneLayer = (baseY, amp, freq, phase, color, speed) => {
    ctx.fillStyle = color;
    ctx.beginPath();
    ctx.moveTo(0, height);
    for (let x = 0; x <= width + 12; x += 12) {
      const t = x / width;
      const y =
        baseY +
        Math.sin(t * Math.PI * freq + phase + timeSec * speed) * amp +
        Math.cos(t * Math.PI * (freq * 1.9) - phase * 0.7) * (amp * 0.35);
      ctx.lineTo(x, y);
    }
    ctx.lineTo(width, height);
    ctx.closePath();
    ctx.fill();
  };

  drawDuneLayer(height * 0.64, 24, 2.2, 0.4, pal.duneFar, 0.02);

  const wormPhase = (timeSec * (0.04 + tension * 0.04)) % 1.4 - 0.2;
  const wx = width * (0.28 + wormPhase * 0.48);
  const wy = height * 0.70;
  ctx.save();
  ctx.strokeStyle = "rgba(28, 14, 8, 0.85)";
  ctx.lineWidth = Math.max(12, height * 0.045);
  ctx.lineCap = "round";
  ctx.beginPath();
  ctx.moveTo(wx - width * 0.14, wy + 18);
  ctx.quadraticCurveTo(wx, wy - 22 - Math.sin(timeSec * 1.5) * 6, wx + width * 0.12, wy + 14);
  ctx.stroke();
  ctx.strokeStyle = "rgba(232, 179, 90, 0.26)";
  ctx.lineWidth = 2;
  for (let s = -4; s <= 4; s++) {
    const px = wx + s * (width * 0.022);
    const py = wy - 8 + Math.abs(s) * 4.5;
    ctx.beginPath();
    ctx.arc(px, py, 9, Math.PI * 0.9, Math.PI * 2.1);
    ctx.stroke();
  }
  ctx.restore();

  drawDuneLayer(height * 0.74, 22, 2.6, 1.8, pal.duneMid, 0.035);
  drawDuneLayer(height * 0.86, 16, 3.1, 3.1, pal.duneNear, 0.05);

  // 7. Spice Motes
  const moteCount = Math.round(28 + tension * 46);
  for (let i = 0; i < moteCount; i++) {
    const speed = 22 + (i % 7) * 9 + tension * 28;
    const mx = ((i * 97 + timeSec * speed) % (width + 40)) - 20;
    const my = height * 0.25 + ((i * 53) % (height * 0.7)) + Math.sin(timeSec * 1.4 + i) * 7;
    const isBlueSpice = i % 3 === 0;
    ctx.fillStyle = isBlueSpice
      ? `rgba(102, 210, 255, ${0.28 + (ecology + 1) * 0.18})`
      : `rgba(242, 194, 102, ${0.22 + tension * 0.3})`;
    ctx.beginPath();
    ctx.arc(mx, my, isBlueSpice ? 1.8 : 1.3, 0, Math.PI * 2);
    ctx.fill();
  }

  // 8. Bottom vignette & live metric telemetry badge
  const vig = ctx.createLinearGradient(0, height * 0.68, 0, height);
  vig.addColorStop(0, "rgba(10, 8, 6, 0)");
  vig.addColorStop(1, "rgba(10, 8, 6, 0.88)");
  ctx.fillStyle = vig;
  ctx.fillRect(0, height * 0.68, width, height * 0.32);

  ctx.fillStyle = "rgba(244, 224, 180, 0.84)";
  ctx.font = "600 11px ui-monospace, SFMono-Regular, Menlo, monospace";
  ctx.fillText(pal.name, 16, 22);

  const metricTxt = `L1 |x|=${metrics.l1Norm.toFixed(2)}  ·  Epistemic d(x,p1,p2)=${metrics.epistemicGap.toFixed(2)}`;
  const tw = ctx.measureText(metricTxt).width;
  ctx.fillStyle = "rgba(102, 210, 255, 0.82)";
  ctx.fillText(metricTxt, Math.max(16, width - tw - 16), 22);

  ctx.restore();
}
