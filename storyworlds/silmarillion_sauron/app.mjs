import { SweepWeaveEngine } from "../top20_visual_suite/sweepweave_engine.mjs";
import { renderSilmarillionStage, getSceneDesign } from "./stage_renderer.mjs";
import {
  CHARACTER_DESIGN_CATALOG,
  SAURON_GUISES,
  renderCharacterPortraitCard,
} from "./character_renderer.mjs";
import { SCENE_MANIFEST } from "./scene_manifest.mjs";

const engine = new SweepWeaveEngine();
const visitedSpools = new Set(["spool_01_ainulindale"]);
let beliefMode = "all"; // 'all' | 'p1' | 'p2'
let startTime = performance.now();
let atlasOpen = false;
let atlasTab = "cast"; // 'cast' | 'scenes'
let atlasSelectedSceneId = "enc_001";
let atlasCastBuilt = false;

const TRAIT_META = [
  { key: "Order_Chaos", neg: "Chaos", pos: "Order", posColor: "#e0ad4f", negColor: "#c9472b" },
  { key: "Domination_Mercy", neg: "Mercy", pos: "Domination", posColor: "#d9534f", negColor: "#63c79e" },
  { key: "FairForm_Terror", neg: "Terror", pos: "Fair Form", posColor: "#8ec5fc", negColor: "#d45a3a" },
  { key: "Craft_Sorcery", neg: "Sorcery", pos: "Craft", posColor: "#f0c869", negColor: "#9d7ae8" },
  { key: "Guile_Candor", neg: "Candor", pos: "Guile", posColor: "#b99cf5", negColor: "#78c8b4" },
  { key: "Autonomy_Fealty", neg: "Fealty", pos: "Autonomy", posColor: "#f0a95b", negColor: "#82a8d9" },
  { key: "Ring_Anchor", neg: "Unbound", pos: "Ring-Anchor", posColor: "#f5c451", negColor: "#7fa8d4" },
  { key: "Morgoth_Echo", neg: "1st Theme", pos: "Morgoth Echo", posColor: "#e0523c", negColor: "#72d4b0" },
];

const CHAR_SHORT_LABELS = {
  char_sauron: "Sauron",
  char_aule: "Aulë",
  char_melkor: "Melkor",
  char_manwe: "Manwë",
  char_gothmog: "Gothmog",
  char_ungoliant: "Ungoliant",
  char_feanor: "Fëanor",
  char_fingolfin: "Fingolfin",
  char_melian: "Melian & Thingol",
  char_gandalf: "Gandalf",
  char_finrod: "Finrod",
  char_luthien: "Lúthien",
  char_glaurung: "Glaurung",
  char_eonwe: "Eönwë",
  char_galadriel: "Galadriel",
  char_celebrimbor: "Celebrimbor",
  char_khamul: "Nazgûl",
  char_pharazon: "Pharazôn",
  char_amandil: "Amandil",
  char_elendil: "Elendil",
};

const els = {
  canvas: document.getElementById("stage-canvas"),
  hudEra: document.getElementById("hud-era"),
  hudTurn: document.getElementById("hud-turn"),
  hudMask: document.getElementById("hud-mask"),
  hudBeliefCount: document.getElementById("hud-belief-count"),
  encTitle: document.getElementById("enc-title"),
  spoolTag: document.getElementById("spool-tag"),
  reactionBanner: document.getElementById("reaction-banner"),
  encProse: document.getElementById("enc-prose"),
  optionsSection: document.getElementById("options-section"),
  optionsList: document.getElementById("options-list"),
  endingBanner: document.getElementById("ending-banner"),
  endingHeading: document.getElementById("ending-heading"),
  endingSummary: document.getElementById("ending-summary"),
  traitBars: document.getElementById("trait-bars"),
  sauronEpithet: document.getElementById("sauron-epithet"),
  beliefGrid: document.getElementById("belief-grid"),
  beliefFilterLabel: document.getElementById("belief-filter-label"),
  chronicleList: document.getElementById("chronicle-list"),
  chronicleCount: document.getElementById("chronicle-count"),
  eraSteps: Array.from(document.querySelectorAll(".era-step")),
  btnRestart: document.getElementById("btn-restart"),
  btnEndingRestart: document.getElementById("btn-ending-restart"),
  btnToggleBeliefs: document.getElementById("btn-toggle-beliefs"),
  btnAtlas: document.getElementById("btn-atlas"),
  atlasModal: document.getElementById("atlas-modal"),
  btnAtlasClose: document.getElementById("btn-atlas-close"),
  tabAtlasCast: document.getElementById("tab-atlas-cast"),
  tabAtlasScenes: document.getElementById("tab-atlas-scenes"),
  atlasCastView: document.getElementById("atlas-cast-view"),
  atlasScenesView: document.getElementById("atlas-scenes-view"),
  atlasGuisesGrid: document.getElementById("atlas-guises-grid"),
  atlasCharsGrid: document.getElementById("atlas-chars-grid"),
  atlasSpoolFilter: document.getElementById("atlas-spool-filter"),
  atlasSceneSearch: document.getElementById("atlas-scene-search"),
  atlasSceneCount: document.getElementById("atlas-scene-count"),
  atlasSceneList: document.getElementById("atlas-scene-list"),
  atlasPreviewCanvas: document.getElementById("atlas-preview-canvas"),
  atlasPreviewMeta: document.getElementById("atlas-preview-meta"),
};

function computeGuise(props, spoolName) {
  const s = (spoolName || "").toLowerCase();
  const fair = Number(props.FairForm_Terror ?? 0);
  const dom = Number(props.Domination_Mercy ?? 0);
  const order = Number(props.Order_Chaos ?? 0);

  const actMatch = s.match(/\bact\s+(xx|xix|xviii|xvii|xvi|xv|xiv|xiii|xii|xi|x|ix|viii|vii|vi|v|iv|iii|ii|i)\b/);
  const roman = actMatch ? actMatch[1] : "";

  switch (roman) {
    case "xviii":
    case "xx":
      return "THE DARK LORD OF MORDOR";
    case "xvii":
      return "ZÎGUR · HIGH COUNSELLOR";
    case "xvi":
      return fair >= 0 ? "TAR-MAIRON AT UMBAR" : "KING OF MEN";
    case "xv":
      return "LORD OF THE NINE & SEVEN";
    case "xiv":
      return "THE RING-MAKER OF MORDOR";
    case "xiii":
    case "xii":
      return fair >= -0.1 ? "ANNATAR · LORD OF GIFTS" : "ARTANO THE ARTIFICER";
    case "xi":
      return dom <= 0 ? "THE SILENT PENITENT" : "THE HIDDEN SURVIVOR";
    case "x":
    case "ix":
      return "SHADOW OF ANGBAND";
    case "viii":
      return fair < 0 ? "GORTHAUR THE CRUEL" : "LORD OF TOL-IN-GAURHOTH";
    case "vii":
    case "vi":
      return "WARDEN OF TOL SIRION";
    case "v":
    case "iv":
      return "REGENT OF ANGBAND";
    case "iii":
      return "LIEUTENANT OF UTUMNO";
    case "ii":
      return "SPY OF ALMAREN";
    case "xix":
      return "WEAVER OF THE UNWRITTEN CHORD";
    default:
      if (dom < -0.15 && order > 0.2) return "MAIRON THE ARCHITECT";
      return "MAIRON THE ADMIRABLE";
  }
}

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function shortVarName(v) {
  const map = {
    Order_Chaos: "Order",
    Domination_Mercy: "Domination",
    FairForm_Terror: "FairForm",
    Craft_Sorcery: "Craft",
    Guile_Candor: "Guile",
    Autonomy_Fealty: "Autonomy",
    Ring_Anchor: "Ring-Anchor",
    Morgoth_Echo: "Morgoth Echo",
  };
  return map[v] || v.replace(/_/g, " ");
}

function cleanPropLabel(key) {
  const parts = String(key || "").split("::");
  const base = shortVarName(parts[0]);
  if (parts.length === 2) return base;
  if (parts.length >= 3) {
    const b = CHAR_SHORT_LABELS[parts[1]] || parts[1].replace(/^char_/, "");
    return `${base} via ${b}`;
  }
  return base;
}

function renderTraits(props) {
  els.traitBars.innerHTML = TRAIT_META.map((t) => {
    const raw = Math.max(-1, Math.min(1, Number(props[t.key] ?? 0)));
    const val = Math.abs(raw) < 0.005 ? 0 : raw;
    const pct = Math.abs(val) * 50;
    const left = val >= 0 ? 50 : 50 - pct;
    const color = val >= 0 ? t.posColor : t.negColor;
    const sign = val > 0 ? "+" : "";
    return `
      <div class="trait-row">
        <div class="trait-labels">
          <span>${t.neg}</span>
          <span class="val">${sign}${val.toFixed(2)}</span>
          <span>${t.pos}</span>
        </div>
        <div class="bipolar-track">
          <div class="bipolar-mid"></div>
          <div class="bipolar-fill" style="left:${left.toFixed(1)}%;width:${pct.toFixed(1)}%;background:${color};"></div>
        </div>
      </div>
    `;
  }).join("");
}

function shortCastName(name, id = "") {
  if (id && CHAR_SHORT_LABELS[id]) return CHAR_SHORT_LABELS[id];
  return String(name || "")
    .replace(/^(The|A|An)\s+/i, "")
    .split(/[,(]|\s+of\s+/i)[0]
    .trim()
    .slice(0, 16);
}

function renderBeliefs(characters) {
  const rows = [];
  let p1Total = 0;
  let p2Total = 0;
  for (const ch of characters) {
    const shortHolder = shortCastName(ch.name, ch.id);
    for (const [k, v] of Object.entries(ch.properties || {})) {
      if (typeof v !== "number") continue;
      if (!k.includes("::")) continue;
      const depth = k.split("::").length;
      const kind = depth >= 3 ? "p2" : "p1";
      if (kind === "p2") p2Total++;
      else p1Total++;
      if (beliefMode !== "all" && beliefMode !== kind) continue;
      rows.push({ kind, holder: shortHolder, label: cleanPropLabel(k), val: v });
    }
  }
  rows.sort((a, b) => Math.abs(b.val) - Math.abs(a.val));
  els.beliefGrid.innerHTML = rows
    .slice(0, 20)
    .map((r) => {
      const sign = r.val > 0 ? "+" : "";
      const color = r.val >= 0 ? "#8ee5b8" : "#f4a298";
      return `
        <div class="belief-item">
          <span><span class="belief-tag ${r.kind}">${r.kind}</span>${escapeHtml(r.holder)} · ${escapeHtml(r.label)}</span>
          <span style="font-family:var(--font-mono);color:${color};">${sign}${r.val.toFixed(2)}</span>
        </div>
      `;
    })
    .join("");
  return { p1Total, p2Total };
}

function renderChronicle() {
  const hist = engine.state.history || [];
  els.chronicleCount.textContent = `${hist.length} turn${hist.length === 1 ? "" : "s"}`;
  if (!hist.length) {
    els.chronicleList.innerHTML = `<div class="chronicle-item"><div class="c-choice">The First Age has just begun in the Timeless Halls.</div></div>`;
    return;
  }
  els.chronicleList.innerHTML = hist
    .slice()
    .reverse()
    .slice(0, 24)
    .map(
      (h) => `
      <div class="chronicle-item">
        <div class="c-title">Turn ${h.turn} · ${escapeHtml(h.encounterTitle)}</div>
        <div class="c-choice">${escapeHtml(h.choiceText)}</div>
      </div>
    `
    )
    .join("");
}

function updateEraRibbon(enc) {
  const connected = enc?.connected_spools || [];
  for (const sid of connected) visitedSpools.add(sid);
  for (const el of els.eraSteps) {
    const sid = el.dataset.spool;
    el.classList.toggle("active", connected.includes(sid));
    el.classList.toggle("visited", visitedSpools.has(sid) && !connected.includes(sid));
  }
}

function renderState() {
  const enc = engine.getCurrentEncounter();
  if (!enc) return;
  const tel = engine.getVisualTelemetry();
  const sauron = (tel.characters || []).find((c) => c.id === "char_sauron");
  const props = sauron?.properties || {};
  const guise = computeGuise(props, tel.spoolName);
  const scene = getSceneDesign(enc.id);

  els.hudEra.textContent = (tel.spoolName || "CHRONICLE OF ARDA").toUpperCase();
  els.hudTurn.textContent = `TURN ${tel.turn} · ${tel.visitedCount} / ${tel.totalEncounters} SCENES`;
  els.hudMask.textContent = `SCENE: ${(scene?.sceneLabel || guise).toUpperCase()}`;
  els.sauronEpithet.textContent = guise.split("·")[0].trim();

  els.encTitle.textContent = enc.title || enc.id;
  els.spoolTag.textContent = tel.spoolName || "Chronicle";
  els.encProse.textContent = engine.getEncounterText(enc);
  updateEraRibbon(enc);

  const lastRx = engine.state.lastReaction;
  if (lastRx && lastRx.text) {
    els.reactionBanner.classList.remove("hidden");
    const deltasHtml = (lastRx.deltas || [])
      .filter((d) => Math.abs(d.delta) >= 0.005)
      .slice(0, 6)
      .map((d) => {
        const sign = d.delta > 0 ? "+" : "";
        const cls = d.delta >= 0 ? "pos" : "neg";
        const shortName = shortCastName(d.characterName, d.characterId);
        return `<span class="delta-chip ${cls}">${escapeHtml(shortName)} · ${escapeHtml(cleanPropLabel(d.key))} ${sign}${d.delta.toFixed(2)}</span>`;
      })
      .join("");
    els.reactionBanner.innerHTML = `
      <div class="reaction-label">Consequence</div>
      <div>${escapeHtml(lastRx.text)}</div>
      ${deltasHtml ? `<div class="delta-row">${deltasHtml}</div>` : ""}
    `;
  } else {
    els.reactionBanner.classList.add("hidden");
  }

  const isEnd = engine.isEnding(enc);
  if (isEnd) {
    els.optionsSection.style.display = "none";
    els.endingBanner.classList.remove("hidden");
    const isSecret = enc.id.startsWith("page_secret_");
    els.endingHeading.textContent = isSecret ? `Secret Doom Unlocked · ${enc.title}` : `Ending Reached · ${enc.title}`;
    els.endingSummary.textContent = `Your chronicle closed on Turn ${tel.turn} after traversing ${tel.visitedCount} of ${tel.totalEncounters} authored scenes across the Ages of Arda.`;
  } else {
    els.optionsSection.style.display = "block";
    els.endingBanner.classList.add("hidden");
    const opts = engine.getVisibleOptions(enc);
    els.optionsList.innerHTML = "";
    opts.forEach((opt, idx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `option-btn${opt.secret ? " secret-opt" : ""}`;
      btn.dataset.optionId = opt.id;
      btn.innerHTML = `
        <span class="opt-num">${idx + 1}</span>
        <span>${escapeHtml(engine.getText(opt.text_script))}</span>
      `;
      btn.addEventListener("click", () => {
        engine.chooseOption(opt.id);
        renderState();
        window.scrollTo({ top: 0, behavior: "smooth" });
      });
      els.optionsList.appendChild(btn);
    });
  }

  renderTraits(props);
  const { p1Total, p2Total } = renderBeliefs(tel.characters);
  els.hudBeliefCount.textContent = `CAST: ${tel.characters.length} MINDS · 8 VARS · ${p1Total} p1 · ${p2Total} p2`;
  renderChronicle();
}

// ---------------------------------------------------------------------------
// Interactive Art Atlas (20 Characters + 7 Sauron Guises + 300 Scenes)
// ---------------------------------------------------------------------------

function buildCastAtlas() {
  if (atlasCastBuilt) return;
  atlasCastBuilt = true;

  els.atlasGuisesGrid.innerHTML = "";
  for (const g of Object.values(SAURON_GUISES)) {
    const card = document.createElement("div");
    card.className = "atlas-card";
    const cv = document.createElement("canvas");
    cv.width = 220;
    cv.height = 275;
    renderCharacterPortraitCard(cv.getContext("2d"), "char_sauron", cv.width, cv.height, 0.8, g.id);
    card.appendChild(cv);
    card.insertAdjacentHTML(
      "beforeend",
      `<div class="atlas-card-meta">
        <div class="atlas-card-name">${escapeHtml(g.label)}</div>
        <div class="atlas-card-role">${escapeHtml(g.era)}</div>
        <div class="atlas-card-motif">${escapeHtml(g.motif)}</div>
      </div>`
    );
    els.atlasGuisesGrid.appendChild(card);
  }

  els.atlasCharsGrid.innerHTML = "";
  for (const ch of CHARACTER_DESIGN_CATALOG) {
    const card = document.createElement("div");
    card.className = "atlas-card";
    const cv = document.createElement("canvas");
    cv.width = 220;
    cv.height = 275;
    renderCharacterPortraitCard(cv.getContext("2d"), ch.id, cv.width, cv.height, 0.8, ch.id === "char_sauron" ? "darklord" : null);
    card.appendChild(cv);
    card.insertAdjacentHTML(
      "beforeend",
      `<div class="atlas-card-meta">
        <div class="atlas-card-name">${escapeHtml(ch.name)}</div>
        <div class="atlas-card-role">${escapeHtml(ch.role)} · ${escapeHtml(ch.faction)}</div>
        <div class="atlas-card-motif">${escapeHtml(ch.motif)}</div>
      </div>`
    );
    els.atlasCharsGrid.appendChild(card);
  }
}

function populateSpoolFilter() {
  if (!engine.data) return;
  els.atlasSpoolFilter.innerHTML = `<option value="all">All 20 Spools (300 Encounters)</option>` +
    engine.data.spools
      .map((s) => `<option value="${escapeHtml(s.id)}">${escapeHtml(s.spool_name)} (${(s.encounters || []).length})</option>`)
      .join("");
}

function renderAtlasSceneList() {
  if (!engine.data) return;
  const sp = els.atlasSpoolFilter.value || "all";
  const q = (els.atlasSceneSearch.value || "").trim().toLowerCase();
  const encs = engine.data.encounters.filter((e) => {
    const sc = SCENE_MANIFEST[e.id];
    if (sp !== "all" && sc?.spoolId !== sp) return false;
    if (!q) return true;
    const hay = `${e.id} ${e.title} ${sc?.sceneLabel || ""} ${sc?.biome || ""} ${sc?.landmark || ""} ${(sc?.cast || []).join(" ")}`.toLowerCase();
    return hay.includes(q);
  });

  els.atlasSceneCount.textContent = `${encs.length} / ${engine.data.encounters.length} unique scene designs`;
  els.atlasSceneList.innerHTML = "";
  encs.forEach((e) => {
    const sc = SCENE_MANIFEST[e.id];
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = `atlas-scene-btn${e.id === atlasSelectedSceneId ? " active" : ""}`;
    btn.innerHTML = `<span class="sid">${escapeHtml(e.id)} · ${escapeHtml(sc?.biome || "")}</span><span class="stitle">${escapeHtml(e.title)}</span>`;
    btn.addEventListener("click", () => {
      atlasSelectedSceneId = e.id;
      for (const b of els.atlasSceneList.querySelectorAll(".atlas-scene-btn")) b.classList.remove("active");
      btn.classList.add("active");
      updateAtlasPreviewMeta();
    });
    els.atlasSceneList.appendChild(btn);
  });
}

function updateAtlasPreviewMeta() {
  const sc = SCENE_MANIFEST[atlasSelectedSceneId] || SCENE_MANIFEST.enc_001;
  const enc = engine.data?.encounters?.find((e) => e.id === atlasSelectedSceneId);
  const castLabels = ["Sauron (" + sc.sauronGuise + ")", ...(sc.cast || []).map((cid) => CHAR_SHORT_LABELS[cid] || cid)];
  const swatches = (sc.palette || [])
    .map((hex) => `<span class="atlas-swatch" style="background:${hex};" title="${hex}"></span>`)
    .join("");
  els.atlasPreviewMeta.innerHTML = `
    <div style="font-family:var(--font-serif);font-size:1rem;color:#f8ecd2;margin-bottom:4px;">${escapeHtml(enc?.title || sc.id)}</div>
    <div style="font-family:var(--font-mono);font-size:0.72rem;color:var(--accent);margin-bottom:6px;">
      ${escapeHtml(sc.id)} · Biome: ${escapeHtml(sc.biome)} · Landmark: ${escapeHtml(sc.landmark)} · Celestial: ${escapeHtml(sc.celestial)} · Weather: ${escapeHtml(sc.weather)}
    </div>
    <div style="font-size:0.78rem;color:var(--muted);">
      Staged Cast: <strong style="color:var(--text);">${escapeHtml(castLabels.join(" · "))}</strong> · Camera: ${escapeHtml(sc.camera)} · Staging: ${escapeHtml(sc.staging)}
    </div>
    <div class="atlas-swatches">${swatches}</div>
  `;
}

function openAtlas(tab = "cast") {
  atlasOpen = true;
  atlasTab = tab;
  els.atlasModal.classList.remove("hidden");
  buildCastAtlas();
  if (els.atlasSpoolFilter.options.length === 0) populateSpoolFilter();
  atlasSelectedSceneId = engine.getCurrentEncounter()?.id || "enc_001";
  switchAtlasTab(tab);
}

function switchAtlasTab(tab) {
  atlasTab = tab;
  els.tabAtlasCast.classList.toggle("btn-primary", tab === "cast");
  els.tabAtlasScenes.classList.toggle("btn-primary", tab === "scenes");
  els.atlasCastView.classList.toggle("hidden", tab !== "cast");
  els.atlasScenesView.classList.toggle("hidden", tab !== "scenes");
  if (tab === "scenes") {
    renderAtlasSceneList();
    updateAtlasPreviewMeta();
  }
}

function closeAtlas() {
  atlasOpen = false;
  els.atlasModal.classList.add("hidden");
}

function startStageAnimation() {
  const ctx = els.canvas.getContext("2d");
  const previewCtx = els.atlasPreviewCanvas.getContext("2d");
  const frame = (now) => {
    if (engine.data) {
      const t = (now - startTime) / 1000;
      const tel = engine.getVisualTelemetry();
      renderSilmarillionStage(ctx, els.canvas.width, els.canvas.height, t, tel);
      if (atlasOpen && atlasTab === "scenes") {
        renderSilmarillionStage(previewCtx, els.atlasPreviewCanvas.width, els.atlasPreviewCanvas.height, t, {
          ...tel,
          encounterId: atlasSelectedSceneId,
        });
      }
    }
    requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);
}

function restartWorld() {
  visitedSpools.clear();
  visitedSpools.add("spool_01_ainulindale");
  engine.reset();
  renderState();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

els.btnRestart.addEventListener("click", restartWorld);
els.btnEndingRestart.addEventListener("click", restartWorld);
els.btnAtlas.addEventListener("click", () => openAtlas("cast"));
els.btnAtlasClose.addEventListener("click", closeAtlas);
els.tabAtlasCast.addEventListener("click", () => switchAtlasTab("cast"));
els.tabAtlasScenes.addEventListener("click", () => switchAtlasTab("scenes"));
els.atlasSpoolFilter.addEventListener("change", renderAtlasSceneList);
els.atlasSceneSearch.addEventListener("input", renderAtlasSceneList);
els.atlasModal.addEventListener("click", (e) => {
  if (e.target === els.atlasModal) closeAtlas();
});

els.btnToggleBeliefs.addEventListener("click", () => {
  beliefMode = beliefMode === "all" ? "p1" : beliefMode === "p1" ? "p2" : "all";
  const label = beliefMode === "all" ? "p1 & p2" : beliefMode === "p1" ? "p1 only" : "p2 only";
  els.btnToggleBeliefs.textContent = `Belief Lens: ${label}`;
  els.beliefFilterLabel.textContent = label;
  renderState();
});

window.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && atlasOpen) {
    closeAtlas();
    return;
  }
  if (atlasOpen) return;
  if (e.target && ["INPUT", "TEXTAREA", "SELECT"].includes(e.target.tagName)) return;
  const n = Number(e.key);
  if (n >= 1 && n <= 9) {
    const btns = els.optionsList.querySelectorAll(".option-btn");
    if (btns[n - 1]) btns[n - 1].click();
  }
});

async function init() {
  const res = await fetch("./storyworld.json");
  if (!res.ok) throw new Error(`Failed to load storyworld.json: HTTP ${res.status}`);
  const data = await res.json();
  engine.load(data);
  renderState();
  startStageAnimation();
}

init().catch((err) => {
  els.encTitle.textContent = "Failed to load Chronicle";
  els.encProse.textContent = String(err);
});
