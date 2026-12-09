/**
 * 6 Procedural Graph, Print, Triage, Mosaic, 3D Wireframe, and Cartography Renderers:
 *  13. hamlet_constellation   — Celestial Elsinore belief constellation (11 actors + rumor arcs)
 *  14. fifth_testimony_riso   — Two-tone misregistered coral/indigo Risograph halftone print
 *  16. gaza_triage_editorial  — Brutalist Swiss documentary grid + live animated ECG triage monitor
 *  17. ottoman_iznik_mosaic   — Procedural 8-fold Islamic girih Iznik ceramic star tessellation
 *  18. flm_wireframe_3d       — Real-time perspective-projected 3D wireframe polyhedral cosmology
 *  19. robert_war_map         — Parchment topographic campaign map with rotating compass rose
 */

export const ANALYTICAL_RENDERERS = {
  /** 13. Hamlet: Court of Elsinore — Celestial Belief Constellation */
  hamlet_constellation(ctx, w, h, t, tel) {
    const bg = ctx.createRadialGradient(w * 0.5, h * 0.5, 10, w * 0.5, h * 0.5, w * 0.7);
    bg.addColorStop(0, "#101a38");
    bg.addColorStop(1, "#050814");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, w, h);

    // Subtle astrolabe orbital rings
    const cx = w * 0.5;
    const cy = h * 0.5;
    ctx.strokeStyle = "rgba(136, 192, 255, 0.14)";
    ctx.lineWidth = 1;
    for (const r of [0.22, 0.36, 0.48]) {
      ctx.beginPath();
      ctx.ellipse(cx, cy, w * r, h * r * 0.85, 0, 0, Math.PI * 2);
      ctx.stroke();
    }

    // Starfield dust
    ctx.fillStyle = "rgba(234, 241, 255, 0.35)";
    for (let i = 0; i < 45; i++) {
      const sx = (i * 97 + 19) % w;
      const sy = (i * 59 + 11) % h;
      ctx.fillRect(sx, sy, 1.3, 1.3);
    }

    // Place up to 11 Elsinore actors around dual orbits
    const chars = tel.characters.length ? tel.characters : Array.from({ length: 11 }, (_, i) => ({ name: `Actor ${i + 1}`, valence: Math.sin(i), intensity: 0.4 }));
    const nodes = chars.slice(0, 11).map((ch, i) => {
      const ang = (i / Math.min(11, chars.length)) * Math.PI * 2 + t * 0.08;
      const rx = w * (i % 2 === 0 ? 0.36 : 0.24);
      const ry = h * (i % 2 === 0 ? 0.37 : 0.25);
      return {
        x: cx + Math.cos(ang) * rx,
        y: cy + Math.sin(ang) * ry,
        name: ch.name,
        valence: ch.valence,
      };
    });

    // Rumor & pValue arcs between actors
    for (let i = 0; i < nodes.length; i++) {
      const a = nodes[i];
      const b = nodes[(i + 3) % nodes.length];
      const trust = (a.valence + b.valence) * 0.5;
      ctx.strokeStyle = trust >= 0 ? "rgba(136, 192, 255, 0.32)" : "rgba(232, 110, 125, 0.35)";
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.moveTo(a.x, a.y);
      ctx.quadraticCurveTo(cx, cy, b.x, b.y);
      ctx.stroke();
    }

    // Actor star nodes
    ctx.font = "600 9px Georgia, serif";
    for (const n of nodes) {
      const glow = ctx.createRadialGradient(n.x, n.y, 1, n.x, n.y, 14);
      glow.addColorStop(0, n.valence >= 0 ? "rgba(232, 194, 109, 0.9)" : "rgba(136, 192, 255, 0.9)");
      glow.addColorStop(1, "rgba(136, 192, 255, 0)");
      ctx.fillStyle = glow;
      ctx.beginPath();
      ctx.arc(n.x, n.y, 14, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(n.x, n.y, 3.2, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "rgba(234, 241, 255, 0.85)";
      ctx.fillText(n.name.slice(0, 12), n.x + 7, n.y + 3);
    }
  },

  /** 14. The Fifth Testimony — Two-Tone Misregistered Risograph Halftone Print */
  fifth_testimony_riso(ctx, w, h, t, tel) {
    // Warm cream uncoated riso paper
    ctx.fillStyle = "#f4ede1";
    ctx.fillRect(0, 0, w, h);

    // Subtle paper grain dots
    ctx.fillStyle = "rgba(29, 53, 133, 0.05)";
    for (let y = 8; y < h; y += 12) {
      for (let x = 8; x < w; x += 12) {
        ctx.fillRect(x, y, 1.5, 1.5);
      }
    }

    // Layer 1: Fluorescent Indigo halftone circle & mirrored border-stone
    const cx = w * 0.5;
    const cy = h * 0.5;
    const shiftX = Math.sin(t * 0.9) * 5;
    const shiftY = Math.cos(t * 0.7) * 3;

    ctx.fillStyle = "rgba(29, 53, 133, 0.85)";
    for (let y = 18; y < h - 18; y += 10) {
      for (let x = 18; x < w - 18; x += 10) {
        const d = Math.hypot(x - (cx - 28), y - cy);
        if (d < Math.min(w, h) * 0.36) {
          const r = Math.max(0.8, (1 - d / (Math.min(w, h) * 0.38)) * 4.2);
          ctx.beginPath();
          ctx.arc(x, y, r, 0, Math.PI * 2);
          ctx.fill();
        }
      }
    }

    // Layer 2: Misregistered Coral-Red overprint halftone
    ctx.save();
    ctx.globalCompositeOperation = "multiply";
    ctx.fillStyle = "rgba(232, 69, 88, 0.82)";
    for (let y = 20; y < h - 16; y += 10) {
      for (let x = 20; x < w - 16; x += 10) {
        const d = Math.hypot(x - (cx + 28 + shiftX), y - (cy + shiftY));
        if (d < Math.min(w, h) * 0.34) {
          const r = Math.max(0.8, (1 - d / (Math.min(w, h) * 0.36)) * 4.0);
          ctx.beginPath();
          ctx.arc(x + 3, y + 2, r, 0, Math.PI * 2);
          ctx.fill();
        }
      }
    }
    ctx.restore();

    // Mirrored border-stone geometric prism outline
    ctx.strokeStyle = "#1d3585";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.moveTo(cx, cy - 58);
    ctx.lineTo(cx + 68, cy);
    ctx.lineTo(cx, cy + 58);
    ctx.lineTo(cx - 68, cy);
    ctx.closePath();
    ctx.stroke();

    // Forensic print stamp
    ctx.strokeStyle = "#e84558";
    ctx.lineWidth = 2;
    ctx.strokeRect(18, 18, 178, 30);
    ctx.fillStyle = "#e84558";
    ctx.font = "700 11px monospace";
    ctx.fillText(`EXHIBIT #${String(tel.turn).padStart(2, "0")} · P2-TESTIMONY`, 28, 37);
  },

  /** 16. Doctor in Gaza — Brutalist Swiss Documentary & Live ECG Triage Canvas */
  gaza_triage_editorial(ctx, w, h, t, tel) {
    ctx.fillStyle = "#101113";
    ctx.fillRect(0, 0, w, h);

    // Stark Swiss architectural grid lines
    ctx.strokeStyle = "rgba(244, 244, 242, 0.10)";
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(w * 0.66, 0); ctx.lineTo(w * 0.66, h);
    ctx.moveTo(0, h * 0.24); ctx.lineTo(w, h * 0.24);
    ctx.moveTo(0, h * 0.78); ctx.lineTo(w, h * 0.78);
    ctx.stroke();

    // Top documentary banner
    ctx.fillStyle = "#ff3b30";
    ctx.fillRect(16, 14, 10, 10);
    ctx.fillStyle = "#f4f4f2";
    ctx.font = "700 12px monospace";
    ctx.fillText(`TRIAGE WARD · SHIFT TURN ${String(tel.turn).padStart(2, "0")}`, 34, 23);
    ctx.fillStyle = "#f5b841";
    ctx.fillText(`GEN RESERVE: ${Math.max(12, Math.round(88 - tel.turn * 1.4))}%`, w * 0.68 + 12, 23);

    // Real-time animated cardiac ECG monitor waveform
    const ecgW = w * 0.62;
    const baseY = h * 0.54;
    ctx.save();
    ctx.strokeStyle = "#ff3b30";
    ctx.shadowColor = "rgba(255, 59, 48, 0.7)";
    ctx.shadowBlur = 8;
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    const sweepX = ((t * 140) % ecgW) + 16;
    for (let i = 0; i < ecgW; i += 2) {
      const x = 16 + i;
      const phase = ((i * 0.045 - t * 2.2) % 1 + 1) % 1;
      let yOff = 0;
      if (phase > 0.10 && phase < 0.16) yOff = -6 * Math.sin(((phase - 0.10) / 0.06) * Math.PI);
      else if (phase > 0.22 && phase < 0.26) yOff = 10;
      else if (phase >= 0.26 && phase < 0.31) yOff = -44 * (1 + tel.tension * 0.35);
      else if (phase >= 0.31 && phase < 0.35) yOff = 18;
      else if (phase > 0.45 && phase < 0.56) yOff = -11 * Math.sin(((phase - 0.45) / 0.11) * Math.PI);
      if (i === 0) ctx.moveTo(x, baseY + yOff);
      else ctx.lineTo(x, baseY + yOff);
    }
    ctx.stroke();
    // Bright sweep head dot
    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.arc(sweepX, baseY, 3, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();

    // Right column: stark brutalist stat bars
    const bx = w * 0.68 + 12;
    const bw = w * 0.28;
    const bars = [
      { label: "CLINICAL RESILIENCE", val: (tel.valence + 1) * 0.5, col: "#f5b841" },
      { label: "TRIAGE LOAD", val: tel.tension, col: "#ff3b30" },
      { label: "SHIFT PROGRESS", val: tel.progress, col: "#f4f4f2" },
    ];
    ctx.font = "600 9px monospace";
    bars.forEach((b, idx) => {
      const by = h * 0.32 + idx * 34;
      ctx.fillStyle = "#989ca6";
      ctx.fillText(b.label, bx, by);
      ctx.fillStyle = "#262930";
      ctx.fillRect(bx, by + 6, bw, 8);
      ctx.fillStyle = b.col;
      ctx.fillRect(bx, by + 6, Math.max(4, bw * Math.min(1, Math.max(0.05, b.val))), 8);
    });
  },

  /** 17. The Qadi's Dilemma — Procedural 8-Fold Iznik Turquoise & Gold Mosaic */
  ottoman_iznik_mosaic(ctx, w, h, t, tel) {
    ctx.fillStyle = "#081822";
    ctx.fillRect(0, 0, w, h);

    // Procedural 8-fold Islamic girih star-and-cross ceramic tile grid
    const tile = 54;
    const cols = Math.ceil(w / tile) + 1;
    const rows = Math.ceil(h / tile) + 1;

    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const cx = c * tile;
        const cy = r * tile;
        const pulse = 0.5 + 0.5 * Math.sin(t * 1.1 + (c + r) * 0.6 + tel.valence * 2);

        // 8-pointed Khatam star (two overlapping rotated squares)
        ctx.save();
        ctx.translate(cx, cy);
        const s = tile * 0.34;
        ctx.fillStyle = `rgba(57, 192, 195, ${0.18 + pulse * 0.22})`;
        ctx.strokeStyle = `rgba(232, 185, 84, ${0.55 + pulse * 0.25})`;
        ctx.lineWidth = 1.4;
        for (const rot of [0, Math.PI / 4]) {
          ctx.save();
          ctx.rotate(rot + Math.sin(t * 0.3) * 0.04);
          ctx.fillRect(-s / 2, -s / 2, s, s);
          ctx.strokeRect(-s / 2, -s / 2, s, s);
          ctx.restore();
        }
        // Central gold glaze bead
        ctx.fillStyle = "#e8b954";
        ctx.beginPath();
        ctx.arc(0, 0, 2.5, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      }
    }

    // Subtle Bosphorus minaret & dome skyline band at bottom
    ctx.fillStyle = "rgba(6, 18, 26, 0.84)";
    ctx.fillRect(0, h * 0.78, w, h * 0.22);
    ctx.beginPath();
    ctx.arc(w * 0.5, h * 0.78, 34, Math.PI, 0);
    ctx.fill();
    ctx.fillRect(w * 0.5 - 52, h * 0.58, 5, h * 0.2);
    ctx.fillRect(w * 0.5 + 47, h * 0.58, 5, h * 0.2);
  },

  /** 18. First and Last Men — Real-Time 3D Wireframe Polyhedral Cosmology */
  flm_wireframe_3d(ctx, w, h, t, tel) {
    ctx.fillStyle = "#050612";
    ctx.fillRect(0, 0, w, h);

    // Perspective horizon grid
    const horizonY = h * 0.68;
    ctx.strokeStyle = "rgba(94, 242, 255, 0.16)";
    ctx.lineWidth = 1;
    for (let i = -8; i <= 8; i++) {
      ctx.beginPath();
      ctx.moveTo(w * 0.5 + i * 24, horizonY);
      ctx.lineTo(w * 0.5 + i * 110, h);
      ctx.stroke();
    }
    for (let k = 1; k <= 6; k++) {
      const y = horizonY + ((k * k) / 36) * (h - horizonY);
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(w, y);
      ctx.stroke();
    }

    // Project 3D rotating octahedron + nested cube + orbital rings
    const cx = w * 0.5;
    const cy = h * 0.44;
    const scale = Math.min(w, h) * 0.34;
    const rotY = t * 0.55;
    const rotX = t * 0.32 + tel.valence * 0.4;

    function project([x, y, z]) {
      // Rotate Y
      const x1 = x * Math.cos(rotY) - z * Math.sin(rotY);
      const z1 = x * Math.sin(rotY) + z * Math.cos(rotY);
      // Rotate X
      const y2 = y * Math.cos(rotX) - z1 * Math.sin(rotX);
      const z2 = y * Math.sin(rotX) + z1 * Math.cos(rotX);
      const d = 3.2 / (3.2 + z2);
      return [cx + x1 * scale * d, cy + y2 * scale * d];
    }

    const octVerts = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]];
    const octEdges = [
      [0, 2], [0, 3], [0, 4], [0, 5],
      [1, 2], [1, 3], [1, 4], [1, 5],
      [2, 4], [4, 3], [3, 5], [5, 2],
    ];

    ctx.save();
    ctx.shadowColor = "#5ef2ff";
    ctx.shadowBlur = 10;
    ctx.strokeStyle = "#5ef2ff";
    ctx.lineWidth = 1.6;
    for (const [a, b] of octEdges) {
      const p1 = project(octVerts[a]);
      const p2 = project(octVerts[b]);
      ctx.beginPath();
      ctx.moveTo(p1[0], p1[1]);
      ctx.lineTo(p2[0], p2[1]);
      ctx.stroke();
    }

    // Rotating 3D equatorial planetary ring
    ctx.strokeStyle = "#b975ff";
    ctx.shadowColor = "#b975ff";
    ctx.lineWidth = 1.3;
    ctx.beginPath();
    for (let i = 0; i <= 48; i++) {
      const a = (i / 48) * Math.PI * 2;
      const pt = project([Math.cos(a) * 1.45, Math.sin(a * 2) * 0.14, Math.sin(a) * 1.45]);
      if (i === 0) ctx.moveTo(pt[0], pt[1]);
      else ctx.lineTo(pt[0], pt[1]);
    }
    ctx.stroke();
    ctx.restore();

    ctx.fillStyle = "rgba(94, 242, 255, 0.82)";
    ctx.font = "600 10px monospace";
    ctx.fillText(`EPOCH MANIFOLD · VECTOR 3D · TURN ${tel.turn} / 129`, 16, 22);
  },

  /** 19. Robert of St. Albans — Parchment Tactical Cartography Campaign Map */
  robert_war_map(ctx, w, h, t, tel) {
    // Aged parchment gradient
    const bg = ctx.createRadialGradient(w * 0.5, h * 0.5, 20, w * 0.5, h * 0.5, w * 0.72);
    bg.addColorStop(0, "#3b2c1d");
    bg.addColorStop(1, "#1e160e");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, w, h);

    // Topographic elevation contour curves
    ctx.strokeStyle = "rgba(217, 155, 67, 0.22)";
    ctx.lineWidth = 1.1;
    for (let k = 0; k < 7; k++) {
      ctx.beginPath();
      for (let x = 0; x <= w; x += 12) {
        const y = h * (0.2 + k * 0.11) + Math.sin(x * 0.015 + k) * 14 + Math.cos(x * 0.03 - k * 0.7) * 6;
        if (x === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();
    }

    // Inked Levant campaign trail with dashed marching line
    const stops = [
      { x: w * 0.14, y: h * 0.66, name: "ACRE" },
      { x: w * 0.36, y: h * 0.44, name: "JERUSALEM" },
      { x: w * 0.62, y: h * 0.52, name: "KERAK" },
      { x: w * 0.84, y: h * 0.34, name: "DAMASCUS" },
    ];
    ctx.save();
    ctx.setLineDash([6, 5]);
    ctx.lineDashOffset = -t * 14;
    ctx.strokeStyle = "#d99b43";
    ctx.lineWidth = 2;
    ctx.beginPath();
    stops.forEach((s, i) => (i === 0 ? ctx.moveTo(s.x, s.y) : ctx.lineTo(s.x, s.y)));
    ctx.stroke();
    ctx.restore();

    // Wax-seal campaign pins
    ctx.font = "700 10px Georgia, serif";
    stops.forEach((s, i) => {
      ctx.fillStyle = i % 2 === 0 ? "#9e2b25" : "#d99b43";
      ctx.beginPath();
      ctx.arc(s.x, s.y, 6, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = "#f5ead6";
      ctx.lineWidth = 1.2;
      ctx.stroke();
      ctx.fillStyle = "#f5ead6";
      ctx.fillText(s.name, s.x - 18, s.y - 11);
    });

    // Animated brass compass rose in bottom-right
    const rx = w - 54;
    const ry = h - 50;
    ctx.save();
    ctx.translate(rx, ry);
    ctx.strokeStyle = "rgba(217, 155, 67, 0.75)";
    ctx.lineWidth = 1.4;
    ctx.beginPath();
    ctx.arc(0, 0, 26, 0, Math.PI * 2);
    ctx.stroke();
    ctx.rotate(Math.sin(t * 0.7) * 0.25 + tel.valence * 0.6);
    for (let i = 0; i < 8; i++) {
      const a = (i * Math.PI) / 4;
      const len = i % 2 === 0 ? 24 : 13;
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.lineTo(Math.cos(a) * len, Math.sin(a) * len);
      ctx.stroke();
    }
    ctx.restore();
  },
};
