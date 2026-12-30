/**
 * Bespoke Multi-Layered HTML5 Canvas Character Design Suite for The Golden Path: Dune Quartet.
 *
 * 16 distinct animated graphic-novel character illustrations (zero external image dependencies):
 *   Protagonist Evolutions (5):
 *     - paul_caladan      : Young Paul Atreides in black-and-emerald Caladan ducal tunic
 *     - paul_fremen       : Muad'Dib in desert Fremen stillsuit, hood, catchtube & crysknife
 *     - paul_emperor      : Emperor Paul-Muad'Dib in imperial gold-and-obsidian mantle
 *     - paul_blind        : Blind Muad'Dib / The Preacher with scarred sockets & desert burnoose
 *     - leto_sandtrout    : Young Leto II in iridescent living sandtrout armor
 *     - leto_god_emperor  : Seven-Meter Pre-Worm God Emperor Leto II upon his Ixian Royal Cart
 *   Iconic Cast (11):
 *     - char_jessica      : Lady Jessica / Reverend Mother in Bene Gesserit aba & bronze gorget
 *     - char_chani        : Chani, Fremen Sayyadina with braided water-rings & stillsuit
 *     - char_stilgar      : Naib Stilgar with grizzled beard, hawk hood & maker hooks
 *     - char_harkonnen    : Baron / Feyd Harkonnen in obsidian-crimson suspensor mantle
 *     - char_irulan       : Princess Irulan Corrino in golden-lion chainmail tiara & ivory silk
 *     - char_alia         : St. Alia of the Knife in crimson Regent vestments (+ Baron phantom!)
 *     - char_duncan       : Duncan Idaho / Hayt Ghola (Book II Tleilaxu silver eyes + Ginaz blades)
 *     - char_guild_tleilax: Guild Navigator Edric / Scytale in amber spice-gas respirator helm
 *     - char_moneo        : Majordomo Moneo Atreides in Citadel slate-and-gold livery & slate
 *     - char_siona        : Siona Atreides in rebel cloak with teal prescient blind-spot eclipse
 *     - char_hwi          : Hwi Noree in radiant ivory-and-amber Ixian silk gown
 */

export const CHARACTER_CATALOG = [
  { key: "paul_caladan", name: "Paul Atreides (Caladan)", era: "Book I · Act I", faction: "House Atreides", accent: "#3fa370" },
  { key: "paul_fremen", name: "Paul Muad'Dib (Fremen)", era: "Book I · Deep Erg", faction: "Sietch Tabr", accent: "#5cc9f5" },
  { key: "paul_emperor", name: "Emperor Muad'Dib", era: "Book II · Arrakeen", faction: "Atreides Imperium", accent: "#e8b35a" },
  { key: "paul_blind", name: "Blind Muad'Dib / Preacher", era: "Books II–III", faction: "Deep Bled", accent: "#d97a45" },
  { key: "leto_sandtrout", name: "Leto II (Living Skin)", era: "Book III · Jacurutu", faction: "Secher Nbiw", accent: "#72d6a6" },
  { key: "leto_god_emperor", name: "God Emperor Leto II", era: "Book IV · 13,724 AG", faction: "The Sareer", accent: "#e3c068" },
  { key: "char_jessica", name: "Lady Jessica", era: "Books I–III", faction: "Bene Gesserit", accent: "#b388eb" },
  { key: "char_chani", name: "Chani", era: "Books I–II", faction: "Sayyadina", accent: "#58c4f6" },
  { key: "char_stilgar", name: "Naib Stilgar", era: "Books I–III", faction: "Sietch Tabr", accent: "#d69c52" },
  { key: "char_harkonnen", name: "House Harkonnen", era: "Books I–III", faction: "Giedi Prime", accent: "#d94b3b" },
  { key: "char_irulan", name: "Princess Irulan", era: "Books I–III", faction: "House Corrino", accent: "#f2cf78" },
  { key: "char_alia", name: "St. Alia of the Knife", era: "Books I–III", faction: "Imperial Regency", accent: "#c84650" },
  { key: "char_duncan", name: "Duncan Idaho / Hayt", era: "Books I–IV", faction: "Ginaz Swordmaster", accent: "#78c2d4" },
  { key: "char_guild_tleilax", name: "Guild / Bene Tleilax", era: "Books I–IV", faction: "Spacing Guild & Ix", accent: "#f29438" },
  { key: "char_moneo", name: "Majordomo Moneo", era: "Book IV", faction: "Citadel Steward", accent: "#9fb3c4" },
  { key: "char_siona", name: "Siona Atreides", era: "Book IV", faction: "No-Gene Rebel", accent: "#52e0c8" },
  { key: "char_hwi", name: "Hwi Noree", era: "Book IV", faction: "Ixian Ambassador", accent: "#f6d892" },
];

const CHAR_SHORT_NAME = Object.fromEntries(CHARACTER_CATALOG.map((c) => [c.key, c.name]));

function clamp(v, lo, hi) {
  return Math.max(lo, Math.min(hi, v));
}

function drawPowerAura(ctx, powerKey, t, intensity = 0.7) {
  if (!powerKey || intensity <= 0.05) return;
  ctx.save();
  if (powerKey === "Power_Voice") {
    for (let i = 0; i < 4; i++) {
      const ph = ((t * 0.65 + i * 0.25) % 1);
      const r = 24 + ph * 68;
      ctx.strokeStyle = `rgba(116, 214, 255, ${(1 - ph) * 0.42 * intensity})`;
      ctx.lineWidth = 2.0 * (1 - ph * 0.5);
      ctx.beginPath();
      ctx.arc(8, -118, r, -0.85, 0.85);
      ctx.stroke();
    }
  } else if (powerKey === "Power_Weirding") {
    for (let k = 1; k <= 2; k++) {
      const dx = -k * (10 + Math.sin(t * 4.5) * 3);
      ctx.strokeStyle = `rgba(130, 224, 255, ${(0.28 / k) * intensity})`;
      ctx.lineWidth = 2.2;
      ctx.beginPath();
      ctx.moveTo(dx - 24, -18);
      ctx.quadraticCurveTo(dx - 34, -85, dx, -148);
      ctx.quadraticCurveTo(dx + 34, -85, dx + 24, -18);
      ctx.stroke();
    }
  } else if (powerKey === "Power_Mentat") {
    ctx.save();
    ctx.translate(0, -124);
    ctx.rotate(t * 0.55);
    ctx.strokeStyle = `rgba(235, 92, 118, ${0.42 * intensity})`;
    ctx.lineWidth = 1.2;
    ctx.setLineDash([5, 5]);
    ctx.beginPath();
    ctx.arc(0, 0, 44, 0, Math.PI * 2);
    ctx.stroke();
    ctx.setLineDash([]);
    for (let i = 0; i < 6; i++) {
      const a = (i * Math.PI) / 3;
      ctx.beginPath();
      ctx.moveTo(Math.cos(a) * 38, Math.sin(a) * 38);
      ctx.lineTo(Math.cos(a) * 50, Math.sin(a) * 50);
      ctx.stroke();
    }
    ctx.restore();
  } else if (powerKey === "Power_Prescience") {
    ctx.save();
    ctx.translate(0, -125);
    for (let i = 0; i < 7; i++) {
      const ang = -Math.PI * 0.85 + (i / 6) * Math.PI * 0.7 + Math.sin(t * 0.9 + i) * 0.04;
      const len = 54 + (i % 3) * 18;
      const grad = ctx.createLinearGradient(0, 0, Math.cos(ang) * len, Math.sin(ang) * len);
      grad.addColorStop(0, `rgba(246, 202, 102, ${0.52 * intensity})`);
      grad.addColorStop(1, "rgba(246, 202, 102, 0)");
      ctx.strokeStyle = grad;
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.quadraticCurveTo(Math.cos(ang + 0.14) * len * 0.55, Math.sin(ang + 0.14) * len * 0.55, Math.cos(ang) * len, Math.sin(ang) * len);
      ctx.stroke();
    }
    ctx.restore();
  } else if (powerKey === "Power_OtherMemory") {
    for (const side of [-1, 1]) {
      ctx.save();
      ctx.translate(side * (26 + Math.sin(t * 1.4 + side) * 3), -120);
      ctx.fillStyle = `rgba(176, 134, 245, ${0.22 * intensity})`;
      ctx.beginPath();
      ctx.ellipse(0, 0, 14, 19, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.beginPath();
      ctx.moveTo(-18, 48);
      ctx.quadraticCurveTo(0, 12, 18, 48);
      ctx.closePath();
      ctx.fill();
      ctx.restore();
    }
  } else if (powerKey === "Power_DesertWay") {
    ctx.save();
    ctx.translate(0, -78);
    ctx.strokeStyle = `rgba(232, 178, 92, ${0.38 * intensity})`;
    ctx.lineWidth = 1.6;
    for (let i = 0; i < 3; i++) {
      const yOff = -28 + i * 28;
      ctx.beginPath();
      ctx.ellipse(0, yOff, 46 - i * 4, 11, Math.sin(t * 1.8 + i) * 0.1, 0, Math.PI * 2);
      ctx.stroke();
    }
    ctx.restore();
  }
  ctx.restore();
}

function drawEyes(ctx, style, t, y = -124) {
  const blink = Math.sin(t * 0.7) > 0.985 ? 0.15 : 1.0;
  for (const ex of [-8.5, 8.5]) {
    ctx.save();
    ctx.translate(ex, y);
    if (style === "blind") {
      // Charred silver-gold burned sockets + faint ethereal prescient shimmer
      ctx.strokeStyle = "#3a251d";
      ctx.lineWidth = 2.4;
      ctx.beginPath();
      ctx.moveTo(-4.8, 0);
      ctx.quadraticCurveTo(0, -1.6, 4.8, 0);
      ctx.stroke();
      ctx.strokeStyle = "rgba(240, 196, 112, 0.55)";
      ctx.lineWidth = 1.0;
      ctx.beginPath();
      ctx.moveTo(-5.5, 1.5);
      ctx.lineTo(5.5, -1.2);
      ctx.stroke();
    } else if (style === "silver_ghola") {
      ctx.fillStyle = "#1a2028";
      ctx.beginPath();
      ctx.ellipse(0, 0, 4.8, 2.7 * blink, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#d4e6f4";
      ctx.beginPath();
      ctx.arc(0, 0, 2.4 * blink, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(0.9, -0.7, 0.9, 0, Math.PI * 2);
      ctx.fill();
    } else if (style === "ibad" || style === "ibad_bright") {
      // Blue-within-blue Eyes of Ibad
      ctx.shadowColor = style === "ibad_bright" ? "#7be2ff" : "#3db8f5";
      ctx.shadowBlur = style === "ibad_bright" ? 10 : 6;
      ctx.fillStyle = "#1b4fa8";
      ctx.beginPath();
      ctx.ellipse(0, 0, 4.9, 2.8 * blink, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = style === "ibad_bright" ? "#8be8ff" : "#52cbff";
      ctx.beginPath();
      ctx.arc(0, 0, 2.2 * blink, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#e6fbff";
      ctx.beginPath();
      ctx.arc(0.9, -0.7, 0.85, 0, Math.PI * 2);
      ctx.fill();
    } else if (style === "amber_nav") {
      ctx.shadowColor = "#ffaa44";
      ctx.shadowBlur = 10;
      ctx.fillStyle = "#f29a32";
      ctx.beginPath();
      ctx.ellipse(0, 0, 5.4, 3.2 * blink, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#fff1c2";
      ctx.beginPath();
      ctx.arc(0, 0, 1.9 * blink, 0, Math.PI * 2);
      ctx.fill();
    } else if (style === "emerald") {
      ctx.fillStyle = "#f2ece1";
      ctx.beginPath();
      ctx.ellipse(0, 0, 4.8, 2.7 * blink, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#3ba884";
      ctx.beginPath();
      ctx.arc(0, 0, 2.3 * blink, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#111618";
      ctx.beginPath();
      ctx.arc(0, 0, 1.1 * blink, 0, Math.PI * 2);
      ctx.fill();
    } else if (style === "cruel_pale") {
      ctx.fillStyle = "#d8d0c4";
      ctx.beginPath();
      ctx.ellipse(0, 0, 4.6, 2.2 * blink, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#5c7a8a";
      ctx.beginPath();
      ctx.arc(0, 0, 1.8 * blink, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#0e1012";
      ctx.beginPath();
      ctx.arc(0, 0, 0.9 * blink, 0, Math.PI * 2);
      ctx.fill();
    } else {
      // Natural warm/hazel eyes (Caladan Paul, Hwi, Moneo)
      ctx.fillStyle = "#f4ede0";
      ctx.beginPath();
      ctx.ellipse(0, 0, 4.6, 2.6 * blink, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#486b5c";
      ctx.beginPath();
      ctx.arc(0, 0, 2.1 * blink, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#101214";
      ctx.beginPath();
      ctx.arc(0, 0, 1.0 * blink, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.restore();
  }
}

function drawHumanoidBase(ctx, cfg, t, mood = 0, rimColor = "rgba(232, 184, 92, 0.45)") {
  const breathe = Math.sin(t * 2.1) * 1.6;
  const cloakSway = Math.sin(t * 1.6) * 3.0;
  ctx.save();
  ctx.translate(0, breathe);

  // Soft dramatic rim halo behind silhouette
  const rimGrad = ctx.createRadialGradient(0, -96, 12, 0, -96, 78);
  rimGrad.addColorStop(0, rimColor);
  rimGrad.addColorStop(1, "rgba(0,0,0,0)");
  ctx.fillStyle = rimGrad;
  ctx.beginPath();
  ctx.arc(0, -96, 78, 0, Math.PI * 2);
  ctx.fill();

  // Optional Baron Harkonnen Phantom Silhouette behind St. Alia when Ancestral_Self < 0
  if (cfg.baronShadow && cfg.baronShadow > 0.05) {
    ctx.save();
    ctx.globalAlpha = clamp(cfg.baronShadow, 0.12, 0.58);
    ctx.fillStyle = "#4d1219";
    ctx.beginPath();
    ctx.moveTo(-66, 6);
    ctx.quadraticCurveTo(-72, -88, -32, -138);
    ctx.quadraticCurveTo(0, -172, 34, -138);
    ctx.quadraticCurveTo(74, -88, 66, 6);
    ctx.closePath();
    ctx.fill();
    ctx.fillStyle = "#ff5c4a";
    ctx.beginPath();
    ctx.arc(-11, -138, 2.4, 0, Math.PI * 2);
    ctx.arc(11, -138, 2.4, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  // Optional Siona Prescient Blind-Spot Eclipse Halo
  if (cfg.blindSpotHalo) {
    ctx.save();
    ctx.translate(0, -118);
    ctx.fillStyle = "rgba(5, 12, 18, 0.58)";
    ctx.beginPath();
    ctx.arc(0, 0, 44, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "rgba(82, 224, 200, 0.68)";
    ctx.lineWidth = 1.8;
    ctx.setLineDash([8, 6]);
    ctx.beginPath();
    ctx.arc(0, 0, 46 + Math.sin(t * 2.2) * 1.8, 0, Math.PI * 2);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.restore();
  }

  // Optional Hwi Noree luminous serene aura
  if (cfg.goldenGraceHalo) {
    ctx.save();
    ctx.translate(0, -118);
    const hg = ctx.createRadialGradient(0, 0, 14, 0, 0, 56);
    hg.addColorStop(0, "rgba(255, 228, 152, 0.45)");
    hg.addColorStop(1, "rgba(255, 228, 152, 0)");
    ctx.fillStyle = hg;
    ctx.beginPath();
    ctx.arc(0, 0, 56, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  // Back cloak / mantle
  const shoulderW = cfg.shoulderW || 44;
  const cloakGrad = ctx.createLinearGradient(-shoulderW, -95, shoulderW, 12);
  cloakGrad.addColorStop(0, cfg.cloakDark);
  cloakGrad.addColorStop(0.55, cfg.cloakMid);
  cloakGrad.addColorStop(1, cfg.cloakLight);
  ctx.fillStyle = cloakGrad;
  ctx.beginPath();
  ctx.moveTo(-shoulderW - 10 + cloakSway * 0.6, 8);
  ctx.quadraticCurveTo(-shoulderW - 4, -54, -shoulderW * 0.82, -88);
  ctx.quadraticCurveTo(0, -104, shoulderW * 0.82, -88);
  ctx.quadraticCurveTo(shoulderW + 4, -54, shoulderW + 10 + cloakSway, 8);
  ctx.closePath();
  ctx.fill();

  // Inner tunic / stillsuit armor chest
  const tunicGrad = ctx.createLinearGradient(0, -96, 0, 8);
  tunicGrad.addColorStop(0, cfg.tunicTop);
  tunicGrad.addColorStop(1, cfg.tunicBot);
  ctx.fillStyle = tunicGrad;
  ctx.beginPath();
  ctx.moveTo(-shoulderW * 0.62, 8);
  ctx.lineTo(-shoulderW * 0.56, -86);
  ctx.quadraticCurveTo(0, -96, shoulderW * 0.56, -86);
  ctx.lineTo(shoulderW * 0.62, 8);
  ctx.closePath();
  ctx.fill();

  // Stillsuit ribbing / imperial trim / armor plates
  if (cfg.stillsuit) {
    ctx.strokeStyle = cfg.trimColor || "rgba(180, 168, 148, 0.35)";
    ctx.lineWidth = 1.4;
    for (let r = -76; r <= -16; r += 11) {
      ctx.beginPath();
      ctx.moveTo(-shoulderW * 0.44, r);
      ctx.quadraticCurveTo(0, r + 5, shoulderW * 0.44, r);
      ctx.stroke();
    }
    // Catchpocket shoulder tube
    ctx.strokeStyle = "#8a7f6d";
    ctx.lineWidth = 2.6;
    ctx.beginPath();
    ctx.moveTo(14, -104);
    ctx.quadraticCurveTo(22, -88, 18, -56);
    ctx.stroke();
  }

  // Iridescent Sandtrout Cilia Shimmer (Leto II Book III)
  if (cfg.sandtroutSkin) {
    ctx.save();
    for (let s = 0; s < 14; s++) {
      const sx = -24 + (s % 5) * 12;
      const sy = -78 + Math.floor(s / 5) * 24;
      const shimmer = 0.25 + 0.25 * Math.sin(t * 3.2 + s);
      ctx.fillStyle = `rgba(114, 224, 180, ${shimmer})`;
      ctx.beginPath();
      ctx.ellipse(sx, sy, 6, 3.2, 0.35, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.restore();
  }

  // Diagonal sash / faction emblem / collar filigree
  if (cfg.trimColor) {
    ctx.strokeStyle = cfg.trimColor;
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.moveTo(-shoulderW * 0.68, -86);
    ctx.quadraticCurveTo(0, -68, shoulderW * 0.68, -86);
    ctx.stroke();
  }

  if (cfg.emblem === "hawk") {
    // Stylized red/gold Atreides Hawk crest on chest
    ctx.save();
    ctx.translate(0, -54);
    ctx.fillStyle = cfg.emblemColor || "#d44b38";
    ctx.beginPath();
    ctx.moveTo(0, -10);
    ctx.lineTo(13, -3);
    ctx.lineTo(5, 3);
    ctx.lineTo(8, 11);
    ctx.lineTo(0, 6);
    ctx.lineTo(-8, 11);
    ctx.lineTo(-5, 3);
    ctx.lineTo(-13, -3);
    ctx.closePath();
    ctx.fill();
    ctx.restore();
  } else if (cfg.emblem === "bg_circle") {
    ctx.save();
    ctx.translate(0, -62);
    ctx.strokeStyle = "#d9a959";
    ctx.lineWidth = 1.8;
    ctx.beginPath();
    ctx.arc(0, 0, 9, 0, Math.PI * 2);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(0, -12);
    ctx.lineTo(0, 12);
    ctx.stroke();
    ctx.restore();
  } else if (cfg.emblem === "suspensor") {
    // Glowing Harkonnen suspensor belt orbs
    for (const bx of [-24, 0, 24]) {
      ctx.fillStyle = "#f08c42";
      ctx.shadowColor = "#ff5533";
      ctx.shadowBlur = 8;
      ctx.beginPath();
      ctx.arc(bx, -26, 4.2, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.shadowBlur = 0;
  } else if (cfg.emblem === "lion") {
    ctx.save();
    ctx.translate(0, -58);
    ctx.strokeStyle = "#f4cf72";
    ctx.lineWidth = 2.0;
    ctx.beginPath();
    ctx.moveTo(-10, -4);
    ctx.lineTo(0, -11);
    ctx.lineTo(10, -4);
    ctx.lineTo(6, 9);
    ctx.lineTo(-6, 9);
    ctx.closePath();
    ctx.stroke();
    ctx.restore();
  }

  // Back hood layer (if hooded)
  if (cfg.hood) {
    ctx.fillStyle = cfg.hoodColor || cfg.cloakDark;
    ctx.beginPath();
    ctx.moveTo(-31, -92);
    ctx.quadraticCurveTo(-36, -138, 0, -158);
    ctx.quadraticCurveTo(36, -138, 31, -92);
    ctx.closePath();
    ctx.fill();
    ctx.strokeStyle = cfg.trimColor || "rgba(228,178,89,0.4)";
    ctx.lineWidth = 1.6;
    ctx.stroke();
  }

  // Neck
  ctx.fillStyle = cfg.skinShadow;
  ctx.fillRect(-9, -108, 18, 22);

  // High collar or desert scarf
  if (cfg.highCollar) {
    ctx.fillStyle = cfg.cloakMid;
    ctx.beginPath();
    ctx.moveTo(-26, -86);
    ctx.lineTo(-16, -108);
    ctx.lineTo(0, -96);
    ctx.lineTo(16, -108);
    ctx.lineTo(26, -86);
    ctx.closePath();
    ctx.fill();
    ctx.strokeStyle = cfg.trimColor || "#e4b259";
    ctx.lineWidth = 1.4;
    ctx.stroke();
  }

  // Head & sculpted cheekbones
  const headW = cfg.headW || 21;
  const headH = cfg.headH || 26;
  const faceGrad = ctx.createLinearGradient(-headW, -136, headW, -104);
  faceGrad.addColorStop(0, cfg.skinShadow);
  faceGrad.addColorStop(0.55, cfg.skinBase);
  faceGrad.addColorStop(1, cfg.skinHighlight);
  ctx.fillStyle = faceGrad;
  ctx.beginPath();
  ctx.moveTo(-headW, -126);
  ctx.quadraticCurveTo(-headW, -148, 0, -149);
  ctx.quadraticCurveTo(headW, -148, headW, -126);
  ctx.quadraticCurveTo(headW * 0.88, -104, 0, -98);
  ctx.quadraticCurveTo(-headW * 0.88, -104, -headW, -126);
  ctx.closePath();
  ctx.fill();

  // Hair / Headpiece / Tiara / Guild Respirator
  if (cfg.guildHelm) {
    // Amber glass Guild Navigator / Tleilaxu respirator cowl
    const gGrad = ctx.createRadialGradient(0, -124, 4, 0, -124, 30);
    gGrad.addColorStop(0, "rgba(255, 198, 92, 0.36)");
    gGrad.addColorStop(0.7, "rgba(218, 118, 30, 0.52)");
    gGrad.addColorStop(1, "rgba(62, 34, 16, 0.88)");
    ctx.fillStyle = gGrad;
    ctx.beginPath();
    ctx.ellipse(0, -124, 28, 32, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = "#e6a44e";
    ctx.lineWidth = 2.4;
    ctx.stroke();
  } else {
    // Hair geometry
    ctx.fillStyle = cfg.hairColor || "#1f1714";
    if (cfg.hairStyle === "curly") {
      ctx.beginPath();
      ctx.arc(0, -135, 23, Math.PI * 0.92, Math.PI * 2.08);
      ctx.arc(-16, -136, 9, 0, Math.PI * 2);
      ctx.arc(16, -136, 9, 0, Math.PI * 2);
      ctx.arc(-6, -147, 10, 0, Math.PI * 2);
      ctx.arc(8, -146, 10, 0, Math.PI * 2);
      ctx.fill();
    } else if (cfg.hairStyle === "long_waves") {
      ctx.beginPath();
      ctx.moveTo(-25, -100);
      ctx.quadraticCurveTo(-28, -144, 0, -152);
      ctx.quadraticCurveTo(28, -144, 25, -100);
      ctx.lineTo(18, -124);
      ctx.quadraticCurveTo(0, -140, -18, -124);
      ctx.closePath();
      ctx.fill();
    } else if (cfg.hairStyle === "bald_baron") {
      // Shaved / sparse cruel brow
      ctx.fillStyle = "rgba(40, 26, 24, 0.25)";
      ctx.beginPath();
      ctx.arc(0, -138, 19, Math.PI, Math.PI * 2);
      ctx.fill();
    } else {
      // Swept noble/desert hair
      ctx.beginPath();
      ctx.moveTo(-22, -126);
      ctx.quadraticCurveTo(-23, -150, 0, -152);
      ctx.quadraticCurveTo(23, -150, 22, -126);
      ctx.quadraticCurveTo(10, -139, -22, -126);
      ctx.closePath();
      ctx.fill();
    }
  }

  // Beard (Stilgar)
  if (cfg.beard) {
    ctx.fillStyle = cfg.hairColor || "#221a16";
    ctx.beginPath();
    ctx.moveTo(-17, -116);
    ctx.quadraticCurveTo(-15, -94, 0, -90);
    ctx.quadraticCurveTo(15, -94, 17, -116);
    ctx.quadraticCurveTo(0, -104, -17, -116);
    ctx.closePath();
    ctx.fill();
  }

  // Eyebrows angled by mood
  const browTilt = clamp(-mood * 2.2, -2.5, 2.5);
  ctx.strokeStyle = cfg.hairColor || "#241b16";
  ctx.lineWidth = 2.0;
  ctx.beginPath();
  ctx.moveTo(-14, -131 + browTilt);
  ctx.lineTo(-4, -130 - browTilt * 0.5);
  ctx.moveTo(14, -131 + browTilt);
  ctx.lineTo(4, -130 - browTilt * 0.5);
  ctx.stroke();

  // Eyes with sculpted upper-eyelid shadow & subtle cheekbone shading
  ctx.fillStyle = "rgba(32, 18, 12, 0.14)";
  ctx.beginPath();
  ctx.ellipse(-11, -116, 6, 3.2, -0.25, 0, Math.PI * 2);
  ctx.ellipse(11, -116, 6, 3.2, 0.25, 0, Math.PI * 2);
  ctx.fill();

  drawEyes(ctx, cfg.eyeStyle || "ibad", t, -124);

  // Crisp upper-eyelid crease lines for graphic-novel depth
  if (cfg.eyeStyle !== "blind") {
    ctx.strokeStyle = "rgba(24, 15, 12, 0.65)";
    ctx.lineWidth = 1.4;
    for (const ex of [-8.5, 8.5]) {
      ctx.beginPath();
      ctx.moveTo(ex - 5.2, -125.2);
      ctx.quadraticCurveTo(ex, -127.8, ex + 5.2, -125.0);
      ctx.stroke();
    }
  }

  // Subtle nose bridge & mouth
  ctx.strokeStyle = cfg.skinShadow;
  ctx.lineWidth = 1.4;
  ctx.beginPath();
  ctx.moveTo(0, -124);
  ctx.lineTo(-1.5, -114);
  ctx.lineTo(2, -113);
  ctx.stroke();

  // Fremen nose-plug / stillsuit face mask
  if (cfg.nosePlug) {
    ctx.strokeStyle = "#7a7060";
    ctx.lineWidth = 1.8;
    ctx.beginPath();
    ctx.moveTo(-2, -113);
    ctx.quadraticCurveTo(12, -112, 16, -98);
    ctx.stroke();
  }

  ctx.strokeStyle = cfg.lipColor || "#6e3d35";
  ctx.lineWidth = 1.8;
  ctx.beginPath();
  ctx.moveTo(-6, -106);
  ctx.quadraticCurveTo(0, -106 + mood * 2.2, 6, -106);
  ctx.stroke();

  // Princess Irulan golden chainmail tiara / circlet
  if (cfg.tiara) {
    ctx.strokeStyle = "#f7d47c";
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.moveTo(-19, -139);
    ctx.lineTo(-9, -145);
    ctx.lineTo(0, -153);
    ctx.lineTo(9, -145);
    ctx.lineTo(19, -139);
    ctx.stroke();
    ctx.fillStyle = "#fff1c0";
    ctx.beginPath();
    ctx.arc(0, -153, 2.8, 0, Math.PI * 2);
    ctx.fill();
  }

  // Chani braided water-rings
  if (cfg.waterRings) {
    ctx.strokeStyle = "#e6b963";
    ctx.lineWidth = 1.6;
    for (const rx of [-21, 21]) {
      ctx.beginPath();
      ctx.arc(rx, -106, 4.2, 0, Math.PI * 2);
      ctx.stroke();
    }
  }

  // Iconic handheld accessories
  if (cfg.weapon === "crysknife") {
    ctx.save();
    ctx.translate(shoulderW * 0.72, -34);
    ctx.rotate(-0.42 + Math.sin(t * 2.2) * 0.04);
    const blade = ctx.createLinearGradient(0, 0, 0, -48);
    blade.addColorStop(0, "#d8d0bc");
    blade.addColorStop(1, "#fffcf0");
    ctx.fillStyle = blade;
    ctx.beginPath();
    ctx.moveTo(-3.2, 0);
    ctx.quadraticCurveTo(-5, -24, 1, -48);
    ctx.quadraticCurveTo(5, -22, 3.2, 0);
    ctx.closePath();
    ctx.fill();
    ctx.fillStyle = "#2b1f18";
    ctx.fillRect(-3.5, 0, 7, 13);
    ctx.restore();
  } else if (cfg.weapon === "maker_hooks") {
    ctx.save();
    ctx.translate(-shoulderW * 0.65, -72);
    ctx.strokeStyle = "#c8b698";
    ctx.lineWidth = 2.6;
    ctx.beginPath();
    ctx.moveTo(0, 52);
    ctx.lineTo(-10, -48);
    ctx.quadraticCurveTo(-22, -58, -28, -46);
    ctx.stroke();
    ctx.restore();
  } else if (cfg.weapon === "ginaz_blades") {
    for (const side of [-1, 1]) {
      ctx.save();
      ctx.translate(side * (shoulderW * 0.72), -44);
      ctx.rotate(side * 0.35);
      ctx.strokeStyle = "#cde4f2";
      ctx.lineWidth = 2.8;
      ctx.beginPath();
      ctx.moveTo(0, 18);
      ctx.lineTo(0, -42);
      ctx.stroke();
      ctx.restore();
    }
  } else if (cfg.weapon === "scroll") {
    ctx.save();
    ctx.translate(shoulderW * 0.52, -32);
    ctx.fillStyle = "#e8d7b2";
    ctx.fillRect(-10, -14, 20, 26);
    ctx.strokeStyle = "#947442";
    ctx.lineWidth = 1.5;
    ctx.strokeRect(-10, -14, 20, 26);
    ctx.restore();
  }

  ctx.restore();
}

function drawGodEmperorLeto(ctx, t, mood = 0, rimColor = "rgba(227, 192, 104, 0.45)") {
  const pulse = Math.sin(t * 1.4) * 2.2;
  ctx.save();

  // Monumental golden-teal aura
  const aura = ctx.createRadialGradient(0, -98, 22, 0, -98, 128);
  aura.addColorStop(0, rimColor);
  aura.addColorStop(1, "rgba(0,0,0,0)");
  ctx.fillStyle = aura;
  ctx.beginPath();
  ctx.arc(0, -98, 128, 0, Math.PI * 2);
  ctx.fill();

  // Armored Ixian Royal Hover-Cart base
  const cartGrad = ctx.createLinearGradient(-105, -26, 105, 14);
  cartGrad.addColorStop(0, "#23292d");
  cartGrad.addColorStop(0.5, "#3f494f");
  cartGrad.addColorStop(1, "#1b2024");
  ctx.fillStyle = cartGrad;
  ctx.beginPath();
  ctx.moveTo(-104, -14);
  ctx.lineTo(104, -14);
  ctx.lineTo(90, 10);
  ctx.lineTo(-90, 10);
  ctx.closePath();
  ctx.fill();
  ctx.strokeStyle = "#d9b462";
  ctx.lineWidth = 2.0;
  ctx.stroke();

  // Glowing Ixian suspensor repulsion glow beneath cart
  for (const gx of [-62, 0, 62]) {
    const sg = ctx.createRadialGradient(gx, 10, 2, gx, 10, 22);
    sg.addColorStop(0, "rgba(92, 224, 214, 0.72)");
    sg.addColorStop(1, "rgba(92, 224, 214, 0)");
    ctx.fillStyle = sg;
    ctx.beginPath();
    ctx.arc(gx, 10, 22, 0, Math.PI * 2);
    ctx.fill();
  }

  // Colossal curved 7-meter segmented pre-worm body
  const bodyGrad = ctx.createLinearGradient(-84, -162, 82, -12);
  bodyGrad.addColorStop(0, "#8f7a58");
  bodyGrad.addColorStop(0.35, "#c5ae82");
  bodyGrad.addColorStop(0.7, "#706249");
  bodyGrad.addColorStop(1, "#382f24");
  ctx.fillStyle = bodyGrad;
  ctx.beginPath();
  ctx.moveTo(-92, -14);
  ctx.quadraticCurveTo(-86, -68, -46, -110);
  ctx.quadraticCurveTo(-36, -164 + pulse, 14, -168 + pulse);
  ctx.quadraticCurveTo(64, -162 + pulse, 58, -104 + pulse);
  ctx.quadraticCurveTo(56, -54, 76, -14);
  ctx.closePath();
  ctx.fill();

  // Ribbed chitin segments + iridescent sandtrout sheen
  ctx.strokeStyle = "rgba(42, 32, 22, 0.58)";
  ctx.lineWidth = 2.2;
  for (let i = 0; i < 8; i++) {
    const ySeg = -26 - i * 15;
    const xL = -82 + i * 7;
    const xR = 66 - i * 2;
    ctx.beginPath();
    ctx.moveTo(xL, ySeg);
    ctx.quadraticCurveTo((xL + xR) * 0.5, ySeg - 10, xR, ySeg);
    ctx.stroke();
  }

  // Deep organic cowl framing Leto II's ancient human face
  ctx.save();
  ctx.translate(16, -122 + pulse);
  ctx.fillStyle = "#4b3e2c";
  ctx.beginPath();
  ctx.ellipse(0, 0, 32, 38, 0, 0, Math.PI * 2);
  ctx.fill();
  ctx.strokeStyle = "#d9ba74";
  ctx.lineWidth = 2.2;
  ctx.stroke();

  // Human face nested within the worm cowl
  const faceG = ctx.createLinearGradient(-18, -22, 18, 22);
  faceG.addColorStop(0, "#b89b78");
  faceG.addColorStop(0.55, "#e2c8a4");
  faceG.addColorStop(1, "#a28460");
  ctx.fillStyle = faceG;
  ctx.beginPath();
  ctx.ellipse(0, 2, 18, 23, 0, 0, Math.PI * 2);
  ctx.fill();

  // Ancient luminous Eyes of Ibad
  drawEyes(ctx, "ibad_bright", t, -3);

  // Serene tragic mouth
  ctx.strokeStyle = "#6e4e3d";
  ctx.lineWidth = 1.6;
  ctx.beginPath();
  ctx.moveTo(-6, 12);
  ctx.quadraticCurveTo(0, 12 + mood * 2.0, 6, 12);
  ctx.stroke();

  // Delicate vestigial human hands folded below the cowl
  ctx.fillStyle = "#c9ae8a";
  ctx.beginPath();
  ctx.ellipse(-12, 40, 6, 4, 0.3, 0, Math.PI * 2);
  ctx.ellipse(12, 40, 6, 4, -0.3, 0, Math.PI * 2);
  ctx.fill();

  ctx.restore();
  ctx.restore();
}

function getCharacterStyle(charKey, opts = {}) {
  const book = Number(opts.book || 1);
  const ancestralSelf = Number(opts.ancestralSelf ?? 0.2);

  switch (charKey) {
    case "paul_caladan":
      return {
        cloakDark: "#101b16", cloakMid: "#1b3629", cloakLight: "#2e5742",
        tunicTop: "#141c1a", tunicBot: "#0c1110", trimColor: "#d9a959",
        emblem: "hawk", emblemColor: "#d94938", highCollar: true,
        skinShadow: "#ad896c", skinBase: "#d8b493", skinHighlight: "#ebd0b3",
        hairColor: "#1a1412", hairStyle: "curly", eyeStyle: "natural",
        shoulderW: 40,
      };
    case "paul_fremen":
      return {
        cloakDark: "#241d17", cloakMid: "#47392b", cloakLight: "#6b543d",
        tunicTop: "#332e2a", tunicBot: "#1f1c1a", trimColor: "#c29c63",
        stillsuit: true, hood: true, nosePlug: true, weapon: "crysknife",
        skinShadow: "#a17958", skinBase: "#c99e77", skinHighlight: "#dfb993",
        hairColor: "#1b1412", hairStyle: "curly", eyeStyle: "ibad_bright",
        shoulderW: 43,
      };
    case "paul_emperor":
      return {
        cloakDark: "#1f1210", cloakMid: "#4d281b", cloakLight: "#7c4727",
        tunicTop: "#201a16", tunicBot: "#120e0c", trimColor: "#f0c264",
        emblem: "hawk", emblemColor: "#f0c264", highCollar: true, stillsuit: true,
        skinShadow: "#a67e5c", skinBase: "#cca17a", skinHighlight: "#e2bc96",
        hairColor: "#1e1714", hairStyle: "curly", eyeStyle: "ibad_bright",
        shoulderW: 46,
      };
    case "paul_blind":
      return {
        cloakDark: "#2a1e16", cloakMid: "#5a422e", cloakLight: "#8a6a4a",
        tunicTop: "#362b21", tunicBot: "#201812", trimColor: "#c79a56",
        hood: true, stillsuit: true,
        skinShadow: "#967052", skinBase: "#bd9470", skinHighlight: "#d4ae8a",
        hairColor: "#382f2a", hairStyle: "swept", eyeStyle: "blind",
        shoulderW: 44,
      };
    case "leto_sandtrout":
      return {
        cloakDark: "#1d2d28", cloakMid: "#39594b", cloakLight: "#65967e",
        tunicTop: "#446354", tunicBot: "#243830", trimColor: "#8be0ba",
        stillsuit: true, sandtroutSkin: true, hood: true,
        skinShadow: "#9c876e", skinBase: "#ccb696", skinHighlight: "#e6d4b6",
        hairColor: "#2c221a", hairStyle: "curly", eyeStyle: "ibad_bright",
        shoulderW: 42,
      };
    case "char_jessica":
      return {
        cloakDark: "#120d17", cloakMid: "#291d36", cloakLight: "#463159",
        tunicTop: "#1c1624", tunicBot: "#110d17", trimColor: "#d9a959",
        hood: true, hoodColor: "#181020", emblem: "bg_circle", highCollar: true,
        skinShadow: "#b58d72", skinBase: "#dfb99c", skinHighlight: "#f2d6be",
        hairColor: "#753826", hairStyle: "long_waves", eyeStyle: "ibad",
        lipColor: "#8c443c", shoulderW: 38, headW: 19,
      };
    case "char_chani":
      return {
        cloakDark: "#382418", cloakMid: "#6b4429", cloakLight: "#96633d",
        tunicTop: "#38302a", tunicBot: "#221d19", trimColor: "#d9a458",
        stillsuit: true, hood: true, hoodColor: "#573620", nosePlug: true,
        waterRings: true, weapon: "crysknife",
        skinShadow: "#9e7252", skinBase: "#c79772", skinHighlight: "#deb490",
        hairColor: "#402116", hairStyle: "long_waves", eyeStyle: "ibad_bright",
        lipColor: "#82453a", shoulderW: 37, headW: 19,
      };
    case "char_stilgar":
      return {
        cloakDark: "#211b16", cloakMid: "#44372c", cloakLight: "#665240",
        tunicTop: "#2e2a26", tunicBot: "#1c1917", trimColor: "#b89668",
        stillsuit: true, hood: true, hoodColor: "#2e261f", beard: true,
        nosePlug: true, weapon: "maker_hooks",
        skinShadow: "#8c6548", skinBase: "#b58764", skinHighlight: "#cca07c",
        hairColor: "#2a231e", hairStyle: "swept", eyeStyle: "ibad",
        shoulderW: 48, headW: 22,
      };
    case "char_harkonnen":
      return {
        cloakDark: "#14090b", cloakMid: "#361117", cloakLight: "#611c24",
        tunicTop: "#1f1215", tunicBot: "#0e080a", trimColor: "#d95b3b",
        highCollar: true, emblem: "suspensor",
        skinShadow: "#a89d96", skinBase: "#d4cbc4", skinHighlight: "#ebe4de",
        hairColor: "#592219", hairStyle: "bald_baron", eyeStyle: "cruel_pale",
        shoulderW: 54, headW: 24,
      };
    case "char_irulan":
      return {
        cloakDark: "#382c1a", cloakMid: "#7a6139", cloakLight: "#b8985c",
        tunicTop: "#e6d8bc", tunicBot: "#bfa982", trimColor: "#f7d47c",
        emblem: "lion", highCollar: true, tiara: true, weapon: "scroll",
        skinShadow: "#bda084", skinBase: "#e8ceb2", skinHighlight: "#f7e5cf",
        hairColor: "#d4b068", hairStyle: "long_waves", eyeStyle: "emerald",
        lipColor: "#9c4d4a", shoulderW: 38, headW: 19,
      };
    case "char_alia":
      return {
        cloakDark: "#2e0c12", cloakMid: "#6b1b26", cloakLight: "#9e2c3a",
        tunicTop: "#36141a", tunicBot: "#1c0a0e", trimColor: "#f0c264",
        hood: true, hoodColor: "#4a121a", weapon: "crysknife",
        baronShadow: ancestralSelf < 0.08 ? clamp(0.18 + (-ancestralSelf) * 0.65, 0.16, 0.58) : 0,
        skinShadow: "#b38e74", skinBase: "#dbb89c", skinHighlight: "#f0d3ba",
        hairColor: "#5c2c1d", hairStyle: "long_waves", eyeStyle: "ibad_bright",
        lipColor: "#94353c", shoulderW: 37, headW: 19,
      };
    case "char_duncan":
      return {
        cloakDark: "#121f24", cloakMid: "#223b42", cloakLight: "#365c66",
        tunicTop: "#1c2629", tunicBot: "#101618", trimColor: "#8ac7d6",
        highCollar: true, weapon: "ginaz_blades",
        skinShadow: "#9c785c", skinBase: "#c79e7e", skinHighlight: "#deb99b",
        hairColor: "#1a1716", hairStyle: "curly",
        eyeStyle: book === 2 ? "silver_ghola" : "natural",
        shoulderW: 46, headW: 21,
      };
    case "char_guild_tleilax":
      return {
        cloakDark: "#1f140d", cloakMid: "#4a2c16", cloakLight: "#855122",
        tunicTop: "#2b1d12", tunicBot: "#17100a", trimColor: "#f29d38",
        highCollar: true, guildHelm: true,
        skinShadow: "#9e8b76", skinBase: "#c2ae97", skinHighlight: "#dbd0be",
        hairColor: "#403830", eyeStyle: "amber_nav",
        shoulderW: 44, headW: 22,
      };
    case "char_moneo":
      return {
        cloakDark: "#1a2026", cloakMid: "#34404a", cloakLight: "#536473",
        tunicTop: "#283138", tunicBot: "#181e24", trimColor: "#d9b462",
        highCollar: true, emblem: "hawk", emblemColor: "#d9b462", weapon: "scroll",
        skinShadow: "#9c826b", skinBase: "#c7ab90", skinHighlight: "#dec5ab",
        hairColor: "#b8bec4", hairStyle: "swept", eyeStyle: "natural",
        shoulderW: 43, headW: 20,
      };
    case "char_siona":
      return {
        cloakDark: "#0e1d1c", cloakMid: "#1e3d3a", cloakLight: "#33615b",
        tunicTop: "#1a2928", tunicBot: "#0f1817", trimColor: "#52e0c8",
        hood: true, hoodColor: "#142927", blindSpotHalo: true, weapon: "crysknife",
        skinShadow: "#a17d62", skinBase: "#cca485", skinHighlight: "#e3c0a3",
        hairColor: "#1f1815", hairStyle: "curly", eyeStyle: "emerald",
        shoulderW: 38, headW: 19,
      };
    case "char_hwi":
      return {
        cloakDark: "#5e4624", cloakMid: "#a68246", cloakLight: "#dec078",
        tunicTop: "#f5ebd6", tunicBot: "#d4c098", trimColor: "#fae098",
        goldenGraceHalo: true, highCollar: true,
        skinShadow: "#b58d72", skinBase: "#e0ba9e", skinHighlight: "#f5d8c0",
        hairColor: "#301e16", hairStyle: "long_waves", eyeStyle: "natural",
        lipColor: "#a65952", shoulderW: 36, headW: 18.5,
      };
    default:
      return {
        cloakDark: "#241d17", cloakMid: "#47392b", cloakLight: "#6b543d",
        tunicTop: "#332e2a", tunicBot: "#1f1c1a", trimColor: "#c29c63",
        stillsuit: true, hood: true,
        skinShadow: "#a17958", skinBase: "#c99e77", skinHighlight: "#dfb993",
        hairColor: "#1b1412", hairStyle: "swept", eyeStyle: "ibad",
        shoulderW: 42,
      };
  }
}

/**
 * Draw any bespoke Dune Quartet character at ground anchor (x, y).
 * Anchor (0, 0) is the lower bust/waist baseline; full height spans roughly [-168, +10].
 */
export function drawDuneCharacter(ctx, charKey, x, y, scale, timeSec, opts = {}) {
  ctx.save();
  ctx.translate(x, y);
  const facing = opts.facing === -1 ? -1 : 1;
  ctx.scale(scale * facing, scale);
  if (opts.alpha !== undefined) ctx.globalAlpha = opts.alpha;

  if (opts.powerKey) {
    drawPowerAura(ctx, opts.powerKey, timeSec, opts.powerIntensity ?? 0.72);
  }

  if (charKey === "leto_god_emperor") {
    drawGodEmperorLeto(ctx, timeSec, opts.mood ?? 0, opts.rimColor);
  } else {
    const style = getCharacterStyle(charKey, opts);
    drawHumanoidBase(ctx, style, timeSec, opts.mood ?? 0, opts.rimColor);
  }

  ctx.restore();

  // Optional crisp nameplate underneath when requested
  if (opts.showNameplate) {
    const label = opts.nameLabel || CHAR_SHORT_NAME[charKey] || charKey;
    ctx.save();
    ctx.font = "600 10px ui-monospace, SFMono-Regular, Menlo, monospace";
    const tw = ctx.measureText(label).width;
    const px = x - tw / 2 - 7;
    const py = y + 4;
    ctx.fillStyle = "rgba(12, 10, 9, 0.78)";
    ctx.strokeStyle = "rgba(228, 178, 89, 0.35)";
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.roundRect(px, py, tw + 14, 17, 4);
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = "rgba(243, 234, 216, 0.9)";
    ctx.fillText(label, x - tw / 2, py + 12);
    ctx.restore();
  }
}

/**
 * Render an isolated high-detail portrait bust card for the interactive Cast Gallery.
 */
export function renderCharacterPortraitCard(canvas, charKey, timeSec = 0) {
  const ctx = canvas.getContext("2d");
  const w = canvas.width;
  const h = canvas.height;
  const entry = CHARACTER_CATALOG.find((c) => c.key === charKey) || CHARACTER_CATALOG[0];

  ctx.save();
  const bg = ctx.createRadialGradient(w * 0.5, h * 0.36, 8, w * 0.5, h * 0.5, w * 0.78);
  bg.addColorStop(0, "#292019");
  bg.addColorStop(1, "#0d0a09");
  ctx.fillStyle = bg;
  ctx.fillRect(0, 0, w, h);

  // Subtle decorative golden arch frame
  ctx.strokeStyle = "rgba(228, 178, 89, 0.25)";
  ctx.lineWidth = 1.2;
  ctx.beginPath();
  ctx.arc(w * 0.5, h * 0.42, Math.min(w, h) * 0.36, Math.PI, Math.PI * 2);
  ctx.stroke();

  const scale = charKey === "leto_god_emperor" ? h / 210 : h / 185;
  drawDuneCharacter(ctx, charKey, w * 0.5, h * 0.95, scale, timeSec, {
    book: charKey === "char_duncan" ? 2 : 4,
    ancestralSelf: charKey === "char_alia" ? -0.45 : 0.3,
    rimColor: entry.accent + "55",
    powerKey: charKey.startsWith("paul_") || charKey.startsWith("leto_") ? "Power_Prescience" : null,
    powerIntensity: 0.45,
  });
  ctx.restore();
}
