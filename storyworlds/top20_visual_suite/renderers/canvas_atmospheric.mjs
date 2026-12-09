/**
 * 6 Real-Time Procedural 2D Atmospheric & Architectural Canvas Renderers:
 *   3. tideglass_lighthouse   — Coastal storm diorama with rotating volumetric beacon & waves
 *   4. glass_concordat_prism  — Cathedral leaded stained-glass & refracting heliostat rays
 *   6. relay_audit_crt        — Amber-phosphor CRT signal oscilloscope & register A/B/C diagnostics
 *   7. meridian_cyanotype     — Prussian-blue subsea fiber-optic architectural blueprint
 *  10. collatz_ukiyoe         — Sumi-e woodblock mountains, swaying vermilion lanterns & orbit arcs
 *  15. no_exit_artdeco        — Claustrophobic Art Deco brass sunburst & triangular gaze tension
 */

export const ATMOSPHERIC_RENDERERS = {
  /** 3. The Tideglass Signal — Procedural Storm Lighthouse Diorama */
  tideglass_lighthouse(ctx, w, h, t, tel) {
    // Storm sky gradient
    const sky = ctx.createLinearGradient(0, 0, 0, h * 0.72);
    sky.addColorStop(0, "#050d14");
    sky.addColorStop(0.55, "#0d2433");
    sky.addColorStop(1, "#193b4a");
    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, w, h);

    // Subtle moon behind storm clouds
    const mx = w * 0.22;
    const my = h * 0.24;
    const mg = ctx.createRadialGradient(mx, my, 4, mx, my, 64);
    mg.addColorStop(0, "rgba(220, 245, 240, 0.35)");
    mg.addColorStop(1, "rgba(220, 245, 240, 0)");
    ctx.fillStyle = mg;
    ctx.beginPath();
    ctx.arc(mx, my, 64, 0, Math.PI * 2);
    ctx.fill();

    // Volumetric rotating lighthouse beam (brightens with positive trust/valence)
    const lx = w * 0.72;
    const ly = h * 0.36;
    const sweepAngle = Math.sin(t * 0.85) * 0.65 - 0.1;
    const beamLen = w * 0.9;
    const beamAlpha = 0.22 + (tel.valence + 1) * 0.14;
    ctx.save();
    ctx.translate(lx, ly);
    ctx.rotate(sweepAngle);
    const bg = ctx.createLinearGradient(0, 0, -beamLen, 0);
    bg.addColorStop(0, `rgba(255, 224, 130, ${beamAlpha})`);
    bg.addColorStop(0.45, `rgba(94, 211, 198, ${beamAlpha * 0.45})`);
    bg.addColorStop(1, "rgba(94, 211, 198, 0)");
    ctx.fillStyle = bg;
    ctx.beginPath();
    ctx.moveTo(0, -4);
    ctx.lineTo(-beamLen, -h * 0.28);
    ctx.lineTo(-beamLen, h * 0.24);
    ctx.lineTo(0, 4);
    ctx.closePath();
    ctx.fill();
    ctx.restore();

    // Rocky headland & lighthouse tower silhouette
    ctx.fillStyle = "#08131b";
    ctx.beginPath();
    ctx.moveTo(w * 0.56, h * 0.74);
    ctx.lineTo(w * 0.66, h * 0.62);
    ctx.lineTo(w * 0.82, h * 0.60);
    ctx.lineTo(w, h * 0.68);
    ctx.lineTo(w, h);
    ctx.lineTo(w * 0.52, h);
    ctx.closePath();
    ctx.fill();

    // Lighthouse tower
    ctx.fillStyle = "#122938";
    ctx.beginPath();
    ctx.moveTo(lx - 13, h * 0.62);
    ctx.lineTo(lx - 7, ly + 8);
    ctx.lineTo(lx + 7, ly + 8);
    ctx.lineTo(lx + 14, h * 0.62);
    ctx.closePath();
    ctx.fill();
    // Lantern glass & glowing beacon core
    ctx.fillStyle = "#ffe596";
    ctx.fillRect(lx - 6, ly - 5, 12, 11);
    ctx.fillStyle = "#071017";
    ctx.beginPath();
    ctx.moveTo(lx - 10, ly - 5);
    ctx.lineTo(lx, ly - 15);
    ctx.lineTo(lx + 10, ly - 5);
    ctx.closePath();
    ctx.fill();

    // Multi-layered animated storm swells
    const waveColors = ["rgba(10, 32, 46, 0.92)", "rgba(15, 48, 66, 0.88)", "rgba(24, 72, 92, 0.82)", "rgba(8, 22, 32, 0.96)"];
    waveColors.forEach((col, layer) => {
      const baseY = h * (0.67 + layer * 0.085);
      const amp = 5 + layer * 3.5 + tel.tension * 5;
      const freq = 0.014 - layer * 0.002;
      const speed = (1.1 + layer * 0.45) * (layer % 2 === 0 ? 1 : -0.8);
      ctx.fillStyle = col;
      ctx.beginPath();
      ctx.moveTo(0, h);
      for (let x = 0; x <= w; x += 8) {
        const y = baseY + Math.sin(x * freq + t * speed + layer * 1.7) * amp + Math.cos(x * freq * 2.1 - t * speed * 0.7) * (amp * 0.35);
        ctx.lineTo(x, y);
      }
      ctx.lineTo(w, h);
      ctx.closePath();
      ctx.fill();

      // Sea foam highlight crest
      ctx.strokeStyle = "rgba(142, 232, 226, 0.24)";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      for (let x = 0; x <= w; x += 12) {
        const y = baseY + Math.sin(x * freq + t * speed + layer * 1.7) * amp;
        if (x === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();
    });

    // Driving coastal rain
    ctx.strokeStyle = "rgba(170, 225, 235, 0.26)";
    ctx.lineWidth = 1;
    ctx.beginPath();
    for (let i = 0; i < 65; i++) {
      const rx = ((i * 53 + t * 140) % (w + 40)) - 20;
      const ry = ((i * 37 + t * 320) % h);
      ctx.moveTo(rx, ry);
      ctx.lineTo(rx - 7, ry + 15);
    }
    ctx.stroke();
  },

  /** 4. The Glass Concordat — Cathedral Stained-Glass & Heliostat Prism */
  glass_concordat_prism(ctx, w, h, t, tel) {
    ctx.fillStyle = "#0b0e19";
    ctx.fillRect(0, 0, w, h);

    // Procedural leaded stained-glass rosette & lancet panes
    const cx = w * 0.5;
    const cy = h * 0.52;
    const rings = [0.16, 0.31, 0.48, 0.68];
    const palette = [
      [82, 210, 255], [190, 120, 255], [255, 196, 98],
      [88, 232, 180], [240, 102, 152], [116, 152, 255]
    ];

    // Background faceted stained-glass tessellation
    const cols = 12;
    const rows = 6;
    const cw = w / cols;
    const ch = h / rows;
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const idx = (r * 7 + c * 3 + tel.encHash) % palette.length;
        const [cr, cg, cb] = palette[idx];
        const lum = 0.14 + 0.16 * Math.sin(t * 0.9 + c * 0.7 + r * 1.1 + tel.valence * 2);
        ctx.fillStyle = `rgba(${cr}, ${cg}, ${cb}, ${lum})`;
        ctx.beginPath();
        const x0 = c * cw;
        const y0 = r * ch;
        ctx.moveTo(x0, y0);
        ctx.lineTo(x0 + cw, y0);
        ctx.lineTo(x0 + cw * 0.5, y0 + ch);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = "rgba(8, 10, 20, 0.85)";
        ctx.lineWidth = 2;
        ctx.stroke();

        const idx2 = (idx + 2) % palette.length;
        const [r2, g2, b2] = palette[idx2];
        ctx.fillStyle = `rgba(${r2}, ${g2}, ${b2}, ${lum * 0.85})`;
        ctx.beginPath();
        ctx.moveTo(x0 + cw, y0);
        ctx.lineTo(x0 + cw, y0 + ch);
        ctx.lineTo(x0 + cw * 0.5, y0 + ch);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
      }
    }

    // Central Heliostat Rose Window
    const maxR = Math.min(w, h) * 0.44;
    ctx.save();
    ctx.translate(cx, cy);
    for (let ringIdx = rings.length - 1; ringIdx >= 0; ringIdx--) {
      const rOuter = maxR * rings[ringIdx];
      const rInner = ringIdx === 0 ? 0 : maxR * rings[ringIdx - 1];
      const petals = 6 + ringIdx * 6;
      const rot = t * (ringIdx % 2 === 0 ? 0.08 : -0.06) + tel.valence * 0.5;
      for (let i = 0; i < petals; i++) {
        const a0 = rot + (i / petals) * Math.PI * 2;
        const a1 = rot + ((i + 1) / petals) * Math.PI * 2;
        const [pr, pg, pb] = palette[(i + ringIdx * 2) % palette.length];
        const glow = 0.28 + 0.25 * Math.sin(t * 1.4 + i + ringIdx);
        ctx.fillStyle = `rgba(${pr}, ${pg}, ${pb}, ${glow})`;
        ctx.beginPath();
        ctx.arc(0, 0, rOuter, a0, a1);
        ctx.arc(0, 0, rInner, a1, a0, true);
        ctx.closePath();
        ctx.fill();
        ctx.strokeStyle = "#080b16";
        ctx.lineWidth = 2.2;
        ctx.stroke();
      }
    }

    // Refracting spectral heliostat beams
    for (let i = 0; i < 5; i++) {
      const a = t * 0.25 + i * (Math.PI * 2 / 5);
      const [sr, sg, sb] = palette[i];
      const grad = ctx.createLinearGradient(0, 0, Math.cos(a) * w * 0.55, Math.sin(a) * h * 0.55);
      grad.addColorStop(0, `rgba(${sr}, ${sg}, ${sb}, 0.42)`);
      grad.addColorStop(1, `rgba(${sr}, ${sg}, ${sb}, 0)`);
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.lineTo(Math.cos(a - 0.08) * w * 0.6, Math.sin(a - 0.08) * h * 0.6);
      ctx.lineTo(Math.cos(a + 0.08) * w * 0.6, Math.sin(a + 0.08) * h * 0.6);
      ctx.closePath();
      ctx.fill();
    }
    ctx.restore();
  },

  /** 6. Relay Audit (SWL-01) — Amber-Phosphor CRT Signal Oscilloscope */
  relay_audit_crt(ctx, w, h, t, tel) {
    ctx.fillStyle = "#0b0803";
    ctx.fillRect(0, 0, w, h);

    // Subtle phosphor vignette
    const bg = ctx.createRadialGradient(w * 0.5, h * 0.5, 10, w * 0.5, h * 0.5, w * 0.65);
    bg.addColorStop(0, "rgba(255, 176, 40, 0.14)");
    bg.addColorStop(1, "rgba(0, 0, 0, 0.72)");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, w, h);

    // Graticule grid
    ctx.strokeStyle = "rgba(255, 179, 44, 0.14)";
    ctx.lineWidth = 1;
    for (let x = 0; x < w; x += 32) {
      ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke();
    }
    for (let y = 0; y < h; y += 28) {
      ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke();
    }

    // Channel 1: Carrier parity sine wave
    ctx.save();
    ctx.shadowColor = "#ffb32c";
    ctx.shadowBlur = 10;
    ctx.strokeStyle = "#ffc44d";
    ctx.lineWidth = 2;
    ctx.beginPath();
    for (let x = 0; x < w; x += 3) {
      const norm = x / w;
      const y = h * 0.36 + Math.sin(norm * 18 + t * 4.2) * (20 + tel.tension * 18) * Math.sin(norm * Math.PI);
      if (x === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    }
    ctx.stroke();

    // Channel 2: Square-wave binary register relay signal (A XOR B XOR C)
    ctx.strokeStyle = "#ff6a2e";
    ctx.shadowColor = "#ff5f2e";
    ctx.lineWidth = 1.8;
    ctx.beginPath();
    const bits = 16;
    const segW = w / bits;
    for (let i = 0; i < bits; i++) {
      const bit = ((tel.encHash >> (i % 8)) ^ Math.floor(t * 2 + i)) & 1;
      const y = h * 0.68 - bit * 26;
      const x0 = i * segW;
      if (i === 0) ctx.moveTo(x0, y);
      else ctx.lineTo(x0, y);
      ctx.lineTo(x0 + segW, y);
    }
    ctx.stroke();
    ctx.restore();

    // Register status badges
    ctx.fillStyle = "rgba(255, 179, 44, 0.85)";
    ctx.font = "600 11px monospace";
    const regA = (tel.encHash & 1) ? "1" : "0";
    const regB = (tel.encHash & 2) ? "1" : "0";
    const regC = (tel.encHash & 4) ? "1" : "0";
    ctx.fillText(`SWL-01 RELAY SCOPE  |  CH1: PARITY  |  CH2: DEDUP  |  OBS_HASH=${regA}${regB}${regC}  |  TURN ${tel.turn}`, 16, 22);

    // CRT scanlines
    ctx.fillStyle = "rgba(0, 0, 0, 0.28)";
    for (let y = 0; y < h; y += 3) {
      ctx.fillRect(0, y, w, 1);
    }
  },

  /** 7. Balance of Values: The 2027 Meridian — Prussian-Blue Cyanotype Blueprint */
  meridian_cyanotype(ctx, w, h, t, tel) {
    ctx.fillStyle = "#061933";
    ctx.fillRect(0, 0, w, h);

    // Fine blueprint grid (minor + major)
    ctx.strokeStyle = "rgba(123, 227, 255, 0.08)";
    ctx.lineWidth = 1;
    for (let x = 0; x < w; x += 20) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke(); }
    for (let y = 0; y < h; y += 20) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke(); }
    ctx.strokeStyle = "rgba(123, 227, 255, 0.18)";
    for (let x = 0; x < w; x += 100) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke(); }
    for (let y = 0; y < h; y += 100) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke(); }

    // Drafting border & latitude meridian arc
    ctx.strokeStyle = "rgba(123, 227, 255, 0.55)";
    ctx.lineWidth = 1.5;
    ctx.strokeRect(12, 12, w - 24, h - 24);

    // Stylized Pacific-Indian Ocean node stations
    const nodes = [
      { label: "WEST COAST", x: w * 0.14, y: h * 0.34 },
      { label: "MANILA HUB", x: w * 0.44, y: h * 0.48 },
      { label: "SINGAPORE", x: w * 0.58, y: h * 0.64 },
      { label: "CHENNAI", x: w * 0.74, y: h * 0.52 },
      { label: "MOMBASA", x: w * 0.88, y: h * 0.68 },
      { label: "SHANGHAI", x: w * 0.49, y: h * 0.28 },
    ];
    const links = [[0, 1], [1, 2], [2, 3], [3, 4], [1, 5], [0, 5], [2, 5]];

    // Animated subsea fiber-optic cable arcs + telemetry packets
    for (let i = 0; i < links.length; i++) {
      const a = nodes[links[i][0]];
      const b = nodes[links[i][1]];
      const mx = (a.x + b.x) / 2;
      const my = (a.y + b.y) / 2 - 22 + (i % 2 === 0 ? -12 : 18);

      ctx.strokeStyle = i % 2 === 0 ? "rgba(123, 227, 255, 0.68)" : "rgba(247, 208, 96, 0.55)";
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.moveTo(a.x, a.y);
      ctx.quadraticCurveTo(mx, my, b.x, b.y);
      ctx.stroke();

      // Traveling telemetry packet dot
      const u = (t * (0.28 + i * 0.04) + i * 0.19) % 1;
      const px = (1 - u) * (1 - u) * a.x + 2 * (1 - u) * u * mx + u * u * b.x;
      const py = (1 - u) * (1 - u) * a.y + 2 * (1 - u) * u * my + u * u * b.y;
      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(px, py, 3, 0, Math.PI * 2);
      ctx.fill();
    }

    // Station crosshairs & technical labels
    ctx.font = "600 9px monospace";
    for (const n of nodes) {
      ctx.strokeStyle = "#7be3ff";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.arc(n.x, n.y, 6, 0, Math.PI * 2);
      ctx.stroke();
      ctx.fillStyle = "#f7d060";
      ctx.beginPath();
      ctx.arc(n.x, n.y, 2.5, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "rgba(232, 246, 255, 0.85)";
      ctx.fillText(n.label, n.x + 10, n.y + 3);
    }

    // Title block bottom-left
    ctx.fillStyle = "rgba(6, 21, 41, 0.85)";
    ctx.fillRect(20, h - 44, 250, 24);
    ctx.strokeStyle = "rgba(123, 227, 255, 0.55)";
    ctx.strokeRect(20, h - 44, 250, 24);
    ctx.fillStyle = "#7be3ff";
    ctx.fillText(`FIG 2027.M · SUBSEA TRUNK · TURN ${tel.turn} · BAL ${tel.valence.toFixed(2)}`, 28, h - 29);
  },

  /** 10. The Lantern Ledger — Sumi-e Ukiyo-e Woodblock & Swinging Paper Lanterns */
  collatz_ukiyoe(ctx, w, h, t, tel) {
    // Warm washi paper sky gradient
    const bg = ctx.createLinearGradient(0, 0, 0, h);
    bg.addColorStop(0, "#241914");
    bg.addColorStop(0.45, "#3b271c");
    bg.addColorStop(1, "#17110e");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, w, h);

    // Pale moon disc
    ctx.fillStyle = "rgba(246, 232, 200, 0.82)";
    ctx.beginPath();
    ctx.arc(w * 0.78, h * 0.25, 28, 0, Math.PI * 2);
    ctx.fill();

    // Layered sumi-e ink mountains
    const ridges = [
      { y: 0.56, amp: 24, col: "#291e1a", freq: 0.008 },
      { y: 0.68, amp: 18, col: "#1e1613", freq: 0.012 },
      { y: 0.80, amp: 12, col: "#120d0b", freq: 0.016 },
    ];
    ridges.forEach((rg, idx) => {
      ctx.fillStyle = rg.col;
      ctx.beginPath();
      ctx.moveTo(0, h);
      for (let x = 0; x <= w; x += 10) {
        const y = h * rg.y - Math.abs(Math.sin(x * rg.freq + idx * 2.1)) * rg.amp - Math.cos(x * rg.freq * 0.5) * 8;
        ctx.lineTo(x, y);
      }
      ctx.lineTo(w, h);
      ctx.closePath();
      ctx.fill();
    });

    // Collatz parity orbit calligraphy arcs (3n+1 vs n/2)
    ctx.strokeStyle = "rgba(234, 182, 97, 0.35)";
    ctx.lineWidth = 1.4;
    for (let i = 1; i <= 7; i++) {
      const r = 24 + i * 22;
      ctx.beginPath();
      ctx.arc(w * 0.5, h * 0.86, r, Math.PI + 0.15 + Math.sin(t * 0.4 + i) * 0.08, Math.PI * 2 - 0.15);
      ctx.stroke();
    }

    // Swinging glowing vermilion paper lanterns
    const lanterns = [0.22, 0.42, 0.62];
    lanterns.forEach((fx, i) => {
      const lx = w * fx;
      const sway = Math.sin(t * 1.4 + i * 1.5) * 9;
      const ly = h * (0.34 + (i % 2) * 0.11);
      // Hanging cord
      ctx.strokeStyle = "#0e0a08";
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(lx, 0);
      ctx.lineTo(lx + sway, ly - 22);
      ctx.stroke();

      // Warm lantern aura
      const aura = ctx.createRadialGradient(lx + sway, ly, 4, lx + sway, ly, 52);
      aura.addColorStop(0, "rgba(230, 83, 60, 0.55)");
      aura.addColorStop(1, "rgba(230, 83, 60, 0)");
      ctx.fillStyle = aura;
      ctx.beginPath();
      ctx.arc(lx + sway, ly, 52, 0, Math.PI * 2);
      ctx.fill();

      // Lantern body
      ctx.fillStyle = "#e6533c";
      ctx.beginPath();
      ctx.ellipse(lx + sway, ly, 15, 22, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = "#2b120d";
      ctx.lineWidth = 1.2;
      for (let ry = -12; ry <= 12; ry += 6) {
        ctx.beginPath();
        ctx.moveTo(lx + sway - 14, ly + ry);
        ctx.lineTo(lx + sway + 14, ly + ry);
        ctx.stroke();
      }
      ctx.fillStyle = "#140c0a";
      ctx.fillRect(lx + sway - 8, ly - 24, 16, 4);
      ctx.fillRect(lx + sway - 8, ly + 20, 16, 4);
    });

    // Vermilion Hanko seal stamp in corner
    ctx.fillStyle = "#c9382b";
    ctx.fillRect(w - 42, h - 42, 26, 26);
    ctx.strokeStyle = "#f5ebdc";
    ctx.lineWidth = 1.4;
    ctx.strokeRect(w - 39, h - 39, 20, 20);
    ctx.fillStyle = "#f5ebdc";
    ctx.font = "700 11px serif";
    ctx.fillText(String(tel.turn), w - 33, h - 25);
  },

  /** 15. No Exit — Art Deco Brass Sunburst & Triangular Gaze Parlor */
  no_exit_artdeco(ctx, w, h, t, tel) {
    ctx.fillStyle = "#120e08";
    ctx.fillRect(0, 0, w, h);

    // Repeating Art Deco geometric sunburst rays from ceiling gaslight
    const sx = w * 0.5;
    const sy = h * 0.14;
    ctx.save();
    for (let i = 0; i < 24; i++) {
      const a0 = (i / 24) * Math.PI + 0.01;
      const a1 = ((i + 0.45) / 24) * Math.PI;
      ctx.fillStyle = i % 2 === 0 ? "rgba(217, 169, 78, 0.08)" : "rgba(184, 74, 57, 0.05)";
      ctx.beginPath();
      ctx.moveTo(sx, sy);
      ctx.lineTo(sx + Math.cos(a0) * w, sy + Math.sin(a0) * w);
      ctx.lineTo(sx + Math.cos(a1) * w, sy + Math.sin(a1) * w);
      ctx.closePath();
      ctx.fill();
    }
    ctx.restore();

    // Nested stepped Deco brass frames (no windows, no doors)
    for (let k = 0; k < 3; k++) {
      const pad = 10 + k * 8;
      ctx.strokeStyle = k === 0 ? "rgba(217, 169, 78, 0.72)" : "rgba(217, 169, 78, 0.28)";
      ctx.lineWidth = k === 0 ? 2 : 1;
      ctx.strokeRect(pad, pad, w - pad * 2, h - pad * 2);
    }

    // Three condemned souls in triangular gaze tension
    const pts = [
      { x: w * 0.5, y: h * 0.28, label: tel.characters[0]?.name || "GARCIN" },
      { x: w * 0.26, y: h * 0.74, label: tel.characters[1]?.name || "INEZ" },
      { x: w * 0.74, y: h * 0.74, label: tel.characters[2]?.name || "ESTELLE" },
    ];
    // Pulsing gaze vectors
    for (let i = 0; i < 3; i++) {
      const a = pts[i];
      const b = pts[(i + 1) % 3];
      const pulse = 0.35 + 0.45 * Math.abs(Math.sin(t * 1.6 + i * 2.1));
      ctx.strokeStyle = `rgba(217, 169, 78, ${pulse})`;
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(a.x, a.y);
      ctx.lineTo(b.x, b.y);
      ctx.stroke();

      // Traveling gaze spark
      const u = (t * 0.45 + i * 0.33) % 1;
      ctx.fillStyle = "#f6ecd8";
      ctx.beginPath();
      ctx.arc(a.x + (b.x - a.x) * u, a.y + (b.y - a.y) * u, 3, 0, Math.PI * 2);
      ctx.fill();
    }

    // Deco diamond medallions for the 3 characters
    ctx.font = "600 10px Georgia, serif";
    for (const p of pts) {
      ctx.save();
      ctx.translate(p.x, p.y);
      ctx.rotate(Math.PI / 4);
      ctx.fillStyle = "#21190f";
      ctx.strokeStyle = "#d9a94e";
      ctx.lineWidth = 2;
      ctx.fillRect(-12, -12, 24, 24);
      ctx.strokeRect(-12, -12, 24, 24);
      ctx.restore();
      ctx.fillStyle = "#f6ecd8";
      ctx.textAlign = "center";
      ctx.fillText(p.label.toUpperCase().slice(0, 14), p.x, p.y + 30);
    }
    ctx.textAlign = "left";
  },
};
