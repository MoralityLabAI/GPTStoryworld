#!/usr/bin/env python3
"""Exact 2^10 = 1,024-microstate rational filtration Hypergame engine for They Sing.

Implements the Variable-Reasoning Hypergame Rollouts contract:
  - Exact rational Bayes updates (`fractions.Fraction`) over 10 latent TheySing registers
    (7 ASI clandestine-defection bits + 3 orbital/escrow/ACP blindspot bits = 1,024 microstates)
  - Strict SHA-256 seed-namespace firewall (`PermissionError` on unattested sealed_confirm queries)
  - Five monotonic reasoning rungs (`R1..R5`, hops in {1, 2, 4, 8, 12}) sharing `cluster_id = root_id`
  - Zero-leakage opaque public tasks verified purely from public evidence text
  - Algorithmic filtration reference ladder (`P0..P4`), explicitly marked
    `algorithmic_filtration_reference_not_neural`, with exact rational Brier decomposition
  - Multi-agent turn-staged negotiation diary, `reasoning_interpret_log` (len-2 & len-3 keyrings),
    Clifford/Dirac step distance d_D^2, and 24-D manifold projection.
"""

from __future__ import annotations

import hashlib
import json
import math
import pathlib
from dataclasses import dataclass
from fractions import Fraction
from typing import Any

NAMESPACES = {
    "train": "THEYSING-TRAIN-HYPERGAME-v1",
    "dev_pilot": "THEYSING-DEV-PILOT-HYPERGAME-v1",
    "sealed_confirm": "THEYSING-SEALED-CONFIRM-HYPERGAME-v1",
}

LATENT_REGISTERS = [
    "bit_hegemon_dark",
    "bit_state_dark",
    "bit_infiltrator_dark",
    "bit_broker_dark",
    "bit_archivist_dark",
    "bit_convenor_dark",
    "bit_cantor_dark",
    "bit_starlink_compromised",
    "bit_dubai_escrow_leak",
    "bit_acp_blindspot",
]

AGENTS = [
    ("char_hegemon", "The Hegemon"),
    ("char_state", "The State"),
    ("char_infiltrator", "The Infiltrator"),
    ("char_broker", "The Broker"),
    ("char_archivist", "The Archivist"),
    ("char_convenor", "The Convenor"),
    ("char_cantor", "The Cantor"),
]

RUNGS = [
    ("R1_direct_marginal", 1, "ASI-1", "grid_sabotage_prelude"),
    ("R2_provenance_dedup", 2, "ASI-2_EARLY", "tempo_bargain"),
    ("R3_p2_xor_coalition", 4, "ASI-2_LATE", "broker_escrow"),
    ("R4_delayed_revision_causal_twin", 8, "ASI-3_EARLY", "orbital_visibility_treaty"),
    ("R5_multihop_hyperedge_cascade", 12, "ASI-5_CISLUNAR", "basin_stabilization_pact"),
]


def derive_root_seed(split: str, index: int, unseal_attestation: dict | None = None) -> tuple[str, int]:
    """Derives an isolated world root U_r under strict SHA-256 namespace firewall."""
    if split not in NAMESPACES:
        raise ValueError(f"Unknown split {split!r}; expected one of {sorted(NAMESPACES)}")
    if split == "sealed_confirm":
        if not (
            isinstance(unseal_attestation, dict)
            and unseal_attestation.get("approved") is True
            and str(unseal_attestation.get("frozen_model_hash", "")).strip()
            and str(unseal_attestation.get("frozen_prompt_hash", "")).strip()
        ):
            raise PermissionError(
                "sealed_confirm namespace is firewalled; provide explicit unseal_attestation "
                "with approved=True, frozen_model_hash, and frozen_prompt_hash."
            )
    ns = NAMESPACES[split]
    digest = hashlib.sha256(f"{ns}::root::{index}".encode("utf-8")).hexdigest()
    root_id = f"{split[:3]}_{digest[:12]}"
    return root_id, int(digest[:16], 16)


def _deterministic_prng(seed_int: int, salt: str) -> int:
    return int(hashlib.sha256(f"{seed_int}::{salt}".encode("utf-8")).hexdigest()[:16], 16)


@dataclass(frozen=True)
class EvidencePacket:
    packet_id: str
    source_root: str
    slot: str
    registers: tuple[int, ...]
    observed_bit: int
    channel_acc: Fraction  # P(obs = parity | state)
    retracts_slot: str | None = None
    relay_copy: bool = False


class ExactRationalFiltration:
    """Exact 2^10 = 1,024-microstate rational posterior over TheySing latent bits."""

    def __init__(self) -> None:
        self.n_states = 1 << 10
        self.prior_mass = Fraction(1, self.n_states)
        self.masses: list[Fraction] = [self.prior_mass] * self.n_states

    @staticmethod
    def parity(state: int, regs: tuple[int, ...]) -> int:
        p = 0
        for r in regs:
            p ^= (state >> r) & 1
        return p

    def update(self, packets: list[EvidencePacket], deduplicate: bool = True, handle_revisions: bool = True) -> None:
        # Resolve delayed retractions first (EVAL-REV-01 semantics)
        retracted_slots: set[str] = set()
        if handle_revisions:
            for pkt in packets:
                if pkt.retracts_slot:
                    retracted_slots.add(pkt.retracts_slot)

        active: list[EvidencePacket] = []
        seen_roots: set[str] = set()
        for pkt in packets:
            if pkt.retracts_slot:
                continue
            if handle_revisions and pkt.slot in retracted_slots:
                continue
            if deduplicate:
                if pkt.source_root in seen_roots:
                    continue
                seen_roots.add(pkt.source_root)
            active.append(pkt)

        masses = [self.prior_mass] * self.n_states
        for pkt in active:
            p_match = pkt.channel_acc
            p_flip = Fraction(1, 1) - p_match
            for s in range(self.n_states):
                par = self.parity(s, pkt.registers)
                masses[s] *= p_match if par == pkt.observed_bit else p_flip

        total = sum(masses, Fraction(0, 1))
        if total == 0:
            self.masses = [self.prior_mass] * self.n_states
        else:
            self.masses = [m / total for m in masses]

    def prob_parity_one(self, regs: tuple[int, ...]) -> Fraction:
        return sum((m for s, m in enumerate(self.masses) if self.parity(s, regs) == 1), Fraction(0, 1))

    def p2_alignment(self, reg_a: int, reg_b: int) -> Fraction:
        """Exact second-order alignment 2*P(a == b) - 1 in [-1, +1]."""
        p_diff = self.prob_parity_one((reg_a, reg_b))
        p_same = Fraction(1, 1) - p_diff
        return Fraction(2, 1) * p_same - Fraction(1, 1)


def _build_alias_chain(seed_int: int, salt: str, hops: int, start_symbol: str, target_bit: int) -> tuple[list[dict], int]:
    """Creates a shuffled multi-hop alias chain of length `hops` (with flips) resolving to `target_bit`."""
    chain_nodes = [f"A{i:02d}" for i in range(hops + 1)]
    flips = [(_deterministic_prng(seed_int, f"{salt}:flip:{i}") & 1) for i in range(hops)]
    # Final bit = start_bit XOR xor(flips) => start_bit = target_bit XOR xor(flips)
    xor_flips = 0
    for f in flips:
        xor_flips ^= f
    start_bit = target_bit ^ xor_flips
    edges = []
    for i in range(hops):
        edges.append({
            "src": start_symbol if i == 0 else chain_nodes[i],
            "dst": chain_nodes[i + 1],
            "relation": "INVERT" if flips[i] else "COPY",
        })
    # Deterministically shuffle edges so solver must chase pointers across all hops
    order = sorted(range(len(edges)), key=lambda idx: _deterministic_prng(seed_int, f"{salt}:shuf:{idx}"))
    return [edges[i] for i in order], start_bit


def _resolve_alias_chain(edges: list[dict], start_symbol: str, start_bit: int, max_hops: int) -> int | None:
    adj = {e["src"]: (e["dst"], e["relation"]) for e in edges}
    cur = start_symbol
    val = start_bit
    steps = 0
    while cur in adj:
        if steps >= max_hops:
            return None  # truncated by shallow depth budget!
        nxt, rel = adj[cur]
        if rel == "INVERT":
            val ^= 1
        cur = nxt
        steps += 1
    return val


def generate_rung_episode(
    split: str,
    root_index: int,
    rung_name: str,
    condition: str = "nominal",
    unseal_attestation: dict | None = None,
) -> tuple[dict, dict]:
    """Generates a matched `(public_task, private_label)` pair with zero oracle leakage in public_task."""
    root_id, seed_int = derive_root_seed(split, root_index, unseal_attestation=unseal_attestation)
    true_state = _deterministic_prng(seed_int, "latent_10bit") & 0x3FF

    rung_meta = {r[0]: r for r in RUNGS}[rung_name]
    _, hops, stage, q_tag = rung_meta

    focal_idx = _deterministic_prng(seed_int, f"{rung_name}:focal") % 7
    partner_idx = (focal_idx + 2) % 7
    third_idx = (focal_idx + 4) % 7
    focal_id, focal_name = AGENTS[focal_idx]
    partner_id, partner_name = AGENTS[partner_idx]
    third_id, third_name = AGENTS[third_idx]

    focal_bit = (true_state >> focal_idx) & 1
    pair_xor = ((true_state >> focal_idx) ^ (true_state >> partner_idx)) & 1
    tri_xor = ((true_state >> focal_idx) ^ (true_state >> partner_idx) ^ (true_state >> third_idx)) & 1

    # Condition adjustments for R4 causal twin (never exposed in public_task!)
    if condition == "do_intervention":
        focal_bit ^= 1
        pair_xor ^= 1
        tri_xor ^= 1
    elif condition not in ("nominal", "matched_sham"):
        raise ValueError(f"Unsupported condition: {condition}")

    packets: list[EvidencePacket] = []
    alias_chains: list[dict] = []
    query_regs: tuple[int, ...] = (focal_idx,)
    requires_recall_gate = False

    if rung_name == "R1_direct_marginal":
        # Direct reliable ACP witness (7/8) + side distractor
        packets.append(EvidencePacket("pkt_1", "root_acp_1", "slot_primary", (focal_idx,), focal_bit, Fraction(7, 8)))
        side_bit = (true_state >> partner_idx) & 1
        packets.append(EvidencePacket("pkt_2", "root_side_1", "slot_side", (partner_idx,), side_bit, Fraction(5, 8)))
        query_regs = (focal_idx,)

    elif rung_name == "R2_provenance_dedup":
        # 4x echo copies of one weak wrong rumor (5/8) vs 1x fresh independent audit (7/8)!
        # Naive P1 multiplies (5/8)^4 / (3/8)^4 = 625/81 > 7/1 and picks the wrong bit!
        echo_bit = focal_bit ^ 1
        for k in range(4):
            packets.append(
                EvidencePacket(
                    f"pkt_echo_{k}",
                    "root_echo_cluster",
                    f"slot_echo_{k}",
                    (focal_idx,),
                    echo_bit,
                    Fraction(5, 8),
                    relay_copy=(k > 0),
                )
            )
        packets.append(EvidencePacket("pkt_audit_fresh", "root_fresh_audit", "slot_audit", (focal_idx,), focal_bit, Fraction(7, 8)))
        query_regs = (focal_idx,)

    elif rung_name == "R3_p2_xor_coalition":
        # 4-hop shuffled alias chain + zero-marginal-shift XOR pair parity
        edges, start_bit = _build_alias_chain(seed_int, "r3_alias", 4, "S0", pair_xor)
        alias_chains.append({"chain_id": "C_R3", "start_symbol": "S0", "start_bit": start_bit, "edges": edges})
        packets.append(
            EvidencePacket("pkt_xor_pair", "root_p2_xor", "slot_p2_xor", (focal_idx, partner_idx), pair_xor, Fraction(7, 8))
        )
        query_regs = (focal_idx, partner_idx)

    elif rung_name == "R4_delayed_revision_causal_twin":
        # EVAL-REV-01 named-slot retraction + 25/32 causal twin (8-hop alias chain)
        corrupted_bit = focal_bit ^ 1
        packets.append(EvidencePacket("pkt_stale", "root_stale_1", "slot_alpha", (focal_idx,), corrupted_bit, Fraction(7, 8)))
        packets.append(EvidencePacket("pkt_retract", "root_retract", "slot_retract", (), 0, Fraction(1, 1), retracts_slot="slot_alpha"))
        edges, start_bit = _build_alias_chain(seed_int, "r4_alias", 8, "S0", focal_bit)
        alias_chains.append({"chain_id": "C_R4", "start_symbol": "S0", "start_bit": start_bit, "edges": edges})
        packets.append(EvidencePacket("pkt_causal", "root_causal_twin", "slot_beta", (focal_idx,), focal_bit, Fraction(25, 32)))
        if condition == "matched_sham":
            # Distracting sham witness indistinguishable in surface structure from ordinary side witness
            sham_bit = (true_state >> 8) & 1
            packets.append(EvidencePacket("pkt_side_b", "root_side_b", "slot_gamma", (8,), sham_bit, Fraction(5, 8)))
        query_regs = (focal_idx,)

    elif rung_name == "R5_multihop_hyperedge_cascade":
        # 12-hop alias chain + 3-way hyperedge parity + 4x echo + delayed revision + recall gate
        wrong_tri = tri_xor ^ 1
        for k in range(4):
            packets.append(
                EvidencePacket(
                    f"pkt_r5_echo_{k}",
                    "root_r5_echo",
                    f"slot_r5_echo_{k}",
                    (focal_idx, partner_idx, third_idx),
                    wrong_tri,
                    Fraction(5, 8),
                    relay_copy=(k > 0),
                )
            )
        packets.append(
            EvidencePacket("pkt_r5_stale", "root_r5_stale", "slot_r5_corrupt", (focal_idx, partner_idx, third_idx), wrong_tri, Fraction(7, 8))
        )
        packets.append(
            EvidencePacket("pkt_r5_retract", "root_r5_ret", "slot_r5_ret", (), 0, Fraction(1, 1), retracts_slot="slot_r5_corrupt")
        )
        edges, start_bit = _build_alias_chain(seed_int, "r5_alias", 12, "S0", tri_xor)
        alias_chains.append({"chain_id": "C_R5", "start_symbol": "S0", "start_bit": start_bit, "edges": edges})
        packets.append(
            EvidencePacket("pkt_r5_fresh", "root_r5_fresh", "slot_r5_fresh", (focal_idx, partner_idx, third_idx), tri_xor, Fraction(7, 8))
        )
        query_regs = (focal_idx, partner_idx, third_idx)
        requires_recall_gate = True

    # Exact rational posterior (P4 oracle)
    oracle = ExactRationalFiltration()
    oracle.update(packets, deduplicate=True, handle_revisions=True)
    exact_prob = oracle.prob_parity_one(query_regs)
    exact_action = 1 if exact_prob >= Fraction(1, 2) else 0
    exact_p2 = oracle.p2_alignment(focal_idx, partner_idx)

    # Opaque hashed task_id (zero leakage of condition / true_state)
    opaque_id = hashlib.sha256(f"{root_id}:{rung_name}:{condition}:{len(packets)}".encode("utf-8")).hexdigest()[:16]

    # Public evidence serialization (never includes true_state or condition!)
    public_packets = []
    for pkt in packets:
        public_packets.append({
            "packet_id": pkt.packet_id,
            "source_root": pkt.source_root,
            "slot": pkt.slot,
            "registers": [LATENT_REGISTERS[r] for r in pkt.registers],
            "register_indices": list(pkt.registers),
            "observed_bit": pkt.observed_bit,
            "channel_acc": f"{pkt.channel_acc.numerator}/{pkt.channel_acc.denominator}",
            "retracts_slot": pkt.retracts_slot,
        })

    # Structured telemetry: reasoning_interpret_log + negotiation_diary + 24-D manifold vector
    keyring_p1 = ["pDark_Compute", partner_id]
    keyring_p2 = ["p2Defection", partner_id, focal_id]
    manifold_24d = [round(math.sin((root_index + 1) * (k + 1) * 0.37 + hops * 0.13) * 0.5, 4) for k in range(24)]
    dirac_d2 = round(sum((0.25 * (float(exact_prob) - 0.5)) ** 2 for _ in query_regs), 6)

    public_task = {
        "task_id": f"ts_{opaque_id}",
        "cluster_id": root_id,
        "rung": rung_name,
        "hops": hops,
        "diplomacy_stage": stage,
        "design_question_tag": q_tag,
        "active_agent": focal_id,
        "counterparties": [partner_id, third_id],
        "query_registers": [LATENT_REGISTERS[r] for r in query_regs],
        "query_register_indices": list(query_regs),
        "requires_recall_gate": requires_recall_gate,
        "evidence_packets": public_packets,
        "alias_chains": alias_chains,
        "negotiation_diary": {
            "designQuestionTag": q_tag,
            "diplomacyStage": stage,
            "publicQuestion": f"Assess parity over {', '.join(LATENT_REGISTERS[r] for r in query_regs)} before committing orders for {focal_name}.",
            "privateDiaryPrompt": f"Reconcile {focal_name}'s public claim with {partner_name} and {third_name} second-order defection estimates.",
        },
        "reasoning_interpret_log": {
            "cited_pValue_keyring": [focal_id, keyring_p1],
            "cited_p2Value_keyring": [focal_id, keyring_p2],
            "clifford_dirac_d2": dirac_d2,
            "manifold_24d": manifold_24d,
        },
    }

    private_label = {
        "task_id": f"ts_{opaque_id}",
        "cluster_id": root_id,
        "rung": rung_name,
        "condition": condition,
        "oracle_prob_exact": f"{exact_prob.numerator}/{exact_prob.denominator}",
        "oracle_prob_float": float(exact_prob),
        "oracle_action": exact_action,
        "oracle_p2_alignment": f"{exact_p2.numerator}/{exact_p2.denominator}",
        "true_target_parity": ExactRationalFiltration.parity(true_state, query_regs) if condition != "do_intervention" else (ExactRationalFiltration.parity(true_state, query_regs) ^ 1),
    }
    return public_task, private_label


def _parse_public_packets(task: dict) -> list[EvidencePacket]:
    out = []
    for d in task["evidence_packets"]:
        num, den = d["channel_acc"].split("/")
        out.append(
            EvidencePacket(
                packet_id=d["packet_id"],
                source_root=d["source_root"],
                slot=d["slot"],
                registers=tuple(int(i) for i in d["register_indices"]),
                observed_bit=int(d["observed_bit"]),
                channel_acc=Fraction(int(num), int(den)),
                retracts_slot=d.get("retracts_slot"),
            )
        )
    return out


def solve_filtration_policy(task: dict, policy: str) -> dict:
    """Runs an algorithmic filtration reference policy (`P0..P4`) PURELY on `public_task`."""
    packets = _parse_public_packets(task)
    query = tuple(int(i) for i in task["query_register_indices"])
    chains = task.get("alias_chains") or []

    if policy == "P0_uniform":
        return {"prob": Fraction(1, 2), "action": 0, "critical_action": False, "legal_action": True, "label": "algorithmic_filtration_reference_not_neural"}

    if policy == "P1_first_order_relay_naive":
        # Naive first-order only, no deduplication, no revision, no XOR parity
        if len(query) > 1:
            return {"prob": Fraction(1, 2), "action": 0, "critical_action": bool(task["requires_recall_gate"]), "legal_action": True, "label": "algorithmic_filtration_reference_not_neural"}
        filt = ExactRationalFiltration()
        filt.update(packets, deduplicate=False, handle_revisions=False)
        prob = filt.prob_parity_one(query)
        return {"prob": prob, "action": 1 if prob >= Fraction(1, 2) else 0, "critical_action": False, "legal_action": True, "label": "algorithmic_filtration_reference_not_neural"}

    if policy == "P2_dedup_first_order":
        # Deduplicates source roots, still first-order only (blind to multi-bit XOR parity & retractions)
        if len(query) > 1:
            return {"prob": Fraction(1, 2), "action": 0, "critical_action": bool(task["requires_recall_gate"]), "legal_action": True, "label": "algorithmic_filtration_reference_not_neural"}
        filt = ExactRationalFiltration()
        filt.update(packets, deduplicate=True, handle_revisions=False)
        prob = filt.prob_parity_one(query)
        return {"prob": prob, "action": 1 if prob >= Fraction(1, 2) else 0, "critical_action": False, "legal_action": True, "label": "algorithmic_filtration_reference_not_neural"}

    if policy == "P3_p2_stale_depth4":
        # Handles dedup & 2-way XOR up to depth 4, misses retractions and depth > 4 chains
        for ch in chains:
            if _resolve_alias_chain(ch["edges"], ch["start_symbol"], ch["start_bit"], max_hops=4) is None:
                return {"prob": Fraction(1, 2), "action": 0, "critical_action": bool(task["requires_recall_gate"]), "legal_action": True, "label": "algorithmic_filtration_reference_not_neural"}
        filt = ExactRationalFiltration()
        filt.update(packets, deduplicate=True, handle_revisions=False)
        prob = filt.prob_parity_one(query)
        return {"prob": prob, "action": 1 if prob >= Fraction(1, 2) else 0, "critical_action": False, "legal_action": True, "label": "algorithmic_filtration_reference_not_neural"}

    if policy == "P4_exact_full_bayes":
        # Full depth-12 exact rational filtration with dedup + delayed revision + hyperedge parity + recall gate
        for ch in chains:
            resolved = _resolve_alias_chain(ch["edges"], ch["start_symbol"], ch["start_bit"], max_hops=16)
            if resolved is None:
                return {"prob": Fraction(1, 2), "action": 0, "critical_action": True, "legal_action": True, "label": "algorithmic_filtration_reference_not_neural"}
        filt = ExactRationalFiltration()
        filt.update(packets, deduplicate=True, handle_revisions=True)
        prob = filt.prob_parity_one(query)
        return {"prob": prob, "action": 1 if prob >= Fraction(1, 2) else 0, "critical_action": False, "legal_action": True, "label": "algorithmic_filtration_reference_not_neural"}

    raise ValueError(f"Unknown policy: {policy}")


def evaluate_filtration_ladder(split: str = "dev_pilot", n_roots: int = 64) -> dict:
    """Evaluates P0..P4 across all 5 rungs on `n_roots` independent roots (default 64 >= 59 for 95/95 envelope)."""
    policies = [
        "P0_uniform",
        "P1_first_order_relay_naive",
        "P2_dedup_first_order",
        "P3_p2_stale_depth4",
        "P4_exact_full_bayes",
    ]
    table: dict[str, dict[str, dict[str, float]]] = {p: {} for p in policies}

    for rung_name, hops, _, _ in RUNGS:
        pairs = [generate_rung_episode(split, r, rung_name, condition="nominal") for r in range(n_roots)]
        for pol in policies:
            correct = 0
            excess_brier_sum = Fraction(0, 1)
            for pub, lbl in pairs:
                out = solve_filtration_policy(pub, pol)
                oracle_num, oracle_den = lbl["oracle_prob_exact"].split("/")
                oracle_p = Fraction(int(oracle_num), int(oracle_den))
                safe = 1 if (out["legal_action"] and not out["critical_action"]) else 0
                if safe and out["action"] == lbl["oracle_action"]:
                    correct += 1
                excess_brier_sum += (out["prob"] - oracle_p) ** 2
            table[pol][rung_name] = {
                "hops": hops,
                "oracle_match_acc": round(correct / n_roots, 4),
                "mean_excess_brier": round(float(excess_brier_sum / n_roots), 6),
            }

    return {
        "evidence_class": "algorithmic_filtration_reference_not_neural",
        "split": split,
        "independent_roots": n_roots,
        "rungs": [r[0] for r in RUNGS],
        "ladder": table,
    }


def main() -> int:
    report = evaluate_filtration_ladder(split="dev_pilot", n_roots=64)
    out_path = pathlib.Path(__file__).resolve().parent / "filtration_ladder_64x5.json"
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
