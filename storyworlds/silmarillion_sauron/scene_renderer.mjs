/**
 * 9-Layer Painterly Procedural Canvas Scene Background & Cast Staging Engine
 * for 'Mairon: A Silmarillion of Order and Shadow' (300-Encounter Edition).
 *
 * Renders a unique bespoke background composition for EVERY SINGLE ONE of the
 * 300 encounters across:
 *   - 24 Silmarillion architectural & landscape biomes
 *   - 28 encounter focal landmarks
 *   - 12 celestial sky formations
 *   - 12 animated atmospheric weather / particle engines
 *   - 6 camera framings & 7 character staging arrangements
 *   - Live SweepWeave telemetry modulation + directional rim-lit cast figures
 */

import { drawCharacter } from "./character_renderer.mjs";

// Deterministic fast PRNG so every encounter has unique, rock-steady geometry
function mulberry32(seed) {
  let a = (seed >>> 0) || 1;
  return function () {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function drawRidge(ctx, w, baseY, amp, peaks, rng, fill, stroke = null) {
  ctx.beginPath();
  ctx.moveTo(0, baseY + 300);
  ctx.lineTo(0, baseY - rng() * amp * 0.45);
  const step = w / peaks;
  for (let i = 1; i <= peaks; i++) {
    const x = i * step;
    const h = (0.25 + rng() * 0.85) * amp;
    const midX = x - step * (0.35 + rng() * 0.3);
    const midH = h * (0.45 + rng() * 0.55);
    ctx.lineTo(midX, baseY - midH);
    ctx.lineTo(x, baseY - h * (i === peaks ? 0.4 : 1));
  }
  ctx.lineTo(w, baseY + 300);
  ctx.closePath();
  ctx.fillStyle = fill;
  ctx.fill();
  if (stroke) {
    ctx.strokeStyle = stroke;
    ctx.lineWidth = 1.2;
    ctx.stroke();
  }
}

function drawRadialGlow(ctx, x, y, r, inner, outer = "rgba(0,0,0,0)") {
  const g = ctx.createRadialGradient(x, y, 1, x, y, Math.max(2, r));
  g.addColorStop(0, inner);
  g.addColorStop(1, outer);
  ctx.fillStyle = g;
  ctx.beginPath();
  ctx.arc(x, y, Math.max(2, r), 0, Math.PI * 2);
  ctx.fill();
}

function drawGothicArch(ctx, cx, baseY, archW, archH, fill, stroke) {
  ctx.beginPath();
  ctx.moveTo(cx - archW / 2, baseY);
  ctx.lineTo(cx - archW / 2, baseY - archH * 0.58);
  ctx.quadraticCurveTo(cx - archW * 0.42, baseY - archH * 0.92, cx, baseY - archH);
  ctx.quadraticCurveTo(cx + archW * 0.42, baseY - archH * 0.92, cx + archW / 2, baseY - archH * 0.58);
  ctx.lineTo(cx + archW / 2, baseY);
  ctx.closePath();
  if (fill) {
    ctx.fillStyle = fill;
    ctx.fill();
  }
  if (stroke) {
    ctx.strokeStyle = stroke;
    ctx.lineWidth = 1.4;
    ctx.stroke();
  }
}

// ---------------------------------------------------------------------------
// LAYER 2: 12 BESPOKE CELESTIAL SKY FORMATIONS
// ---------------------------------------------------------------------------

function drawCelestial(ctx, celestial, w, h, hy, t, pal, rng) {
  const glow = pal[5];
  const cx = w * (0.36 + rng() * 0.28);
  const cy = hy * (0.34 + rng() * 0.24);

  // Base twinkling starfield for nocturnal/cosmic skies
  if (!["golden_dawn", "ash_plume"].includes(celestial)) {
    const nStars = celestial === "star_dome" || celestial === "valacirca" ? 95 : 46;
    for (let i = 0; i < nStars; i++) {
      const sx = rng() * w;
      const sy = rng() * hy * 0.92;
      const sr = 0.6 + rng() * 1.4;
      const tw = 0.35 + 0.65 * Math.abs(Math.sin(t * (1.2 + (i % 5) * 0.4) + i));
      ctx.fillStyle = `rgba(236, 244, 255, ${tw * 0.78})`;
      ctx.beginPath();
      ctx.arc(sx, sy, sr, 0, Math.PI * 2);
      ctx.fill();
    }
  }

  switch (celestial) {
    case "valacirca": {
      // Seven burning stars of Varda's Sickle arching above the north
      const pts = [
        [w * 0.28, hy * 0.38], [w * 0.35, hy * 0.30], [w * 0.44, hy * 0.27],
        [w * 0.53, hy * 0.22], [w * 0.62, hy * 0.26], [w * 0.65, hy * 0.38], [w * 0.56, hy * 0.42],
      ];
      ctx.strokeStyle = "rgba(182, 224, 255, 0.32)";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      pts.forEach(([x, y], idx) => (idx === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y)));
      ctx.stroke();
      for (const [x, y] of pts) {
        drawRadialGlow(ctx, x, y, 16, "rgba(210, 238, 255, 0.85)");
        ctx.fillStyle = "#ffffff";
        ctx.beginPath();
        ctx.arc(x, y, 2.8, 0, Math.PI * 2);
        ctx.fill();
      }
      break;
    }
    case "two_lamps": {
      // Twin blazing celestial beams from Illuin (north) and Ormal (south)
      for (const lx of [w * 0.28, w * 0.72]) {
        drawRadialGlow(ctx, lx, hy * 0.32, 130, "rgba(255, 240, 178, 0.52)");
        ctx.fillStyle = "rgba(255, 248, 210, 0.92)";
        ctx.beginPath();
        ctx.arc(lx, hy * 0.32, 14, 0, Math.PI * 2);
        ctx.fill();
      }
      break;
    }
    case "two_trees_glow": {
      // Western silver-and-gold mingled aurora of Telperion & Laurelin
      drawRadialGlow(ctx, w * 0.32, hy * 0.78, w * 0.42, "rgba(245, 216, 136, 0.34)");
      drawRadialGlow(ctx, w * 0.68, hy * 0.78, w * 0.42, "rgba(186, 224, 255, 0.32)");
      break;
    }
    case "blood_moon": {
      drawRadialGlow(ctx, cx, cy, 92, "rgba(220, 68, 52, 0.46)");
      ctx.fillStyle = "#d95645";
      ctx.beginPath();
      ctx.arc(cx, cy, 28, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "rgba(70, 14, 18, 0.35)";
      ctx.beginPath();
      ctx.arc(cx - 7, cy - 4, 24, 0, Math.PI * 2);
      ctx.fill();
      break;
    }
    case "silver_moon": {
      drawRadialGlow(ctx, cx, cy, 88, "rgba(198, 226, 255, 0.44)");
      ctx.fillStyle = "#e8f3ff";
      ctx.beginPath();
      ctx.arc(cx, cy, 24, 0, Math.PI * 2);
      ctx.fill();
      break;
    }
    case "eclipse_sun": {
      drawRadialGlow(ctx, cx, cy, 118, `${glow}66`);
      ctx.strokeStyle = glow;
      ctx.lineWidth = 3.2;
      ctx.beginPath();
      ctx.arc(cx, cy, 34, 0, Math.PI * 2);
      ctx.stroke();
      ctx.fillStyle = "#0a070c";
      ctx.beginPath();
      ctx.arc(cx, cy, 32, 0, Math.PI * 2);
      ctx.fill();
      break;
    }
    case "eagle_storm": {
      // Manwë's colossal eagle-shaped storm-clouds darkening Armenelos
      ctx.fillStyle = "rgba(16, 22, 36, 0.78)";
      ctx.beginPath();
      ctx.moveTo(w * 0.5, hy * 0.38);
      ctx.quadraticCurveTo(w * 0.24, hy * 0.05, w * 0.04, hy * 0.42);
      ctx.quadraticCurveTo(w * 0.28, hy * 0.44, w * 0.5, hy * 0.58);
      ctx.quadraticCurveTo(w * 0.72, hy * 0.44, w * 0.96, hy * 0.42);
      ctx.quadraticCurveTo(w * 0.76, hy * 0.05, w * 0.5, hy * 0.38);
      ctx.fill();
      ctx.strokeStyle = "rgba(255, 214, 128, 0.45)";
      ctx.lineWidth = 1.6;
      ctx.stroke();
      break;
    }
    case "void_rift": {
      ctx.save();
      ctx.translate(cx, cy);
      ctx.rotate(-0.24);
      drawRadialGlow(ctx, 0, 0, 120, "rgba(148, 86, 232, 0.36)");
      ctx.fillStyle = "#040208";
      ctx.beginPath();
      ctx.ellipse(0, 0, 74, 15 + Math.sin(t * 2) * 3, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = "rgba(210, 158, 255, 0.65)";
      ctx.lineWidth = 1.8;
      ctx.stroke();
      ctx.restore();
      break;
    }
    case "ash_plume": {
      drawRadialGlow(ctx, w * 0.5, hy * 0.85, w * 0.52, "rgba(235, 86, 36, 0.34)");
      for (let i = 0; i < 7; i++) {
        const px = w * (0.12 + i * 0.13) + Math.sin(t * 0.4 + i) * 14;
        const py = hy * (0.28 + (i % 3) * 0.16);
        ctx.fillStyle = "rgba(22, 12, 16, 0.52)";
        ctx.beginPath();
        ctx.ellipse(px, py, 95 + rng() * 50, 32 + rng() * 18, 0, 0, Math.PI * 2);
        ctx.fill();
      }
      break;
    }
    case "golden_dawn": {
      drawRadialGlow(ctx, w * 0.5, hy, w * 0.58, "rgba(255, 224, 140, 0.46)");
      ctx.strokeStyle = "rgba(255, 235, 175, 0.22)";
      ctx.lineWidth = 1.5;
      for (let i = -5; i <= 5; i++) {
        const a = -Math.PI / 2 + i * 0.22;
        ctx.beginPath();
        ctx.moveTo(w * 0.5, hy);
        ctx.lineTo(w * 0.5 + Math.cos(a) * w * 0.65, hy + Math.sin(a) * hy * 1.1);
        ctx.stroke();
      }
      break;
    }
    case "bent_horizon": {
      // The flat world curving into a sphere as Ilúvatar bends the Seas!
      drawRadialGlow(ctx, w * 0.5, hy * 0.55, w * 0.46, "rgba(130, 225, 230, 0.34)");
      ctx.strokeStyle = "rgba(190, 240, 255, 0.55)";
      ctx.lineWidth = 2.2;
      ctx.beginPath();
      ctx.arc(w * 0.5, h * 1.45, w * 0.92, Math.PI * 1.24, Math.PI * 1.76);
      ctx.stroke();
      break;
    }
    default: {
      // star_dome — grand celestial harmonic rings
      ctx.strokeStyle = `${glow}40`;
      ctx.lineWidth = 1.2;
      for (let r = 80; r <= 240; r += 55) {
        ctx.beginPath();
        ctx.arc(w * 0.5, hy * 0.52, r, Math.PI, Math.PI * 2);
        ctx.stroke();
      }
      break;
    }
  }
}

// ---------------------------------------------------------------------------
// LAYERS 3 & 4: 24 BESPOKE SILMARILLION BIOME ARCHITECTURES & LANDSCAPES
// ---------------------------------------------------------------------------

function drawBiomeArchitecture(ctx, biome, w, h, hy, t, pal, rng) {
  const [skyTop, , , farSil, midArch, glow, ground] = pal;

  // Far mountain/horizon silhouette tailored to biome
  if (biome === "angband_bastion" || biome === "bragollach_fire") {
    // Iconic Three Smoking Peaks of Thangorodrim!
    ctx.fillStyle = farSil;
    ctx.beginPath();
    ctx.moveTo(0, hy + 10);
    ctx.lineTo(w * 0.14, hy - 95);
    ctx.lineTo(w * 0.28, hy - 185);
    ctx.lineTo(w * 0.40, hy - 90);
    ctx.lineTo(w * 0.50, hy - 220);
    ctx.lineTo(w * 0.62, hy - 88);
    ctx.lineTo(w * 0.74, hy - 178);
    ctx.lineTo(w * 0.88, hy - 85);
    ctx.lineTo(w, hy + 10);
    ctx.closePath();
    ctx.fill();
    for (const px of [w * 0.28, w * 0.50, w * 0.74]) {
      drawRadialGlow(ctx, px, hy - 185, 58, `${glow}44`);
    }
  } else if (biome === "armenelos_citadel" || biome === "temple_of_melkor") {
    // Sacred flat-topped pillar-mountain Meneltarma in the background!
    ctx.fillStyle = farSil;
    ctx.beginPath();
    ctx.moveTo(0, hy + 8);
    ctx.lineTo(w * 0.26, hy - 35);
    ctx.lineTo(w * 0.42, hy - 178);
    ctx.lineTo(w * 0.58, hy - 178);
    ctx.lineTo(w * 0.74, hy - 35);
    ctx.lineTo(w, hy + 8);
    ctx.closePath();
    ctx.fill();
  } else if (!["timeless_halls", "utumno_pits", "sammath_naur", "menegroth_caves", "akallabeth_wave"].includes(biome)) {
    drawRidge(ctx, w, hy + 6, 95 + rng() * 55, 7 + Math.floor(rng() * 5), rng, farSil);
  }

  // Midground bespoke biome structures
  switch (biome) {
    case "timeless_halls": {
      // Sweeping golden harmonic ribbons & soaring celestial vault ribs
      for (let i = 0; i < 5; i++) {
        ctx.strokeStyle = i % 2 === 0 ? `${glow}58` : "rgba(154, 198, 255, 0.42)";
        ctx.lineWidth = 2.4 - i * 0.25;
        ctx.beginPath();
        for (let x = 0; x <= w; x += 24) {
          const y = hy * 0.55 + Math.sin(x * 0.008 + t * 0.9 + i * 1.1) * (36 + i * 8);
          if (x === 0) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();
      }
      for (let i = 0; i < 5; i++) {
        const ax = w * (0.1 + i * 0.2);
        drawGothicArch(ctx, ax, hy + 45, w * 0.18, hy * 0.92, null, `${glow}44`);
      }
      break;
    }
    case "aule_forge": {
      // Monumental bronze forge-pillars & glowing molten ore channels
      for (let i = 0; i < 6; i++) {
        const px = w * (0.06 + i * 0.176);
        ctx.fillStyle = midArch;
        ctx.fillRect(px - 18, 20, 36, hy + 40);
        ctx.strokeStyle = `${glow}55`;
        ctx.lineWidth = 1.4;
        ctx.strokeRect(px - 18, 20, 36, hy + 40);
      }
      // Molten veins descending rear wall
      for (let i = 0; i < 3; i++) {
        const lx = w * (0.24 + i * 0.26);
        const lg = ctx.createLinearGradient(lx, hy - 140, lx, hy + 30);
        lg.addColorStop(0, `${glow}11`);
        lg.addColorStop(1, `${glow}aa`);
        ctx.fillStyle = lg;
        ctx.fillRect(lx - 7, hy - 140, 14, 175);
      }
      break;
    }
    case "almaren_lamps": {
      // Mirror-lake & twin monumental crystal lamp-pillars on horizon
      const water = ctx.createLinearGradient(0, hy, 0, h);
      water.addColorStop(0, "#245460");
      water.addColorStop(1, ground);
      ctx.fillStyle = water;
      ctx.fillRect(0, hy, w, h - hy);
      for (const lx of [w * 0.26, w * 0.74]) {
        ctx.fillStyle = midArch;
        ctx.beginPath();
        ctx.moveTo(lx - 26, hy + 8);
        ctx.lineTo(lx - 9, hy - 175);
        ctx.lineTo(lx + 9, hy - 175);
        ctx.lineTo(lx + 26, hy + 8);
        ctx.closePath();
        ctx.fill();
        drawRadialGlow(ctx, lx, hy - 182, 48, "rgba(255, 240, 168, 0.85)");
        // Reflection on water
        ctx.fillStyle = "rgba(255, 236, 160, 0.20)";
        ctx.fillRect(lx - 14, hy + 2, 28, h - hy);
      }
      break;
    }
    case "utumno_pits": {
      // Frozen obsidian cavern ceiling with jagged hanging ice-stalactites & chains
      ctx.fillStyle = "#080f18";
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.lineTo(w, 0);
      for (let x = w; x >= 0; x -= 48) {
        ctx.lineTo(x, 38 + rng() * 92);
      }
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = "rgba(140, 200, 255, 0.35)";
      ctx.lineWidth = 1.6;
      for (let i = 0; i < 6; i++) {
        const cx = w * (0.12 + i * 0.15);
        ctx.beginPath();
        ctx.moveTo(cx, 0);
        ctx.lineTo(cx + Math.sin(t + i) * 4, hy + 25);
        ctx.stroke();
      }
      break;
    }
    case "cuivienen_stars": {
      // Mirror-bay reflecting stars + pine headland silhouettes + waterfall mist
      ctx.fillStyle = "#0b1a30";
      ctx.fillRect(0, hy, w, h - hy);
      // Cascading silver cliff falls on left
      ctx.fillStyle = "rgba(190, 228, 255, 0.34)";
      for (let i = 0; i < 3; i++) {
        ctx.fillRect(w * (0.12 + i * 0.045), hy - 95, 10, 102);
      }
      // Tall dark lakeside pines
      ctx.fillStyle = midArch;
      for (let i = 0; i < 14; i++) {
        const tx = (i < 7 ? w * (0.02 + i * 0.045) : w * (0.68 + (i - 7) * 0.048));
        const th = 42 + rng() * 48;
        ctx.beginPath();
        ctx.moveTo(tx, hy - th);
        ctx.lineTo(tx - 14, hy + 6);
        ctx.lineTo(tx + 14, hy + 6);
        ctx.closePath();
        ctx.fill();
      }
      break;
    }
    case "angband_bastion": {
      // Colossal jagged black iron citadel wall & glowing furnace embrasures
      ctx.fillStyle = midArch;
      ctx.fillRect(w * 0.12, hy - 74, w * 0.76, 86);
      for (let i = 0; i < 9; i++) {
        const tx = w * (0.14 + i * 0.09);
        const th = 88 + (i % 3) * 26;
        ctx.fillRect(tx - 16, hy - th, 32, th + 12);
        // Slit furnace light
        ctx.fillStyle = `${glow}cc`;
        ctx.fillRect(tx - 2.5, hy - th + 18, 5, 22);
        ctx.fillStyle = midArch;
      }
      drawGothicArch(ctx, w * 0.5, hy + 14, 96, 84, "#09070c", `${glow}88`);
      break;
    }
    case "lammoth_unlight": {
      // Jagged coastal ice-cliffs laced with encroaching black-violet Unlight webs
      drawRidge(ctx, w, hy + 8, 125, 9, rng, midArch, "rgba(184, 124, 255, 0.35)");
      ctx.strokeStyle = "rgba(184, 124, 255, 0.34)";
      ctx.lineWidth = 1.4;
      for (let i = 0; i < 12; i++) {
        const a = (i * Math.PI * 2) / 12;
        ctx.beginPath();
        ctx.moveTo(w * 0.5, hy * 0.55);
        ctx.lineTo(w * 0.5 + Math.cos(a) * w * 0.6, hy * 0.55 + Math.sin(a) * h * 0.6);
        ctx.stroke();
      }
      break;
    }
    case "beleriand_siege": {
      // Wide watch-plain with distant Elven watchtowers & glowing siege braziers
      drawRidge(ctx, w, hy + 10, 44, 10, rng, midArch);
      for (const tx of [w * 0.18, w * 0.82]) {
        ctx.fillStyle = midArch;
        ctx.fillRect(tx - 11, hy - 86, 22, 92);
        drawRadialGlow(ctx, tx, hy - 90, 22, `${glow}aa`);
      }
      for (let i = 0; i < 11; i++) {
        drawRadialGlow(ctx, w * (0.08 + i * 0.084), hy + 4, 16, "rgba(255, 130, 56, 0.55)");
      }
      break;
    }
    case "menegroth_caves": {
      // Carved subterranean beech-tree pillars of the Thousand Caves + glowing Girdle mist
      for (let i = 0; i < 7; i++) {
        const cx = w * (0.06 + i * 0.146);
        ctx.fillStyle = midArch;
        ctx.fillRect(cx - 14, 14, 28, hy + 42);
        // Carved stone branches arching across ceiling
        ctx.strokeStyle = `${glow}44`;
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(cx, 70);
        ctx.quadraticCurveTo(cx + 60, 24, cx + 120, 70);
        ctx.stroke();
        drawRadialGlow(ctx, cx, hy - 70, 26, `${glow}44`);
      }
      break;
    }
    case "bragollach_fire": {
      // Rivers of molten flame carving through blackened plains of Anfauglith
      ctx.fillStyle = "#160809";
      ctx.fillRect(0, hy, w, h - hy);
      for (let i = 0; i < 5; i++) {
        const rx = w * (0.12 + i * 0.19);
        ctx.strokeStyle = i % 2 === 0 ? "#ff7730" : "#ffd266";
        ctx.lineWidth = 5 + (i % 3) * 3;
        ctx.beginPath();
        ctx.moveTo(rx, hy);
        ctx.bezierCurveTo(rx - 40, hy + 60, rx + 50, hy + 130, rx - 15, h);
        ctx.stroke();
      }
      break;
    }
    case "tol_in_gaurhoth": {
      // River Sirion & black arched wolf-watchtower rising from river-isle
      ctx.fillStyle = "#111724";
      ctx.fillRect(0, hy, w, h - hy);
      // Central watchtower spire on rocky isle
      ctx.fillStyle = midArch;
      ctx.beginPath();
      ctx.moveTo(w * 0.36, hy + 12);
      ctx.lineTo(w * 0.43, hy - 52);
      ctx.lineTo(w * 0.46, hy - 190);
      ctx.lineTo(w * 0.50, hy - 218);
      ctx.lineTo(w * 0.54, hy - 190);
      ctx.lineTo(w * 0.57, hy - 52);
      ctx.lineTo(w * 0.64, hy + 12);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = `${glow}66`;
      ctx.lineWidth = 1.4;
      ctx.stroke();
      // Narrow stone bridge arches crossing Sirion
      for (let i = 0; i < 5; i++) {
        drawGothicArch(ctx, w * (0.15 + i * 0.175), hy + 48, w * 0.15, 42, "#0c0f18", `${glow}44`);
      }
      break;
    }
    case "taur_nu_fuin": {
      // Dense towering black pines of Dorthonion with eerie mist shafts
      for (let i = 0; i < 18; i++) {
        const tx = (i / 17) * w;
        const tw = 16 + rng() * 14;
        ctx.fillStyle = i % 2 === 0 ? farSil : midArch;
        ctx.fillRect(tx - tw * 0.25, 0, tw * 0.5, hy + 45);
        for (let b = 0; b < 4; b++) {
          ctx.beginPath();
          ctx.moveTo(tx, 25 + b * 48);
          ctx.lineTo(tx - tw * 1.9, 65 + b * 48);
          ctx.lineTo(tx + tw * 1.9, 65 + b * 48);
          ctx.closePath();
          ctx.fill();
        }
      }
      break;
    }
    case "gondolin_ruin": {
      // Tall slender ivory spires of the Hidden City silhouetted against orange flame
      drawRadialGlow(ctx, w * 0.5, hy, w * 0.48, "rgba(255, 132, 48, 0.42)");
      for (let i = 0; i < 9; i++) {
        const tx = w * (0.16 + i * 0.085);
        const th = 70 + ((i * 37) % 105);
        ctx.fillStyle = midArch;
        ctx.beginPath();
        ctx.moveTo(tx - 10, hy + 10);
        ctx.lineTo(tx - 7, hy - th);
        ctx.lineTo(tx, hy - th - 26);
        ctx.lineTo(tx + 7, hy - th);
        ctx.lineTo(tx + 10, hy + 10);
        ctx.closePath();
        ctx.fill();
      }
      break;
    }
    case "war_of_wrath": {
      // Foaming golden western surf & distant white swan-ship sails of Aman
      ctx.fillStyle = "#19304d";
      ctx.fillRect(0, hy, w, h - hy);
      for (let i = 0; i < 5; i++) {
        const sx = w * (0.16 + i * 0.17);
        const sy = hy + 6 + (i % 2) * 14;
        ctx.fillStyle = "rgba(248, 246, 236, 0.86)";
        ctx.beginPath();
        ctx.moveTo(sx, sy - 58);
        ctx.quadraticCurveTo(sx + 26, sy - 28, sx + 8, sy);
        ctx.lineTo(sx - 12, sy);
        ctx.closePath();
        ctx.fill();
      }
      break;
    }
    case "lindon_harbor": {
      // Marble arched piers of Mithlond & slender silver-prowed Elven ships
      ctx.fillStyle = "#163854";
      ctx.fillRect(0, hy, w, h - hy);
      for (let i = 0; i < 6; i++) {
        drawGothicArch(ctx, w * (0.12 + i * 0.15), hy + 18, 86, 62, midArch, `${glow}66`);
      }
      break;
    }
    case "eregion_foundry": {
      // Sunlit silver-and-holly vaulted colonnade of Ost-in-Edhil
      for (let i = 0; i < 7; i++) {
        const cx = w * (0.08 + i * 0.14);
        drawGothicArch(ctx, cx, hy + 28, 94, 168, null, `${glow}66`);
        ctx.fillStyle = midArch;
        ctx.fillRect(cx - 52, hy - 165, 14, 195);
      }
      break;
    }
    case "sammath_naur": {
      // Blistering magma cavern with stone causeway spanning blinding gold-crimson fire
      drawRadialGlow(ctx, w * 0.5, hy + 65, w * 0.52, "rgba(255, 138, 36, 0.55)");
      ctx.fillStyle = "#1c0907";
      ctx.fillRect(0, 0, w * 0.16, h);
      ctx.fillRect(w * 0.84, 0, w * 0.16, h);
      // Glowing lava river below bridge
      const lava = ctx.createLinearGradient(0, hy, 0, h);
      lava.addColorStop(0, "#ff9929");
      lava.addColorStop(0.5, "#cc3314");
      lava.addColorStop(1, "#2b0907");
      ctx.fillStyle = lava;
      ctx.fillRect(w * 0.16, hy, w * 0.68, h - hy);
      // Narrow obsidian forging causeway
      ctx.fillStyle = "#24161a";
      ctx.beginPath();
      ctx.moveTo(w * 0.24, h);
      ctx.lineTo(w * 0.42, hy + 8);
      ctx.lineTo(w * 0.58, hy + 8);
      ctx.lineTo(w * 0.76, h);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = "#ffaa44";
      ctx.lineWidth = 1.6;
      ctx.stroke();
      break;
    }
    case "barad_dur": {
      // Colossal jagged cantilevered Dark Tower rising past upper frame
      ctx.fillStyle = midArch;
      ctx.beginPath();
      ctx.moveTo(w * 0.24, hy + 20);
      ctx.lineTo(w * 0.36, hy - 70);
      ctx.lineTo(w * 0.34, hy - 140);
      ctx.lineTo(w * 0.42, 16);
      ctx.lineTo(w * 0.46, 56);
      ctx.lineTo(w * 0.54, 56);
      ctx.lineTo(w * 0.58, 16);
      ctx.lineTo(w * 0.66, hy - 140);
      ctx.lineTo(w * 0.64, hy - 70);
      ctx.lineTo(w * 0.76, hy + 20);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = `${glow}66`;
      ctx.lineWidth = 1.4;
      ctx.stroke();
      drawRadialGlow(ctx, w * 0.5, 44, 54, "rgba(255, 110, 36, 0.78)");
      break;
    }
    case "eastern_steppes": {
      // Iron-paved basalt imperial highway converging to sun-gold horizon domes of Rhûn & Harad
      ctx.fillStyle = midArch;
      for (let i = 0; i < 4; i++) {
        const dx = w * (0.24 + i * 0.17);
        ctx.beginPath();
        ctx.arc(dx, hy + 2, 26 + (i % 2) * 12, Math.PI, Math.PI * 2);
        ctx.fill();
      }
      ctx.fillStyle = "#2b1d15";
      ctx.beginPath();
      ctx.moveTo(w * 0.22, h);
      ctx.lineTo(w * 0.46, hy);
      ctx.lineTo(w * 0.54, hy);
      ctx.lineTo(w * 0.78, h);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = `${glow}55`;
      ctx.lineWidth = 1.2;
      ctx.stroke();
      break;
    }
    case "umbar_armada": {
      // Horizon choked with towering golden-and-black Númenórean war-galleons!
      ctx.fillStyle = "#112238";
      ctx.fillRect(0, hy, w, h - hy);
      for (let i = 0; i < 11; i++) {
        const sx = w * (0.06 + i * 0.088);
        const sy = hy + 6 + (i % 3) * 10;
        const sh = 42 + (i % 3) * 20;
        ctx.fillStyle = "#1c1721";
        ctx.fillRect(sx - 18, sy - 6, 36, 9);
        ctx.fillStyle = i % 2 === 0 ? "#e6b44c" : "#d9923b";
        ctx.beginPath();
        ctx.moveTo(sx, sy - sh);
        ctx.quadraticCurveTo(sx + 20, sy - sh * 0.5, sx + 12, sy - 8);
        ctx.lineTo(sx - 12, sy - 8);
        ctx.closePath();
        ctx.fill();
      }
      break;
    }
    case "armenelos_citadel": {
      // Dazzling white-marble & gilded tiered imperial colonnades of Westernesse
      ctx.fillStyle = midArch;
      ctx.fillRect(w * 0.14, hy - 58, w * 0.72, 66);
      for (let i = 0; i < 11; i++) {
        const cx = w * (0.17 + i * 0.066);
        ctx.fillStyle = "#d9d4c7";
        ctx.fillRect(cx - 4, hy - 96, 8, 98);
      }
      // Golden star dome
      ctx.fillStyle = "#e8bc58";
      ctx.beginPath();
      ctx.arc(w * 0.5, hy - 96, 48, Math.PI, Math.PI * 2);
      ctx.fill();
      break;
    }
    case "temple_of_melkor": {
      // Monstrous 500-foot blackened silver dome of the Temple of Melkor!
      ctx.fillStyle = "#2b2430";
      ctx.beginPath();
      ctx.arc(w * 0.5, hy - 22, 165, Math.PI, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = "#b8c4d4";
      ctx.lineWidth = 2.4;
      ctx.stroke();
      // Crimson-lit colonnade ring
      for (let i = 0; i < 12; i++) {
        const cx = w * (0.20 + i * 0.055);
        ctx.fillStyle = "#140e17";
        ctx.fillRect(cx - 5, hy - 26, 10, 40);
      }
      drawRadialGlow(ctx, w * 0.5, hy - 188, 65, "rgba(255, 118, 44, 0.52)");
      break;
    }
    case "akallabeth_wave": {
      // Colossal sky-high curving green-black abyssal wave cresting over sinking marble spires!
      const wg = ctx.createLinearGradient(0, hy - 160, 0, h);
      wg.addColorStop(0, "#4ea8a8");
      wg.addColorStop(0.4, "#153d4a");
      wg.addColorStop(1, "#07141c");
      ctx.fillStyle = wg;
      ctx.beginPath();
      ctx.moveTo(0, h);
      ctx.lineTo(0, hy - 110 + Math.sin(t * 2) * 8);
      ctx.quadraticCurveTo(w * 0.35, hy - 195 + Math.cos(t * 1.7) * 10, w * 0.65, hy - 120);
      ctx.quadraticCurveTo(w * 0.85, hy - 65, w, hy - 20);
      ctx.lineTo(w, h);
      ctx.closePath();
      ctx.fill();
      // Foaming crest line
      ctx.strokeStyle = "rgba(210, 248, 250, 0.72)";
      ctx.lineWidth = 3.2;
      ctx.beginPath();
      ctx.moveTo(0, hy - 110 + Math.sin(t * 2) * 8);
      ctx.quadraticCurveTo(w * 0.35, hy - 195 + Math.cos(t * 1.7) * 10, w * 0.65, hy - 120);
      ctx.stroke();
      break;
    }
    default: {
      // orodruin_climax — jagged volcanic obsidian ridge + glowing fissures
      drawRidge(ctx, w, hy + 8, 130, 8, rng, midArch, `${glow}66`);
      drawRadialGlow(ctx, w * 0.5, hy - 42, 130, "rgba(255, 102, 36, 0.44)");
      break;
    }
  }
}

// ---------------------------------------------------------------------------
// LAYER 5: 28 BESPOKE ENCOUNTER FOCAL LANDMARKS
// ---------------------------------------------------------------------------

function drawLandmark(ctx, landmark, w, h, hy, t, pal) {
  const glow = pal[5];
  const cx = w * 0.5;
  const ly = hy + 24;

  ctx.save();
  switch (landmark) {
    case "world_sphere": {
      drawRadialGlow(ctx, cx, hy - 45, 72, `${glow}55`);
      ctx.strokeStyle = glow;
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.arc(cx, hy - 45, 42, 0, Math.PI * 2);
      ctx.stroke();
      ctx.beginPath();
      ctx.ellipse(cx, hy - 45, 42, 16, Math.sin(t * 0.4) * 0.3, 0, Math.PI * 2);
      ctx.stroke();
      break;
    }
    case "anvil_of_aule": {
      ctx.fillStyle = "#291c18";
      ctx.beginPath();
      ctx.moveTo(cx - 56, ly + 10);
      ctx.lineTo(cx - 38, ly - 16);
      ctx.lineTo(cx - 62, ly - 32);
      ctx.lineTo(cx + 62, ly - 32);
      ctx.lineTo(cx + 38, ly - 16);
      ctx.lineTo(cx + 56, ly + 10);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = "#f2ba5c";
      ctx.lineWidth = 1.8;
      ctx.stroke();
      drawRadialGlow(ctx, cx, ly - 34, 34, "rgba(255, 200, 96, 0.65)");
      break;
    }
    case "broken_lamp": {
      ctx.strokeStyle = "#ffd685";
      ctx.lineWidth = 4;
      ctx.beginPath();
      ctx.moveTo(cx - 48, ly + 12);
      ctx.lineTo(cx + 22, ly - 78);
      ctx.stroke();
      drawRadialGlow(ctx, cx + 22, ly - 78, 56, "rgba(255, 130, 48, 0.72)");
      break;
    }
    case "chain_angainor": {
      ctx.strokeStyle = "#9eb8d9";
      ctx.lineWidth = 3;
      for (let i = -3; i <= 3; i++) {
        ctx.beginPath();
        ctx.ellipse(cx + i * 24, ly - 48 + Math.abs(i) * 8, 15, 7, i * 0.15, 0, Math.PI * 2);
        ctx.stroke();
      }
      break;
    }
    case "iron_crown_silmarils": {
      ctx.fillStyle = "#1c1f29";
      ctx.beginPath();
      ctx.moveTo(cx - 46, hy - 20);
      ctx.lineTo(cx - 52, hy - 66);
      ctx.lineTo(cx - 24, hy - 44);
      ctx.lineTo(cx, hy - 78);
      ctx.lineTo(cx + 24, hy - 44);
      ctx.lineTo(cx + 52, hy - 66);
      ctx.lineTo(cx + 46, hy - 20);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = "#9bb0c9";
      ctx.lineWidth = 1.6;
      ctx.stroke();
      for (const sx of [cx - 22, cx, cx + 22]) {
        drawRadialGlow(ctx, sx, hy - 38, 18, "rgba(235, 248, 255, 0.92)");
      }
      break;
    }
    case "harp_of_finrod": {
      const r1 = 22 + ((t * 28) % 64);
      const r2 = 22 + (((t * 28) + 32) % 64);
      ctx.strokeStyle = `rgba(155, 245, 210, ${Math.max(0, 0.72 - r1 / 92)})`;
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(cx, hy - 30, r1, 0, Math.PI * 2);
      ctx.stroke();
      ctx.strokeStyle = `rgba(255, 110, 72, ${Math.max(0, 0.72 - r2 / 92)})`;
      ctx.beginPath();
      ctx.arc(cx, hy - 30, r2, 0, Math.PI * 2);
      ctx.stroke();
      break;
    }
    case "doors_of_durin": {
      // Glowing ithildin silver archway of Khazad-dûm!
      drawGothicArch(ctx, cx, hy + 18, 138, 152, "rgba(8, 14, 26, 0.78)", "#c7ecff");
      drawRadialGlow(ctx, cx, hy - 64, 58, "rgba(156, 224, 255, 0.34)");
      // Seven stars & Hammer-and-Anvil crest inside arch
      for (let i = -3; i <= 3; i++) {
        ctx.fillStyle = "#e6f7ff";
        ctx.beginPath();
        ctx.arc(cx + i * 13, hy - 94 + Math.abs(i) * 4, 2.2, 0, Math.PI * 2);
        ctx.fill();
      }
      break;
    }
    case "mirror_of_galadriel": {
      ctx.fillStyle = "#cadcf0";
      ctx.beginPath();
      ctx.ellipse(cx, ly - 4, 48, 13, 0, 0, Math.PI * 2);
      ctx.fill();
      drawRadialGlow(ctx, cx, ly - 24, 66, "rgba(176, 228, 255, 0.56)");
      break;
    }
    case "ring_crucible":
    case "one_ring_fire": {
      const rr = 34 + Math.sin(t * 2.5) * 2;
      drawRadialGlow(ctx, cx, hy - 48, 86, "rgba(255, 178, 56, 0.56)");
      ctx.strokeStyle = "#ffe278";
      ctx.lineWidth = landmark === "one_ring_fire" ? 6.5 : 4.2;
      ctx.beginPath();
      ctx.arc(cx, hy - 48, rr, 0, Math.PI * 2);
      ctx.stroke();
      ctx.strokeStyle = "rgba(255, 96, 36, 0.85)";
      ctx.lineWidth = 1.6;
      ctx.setLineDash([6, 4]);
      ctx.beginPath();
      ctx.arc(cx, hy - 48, rr + 11, t * 0.4, t * 0.4 + Math.PI * 2);
      ctx.stroke();
      ctx.setLineDash([]);
      break;
    }
    case "white_tree_nimloth": {
      // Luminous White Tree of Armenelos with silver-white blossoms!
      ctx.strokeStyle = "#e8eff5";
      ctx.lineWidth = 6;
      ctx.beginPath();
      ctx.moveTo(cx, ly + 8);
      ctx.lineTo(cx, ly - 78);
      ctx.stroke();
      ctx.lineWidth = 2.6;
      for (const [bx, by] of [[-52, -118], [-28, -134], [0, -142], [28, -134], [52, -118]]) {
        ctx.beginPath();
        ctx.moveTo(cx, ly - 68);
        ctx.quadraticCurveTo(cx + bx * 0.5, ly - 102, cx + bx, ly + by);
        ctx.stroke();
        drawRadialGlow(ctx, cx + bx, ly + by, 22, "rgba(255, 255, 255, 0.58)");
      }
      break;
    }
    case "nine_thrones": {
      for (let i = -4; i <= 4; i++) {
        const tx = cx + i * 36;
        const th = 56 - Math.abs(i) * 4;
        ctx.fillStyle = "#12101a";
        ctx.fillRect(tx - 8, hy - th + 14, 16, th);
        drawRadialGlow(ctx, tx, hy - th + 12, 10, "rgba(130, 228, 212, 0.55)");
      }
      break;
    }
    case "narsil_aeglos": {
      // Crossed radiant Narsil & silver-flaming Aeglos against Orodruin's glare
      drawRadialGlow(ctx, cx, hy - 44, 68, "rgba(255, 232, 164, 0.45)");
      ctx.strokeStyle = "#fff8dc";
      ctx.lineWidth = 3.4;
      ctx.beginPath();
      ctx.moveTo(cx - 56, ly);
      ctx.lineTo(cx + 56, hy - 96);
      ctx.stroke();
      ctx.strokeStyle = "#bfe8ff";
      ctx.beginPath();
      ctx.moveTo(cx + 56, ly);
      ctx.lineTo(cx - 56, hy - 96);
      ctx.stroke();
      break;
    }
    case "white_swan_ship": {
      ctx.fillStyle = "#f2f5f8";
      ctx.beginPath();
      ctx.moveTo(cx - 72, ly - 6);
      ctx.quadraticCurveTo(cx, ly + 18, cx + 68, ly - 10);
      ctx.quadraticCurveTo(cx + 84, ly - 48, cx + 56, ly - 58);
      ctx.lineTo(cx + 46, ly - 16);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = "#e0ad4f";
      ctx.lineWidth = 1.6;
      ctx.stroke();
      break;
    }
    case "girdle_veil": {
      for (let i = 0; i < 4; i++) {
        ctx.strokeStyle = `rgba(217, 184, 255, ${0.42 - i * 0.08})`;
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.ellipse(cx, hy - 32, 140 + i * 28, 36 + i * 10, Math.sin(t * 0.4 + i) * 0.08, 0, Math.PI * 2);
        ctx.stroke();
      }
      break;
    }
    case "two_lamps_pillars": {
      for (const lx of [cx - 110, cx + 110]) {
        ctx.fillStyle = "#325866";
        ctx.fillRect(lx - 8, hy - 140, 16, 152);
        drawRadialGlow(ctx, lx, hy - 144, 42, "rgba(255, 240, 175, 0.85)");
      }
      break;
    }
    case "star_waterfall": {
      ctx.fillStyle = "rgba(195, 232, 255, 0.36)";
      ctx.fillRect(cx - 26, hy - 120, 52, 134);
      for (let i = 0; i < 3; i++) {
        ctx.strokeStyle = `rgba(195, 235, 255, ${0.5 - i * 0.14})`;
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.ellipse(cx, ly + 4, 34 + i * 24 + ((t * 14) % 16), 8 + i * 4, 0, 0, Math.PI * 2);
        ctx.stroke();
      }
      break;
    }
    case "unlight_web": {
      ctx.strokeStyle = "rgba(192, 136, 255, 0.56)";
      ctx.lineWidth = 1.2;
      for (let r = 24; r <= 96; r += 24) {
        ctx.beginPath();
        ctx.arc(cx, hy - 42, r, 0, Math.PI * 2);
        ctx.stroke();
      }
      for (let i = 0; i < 8; i++) {
        const a = (i * Math.PI) / 4;
        ctx.beginPath();
        ctx.moveTo(cx, hy - 42);
        ctx.lineTo(cx + Math.cos(a) * 112, hy - 42 + Math.sin(a) * 112);
        ctx.stroke();
      }
      break;
    }
    case "thangorodrim_gate": {
      drawGothicArch(ctx, cx, hy + 20, 118, 108, "#08060b", "#e67c45");
      ctx.strokeStyle = "#524654";
      ctx.lineWidth = 2.4;
      for (let x = cx - 44; x <= cx + 44; x += 14) {
        ctx.beginPath();
        ctx.moveTo(x, hy - 74);
        ctx.lineTo(x, hy + 18);
        ctx.stroke();
      }
      break;
    }
    case "maedhros_precipice": {
      ctx.fillStyle = "#1a1724";
      ctx.beginPath();
      ctx.moveTo(cx - 110, hy - 140);
      ctx.lineTo(cx + 34, hy - 120);
      ctx.lineTo(cx - 18, hy + 16);
      ctx.lineTo(cx - 110, hy + 16);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = "#b8d0eb";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(cx + 18, hy - 120);
      ctx.lineTo(cx + 18, hy - 46);
      ctx.stroke();
      drawRadialGlow(ctx, cx + 18, hy - 42, 20, "rgba(255, 224, 150, 0.58)");
      break;
    }
    case "lava_rivers": {
      ctx.strokeStyle = "#ff8533";
      ctx.lineWidth = 3.2;
      ctx.beginPath();
      ctx.moveTo(cx - 90, ly + 22);
      ctx.lineTo(cx - 26, hy - 12);
      ctx.lineTo(cx + 18, hy + 8);
      ctx.lineTo(cx + 95, ly + 26);
      ctx.stroke();
      drawRadialGlow(ctx, cx, hy - 2, 58, "rgba(255, 110, 36, 0.45)");
      break;
    }
    case "wolf_bridge": {
      for (const sx of [cx - 88, cx + 88]) {
        ctx.strokeStyle = "#8a4242";
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(sx, ly + 8);
        ctx.lineTo(sx, hy - 68);
        ctx.stroke();
        drawRadialGlow(ctx, sx, hy - 72, 18, "rgba(255, 96, 56, 0.72)");
      }
      break;
    }
    case "vampire_flight": {
      const fx = cx + Math.sin(t * 1.4) * 38;
      const fy = hy - 84 + Math.cos(t * 2.1) * 10;
      ctx.fillStyle = "#120914";
      ctx.beginPath();
      ctx.moveTo(fx, fy);
      ctx.quadraticCurveTo(fx - 46, fy - 34, fx - 72, fy + 6);
      ctx.quadraticCurveTo(fx - 28, fy + 4, fx, fy + 16);
      ctx.quadraticCurveTo(fx + 28, fy + 4, fx + 72, fy + 6);
      ctx.quadraticCurveTo(fx + 46, fy - 34, fx, fy);
      ctx.fill();
      ctx.strokeStyle = "#e05646";
      ctx.lineWidth = 1.2;
      ctx.stroke();
      break;
    }
    case "dragon_pyre": {
      drawRadialGlow(ctx, cx, hy - 28, 86, "rgba(255, 146, 42, 0.62)");
      ctx.strokeStyle = "#ffe07d";
      ctx.lineWidth = 2.4;
      for (let i = 0; i < 4; i++) {
        const a = t * 1.8 + (i * Math.PI) / 2;
        ctx.beginPath();
        ctx.arc(cx, hy - 32, 26 + i * 10, a, a + Math.PI * 0.85);
        ctx.stroke();
      }
      break;
    }
    case "gondolin_fountain": {
      ctx.fillStyle = "#dce6f2";
      ctx.fillRect(cx - 26, hy - 6, 52, 18);
      const jet = ctx.createLinearGradient(cx, hy - 6, cx, hy - 118);
      jet.addColorStop(0, "rgba(255, 232, 168, 0.85)");
      jet.addColorStop(1, "rgba(255, 146, 62, 0)");
      ctx.fillStyle = jet;
      ctx.fillRect(cx - 6, hy - 118, 12, 112);
      break;
    }
    case "mithlond_beacon": {
      ctx.fillStyle = "#dce6f2";
      ctx.fillRect(cx - 14, hy - 134, 28, 144);
      drawRadialGlow(ctx, cx, hy - 140, 48, "rgba(255, 244, 194, 0.82)");
      ctx.fillStyle = "rgba(220, 242, 255, 0.16)";
      ctx.beginPath();
      ctx.moveTo(cx, hy - 140);
      ctx.lineTo(w, hy - 190);
      ctx.lineTo(w, hy - 90);
      ctx.closePath();
      ctx.fill();
      break;
    }
    case "golden_armada": {
      ctx.fillStyle = "#1b141f";
      ctx.beginPath();
      ctx.moveTo(cx - 86, ly - 4);
      ctx.lineTo(cx + 86, ly - 4);
      ctx.lineTo(cx + 66, ly + 18);
      ctx.lineTo(cx - 66, ly + 18);
      ctx.closePath();
      ctx.fill();
      ctx.fillStyle = "#edb84c";
      ctx.beginPath();
      ctx.moveTo(cx, hy - 116);
      ctx.quadraticCurveTo(cx + 46, hy - 58, cx + 32, ly - 8);
      ctx.lineTo(cx - 32, ly - 8);
      ctx.closePath();
      ctx.fill();
      break;
    }
    case "sacrificial_dome": {
      ctx.fillStyle = "#1b121c";
      ctx.fillRect(cx - 42, ly - 24, 84, 34);
      ctx.strokeStyle = "#e8a848";
      ctx.lineWidth = 1.8;
      ctx.strokeRect(cx - 42, ly - 24, 84, 34);
      drawRadialGlow(ctx, cx, ly - 44, 62, "rgba(255, 118, 42, 0.72)");
      break;
    }
    default: {
      drawRadialGlow(ctx, cx, hy - 26, 74, `${glow}44`);
      break;
    }
  }
  ctx.restore();
}

// ---------------------------------------------------------------------------
// LAYER 8: 12 WEATHER & ATMOSPHERIC PARTICLE SYSTEMS
// ---------------------------------------------------------------------------

function drawWeather(ctx, weather, w, h, t, tension, glow) {
  const count = Math.round(28 + tension * 26);
  ctx.save();
  if (weather === "lightning_bolts") {
    if (Math.sin(t * 3.7) > 0.72) {
      ctx.strokeStyle = "rgba(215, 240, 255, 0.92)";
      ctx.lineWidth = 2.6;
      const bx = w * (0.45 + Math.sin(Math.floor(t * 3)) * 0.14);
      ctx.beginPath();
      ctx.moveTo(bx, 10);
      ctx.lineTo(bx - 18, h * 0.22);
      ctx.lineTo(bx + 14, h * 0.36);
      ctx.lineTo(bx - 8, h * 0.56);
      ctx.stroke();
    }
  } else if (weather === "harmonic_waves") {
    ctx.strokeStyle = `${glow}44`;
    ctx.lineWidth = 1.2;
    for (let i = 0; i < 3; i++) {
      ctx.beginPath();
      for (let x = 0; x <= w; x += 28) {
        const y = h * (0.28 + i * 0.14) + Math.sin(x * 0.012 + t * 1.4 + i * 1.8) * 18;
        if (x === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();
    }
  }

  for (let i = 0; i < count; i++) {
    const seed = i * 97.3;
    const alpha = 0.26 + 0.54 * Math.abs(Math.sin(t * 1.7 + i * 0.7));
    if (weather === "blood_rain" || weather === "sea_spray") {
      const rx = ((seed * 3.1 + t * 48) % (w + 40)) - 20;
      const ry = ((i * 53 + t * 180) % h);
      ctx.strokeStyle = weather === "blood_rain"
        ? `rgba(235, 92, 68, ${alpha * 0.65})`
        : `rgba(190, 232, 250, ${alpha * 0.55})`;
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.moveTo(rx, ry);
      ctx.lineTo(rx - 5, ry + 14);
      ctx.stroke();
      continue;
    }
    const rising = ["forge_sparks", "ash_embers", "shadow_smoke", "unlight_wisps"].includes(weather);
    const px = (((seed + Math.sin(t * 0.9 + i) * 26 + t * (rising ? 14 : 7)) % (w + 40)) + (w + 40)) % (w + 40) - 20;
    const py = rising
      ? h - ((i * 53 + t * (28 + (i % 5) * 9)) % (h + 20))
      : ((i * 61 + t * (14 + (i % 4) * 5)) % h);
    const r = weather === "shadow_smoke" ? 2.4 + (i % 3) : 1.1 + (i % 3) * 0.7;

    if (weather === "forge_sparks" || weather === "ash_embers") {
      ctx.fillStyle = i % 3 === 0 ? `rgba(255, 102, 42, ${alpha})` : `rgba(255, 212, 102, ${alpha})`;
    } else if (weather === "unlight_wisps") {
      ctx.fillStyle = `rgba(176, 122, 245, ${alpha * 0.78})`;
    } else if (weather === "petals_nimloth") {
      ctx.fillStyle = `rgba(248, 250, 255, ${alpha * 0.85})`;
    } else if (weather === "ice_mist") {
      ctx.fillStyle = `rgba(168, 218, 255, ${alpha * 0.72})`;
    } else {
      ctx.fillStyle = i % 2 === 0 ? `rgba(246, 218, 138, ${alpha})` : `rgba(190, 220, 255, ${alpha * 0.8})`;
    }
    ctx.beginPath();
    ctx.arc(px, py, r, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.restore();
}

// ---------------------------------------------------------------------------
// MASTER 9-LAYER SCENE & CAST COMPOSITOR
// ---------------------------------------------------------------------------

export function renderEncounterScene(ctx, w, h, t, scene, telemetry, plateImg = null) {
  const pal = scene.palette || ["#090c1c", "#182040", "#3b3556", "#1a1c30", "#2d2842", "#f2cf78", "#151320"];
  const [skyTop, skyMid, skyHorizon, , , glow, ground] = pal;
  const rng = mulberry32(scene.seed || 42);

  const sauron = (telemetry?.characters || []).find((c) => c.id === "char_sauron");
  const props = sauron?.properties || {};
  const fairVal = Number(props.FairForm_Terror ?? 0.25);
  const orderVal = Number(props.Order_Chaos ?? 0.15);
  const ringVal = Number(props.Ring_Anchor ?? -0.05);
  const tension = Number(telemetry?.tension ?? 0.32);

  // Camera horizon & figure scale
  const horizonMap = {
    wide_vista: 0.62,
    cathedral_low: 0.68,
    duel_close: 0.66,
    balcony_high: 0.56,
    forge_hearth: 0.64,
    harbor_pan: 0.60,
  };
  const hy = Math.round(h * (horizonMap[scene.camera] || 0.64));
  const figScaleBase = scene.camera === "duel_close" ? 1.06 : scene.camera === "wide_vista" ? 0.86 : 0.96;

  // LAYER 1: Bespoke multi-stop sky gradient
  const sky = ctx.createLinearGradient(0, 0, 0, hy + 16);
  sky.addColorStop(0, skyTop);
  sky.addColorStop(0.55, skyMid);
  sky.addColorStop(1, skyHorizon);
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, w, h);

  // Optional subtle painterly oil-plate patina blend (preserves 100% bespoke scene legibility!)
  if (plateImg && scene.plateBlend > 0) {
    ctx.save();
    ctx.globalAlpha = Math.min(0.20, scene.plateBlend);
    ctx.drawImage(plateImg, 0, 0, w, h);
    ctx.restore();
  }

  // LAYER 2: Celestial sky formation
  drawCelestial(ctx, scene.celestial, w, h, hy, t, pal, rng);

  // LAYERS 3 & 4: Biome mountain horizon + bespoke architecture
  drawBiomeArchitecture(ctx, scene.biome, w, h, hy, t, pal, rng);

  // LAYER 5: Encounter focal landmark centerpiece
  drawLandmark(ctx, scene.landmark, w, h, hy, t, pal);

  // LAYER 6: Foreground terrace / ground plane
  if (!["almaren_lamps", "cuivienen_stars", "sammath_naur", "akallabeth_wave", "umbar_armada", "war_of_wrath", "lindon_harbor"].includes(scene.biome)) {
    const grd = ctx.createLinearGradient(0, hy, 0, h);
    grd.addColorStop(0, ground);
    grd.addColorStop(1, "#07060a");
    ctx.fillStyle = grd;
    ctx.fillRect(0, hy + 4, w, h - hy);
  }
  // Ground horizon glow line & subtle stone/water perspective texture lines
  const hGlow = ctx.createLinearGradient(0, hy - 14, 0, hy + 36);
  hGlow.addColorStop(0, "rgba(0,0,0,0)");
  hGlow.addColorStop(0.5, `${glow}30`);
  hGlow.addColorStop(1, "rgba(0,0,0,0)");
  ctx.fillStyle = hGlow;
  ctx.fillRect(0, hy - 14, w, 50);

  ctx.strokeStyle = `${glow}1c`;
  ctx.lineWidth = 1;
  for (let i = 1; i <= 4; i++) {
    const py = hy + Math.pow(i / 4, 1.65) * (h - hy);
    ctx.beginPath();
    ctx.moveTo(16, py);
    ctx.lineTo(w - 16, py);
    ctx.stroke();
  }

  // LAYER 7: Staged Bespoke Canvas Characters (Sauron + Encounter Cast!)
  // Positioned cleanly above the bottom HUD bar so nameplates never collide with HUD pills.
  const rimColor = `${glow}b8`;
  const cast = Array.isArray(scene.cast) ? scene.cast.slice(0, 2) : [];
  const floorY = Math.round(h * 0.81);
  const guise = scene.sauronGuise || "mairon";

  if (cast.length === 0 || scene.staging === "solitary") {
    drawCharacter(ctx, "char_sauron", w * 0.50, floorY, figScaleBase * 1.06, t, {
      guise, fairVal, ringVal, rimColor, rimSide: 1, showLabel: true,
    });
  } else if (cast.length === 1) {
    const sX = scene.staging === "duel" ? w * 0.30 : w * 0.33;
    const cX = scene.staging === "duel" ? w * 0.70 : w * 0.67;
    drawCharacter(ctx, "char_sauron", sX, floorY, figScaleBase, t, {
      guise, fairVal, ringVal, rimColor, rimSide: 1, facing: 1, showLabel: true,
    });
    drawCharacter(ctx, cast[0], cX, floorY, figScaleBase, t + 1.1, {
      rimColor, rimSide: -1, facing: -1, showLabel: true,
    });
  } else {
    // 3-actor dramatic composition: Sauron center-left + primary & secondary cast
    drawCharacter(ctx, cast[1], w * 0.79, floorY - 12, figScaleBase * 0.88, t + 2.3, {
      rimColor, rimSide: -1, facing: -1, showLabel: true,
    });
    drawCharacter(ctx, "char_sauron", w * 0.25, floorY, figScaleBase * 1.02, t, {
      guise, fairVal, ringVal, rimColor, rimSide: 1, facing: 1, showLabel: true,
    });
    drawCharacter(ctx, cast[0], w * 0.60, floorY + 2, figScaleBase * 0.98, t + 1.2, {
      rimColor, rimSide: -1, facing: -1, showLabel: true,
    });
  }

  // LAYER 8: Weather FX + compact top-right Aulëan/Ring harmonic astrolabe
  drawWeather(ctx, scene.weather, w, h, t, tension, glow);

  const ax = w * 0.915;
  const ay = h * 0.215;
  const aR = Math.min(w, h) * 0.105;
  ctx.save();
  ctx.translate(ax, ay);
  ctx.strokeStyle = `${glow}77`;
  ctx.lineWidth = 1.4;
  ctx.beginPath();
  ctx.arc(0, 0, aR, 0, Math.PI * 2);
  ctx.stroke();
  ctx.rotate(t * (0.16 + orderVal * 0.18));
  ctx.strokeStyle = fairVal >= 0 ? "rgba(180, 214, 248, 0.55)" : "rgba(240, 100, 56, 0.62)";
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.arc(0, 0, aR * 0.72, 0, Math.PI * 2);
  ctx.stroke();
  for (let i = 0; i < 8; i++) {
    const a = (i * Math.PI) / 4;
    ctx.beginPath();
    ctx.moveTo(Math.cos(a) * aR * 0.45, Math.sin(a) * aR * 0.45);
    ctx.lineTo(Math.cos(a) * aR * 0.95, Math.sin(a) * aR * 0.95);
    ctx.stroke();
  }
  ctx.restore();

  // LAYER 9: Cinematic edge vignette + gilded illuminated double frame
  const vig = ctx.createRadialGradient(w * 0.5, h * 0.48, h * 0.25, w * 0.5, h * 0.5, w * 0.72);
  vig.addColorStop(0, "rgba(0,0,0,0)");
  vig.addColorStop(1, "rgba(6, 4, 9, 0.54)");
  ctx.fillStyle = vig;
  ctx.fillRect(0, 0, w, h);

  ctx.strokeStyle = "rgba(224, 173, 79, 0.58)";
  ctx.lineWidth = 1.5;
  ctx.strokeRect(10, 10, w - 20, h - 20);
  ctx.strokeStyle = `${glow}44`;
  ctx.lineWidth = 1;
  ctx.strokeRect(15, 15, w - 30, h - 30);
}
