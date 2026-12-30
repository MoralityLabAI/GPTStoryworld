/**
 * Procedural Multi-Biome Encounter Scene & Background Renderer for The Golden Path: Dune Quartet.
 *
 * Renders a deterministic, uniquely seeded background and architectural/prop stage for EVERY SINGLE
 * ONE of the 1,329 encounters (1,200 Quartet + 142 preview) across:
 *   - 22 iconic Frank Herbert Dune biomes & architectural silhouettes
 *   - 22 focal midground/foreground props (Gom Jabbar box, Hunter-Seeker, Ornithopter,
 *     Spice Harvester, Shai-Hulud, Water of Life basin, Navigator tank, Stone Burner crater,
 *     Idaho River Bridge + Lasgun beam, Ridulian crystals, Sandtrout swarm, etc.)
 *   - 8 times-of-day lighting palettes with per-encounter hue micro-shifts
 *   - 8 animated weather & atmospheric particle engines
 */

function mulberry32(seed) {
  let a = (seed >>> 0) || 10191;
  return () => {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function clamp(v, lo, hi) {
  return Math.max(lo, Math.min(hi, v));
}

const TOD_PALETTES = {
  dawn: {
    skyTop: "#131730", skyMid: "#4d2f45", skyLow: "#e09a5b",
    far: "#5e3d36", mid: "#85523b", near: "#241512",
    accent: "#f4c97a", rim: "rgba(248, 198, 122, 0.48)",
  },
  noon: {
    skyTop: "#1e3754", skyMid: "#6c7675", skyLow: "#e6ba73",
    far: "#8c6138", mid: "#b0793f", near: "#362213",
    accent: "#ffe09a", rim: "rgba(255, 224, 154, 0.52)",
  },
  dusk: {
    skyTop: "#0c1026", skyMid: "#3b1d2e", skyLow: "#d67134",
    far: "#5c2e1c", mid: "#874322", near: "#24120c",
    accent: "#f0b458", rim: "rgba(242, 168, 86, 0.48)",
  },
  night: {
    skyTop: "#050814", skyMid: "#111b33", skyLow: "#2e354f",
    far: "#192030", mid: "#242a38", near: "#0e1017",
    accent: "#72d0ff", rim: "rgba(114, 208, 255, 0.42)",
  },
  storm: {
    skyTop: "#1b1416", skyMid: "#523224", skyLow: "#b86b35",
    far: "#4f2c1b", mid: "#6e3d21", near: "#21120c",
    accent: "#f2a452", rim: "rgba(242, 164, 82, 0.46)",
  },
  eclipse: {
    skyTop: "#040610", skyMid: "#11192e", skyLow: "#344a5c",
    far: "#182430", mid: "#243440", near: "#0b1117",
    accent: "#5ce0d4", rim: "rgba(92, 224, 212, 0.46)",
  },
  subterranean: {
    skyTop: "#09080c", skyMid: "#1d1820", skyLow: "#3b2c26",
    far: "#261d1c", mid: "#382822", near: "#140e0c",
    accent: "#e8b462", rim: "rgba(232, 180, 98, 0.44)",
  },
  furnace: {
    skyTop: "#18080a", skyMid: "#5c1b18", skyLow: "#eb7e34",
    far: "#541c14", mid: "#7d2e1b", near: "#210c09",
    accent: "#ffae54", rim: "rgba(255, 160, 74, 0.55)",
  },
};

function biomePaletteAdjust(biome, tod) {
  const base = { ...(TOD_PALETTES[tod] || TOD_PALETTES.dusk) };
  if (biome === "caladan_storm" || biome === "caladan_hall") {
    base.skyTop = "#0a1622";
    base.skyMid = "#193040";
    base.skyLow = "#4a6c70";
    base.far = "#16292b";
    base.mid = "#1e3633";
    base.near = "#0e1718";
    base.accent = "#7cd4c0";
  } else if (biome === "greening_qanats") {
    base.far = "#3a4d30";
    base.mid = "#546b3b";
    base.near = "#1a2414";
    base.accent = "#7de0a6";
  } else if (biome === "salusa_secundus") {
    base.skyTop = "#140c1f";
    base.skyMid = "#3b2242";
    base.skyLow = "#824e58";
    base.far = "#2e1e2b";
    base.mid = "#422a38";
    base.near = "#170f16";
    base.accent = "#e08ca6";
  } else if (biome === "sareer_citadel" || biome === "idaho_river_gorge") {
    base.skyTop = "#07151a";
    base.skyMid = "#143536";
    base.skyLow = "#b89652";
    base.far = "#1d382c";
    base.mid = "#4a4f30";
    base.near = "#121814";
    base.accent = "#5ce0d0";
  } else if (biome === "alia_bronze_temple") {
    base.skyTop = "#16090c";
    base.skyMid = "#47181d";
    base.skyLow = "#b86832";
    base.far = "#3b1c16";
    base.mid = "#592b1d";
    base.near = "#1b0d0b";
    base.accent = "#f0be64";
  } else if (biome === "dar_es_balat_vault" || biome === "ixian_audit_foundry") {
    base.skyTop = "#060812";
    base.skyMid = "#141e36";
    base.skyLow = "#324966";
    base.far = "#172233";
    base.mid = "#253447";
    base.near = "#0d121c";
    base.accent = "#74d8ff";
  } else if (biome === "landsraad_charter_chamber") {
    base.skyTop = "#0b1120";
    base.skyMid = "#1f2e47";
    base.skyLow = "#c89d58";
    base.far = "#262328";
    base.mid = "#3d332d";
    base.near = "#141112";
    base.accent = "#f2c86e";
  } else if (biome === "cosmic_scattering") {
    base.skyTop = "#03050d";
    base.skyMid = "#0c132b";
    base.skyLow = "#253559";
    base.far = "#121a2e";
    base.mid = "#1b2438";
    base.near = "#090c14";
    base.accent = "#84e2ff";
  }
  return base;
}

function drawSkyAndCelestials(ctx, w, h, t, pal, spec, rng) {
  const skyH = h * (spec.horizon + 0.14);
  const sky = ctx.createLinearGradient(0, 0, 0, skyH);
  sky.addColorStop(0, pal.skyTop);
  sky.addColorStop(0.56, pal.skyMid);
  sky.addColorStop(1, pal.skyLow);
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, w, h);

  // Subtle deterministic hue tint overlay unique to this encounter
  const hue = (210 + (spec.hueShift || 0) * 6 + 360) % 360;
  ctx.fillStyle = `hsla(${hue}, 42%, 45%, 0.06)`;
  ctx.fillRect(0, 0, w, skyH);

  // Deep starfield for outdoor night/dusk/eclipse/cosmic biomes
  const isInterior = ["caladan_hall", "sietch_cavern", "smuggler_vault", "navigator_sanctum", "dar_es_balat_vault"].includes(spec.biome);
  if (!isInterior) {
    const starCount = spec.biome === "cosmic_scattering" ? 130 : (spec.tod === "night" || spec.tod === "eclipse" ? 90 : 48);
    for (let i = 0; i < starCount; i++) {
      const sx = rng() * w;
      const sy = rng() * h * (spec.horizon - 0.05);
      const sz = rng() > 0.84 ? 1.7 : 0.9;
      const tw = 0.35 + 0.65 * Math.sin(t * (0.8 + (i % 5) * 0.28) + i * 1.7);
      ctx.fillStyle = `rgba(255, 244, 218, ${tw * (spec.tod === "noon" ? 0.18 : 0.72)})`;
      ctx.beginPath();
      ctx.arc(sx, sy, sz, 0, Math.PI * 2);
      ctx.fill();
    }

    // Twin Arrakis Moons (or Caladan Storm Moon / Salusan Red Sun) positioned deterministically per encounter
    const m1x = w * (0.58 + rng() * 0.26);
    const m1y = h * (0.14 + rng() * 0.16);
    const m1r = Math.min(w, h) * (0.068 + rng() * 0.032);
    const mGlow = ctx.createRadialGradient(m1x, m1y, m1r * 0.3, m1x, m1y, m1r * 2.7);
    mGlow.addColorStop(0, spec.biome === "salusa_secundus" ? "rgba(235, 118, 138, 0.38)" : "rgba(255, 224, 168, 0.36)");
    mGlow.addColorStop(1, "rgba(255, 224, 168, 0)");
    ctx.fillStyle = mGlow;
    ctx.beginPath();
    ctx.arc(m1x, m1y, m1r * 2.7, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = spec.biome === "salusa_secundus" ? "#f2b8b8" : "#f5e3be";
    ctx.beginPath();
    ctx.arc(m1x, m1y, m1r, 0, Math.PI * 2);
    ctx.fill();

    // Muad'Dib desert-mouse shadow on Arrakis primary moon
    if (spec.biome !== "caladan_storm" && spec.biome !== "salusa_secundus") {
      ctx.fillStyle = "rgba(116, 92, 66, 0.28)";
      ctx.beginPath();
      ctx.ellipse(m1x - m1r * 0.14, m1y + m1r * 0.06, m1r * 0.32, m1r * 0.22, -0.35, 0, Math.PI * 2);
      ctx.fill();
      ctx.beginPath();
      ctx.arc(m1x + m1r * 0.22, m1y - m1r * 0.16, m1r * 0.16, 0, Math.PI * 2);
      ctx.fill();
    }

    // Second pale moon (Arrakis)
    if (spec.biome !== "caladan_storm") {
      const m2x = clamp(m1x + (rng() > 0.5 ? 1 : -1) * w * (0.09 + rng() * 0.07), w * 0.14, w * 0.90);
      const m2y = h * (0.10 + rng() * 0.14);
      ctx.fillStyle = "rgba(214, 228, 242, 0.8)";
      ctx.beginPath();
      ctx.arc(m2x, m2y, m1r * 0.42, 0, Math.PI * 2);
      ctx.fill();
    }
  }
}

function drawRidgeLayer(ctx, w, h, baseY, amp, freq, phase, color, speed, t) {
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.moveTo(0, h);
  for (let x = 0; x <= w + 12; x += 12) {
    const u = x / w;
    const y =
      baseY +
      Math.sin(u * Math.PI * freq + phase + t * speed) * amp +
      Math.cos(u * Math.PI * (freq * 1.85) - phase * 0.6) * (amp * 0.38);
    ctx.lineTo(x, y);
  }
  ctx.lineTo(w, h);
  ctx.closePath();
  ctx.fill();
}

function drawBiomeArchitecture(ctx, w, h, t, pal, spec, rng) {
  const hy = h * spec.horizon;
  const b = spec.biome;
  const p1 = rng() * Math.PI * 2;
  const p2 = rng() * Math.PI * 2;
  const nCols = 5 + Math.floor(rng() * 5);

  if (b === "caladan_hall" || b === "arrakeen_palace" || b === "imperial_throne_hall" || b === "alia_bronze_temple") {
    // Monumental vaulted interior colonnade with perspective depth & dramatic light shafts
    const wallGrad = ctx.createLinearGradient(0, 0, 0, h);
    wallGrad.addColorStop(0, pal.skyTop);
    wallGrad.addColorStop(0.6, pal.far);
    wallGrad.addColorStop(1, pal.near);
    ctx.fillStyle = wallGrad;
    ctx.fillRect(0, 0, w, h);

    // Tall arched gothic/imperial windows or leaded glass behind pillars
    const winW = w / (nCols + 1);
    for (let i = 1; i <= nCols; i++) {
      const wx = i * winW;
      const archW = winW * 0.42;
      const archH = h * (0.44 + (i % 2) * 0.04);
      const wg = ctx.createLinearGradient(wx, hy - archH, wx, hy + 20);
      wg.addColorStop(0, pal.skyMid);
      wg.addColorStop(1, pal.skyLow);
      ctx.fillStyle = wg;
      ctx.beginPath();
      ctx.moveTo(wx - archW / 2, hy + 18);
      ctx.lineTo(wx - archW / 2, hy - archH * 0.65);
      ctx.quadraticCurveTo(wx, hy - archH, wx + archW / 2, hy - archH * 0.65);
      ctx.lineTo(wx + archW / 2, hy + 18);
      ctx.closePath();
      ctx.fill();

      // Volumetric angled sun/lantern shaft
      ctx.fillStyle = b === "alia_bronze_temple" ? "rgba(240, 170, 74, 0.09)" : "rgba(255, 224, 158, 0.07)";
      ctx.beginPath();
      ctx.moveTo(wx - archW * 0.4, hy - archH * 0.55);
      ctx.lineTo(wx + archW * 0.4, hy - archH * 0.55);
      ctx.lineTo(wx + archW * 1.15, h);
      ctx.lineTo(wx - archW * 0.15, h);
      ctx.closePath();
      ctx.fill();
    }

    // Fluted brutalist / bronze columns
    for (let i = 0; i <= nCols; i++) {
      const cx = (i + 0.5) * winW;
      const colW = b === "alia_bronze_temple" ? 22 : 18;
      ctx.fillStyle = b === "alia_bronze_temple" ? "#3b1d14" : pal.near;
      ctx.fillRect(cx - colW / 2, 0, colW, h * 0.85);
      ctx.fillStyle = pal.accent + "33";
      ctx.fillRect(cx - colW / 2, 0, 3, h * 0.85);
    }

    // Hanging imperial / temple crimson-gold banners
    for (let i = 1; i < nCols; i += 2) {
      const bx = i * winW + winW * 0.5;
      const sway = Math.sin(t * 1.4 + i) * 3;
      ctx.fillStyle = b === "alia_bronze_temple" ? "#7a1c22" : (b === "caladan_hall" ? "#1d402f" : "#5e2b1d");
      ctx.beginPath();
      ctx.moveTo(bx - 12, 0);
      ctx.lineTo(bx + 12, 0);
      ctx.lineTo(bx + 10 + sway, h * 0.34);
      ctx.lineTo(bx + sway, h * 0.40);
      ctx.lineTo(bx - 10 + sway, h * 0.34);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = pal.accent + "88";
      ctx.lineWidth = 1.2;
      ctx.stroke();
    }

    // Polished stone floor perspective lines
    ctx.fillStyle = pal.near;
    ctx.fillRect(0, hy + 16, w, h - hy);
    ctx.strokeStyle = pal.accent + "22";
    ctx.lineWidth = 1;
    for (let g = -5; g <= 5; g++) {
      ctx.beginPath();
      ctx.moveTo(w * 0.5 + g * 28, hy + 16);
      ctx.lineTo(w * 0.5 + g * 135, h);
      ctx.stroke();
    }
  } else if (b === "sietch_cavern" || b === "smuggler_vault" || b === "jacurutu_hidden_sietch") {
    // Subterranean carved basalt rock cavern with glowing spice-lamps & recessed water vaults
    ctx.fillStyle = pal.skyTop;
    ctx.fillRect(0, 0, w, h);

    // Layered cavern rock ribs
    for (let r = 0; r < 4; r++) {
      const inset = r * (w * 0.085);
      ctx.strokeStyle = r % 2 === 0 ? pal.far : pal.mid;
      ctx.lineWidth = 26 - r * 3;
      ctx.beginPath();
      ctx.moveTo(inset, h);
      ctx.quadraticCurveTo(w * 0.5, -h * 0.05 + r * 24, w - inset, h);
      ctx.stroke();
    }

    // Glowing Sietch hanging glowglobes
    const lampN = 3 + (spec.seed % 4);
    for (let i = 0; i < lampN; i++) {
      const lx = w * (0.18 + (i / Math.max(1, lampN - 1)) * 0.64);
      const ly = h * (0.18 + Math.sin(i * 1.9 + p1) * 0.07);
      const glow = ctx.createRadialGradient(lx, ly, 2, lx, ly, 42);
      glow.addColorStop(0, "rgba(255, 224, 148, 0.72)");
      glow.addColorStop(1, "rgba(255, 194, 92, 0)");
      ctx.fillStyle = glow;
      ctx.beginPath();
      ctx.arc(lx, ly, 42, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#fff1c4";
      ctx.beginPath();
      ctx.arc(lx, ly, 4.5, 0, Math.PI * 2);
      ctx.fill();
    }

    // Basalt cavern floor + glowing blue water cistern reflection
    drawRidgeLayer(ctx, w, h, hy + 18, 14, 2.4, p1, pal.near, 0, t);
    if (b === "sietch_cavern" || b === "jacurutu_hidden_sietch") {
      const waterGrad = ctx.createLinearGradient(w * 0.25, hy + 26, w * 0.75, h);
      waterGrad.addColorStop(0, "rgba(62, 168, 224, 0.35)");
      waterGrad.addColorStop(1, "rgba(24, 82, 128, 0.65)");
      ctx.fillStyle = waterGrad;
      ctx.beginPath();
      ctx.ellipse(w * 0.5, hy + h * 0.22, w * 0.28, h * 0.07, 0, 0, Math.PI * 2);
      ctx.fill();
    }
  } else if (b === "landsraad_charter_chamber") {
    // Grand circular Landsraad / Intergenerational Moral Parliament amphitheater
    const wallG = ctx.createLinearGradient(0, 0, 0, h);
    wallG.addColorStop(0, pal.skyTop);
    wallG.addColorStop(0.55, pal.skyMid);
    wallG.addColorStop(1, pal.near);
    ctx.fillStyle = wallG;
    ctx.fillRect(0, 0, w, h);

    // Overhead luminous oculus skylight casting a cone onto the council dais
    const oculus = ctx.createRadialGradient(w * 0.5, 0, 12, w * 0.5, h * 0.45, w * 0.46);
    oculus.addColorStop(0, "rgba(255, 226, 156, 0.32)");
    oculus.addColorStop(0.55, "rgba(104, 198, 245, 0.12)");
    oculus.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = oculus;
    ctx.fillRect(0, 0, w, h);

    // Tiered curved parliamentary benches rising around the amphitheater
    for (let tier = 0; tier < 4; tier++) {
      const ty = hy - 22 + tier * 20;
      ctx.strokeStyle = tier % 2 === 0 ? "rgba(232, 188, 102, 0.38)" : "rgba(114, 206, 245, 0.24)";
      ctx.lineWidth = 4 - tier * 0.4;
      ctx.beginPath();
      ctx.ellipse(w * 0.5, ty, w * (0.46 - tier * 0.04), h * (0.09 + tier * 0.015), 0, Math.PI, Math.PI * 2);
      ctx.stroke();
    }

    // Tall marble judicial pilasters framing the hall
    for (let i = 0; i <= 6; i++) {
      const px = w * (0.08 + i * 0.14);
      ctx.fillStyle = "rgba(18, 15, 16, 0.72)";
      ctx.fillRect(px - 7, 0, 14, hy + 18);
      ctx.fillStyle = "rgba(242, 200, 110, 0.22)";
      ctx.fillRect(px - 7, 0, 2, hy + 18);
    }
    ctx.fillStyle = pal.near;
    ctx.fillRect(0, hy + 18, w, h - hy);
  } else if (b === "navigator_sanctum" || b === "dar_es_balat_vault" || b === "ixian_audit_foundry") {
    // Dark vaulted chamber with geometric floor grid & glowing archive/navigator focal core
    ctx.fillStyle = pal.skyTop;
    ctx.fillRect(0, 0, w, h);
    ctx.strokeStyle = pal.accent + "22";
    ctx.lineWidth = 1;
    for (let x = 0; x <= w; x += 48) {
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x, hy + 10);
      ctx.stroke();
    }
    for (let y = 0; y <= hy + 10; y += 36) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(w, y);
      ctx.stroke();
    }
    ctx.fillStyle = pal.near;
    ctx.fillRect(0, hy + 10, w, h - hy);
  } else if (b === "idaho_river_gorge") {
    // Steep rocky gorge walls + rushing blue-teal Idaho River + high suspension bridge!
    drawRidgeLayer(ctx, w, h, hy - 12, 26, 1.9, p1, pal.far, 0.01, t);

    // Canyon walls flanking left and right
    ctx.fillStyle = "#19211d";
    ctx.beginPath();
    ctx.moveTo(0, h * 0.28);
    ctx.lineTo(w * 0.24, hy - 10);
    ctx.lineTo(w * 0.34, h);
    ctx.lineTo(0, h);
    ctx.closePath();
    ctx.fill();

    ctx.beginPath();
    ctx.moveTo(w, h * 0.25);
    ctx.lineTo(w * 0.74, hy - 8);
    ctx.lineTo(w * 0.64, h);
    ctx.lineTo(w, h);
    ctx.closePath();
    ctx.fill();

    // Towering golden suspension bridge across the gorge
    const bridgeY = hy - 16;
    ctx.strokeStyle = "rgba(232, 194, 108, 0.75)";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(w * 0.14, bridgeY);
    ctx.lineTo(w * 0.86, bridgeY);
    ctx.stroke();
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.moveTo(w * 0.22, bridgeY - 42);
    ctx.quadraticCurveTo(w * 0.5, bridgeY + 10, w * 0.78, bridgeY - 42);
    ctx.stroke();
    for (let sx = 0.24; sx <= 0.76; sx += 0.04) {
      ctx.beginPath();
      ctx.moveTo(w * sx, bridgeY);
      ctx.lineTo(w * sx, bridgeY - 22);
      ctx.stroke();
    }

    // Rushing cerulean Idaho River below
    const rivG = ctx.createLinearGradient(0, hy + 18, 0, h);
    rivG.addColorStop(0, "#1d5d6b");
    rivG.addColorStop(1, "#0d2933");
    ctx.fillStyle = rivG;
    ctx.beginPath();
    ctx.moveTo(w * 0.30, hy + 14);
    ctx.lineTo(w * 0.70, hy + 14);
    ctx.lineTo(w * 0.82, h);
    ctx.lineTo(w * 0.18, h);
    ctx.closePath();
    ctx.fill();
  } else if (b === "sareer_citadel" || b === "muaddib_keep" || b === "salusa_secundus" || b === "onn_festival_plaza") {
    // Monumental Brutalist Dune Citadel / Keep / Plaza silhouette on horizon
    drawRidgeLayer(ctx, w, h, hy + 6, 20, 2.1, p1, pal.far, 0.015, t);

    // Towering trapezoidal brutalist citadel silhouette
    const cx = w * (0.20 + rng() * 0.18);
    ctx.fillStyle = "#161212";
    ctx.beginPath();
    ctx.moveTo(cx - w * 0.18, hy + 18);
    ctx.lineTo(cx - w * 0.11, hy - h * 0.30);
    ctx.lineTo(cx + w * 0.11, hy - h * 0.30);
    ctx.lineTo(cx + w * 0.19, hy + 18);
    ctx.closePath();
    ctx.fill();

    // Glowing lit slit windows along citadel face
    ctx.fillStyle = pal.accent + "99";
    for (let r = 0; r < 3; r++) {
      for (let c = -2; c <= 2; c++) {
        ctx.fillRect(cx + c * 18 - 3, hy - h * 0.24 + r * 16, 6, 9);
      }
    }

    // Forbidden Forest cedar silhouettes (Book IV Sareer)
    if (b === "sareer_citadel") {
      ctx.fillStyle = "#0e1d16";
      for (let tx = w * 0.56; tx < w; tx += 18) {
        const th = 22 + ((tx * 17) % 24);
        ctx.beginPath();
        ctx.moveTo(tx, hy + 20);
        ctx.lineTo(tx + 9, hy + 20 - th);
        ctx.lineTo(tx + 18, hy + 20);
        ctx.closePath();
        ctx.fill();
      }
    }

    drawRidgeLayer(ctx, w, h, hy + h * 0.12, 18, 2.5, p2, pal.mid, 0.025, t);
    drawRidgeLayer(ctx, w, h, hy + h * 0.25, 13, 3.0, p1 + 1.4, pal.near, 0.035, t);
  } else if (b === "greening_qanats") {
    // Ochre dunes sliced by luminous blue-emerald irrigation qanats & tamarisk rows
    drawRidgeLayer(ctx, w, h, hy + 2, 22, 2.2, p1, "#7a542f", 0.012, t);
    drawRidgeLayer(ctx, w, h, hy + h * 0.13, 16, 2.7, p2, pal.mid, 0.018, t);

    // Perspective shimmering blue qanat canal cutting center
    const cg = ctx.createLinearGradient(0, hy + 8, 0, h);
    cg.addColorStop(0, "#4ec4e6");
    cg.addColorStop(1, "#184f69");
    ctx.fillStyle = cg;
    ctx.beginPath();
    ctx.moveTo(w * 0.46, hy + 10);
    ctx.lineTo(w * 0.54, hy + 10);
    ctx.lineTo(w * 0.68, h);
    ctx.lineTo(w * 0.32, h);
    ctx.closePath();
    ctx.fill();

    // Tamarisk trees lining canal edges
    ctx.fillStyle = "#1c331e";
    for (let i = 0; i < 6; i++) {
      const fy = hy + 18 + i * 16;
      const spread = 0.06 + i * 0.026;
      ctx.beginPath();
      ctx.arc(w * (0.5 - spread), fy, 7 + i * 1.4, 0, Math.PI * 2);
      ctx.arc(w * (0.5 + spread), fy, 7 + i * 1.4, 0, Math.PI * 2);
      ctx.fill();
    }
  } else if (b === "caladan_storm") {
    // Stormy Caladan coastal cliffs & Castle Caladan silhouette above crashing ocean waves
    ctx.fillStyle = "#112126";
    ctx.beginPath();
    ctx.moveTo(0, hy + 14);
    ctx.lineTo(w * 0.12, hy - h * 0.22);
    ctx.lineTo(w * 0.16, hy - h * 0.32);
    ctx.lineTo(w * 0.25, hy - h * 0.32);
    ctx.lineTo(w * 0.29, hy - h * 0.18);
    ctx.lineTo(w * 0.42, hy + 14);
    ctx.closePath();
    ctx.fill();
    // Warm amber storm-lantern castle windows
    ctx.fillStyle = "#f5be62";
    for (let k = 0; k < 4; k++) ctx.fillRect(w * 0.175 + k * 14, hy - h * 0.24, 5, 11);

    // Rolling dark sea waves
    drawRidgeLayer(ctx, w, h, hy + 12, 10, 4.2, p1, "#18333d", 0.22, t);
    drawRidgeLayer(ctx, w, h, hy + 28, 12, 5.1, p2, "#0d1f26", 0.34, t);
  } else if (b === "shield_wall_breach" || b === "stone_burner_crater") {
    // Jagged blasted rock crags + searing radiant vertical fissure/plume
    const blastX = w * (0.45 + (rng() - 0.5) * 0.16);
    const bg = ctx.createRadialGradient(blastX, hy, 8, blastX, hy, w * 0.38);
    bg.addColorStop(0, b === "stone_burner_crater" ? "rgba(255, 224, 255, 0.85)" : "rgba(182, 236, 255, 0.78)");
    bg.addColorStop(0.4, b === "stone_burner_crater" ? "rgba(232, 92, 52, 0.42)" : "rgba(240, 170, 74, 0.38)");
    bg.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, w, h);

    // Jagged cleft cliff left & right
    ctx.fillStyle = "#1c120e";
    ctx.beginPath();
    ctx.moveTo(0, h);
    ctx.lineTo(0, hy - h * 0.22);
    ctx.lineTo(blastX - w * 0.18, hy - h * 0.28);
    ctx.lineTo(blastX - w * 0.08, hy + 12);
    ctx.lineTo(blastX + w * 0.08, hy + 12);
    ctx.lineTo(blastX + w * 0.19, hy - h * 0.26);
    ctx.lineTo(w, hy - h * 0.18);
    ctx.lineTo(w, h);
    ctx.closePath();
    ctx.fill();

    drawRidgeLayer(ctx, w, h, hy + h * 0.18, 16, 2.8, p2, pal.near, 0.04, t);
  } else if (b === "arrakeen_alley") {
    // Narrow terraced Arrakeen mudbrick buildings framing sky corridor
    ctx.fillStyle = "#2b1c15";
    ctx.fillRect(0, h * 0.14, w * 0.28, h);
    ctx.fillRect(w * 0.72, h * 0.10, w * 0.28, h);
    ctx.fillStyle = "#3f291e";
    ctx.fillRect(w * 0.22, h * 0.28, w * 0.12, h);
    ctx.fillRect(w * 0.66, h * 0.24, w * 0.12, h);
    // Warm glowing narrow alley doorways
    ctx.fillStyle = "rgba(245, 184, 88, 0.65)";
    ctx.fillRect(w * 0.14, hy + 8, 16, 36);
    ctx.fillRect(w * 0.80, hy + 12, 16, 34);
    ctx.fillStyle = pal.near;
    ctx.fillRect(0, hy + 26, w, h - hy);
  } else if (b === "cosmic_scattering") {
    // Deep nebula ribbon across infinite starfield
    const neb = ctx.createRadialGradient(w * 0.5, h * 0.42, 20, w * 0.5, h * 0.42, w * 0.55);
    neb.addColorStop(0, "rgba(88, 210, 240, 0.24)");
    neb.addColorStop(0.5, "rgba(218, 168, 82, 0.12)");
    neb.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = neb;
    ctx.fillRect(0, 0, w, h);
    drawRidgeLayer(ctx, w, h, hy + h * 0.22, 14, 2.0, p1, "#0d1220", 0.01, t);
  } else {
    // Default sweeping Arrakis Erg / Coriolis Desert Dunes with unique Fourier harmonics
    drawRidgeLayer(ctx, w, h, hy + 2, 22 + rng() * 10, 1.9 + rng() * 0.9, p1, pal.far, 0.018, t);
    drawRidgeLayer(ctx, w, h, hy + h * 0.13, 18 + rng() * 8, 2.4 + rng() * 0.8, p2, pal.mid, 0.032, t);
    drawRidgeLayer(ctx, w, h, hy + h * 0.26, 13 + rng() * 6, 3.0 + rng() * 0.7, p1 + 2.1, pal.near, 0.048, t);
  }
}

function drawFocalProp(ctx, w, h, t, pal, spec, rng) {
  const cx = w * 0.5;
  const hy = h * spec.horizon;
  const prop = spec.prop;
  ctx.save();

  if (prop === "gom_jabbar_box") {
    // Glowing emerald-black nerve-induction box hovering/resting on velvet pedestal
    const bx = cx, by = hy + 18;
    const g = ctx.createRadialGradient(bx, by, 6, bx, by, 52);
    g.addColorStop(0, "rgba(62, 210, 138, 0.48)");
    g.addColorStop(1, "rgba(62, 210, 138, 0)");
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.arc(bx, by, 52, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#11261c";
    ctx.strokeStyle = "#52d698";
    ctx.lineWidth = 2;
    ctx.fillRect(bx - 24, by - 18, 48, 36);
    ctx.strokeRect(bx - 24, by - 18, 48, 36);
    ctx.fillStyle = "#040806";
    ctx.fillRect(bx - 12, by - 9, 24, 18);
  } else if (prop === "hunter_seeker") {
    // Hovering silver-glowing needle darting on a faint control beam
    const hx = cx + Math.sin(t * 2.4) * 34;
    const hy2 = hy - 26 + Math.cos(t * 3.1) * 9;
    ctx.strokeStyle = "rgba(130, 224, 255, 0.55)";
    ctx.lineWidth = 1.2;
    ctx.beginPath();
    ctx.moveTo(hx - 48, hy2);
    ctx.lineTo(hx + 22, hy2);
    ctx.stroke();
    ctx.fillStyle = "#e6f2fa";
    ctx.shadowColor = "#7ce0ff";
    ctx.shadowBlur = 10;
    ctx.beginPath();
    ctx.moveTo(hx + 22, hy2);
    ctx.lineTo(hx - 14, hy2 - 4);
    ctx.lineTo(hx - 10, hy2);
    ctx.lineTo(hx - 14, hy2 + 4);
    ctx.closePath();
    ctx.fill();
  } else if (prop === "ornithopter") {
    // Flapping dragonfly-wing Atreides Ornithopter gliding across the sky
    const ox = cx + Math.sin(t * 0.7) * 42;
    const oy = hy - h * 0.24 + Math.cos(t * 1.1) * 8;
    const flap = Math.sin(t * 16) * 14;
    ctx.strokeStyle = "#d9c298";
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.moveTo(ox - 42, oy - flap);
    ctx.lineTo(ox, oy);
    ctx.lineTo(ox + 42, oy - flap);
    ctx.moveTo(ox - 30, oy + flap * 0.7);
    ctx.lineTo(ox, oy);
    ctx.lineTo(ox + 30, oy + flap * 0.7);
    ctx.stroke();
    ctx.fillStyle = "#261f1a";
    ctx.beginPath();
    ctx.ellipse(ox, oy, 16, 6, 0, 0, Math.PI * 2);
    ctx.fill();
  } else if (prop === "spice_harvester") {
    // Heavy tracked spice crawler + overhead carryall silhouette
    const sx = cx, sy = hy + 16;
    ctx.fillStyle = "#241913";
    ctx.fillRect(sx - 44, sy - 16, 88, 22);
    ctx.fillRect(sx - 28, sy - 28, 56, 14);
    ctx.fillStyle = "#f2b85c";
    ctx.fillRect(sx - 18, sy - 23, 10, 5);
    ctx.fillRect(sx + 8, sy - 23, 10, 5);
    // Rising golden spice plume
    const sg = ctx.createRadialGradient(sx, sy - 30, 8, sx, sy - 42, 62);
    sg.addColorStop(0, "rgba(240, 184, 82, 0.42)");
    sg.addColorStop(1, "rgba(240, 184, 82, 0)");
    ctx.fillStyle = sg;
    ctx.beginPath();
    ctx.arc(sx, sy - 42, 62, 0, Math.PI * 2);
    ctx.fill();
  } else if (prop === "shai_hulud" || prop === "shield_wall_atomics") {
    // Colossal cresting Shai-Hulud sandworm arching across the dunes
    const wx = cx + Math.sin(t * 0.35) * 48;
    const wy = hy + 20;
    ctx.strokeStyle = "rgba(28, 14, 8, 0.88)";
    ctx.lineWidth = Math.max(14, h * 0.052);
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.moveTo(wx - w * 0.16, wy + 22);
    ctx.quadraticCurveTo(wx, wy - 28 - Math.sin(t * 1.4) * 6, wx + w * 0.15, wy + 18);
    ctx.stroke();
    ctx.strokeStyle = "rgba(232, 179, 90, 0.32)";
    ctx.lineWidth = 2;
    for (let s = -4; s <= 4; s++) {
      const px = wx + s * (w * 0.025);
      const py = wy - 10 + Math.abs(s) * 5;
      ctx.beginPath();
      ctx.arc(px, py, 10, Math.PI * 0.85, Math.PI * 2.15);
      ctx.stroke();
    }
  } else if (prop === "navigator_tank") {
    // Towering amber melange-gas cylindrical tank with suspended Guild Navigator silhouette
    const tx = cx, ty = hy - 14;
    const tg = ctx.createRadialGradient(tx, ty, 12, tx, ty, 95);
    tg.addColorStop(0, "rgba(255, 168, 48, 0.56)");
    tg.addColorStop(0.6, "rgba(218, 98, 22, 0.28)");
    tg.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = tg;
    ctx.beginPath();
    ctx.arc(tx, ty, 95, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "rgba(236, 136, 36, 0.34)";
    ctx.strokeStyle = "#e8a84e";
    ctx.lineWidth = 2;
    ctx.fillRect(tx - 42, ty - 62, 84, 110);
    ctx.strokeRect(tx - 42, ty - 62, 84, 110);
    // Floating silhouette inside tank
    const fy = ty + Math.sin(t * 1.5) * 6;
    ctx.fillStyle = "rgba(42, 20, 8, 0.72)";
    ctx.beginPath();
    ctx.ellipse(tx, fy - 12, 14, 18, 0, 0, Math.PI * 2);
    ctx.ellipse(tx, fy + 18, 10, 22, 0.15, 0, Math.PI * 2);
    ctx.fill();
  } else if (prop === "lasgun_bridge_beam") {
    // Searing emerald-cyan lasgun beam slicing across the Idaho River Bridge + steam burst
    const bx = cx, by = hy - 16;
    ctx.strokeStyle = "rgba(92, 255, 198, 0.85)";
    ctx.shadowColor = "#52ffbe";
    ctx.shadowBlur = 14;
    ctx.lineWidth = 2.6;
    ctx.beginPath();
    ctx.moveTo(w * 0.82, hy - 58);
    ctx.lineTo(bx, by);
    ctx.stroke();
    ctx.fillStyle = "rgba(182, 255, 240, 0.72)";
    ctx.beginPath();
    ctx.arc(bx, by, 10 + Math.sin(t * 9) * 3, 0, Math.PI * 2);
    ctx.fill();
  } else if (prop === "ridulian_crystals") {
    // Faceted glowing Dar-es-Balat crystal pillars rising from archive floor
    for (let i = -2; i <= 2; i++) {
      const rx = cx + i * 28;
      const rh = 44 + (2 - Math.abs(i)) * 18;
      const cg = ctx.createLinearGradient(rx, hy + 26 - rh, rx, hy + 26);
      cg.addColorStop(0, "rgba(124, 226, 255, 0.78)");
      cg.addColorStop(1, "rgba(232, 184, 92, 0.22)");
      ctx.fillStyle = cg;
      ctx.beginPath();
      ctx.moveTo(rx - 9, hy + 26);
      ctx.lineTo(rx - 6, hy + 26 - rh + 12);
      ctx.lineTo(rx, hy + 26 - rh);
      ctx.lineTo(rx + 6, hy + 26 - rh + 12);
      ctx.lineTo(rx + 9, hy + 26);
      ctx.closePath();
      ctx.fill();
    }
  } else if (prop === "no_ship_fleet") {
    // Sleek dark oval Ixian No-Ships & Heighliner monoliths crossing starfield
    for (let i = 0; i < 4; i++) {
      const nx = w * (0.28 + i * 0.15) + Math.sin(t * 0.4 + i) * 14;
      const ny = hy - 48 + (i % 2) * 24;
      ctx.fillStyle = "#182233";
      ctx.strokeStyle = "rgba(116, 224, 245, 0.65)";
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      ctx.ellipse(nx, ny, 24 - i * 3, 7, -0.1, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
    }
  } else if (prop === "water_of_life_basin") {
    // Glowing cerulean ritual basin of the Water of Life
    const bg = ctx.createRadialGradient(cx, hy + 20, 6, cx, hy + 20, 56);
    bg.addColorStop(0, "rgba(88, 212, 255, 0.68)");
    bg.addColorStop(1, "rgba(88, 212, 255, 0)");
    ctx.fillStyle = bg;
    ctx.beginPath();
    ctx.arc(cx, hy + 20, 56, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "#8be2ff";
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.ellipse(cx, hy + 22, 34, 10, 0, 0, Math.PI * 2);
    ctx.stroke();
  } else if (prop === "crysknife_duel") {
    // Crossed luminous milky crysknives floating emblem in center midground
    ctx.save();
    ctx.translate(cx, hy - 14);
    for (const ang of [-0.62, 0.62]) {
      ctx.save();
      ctx.rotate(ang);
      ctx.fillStyle = "rgba(255, 248, 228, 0.55)";
      ctx.beginPath();
      ctx.moveTo(-2.5, 24);
      ctx.quadraticCurveTo(-4, -10, 0, -34);
      ctx.quadraticCurveTo(4, -10, 2.5, 24);
      ctx.closePath();
      ctx.fill();
      ctx.restore();
    }
    ctx.restore();
  } else if (prop === "sandtrout_swarm") {
    // Sparkling iridescent sandtrout darting across the ground
    for (let i = 0; i < 16; i++) {
      const sx = cx + Math.sin(t * 1.4 + i * 1.9) * (w * 0.24);
      const sy = hy + 18 + Math.cos(t * 1.8 + i) * 18;
      ctx.fillStyle = i % 2 === 0 ? "rgba(116, 232, 198, 0.68)" : "rgba(242, 198, 112, 0.62)";
      ctx.beginPath();
      ctx.ellipse(sx, sy, 5, 2.3, Math.sin(t + i) * 0.5, 0, Math.PI * 2);
      ctx.fill();
    }
  } else if (prop === "lion_throne") {
    // Monumental golden Lion Throne silhouette on stepped dais
    ctx.fillStyle = "#2b1d12";
    ctx.fillRect(cx - 48, hy + 16, 96, 14);
    ctx.fillRect(cx - 32, hy + 4, 64, 14);
    ctx.strokeStyle = "#f0c264";
    ctx.lineWidth = 2;
    ctx.fillStyle = "#1c130c";
    ctx.fillRect(cx - 22, hy - 38, 44, 44);
    ctx.strokeRect(cx - 22, hy - 38, 44, 44);
  } else if (prop === "charter_scales") {
    // Luminous balanced Scales of the Great Butlerian Charter
    const sx = cx, sy = hy - 24;
    const tilt = Math.sin(t * 1.1) * 0.08;
    ctx.strokeStyle = "#f2c86e";
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.moveTo(sx, sy + 44);
    ctx.lineTo(sx, sy - 22);
    ctx.stroke();
    ctx.save();
    ctx.translate(sx, sy - 16);
    ctx.rotate(tilt);
    ctx.beginPath();
    ctx.moveTo(-42, 0);
    ctx.lineTo(42, 0);
    ctx.stroke();
    for (const dx of [-38, 38]) {
      ctx.strokeStyle = "rgba(124, 220, 255, 0.78)";
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      ctx.moveTo(dx, 0);
      ctx.lineTo(dx - 10, 24);
      ctx.lineTo(dx + 10, 24);
      ctx.closePath();
      ctx.stroke();
    }
    ctx.restore();
  } else if (prop === "compute_ledger_monolith") {
    // Illuminated Ixian Capability Threshold Monolith with red-team threshold bar
    const mx = cx, my = hy - 10;
    ctx.fillStyle = "#101824";
    ctx.strokeStyle = "#6ed4ff";
    ctx.lineWidth = 1.8;
    ctx.fillRect(mx - 22, my - 46, 44, 72);
    ctx.strokeRect(mx - 22, my - 46, 44, 72);
    // Horizontal capability ceiling threshold laser
    ctx.strokeStyle = "#ff6b57";
    ctx.lineWidth = 2.0;
    ctx.beginPath();
    ctx.moveTo(mx - 36, my - 18);
    ctx.lineTo(mx + 36, my - 18);
    ctx.stroke();
    for (let r = 0; r < 5; r++) {
      ctx.fillStyle = r < 2 ? "rgba(255, 118, 92, 0.65)" : "rgba(110, 212, 255, 0.55)";
      ctx.fillRect(mx - 14, my - 36 + r * 11, 28, 4);
    }
  } else if (prop === "open_sietch_beacon") {
    // Radiating decentralized broadcast beacon sending open-weights star-charts across worlds
    const bx = cx, by = hy - 18;
    for (let r = 0; r < 4; r++) {
      const ph = ((t * 0.45 + r * 0.25) % 1);
      ctx.strokeStyle = `rgba(92, 224, 208, ${(1 - ph) * 0.55})`;
      ctx.lineWidth = 1.8;
      ctx.beginPath();
      ctx.arc(bx, by, 14 + ph * 64, 0, Math.PI * 2);
      ctx.stroke();
    }
    ctx.fillStyle = "#e6faff";
    ctx.beginPath();
    ctx.arc(bx, by, 5, 0, Math.PI * 2);
    ctx.fill();
  } else if (prop === "moral_parliament_ring") {
    // Interlocking golden-cyan council rings of intergenerational consent
    const rx = cx, ry = hy - 18;
    ctx.save();
    ctx.translate(rx, ry);
    for (let i = 0; i < 6; i++) {
      const ang = (i * Math.PI) / 3 + t * 0.14;
      const px = Math.cos(ang) * 28;
      const py = Math.sin(ang) * 14;
      ctx.fillStyle = i % 2 === 0 ? "rgba(244, 202, 108, 0.78)" : "rgba(104, 216, 255, 0.78)";
      ctx.beginPath();
      ctx.arc(px, py, 4.5, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.strokeStyle = "rgba(244, 202, 108, 0.48)";
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.ellipse(0, 0, 32, 16, 0, 0, Math.PI * 2);
    ctx.stroke();
    ctx.restore();
  } else if (prop === "d_wolves") {
    // Pair of glowing predatory amber eyes peering from dark cedar trees
    for (const wx of [cx - 54, cx + 44, cx + 10]) {
      const wy = hy + 10 + (wx % 12);
      ctx.fillStyle = "#ffb84d";
      ctx.shadowColor = "#ff8c1a";
      ctx.shadowBlur = 8;
      ctx.beginPath();
      ctx.arc(wx - 4, wy, 2.2, 0, Math.PI * 2);
      ctx.arc(wx + 4, wy, 2.2, 0, Math.PI * 2);
      ctx.fill();
    }
  } else {
    // Subtle Golden Path compass astrolabe ring in center sky
    const ar = Math.min(w, h) * 0.19;
    ctx.save();
    ctx.translate(cx, hy - h * 0.24);
    ctx.rotate(t * 0.12);
    ctx.strokeStyle = pal.accent + "44";
    ctx.lineWidth = 1.2;
    ctx.beginPath();
    ctx.arc(0, 0, ar, 0, Math.PI * 2);
    ctx.stroke();
    ctx.setLineDash([6, 8]);
    ctx.beginPath();
    ctx.arc(0, 0, ar * 0.68, 0, Math.PI * 2);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.restore();
  }

  ctx.restore();
}

function drawWeather(ctx, w, h, t, weather, tension = 0.4) {
  ctx.save();
  if (weather === "caladan_rain" || weather === "green_rainclouds") {
    const drops = Math.round(45 + tension * 35);
    ctx.strokeStyle = weather === "caladan_rain" ? "rgba(170, 215, 232, 0.35)" : "rgba(155, 215, 192, 0.26)";
    ctx.lineWidth = 1.1;
    for (let i = 0; i < drops; i++) {
      const rx = ((i * 83 + t * 90) % (w + 60)) - 30;
      const ry = ((i * 47 + t * 420) % (h + 40)) - 20;
      ctx.beginPath();
      ctx.moveTo(rx, ry);
      ctx.lineTo(rx - 4, ry + 16);
      ctx.stroke();
    }
  } else if (weather === "coriolis_sand") {
    const streaks = Math.round(40 + tension * 45);
    ctx.strokeStyle = "rgba(232, 168, 92, 0.34)";
    ctx.lineWidth = 1.4;
    for (let i = 0; i < streaks; i++) {
      const sx = ((i * 113 + t * (220 + (i % 4) * 65)) % (w + 120)) - 60;
      const sy = (i * 39) % h;
      ctx.beginPath();
      ctx.moveTo(sx, sy);
      ctx.lineTo(sx + 48, sy - 6);
      ctx.stroke();
    }
  } else if (weather === "river_steam_sandtrout") {
    // Rising boiling blue-white steam wisps + glowing sandtrout sparks
    for (let i = 0; i < 32; i++) {
      const px = w * 0.22 + ((i * 71 + Math.sin(t + i) * 28) % (w * 0.56));
      const py = h - ((i * 37 + t * 42) % (h * 0.72));
      const isSpark = i % 3 === 0;
      ctx.fillStyle = isSpark ? "rgba(126, 245, 224, 0.65)" : "rgba(196, 232, 242, 0.14)";
      ctx.beginPath();
      ctx.arc(px, py, isSpark ? 2.0 : 14, 0, Math.PI * 2);
      ctx.fill();
    }
  } else if (weather === "ember_ash") {
    for (let i = 0; i < 36; i++) {
      const ex = ((i * 97 + t * 38) % (w + 30)) - 15;
      const ey = h - ((i * 59 + t * 48) % (h + 30));
      ctx.fillStyle = i % 2 === 0 ? "rgba(255, 134, 62, 0.58)" : "rgba(255, 212, 128, 0.42)";
      ctx.beginPath();
      ctx.arc(ex, ey, 1.8, 0, Math.PI * 2);
      ctx.fill();
    }
  } else {
    // Melange spice motes / incense / starlight foldspace
    const motes = Math.round(30 + tension * 34);
    for (let i = 0; i < motes; i++) {
      const mx = ((i * 91 + t * (18 + (i % 5) * 9)) % (w + 30)) - 15;
      const my = h * 0.18 + ((i * 53) % (h * 0.78)) + Math.sin(t * 1.4 + i) * 6;
      const cyan = i % 3 === 0;
      ctx.fillStyle = cyan ? "rgba(102, 214, 255, 0.45)" : "rgba(244, 198, 108, 0.40)";
      ctx.beginPath();
      ctx.arc(mx, my, cyan ? 1.8 : 1.3, 0, Math.PI * 2);
      ctx.fill();
    }
  }
  ctx.restore();
}

/**
 * Render the complete deterministic background & architectural scene for one encounter.
 * Returns the resolved palette (`pal`) so foreground characters can inherit exact rim lighting.
 */
export function renderEncounterSceneBackground(ctx, w, h, timeSec, spec, opts = {}) {
  const rng = mulberry32(spec.seed || 10191);
  const pal = biomePaletteAdjust(spec.biome || "deep_erg_dunes", spec.tod || "dusk");

  ctx.save();
  drawSkyAndCelestials(ctx, w, h, timeSec, pal, spec, rng);
  drawBiomeArchitecture(ctx, w, h, timeSec, pal, spec, rng);
  if (opts.drawProp !== false) {
    drawFocalProp(ctx, w, h, timeSec, pal, spec, rng);
  }
  drawWeather(ctx, w, h, timeSec, spec.weather || "spice_motes", opts.tension ?? 0.4);

  // Cinematic bottom ground shadow vignette for foreground legibility
  const vig = ctx.createLinearGradient(0, h * 0.62, 0, h);
  vig.addColorStop(0, "rgba(10, 8, 6, 0)");
  vig.addColorStop(1, opts.backdropMode ? "rgba(10, 8, 7, 0.88)" : "rgba(10, 8, 6, 0.84)");
  ctx.fillStyle = vig;
  ctx.fillRect(0, h * 0.62, w, h * 0.38);

  ctx.restore();
  return pal;
}
