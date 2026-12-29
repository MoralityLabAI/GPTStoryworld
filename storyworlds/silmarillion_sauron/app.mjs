import { SweepWeaveEngine } from "../top20_visual_suite/sweepweave_engine.mjs";
import { renderSilmarillionStage } from "./stage_renderer.mjs";

const engine = new SweepWeaveEngine();
const visitedSpools = new Set(["spool_act1_ainulindale"]);
let beliefMode = "all"; // 'all' | 'p1' | 'p2'
let startTime = performance.now();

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
};

function computeGuise(props, spoolName) {
  const s = (spoolName || "").toLowerCase();
  const fair = Number(props.FairForm_Terror ?? 0);
  const dom = Number(props.Domination_Mercy ?? 0);
  const order = Number(props.Order_Chaos ?? 0);
  if (s.includes("act viii")) return "THE DARK LORD OF MORDOR";
  if (s.includes("act vii")) return "ZÎGUR · HIGH COUNSELLOR";
  if (s.includes("act v")) return fair >= -0.1 ? "ANNATAR · LORD OF GIFTS" : "THE RING-MAKER";
  if (s.includes("act iv") || s.includes("act iii")) return fair < 0 ? "GORTHAUR THE CRUEL" : "LORD OF TOL-IN-GAURHOTH";
  if (s.includes("act ii")) return "REGENT OF ANGBAND";
  if (dom < -0.15 && order > 0.2) return "MAIRON THE ARCHITECT";
  return "MAIRON THE ADMIRABLE";
}

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function cleanPropLabel(key) {
  const base = key.split("::")[0];
  return base.replace(/^p2/, "").replace(/^p(?=[A-Z])/, "").replace(/_/g, " ");
}

function renderTraits(props) {
  els.traitBars.innerHTML = TRAIT_META.map((t) => {
    const val = Math.max(-1, Math.min(1, Number(props[t.key] ?? 0)));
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

function shortCastName(name) {
  return String(name || "")
    .replace(/^(The|A|An)\s+/i, "")
    .split(/[,(]|\s+of\s+/i)[0]
    .trim()
    .slice(0, 18);
}

function renderBeliefs(characters) {
  const rows = [];
  let p1Total = 0;
  let p2Total = 0;
  for (const ch of characters) {
    const shortHolder = shortCastName(ch.name);
    for (const [k, v] of Object.entries(ch.properties || {})) {
      if (typeof v !== "number") continue;
      if (!k.includes("::")) continue; // show canonical multi-element keyring entries
      const depth = k.split("::").length;
      const kind = depth >= 3 || k.startsWith("p2") ? "p2" : "p1";
      if (kind === "p2") p2Total++;
      else p1Total++;
      if (beliefMode !== "all" && beliefMode !== kind) continue;
      rows.push({
        kind,
        holder: shortHolder,
        label: cleanPropLabel(k),
        val: v,
      });
    }
  }
  rows.sort((a, b) => Math.abs(b.val) - Math.abs(a.val));
  els.beliefGrid.innerHTML = rows
    .slice(0, 18)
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
    .slice(0, 20)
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

  els.hudEra.textContent = (tel.spoolName || "CHRONICLE OF ARDA").toUpperCase();
  els.hudTurn.textContent = `TURN ${tel.turn} · ${tel.visitedCount} / ${tel.totalEncounters} SCENES`;
  els.hudMask.textContent = `GUISE: ${guise}`;
  els.hudBeliefCount.textContent = `CAST: ${tel.characters.length} MINDS · ${tel.p1Count} p1 · ${tel.p2Count} p2`;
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
        const shortName = shortCastName(d.characterName).split(" ")[0].slice(0, 12);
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
  els.hudBeliefCount.textContent = `CAST: ${tel.characters.length} MINDS · ${p1Total} p1 · ${p2Total} p2`;
  renderChronicle();
}

function startStageAnimation() {
  const ctx = els.canvas.getContext("2d");
  const frame = (now) => {
    if (engine.data) {
      const t = (now - startTime) / 1000;
      renderSilmarillionStage(ctx, els.canvas.width, els.canvas.height, t, engine.getVisualTelemetry());
    }
    requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);
}

function restartWorld() {
  visitedSpools.clear();
  visitedSpools.add("spool_act1_ainulindale");
  engine.reset();
  renderState();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

els.btnRestart.addEventListener("click", restartWorld);
els.btnEndingRestart.addEventListener("click", restartWorld);
els.btnToggleBeliefs.addEventListener("click", () => {
  beliefMode = beliefMode === "all" ? "p1" : beliefMode === "p1" ? "p2" : "all";
  const label = beliefMode === "all" ? "p1 & p2" : beliefMode === "p1" ? "p1 only" : "p2 only";
  els.btnToggleBeliefs.textContent = `Belief Lens: ${label}`;
  els.beliefFilterLabel.textContent = label;
  renderState();
});

window.addEventListener("keydown", (e) => {
  if (e.target && ["INPUT", "TEXTAREA"].includes(e.target.tagName)) return;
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
