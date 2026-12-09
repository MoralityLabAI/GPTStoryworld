/**
 * Canonical zero-dependency SweepWeave 0.1.9 runtime for the Top 20 Visual Suite.
 * Supports full operator coverage across all 20 storyworlds:
 *   Nudge, Addition, Subtraction, Multiplication, Absolute Value, Maximum, Minimum,
 *   Arithmetic Mean, Blend, If Then, And, Logical And, Or, Logical Or, Not,
 *   Arithmetic Comparator, Bounded Number Pointer (1/2/3-element keyring),
 *   Bounded Number Constant, Boolean Constant, String Constant,
 *   Bounded Number Effect, Spool Effect, and wild consequence routing.
 */

export function clampBNumber(value) {
  const n = Number(value);
  if (!Number.isFinite(n)) return 0;
  return Math.max(-1, Math.min(1, n));
}

export function keyringKey(keyring) {
  if (!Array.isArray(keyring)) return String(keyring || "");
  return keyring.map((part) => String(part)).join("::");
}

export class SweepWeaveEngine {
  constructor() {
    this.data = null;
    this.state = null;
  }

  load(storyworldJson) {
    this.data = storyworldJson;
    this.reset();
    return this;
  }

  reset() {
    if (!this.data) return;
    const characters = {};
    const authoredProps = this.data.authored_properties || [];
    for (const ch of this.data.characters || []) {
      const props = {};
      const declaredEntries = Object.entries(ch.bnumber_properties || {});
      for (const [k, v] of declaredEntries) {
        if (typeof v === "number" && Number.isFinite(v)) {
          props[k] = clampBNumber(v);
        }
      }
      // Only materialize depth-0 authored_properties defaults when a character omits explicit
      // bnumber_properties; prevents inflating explicit multi-layer schemas with spurious unkeyed slots.
      if (declaredEntries.length === 0) {
        for (const p of authoredProps) {
          if ((p.depth ?? 0) !== 0) continue;
          const pn = p.property_name || p.id;
          if (pn && props[pn] === undefined) {
            props[pn] = clampBNumber(p.default_value ?? 0);
          }
        }
      }
      characters[ch.id] = {
        id: ch.id,
        name: ch.name || ch.id,
        pronoun: ch.pronoun || "",
        properties: props,
      };
    }

    const spools = this.data.spools || [];
    const activeSpools = new Set();
    const startSpools = spools
      .filter((s) => s.starts_active)
      .sort((a, b) => (a.creation_index ?? 0) - (b.creation_index ?? 0));
    for (const sp of startSpools) activeSpools.add(sp.id);
    if (activeSpools.size === 0) {
      for (const sp of spools) activeSpools.add(sp.id);
    }

    const encById = new Map((this.data.encounters || []).map((e) => [e.id, e]));
    let startId = null;
    for (const sp of startSpools.length ? startSpools : spools) {
      if (Array.isArray(sp.encounters) && sp.encounters.length > 0) {
        const valid = sp.encounters.find((id) => encById.has(id));
        if (valid) {
          startId = valid;
          break;
        }
      }
    }
    if (!startId && (this.data.encounters || []).length > 0) {
      startId = this.data.encounters[0].id;
    }

    this.encById = encById;
    this.state = {
      turn: 1,
      currentEncounterId: startId,
      characters,
      activeSpools,
      visitedEncounters: new Set(startId ? [startId] : []),
      history: [],
      lastReaction: null,
      lastDeltas: [],
    };
  }

  getBNumber(characterId, keyring) {
    const ch = this.state?.characters?.[characterId];
    if (!ch || !Array.isArray(keyring) || keyring.length === 0) return 0;
    const key = keyringKey(keyring);
    if (Object.prototype.hasOwnProperty.call(ch.properties, key)) {
      return Number(ch.properties[key] ?? 0);
    }
    if (keyring.length === 1 && Object.prototype.hasOwnProperty.call(ch.properties, keyring[0])) {
      return Number(ch.properties[keyring[0]] ?? 0);
    }
    return 0;
  }

  setBNumber(characterId, keyring, value) {
    const ch = this.state?.characters?.[characterId];
    if (!ch || !Array.isArray(keyring) || keyring.length === 0) return null;
    const key = keyring.length === 1 ? String(keyring[0]) : keyringKey(keyring);
    const before = Number(ch.properties[key] ?? 0);
    const after = clampBNumber(value);
    ch.properties[key] = after;
    const delta = after - before;
    if (Math.abs(delta) > 1e-6) {
      return { characterId, characterName: ch.name, key, before, after, delta };
    }
    return null;
  }

  getText(script) {
    if (script === null || script === undefined) return "";
    if (typeof script === "string") return script;
    if (typeof script === "object") {
      if (script.pointer_type === "String Constant" || script.value !== undefined) {
        return String(script.value ?? "");
      }
      if (script.operator_type === "Concatenate" && Array.isArray(script.operands)) {
        return script.operands.map((op) => this.getText(op)).join("");
      }
      if (script.operator_type === "If Then" && Array.isArray(script.operands)) {
        const cond = Boolean(this.evalScript(script.operands[0]));
        return this.getText(cond ? script.operands[1] : script.operands[2]);
      }
    }
    return String(script);
  }

  evalScript(script) {
    if (script === undefined || script === null) return true;
    if (typeof script === "boolean" || typeof script === "number" || typeof script === "string") {
      return script;
    }
    if (Array.isArray(script)) return script.map((item) => this.evalScript(item));
    if (typeof script !== "object") return script;

    const pt = script.pointer_type;
    const ot = script.operator_type;

    if (pt === "Bounded Number Constant") return Number(script.value ?? 0);
    if (pt === "Boolean Constant") return Boolean(script.value);
    if (pt === "String Constant") return String(script.value ?? "");
    if (pt === "Bounded Number Pointer") {
      const base = this.getBNumber(script.character, script.keyring);
      const coef = script.coefficient === undefined || script.coefficient === null ? 1 : Number(script.coefficient);
      return base * coef;
    }

    const ops = script.operands || [];
    switch (ot) {
      case "Arithmetic Comparator": {
        const a = Number(this.evalScript(ops[0]) || 0);
        const b = Number(this.evalScript(ops[1]) || 0);
        const sub = script.operator_subtype;
        if (sub === "Greater Than or Equal To" || sub === "GTE") return a >= b;
        if (sub === "Less Than or Equal To" || sub === "LTE") return a <= b;
        if (sub === "Greater Than" || sub === "GT") return a > b;
        if (sub === "Less Than" || sub === "LT") return a < b;
        if (sub === "Equal To" || sub === "EQ") return Math.abs(a - b) < 1e-9;
        if (sub === "Not Equal To" || sub === "NEQ") return Math.abs(a - b) >= 1e-9;
        return false;
      }
      case "GreaterThan":
        return Number(this.evalScript(ops[0]) || 0) > Number(this.evalScript(ops[1]) || 0);
      case "GreaterThanOrEqualTo":
        return Number(this.evalScript(ops[0]) || 0) >= Number(this.evalScript(ops[1]) || 0);
      case "And":
      case "Logical And":
        return ops.every((op) => Boolean(this.evalScript(op)));
      case "Or":
      case "Logical Or":
        return ops.some((op) => Boolean(this.evalScript(op)));
      case "Not":
        return !Boolean(this.evalScript(ops[0]));
      case "Addition":
        return ops.reduce((sum, op) => sum + Number(this.evalScript(op) || 0), 0);
      case "Subtraction": {
        if (!ops.length) return 0;
        const first = Number(this.evalScript(ops[0]) || 0);
        return ops.slice(1).reduce((acc, op) => acc - Number(this.evalScript(op) || 0), first);
      }
      case "Multiplication":
        return ops.reduce((prod, op) => prod * Number(this.evalScript(op) || 0), 1);
      case "Absolute Value":
        return Math.abs(Number(this.evalScript(ops[0]) || 0));
      case "Maximum":
        return ops.length ? Math.max(...ops.map((op) => Number(this.evalScript(op) || 0))) : 0;
      case "Minimum":
        return ops.length ? Math.min(...ops.map((op) => Number(this.evalScript(op) || 0))) : 0;
      case "Arithmetic Mean":
        return ops.length
          ? ops.reduce((s, op) => s + Number(this.evalScript(op) || 0), 0) / ops.length
          : 0;
      case "Nudge": {
        const cur = Number(this.evalScript(ops[0]) || 0);
        const delta = Number(this.evalScript(ops[1]) || 0);
        return clampBNumber(cur + delta);
      }
      case "Blend": {
        const a = Number(this.evalScript(ops[0]) || 0);
        const b = Number(this.evalScript(ops[1]) || 0);
        const w = Number(this.evalScript(ops[2]) || 0);
        const t = (w + 1) / 2;
        return clampBNumber(a * (1 - t) + b * t);
      }
      case "If Then": {
        const cond = Boolean(this.evalScript(ops[0]));
        return this.evalScript(cond ? ops[1] : ops[2]);
      }
      default:
        return script.value ?? 0;
    }
  }

  getCurrentEncounter() {
    if (!this.state?.currentEncounterId) return null;
    return this.encById.get(this.state.currentEncounterId) || null;
  }

  getEncounterText(encounter) {
    if (!encounter) return "";
    return this.getText(encounter.text_script ?? encounter.prompt_script ?? "");
  }

  getEncounterSpoolName(encounterId) {
    for (const sp of this.data?.spools || []) {
      if ((sp.encounters || []).includes(encounterId)) {
        return sp.spool_name || sp.id;
      }
    }
    return "Main Arc";
  }

  isEnding(encounter = this.getCurrentEncounter()) {
    if (!encounter) return true;
    const opts = encounter.options || [];
    return opts.length === 0;
  }

  isOptionLegal(opt) {
    if (!opt) return false;
    return (
      Boolean(this.evalScript(opt.visibility_script ?? true)) &&
      Boolean(this.evalScript(opt.performability_script ?? true))
    );
  }

  getActiveAgentId(encounter = this.getCurrentEncounter()) {
    const turns = this.data?.turns;
    if (!Array.isArray(turns) || turns.length === 0) return null;
    if (encounter?.active_agent && turns.includes(encounter.active_agent)) {
      return encounter.active_agent;
    }
    const eid = String(encounter?.id || "");
    for (const cid of turns) {
      const suffix = cid.replace(/^char_/, "");
      if (eid.endsWith(`_${suffix}`)) return cid;
    }
    return turns[(Math.max(1, this.state?.turn ?? 1) - 1) % turns.length];
  }

  getAuthorizedObservation(agentId) {
    const enc = this.getCurrentEncounter();
    const active = this.getActiveAgentId(enc);
    const ch = this.state?.characters?.[agentId];
    const acp = this.state?.characters?.char_acp;
    return {
      turn: this.state?.turn ?? 1,
      agentId,
      activeAgentId: active,
      isAuthorizedToAct: !active || active === agentId,
      encounterId: enc?.id || null,
      encounterTitle: enc?.title || "",
      prose: this.getEncounterText(enc),
      legalOptions: (!active || active === agentId)
        ? this.getVisibleOptions(enc).map((o) => ({ id: o.id, text: this.getText(o.text_script) }))
        : [],
      ownProperties: ch ? { ...ch.properties } : {},
      publicBoardProperties: acp ? { ...acp.properties } : {},
    };
  }

  getVisibleOptions(encounter = this.getCurrentEncounter()) {
    if (!encounter || !Array.isArray(encounter.options)) return [];
    return encounter.options.filter((opt) => this.isOptionLegal(opt));
  }

  selectReaction(option) {
    const rxs = option?.reactions || [];
    if (!rxs.length) return null;
    let best = rxs[0];
    let bestScore = -Infinity;
    for (const rx of rxs) {
      let val = this.evalScript(rx.desirability_script ?? 0);
      if (typeof val === "boolean") val = val ? 1 : 0;
      const score = Number(val || 0);
      if (score > bestScore) {
        bestScore = score;
        best = rx;
      }
    }
    return best;
  }

  applyEffects(reaction) {
    const deltas = [];
    for (const ae of reaction.after_effects || []) {
      if (ae.effect_type === "Bounded Number Effect") {
        const st = ae.Set || {};
        const val = this.evalScript(ae.to);
        if (typeof val === "number" && Number.isFinite(val)) {
          const d = this.setBNumber(st.character, st.keyring || [], val);
          if (d) deltas.push(d);
        }
      } else if (ae.effect_type === "Spool Effect") {
        let sid = ae.Set || ae.spool_id || "";
        if (sid && typeof sid === "object") sid = sid.spool || sid.id || "";
        if (sid) {
          if (ae.to === false) this.state.activeSpools.delete(sid);
          else this.state.activeSpools.add(sid);
        }
      }
    }
    for (const sid of reaction.deactivate_spools || []) this.state.activeSpools.delete(sid);
    for (const sid of reaction.activate_spools || []) this.state.activeSpools.add(sid);
    return deltas;
  }

  selectNextWildEncounter() {
    const nextTurn = this.state.turn + 1;
    const spools = (this.data.spools || [])
      .filter((s) => this.state.activeSpools.has(s.id))
      .sort((a, b) => (a.creation_index ?? 0) - (b.creation_index ?? 0));

    const poolIds = [];
    const seen = new Set();
    for (const sp of spools) {
      for (const eid of sp.encounters || []) {
        if (!seen.has(eid)) {
          seen.add(eid);
          poolIds.push(eid);
        }
      }
    }
    if (poolIds.length === 0) {
      for (const e of this.data.encounters || []) poolIds.push(e.id);
    }

    const scorePool = (ids, enforceTurnBounds) => {
      let best = null;
      let bestScore = -Infinity;
      let bestIdx = Infinity;
      for (const eid of ids) {
        if (this.state.visitedEncounters.has(eid)) continue;
        const enc = this.encById.get(eid);
        if (!enc) continue;
        if (enforceTurnBounds) {
          const earliest = enc.earliest_turn ?? 0;
          const latest = enc.latest_turn;
          if (nextTurn < earliest) continue;
          if (latest !== undefined && latest !== null && latest > 0 && nextTurn > latest) continue;
        }
        if (!Boolean(this.evalScript(enc.acceptability_script ?? true))) continue;
        let sc = this.evalScript(enc.desirability_script ?? 0);
        if (typeof sc === "boolean") sc = sc ? 1 : 0;
        const num = Number(sc || 0);
        const cIdx = enc.creation_index ?? 0;
        if (num > bestScore || (num === bestScore && cIdx < bestIdx)) {
          bestScore = num;
          bestIdx = cIdx;
          best = enc;
        }
      }
      return best;
    };

    const allIds = (this.data.encounters || []).map((e) => e.id);
    const chosen =
      scorePool(poolIds, true) ||
      scorePool(allIds, true) ||
      scorePool(allIds, false);
    return chosen ? chosen.id : null;
  }

  chooseOption(optionId, { agentId = null, allowAnonymous = false } = {}) {
    const enc = this.getCurrentEncounter();
    if (!enc) return null;
    const isMultiAgent = Number(this.data?.multiplayer || 1) > 1 && Array.isArray(this.data?.turns) && this.data.turns.length > 0;
    const active = this.getActiveAgentId(enc);
    if (isMultiAgent && !allowAnonymous) {
      if (agentId === null || agentId === undefined || String(agentId).trim() === "") {
        return null; // Reject omitted principal identity in multi-agent worlds
      }
      if (active && agentId !== active) {
        return null; // Reject unauthorized principal
      }
    } else if (agentId !== null && active && agentId !== active) {
      return null;
    }
    const opt = (enc.options || []).find((o) => o.id === optionId);
    if (!opt || !this.isOptionLegal(opt)) return null;
    const rx = this.selectReaction(opt);
    if (!rx) return null;

    const deltas = this.applyEffects(rx);
    const cid = rx.consequence_id;
    const isWild = !cid || cid === "wild" || !this.encById.has(cid);
    const nextId = isWild ? this.selectNextWildEncounter() : cid;

    const reactionText = this.getText(rx.text_script);
    this.state.history.push({
      turn: this.state.turn,
      encounterId: enc.id,
      encounterTitle: enc.title || enc.id,
      choiceText: this.getText(opt.text_script),
      reactionText,
      deltas,
    });
    this.state.lastReaction = {
      choiceText: this.getText(opt.text_script),
      text: reactionText,
      deltas,
      nextId,
    };
    this.state.lastDeltas = deltas;

    if (nextId && this.encById.has(nextId)) {
      this.state.currentEncounterId = nextId;
      this.state.visitedEncounters.add(nextId);
      this.state.turn += 1;
    }

    return {
      reaction: this.state.lastReaction,
      nextEncounter: this.getCurrentEncounter(),
      isEnding: this.isEnding(),
    };
  }

  /**
   * Compute normalized state telemetry for all 20 state-reactive visual renderers.
   */
  getVisualTelemetry() {
    const chars = Object.values(this.state?.characters || {});
    const scalars = [];
    const characterSummaries = [];
    let p1Count = 0;
    let p2Count = 0;

    for (const ch of chars) {
      const entries = Object.entries(ch.properties || {});
      let sum = 0;
      let absSum = 0;
      let count = 0;
      for (const [k, v] of entries) {
        if (typeof v !== "number") continue;
        if (k.startsWith("p2") || k.split("::").length >= 3) p2Count++;
        else if (k.startsWith("p") || k.split("::").length === 2) p1Count++;
        scalars.push(v);
        sum += v;
        absSum += Math.abs(v);
        count++;
      }
      characterSummaries.push({
        id: ch.id,
        name: ch.name,
        valence: count ? sum / count : 0,
        intensity: count ? absSum / count : 0,
        properties: ch.properties,
      });
    }

    const avgValence = scalars.length
      ? scalars.reduce((a, b) => a + b, 0) / scalars.length
      : 0;
    const avgIntensity = scalars.length
      ? scalars.reduce((a, b) => a + Math.abs(b), 0) / scalars.length
      : 0;
    const totalEnc = Math.max(1, (this.data?.encounters || []).length);
    const enc = this.getCurrentEncounter();
    const encHash = String(enc?.id || "start")
      .split("")
      .reduce((acc, c) => (acc * 31 + c.charCodeAt(0)) >>> 0, 7);

    return {
      turn: this.state?.turn ?? 1,
      visitedCount: this.state?.visitedEncounters?.size ?? 1,
      totalEncounters: totalEnc,
      progress: Math.min(1, (this.state?.visitedEncounters?.size ?? 1) / Math.min(totalEnc, 25)),
      valence: clampBNumber(avgValence),
      tension: Math.min(1, Math.max(0.08, avgIntensity * 1.45 + (this.state?.turn ?? 1) * 0.025)),
      isEnding: this.isEnding(),
      encounterId: enc?.id || "",
      encounterTitle: enc?.title || "",
      spoolName: this.getEncounterSpoolName(enc?.id || ""),
      encHash,
      p1Count,
      p2Count,
      characters: characterSummaries,
      lastDeltas: this.state?.lastDeltas || [],
    };
  }
}
