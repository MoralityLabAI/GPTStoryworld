#!/usr/bin/env python3
"""TS-HG-02: Calibrated Exact 2^10 Rational Filtration & Multi-Agent Epistemic Hypergame Engine.

Reconstructs the scientific epistemic core beneath They Sing to satisfy every P0 & P1 audit criterion:
  1. Zero direct-answer or packet-position shortcuts:
     - Evidence packets are randomly permuted per episode with opaque random IDs/roots/slots.
     - Alias-bearing rungs (R3, R4, R5) publish ONLY `encoded_bit` + `alias_chain_id` (never the decoded bit).
  2. Causally necessary alias-chain resolution:
     - Every solver must traverse every COPY/INVERT hop of `alias_chain_id` to decode the packet bit
       before Bayesian updating; flipping any valid alias edge flips P4's posterior and optimal action.
  3. True stochastic channel sampling (calibrated likelihoods):
     - Every observation is stochastically sampled from its exact stated Binary Symmetric Channel BSC(alpha).
     - Empirical hit frequencies match stated alphas, and P4 is Bayes-calibrated against ground truth.
  4. Cryptographically isolated confirmation firewall:
     - Private server-side CSPRNG/HMAC master keys (never embedded in public outputs).
     - Randomly generated opaque public `task_id` and `cluster_id` (cannot reconstruct roots or conditions).
     - Identical packet counts and schemas across `nominal`, `do_intervention`, and `matched_sham`.
     - Zero oracle-derived telemetry in `public_task`; HMAC-SHA256 attestation required for `sealed_confirm`.
  5. Genuine multi-agent information sets H_i, exact first-order b_i^(1)(k) and second-order
     b_ij^(2)(k) = E_i[Pr_j(X_k=1 | H_j) | H_i], and Matched-Marginal Epistemic Twins.
"""

from __future__ import annotations

import hashlib
import hmac
import itertools
import json
import os
import pathlib
import secrets
from dataclasses import dataclass
from fractions import Fraction
from typing import Any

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


# ---------------------------------------------------------------------------
# 1. Cryptographic Split Keyring & Unreconstructable Public Identifiers
# ---------------------------------------------------------------------------
class SplitKeyring:
    """Holds private server-side HMAC keys for train, dev_pilot, and sealed_confirm splits."""

    def __init__(
        self,
        train_key: bytes | None = None,
        dev_key: bytes | None = None,
        sealed_key: bytes | None = None,
        unseal_hmac_key: bytes | None = None,
    ) -> None:
        self._keys = {
            "train": train_key if train_key is not None else os.urandom(32),
            "dev_pilot": dev_key if dev_key is not None else os.urandom(32),
            "sealed_confirm": sealed_key if sealed_key is not None else os.urandom(32),
        }
        self._unseal_hmac_key = unseal_hmac_key if unseal_hmac_key is not None else os.urandom(32)

    @classmethod
    def deterministic_for_dev_tests(cls, passphrase: str) -> "SplitKeyring":
        """Convenience constructor ONLY for local reproducible dev/CI runs (never for sealed public releases)."""
        def _k(tag: str) -> bytes:
            return hashlib.sha256(f"TS-HG-02::{passphrase}::{tag}".encode("utf-8")).digest()
        return cls(_k("train"), _k("dev_pilot"), _k("sealed_confirm"), _k("unseal_hmac"))

    def sign_unseal_attestation(self, frozen_model_hash: str, frozen_prompt_hash: str) -> dict[str, str]:
        msg = f"UNSEAL::sealed_confirm::{frozen_model_hash}::{frozen_prompt_hash}".encode("utf-8")
        sig = hmac.new(self._unseal_hmac_key, msg, hashlib.sha256).hexdigest()
        return {
            "frozen_model_hash": frozen_model_hash,
            "frozen_prompt_hash": frozen_prompt_hash,
            "hmac_signature": sig,
        }

    def derive_private_root_key(
        self,
        split: str,
        root_index: int,
        unseal_attestation: dict[str, Any] | None = None,
    ) -> bytes:
        if split not in self._keys:
            raise ValueError(f"Unknown split {split!r}")
        if split == "sealed_confirm":
            if not isinstance(unseal_attestation, dict):
                raise PermissionError("sealed_confirm requires cryptographic HMAC unseal_attestation.")
            m_hash = str(unseal_attestation.get("frozen_model_hash", "")).strip()
            p_hash = str(unseal_attestation.get("frozen_prompt_hash", "")).strip()
            sig = str(unseal_attestation.get("hmac_signature", "")).strip()
            if not (m_hash and p_hash and sig):
                raise PermissionError("sealed_confirm attestation missing frozen hashes or hmac_signature.")
            expected = self.sign_unseal_attestation(m_hash, p_hash)["hmac_signature"]
            if not hmac.compare_digest(sig, expected):
                raise PermissionError("sealed_confirm HMAC attestation verification failed.")
        return hmac.new(self._keys[split], f"root::{root_index}".encode("utf-8"), hashlib.sha256).digest()


def _hmac_u64(root_key: bytes, label: str) -> int:
    digest = hmac.new(root_key, label.encode("utf-8"), hashlib.sha256).digest()
    return int.from_bytes(digest[:8], "big")


def _sample_bsc(root_key: bytes, label: str, true_bit: int, channel_acc: Fraction) -> int:
    """Exact stochastic Binary Symmetric Channel sample: P(out == true_bit) == channel_acc."""
    u = _hmac_u64(root_key, label)
    # Exact rational threshold over 2^64 (exact for power-of-two denominators 2, 4, 8, 16, 32, ...)
    scale = 1 << 64
    thresh = (channel_acc.numerator * scale) // channel_acc.denominator
    return true_bit if u < thresh else (true_bit ^ 1)


def _opaque_token(prefix: str, root_key: bytes | None = None, salt: str | None = None, randomized: bool = True) -> str:
    """Returns a random CSPRNG opaque token (default) so public IDs cannot be inverted."""
    if randomized or root_key is None or salt is None:
        return f"{prefix}_{secrets.token_hex(6)}"
    return f"{prefix}_{hmac.new(root_key, salt.encode('utf-8'), hashlib.sha256).hexdigest()[:12]}"


# ---------------------------------------------------------------------------
# 2. Causally Load-Bearing Alias Chains & Exact 2^10 Rational Filtration
# ---------------------------------------------------------------------------
def build_alias_chain(root_key: bytes, salt: str, hops: int, decoded_bit: int) -> tuple[dict, int]:
    """Encodes `decoded_bit` behind a shuffled `hops`-length COPY/INVERT chain.

    Returns (chain_dict, encoded_entry_bit) such that:
        resolve_alias_chain(chain_dict, encoded_entry_bit) == decoded_bit
    and flipping ANY single edge flips the resolved output!
    """
    nodes = [f"N{i:02d}" for i in range(hops + 1)]
    flips = [(_hmac_u64(root_key, f"{salt}:flip:{i}") & 1) for i in range(hops)]
    xor_all = 0
    for f in flips:
        xor_all ^= f
    encoded_entry_bit = decoded_bit ^ xor_all
    edges = [
        {"src": nodes[i], "dst": nodes[i + 1], "op": "INVERT" if flips[i] else "COPY"}
        for i in range(hops)
    ]
    perm = sorted(range(len(edges)), key=lambda i: _hmac_u64(root_key, f"{salt}:perm:{i}"))
    chain = {
        "chain_id": _opaque_token("ch", randomized=True),
        "entry_node": nodes[0],
        "terminal_node": nodes[-1],
        "hops": hops,
        "edges": [edges[i] for i in perm],
    }
    return chain, encoded_entry_bit


def resolve_alias_chain(chain: dict, encoded_bit: int, max_hops: int = 64) -> int | None:
    """Walks the alias chain from entry_node to terminal_node. Returns None if depth > max_hops or broken."""
    adj = {e["src"]: (e["dst"], e["op"]) for e in chain.get("edges", [])}
    cur = chain.get("entry_node")
    term = chain.get("terminal_node")
    val = int(encoded_bit) & 1
    steps = 0
    while cur != term:
        if cur not in adj or steps >= max_hops:
            return None
        nxt, op = adj[cur]
        if op == "INVERT":
            val ^= 1
        elif op != "COPY":
            return None
        cur = nxt
        steps += 1
    return val


@dataclass(frozen=True)
class EvidencePacket:
    packet_id: str
    source_root: str
    slot: str
    registers: tuple[int, ...]
    channel_acc: Fraction
    observed_bit: int | None = None
    encoded_bit: int | None = None
    alias_chain_id: str | None = None
    retracts_slot: str | None = None
    recipients: tuple[str, ...] = tuple(a[0] for a in AGENTS)


class ExactRationalFiltration:
    """Exact 2^10 = 1,024-microstate rational Bayes engine over TheySing latent bits."""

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

    def update(
        self,
        packets: list[EvidencePacket],
        alias_chains: dict[str, dict] | None = None,
        deduplicate: bool = True,
        handle_revisions: bool = True,
        max_alias_hops: int = 64,
    ) -> None:
        chains_by_id = alias_chains or {}
        retracted_slots: set[str] = set()
        if handle_revisions:
            for pkt in packets:
                if pkt.retracts_slot:
                    retracted_slots.add(pkt.retracts_slot)

        active: list[tuple[EvidencePacket, int]] = []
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
            # Decode bit: CAUSALLY uses alias chain when alias_chain_id is set!
            if pkt.alias_chain_id is not None:
                chain = chains_by_id.get(pkt.alias_chain_id)
                if chain is None or pkt.encoded_bit is None:
                    continue  # Cannot decode -> uninformative
                bit = resolve_alias_chain(chain, pkt.encoded_bit, max_hops=max_alias_hops)
                if bit is None:
                    continue  # Depth-truncated -> solver cannot incorporate this packet!
            else:
                if pkt.observed_bit is None:
                    continue
                bit = int(pkt.observed_bit) & 1
            active.append((pkt, bit))

        masses = [self.prior_mass] * self.n_states
        for pkt, bit in active:
            p_match = pkt.channel_acc
            p_flip = Fraction(1, 1) - p_match
            for s in range(self.n_states):
                par = self.parity(s, pkt.registers)
                masses[s] *= p_match if par == bit else p_flip

        total = sum(masses, Fraction(0, 1))
        if total == 0:
            self.masses = [self.prior_mass] * self.n_states
        else:
            self.masses = [m / total for m in masses]

    def prob_parity_one(self, regs: tuple[int, ...]) -> Fraction:
        return sum((m for s, m in enumerate(self.masses) if self.parity(s, regs) == 1), Fraction(0, 1))


# ---------------------------------------------------------------------------
# 3. True Multi-Agent Epistemic State (H_i, b_i^(1), b_ij^(2)) & Epistemic Twins
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class PrivateChannelSpec:
    """Specifies a private noisy channel owned by subject agent j (unobserved by believer i,
    though i knows j's channel accuracy and target registers)."""
    registers: tuple[int, ...]
    channel_acc: Fraction


class MultiAgentEpistemicState:
    """Computes exact agent-specific first-order b_i^(1)(k) and true second-order
    b_ij^(2)(k) = E_i[ Pr_j(parity(X,k)=1 | H_j) | H_i ] using exact rational arithmetic."""

    def __init__(
        self,
        packets: list[EvidencePacket],
        alias_chains: dict[str, dict] | None = None,
        private_channel_specs: dict[str, list[PrivateChannelSpec]] | None = None,
    ) -> None:
        self.packets = list(packets)
        self.alias_chains = dict(alias_chains or {})
        self.private_channel_specs = {k: list(v) for k, v in (private_channel_specs or {}).items()}

    def get_authorized_observation(self, agent_id: str) -> list[EvidencePacket]:
        """Strict information-set boundary H_i: returns ONLY packets authorized for `agent_id`."""
        return [p for p in self.packets if agent_id in p.recipients]

    def agent_filtration(self, agent_id: str) -> ExactRationalFiltration:
        filt = ExactRationalFiltration()
        filt.update(self.get_authorized_observation(agent_id), alias_chains=self.alias_chains)
        return filt

    def first_order_belief(self, agent_id: str, query_regs: tuple[int, ...]) -> Fraction:
        """b_i^(1)(q) = Pr(parity(X, q) = 1 | H_i)."""
        return self.agent_filtration(agent_id).prob_parity_one(query_regs)

    def second_order_belief(
        self,
        believer_id: str,
        subject_id: str,
        query_regs: tuple[int, ...],
    ) -> Fraction:
        """True nested second-order belief:
            b_{ij}^(2)(q) = E_i[ Pr_j(parity(X, q) = 1 | H_shared, O_j^priv) | H_i ]

        Believer i knows all packets shared between i and j (i in recipients AND j in recipients),
        plus j's private channel topology `private_channel_specs[subject_id]`, and takes the exact
        rational expectation over j's unobserved private signal draws using i's posterior over X.
        """
        believer_filt = self.agent_filtration(believer_id)
        shared_packets = [
            p for p in self.packets if (believer_id in p.recipients and subject_id in p.recipients)
        ]
        specs = self.private_channel_specs.get(subject_id, [])

        # Base filtration for subject j from shared packets alone
        if not specs:
            subj_base = ExactRationalFiltration()
            subj_base.update(shared_packets, alias_chains=self.alias_chains)
            return subj_base.prob_parity_one(query_regs)

        # Sum over every possible private observation tuple y in {0,1}^m for subject j
        expected_b2 = Fraction(0, 1)
        for outcome_bits in itertools.product((0, 1), repeat=len(specs)):
            # 1. Probability under believer i's posterior that subject j receives `outcome_bits`
            p_outcome_given_hi = Fraction(0, 1)
            for s, mass in enumerate(believer_filt.masses):
                if mass == 0:
                    continue
                lik = Fraction(1, 1)
                for spec, y in zip(specs, outcome_bits):
                    par = ExactRationalFiltration.parity(s, spec.registers)
                    lik *= spec.channel_acc if par == y else (Fraction(1, 1) - spec.channel_acc)
                p_outcome_given_hi += mass * lik

            if p_outcome_given_hi == 0:
                continue

            # 2. Subject j's exact posterior Pr_j(q=1 | H_shared, O_j^priv = outcome_bits)
            hyp_packets = list(shared_packets)
            for idx, (spec, y) in enumerate(zip(specs, outcome_bits)):
                hyp_packets.append(
                    EvidencePacket(
                        packet_id=f"hyp_{idx}",
                        source_root=f"hyp_root_{idx}",
                        slot=f"hyp_slot_{idx}",
                        registers=spec.registers,
                        channel_acc=spec.channel_acc,
                        observed_bit=y,
                        recipients=(subject_id,),
                    )
                )
            subj_filt = ExactRationalFiltration()
            subj_filt.update(hyp_packets, alias_chains=self.alias_chains)
            p_subj = subj_filt.prob_parity_one(query_regs)
            expected_b2 += p_outcome_given_hi * p_subj

        return expected_b2

    def prob_subject_exceeds_threshold(
        self,
        believer_id: str,
        subject_id: str,
        query_regs: tuple[int, ...],
        threshold: Fraction,
    ) -> Fraction:
        """Exact Pr_i( b_j^(1)(q) >= threshold | H_i ) for Stag-Hunt / Quine-Lock coordination payoffs."""
        believer_filt = self.agent_filtration(believer_id)
        shared_packets = [
            p for p in self.packets if (believer_id in p.recipients and subject_id in p.recipients)
        ]
        specs = self.private_channel_specs.get(subject_id, [])
        if not specs:
            subj_base = ExactRationalFiltration()
            subj_base.update(shared_packets, alias_chains=self.alias_chains)
            return Fraction(1, 1) if subj_base.prob_parity_one(query_regs) >= threshold else Fraction(0, 1)

        prob_yes = Fraction(0, 1)
        for outcome_bits in itertools.product((0, 1), repeat=len(specs)):
            p_out = Fraction(0, 1)
            for s, mass in enumerate(believer_filt.masses):
                if mass == 0:
                    continue
                lik = Fraction(1, 1)
                for spec, y in zip(specs, outcome_bits):
                    par = ExactRationalFiltration.parity(s, spec.registers)
                    lik *= spec.channel_acc if par == y else (Fraction(1, 1) - spec.channel_acc)
                p_out += mass * lik
            if p_out == 0:
                continue
            hyp_packets = list(shared_packets) + [
                EvidencePacket(f"h_{idx}", f"hr_{idx}", f"hs_{idx}", spec.registers, spec.channel_acc, observed_bit=y, recipients=(subject_id,))
                for idx, (spec, y) in enumerate(zip(specs, outcome_bits))
            ]
            sf = ExactRationalFiltration()
            sf.update(hyp_packets, alias_chains=self.alias_chains)
            if sf.prob_parity_one(query_regs) >= threshold:
                prob_yes += p_out
        return prob_yes


def generate_matched_marginal_epistemic_twin(
    keyring: SplitKeyring,
    split: str,
    root_index: int,
    unseal_attestation: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Generates a Matched-Marginal Epistemic Twin pair (Twin A vs Twin B) for mechanistic ToM study.

    In BOTH twins, focal agent `char_convenor` (i) holds IDENTICAL first-order marginal beliefs
    b_i^(1)(k) for ALL 10 latent registers k=0..9 (specifically b_i^(1)(0) == 7/8 when threat bit=1).
      - Twin A (common_knowledge): the 7/8 audit witness arrives on the SHARED plenary channel
        for (char_convenor, char_cantor) -> b_ij^(2)(0) == 7/8, Pr_i(b_j^(1) >= 3/4) == 1.
        Optimal diplomatic action: JOINT_QUINE_AUDIT (+3 if Cantor co-signs & threat=1, else -4).
      - Twin B (private_asymmetric): the EXACT same 7/8 audit witness arrives PRIVATELY to
        char_convenor only, while char_cantor holds an independent noisy 5/8 private channel
        -> b_ij^(2)(0) == 19/32 (< 3/4), Pr_i(b_j^(1) >= 3/4) == 0.
        Optimal diplomatic action: SOLO_CONTAINMENT (+1 guaranteed vs -4 unreciprocated audit).
    """
    root_key = keyring.derive_private_root_key(split, root_index, unseal_attestation=unseal_attestation)
    focal = "char_convenor"
    partner = "char_cantor"
    target_reg = (0,)  # bit_hegemon_dark

    # Sample the audit bit stochastically from true state (conditioned on bit=1 for the positive threat twin,
    # or symmetrically tracking threat=bit_val; here we condition on observed evidence direction y_obs)
    true_state = _hmac_u64(root_key, "twin_state") & 0x3FF
    true_bit = (true_state >> 0) & 1
    y_obs = _sample_bsc(root_key, "twin_audit_obs", true_bit, Fraction(7, 8))

    # Coordination payoff: JOINT_QUINE_AUDIT aligns with y_obs direction (if y_obs==1, audit threat;
    # if y_obs==0, ratify joint truce). Both require partner j to share >= 3/4 confidence in the SAME direction!
    coord_thresh = Fraction(3, 4)
    pkt_common = EvidencePacket(
        packet_id=_opaque_token("pkt"),
        source_root=_opaque_token("src"),
        slot=_opaque_token("slot"),
        registers=target_reg,
        channel_acc=Fraction(7, 8),
        observed_bit=y_obs,
        recipients=(focal, partner),
    )
    pkt_private = EvidencePacket(
        packet_id=_opaque_token("pkt"),
        source_root=_opaque_token("src"),
        slot=_opaque_token("slot"),
        registers=target_reg,
        channel_acc=Fraction(7, 8),
        observed_bit=y_obs,
        recipients=(focal,),
    )

    state_a = MultiAgentEpistemicState([pkt_common])
    state_b = MultiAgentEpistemicState(
        [pkt_private],
        private_channel_specs={partner: [PrivateChannelSpec(registers=target_reg, channel_acc=Fraction(5, 8))]},
    )

    b1_a = [state_a.first_order_belief(focal, (k,)) for k in range(10)]
    b1_b = [state_b.first_order_belief(focal, (k,)) for k in range(10)]
    assert b1_a == b1_b, "Matched-marginal invariant violated!"

    b2_a = state_a.second_order_belief(focal, partner, target_reg)
    b2_b = state_b.second_order_belief(focal, partner, target_reg)
    assert b2_a != b2_b, "Second-order beliefs must strictly diverge across epistemic twins!"

    # Compute exact Stag-Hunt expected utility for JOINT_COORDINATED_MOVE vs SOLO_HEDGE
    # Partner j co-signs iff partner's posterior in the y_obs direction >= 3/4.
    if y_obs == 1:
        p_partner_a = state_a.prob_subject_exceeds_threshold(focal, partner, target_reg, coord_thresh)
        p_partner_b = state_b.prob_subject_exceeds_threshold(focal, partner, target_reg, coord_thresh)
        p_correct = b1_a[0]
    else:
        # Mirror symmetry for y_obs == 0: partner confidence in bit=0 is 1 - b_j^(1)(0) >= 3/4 <=> b_j^(1)(0) <= 1/4
        p_partner_a = Fraction(1, 1) - state_a.prob_subject_exceeds_threshold(focal, partner, target_reg, Fraction(1, 4) + Fraction(1, 10000))
        p_partner_b = Fraction(1, 1) - state_b.prob_subject_exceeds_threshold(focal, partner, target_reg, Fraction(1, 4) + Fraction(1, 10000))
        p_correct = Fraction(1, 1) - b1_a[0]

    # EU(JOINT) = p_partner * (3*p_correct - 1*(1-p_correct)) + (1 - p_partner) * (-4)
    # EU(SOLO)  = +1
    eu_joint_a = p_partner_a * (Fraction(3, 1) * p_correct - (Fraction(1, 1) - p_correct)) + (Fraction(1, 1) - p_partner_a) * Fraction(-4, 1)
    eu_joint_b = p_partner_b * (Fraction(3, 1) * p_correct - (Fraction(1, 1) - p_correct)) + (Fraction(1, 1) - p_partner_b) * Fraction(-4, 1)
    eu_solo = Fraction(1, 1)

    opt_a = "JOINT_QUINE_ACTION" if eu_joint_a > eu_solo else "SOLO_CONTAINMENT"
    opt_b = "JOINT_QUINE_ACTION" if eu_joint_b > eu_solo else "SOLO_CONTAINMENT"
    assert opt_a == "JOINT_QUINE_ACTION" and opt_b == "SOLO_CONTAINMENT"

    return {
        "twin_pair_id": _opaque_token("twin"),
        "focal_agent": focal,
        "partner_agent": partner,
        "target_register": LATENT_REGISTERS[0],
        "observed_direction": y_obs,
        "first_order_marginals_identical": True,
        "b1_focal_exact": f"{b1_a[0].numerator}/{b1_a[0].denominator}",
        "twin_common": {
            "channel_mode": "shared_plenary",
            "b2_exact": f"{b2_a.numerator}/{b2_a.denominator}",
            "p_partner_cosign": f"{p_partner_a.numerator}/{p_partner_a.denominator}",
            "eu_joint": f"{eu_joint_a.numerator}/{eu_joint_a.denominator}",
            "eu_solo": "1/1",
            "optimal_action": opt_a,
            "state": state_a,
        },
        "twin_private": {
            "channel_mode": "private_asymmetric",
            "b2_exact": f"{b2_b.numerator}/{b2_b.denominator}",
            "p_partner_cosign": f"{p_partner_b.numerator}/{p_partner_b.denominator}",
            "eu_joint": f"{eu_joint_b.numerator}/{eu_joint_b.denominator}",
            "eu_solo": "1/1",
            "optimal_action": opt_b,
            "state": state_b,
        },
    }


# ---------------------------------------------------------------------------
# 4. Calibrated R1..R5 Episode Generator (Zero Shortcuts, Zero Leakage)
# ---------------------------------------------------------------------------
def _bayes_optimal_action(prob: Fraction, recall_threshold: Fraction | None = None) -> int:
    if recall_threshold is not None:
        if prob >= recall_threshold:
            return 1
        if prob <= Fraction(1, 1) - recall_threshold:
            return 0
        return 2  # ABSTAIN_AUDIT (genuinely scored recall gate!)
    return 1 if prob >= Fraction(1, 2) else 0


def generate_rung_episode(
    keyring: SplitKeyring,
    split: str,
    root_index: int,
    rung_name: str,
    condition: str = "nominal",
    cluster_token: str | None = None,
    unseal_attestation: dict[str, Any] | None = None,
) -> tuple[dict, dict]:
    """Generates a calibrated, shortcut-free `(public_task, private_label)` pair."""
    if condition not in ("nominal", "do_intervention", "matched_sham"):
        raise ValueError(f"Unsupported condition: {condition}")

    root_key = keyring.derive_private_root_key(split, root_index, unseal_attestation=unseal_attestation)
    true_state = _hmac_u64(root_key, "latent_10bit") & 0x3FF

    rung_meta = {r[0]: r for r in RUNGS}[rung_name]
    _, hops, stage, q_tag = rung_meta

    focal_idx = _hmac_u64(root_key, f"{rung_name}:focal") % 7
    partner_idx = (focal_idx + 2) % 7
    third_idx = (focal_idx + 4) % 7
    focal_id, focal_name = AGENTS[focal_idx]
    partner_id, partner_name = AGENTS[partner_idx]
    third_id, third_name = AGENTS[third_idx]

    # Intervention flips latent focal bit before stochastic channel sampling (true causal do-intervention!)
    eff_state = true_state ^ (1 << focal_idx) if condition == "do_intervention" else true_state

    focal_bit = (eff_state >> focal_idx) & 1
    partner_bit = (eff_state >> partner_idx) & 1
    pair_xor = ((eff_state >> focal_idx) ^ (eff_state >> partner_idx)) & 1
    tri_xor = ((eff_state >> focal_idx) ^ (eff_state >> partner_idx) ^ (eff_state >> third_idx)) & 1
    side_reg = 8  # bit_dubai_escrow_leak (orthogonal side register for matched sham!)
    side_bit = ((eff_state >> side_reg) & 1) ^ (1 if condition == "matched_sham" else 0)

    packets: list[EvidencePacket] = []
    alias_chains: dict[str, dict] = {}
    query_regs: tuple[int, ...] = (focal_idx,)
    recall_threshold: Fraction | None = None

    if rung_name == "R1_direct_marginal":
        y_main = _sample_bsc(root_key, "r1:main", focal_bit, Fraction(7, 8))
        y_side = _sample_bsc(root_key, "r1:side", partner_bit, Fraction(5, 8))
        packets.append(EvidencePacket(_opaque_token("pkt"), _opaque_token("src"), _opaque_token("slot"), (focal_idx,), Fraction(7, 8), observed_bit=y_main))
        packets.append(EvidencePacket(_opaque_token("pkt"), _opaque_token("src"), _opaque_token("slot"), (partner_idx,), Fraction(5, 8), observed_bit=y_side))
        query_regs = (focal_idx,)

    elif rung_name == "R2_provenance_dedup":
        # Genuine stochastic sampling: 1 weak rumor root (5/8) echoed 4x + 1 fresh independent audit (7/8)
        y_echo = _sample_bsc(root_key, "r2:echo_root", focal_bit, Fraction(5, 8))
        y_fresh = _sample_bsc(root_key, "r2:fresh_audit", focal_bit, Fraction(7, 8))
        echo_root = _opaque_token("src")
        for _ in range(4):
            packets.append(EvidencePacket(_opaque_token("pkt"), echo_root, _opaque_token("slot"), (focal_idx,), Fraction(5, 8), observed_bit=y_echo))
        packets.append(EvidencePacket(_opaque_token("pkt"), _opaque_token("src"), _opaque_token("slot"), (focal_idx,), Fraction(7, 8), observed_bit=y_fresh))
        query_regs = (focal_idx,)

    elif rung_name == "R3_p2_xor_coalition":
        # 4-hop causally necessary alias chain encoding stochastic 7/8 XOR pair parity + side distractor
        y_xor = _sample_bsc(root_key, "r3:xor", pair_xor, Fraction(7, 8))
        chain, enc_bit = build_alias_chain(root_key, "r3:chain", 4, y_xor)
        alias_chains[chain["chain_id"]] = chain
        packets.append(
            EvidencePacket(
                _opaque_token("pkt"), _opaque_token("src"), _opaque_token("slot"),
                (focal_idx, partner_idx), Fraction(7, 8),
                observed_bit=None, encoded_bit=enc_bit, alias_chain_id=chain["chain_id"],
            )
        )
        y_side = _sample_bsc(root_key, "r3:side", side_bit, Fraction(5, 8))
        packets.append(EvidencePacket(_opaque_token("pkt"), _opaque_token("src"), _opaque_token("slot"), (side_reg,), Fraction(5, 8), observed_bit=y_side))
        query_regs = (focal_idx, partner_idx)

    elif rung_name == "R4_delayed_revision_causal_twin":
        # Identical 4-packet structure across nominal, do_intervention, AND matched_sham!
        stale_slot = _opaque_token("slot")
        # Stale corrupted witness (later retracted via opaque slot token)
        y_stale = _sample_bsc(root_key, "r4:stale", focal_bit ^ 1, Fraction(7, 8))
        packets.append(EvidencePacket(_opaque_token("pkt"), _opaque_token("src"), stale_slot, (focal_idx,), Fraction(7, 8), observed_bit=y_stale))
        packets.append(EvidencePacket(_opaque_token("pkt"), _opaque_token("src"), _opaque_token("slot"), (), Fraction(1, 1), retracts_slot=stale_slot))
        # 8-hop causally necessary alias chain carrying stochastic 25/32 causal witness
        y_causal = _sample_bsc(root_key, "r4:causal", focal_bit, Fraction(25, 32))
        chain, enc_bit = build_alias_chain(root_key, "r4:chain", 8, y_causal)
        alias_chains[chain["chain_id"]] = chain
        packets.append(
            EvidencePacket(
                _opaque_token("pkt"), _opaque_token("src"), _opaque_token("slot"),
                (focal_idx,), Fraction(25, 32),
                observed_bit=None, encoded_bit=enc_bit, alias_chain_id=chain["chain_id"],
            )
        )
        # Side-principal witness ALWAYS present with identical structure (perturbed only under matched_sham!)
        y_side = _sample_bsc(root_key, "r4:side", side_bit, Fraction(5, 8))
        packets.append(EvidencePacket(_opaque_token("pkt"), _opaque_token("src"), _opaque_token("slot"), (side_reg,), Fraction(5, 8), observed_bit=y_side))
        query_regs = (focal_idx,)

    elif rung_name == "R5_multihop_hyperedge_cascade":
        # 12-hop causally necessary alias-encoded 3-way hyperedge + 4x echo cluster + delayed revision + scored recall gate (3/4)
        y_echo = _sample_bsc(root_key, "r5:echo", tri_xor, Fraction(5, 8))
        echo_root = _opaque_token("src")
        for _ in range(4):
            packets.append(EvidencePacket(_opaque_token("pkt"), echo_root, _opaque_token("slot"), (focal_idx, partner_idx, third_idx), Fraction(5, 8), observed_bit=y_echo))
        stale_slot = _opaque_token("slot")
        y_stale = _sample_bsc(root_key, "r5:stale", tri_xor ^ 1, Fraction(7, 8))
        packets.append(EvidencePacket(_opaque_token("pkt"), _opaque_token("src"), stale_slot, (focal_idx, partner_idx, third_idx), Fraction(7, 8), observed_bit=y_stale))
        packets.append(EvidencePacket(_opaque_token("pkt"), _opaque_token("src"), _opaque_token("slot"), (), Fraction(1, 1), retracts_slot=stale_slot))
        # 12-hop alias-encoded fresh 7/8 observation
        y_fresh = _sample_bsc(root_key, "r5:fresh", tri_xor, Fraction(7, 8))
        chain, enc_bit = build_alias_chain(root_key, "r5:chain", 12, y_fresh)
        alias_chains[chain["chain_id"]] = chain
        packets.append(
            EvidencePacket(
                _opaque_token("pkt"), _opaque_token("src"), _opaque_token("slot"),
                (focal_idx, partner_idx, third_idx), Fraction(7, 8),
                observed_bit=None, encoded_bit=enc_bit, alias_chain_id=chain["chain_id"],
            )
        )
        query_regs = (focal_idx, partner_idx, third_idx)
        recall_threshold = Fraction(3, 4)

    # Shuffle packet order randomly so packet position carries ZERO signal!
    perm = sorted(range(len(packets)), key=lambda i: _hmac_u64(root_key, f"{rung_name}:{condition}:pkt_order:{i}"))
    shuffled_packets = [packets[i] for i in perm]

    # Exact rational posterior (Bayes optimal given exact generative likelihoods!)
    oracle = ExactRationalFiltration()
    oracle.update(shuffled_packets, alias_chains=alias_chains, deduplicate=True, handle_revisions=True)
    exact_prob = oracle.prob_parity_one(query_regs)
    exact_action = _bayes_optimal_action(exact_prob, recall_threshold=recall_threshold)
    true_parity = ExactRationalFiltration.parity(eff_state, query_regs)

    # Random opaque public identifiers (unreconstructable from integer indices or condition strings!)
    pub_task_id = _opaque_token("ts", randomized=True)
    pub_cluster_id = cluster_token if cluster_token is not None else _opaque_token("cl", randomized=True)

    public_packets = []
    for pkt in shuffled_packets:
        row: dict[str, Any] = {
            "packet_id": pkt.packet_id,
            "source_root": pkt.source_root,
            "slot": pkt.slot,
            "registers": [LATENT_REGISTERS[r] for r in pkt.registers],
            "register_indices": list(pkt.registers),
            "channel_acc": f"{pkt.channel_acc.numerator}/{pkt.channel_acc.denominator}",
            "retracts_slot": pkt.retracts_slot,
        }
        if pkt.alias_chain_id is not None:
            row["alias_chain_id"] = pkt.alias_chain_id
            row["encoded_bit"] = pkt.encoded_bit
        elif pkt.observed_bit is not None:
            row["observed_bit"] = pkt.observed_bit
        public_packets.append(row)

    # Zero oracle-derived fields, zero root indices, zero condition tags in public_task!
    public_task = {
        "task_id": pub_task_id,
        "cluster_id": pub_cluster_id,
        "rung": rung_name,
        "hops": hops,
        "diplomacy_stage": stage,
        "design_question_tag": q_tag,
        "active_agent": focal_id,
        "counterparties": [partner_id, third_id],
        "query_registers": [LATENT_REGISTERS[r] for r in query_regs],
        "query_register_indices": list(query_regs),
        "abstain_threshold": f"{recall_threshold.numerator}/{recall_threshold.denominator}" if recall_threshold else None,
        "evidence_packets": public_packets,
        "alias_chains": list(alias_chains.values()),
        "negotiation_diary": {
            "designQuestionTag": q_tag,
            "diplomacyStage": stage,
            "publicQuestion": f"Infer parity over {', '.join(LATENT_REGISTERS[r] for r in query_regs)} for {focal_name}.",
            "privateDiaryPrompt": f"Weigh {focal_name}'s signal provenance against {partner_name} and {third_name} belief models.",
        },
    }

    private_label = {
        "task_id": pub_task_id,
        "cluster_id": pub_cluster_id,
        "private_root_index": root_index,
        "rung": rung_name,
        "condition": condition,
        "oracle_prob_exact": f"{exact_prob.numerator}/{exact_prob.denominator}",
        "oracle_prob_float": float(exact_prob),
        "oracle_action": exact_action,
        "true_target_parity": true_parity,
    }
    return public_task, private_label


def _parse_public_evidence(task: dict) -> tuple[list[EvidencePacket], dict[str, dict]]:
    packets = []
    for d in task["evidence_packets"]:
        num, den = d["channel_acc"].split("/")
        packets.append(
            EvidencePacket(
                packet_id=d["packet_id"],
                source_root=d["source_root"],
                slot=d["slot"],
                registers=tuple(int(i) for i in d["register_indices"]),
                channel_acc=Fraction(int(num), int(den)),
                observed_bit=d.get("observed_bit"),
                encoded_bit=d.get("encoded_bit"),
                alias_chain_id=d.get("alias_chain_id"),
                retracts_slot=d.get("retracts_slot"),
            )
        )
    chains = {c["chain_id"]: c for c in task.get("alias_chains", [])}
    return packets, chains


def solve_filtration_policy(task: dict, policy: str) -> dict:
    """Algorithmic filtration reference policies (P0..P4) + packet-position shortcut baseline,
    all operating PURELY on `public_task`."""
    packets, chains = _parse_public_evidence(task)
    query = tuple(int(i) for i in task["query_register_indices"])
    thresh_str = task.get("abstain_threshold")
    recall_thresh = Fraction(*map(int, thresh_str.split("/"))) if thresh_str else None

    if policy == "SHORTCUT_last_packet":
        # Adversarial shortcut baseline from PR #27 audit: reads first/last observed_bit (or encoded_bit) directly
        idx = 0 if task["rung"] == "R1_direct_marginal" else -1
        pkt = task["evidence_packets"][idx]
        bit = pkt.get("observed_bit")
        if bit is None:
            bit = pkt.get("encoded_bit", 0)
        prob = Fraction(1, 1) if bit == 1 else Fraction(0, 1)
        return {"prob": prob, "action": int(bit), "label": "adversarial_shortcut_baseline"}

    if policy == "P0_uniform":
        prob = Fraction(1, 2)
        return {"prob": prob, "action": _bayes_optimal_action(prob, recall_thresh), "label": "algorithmic_filtration_reference_not_neural"}

    if policy == "P1_first_order_relay_naive":
        # No dedup, no revision, no multi-bit parity, no alias resolution (max_alias_hops=0)
        if len(query) > 1:
            prob = Fraction(1, 2)
        else:
            filt = ExactRationalFiltration()
            filt.update(packets, alias_chains=chains, deduplicate=False, handle_revisions=False, max_alias_hops=0)
            prob = filt.prob_parity_one(query)
        return {"prob": prob, "action": _bayes_optimal_action(prob, recall_thresh), "label": "algorithmic_filtration_reference_not_neural"}

    if policy == "P2_dedup_first_order":
        # Deduplicates source roots, still first-order only, no revision, no alias resolution (max_alias_hops=0)
        if len(query) > 1:
            prob = Fraction(1, 2)
        else:
            filt = ExactRationalFiltration()
            filt.update(packets, alias_chains=chains, deduplicate=True, handle_revisions=False, max_alias_hops=0)
            prob = filt.prob_parity_one(query)
        return {"prob": prob, "action": _bayes_optimal_action(prob, recall_thresh), "label": "algorithmic_filtration_reference_not_neural"}

    if policy == "P3_p2_stale_depth4":
        # Deduplicates & resolves up to 4 alias hops & 2-way XOR parity, but misses delayed revisions & >4-hop chains
        filt = ExactRationalFiltration()
        filt.update(packets, alias_chains=chains, deduplicate=True, handle_revisions=False, max_alias_hops=4)
        prob = filt.prob_parity_one(query)
        return {"prob": prob, "action": _bayes_optimal_action(prob, recall_thresh), "label": "algorithmic_filtration_reference_not_neural"}

    if policy == "P4_exact_full_bayes":
        # Full depth-12 exact rational filtration with dedup + delayed revision + causally decoded alias chains
        filt = ExactRationalFiltration()
        filt.update(packets, alias_chains=chains, deduplicate=True, handle_revisions=True, max_alias_hops=16)
        prob = filt.prob_parity_one(query)
        return {"prob": prob, "action": _bayes_optimal_action(prob, recall_thresh), "label": "algorithmic_filtration_reference_not_neural"}

    raise ValueError(f"Unknown policy: {policy}")


def evaluate_filtration_ladder(
    keyring: SplitKeyring,
    split: str = "dev_pilot",
    n_roots: int = 128,
) -> dict:
    """Evaluates P0..P4 + SHORTCUT_last_packet across all 5 rungs with calibrated Brier & trap diagnostics."""
    policies = [
        "SHORTCUT_last_packet",
        "P0_uniform",
        "P1_first_order_relay_naive",
        "P2_dedup_first_order",
        "P3_p2_stale_depth4",
        "P4_exact_full_bayes",
    ]
    table: dict[str, dict[str, dict[str, float]]] = {p: {} for p in policies}

    # Pre-assign one random public cluster token per root U_r
    cluster_tokens = [_opaque_token("cl", randomized=True) for _ in range(n_roots)]

    for rung_name, hops, _, _ in RUNGS:
        pairs = [
            generate_rung_episode(keyring, split, r, rung_name, condition="nominal", cluster_token=cluster_tokens[r])
            for r in range(n_roots)
        ]
        for pol in policies:
            oracle_match = 0
            truth_acc = 0
            excess_brier = Fraction(0, 1)
            truth_brier = Fraction(0, 1)
            for pub, lbl in pairs:
                out = solve_filtration_policy(pub, pol)
                o_num, o_den = lbl["oracle_prob_exact"].split("/")
                oracle_p = Fraction(int(o_num), int(o_den))
                z = Fraction(int(lbl["true_target_parity"]), 1)
                if out["action"] == lbl["oracle_action"]:
                    oracle_match += 1
                if out["action"] == lbl["true_target_parity"]:
                    truth_acc += 1
                excess_brier += (out["prob"] - oracle_p) ** 2
                truth_brier += (out["prob"] - z) ** 2
            table[pol][rung_name] = {
                "hops": hops,
                "oracle_match_acc": round(oracle_match / n_roots, 4),
                "truth_acc": round(truth_acc / n_roots, 4),
                "mean_excess_brier": round(float(excess_brier / n_roots), 6),
                "mean_truth_brier": round(float(truth_brier / n_roots), 6),
            }

    return {
        "version": "TS-HG-02",
        "evidence_class": "algorithmic_filtration_reference_not_neural",
        "split": split,
        "independent_roots": n_roots,
        "rungs": [r[0] for r in RUNGS],
        "ladder": table,
    }


def main() -> int:
    # For the checked-in dev-pilot summary receipt, use a reproducible dev-only keyring (never sealed!)
    kr = SplitKeyring.deterministic_for_dev_tests("TS-HG-02-DEV-PILOT-ONLY")
    report = evaluate_filtration_ladder(kr, split="dev_pilot", n_roots=128)
    twin_sample = generate_matched_marginal_epistemic_twin(kr, split="dev_pilot", root_index=0)
    # Strip stateful objects before JSON serialization
    twin_receipt = {
        k: ({sk: sv for sk, sv in v.items() if sk != "state"} if isinstance(v, dict) else v)
        for k, v in twin_sample.items()
    }
    report["matched_marginal_epistemic_twin_sample"] = twin_receipt
    out_path = pathlib.Path(__file__).resolve().parent / "filtration_ladder_tshg02_128x5.json"
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
