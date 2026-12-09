/**
 * 6 Pre-Rendered AI-Illustrated Storyworld Stage Renderers.
 * Each loads its bespoke 1280x720 pre-rendered WebP plate and layers real-time
 * state-reactive canvas lighting, particles, framing, and mood shifts driven by SweepWeave telemetry.
 */

const imageCache = new Map();

function getPlate(src) {
  if (!src) return null;
  if (!imageCache.has(src)) {
    const img = new Image();
    img.decoding = "async";
    img.src = src;
    imageCache.set(src, img);
  }
  const img = imageCache.get(src);
  return img.complete && img.naturalWidth > 0 ? img : null;
}

function drawCover(ctx, img, w, h, zoom = 1.0, panX = 0, panY = 0) {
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
  const dx = (w - dw) / 2 + panX;
  const dy = (h - dh) / 2 + panY;
  ctx.drawImage(img, dx, dy, dw, dh);
}

export const PRERENDERED_RENDERERS = {
  /** 2. Camelot's Reckoning — Gilded Illuminated Manuscript */
  camelot_illuminated(ctx, w, h, t, tel, meta) {
    ctx.fillStyle = "#140f0a";
    ctx.fillRect(0, 0, w, h);
    const img = getPlate(meta.artAsset);
    if (img) {
      drawCover(ctx, img, w, h, 1.03 + Math.sin(t * 0.25) * 0.015, Math.sin(t * 0.18) * 6, Math.cos(t * 0.14) * 4);
    }
    // Warm candle flicker & gold leaf vignette
    const flicker = 0.14 + Math.sin(t * 6.3) * 0.025 + Math.sin(t * 11.7) * 0.015;
    const rad = ctx.createRadialGradient(w * 0.5, h * 0.45, h * 0.1, w * 0.5, h * 0.5, w * 0.72);
    rad.addColorStop(0, `rgba(255, 215, 130, ${flicker})`);
    rad.addColorStop(0.65, "rgba(24, 15, 8, 0.22)");
    rad.addColorStop(1, "rgba(12, 8, 5, 0.78)");
    ctx.fillStyle = rad;
    ctx.fillRect(0, 0, w, h);

    // Floating illuminated gold-leaf motes
    for (let i = 0; i < 34; i++) {
      const x = ((i * 97 + t * (10 + (i % 5) * 3)) % (w + 40)) - 20;
      const y = ((i * 53 - t * (14 + (i % 4) * 5)) % h + h) % h;
      const r = 1 + (i % 3) * 0.7;
      ctx.fillStyle = `rgba(245, 208, 112, ${0.25 + 0.4 * Math.abs(Math.sin(t * 1.4 + i))})`;
      ctx.beginPath();
      ctx.arc(x, y, r, 0, Math.PI * 2);
      ctx.fill();
    }

    // Illuminated double gold filigree frame
    ctx.strokeStyle = "rgba(216, 173, 82, 0.75)";
    ctx.lineWidth = 2;
    ctx.strokeRect(10, 10, w - 20, h - 20);
    ctx.strokeStyle = "rgba(143, 36, 36, 0.65)";
    ctx.lineWidth = 1;
    ctx.strokeRect(16, 16, w - 32, h - 32);

    // Corner heraldic medallions
    for (const [cx, cy] of [[16, 16], [w - 16, 16], [16, h - 16], [w - 16, h - 16]]) {
      ctx.fillStyle = "#d8ad52";
      ctx.beginPath();
      ctx.arc(cx, cy, 4.5, 0, Math.PI * 2);
      ctx.fill();
    }
  },

  /** 5. The Cairo Directorate — Neo-Islamic Architectural Gouache */
  cairo_gouache(ctx, w, h, t, tel, meta) {
    ctx.fillStyle = "#19120b";
    ctx.fillRect(0, 0, w, h);
    const img = getPlate(meta.artAsset);
    if (img) {
      drawCover(ctx, img, w, h, 1.03, Math.cos(t * 0.2) * 5, Math.sin(t * 0.16) * 3);
    }
    // Rotating translucent brass astrolabe rings reacting to consensus valence
    const cx = w * 0.82;
    const cy = h * 0.28;
    const R = Math.min(w, h) * 0.21;
    ctx.save();
    ctx.translate(cx, cy);
    ctx.strokeStyle = "rgba(226, 169, 75, 0.55)";
    ctx.lineWidth = 1.4;
    ctx.beginPath();
    ctx.arc(0, 0, R, 0, Math.PI * 2);
    ctx.stroke();
    ctx.rotate(t * 0.18 + tel.valence * 1.4);
    ctx.strokeStyle = "rgba(47, 156, 149, 0.65)";
    ctx.beginPath();
    ctx.arc(0, 0, R * 0.74, 0, Math.PI * 2);
    ctx.stroke();
    for (let i = 0; i < 8; i++) {
      const a = (i * Math.PI) / 4;
      ctx.beginPath();
      ctx.moveTo(Math.cos(a) * R * 0.3, Math.sin(a) * R * 0.3);
      ctx.lineTo(Math.cos(a) * R, Math.sin(a) * R);
      ctx.stroke();
    }
    ctx.restore();

    // Warm golden sunbeam sweep
    const beam = ctx.createLinearGradient(0, 0, w * 0.7, h);
    beam.addColorStop(0, `rgba(255, 212, 130, ${0.14 + Math.sin(t * 0.7) * 0.04})`);
    beam.addColorStop(0.55, "rgba(255, 212, 130, 0)");
    beam.addColorStop(1, "rgba(18, 12, 7, 0.55)");
    ctx.fillStyle = beam;
    ctx.fillRect(0, 0, w, h);
  },

  /** 8. Reservoir Dogs — 35mm Anamorphic Neo-Noir Film Still */
  reservoir_noir(ctx, w, h, t, tel, meta) {
    ctx.fillStyle = "#080707";
    ctx.fillRect(0, 0, w, h);
    const img = getPlate(meta.artAsset);
    if (img) {
      drawCover(ctx, img, w, h, 1.04 + tel.tension * 0.03, Math.sin(t * 0.3) * 4, 0);
    }
    // Suspicion crimson grading driven by tension
    const redAlpha = Math.min(0.32, 0.06 + tel.tension * 0.22);
    const grad = ctx.createLinearGradient(0, 0, w, h);
    grad.addColorStop(0, `rgba(180, 22, 22, ${redAlpha * 0.6})`);
    grad.addColorStop(0.5, "rgba(0,0,0,0.08)");
    grad.addColorStop(1, `rgba(140, 14, 18, ${redAlpha})`);
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, w, h);

    // Animated 35mm celluloid grain & dust scratches
    ctx.fillStyle = "rgba(255,245,235,0.08)";
    for (let i = 0; i < 90; i++) {
      const gx = (Math.sin(i * 12.9898 + Math.floor(t * 16) * 78.233) * 43758.5453) % 1;
      const gy = (Math.sin(i * 93.9898 + Math.floor(t * 16) * 19.13) * 23421.631) % 1;
      ctx.fillRect(Math.abs(gx) * w, Math.abs(gy) * h, 1.5, 1.5);
    }
    if (Math.sin(t * 3.7) > 0.88) {
      const sx = ((Math.floor(t * 7) * 137) % w);
      ctx.strokeStyle = "rgba(255,255,255,0.12)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(sx, 0);
      ctx.lineTo(sx + 2, h);
      ctx.stroke();
    }

    // 2.39:1 Anamorphic cinematic letterbox bars
    const bar = Math.max(18, Math.floor(h * 0.095));
    ctx.fillStyle = "#060505";
    ctx.fillRect(0, 0, w, bar);
    ctx.fillRect(0, h - bar, w, bar);
    ctx.fillStyle = "rgba(217, 54, 54, 0.7)";
    ctx.font = "600 10px monospace";
    ctx.fillText(`35MM ANAMORPHIC · REEL ${String(tel.turn).padStart(2, "0")} · TENSION ${Math.round(tel.tension * 100)}%`, 16, bar - 6);
  },

  /** 9. The Last Train Home — Twilight Anime Watercolor & Rain */
  last_train_watercolor(ctx, w, h, t, tel, meta) {
    ctx.fillStyle = "#120f22";
    ctx.fillRect(0, 0, w, h);
    const img = getPlate(meta.artAsset);
    if (img) {
      drawCover(ctx, img, w, h, 1.02, Math.sin(t * 0.15) * 3, 0);
    }
    // Soft twilight atmospheric haze
    const haze = ctx.createLinearGradient(0, 0, 0, h);
    haze.addColorStop(0, "rgba(29, 22, 61, 0.22)");
    haze.addColorStop(0.7, "rgba(246, 169, 110, 0.08)");
    haze.addColorStop(1, "rgba(15, 11, 30, 0.58)");
    ctx.fillStyle = haze;
    ctx.fillRect(0, 0, w, h);

    // Live slanting anime rain streaks
    ctx.strokeStyle = "rgba(220, 232, 255, 0.34)";
    ctx.lineWidth = 1.1;
    ctx.beginPath();
    for (let i = 0; i < 85; i++) {
      const rx = ((i * 73 + t * 90) % (w + 60)) - 30;
      const ry = ((i * 41 + t * (340 + (i % 5) * 40)) % (h + 40)) - 20;
      ctx.moveTo(rx, ry);
      ctx.lineTo(rx - 5, ry + 18 + (i % 3) * 5);
    }
    ctx.stroke();

    // Warm station lantern bokeh orbs
    for (let i = 0; i < 6; i++) {
      const bx = w * (0.14 + i * 0.15);
      const by = h * 0.22 + Math.sin(t + i) * 3;
      const g = ctx.createRadialGradient(bx, by, 1, bx, by, 26);
      g.addColorStop(0, "rgba(255, 205, 130, 0.28)");
      g.addColorStop(1, "rgba(255, 205, 130, 0)");
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(bx, by, 26, 0, Math.PI * 2);
      ctx.fill();
    }

    // Departure countdown pill
    const minsLeft = Math.max(0, 40 - (tel.turn - 1) * 6);
    ctx.fillStyle = "rgba(18, 14, 34, 0.78)";
    ctx.fillRect(w - 154, 14, 140, 26);
    ctx.strokeStyle = "rgba(246, 169, 110, 0.6)";
    ctx.strokeRect(w - 154, 14, 140, 26);
    ctx.fillStyle = "#f6a96e";
    ctx.font = "600 11px monospace";
    ctx.fillText(`LAST TRAIN: ${String(minsLeft).padStart(2, "0")} MIN`, w - 144, 31);
  },

  /** 11. The Hat That Held the Moon — Storybook Gouache & Fireflies */
  moon_hat_storybook(ctx, w, h, t, tel, meta) {
    ctx.fillStyle = "#0d1226";
    ctx.fillRect(0, 0, w, h);
    const img = getPlate(meta.artAsset);
    if (img) {
      drawCover(ctx, img, w, h, 1.03, Math.sin(t * 0.2) * 4, Math.cos(t * 0.15) * 3);
    }
    // Silver moonlight radial bloom
    const glow = ctx.createRadialGradient(w * 0.54, h * 0.55, 10, w * 0.54, h * 0.55, w * 0.55);
    glow.addColorStop(0, `rgba(244, 217, 140, ${0.14 + Math.sin(t * 1.3) * 0.05})`);
    glow.addColorStop(0.6, "rgba(142, 197, 252, 0.05)");
    glow.addColorStop(1, "rgba(10, 14, 32, 0.62)");
    ctx.fillStyle = glow;
    ctx.fillRect(0, 0, w, h);

    // Drifting golden fireflies
    for (let i = 0; i < 28; i++) {
      const fx = ((i * 89 + Math.sin(t * 0.7 + i) * 38) % w + w) % w;
      const fy = ((i * 61 + Math.cos(t * 0.5 + i * 1.3) * 26) % h + h) % h;
      const pulse = 0.35 + 0.65 * Math.abs(Math.sin(t * 2.1 + i * 0.9));
      const r = 1.6 + (i % 3) * 0.9;
      ctx.fillStyle = `rgba(255, 232, 150, ${pulse * 0.85})`;
      ctx.beginPath();
      ctx.arc(fx, fy, r, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = `rgba(255, 232, 150, ${pulse * 0.18})`;
      ctx.beginPath();
      ctx.arc(fx, fy, r * 4, 0, Math.PI * 2);
      ctx.fill();
    }
  },

  /** 12. Macbeth: Crown of Alba — Scottish Chiaroscuro Oil */
  macbeth_chiaroscuro(ctx, w, h, t, tel, meta) {
    ctx.fillStyle = "#100c0e";
    ctx.fillRect(0, 0, w, h);
    const img = getPlate(meta.artAsset);
    if (img) {
      drawCover(ctx, img, w, h, 1.04, Math.cos(t * 0.18) * 5, 0);
    }
    // Rolling highland mist bands
    for (let i = 0; i < 3; i++) {
      const mx = ((t * (14 + i * 7) + i * 240) % (w + 300)) - 150;
      const my = h * (0.62 + i * 0.12);
      const mist = ctx.createRadialGradient(mx, my, 10, mx, my, 180);
      mist.addColorStop(0, "rgba(215, 208, 224, 0.14)");
      mist.addColorStop(1, "rgba(215, 208, 224, 0)");
      ctx.fillStyle = mist;
      ctx.fillRect(0, h * 0.4, w, h * 0.6);
    }
    // Rising torch embers
    for (let i = 0; i < 24; i++) {
      const ex = w * 0.25 + ((i * 59 + Math.sin(t * 2 + i) * 24) % (w * 0.55));
      const ey = h - ((t * (32 + (i % 5) * 10) + i * 37) % (h * 0.85));
      ctx.fillStyle = i % 3 === 0 ? "rgba(255, 110, 48, 0.8)" : "rgba(255, 198, 92, 0.72)";
      ctx.fillRect(ex, ey, 2.2, 2.2);
    }
    // Deep dramatic oil vignette
    const vig = ctx.createRadialGradient(w * 0.5, h * 0.5, h * 0.18, w * 0.5, h * 0.5, w * 0.72);
    vig.addColorStop(0, "rgba(0,0,0,0)");
    vig.addColorStop(1, `rgba(18, 6, 8, ${0.58 + tel.tension * 0.2})`);
    ctx.fillStyle = vig;
    ctx.fillRect(0, 0, w, h);
  },
};
