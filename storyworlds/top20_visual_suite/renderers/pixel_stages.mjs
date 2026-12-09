/**
 * 2 Distinct Integer-Scaled Pixel-Art Canvas Engines:
 *   1. red_mihna_pixel16   — 16-bit Grand Strategy (320x180 full-color dithered pixel skyline & faction banners)
 *   2. common_well_gb_lcd  — 4-color Game Boy Dot-Matrix LCD (160x144 olive-green pixel cistern & villagers)
 */

let off16 = null;
let offGB = null;

function ensureOffscreen(existing, pw, ph) {
  if (!existing) {
    const c = document.createElement("canvas");
    c.width = pw;
    c.height = ph;
    return c;
  }
  return existing;
}

export const PIXEL_RENDERERS = {
  /** 1. Balance of Reason: The Red Mihna — 16-Bit Grand Strategy Pixel Art */
  red_mihna_pixel16(ctx, w, h, t, tel) {
    const pw = 320;
    const ph = 180;
    off16 = ensureOffscreen(off16, pw, ph);
    const p = off16.getContext("2d");
    p.imageSmoothingEnabled = false;

    // Sky shifts from diplomatic dusk-indigo to crimson crisis with tension
    const crisis = Math.min(1, Math.max(0, tel.tension));
    const bands = crisis > 0.62
      ? ["#1a0918", "#351026", "#661b2f", "#a33336", "#d96b38", "#f4b956"]
      : ["#0d0b22", "#1c153d", "#33225c", "#5e3369", "#a34d5d", "#e89b54"];

    const bandH = Math.ceil(ph * 0.62 / bands.length);
    bands.forEach((col, i) => {
      p.fillStyle = col;
      p.fillRect(0, i * bandH, pw, bandH + 1);
      // Bayer-style 2x2 pixel dithering seam
      if (i < bands.length - 1) {
        p.fillStyle = bands[i + 1];
        for (let x = 0; x < pw; x += 2) {
          p.fillRect(x, (i + 1) * bandH - 2, 1, 1);
          p.fillRect(x + 1, (i + 1) * bandH - 1, 1, 1);
        }
      }
    });

    // Pixel stars & rising crescent/sun
    p.fillStyle = "#fff1c7";
    for (let i = 0; i < 24; i++) {
      const sx = (i * 47 + 13) % pw;
      const sy = (i * 19 + 7) % 44;
      if (((Math.floor(t * 3) + i) % 5) !== 0) p.fillRect(sx, sy, 1, 1);
    }
    // Sun / Red Mihna solar disc
    const sunX = 160;
    const sunY = 74;
    p.fillStyle = crisis > 0.62 ? "#ff6842" : "#ffd370";
    for (let dy = -16; dy <= 16; dy++) {
      const span = Math.floor(Math.sqrt(256 - dy * dy));
      if (dy % 3 !== 0 || dy < 4) {
        p.fillRect(sunX - span, sunY + dy, span * 2, 1);
      }
    }

    // Drifting pixel clouds
    p.fillStyle = "rgba(255, 224, 180, 0.28)";
    for (let c = 0; c < 4; c++) {
      const cx = Math.floor(((t * (4 + c * 2) + c * 90) % (pw + 60)) - 30);
      const cy = 20 + c * 11;
      p.fillRect(cx, cy, 28, 3);
      p.fillRect(cx + 5, cy - 2, 16, 2);
    }

    // Distant Beijing-Baghdad silhouette skyline (towers + domes + minarets)
    p.fillStyle = "#181028";
    p.fillRect(0, 108, pw, 72);
    // Grand central dome
    for (let dy = -22; dy <= 0; dy++) {
      const r = Math.floor(Math.sqrt(484 - dy * dy));
      p.fillRect(160 - r, 108 + dy, r * 2, 1);
    }
    p.fillStyle = "#f5b041";
    p.fillRect(159, 80, 2, 6);
    p.fillRect(158, 82, 4, 1);

    // Flanking minarets & modernist skyline blocks
    const blocks = [
      [14, 72, 22, 38], [42, 82, 18, 28], [68, 66, 20, 44], [96, 86, 24, 24],
      [126, 76, 8, 34], [186, 76, 8, 34], [202, 84, 26, 26], [234, 68, 20, 42],
      [260, 78, 22, 32], [288, 70, 18, 40]
    ];
    p.fillStyle = "#130c22";
    for (const [bx, by, bw, bh] of blocks) {
      p.fillRect(bx, by, bw, bh);
      // Lit pixel windows
      p.fillStyle = "#f5b041";
      for (let wy = by + 4; wy < by + bh - 6; wy += 5) {
        for (let wx = bx + 3; wx < bx + bw - 4; wx += 4) {
          if (((wx * 7 + wy * 3 + Math.floor(t)) % 5) < 2) {
            p.fillRect(wx, wy, 2, 2);
          }
        }
      }
      p.fillStyle = "#130c22";
    }

    // Foreground reflecting plaza + 11 faction banners fluttering
    p.fillStyle = "#0c0716";
    p.fillRect(0, 128, pw, 52);
    const bannerColors = ["#e74c3c", "#f39c12", "#2ecc71", "#3498db", "#9b59b6", "#1abc9c", "#e67e22", "#e84393", "#00cec9", "#fdcb6e", "#d63031"];
    for (let i = 0; i < 11; i++) {
      const bx = 22 + i * 27;
      const wave = Math.round(Math.sin(t * 4 + i * 0.9));
      p.fillStyle = "#c8b896";
      p.fillRect(bx, 132, 2, 34);
      p.fillStyle = bannerColors[i];
      p.fillRect(bx + 2, 134, 9, 12);
      p.fillRect(bx + 11, 135 + wave, 5, 10);
    }

    // Crisp HUD bar at bottom
    p.fillStyle = "#090512";
    p.fillRect(0, 168, pw, 12);
    p.fillStyle = "#f5b041";
    p.fillRect(4, 171, Math.max(8, Math.floor((pw - 8) * tel.progress)), 5);

    ctx.save();
    ctx.imageSmoothingEnabled = false;
    ctx.drawImage(off16, 0, 0, w, h);
    ctx.restore();
  },

  /** 20. The Common Well — 4-Color Dot-Matrix Game Boy LCD Pixel Art */
  common_well_gb_lcd(ctx, w, h, t, tel) {
    const pw = 160;
    const ph = 144;
    offGB = ensureOffscreen(offGB, pw, ph);
    const p = offGB.getContext("2d");
    p.imageSmoothingEnabled = false;

    // Classic 4-shade DMG-01 olive palette
    const C0 = "#9bbc0f"; // lightest LCD
    const C1 = "#8bac0f"; // mid-light
    const C2 = "#306230"; // mid-dark
    const C3 = "#0f380f"; // darkest ink

    p.fillStyle = C0;
    p.fillRect(0, 0, pw, ph);

    // Dithered dry-week sun & horizon hills
    p.fillStyle = C1;
    for (let y = 0; y < 56; y += 2) {
      for (let x = (y % 4 === 0 ? 0 : 1); x < pw; x += 2) {
        if (y > 30) p.fillRect(x, y, 1, 1);
      }
    }
    // Scorching pixel sun
    p.fillStyle = C2;
    p.fillRect(126, 12, 16, 16);
    p.fillStyle = C0;
    p.fillRect(128, 14, 12, 12);

    // Rolling pixel village hills
    p.fillStyle = C1;
    p.fillRect(0, 56, pw, 22);
    p.fillStyle = C2;
    for (let x = 0; x < pw; x++) {
      const hy = 56 - Math.round(Math.sin(x * 0.045) * 6 + Math.cos(x * 0.09) * 3);
      p.fillRect(x, hy, 1, 80 - hy);
    }

    // Village cottages in background
    for (const hx of [14, 34, 114, 134]) {
      p.fillStyle = C3;
      p.fillRect(hx, 64, 14, 10);
      p.fillRect(hx - 2, 62, 18, 2);
      p.fillRect(hx + 2, 60, 10, 2);
      p.fillStyle = C0;
      p.fillRect(hx + 3, 67, 3, 3);
      p.fillRect(hx + 8, 67, 3, 3);
    }

    // Courtyard ground
    p.fillStyle = C1;
    p.fillRect(0, 76, pw, 68);
    p.fillStyle = C2;
    p.fillRect(0, 76, pw, 2);

    // Central stone village well & timber pulley frame
    const wx = 60;
    const wy = 84;
    // Posts & gabled roof
    p.fillStyle = C3;
    p.fillRect(wx + 2, wy - 28, 3, 30);
    p.fillRect(wx + 35, wy - 28, 3, 30);
    p.fillRect(wx - 4, wy - 32, 48, 5);
    p.fillRect(wx + 2, wy - 36, 36, 4);
    p.fillRect(wx + 10, wy - 39, 20, 3);

    // Rope & animated bucket bobbing
    const bob = Math.round(Math.sin(t * 2.2) * 5);
    p.fillStyle = C3;
    p.fillRect(wx + 19, wy - 27, 2, 18 + bob);
    p.fillRect(wx + 15, wy - 9 + bob, 10, 7);
    p.fillStyle = C0;
    p.fillRect(wx + 17, wy - 7 + bob, 6, 3);

    // Stone well wall with brick pattern
    p.fillStyle = C3;
    p.fillRect(wx, wy, 40, 24);
    p.fillStyle = C0;
    for (let ry = 0; ry < 3; ry++) {
      for (let rx = 0; rx < 4; rx++) {
        p.fillRect(wx + 2 + rx * 9 + (ry % 2) * 3, wy + 2 + ry * 7, 7, 5);
      }
    }

    // Cistern cross-section water gauge driven by storyworld valence
    const waterPct = Math.max(0.12, Math.min(0.95, 0.55 + tel.valence * 0.38 - tel.turn * 0.02));
    p.fillStyle = C3;
    p.fillRect(8, 114, 144, 22);
    p.fillStyle = C0;
    p.fillRect(10, 116, 140, 18);
    const fillW = Math.floor(136 * waterPct);
    p.fillStyle = C2;
    p.fillRect(12, 118, fillW, 14);
    // Animated water surface pixels
    p.fillStyle = C1;
    for (let x = 0; x < fillW; x += 4) {
      const wyOff = ((Math.floor(t * 4) + x) % 2);
      p.fillRect(12 + x, 118 + wyOff, 2, 2);
    }

    // Two tiny pixel villagers waiting by the well
    for (const [vx, dir] of [[36, 1], [114, -1]]) {
      const step = Math.round(Math.sin(t * 3 + vx) * 1);
      p.fillStyle = C3;
      p.fillRect(vx, 88 + step, 6, 6); // head
      p.fillRect(vx - 1, 94 + step, 8, 9); // torso
      p.fillRect(vx, 103, 2, 5); // leg
      p.fillRect(vx + 4, 103, 2, 5); // leg
      // water jug
      p.fillStyle = C2;
      p.fillRect(vx + (dir > 0 ? 7 : -5), 97, 4, 6);
    }

    ctx.save();
    ctx.imageSmoothingEnabled = false;
    ctx.drawImage(offGB, 0, 0, w, h);
    // Subtle authentic dot-matrix pixel grid lines
    ctx.fillStyle = "rgba(15, 56, 15, 0.09)";
    const cellX = w / pw;
    const cellY = h / ph;
    if (cellX >= 3) {
      for (let x = 0; x < w; x += cellX) ctx.fillRect(Math.floor(x), 0, 1, h);
      for (let y = 0; y < h; y += cellY) ctx.fillRect(0, Math.floor(y), w, 1);
    }
    ctx.restore();
  },
};
