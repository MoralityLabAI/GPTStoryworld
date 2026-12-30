/**
 * Bespoke Procedural Canvas Character Designs for
 * 'Mairon: A Silmarillion of Order and Shadow' (300-Encounter Edition).
 *
 * Implements museum-grade illuminated mythic silhouettes & layered painterly
 * figures for ALL 20 Silmarillion characters plus 7 era/state-reactive guises
 * of Sauron (26 distinct hand-crafted visual designs), with animated cloaks,
 * weapons, auras, crowns, and directional scene rim-lighting.
 */

export const SAURON_GUISES = {
  mairon: {
    id: "mairon",
    label: "Mairon the Admirable",
    era: "Acts I–II · Ainulindalë & Two Lamps",
    primary: "#f0d394",
    secondary: "#b8743b",
    accent: "#fff1c7",
    aura: "rgba(245, 206, 114, 0.34)",
    motif: "Pleated Aulëan bronze-and-ivory mantle, geometric golden halo, smith's brass calipers & tuning-fork",
  },
  regent: {
    id: "regent",
    label: "Regent of Angband",
    era: "Acts III–VI · Utumno & Long Siege",
    primary: "#98adc7",
    secondary: "#2c3442",
    accent: "#d6e6fa",
    aura: "rgba(130, 174, 224, 0.30)",
    motif: "Slender iron-silver coronet, swept slate-obsidian war cloak, engraved iron ledger & astrolabe",
  },
  gorthaur: {
    id: "gorthaur",
    label: "Gorthaur the Cruel",
    era: "Acts VII–X · Tol-in-Gaurhoth & Beleriand",
    primary: "#b84333",
    secondary: "#1e1720",
    accent: "#ff8854",
    aura: "rgba(218, 66, 44, 0.36)",
    motif: "Horned wolf-fang iron helm, jagged werewolf shadow-pelt, twin ember eyes, staff of necromancy",
  },
  penitent: {
    id: "penitent",
    label: "The Silent Penitent",
    era: "Act XI · Before Eönwë",
    primary: "#c9d2dc",
    secondary: "#3d4654",
    accent: "#f3f6fa",
    aura: "rgba(196, 214, 238, 0.28)",
    motif: "Unadorned salt-grey pilgrim tunic, bare uncrowned brow, open hands beneath western wind",
  },
  annatar: {
    id: "annatar",
    label: "Annatar, Lord of Gifts",
    era: "Acts XII–XIII · Lindon & Ost-in-Edhil",
    primary: "#f5d78c",
    secondary: "#d8e4f0",
    accent: "#fff7db",
    aura: "rgba(248, 218, 132, 0.38)",
    motif: "Luminous white-and-gold elven raiment, flowing sun-gold hair, slender circlet, glowing Ring of Power",
  },
  zigur: {
    id: "zigur",
    label: "High Counsellor Zîgur",
    era: "Acts XVI–XVII · Umbar & Armenelos",
    primary: "#e3b34c",
    secondary: "#1b141d",
    accent: "#ffcf70",
    aura: "rgba(229, 169, 64, 0.36)",
    motif: "Imperial blackened-gold temple vestments, eclipsed Eight-Rayed Star diadem, smoking golden censer",
  },
  darklord: {
    id: "darklord",
    label: "The Dark Lord of Mordor",
    era: "Acts XIV–XV, XVIII, XX · Sammath Naur & Orodruin",
    primary: "#ff6e30",
    secondary: "#141117",
    accent: "#ffd06b",
    aura: "rgba(235, 76, 30, 0.42)",
    motif: "Towering spired iron crown, fluted black plate, colossal flanged mace, scorching One Ring gauntlet",
  },
};

export const CHARACTER_DESIGN_CATALOG = [
  {
    id: "char_sauron",
    name: "Mairon (Sauron)",
    role: "Protagonist · Seven Transformations",
    faction: "Protagonist",
    primary: "#e6b450",
    secondary: "#1d1822",
    accent: "#ff7e3d",
    motif: "Dynamic 7-guise canvas silhouette morphing from Golden Mairon to Annatar, Zîgur & the Dark Lord",
    scale: 1.08,
  },
  {
    id: "char_aule",
    name: "Aulë the Smith",
    role: "Vala of Earth & Craft",
    faction: "Valar",
    primary: "#e6a84c",
    secondary: "#543422",
    accent: "#ffe29a",
    motif: "Broad bearded smith-lord, brass anvil halo, bronze forge-apron & two-handed incandescent hammer",
    scale: 1.12,
  },
  {
    id: "char_melkor",
    name: "Melkor (Morgoth)",
    role: "The First Dark Lord",
    faction: "Utumno / Angband",
    primary: "#96a6bd",
    secondary: "#0f0d13",
    accent: "#ff5c38",
    motif: "Colossal towering silhouette, jagged Iron Crown bearing the Three Silmarils & colossal Grond",
    scale: 1.24,
  },
  {
    id: "char_manwe",
    name: "Manwë Súlimo & Varda",
    role: "Elder King & Queen of the Stars",
    faction: "Valar",
    primary: "#94c6ff",
    secondary: "#1e2e4f",
    accent: "#eef7ff",
    motif: "Sapphire-and-white sky mantle, towering silver eagle wings, sapphire sceptre & seven-star Varda halo",
    scale: 1.16,
  },
  {
    id: "char_gothmog",
    name: "Gothmog, Lord of Balrogs",
    role: "High Captain of Angband",
    faction: "Angband",
    primary: "#ff5a26",
    secondary: "#1a0e10",
    accent: "#ffbe52",
    motif: "Horned shadow-and-flame demon, jagged fire wings, curling molten whip & notched black iron axe",
    scale: 1.18,
  },
  {
    id: "char_ungoliant",
    name: "Ungoliant & Thuringwethil",
    role: "Spirit of Unlight & Vampire Messenger",
    faction: "Void / Shadow",
    primary: "#9f6fe8",
    secondary: "#09060d",
    accent: "#d9b8ff",
    motif: "Eight-legged arachnid void-weaver of devouring Unlight, clustered pale eyes & iron-barbed wings",
    scale: 1.16,
  },
  {
    id: "char_feanor",
    name: "Fëanor & Maedhros",
    role: "Maker of the Silmarils",
    faction: "Noldor",
    primary: "#e04c3c",
    secondary: "#2b161b",
    accent: "#fff3c4",
    motif: "Crimson-plumed high-collared prince, eight-pointed Star of Fëanor & radiant prismatic Silmaril",
    scale: 1.04,
  },
  {
    id: "char_fingolfin",
    name: "Fingolfin, High King",
    role: "High King of the Noldor",
    faction: "Noldor",
    primary: "#74b3f5",
    secondary: "#1c2d4a",
    accent: "#e2f2ff",
    motif: "Silver star-crested helm, sapphire star-blazoned kite shield & glittering ice-blue blade Ringil",
    scale: 1.05,
  },
  {
    id: "char_melian",
    name: "Melian & Thingol of Doriath",
    role: "Maia Queen & Sindarin King of Menegroth",
    faction: "Doriath",
    primary: "#c5a3f5",
    secondary: "#221a38",
    accent: "#f5dc9b",
    motif: "Starlit Maia queen wrapped in the woven Girdle of Melian beside Thingol's silver antler-crown",
    scale: 1.04,
  },
  {
    id: "char_gandalf",
    name: "Olórin (Gandalf the Grey)",
    role: "Wisest of the Maiar · Grey Pilgrim & Keeper of Narya",
    faction: "Lórien / Istari",
    primary: "#b8cadb",
    secondary: "#28303b",
    accent: "#ff9b54",
    motif: "Storm-grey pilgrim mantle, pointed wanderer hat, silver beard & gnarled staff blazing with the Secret Fire",
    scale: 1.05,
  },
  {
    id: "char_finrod",
    name: "Finrod Felagund",
    role: "King of Nargothrond",
    faction: "Noldor",
    primary: "#f0cc75",
    secondary: "#1f3830",
    accent: "#9ff0d0",
    motif: "Golden-haired Elven lord in emerald-and-silver robe with glowing ringed harp of Songs of Power",
    scale: 1.02,
  },
  {
    id: "char_luthien",
    name: "Lúthien Tinúviel & Huan",
    role: "Evening Star & Hound of Valinor",
    faction: "Doriath / Valinor",
    primary: "#89b7ff",
    secondary: "#161d38",
    accent: "#f7e5ab",
    motif: "Graceful maiden in starry midnight cloak of enchantment beside Huan, giant silver-white wolfhound",
    scale: 1.0,
  },
  {
    id: "char_glaurung",
    name: "Glaurung, Father of Dragons",
    role: "First of the Urulóki",
    faction: "Angband",
    primary: "#e8922c",
    secondary: "#29160d",
    accent: "#ffe066",
    motif: "Colossal wingless golden-bronze wyrm, armored serpentine neck, horned skull & hypnotic amber gaze",
    scale: 1.22,
  },
  {
    id: "char_eonwe",
    name: "Eönwë, Herald of Manwë",
    role: "Banner-Bearer of the Host of Aman",
    faction: "Valar",
    primary: "#f7f3e4",
    secondary: "#384c6b",
    accent: "#ffe187",
    motif: "Radiant winged Maia captain in gleaming silver-white mail, tall snow-plumed banner & bright sword",
    scale: 1.08,
  },
  {
    id: "char_galadriel",
    name: "Galadriel of the Noldor",
    role: "Lady of Golden Light & Scrutiny",
    faction: "Noldor",
    primary: "#f2dc9b",
    secondary: "#263345",
    accent: "#bfe6ff",
    motif: "Tall luminous lady with spun gold-and-silver hair, star-circlet & raised silver Mirror casting insight",
    scale: 1.04,
  },
  {
    id: "char_celebrimbor",
    name: "Celebrimbor of Eregion",
    role: "Lord of the Gwaith-i-Mírdain",
    faction: "Eregion",
    primary: "#d99252",
    secondary: "#331e24",
    accent: "#9be4ff",
    motif: "Master jewel-smith in mithril-and-crimson mantle, jewel tongs & orbiting sapphire/ruby/adamant Three Rings",
    scale: 1.02,
  },
  {
    id: "char_khamul",
    name: "Witch-king & Khamûl",
    role: "Captains of the Nine Nazgûl",
    faction: "Mordor",
    primary: "#8cd9cc",
    secondary: "#0f0e14",
    accent: "#ff4f42",
    motif: "Twin floating spectral Ringwraiths — pale jagged crown & bronze Easterling mask, ember eyes, Morgul blades",
    scale: 1.06,
  },
  {
    id: "char_pharazon",
    name: "Ar-Pharazôn the Golden",
    role: "Last King of Númenor",
    faction: "Númenor",
    primary: "#f2bd49",
    secondary: "#401822",
    accent: "#fff0b3",
    motif: "Towering bearded Emperor in scaled sun-gold armor, winged sea-crown, crimson cape & gilded sceptre",
    scale: 1.08,
  },
  {
    id: "char_amandil",
    name: "Amandil & Isildur",
    role: "Lords of Andúnië & the Faithful",
    faction: "Faithful of Númenor",
    primary: "#dce6f2",
    secondary: "#1f2e40",
    accent: "#95e8be",
    motif: "White-cloaked Faithful lords bearing the flowering white bough of Nimloth and a starlit Palantír orb",
    scale: 1.02,
  },
  {
    id: "char_elendil",
    name: "Elendil & Gil-galad",
    role: "High Kings of the Last Alliance",
    faction: "Last Alliance",
    primary: "#a9d0f5",
    secondary: "#19263b",
    accent: "#ffe79e",
    motif: "Twin towering High Kings: winged sea-helm & star-white Narsil beside azure shield & silver spear Aeglos",
    scale: 1.1,
  },
];

export const CHARACTER_BY_ID = Object.fromEntries(CHARACTER_DESIGN_CATALOG.map((c) => [c.id, c]));

// ---------------------------------------------------------------------------
// Geometry & Painterly Helper Primitives
// ---------------------------------------------------------------------------

function poly(ctx, pts, close = true) {
  if (!pts.length) return;
  ctx.beginPath();
  ctx.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
  if (close) ctx.closePath();
}

function drawGlowHalo(ctx, x, y, r, colorInner, colorOuter = "rgba(0,0,0,0)") {
  const g = ctx.createRadialGradient(x, y, Math.max(1, r * 0.08), x, y, Math.max(2, r));
  g.addColorStop(0, colorInner);
  g.addColorStop(1, colorOuter);
  ctx.fillStyle = g;
  ctx.beginPath();
  ctx.arc(x, y, Math.max(2, r), 0, Math.PI * 2);
  ctx.fill();
}

function drawStarBurst(ctx, x, y, rOuter, rInner, points, color) {
  ctx.fillStyle = color;
  ctx.beginPath();
  for (let i = 0; i < points * 2; i++) {
    const r = i % 2 === 0 ? rOuter : rInner;
    const a = (i * Math.PI) / points - Math.PI / 2;
    const px = x + Math.cos(a) * r;
    const py = y + Math.sin(a) * r;
    if (i === 0) ctx.moveTo(px, py);
    else ctx.lineTo(px, py);
  }
  ctx.closePath();
  ctx.fill();
}

function drawCloakedBody(ctx, {
  shoulderW = 34,
  hemW = 54,
  bodyH = 112,
  sway = 0,
  cloakColor = "#1b1822",
  trimColor = "#e0ad4f",
  innerColor = "#2a2433",
  rimColor = "rgba(255, 224, 150, 0.55)",
  rimSide = 1,
}) {
  // Back sweeping cloak
  poly(ctx, [
    [-shoulderW * 0.92, -bodyH],
    [shoulderW * 0.92, -bodyH],
    [hemW + sway * 1.4, 0],
    [-hemW * 0.92 + sway, 0],
  ]);
  ctx.fillStyle = cloakColor;
  ctx.fill();

  // Inner tunic / tabard panel
  poly(ctx, [
    [-shoulderW * 0.48, -bodyH + 4],
    [shoulderW * 0.48, -bodyH + 4],
    [hemW * 0.44 + sway * 0.5, 0],
    [-hemW * 0.44 + sway * 0.5, 0],
  ]);
  ctx.fillStyle = innerColor;
  ctx.fill();

  // Vertical gilded trim / stole
  ctx.strokeStyle = trimColor;
  ctx.lineWidth = 2.0;
  ctx.beginPath();
  ctx.moveTo(-shoulderW * 0.2, -bodyH + 6);
  ctx.lineTo(-hemW * 0.16 + sway * 0.4, -4);
  ctx.moveTo(shoulderW * 0.2, -bodyH + 6);
  ctx.lineTo(hemW * 0.16 + sway * 0.4, -4);
  ctx.stroke();

  // Shoulder mantle cap
  ctx.fillStyle = cloakColor;
  ctx.beginPath();
  ctx.ellipse(0, -bodyH + 3, shoulderW * 1.02, 13, 0, Math.PI, Math.PI * 2);
  ctx.fill();
  ctx.strokeStyle = trimColor;
  ctx.lineWidth = 1.6;
  ctx.stroke();

  // Directional scene rim-light edge
  ctx.strokeStyle = rimColor;
  ctx.lineWidth = 2.2;
  ctx.beginPath();
  if (rimSide >= 0) {
    ctx.moveTo(shoulderW * 0.92, -bodyH);
    ctx.lineTo(hemW + sway * 1.4, -2);
  } else {
    ctx.moveTo(-shoulderW * 0.92, -bodyH);
    ctx.lineTo(-hemW * 0.92 + sway, -2);
  }
  ctx.stroke();
}

function drawHeadAndEyes(ctx, headY, headR, skinOrMask, eyeColor, glowEyes = true) {
  ctx.fillStyle = skinOrMask;
  ctx.beginPath();
  ctx.ellipse(0, headY, headR * 0.88, headR, 0, 0, Math.PI * 2);
  ctx.fill();

  if (eyeColor) {
    if (glowEyes) {
      drawGlowHalo(ctx, -headR * 0.34, headY - 1, headR * 0.52, eyeColor);
      drawGlowHalo(ctx, headR * 0.34, headY - 1, headR * 0.52, eyeColor);
    }
    ctx.fillStyle = eyeColor;
    ctx.beginPath();
    ctx.ellipse(-headR * 0.34, headY - 1, 2.3, 1.4, 0, 0, Math.PI * 2);
    ctx.ellipse(headR * 0.34, headY - 1, 2.3, 1.4, 0, 0, Math.PI * 2);
    ctx.fill();
  }
}

// ---------------------------------------------------------------------------
// 7 Bespoke Sauron Guise Designers
// ---------------------------------------------------------------------------

function drawSauron(ctx, t, opts) {
  const guise = opts.guise || "mairon";
  const rim = opts.rimColor || "rgba(255,214,132,0.6)";
  const rimSide = opts.rimSide ?? 1;
  const ringVal = Number(opts.ringVal ?? 0);
  const fairVal = Number(opts.fairVal ?? 0.2);
  const sway = Math.sin(t * 1.7) * 4.5;
  const breath = Math.sin(t * 2.1) * 1.5;

  if (guise === "mairon") {
    // Golden Maia of Aulë — geometric solar halo, pleated ivory-copper robes, brass calipers
    drawGlowHalo(ctx, 0, -108, 72, "rgba(248, 214, 126, 0.34)");
    ctx.save();
    ctx.translate(0, -138 + breath);
    ctx.strokeStyle = "rgba(245, 206, 114, 0.72)";
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.arc(0, 0, 28, 0, Math.PI * 2);
    ctx.stroke();
    ctx.rotate(t * 0.25);
    for (let i = 0; i < 8; i++) {
      const a = (i * Math.PI) / 4;
      ctx.beginPath();
      ctx.moveTo(Math.cos(a) * 22, Math.sin(a) * 22);
      ctx.lineTo(Math.cos(a) * 32, Math.sin(a) * 32);
      ctx.stroke();
    }
    ctx.restore();

    drawCloakedBody(ctx, {
      shoulderW: 34, hemW: 52, bodyH: 118, sway,
      cloakColor: "#5c3923", innerColor: "#e6d5b3", trimColor: "#f2c668",
      rimColor: rim, rimSide,
    });
    // Flowing burnished hair
    poly(ctx, [[-15, -142], [15, -142], [20, -108], [-20, -108]]);
    ctx.fillStyle = "#b87435";
    ctx.fill();
    drawHeadAndEyes(ctx, -135 + breath, 13.5, "#f2d8b4", "#fff4c2", true);
    // Golden geometric brow-band
    ctx.strokeStyle = "#ffd97d";
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.moveTo(-12, -141 + breath);
    ctx.lineTo(0, -147 + breath);
    ctx.lineTo(12, -141 + breath);
    ctx.stroke();
    // Brass smith's calipers & glowing tuning rod in right hand
    ctx.strokeStyle = "#ffd87a";
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.moveTo(32, -84);
    ctx.lineTo(48, -118 + breath);
    ctx.moveTo(48, -118 + breath);
    ctx.lineTo(39, -98);
    ctx.moveTo(48, -118 + breath);
    ctx.lineTo(57, -96);
    ctx.stroke();
    drawGlowHalo(ctx, 48, -118 + breath, 16, "rgba(255, 232, 150, 0.55)");
    return;
  }

  if (guise === "regent") {
    // Iron-crowned Lieutenant of Utumno & Regent of Angband
    drawGlowHalo(ctx, 0, -110, 62, "rgba(130, 174, 224, 0.28)");
    drawCloakedBody(ctx, {
      shoulderW: 36, hemW: 56, bodyH: 122, sway,
      cloakColor: "#1d232e", innerColor: "#313b4d", trimColor: "#9eb8d9",
      rimColor: rim, rimSide,
    });
    // High iron collar
    poly(ctx, [[-22, -120], [-14, -140], [14, -140], [22, -120]]);
    ctx.fillStyle = "#262e3d";
    ctx.fill();
    drawHeadAndEyes(ctx, -138 + breath, 13.5, "#cfd8e3", "#a8dcff", true);
    // Silver-iron geometric coronet
    poly(ctx, [[-13, -145 + breath], [-9, -158 + breath], [-3, -148 + breath], [0, -163 + breath], [3, -148 + breath], [9, -158 + breath], [13, -145 + breath]]);
    ctx.fillStyle = "#b5c9e0";
    ctx.fill();
    // Astrolabe staff
    ctx.strokeStyle = "#9eb8d9";
    ctx.lineWidth = 2.6;
    ctx.beginPath();
    ctx.moveTo(-36, -6);
    ctx.lineTo(-40, -138);
    ctx.stroke();
    ctx.strokeStyle = "#d9ecff";
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.arc(-40, -146, 11, 0, Math.PI * 2);
    ctx.stroke();
    drawGlowHalo(ctx, -40, -146, 16, "rgba(162, 214, 255, 0.45)");
    return;
  }

  if (guise === "gorthaur") {
    // Gorthaur the Cruel — Tol-in-Gaurhoth werewolf & vampire lord
    drawGlowHalo(ctx, 0, -108, 76, "rgba(218, 56, 36, 0.36)");
    // Jagged shadow-wings / wolf-pelt silhouette behind shoulders
    poly(ctx, [
      [-18, -118], [-64, -142 + sway * 0.7], [-54, -92], [-70, -60 + sway], [-34, -46],
      [34, -46], [70, -60 - sway], [54, -92], [64, -142 - sway * 0.7], [18, -118],
    ]);
    ctx.fillStyle = "rgba(26, 14, 22, 0.88)";
    ctx.fill();
    ctx.strokeStyle = "rgba(214, 72, 48, 0.55)";
    ctx.lineWidth = 1.4;
    ctx.stroke();

    drawCloakedBody(ctx, {
      shoulderW: 38, hemW: 58, bodyH: 122, sway,
      cloakColor: "#171119", innerColor: "#33171e", trimColor: "#c9472b",
      rimColor: rim, rimSide,
    });
    // Horned wolf-mask helm
    poly(ctx, [
      [-15, -138 + breath], [-24, -166 + breath], [-9, -150 + breath], [0, -162 + breath],
      [9, -150 + breath], [24, -166 + breath], [15, -138 + breath], [11, -124 + breath], [-11, -124 + breath],
    ]);
    ctx.fillStyle = "#241b24";
    ctx.fill();
    ctx.strokeStyle = "#b84333";
    ctx.lineWidth = 1.6;
    ctx.stroke();
    // Slit burning werewolf eyes
    drawGlowHalo(ctx, -5, -139 + breath, 10, "rgba(255, 92, 44, 0.85)");
    drawGlowHalo(ctx, 5, -139 + breath, 10, "rgba(255, 92, 44, 0.85)");
    ctx.fillStyle = "#ffcb6b";
    ctx.fillRect(-7, -140 + breath, 4.5, 2.2);
    ctx.fillRect(2.5, -140 + breath, 4.5, 2.2);
    // Jagged necromantic spear-staff
    ctx.strokeStyle = "#5c2624";
    ctx.lineWidth = 3.2;
    ctx.beginPath();
    ctx.moveTo(42, 0);
    ctx.lineTo(48, -144);
    ctx.stroke();
    drawStarBurst(ctx, 48, -150, 12, 4, 4, "#ff683b");
    return;
  }

  if (guise === "penitent") {
    // Stripped unadorned penitent before Eönwë
    drawGlowHalo(ctx, 0, -112, 58, "rgba(196, 214, 238, 0.25)");
    drawCloakedBody(ctx, {
      shoulderW: 31, hemW: 46, bodyH: 115, sway: sway * 0.6,
      cloakColor: "#3c4554", innerColor: "#cfd6e0", trimColor: "#9eb0c7",
      rimColor: rim, rimSide,
    });
    drawHeadAndEyes(ctx, -131 + breath, 13, "#e6d8c8", "#d6ecff", false);
    // Open bare hands raised slightly
    ctx.strokeStyle = "#e6d8c8";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(-24, -84);
    ctx.lineTo(-34, -70);
    ctx.moveTo(24, -84);
    ctx.lineTo(34, -70);
    ctx.stroke();
    return;
  }

  if (guise === "annatar") {
    // Annatar, Lord of Gifts — dazzling luminous alabaster & gold, glowing Ring of Power
    drawGlowHalo(ctx, 0, -116, 82, "rgba(250, 224, 140, 0.36)");
    drawCloakedBody(ctx, {
      shoulderW: 35, hemW: 56, bodyH: 124, sway,
      cloakColor: "#d9e1eb", innerColor: "#f7eed7", trimColor: "#e6b44c",
      rimColor: rim, rimSide,
    });
    // Long flowing golden hair
    poly(ctx, [[-17, -146], [17, -146], [24, -104 + sway * 0.4], [-24, -104 + sway * 0.4]]);
    ctx.fillStyle = "#e6b85c";
    ctx.fill();
    drawHeadAndEyes(ctx, -140 + breath, 13.5, "#f7e3c8", "#fff0a8", true);
    // Slender star-gold circlet
    ctx.strokeStyle = "#ffe28a";
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.arc(0, -144 + breath, 13, Math.PI * 1.1, Math.PI * 1.9);
    ctx.stroke();
    drawStarBurst(ctx, 0, -152 + breath, 6, 2.2, 4, "#fff8d6");
    // Outstretched hand displaying radiant Ring of Power
    ctx.strokeStyle = "#f7e3c8";
    ctx.lineWidth = 3.2;
    ctx.beginPath();
    ctx.moveTo(26, -92);
    ctx.lineTo(48, -102 + breath);
    ctx.stroke();
    drawGlowHalo(ctx, 54, -106 + breath, 22, "rgba(255, 224, 120, 0.62)");
    ctx.strokeStyle = "#ffe27a";
    ctx.lineWidth = 2.8;
    ctx.beginPath();
    ctx.arc(54, -106 + breath, 8 + Math.sin(t * 3) * 0.7, 0, Math.PI * 2);
    ctx.stroke();
    return;
  }

  if (guise === "zigur") {
    // High Counsellor Zîgur of Númenor — blackened-gold temple robes, eclipsed Eight-Rayed Star
    drawGlowHalo(ctx, 0, -114, 78, "rgba(235, 168, 56, 0.34)");
    // Eclipsed solar disc behind head
    ctx.save();
    ctx.translate(0, -145 + breath);
    drawStarBurst(ctx, 0, 0, 32, 14, 8, "rgba(236, 178, 66, 0.58)");
    ctx.fillStyle = "#16101a";
    ctx.beginPath();
    ctx.arc(0, 0, 17, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();

    drawCloakedBody(ctx, {
      shoulderW: 37, hemW: 60, bodyH: 126, sway,
      cloakColor: "#1b131f", innerColor: "#42212b", trimColor: "#edb84c",
      rimColor: rim, rimSide,
    });
    drawHeadAndEyes(ctx, -142 + breath, 13.5, "#ebd2b3", "#ffcb66", true);
    // Tall imperial Númenórean-shadow tiara
    poly(ctx, [[-13, -148 + breath], [-8, -166 + breath], [0, -174 + breath], [8, -166 + breath], [13, -148 + breath]]);
    ctx.fillStyle = "#e8b44c";
    ctx.fill();
    // Swinging smoking golden censer
    const censerX = 44 + Math.sin(t * 2.4) * 5;
    ctx.strokeStyle = "#e8b44c";
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.moveTo(32, -94);
    ctx.lineTo(censerX, -68);
    ctx.stroke();
    ctx.fillStyle = "#e8b44c";
    ctx.beginPath();
    ctx.arc(censerX, -64, 6, 0, Math.PI * 2);
    ctx.fill();
    drawGlowHalo(ctx, censerX, -76, 18, "rgba(255, 132, 54, 0.42)");
    return;
  }

  // Default / 'darklord': The Towering Armored Dark Lord of Mordor
  const ringGlow = Math.max(0.45, Math.min(1, (ringVal + 1.2) / 2));
  drawGlowHalo(ctx, 0, -118, 92, `rgba(235, 74, 30, ${0.30 + ringGlow * 0.16})`);
  drawCloakedBody(ctx, {
    shoulderW: 44, hemW: 68, bodyH: 132, sway: sway * 1.15,
    cloakColor: "#110e15", innerColor: "#241d29", trimColor: "#c45b33",
    rimColor: rim, rimSide,
  });
  // Spiked gothic shoulder pauldrons
  poly(ctx, [[-44, -126], [-56, -140], [-30, -134], [-18, -122]]);
  ctx.fillStyle = "#26212c";
  ctx.fill();
  ctx.strokeStyle = "#ff7d3d";
  ctx.lineWidth = 1.3;
  ctx.stroke();
  poly(ctx, [[44, -126], [56, -140], [30, -134], [18, -122]]);
  ctx.fillStyle = "#26212c";
  ctx.fill();
  ctx.stroke();

  // Iconic multi-spired Iron Crown-Helm of Barad-dûr
  poly(ctx, [
    [-15, -132 + breath], [-18, -158 + breath], [-11, -150 + breath], [-8, -176 + breath],
    [-3, -154 + breath], [0, -184 + breath], [3, -154 + breath], [8, -176 + breath],
    [11, -150 + breath], [18, -158 + breath], [15, -132 + breath], [0, -124 + breath],
  ]);
  ctx.fillStyle = "#1d1924";
  ctx.fill();
  ctx.strokeStyle = fairVal < 0 ? "#ff6830" : "#e0ad4f";
  ctx.lineWidth = 1.5;
  ctx.stroke();

  // Lidless burning eye-slits
  drawGlowHalo(ctx, -5, -144 + breath, 10, "rgba(255, 110, 38, 0.9)");
  drawGlowHalo(ctx, 5, -144 + breath, 10, "rgba(255, 110, 38, 0.9)");
  ctx.fillStyle = "#ffe07d";
  ctx.fillRect(-8, -145 + breath, 5, 2.2);
  ctx.fillRect(3, -145 + breath, 5, 2.2);

  // Colossal flanged black iron mace in left hand
  ctx.strokeStyle = "#4c4654";
  ctx.lineWidth = 4;
  ctx.beginPath();
  ctx.moveTo(-42, -96);
  ctx.lineTo(-58, -18);
  ctx.stroke();
  poly(ctx, [[-58, -12], [-69, -24], [-63, -34], [-58, -28], [-53, -34], [-47, -24]]);
  ctx.fillStyle = "#2b2633";
  ctx.fill();
  ctx.strokeStyle = "#ff7838";
  ctx.lineWidth = 1.2;
  ctx.stroke();

  // Outstretched scorching iron gauntlet blazing with the One Ring!
  ctx.strokeStyle = "#2e2736";
  ctx.lineWidth = 5;
  ctx.beginPath();
  ctx.moveTo(32, -104);
  ctx.lineTo(58, -112 + breath);
  ctx.stroke();
  drawGlowHalo(ctx, 64, -114 + breath, 26 * ringGlow, "rgba(255, 180, 58, 0.78)");
  ctx.strokeStyle = "#ffe47a";
  ctx.lineWidth = 3.2;
  ctx.beginPath();
  ctx.arc(64, -114 + breath, 8.5, 0, Math.PI * 2);
  ctx.stroke();
}

// ---------------------------------------------------------------------------
// 19 Bespoke Cast Character Designers
// ---------------------------------------------------------------------------

function drawAule(ctx, t, opts) {
  const sway = Math.sin(t * 1.3) * 3;
  const breath = Math.sin(t * 1.8) * 1.4;
  drawGlowHalo(ctx, 0, -108, 74, "rgba(242, 168, 76, 0.34)");
  // Brass anvil-and-arc halo
  ctx.strokeStyle = "rgba(245, 198, 108, 0.65)";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.arc(0, -138 + breath, 26, Math.PI, Math.PI * 2);
  ctx.stroke();
  drawCloakedBody(ctx, {
    shoulderW: 42, hemW: 58, bodyH: 118, sway,
    cloakColor: "#4a2c1c", innerColor: "#754629", trimColor: "#f0ba5c",
    rimColor: opts.rimColor, rimSide: opts.rimSide,
  });
  drawHeadAndEyes(ctx, -135 + breath, 15, "#e8c8a2", "#ffeaa6", true);
  // Broad braided forge-beard
  poly(ctx, [[-12, -128 + breath], [12, -128 + breath], [8, -104 + breath], [0, -98 + breath], [-8, -104 + breath]]);
  ctx.fillStyle = "#b57e46";
  ctx.fill();
  // Colossal glowing smith's hammer
  ctx.strokeStyle = "#c98b44";
  ctx.lineWidth = 4.2;
  ctx.beginPath();
  ctx.moveTo(34, -84);
  ctx.lineTo(52, -142 + breath);
  ctx.stroke();
  ctx.fillStyle = "#f2b857";
  ctx.fillRect(36, -154 + breath, 32, 15);
  drawGlowHalo(ctx, 52, -146 + breath, 22, "rgba(255, 210, 110, 0.55)");
}

function drawMelkor(ctx, t, opts) {
  const sway = Math.sin(t * 1.1) * 5;
  const breath = Math.sin(t * 1.5) * 2;
  drawGlowHalo(ctx, 0, -128, 96, "rgba(180, 52, 36, 0.36)");
  // Jagged volcanic shadow-mantle
  drawCloakedBody(ctx, {
    shoulderW: 48, hemW: 76, bodyH: 138, sway,
    cloakColor: "#0c0a10", innerColor: "#1d1824", trimColor: "#7a8da6",
    rimColor: opts.rimColor, rimSide: opts.rimSide,
  });
  // Shadowed towering face
  drawHeadAndEyes(ctx, -154 + breath, 15, "#191520", "#ff6238", true);
  // Iconic Iron Crown bearing the THREE BLAZING SILMARILS!
  poly(ctx, [
    [-19, -162 + breath], [-22, -184 + breath], [-11, -172 + breath], [0, -192 + breath],
    [11, -172 + breath], [22, -184 + breath], [19, -162 + breath],
  ]);
  ctx.fillStyle = "#2b303d";
  ctx.fill();
  ctx.strokeStyle = "#9ab0c9";
  ctx.lineWidth = 1.6;
  ctx.stroke();
  // Three radiant Silmarils
  for (const [sx, sy] of [[-11, -170 + breath], [0, -176 + breath], [11, -170 + breath]]) {
    drawGlowHalo(ctx, sx, sy, 12, "rgba(230, 245, 255, 0.92)");
    drawStarBurst(ctx, sx, sy, 6.5, 2.2, 4, "#ffffff");
  }
  // Grond — Hammer of the Underworld
  ctx.strokeStyle = "#4f5666";
  ctx.lineWidth = 5;
  ctx.beginPath();
  ctx.moveTo(-46, -110);
  ctx.lineTo(-64, -6);
  ctx.stroke();
  poly(ctx, [[-82, -26], [-46, -26], [-50, -4], [-78, -4]]);
  ctx.fillStyle = "#282c36";
  ctx.fill();
  ctx.strokeStyle = "#ff5c38";
  ctx.lineWidth = 1.5;
  ctx.stroke();
}

function drawManwe(ctx, t, opts) {
  const flap = Math.sin(t * 1.4) * 7;
  const breath = Math.sin(t * 1.7) * 1.5;
  drawGlowHalo(ctx, 0, -120, 88, "rgba(148, 198, 255, 0.36)");
  // Great twin silver-white eagle wings
  poly(ctx, [[-14, -118], [-78, -168 + flap], [-68, -128 + flap * 0.6], [-82, -96 + flap * 0.4], [-22, -74]]);
  ctx.fillStyle = "rgba(230, 242, 255, 0.78)";
  ctx.fill();
  poly(ctx, [[14, -118], [78, -168 + flap], [68, -128 + flap * 0.6], [82, -96 + flap * 0.4], [22, -74]]);
  ctx.fill();
  drawCloakedBody(ctx, {
    shoulderW: 36, hemW: 58, bodyH: 124, sway: Math.sin(t * 1.5) * 3,
    cloakColor: "#1e3766", innerColor: "#e6f2ff", trimColor: "#94c6ff",
    rimColor: opts.rimColor, rimSide: opts.rimSide,
  });
  drawHeadAndEyes(ctx, -140 + breath, 14, "#f0f5ff", "#bce4ff", true);
  // Varda's seven-star celestial arc above brow
  for (let i = -3; i <= 3; i++) {
    const a = -Math.PI / 2 + i * 0.36;
    drawStarBurst(ctx, Math.cos(a) * 28, -142 + breath + Math.sin(a) * 24, 4.5, 1.5, 4, "#ffffff");
  }
  // Sapphire sceptre
  ctx.strokeStyle = "#94c6ff";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(36, -6);
  ctx.lineTo(42, -146 + breath);
  ctx.stroke();
  drawGlowHalo(ctx, 42, -152 + breath, 16, "rgba(130, 200, 255, 0.85)");
}

function drawGothmog(ctx, t, opts) {
  const flicker = Math.sin(t * 4.5) * 5;
  drawGlowHalo(ctx, 0, -110, 92, "rgba(255, 84, 30, 0.45)");
  // Living shadow-and-flame wings
  poly(ctx, [[-18, -122], [-76, -162 + flicker], [-58, -104], [-72, -56 - flicker], [-26, -54]]);
  ctx.fillStyle = "rgba(24, 10, 12, 0.90)";
  ctx.fill();
  ctx.strokeStyle = "rgba(255, 98, 36, 0.85)";
  ctx.lineWidth = 2.2;
  ctx.stroke();
  poly(ctx, [[18, -122], [76, -162 - flicker], [58, -104], [72, -56 + flicker], [26, -54]]);
  ctx.fill();
  ctx.stroke();
  drawCloakedBody(ctx, {
    shoulderW: 44, hemW: 62, bodyH: 124, sway: flicker * 0.4,
    cloakColor: "#140b0e", innerColor: "#421512", trimColor: "#ff6629",
    rimColor: "#ffaa44", rimSide: opts.rimSide,
  });
  // Horned demonic silhouette
  drawHeadAndEyes(ctx, -140, 15, "#1a0c0e", "#ffdd55", true);
  ctx.strokeStyle = "#2b1214";
  ctx.lineWidth = 5;
  ctx.beginPath();
  ctx.moveTo(-10, -148);
  ctx.quadraticCurveTo(-30, -166, -24, -182);
  ctx.moveTo(10, -148);
  ctx.quadraticCurveTo(30, -166, 24, -182);
  ctx.stroke();
  // Curling molten fire-whip
  ctx.strokeStyle = "#ff8533";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(36, -96);
  ctx.bezierCurveTo(72, -128 + flicker, 46, -56 - flicker, 78, -28 + flicker);
  ctx.stroke();
  // Notched black iron axe
  ctx.strokeStyle = "#52464a";
  ctx.lineWidth = 4;
  ctx.beginPath();
  ctx.moveTo(-38, -94);
  ctx.lineTo(-56, -22);
  ctx.stroke();
  poly(ctx, [[-56, -34], [-76, -42], [-72, -18], [-54, -22]]);
  ctx.fillStyle = "#261d22";
  ctx.fill();
  ctx.strokeStyle = "#ff6a2b";
  ctx.lineWidth = 1.4;
  ctx.stroke();
}

function drawUngoliant(ctx, t, opts) {
  const pulse = Math.sin(t * 2.2) * 5;
  // Devouring Unlight void aura
  drawGlowHalo(ctx, 0, -74, 88, "rgba(18, 6, 32, 0.88)");
  drawGlowHalo(ctx, 0, -74, 64, "rgba(154, 96, 232, 0.34)");
  // 8 multi-jointed obsidian spider legs
  ctx.strokeStyle = "#191024";
  ctx.lineWidth = 4.2;
  for (let side of [-1, 1]) {
    for (let i = 0; i < 4; i++) {
      const lift = Math.sin(t * 2.6 + i * 1.1 + side) * 6;
      const kx = side * (38 + i * 13);
      const ky = -104 + i * 16 + lift;
      const fx = side * (56 + i * 14);
      const fy = -8 - i * 2;
      ctx.beginPath();
      ctx.moveTo(side * 16, -78 + i * 6);
      ctx.lineTo(kx, ky);
      ctx.lineTo(fx, fy);
      ctx.stroke();
      ctx.strokeStyle = "rgba(176, 128, 245, 0.45)";
      ctx.lineWidth = 1.2;
      ctx.stroke();
      ctx.strokeStyle = "#191024";
      ctx.lineWidth = 4.2;
    }
  }
  // Bloated obsidian abdomen & cephalothorax
  ctx.fillStyle = "#0e0814";
  ctx.beginPath();
  ctx.ellipse(0, -96 + pulse * 0.3, 36, 28, 0, 0, Math.PI * 2);
  ctx.fill();
  ctx.strokeStyle = "#8f62d6";
  ctx.lineWidth = 1.6;
  ctx.stroke();
  ctx.beginPath();
  ctx.ellipse(0, -64, 22, 18, 0, 0, Math.PI * 2);
  ctx.fill();
  // Clustered pale void-eyes
  for (const [ex, ey] of [[-10, -66], [-4, -62], [4, -62], [10, -66], [-6, -70], [6, -70]]) {
    ctx.fillStyle = "#e6ccff";
    ctx.beginPath();
    ctx.arc(ex, ey, 2.2, 0, Math.PI * 2);
    ctx.fill();
  }
}

function drawFeanor(ctx, t, opts) {
  const sway = Math.sin(t * 1.9) * 4;
  const breath = Math.sin(t * 2.2) * 1.4;
  drawGlowHalo(ctx, 42, -104, 34, "rgba(255, 246, 206, 0.65)");
  drawCloakedBody(ctx, {
    shoulderW: 34, hemW: 52, bodyH: 118, sway,
    cloakColor: "#6e1c22", innerColor: "#26141a", trimColor: "#f0b84c",
    rimColor: opts.rimColor, rimSide: opts.rimSide,
  });
  drawHeadAndEyes(ctx, -135 + breath, 13, "#f2d6be", "#ffcf70", true);
  // High scarlet plume & Star of Fëanor
  poly(ctx, [[-12, -142 + breath], [0, -162 + breath], [12, -142 + breath]]);
  ctx.fillStyle = "#c9382b";
  ctx.fill();
  drawStarBurst(ctx, 0, -96, 9, 3, 8, "#ffd97d");
  // Blazing Silmaril jewel in raised hand
  drawStarBurst(ctx, 42, -104 + breath, 13, 4.5, 6, "#ffffff");
  drawStarBurst(ctx, 42, -104 + breath, 8, 3, 4, "#a8ecff");
}

function drawFingolfin(ctx, t, opts) {
  const sway = Math.sin(t * 1.7) * 4;
  const breath = Math.sin(t * 2.0) * 1.4;
  drawGlowHalo(ctx, 0, -110, 66, "rgba(116, 179, 245, 0.30)");
  drawCloakedBody(ctx, {
    shoulderW: 36, hemW: 54, bodyH: 120, sway,
    cloakColor: "#1b335e", innerColor: "#cfdced", trimColor: "#8ec5fc",
    rimColor: opts.rimColor, rimSide: opts.rimSide,
  });
  // Tall silver Noldor helm
  drawHeadAndEyes(ctx, -136 + breath, 13, "#e6eef7", "#a8dcff", true);
  poly(ctx, [[-13, -141 + breath], [0, -166 + breath], [13, -141 + breath]]);
  ctx.fillStyle = "#cad8eb";
  ctx.fill();
  // Star-blazoned azure shield on left
  poly(ctx, [[-44, -104], [-22, -104], [-22, -62], [-33, -44], [-44, -62]]);
  ctx.fillStyle = "#1d3d7a";
  ctx.fill();
  ctx.strokeStyle = "#d9ecff";
  ctx.lineWidth = 2;
  ctx.stroke();
  drawStarBurst(ctx, -33, -78, 8, 2.8, 6, "#ffffff");
  // Glittering ice-blue sword Ringil raised
  ctx.strokeStyle = "#c7eeff";
  ctx.lineWidth = 3.2;
  ctx.beginPath();
  ctx.moveTo(32, -88);
  ctx.lineTo(58, -156 + breath);
  ctx.stroke();
  drawGlowHalo(ctx, 52, -140 + breath, 18, "rgba(168, 232, 255, 0.55)");
}

function drawMelian(ctx, t, opts) {
  const sway = Math.sin(t * 1.5) * 4;
  const breath = Math.sin(t * 1.9) * 1.5;
  drawGlowHalo(ctx, 0, -108, 78, "rgba(197, 163, 245, 0.34)");
  // Thingol's towering silver antler-crowned silhouette guarding behind Melian
  ctx.save();
  ctx.translate(24, -4);
  ctx.scale(0.92, 0.92);
  drawCloakedBody(ctx, {
    shoulderW: 32, hemW: 48, bodyH: 126, sway: -sway * 0.5,
    cloakColor: "#36444d", innerColor: "#7e8e9c", trimColor: "#c8e6d8",
    rimColor: opts.rimColor, rimSide: 1,
  });
  drawHeadAndEyes(ctx, -142 + breath, 12.5, "#efe2d6", "#d6f5eb", false);
  ctx.strokeStyle = "#e3eef7";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(-9, -150 + breath);
  ctx.lineTo(-19, -170 + breath);
  ctx.moveTo(9, -150 + breath);
  ctx.lineTo(19, -170 + breath);
  ctx.stroke();
  ctx.restore();

  // Woven rune-rings of the Girdle of Melian orbiting Melian in front-left
  ctx.save();
  ctx.translate(-12, 0);
  ctx.save();
  ctx.translate(0, -82);
  ctx.strokeStyle = "rgba(232, 198, 255, 0.55)";
  ctx.lineWidth = 1.4;
  ctx.beginPath();
  ctx.ellipse(0, 0, 56, 20, Math.sin(t * 0.5) * 0.25, 0, Math.PI * 2);
  ctx.stroke();
  ctx.strokeStyle = "rgba(245, 214, 138, 0.45)";
  ctx.beginPath();
  ctx.ellipse(0, 0, 50, 18, -0.35 + Math.cos(t * 0.4) * 0.2, 0, Math.PI * 2);
  ctx.stroke();
  ctx.restore();
  drawCloakedBody(ctx, {
    shoulderW: 29, hemW: 54, bodyH: 118, sway,
    cloakColor: "#291e47", innerColor: "#4b3878", trimColor: "#f2d68a",
    rimColor: opts.rimColor, rimSide: opts.rimSide,
  });
  drawHeadAndEyes(ctx, -134 + breath, 12.5, "#f4e6d8", "#f7e6ff", true);
  drawStarBurst(ctx, 0, -150 + breath, 7, 2.5, 6, "#f7e2a8");
  ctx.restore();
}

function drawGandalf(ctx, t, opts) {
  const sway = Math.sin(t * 1.5) * 4;
  const breath = Math.sin(t * 1.9) * 1.4;
  // Warm silver-grey aura & Secret Fire halo around staff tip
  drawGlowHalo(ctx, 0, -112, 74, "rgba(184, 206, 228, 0.30)");
  drawCloakedBody(ctx, {
    shoulderW: 35, hemW: 58, bodyH: 120, sway,
    cloakColor: "#3c4552", innerColor: "#637082", trimColor: "#cbd9e8",
    rimColor: opts.rimColor, rimSide: opts.rimSide,
  });
  // Flowing silver-grey scarf & star-hem accents
  ctx.strokeStyle = "rgba(218, 232, 248, 0.65)";
  ctx.lineWidth = 2.2;
  ctx.beginPath();
  ctx.moveTo(-14, -116);
  ctx.quadraticCurveTo(0, -104, 16, -114);
  ctx.lineTo(12 + sway * 0.5, -54);
  ctx.stroke();

  // Expressive Maia-pilgrim head & long flowing silver-white beard
  drawHeadAndEyes(ctx, -136 + breath, 13.5, "#eedcc8", "#d8f0ff", true);
  poly(ctx, [
    [-11, -130 + breath], [11, -130 + breath], [14, -102 + breath],
    [0, -80 + breath], [-14, -102 + breath],
  ]);
  ctx.fillStyle = "#e2eaf2";
  ctx.fill();
  ctx.strokeStyle = "#b4c6d9";
  ctx.lineWidth = 1.1;
  ctx.stroke();

  // Iconic wide-brimmed pointed grey wizard's hat of Olórin / Gandalf the Grey
  poly(ctx, [
    [-28, -142 + breath], [28, -142 + breath], [14, -149 + breath],
    [4, -182 + breath], [-10, -172 + breath], [-14, -149 + breath],
  ]);
  ctx.fillStyle = "#2f3845";
  ctx.fill();
  ctx.strokeStyle = "#a6bdd6";
  ctx.lineWidth = 1.4;
  ctx.stroke();

  // Gnarled pilgrim's ash-staff crowned with Secret Fire crystal + Narya ruby glow!
  ctx.strokeStyle = "#7a634c";
  ctx.lineWidth = 3.6;
  ctx.beginPath();
  ctx.moveTo(40, 0);
  ctx.quadraticCurveTo(44, -76, 46, -148 + breath);
  ctx.stroke();
  // Forked wooden crown cradling crystal
  ctx.lineWidth = 2.2;
  ctx.beginPath();
  ctx.moveTo(46, -146 + breath);
  ctx.lineTo(39, -158 + breath);
  ctx.moveTo(46, -146 + breath);
  ctx.lineTo(53, -158 + breath);
  ctx.stroke();
  drawGlowHalo(ctx, 46, -158 + breath, 26, "rgba(218, 240, 255, 0.78)");
  drawGlowHalo(ctx, 46, -158 + breath, 14, "rgba(255, 168, 92, 0.72)");
  drawStarBurst(ctx, 46, -158 + breath, 9, 3.2, 6, "#ffffff");

  // Warm ruby spark of Narya on left raised hand
  drawGlowHalo(ctx, -34, -90 + breath, 15, "rgba(255, 108, 66, 0.62)");
  ctx.strokeStyle = "#ff8552";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.arc(-34, -90 + breath, 4.5, 0, Math.PI * 2);
  ctx.stroke();
}

function drawFinrod(ctx, t, opts) {
  const sway = Math.sin(t * 1.8) * 3.5;
  const breath = Math.sin(t * 2.1) * 1.4;
  drawGlowHalo(ctx, -36, -92, 34, "rgba(150, 240, 200, 0.36)");
  drawCloakedBody(ctx, {
    shoulderW: 33, hemW: 50, bodyH: 118, sway,
    cloakColor: "#1d3d34", innerColor: "#d9e8dd", trimColor: "#f0cc75",
    rimColor: opts.rimColor, rimSide: opts.rimSide,
  });
  poly(ctx, [[-14, -142], [14, -142], [19, -108], [-19, -108]]);
  ctx.fillStyle = "#e8c064";
  ctx.fill();
  drawHeadAndEyes(ctx, -135 + breath, 13, "#f4dec4", "#b8ffe0", true);
  // Glowing harp of Nargothrond + harmonic Song of Power rings
  ctx.strokeStyle = "#f2cf78";
  ctx.lineWidth = 2.4;
  ctx.beginPath();
  ctx.moveTo(-48, -74);
  ctx.lineTo(-48, -112);
  ctx.quadraticCurveTo(-24, -114, -26, -78);
  ctx.closePath();
  ctx.stroke();
  const ripple = 14 + ((t * 18) % 24);
  ctx.strokeStyle = `rgba(158, 245, 210, ${Math.max(0, 0.7 - ripple / 40)})`;
  ctx.lineWidth = 1.4;
  ctx.beginPath();
  ctx.arc(-36, -94, ripple, 0, Math.PI * 2);
  ctx.stroke();
}

function drawLuthien(ctx, t, opts) {
  const sway = Math.sin(t * 1.8) * 5;
  const breath = Math.sin(t * 2.0) * 1.4;
  drawGlowHalo(ctx, -12, -108, 68, "rgba(137, 183, 255, 0.34)");
  // Lúthien (slightly left) in starry midnight cloak
  ctx.save();
  ctx.translate(-14, 0);
  drawCloakedBody(ctx, {
    shoulderW: 26, hemW: 48, bodyH: 112, sway,
    cloakColor: "#141c3b", innerColor: "#2c3f73", trimColor: "#f7e5ab",
    rimColor: opts.rimColor, rimSide: opts.rimSide,
  });
  // Stars woven into cloak
  for (const [sx, sy] of [[-12, -74], [8, -60], [-6, -34], [14, -28], [2, -88]]) {
    drawStarBurst(ctx, sx + sway * 0.4, sy, 3.2, 1.1, 4, "#fff6cc");
  }
  poly(ctx, [[-13, -134], [13, -134], [18, -94 + sway * 0.5], [-18, -94 + sway * 0.5]]);
  ctx.fillStyle = "#10121f";
  ctx.fill();
  drawHeadAndEyes(ctx, -128 + breath, 12, "#f7e8dc", "#cce4ff", false);
  ctx.restore();

  // HUAN — Giant noble silver-white Hound of Valinor crouched beside her!
  ctx.save();
  ctx.translate(36, 0);
  poly(ctx, [
    [-22, 0], [-18, -46], [2, -62], [18, -66], [30, -56], [26, -46],
    [12, -46], [14, 0], [4, 0], [2, -26], [-10, -26], [-12, 0],
  ]);
  ctx.fillStyle = "#dbe4f0";
  ctx.fill();
  ctx.strokeStyle = "#8cb4e8";
  ctx.lineWidth = 1.6;
  ctx.stroke();
  // Pointed ears & glowing gold eyes
  poly(ctx, [[10, -64], [14, -78], [20, -64]]);
  ctx.fillStyle = "#dbe4f0";
  ctx.fill();
  ctx.fillStyle = "#ffdf70";
  ctx.beginPath();
  ctx.arc(22, -57, 2.2, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
}

function drawGlaurung(ctx, t, opts) {
  const sway = Math.sin(t * 1.6) * 6;
  drawGlowHalo(ctx, 18, -108, 86, "rgba(245, 138, 38, 0.38)");
  // Coiled armored serpentine body & neck
  ctx.strokeStyle = "#3b2012";
  ctx.lineWidth = 26;
  ctx.lineCap = "round";
  ctx.beginPath();
  ctx.moveTo(-54, -10);
  ctx.bezierCurveTo(-56, -58, 44, -46, 12, -98);
  ctx.bezierCurveTo(-6, -126, 22, -148 + sway * 0.5, 44, -138 + sway * 0.5);
  ctx.stroke();
  // Golden-bronze dorsal plates
  ctx.strokeStyle = "#e8922c";
  ctx.lineWidth = 14;
  ctx.stroke();
  // Horned dragon skull
  poly(ctx, [
    [24, -146 + sway * 0.5], [64, -136 + sway * 0.5], [56, -122 + sway * 0.5], [26, -126 + sway * 0.5],
  ]);
  ctx.fillStyle = "#522a14";
  ctx.fill();
  ctx.strokeStyle = "#f2b84b";
  ctx.lineWidth = 1.8;
  ctx.stroke();
  // Swept horns
  ctx.strokeStyle = "#c98b3c";
  ctx.lineWidth = 3.2;
  ctx.beginPath();
  ctx.moveTo(28, -145 + sway * 0.5);
  ctx.lineTo(8, -166 + sway * 0.5);
  ctx.moveTo(36, -144 + sway * 0.5);
  ctx.lineTo(22, -168 + sway * 0.5);
  ctx.stroke();
  // Hypnotic blazing amber dragon-eye
  drawGlowHalo(ctx, 44, -136 + sway * 0.5, 12, "rgba(255, 224, 92, 0.92)");
  ctx.fillStyle = "#fff8cc";
  ctx.fillRect(42, -137 + sway * 0.5, 5, 2.5);
  // Plume of molten dragon-fire
  const flameL = 34 + Math.sin(t * 5) * 9;
  const g = ctx.createLinearGradient(60, -130, 60 + flameL, -118);
  g.addColorStop(0, "rgba(255, 240, 140, 0.85)");
  g.addColorStop(0.6, "rgba(245, 102, 30, 0.60)");
  g.addColorStop(1, "rgba(200, 40, 16, 0)");
  ctx.fillStyle = g;
  poly(ctx, [[58, -130 + sway * 0.5], [64 + flameL, -142 + sway], [64 + flameL, -112 + sway]]);
  ctx.fill();
}

function drawEonwe(ctx, t, opts) {
  const flap = Math.sin(t * 1.6) * 5;
  const breath = Math.sin(t * 2.0) * 1.4;
  drawGlowHalo(ctx, 0, -118, 84, "rgba(255, 244, 200, 0.36)");
  // Radiant white feathered Maia wings
  poly(ctx, [[-12, -116], [-66, -156 + flap], [-58, -108], [-20, -76]]);
  ctx.fillStyle = "rgba(248, 246, 236, 0.85)";
  ctx.fill();
  poly(ctx, [[12, -116], [66, -156 + flap], [58, -108], [20, -76]]);
  ctx.fill();
  drawCloakedBody(ctx, {
    shoulderW: 35, hemW: 54, bodyH: 122, sway: Math.sin(t * 1.8) * 3,
    cloakColor: "#e8ecf2", innerColor: "#31496e", trimColor: "#f2c864",
    rimColor: "#fff8db", rimSide: opts.rimSide,
  });
  drawHeadAndEyes(ctx, -138 + breath, 13.5, "#f7eadc", "#fff6cc", true);
  // Tall snow-white banner of Manwë
  ctx.strokeStyle = "#f2c864";
  ctx.lineWidth = 2.8;
  ctx.beginPath();
  ctx.moveTo(-42, 0);
  ctx.lineTo(-42, -168);
  ctx.stroke();
  poly(ctx, [[-42, -166], [-78, -154 + flap * 0.5], [-42, -132]]);
  ctx.fillStyle = "#f8f6ec";
  ctx.fill();
  ctx.strokeStyle = "#94c6ff";
  ctx.lineWidth = 1.4;
  ctx.stroke();
  // Unsheathed bright sword
  ctx.strokeStyle = "#fff9e0";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(32, -88);
  ctx.lineTo(54, -148 + breath);
  ctx.stroke();
}

function drawGaladriel(ctx, t, opts) {
  const sway = Math.sin(t * 1.5) * 3.5;
  const breath = Math.sin(t * 1.9) * 1.4;
  drawGlowHalo(ctx, 0, -116, 76, "rgba(242, 224, 155, 0.34)");
  drawCloakedBody(ctx, {
    shoulderW: 30, hemW: 54, bodyH: 124, sway,
    cloakColor: "#dfe7f0", innerColor: "#f5f2e8", trimColor: "#e8c468",
    rimColor: opts.rimColor, rimSide: opts.rimSide,
  });
  // Cascading spun gold-and-silver hair
  poly(ctx, [[-16, -146], [16, -146], [24, -84 + sway * 0.4], [-24, -84 + sway * 0.4]]);
  ctx.fillStyle = "#f0d484";
  ctx.fill();
  drawHeadAndEyes(ctx, -140 + breath, 13, "#f7e8d8", "#d6f0ff", true);
  drawStarBurst(ctx, 0, -154 + breath, 7, 2.2, 6, "#e8f6ff");
  // Silver Mirror basin casting piercing insight beam
  ctx.fillStyle = "#c8dff2";
  ctx.beginPath();
  ctx.ellipse(42, -96 + breath, 14, 5, 0, 0, Math.PI * 2);
  ctx.fill();
  const beam = ctx.createLinearGradient(42, -96, 42, -162);
  beam.addColorStop(0, "rgba(190, 232, 255, 0.65)");
  beam.addColorStop(1, "rgba(190, 232, 255, 0)");
  ctx.fillStyle = beam;
  poly(ctx, [[30, -96 + breath], [54, -96 + breath], [64, -162], [20, -162]]);
  ctx.fill();
}

function drawCelebrimbor(ctx, t, opts) {
  const sway = Math.sin(t * 1.7) * 3.5;
  const breath = Math.sin(t * 2.0) * 1.4;
  drawGlowHalo(ctx, 0, -110, 68, "rgba(217, 146, 82, 0.30)");
  drawCloakedBody(ctx, {
    shoulderW: 34, hemW: 52, bodyH: 118, sway,
    cloakColor: "#42212b", innerColor: "#cfd8e3", trimColor: "#e6a95c",
    rimColor: opts.rimColor, rimSide: opts.rimSide,
  });
  drawHeadAndEyes(ctx, -134 + breath, 13, "#f2dcc4", "#bfe8ff", false);
  // Three orbiting Elven Rings: Vilya (sapphire), Narya (ruby), Nenya (adamant)
  const rings = [
    { color: "#6ec4ff", a: t * 1.1 },
    { color: "#ff5c4d", a: t * 1.1 + (Math.PI * 2) / 3 },
    { color: "#edf7ff", a: t * 1.1 + (Math.PI * 4) / 3 },
  ];
  for (const r of rings) {
    const rx = Math.cos(r.a) * 44;
    const ry = -112 + Math.sin(r.a) * 16;
    drawGlowHalo(ctx, rx, ry, 12, r.color);
    ctx.strokeStyle = r.color;
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.arc(rx, ry, 5.5, 0, Math.PI * 2);
    ctx.stroke();
  }
}

function drawKhamul(ctx, t, opts) {
  const hover = Math.sin(t * 2.2) * 5;
  // Twin hovering Nazgûl: Witch-king (center-left) + Khamûl (right-back)
  const drawWraith = (ox, oy, sc, crownType) => {
    ctx.save();
    ctx.translate(ox, oy + hover);
    ctx.scale(sc, sc);
    drawGlowHalo(ctx, 0, -104, 56, "rgba(116, 212, 196, 0.22)");
    // Tattered floating black robes
    poly(ctx, [[-26, -118], [26, -118], [44, -8], [22, -2], [8, -14], [-6, -4], [-24, -14], [-40, -6]]);
    ctx.fillStyle = "#0e0d14";
    ctx.fill();
    ctx.strokeStyle = "rgba(140, 217, 204, 0.42)";
    ctx.lineWidth = 1.4;
    ctx.stroke();
    // Empty dark hood
    poly(ctx, [[-15, -116], [-18, -140], [0, -152], [18, -140], [15, -116]]);
    ctx.fillStyle = "#09080d";
    ctx.fill();
    // Hollow ember pinprick eyes
    ctx.fillStyle = "#ff5242";
    ctx.fillRect(-5, -135, 3, 2);
    ctx.fillRect(2, -135, 3, 2);
    if (crownType === "witchking") {
      poly(ctx, [[-14, -148], [-10, -166], [-4, -152], [0, -172], [4, -152], [10, -166], [14, -148]]);
      ctx.fillStyle = "#a2c4cc";
      ctx.fill();
    } else {
      ctx.strokeStyle = "#c98b44";
      ctx.lineWidth = 2;
      ctx.strokeRect(-9, -140, 18, 12);
    }
    // Pale spectral Morgul blade
    ctx.strokeStyle = "#a8ebe0";
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.moveTo(24, -86);
    ctx.lineTo(44, -136);
    ctx.stroke();
    ctx.restore();
  };
  drawWraith(24, -6, 0.86, "khamul");
  drawWraith(-16, 0, 1.0, "witchking");
}

function drawPharazon(ctx, t, opts) {
  const sway = Math.sin(t * 1.5) * 4;
  const breath = Math.sin(t * 1.8) * 1.4;
  drawGlowHalo(ctx, 0, -114, 72, "rgba(242, 189, 73, 0.34)");
  drawCloakedBody(ctx, {
    shoulderW: 40, hemW: 60, bodyH: 124, sway,
    cloakColor: "#5c1726", innerColor: "#c99432", trimColor: "#ffe28a",
    rimColor: opts.rimColor, rimSide: opts.rimSide,
  });
  drawHeadAndEyes(ctx, -140 + breath, 14, "#ebd0b0", "#ffda78", false);
  // Winged golden sea-crown of Númenor
  poly(ctx, [[-14, -146 + breath], [-26, -164 + breath], [-10, -158 + breath], [0, -172 + breath], [10, -158 + breath], [26, -164 + breath], [14, -146 + breath]]);
  ctx.fillStyle = "#f2bd49";
  ctx.fill();
  ctx.strokeStyle = "#fff2ba";
  ctx.lineWidth = 1.4;
  ctx.stroke();
  // Imperial Golden Sceptre
  ctx.strokeStyle = "#ffe07d";
  ctx.lineWidth = 3.4;
  ctx.beginPath();
  ctx.moveTo(38, -4);
  ctx.lineTo(42, -140 + breath);
  ctx.stroke();
  drawStarBurst(ctx, 42, -146 + breath, 10, 4, 8, "#fff2b3");
}

function drawAmandil(ctx, t, opts) {
  const sway = Math.sin(t * 1.6) * 3.5;
  const breath = Math.sin(t * 2.0) * 1.4;
  drawGlowHalo(ctx, -38, -104, 28, "rgba(155, 220, 255, 0.45)");
  drawCloakedBody(ctx, {
    shoulderW: 34, hemW: 52, bodyH: 118, sway,
    cloakColor: "#d6e0ec", innerColor: "#253a54", trimColor: "#95e8be",
    rimColor: opts.rimColor, rimSide: opts.rimSide,
  });
  drawHeadAndEyes(ctx, -134 + breath, 13, "#f0dac2", "#c8ebff", false);
  // Starlit Palantír orb held left
  ctx.fillStyle = "#16263d";
  ctx.beginPath();
  ctx.arc(-38, -104 + breath, 10, 0, Math.PI * 2);
  ctx.fill();
  ctx.strokeStyle = "#b5e0ff";
  ctx.lineWidth = 1.8;
  ctx.stroke();
  drawStarBurst(ctx, -38, -104 + breath, 6, 2, 4, "#ffffff");
  // Flowering White Tree bough of Nimloth held right
  ctx.strokeStyle = "#e8f2f5";
  ctx.lineWidth = 2.4;
  ctx.beginPath();
  ctx.moveTo(32, -88);
  ctx.lineTo(50, -130 + breath);
  ctx.moveTo(42, -110 + breath);
  ctx.lineTo(56, -120 + breath);
  ctx.stroke();
  for (const [bx, by] of [[50, -132 + breath], [57, -121 + breath], [44, -124 + breath]]) {
    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.arc(bx, by, 3.2, 0, Math.PI * 2);
    ctx.fill();
  }
}

function drawElendil(ctx, t, opts) {
  const sway = Math.sin(t * 1.6) * 4;
  const breath = Math.sin(t * 2.0) * 1.4;
  // Twin High Kings of the Last Alliance: Gil-galad (back-right) + Elendil (front-left)
  // Gil-galad with silver-flaming spear Aeglos
  ctx.save();
  ctx.translate(28, -4);
  ctx.scale(0.92, 0.92);
  drawCloakedBody(ctx, {
    shoulderW: 32, hemW: 48, bodyH: 120, sway: -sway * 0.6,
    cloakColor: "#1b335c", innerColor: "#d6e6f7", trimColor: "#9ccbff",
    rimColor: opts.rimColor, rimSide: 1,
  });
  drawHeadAndEyes(ctx, -136 + breath, 12.5, "#eef4fa", "#bfe4ff", false);
  ctx.strokeStyle = "#dff2ff";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(32, -6);
  ctx.lineTo(44, -172);
  ctx.stroke();
  drawGlowHalo(ctx, 44, -172, 16, "rgba(180, 232, 255, 0.85)");
  ctx.restore();

  // Elendil the Tall with winged sea-helm & star-white Narsil
  ctx.save();
  ctx.translate(-16, 0);
  drawCloakedBody(ctx, {
    shoulderW: 37, hemW: 56, bodyH: 126, sway,
    cloakColor: "#172133", innerColor: "#33425c", trimColor: "#f0d484",
    rimColor: opts.rimColor, rimSide: opts.rimSide,
  });
  drawHeadAndEyes(ctx, -142 + breath, 13.5, "#ecd5be", "#d8ecff", false);
  // Winged sea-helm of Arnor & Gondor
  poly(ctx, [[-12, -148 + breath], [-26, -168 + breath], [-8, -158 + breath], [0, -168 + breath], [8, -158 + breath], [26, -168 + breath], [12, -148 + breath]]);
  ctx.fillStyle = "#d8e3f0";
  ctx.fill();
  // Blazing star-forged Narsil
  ctx.strokeStyle = "#fff8dc";
  ctx.lineWidth = 3.4;
  ctx.beginPath();
  ctx.moveTo(-32, -92);
  ctx.lineTo(-60, -162 + breath);
  ctx.stroke();
  drawGlowHalo(ctx, -50, -140 + breath, 22, "rgba(255, 242, 180, 0.65)");
  ctx.restore();
}

const CHARACTER_PAINTERS = {
  char_sauron: drawSauron,
  char_aule: drawAule,
  char_melkor: drawMelkor,
  char_manwe: drawManwe,
  char_gothmog: drawGothmog,
  char_ungoliant: drawUngoliant,
  char_feanor: drawFeanor,
  char_fingolfin: drawFingolfin,
  char_melian: drawMelian,
  char_gandalf: drawGandalf,
  char_finrod: drawFinrod,
  char_luthien: drawLuthien,
  char_glaurung: drawGlaurung,
  char_eonwe: drawEonwe,
  char_galadriel: drawGaladriel,
  char_celebrimbor: drawCelebrimbor,
  char_khamul: drawKhamul,
  char_pharazon: drawPharazon,
  char_amandil: drawAmandil,
  char_elendil: drawElendil,
};

/**
 * Draw any of the 20 Silmarillion characters (or 7 Sauron guises) onto a 2D canvas.
 * Origin `(x, y)` sits at the character's ground/feet baseline.
 */
export function drawCharacter(ctx, charId, x, y, scale = 1, t = 0, opts = {}) {
  const painter = CHARACTER_PAINTERS[charId] || drawSauron;
  const meta = CHARACTER_BY_ID[charId] || CHARACTER_BY_ID.char_sauron;
  const finalScale = scale * (meta?.scale || 1.0);
  const facing = opts.facing === -1 ? -1 : 1;

  ctx.save();
  ctx.translate(x, y);

  // Ground contact shadow
  ctx.fillStyle = "rgba(5, 4, 8, 0.52)";
  ctx.beginPath();
  ctx.ellipse(0, 2, 46 * finalScale, 10 * finalScale, 0, 0, Math.PI * 2);
  ctx.fill();

  ctx.scale(facing * finalScale, finalScale);
  if (opts.alpha !== undefined) ctx.globalAlpha = opts.alpha;
  painter(ctx, t, opts);
  ctx.restore();

  // Optional subtle brass-etched figure caption below feet
  if (opts.showLabel) {
    const label = opts.customLabel || (charId === "char_sauron"
      ? (SAURON_GUISES[opts.guise || "mairon"]?.label || "Sauron")
      : (meta?.name || charId));
    ctx.save();
    ctx.font = `600 ${Math.max(10, Math.round(11 * Math.min(1.15, scale)))}px "Palatino Linotype", Georgia, serif`;
    ctx.textAlign = "center";
    const tw = ctx.measureText(label).width;
    ctx.fillStyle = "rgba(10, 8, 13, 0.72)";
    ctx.fillRect(x - tw / 2 - 7, y + 7, tw + 14, 17);
    ctx.strokeStyle = "rgba(224, 173, 79, 0.42)";
    ctx.lineWidth = 0.8;
    ctx.strokeRect(x - tw / 2 - 7, y + 7, tw + 14, 17);
    ctx.fillStyle = charId === "char_sauron" ? "#f5cf78" : "#e8dfce";
    ctx.fillText(label, x, y + 19);
    ctx.restore();
  }
}

/**
 * Render a standalone museum portrait card for the Cast Atlas modal.
 */
export function renderCharacterPortraitCard(ctx, charId, w, h, t = 0, guise = null) {
  const meta = CHARACTER_BY_ID[charId] || CHARACTER_BY_ID.char_sauron;
  const gInfo = charId === "char_sauron" && guise ? SAURON_GUISES[guise] : null;
  const primary = gInfo?.primary || meta.primary;
  const secondary = gInfo?.secondary || meta.secondary;

  // Deep archival backdrop gradient
  const bg = ctx.createLinearGradient(0, 0, 0, h);
  bg.addColorStop(0, secondary);
  bg.addColorStop(0.7, "#110d16");
  bg.addColorStop(1, "#09070c");
  ctx.fillStyle = bg;
  ctx.fillRect(0, 0, w, h);

  // Subtle decorative celestial arch behind portrait
  drawGlowHalo(ctx, w * 0.5, h * 0.46, Math.min(w, h) * 0.45, `${primary}44`);
  ctx.strokeStyle = `${primary}55`;
  ctx.lineWidth = 1.2;
  ctx.beginPath();
  ctx.arc(w * 0.5, h * 0.48, Math.min(w, h) * 0.38, Math.PI, Math.PI * 2);
  ctx.stroke();

  const figScale = (h / 240) * 0.92;
  drawCharacter(ctx, charId, w * 0.5, h * 0.89, figScale, t, {
    guise: guise || "darklord",
    rimColor: primary,
    rimSide: 1,
    showLabel: false,
  });

  // Gilt inner border
  ctx.strokeStyle = "rgba(224, 173, 79, 0.48)";
  ctx.lineWidth = 1.2;
  ctx.strokeRect(5, 5, w - 10, h - 10);
}
