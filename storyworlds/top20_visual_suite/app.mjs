import { TOP20_CATALOG } from "./catalog.mjs";
import { SweepWeaveEngine } from "./sweepweave_engine.mjs";
import { renderStyleFrame } from "./renderers/index.mjs";

const engine = new SweepWeaveEngine();
const worldCache = new Map();

let currentMeta = null;
let activeFilter = "All";
let stageRaf = null;
let galleryRaf = null;
let startTime = performance.now();

const els = {
  galleryView: document.getElementById("gallery-view"),
  playerView: document.getElementById("player-view"),
  filters: document.getElementById("style-filters"),
  grid: document.getElementById("gallery-grid"),
  backBtn: document.getElementById("btn-back-gallery"),
  prevBtn: document.getElementById("btn-prev-world"),
  nextBtn: document.getElementById("btn-next-world"),
  restartBtn: document.getElementById("btn-restart-world"),
  brandTitle: document.getElementById("brand-title"),
  brandSub: document.getElementById("brand-sub"),
  stageCanvas: document.getElementById("stage-canvas"),
  hudStyle: document.getElementById("hud-style"),
  hudTurn: document.getElementById("hud-turn"),
  encTitle: document.getElementById("encounter-title"),
  spoolBadge: document.getElementById("spool-badge"),
  reactionBox: document.getElementById("reaction-box"),
  encProse: document.getElementById("encounter-prose"),
  optionsList: document.getElementById("options-list"),
  endingBanner: document.getElementById("ending-banner"),
  endingText: document.getElementById("ending-summary"),
  styleNote: document.getElementById("style-note"),
  charInspector: document.getElementById("char-inspector"),
  historyList: document.getElementById("history-list"),
};

const galleryCanvases = new Map();

function defaultPreviewTelemetry(meta) {
  return {
    turn: 1,
    visitedCount: 3,
    totalEncounters: meta.encounters,
    progress: 0.38,
    valence: 0.18,
    tension: 0.42,
    isEnding: false,
    encounterId: meta.id,
    encounterTitle: meta.title,
    spoolName: meta.era,
    encHash: meta.rank * 37,
    p1Count: 4,
    p2Count: 2,
    characters: Array.from({ length: Math.min(11, meta.characters) }, (_, i) => ({
      id: `c${i}`,
      name: `Actor ${i + 1}`,
      valence: Math.sin(i * 1.1 + meta.rank) * 0.6,
      intensity: 0.5,
      properties: {},
    })),
    lastDeltas: [],
  };
}

function applyTheme(meta) {
  if (!meta) {
    document.body.removeAttribute("data-style");
    const root = document.documentElement.style;
    root.removeProperty("--bg");
    root.removeProperty("--surface");
    root.removeProperty("--accent");
    root.removeProperty("--accent2");
    root.removeProperty("--text");
    root.removeProperty("--muted");
    return;
  }
  document.body.setAttribute("data-style", meta.styleId);
  const root = document.documentElement.style;
  root.setProperty("--bg", meta.palette.bg);
  root.setProperty("--surface", meta.palette.surface);
  root.setProperty("--accent", meta.palette.accent);
  root.setProperty("--accent2", meta.palette.accent2);
  root.setProperty("--text", meta.palette.text);
  root.setProperty("--muted", meta.palette.muted);
}

function buildFilters() {
  const families = ["All", "Pre-Rendered", "Pixel Art", "2D Canvas", "Print & Vector", "3D Wireframe"];
  els.filters.innerHTML = "";
  for (const fam of families) {
    const count = fam === "All" ? TOP20_CATALOG.length : TOP20_CATALOG.filter((m) => m.styleFamily === fam).length;
    const btn = document.createElement("button");
    btn.className = `filter-pill${activeFilter === fam ? " active" : ""}`;
    btn.textContent = `${fam} (${count})`;
    btn.addEventListener("click", () => {
      activeFilter = fam;
      buildFilters();
      buildGalleryCards();
    });
    els.filters.appendChild(btn);
  }
}

function buildGalleryCards() {
  els.grid.innerHTML = "";
  galleryCanvases.clear();
  const list = activeFilter === "All"
    ? TOP20_CATALOG
    : TOP20_CATALOG.filter((m) => m.styleFamily === activeFilter);

  for (const meta of list) {
    const card = document.createElement("article");
    card.className = "world-card";
    card.style.setProperty("--card-accent", meta.palette.accent);

    const wrap = document.createElement("div");
    wrap.className = "card-canvas-wrap";

    const canvas = document.createElement("canvas");
    canvas.width = 384;
    canvas.height = 216;
    if (meta.styleFamily === "Pixel Art") canvas.classList.add("pixelated");
    wrap.appendChild(canvas);
    galleryCanvases.set(meta.id, { canvas, meta, tel: defaultPreviewTelemetry(meta) });

    const rank = document.createElement("span");
    rank.className = "card-rank";
    rank.textContent = `#${String(meta.rank).padStart(2, "0")}`;
    wrap.appendChild(rank);

    const fam = document.createElement("span");
    fam.className = "card-family";
    fam.textContent = meta.styleFamily;
    wrap.appendChild(fam);

    const body = document.createElement("div");
    body.className = "card-body";
    body.innerHTML = `
      <h3 class="card-title">${meta.title}</h3>
      <div class="card-style-name">${meta.styleName}</div>
      <p class="card-summary">${meta.summary}</p>
      <div class="card-meta">
        <span>${meta.encounters} scenes · ${meta.endings} endings</span>
        <button class="primary" data-play="${meta.id}">Play</button>
      </div>
    `;
    body.querySelector("[data-play]").addEventListener("click", () => openWorld(meta.id));
    wrap.style.cursor = "pointer";
    wrap.addEventListener("click", () => openWorld(meta.id));

    card.appendChild(wrap);
    card.appendChild(body);
    els.grid.appendChild(card);
  }
}

function startGalleryLoop() {
  if (galleryRaf) cancelAnimationFrame(galleryRaf);
  let lastRender = 0;
  const tick = (now) => {
    if (els.galleryView.classList.contains("hidden")) {
      galleryRaf = null;
      return;
    }
    // Smooth 18 FPS mini-previews to keep all 20 live canvases crisp & lightweight
    if (now - lastRender > 55) {
      lastRender = now;
      const t = (now - startTime) / 1000;
      for (const item of galleryCanvases.values()) {
        const ctx = item.canvas.getContext("2d");
        renderStyleFrame(item.meta.styleId, ctx, item.canvas.width, item.canvas.height, t, item.tel, item.meta);
      }
    }
    galleryRaf = requestAnimationFrame(tick);
  };
  galleryRaf = requestAnimationFrame(tick);
}

function startStageLoop() {
  if (stageRaf) cancelAnimationFrame(stageRaf);
  const canvas = els.stageCanvas;
  const ctx = canvas.getContext("2d");
  const tick = (now) => {
    if (!currentMeta || els.playerView.classList.contains("hidden")) {
      stageRaf = null;
      return;
    }
    const t = (now - startTime) / 1000;
    const tel = engine.getVisualTelemetry();
    renderStyleFrame(currentMeta.styleId, ctx, canvas.width, canvas.height, t, tel, currentMeta);
    stageRaf = requestAnimationFrame(tick);
  };
  stageRaf = requestAnimationFrame(tick);
}

function showGallery(pushUrl = true) {
  currentMeta = null;
  applyTheme(null);
  els.playerView.classList.add("hidden");
  els.galleryView.classList.remove("hidden");
  els.backBtn.classList.add("hidden");
  els.prevBtn.classList.add("hidden");
  els.nextBtn.classList.add("hidden");
  els.restartBtn.classList.add("hidden");
  els.brandTitle.textContent = "GPTStoryworld · Top 20 Visual Suite";
  els.brandSub.textContent = "20 Storyworlds · 20 Distinct Graphical Engines";
  if (pushUrl) {
    const url = new URL(window.location.href);
    url.searchParams.delete("world");
    window.history.replaceState({}, "", url.toString());
  }
  startGalleryLoop();
}

function renderPlayerState() {
  const enc = engine.getCurrentEncounter();
  const tel = engine.getVisualTelemetry();
  if (!enc) return;

  els.hudStyle.textContent = `${currentMeta.styleFamily.toUpperCase()} · ${currentMeta.styleName}`;
  els.hudTurn.textContent = `TURN ${tel.turn} · ${tel.visitedCount}/${tel.totalEncounters} SCENES`;
  els.encTitle.textContent = enc.title || enc.id;
  els.spoolBadge.textContent = tel.spoolName;
  els.encProse.textContent = engine.getEncounterText(enc);
  els.styleNote.textContent = currentMeta.visualNote;

  // Last reaction + consequence delta chips
  const lastRx = engine.state.lastReaction;
  if (lastRx && (lastRx.text || lastRx.deltas.length > 0)) {
    els.reactionBox.classList.remove("hidden");
    const deltaHtml = (lastRx.deltas || [])
      .slice(0, 6)
      .map((d) => {
        const sign = d.delta > 0 ? "+" : "";
        const cls = d.delta > 0 ? "pos" : "neg";
        const shortName = d.characterName.replace(/^(The|A|An)\s+/i, "").slice(0, 14);
        return `<span class="delta-chip ${cls}">${shortName} · ${d.key.replace(/::/g, "→")} ${sign}${d.delta.toFixed(2)}</span>`;
      })
      .join("");
    els.reactionBox.innerHTML = `
      <div>${lastRx.text || `<em>Choice recorded: ${lastRx.choiceText}</em>`}</div>
      ${deltaHtml ? `<div class="delta-row">${deltaHtml}</div>` : ""}
    `;
  } else {
    els.reactionBox.classList.add("hidden");
  }

  // Options or ending banner
  els.optionsList.innerHTML = "";
  if (engine.isEnding(enc)) {
    els.endingBanner.classList.remove("hidden");
    els.endingText.textContent = `Reached ending "${enc.title || enc.id}" in ${tel.turn} turns.`;
  } else {
    els.endingBanner.classList.add("hidden");
    const visible = engine.getVisibleOptions(enc);
    visible.forEach((opt, idx) => {
      const btn = document.createElement("button");
      btn.className = "option-btn";
      btn.dataset.optionIndex = String(idx);
      const label = engine.getText(opt.text_script) || `Choice ${idx + 1}`;
      btn.innerHTML = `<span class="opt-num">${idx + 1}</span><span>${label}</span>`;
      btn.addEventListener("click", () => {
        engine.chooseOption(opt.id);
        renderPlayerState();
      });
      els.optionsList.appendChild(btn);
    });
  }

  // Character & belief inspector
  els.charInspector.innerHTML = "";
  const chars = tel.characters.slice(0, 6);
  for (const ch of chars) {
    const block = document.createElement("div");
    block.className = "char-block";
    const props = Object.entries(ch.properties || {})
      .filter(([, v]) => typeof v === "number")
      .sort((a, b) => Math.abs(b[1]) - Math.abs(a[1]))
      .slice(0, 4);
    const rows = props
      .map(([k, v]) => {
        const pct = Math.round(((v + 1) / 2) * 100);
        const left = v >= 0 ? 50 : pct;
        const width = Math.max(4, Math.abs(pct - 50));
        return `
          <div class="trait-row">
            <span title="${k}">${k.replace(/::/g, "→").slice(0, 18)}</span>
            <div class="trait-bar"><div class="trait-fill" style="left:${left}%;width:${width}%"></div></div>
            <span>${v >= 0 ? "+" : ""}${v.toFixed(2)}</span>
          </div>
        `;
      })
      .join("");
    block.innerHTML = `<div class="char-name">${ch.name}</div>${rows || '<div class="style-note">Active cast · narrative state</div>'}`;
    els.charInspector.appendChild(block);
  }

  // Turn history
  els.historyList.innerHTML = "";
  if (engine.state.history.length === 0) {
    els.historyList.innerHTML = `<div class="style-note">Make your first decision to begin the ledger.</div>`;
  } else {
    for (const h of [...engine.state.history].reverse()) {
      const item = document.createElement("div");
      item.className = "history-item";
      item.innerHTML = `<strong>T${h.turn} · ${h.encounterTitle}</strong><br>${h.choiceText}`;
      els.historyList.appendChild(item);
    }
  }
}

async function openWorld(worldId, pushUrl = true) {
  const meta = TOP20_CATALOG.find((m) => m.id === worldId) || TOP20_CATALOG[0];
  currentMeta = meta;
  applyTheme(meta);

  els.galleryView.classList.add("hidden");
  els.playerView.classList.remove("hidden");
  els.backBtn.classList.remove("hidden");
  els.prevBtn.classList.remove("hidden");
  els.nextBtn.classList.remove("hidden");
  els.restartBtn.classList.remove("hidden");

  els.brandTitle.textContent = `#${String(meta.rank).padStart(2, "0")} ${meta.title}`;
  els.brandSub.textContent = `${meta.styleName} (${meta.styleFamily})`;

  els.stageCanvas.width = 960;
  els.stageCanvas.height = 540;
  els.stageCanvas.classList.toggle("pixelated", meta.styleFamily === "Pixel Art");

  els.encTitle.textContent = "Loading storyworld…";
  els.encProse.textContent = "Fetching SweepWeave JSON graph and initializing visual engine…";
  els.optionsList.innerHTML = "";

  if (pushUrl) {
    const url = new URL(window.location.href);
    url.searchParams.set("world", meta.id);
    window.history.replaceState({}, "", url.toString());
  }

  try {
    let data = worldCache.get(meta.id);
    if (!data) {
      const res = await fetch(meta.jsonPath);
      if (!res.ok) throw new Error(`HTTP ${res.status} fetching ${meta.jsonPath}`);
      data = await res.json();
      worldCache.set(meta.id, data);
    }
    engine.load(data);
    renderPlayerState();
    startStageLoop();
  } catch (err) {
    els.encTitle.textContent = "Unable to load storyworld JSON";
    els.encProse.textContent = `Serve the repository over local HTTP (e.g. python -m http.server 8765 from repo root).\n\nDetail: ${err.message}`;
  }
}

// Navigation & keyboard shortcuts
els.backBtn.addEventListener("click", () => showGallery(true));
els.restartBtn.addEventListener("click", () => {
  if (!currentMeta) return;
  engine.reset();
  renderPlayerState();
});
document.getElementById("btn-ending-replay").addEventListener("click", () => {
  engine.reset();
  renderPlayerState();
});
els.prevBtn.addEventListener("click", () => {
  if (!currentMeta) return;
  const idx = TOP20_CATALOG.findIndex((m) => m.id === currentMeta.id);
  const prev = TOP20_CATALOG[(idx - 1 + TOP20_CATALOG.length) % TOP20_CATALOG.length];
  openWorld(prev.id);
});
els.nextBtn.addEventListener("click", () => {
  if (!currentMeta) return;
  const idx = TOP20_CATALOG.findIndex((m) => m.id === currentMeta.id);
  const next = TOP20_CATALOG[(idx + 1) % TOP20_CATALOG.length];
  openWorld(next.id);
});

window.addEventListener("keydown", (e) => {
  if (!currentMeta || els.playerView.classList.contains("hidden")) return;
  if (e.key >= "1" && e.key <= "9") {
    const btn = els.optionsList.querySelector(`[data-option-index="${Number(e.key) - 1}"]`);
    if (btn) btn.click();
  }
});

// Boot
buildFilters();
buildGalleryCards();
const initialWorld = new URLSearchParams(window.location.search).get("world");
if (initialWorld && TOP20_CATALOG.some((m) => m.id === initialWorld)) {
  openWorld(initialWorld, false);
} else {
  showGallery(false);
}
