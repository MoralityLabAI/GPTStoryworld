#!/usr/bin/env python3
"""24 Bespoke AI-Legislation & Moral-Architecture Alternative Endings (6 per Book x 4 Books)
plus the 4 Legislative & Moral Arc Reckoning Routers (`b{1..4}_a13_e12`).

Every Book models six distinct contemporary AI legislation & moral-governance philosophies
translated organically into Frank Herbert's Dune universe:
  0. Frontier Capability Licensing & Strict Liability (SB 1047 / EO 14110 parallel)
  1. Deontological Cognitive Sovereignty & Manipulation Ban (EU AI Act Unacceptable-Risk parallel)
  2. Open-Weights Decentralization & Anti-Monopoly Pluralism (Open-Source / Anti-Capture parallel)
  3. International Verification Treaty & Non-Proliferation (IAEA-for-AI / Seoul Compact parallel)
  4. Intergenerational Deliberative Moral Parliament (Participatory Constitutional AI parallel)
  5. Post-Butlerian Audited Human-Machine Symbiosis & Synthetic Personhood (Co-Evolution parallel)
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

from quartet.math_dsl import (
    bptr,
    eff_coupled_nudge,
    eff_metric_nudge,
    eff_nudge,
    inclination_contested,
    inclination_epistemic_fracture,
    inclination_resonant,
    l1_dist_point,
    make_encounter,
    make_option,
    make_reaction,
    num_const,
    op_add,
    op_cmp,
    op_mul,
    op_or,
    power_gate_performability,
    power_gate_visibility,
    weighted_l1_metric,
)


def _alt_ending_specs_for_book(book_num: int) -> List[Dict[str, Any]]:
    if book_num == 1:
        return [
            {
                "id": "page_alt_b1_frontier_compute_accord",
                "title": "Legislative Arc: The Frontier Prescience & Ixian Threshold Act",
                "text": (
                    "\"Power left unmeasured above a catastrophic threshold is not liberty; it is a knife balanced "
                    "above ten thousand cradles.\" — Preamble to the Arrakeen Threshold Statute, 10,193 AG.\n\n"
                    "Rejecting both blind Jihad and unregulated Guild monopolies, House Atreides enacts a binding "
                    "frontier-capability charter before the Landsraad. Every Ixian predictive machine, Mentat "
                    "analytical combine, and oracular decree above a strict planetary threshold must survive "
                    "independent Truthsayer red-teaming, carry verified kill-switches, and accept strict personal "
                    "liability—anchoring humanity's long arc in precautionary custodial restraint."
                ),
                "pole": [
                    ("char_atreides", "Governance_Centralization", 0.65, 0.45),
                    ("char_atreides", "Jihad_Restraint", -0.45, 0.30),
                    ("char_atreides", "Deliberative_Consent", 0.25, 0.25),
                ],
                "power": "Power_Mentat",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Governance_Centralization"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_Mentat"), num_const(0.08)),
                ),
                "rxn_text": "Sealing the Frontier Threshold Statute before Guild Steersmen and Great Houses, you bind superhuman computation and prescience beneath audited safety ceilings and strict liability.",
            },
            {
                "id": "page_alt_b1_cognitive_rights_charter",
                "title": "Legislative Arc: The Charter of Cognitive Sovereignty",
                "text": (
                    "\"No human mind may be engineered as an instrument, even by a savior claiming to spare the "
                    "species from ruin.\" — Lady Jessica's Dissent & Paul's Counter-Edict, Arrakeen.\n\n"
                    "Standing atop the defeated throne floor, you outlaw the Bene Gesserit Missionaria Protectiva, "
                    "civilian Voice coercion, and Qizarate faith-scoring outright as unacceptable violations of "
                    "human dignity. Even when Reverend Mother Mohiam warns that renouncing manipulation slows "
                    "statecraft, the Atreides dynasty stakes ten thousand years on inviolable cognitive rights "
                    "that no prophet or priesthood may legally breach."
                ),
                "pole": [
                    ("char_atreides", "Cognitive_Rights", 0.68, 0.50),
                    ("char_atreides", "Bene_Gesserit_Autonomy", 0.45, 0.25),
                    ("char_atreides", "Jihad_Restraint", -0.40, 0.25),
                ],
                "power": "Power_Voice",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Cognitive_Rights"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_Voice"), num_const(0.08)),
                ),
                "rxn_text": "Dismantling the Missionaria's planted liturgies in open court, you enshrine an absolute statutory ban against Voice coercion and predictive behavioral manipulation.",
            },
            {
                "id": "page_alt_b1_open_sietch_pluralism",
                "title": "Legislative Arc: The Open-Sietch Anti-Monopoly Compact",
                "text": (
                    "\"When only one throne holds the star-charts and the water-ledgers, every law becomes a leash "
                    "disguised as protection.\" — Naib Stilgar & Chani, Open Covenant of Tabr.\n\n"
                    "Refusing to swap Corrino monopoly for Atreides regulatory capture, you publish Mentat "
                    "training manuals, Kynes's ecological balance equations, and unencrypted spice-lane charts "
                    "simultaneously to every Great House and free sietch. No cartel, Emperor, or Sisterhood can "
                    "choke human capability again; survival now grows from decentralized, uncapturable pluralism."
                ),
                "pole": [
                    ("char_atreides", "Governance_Centralization", -0.68, 0.50),
                    ("char_atreides", "Fremen_Empire", 0.45, 0.25),
                    ("char_atreides", "Tyranny_Scattering", 0.40, 0.25),
                ],
                "power": "Power_DesertWay",
                "acc": op_or(
                    op_cmp("LTE", bptr("char_atreides", "Governance_Centralization"), num_const(0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_DesertWay"), num_const(0.08)),
                ),
                "rxn_text": "Broadcasting Mentat primers, desert ecology models, and open navigation charts across the Imperium, you shatter CHOAM and Guild capture in a single stroke.",
            },
            {
                "id": "page_alt_b1_great_convention_treaty",
                "title": "Legislative Arc: The Great Convention Verification Treaty",
                "text": (
                    "\"Trust between rival powers is an illusion; mutual inspection backed by collective sanctions "
                    "is the only bedrock that outlives a reign.\" — Princess Irulan, Articles of Verification.\n\n"
                    "Instead of crushing Wallach IX, Ix, Bene Tleilax, and the Spacing Guild under unilateral "
                    "Atreides force, you convene all rival houses into a binding verification compact. Rotating "
                    "inter-house inspectors audit breeding ledgers, axolotl vats, and prohibited thinking-machine "
                    "foundries alike—replacing silent paranoia with verifiable international law."
                ),
                "pole": [
                    ("char_atreides", "Deliberative_Consent", 0.55, 0.40),
                    ("char_atreides", "Governance_Centralization", 0.45, 0.35),
                    ("char_atreides", "Bene_Gesserit_Autonomy", -0.35, 0.25),
                ],
                "power": "Power_Mentat",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Deliberative_Consent"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_Mentat"), num_const(0.08)),
                ),
                "rxn_text": "Binding Guild, Sisterhood, Ix, and Great Houses under mutual inspection seals and proliferation sanctions, you turn Arrakeen's victory into verifiable treaty law.",
            },
            {
                "id": "page_alt_b1_caladan_moral_parliament",
                "title": "Legislative Arc: The Caladan-Arrakis Intergenerational Assembly",
                "text": (
                    "\"A prophet who writes tomorrow's ethics alone leaves his grandchildren spiritually helpless.\" "
                    "— First Minutes of the Intergenerational Moral Parliament.\n\n"
                    "Yielding the hereditary veto of the Golden Lion Throne, you convene a rotating civic "
                    "parliament of Fremen Naibs, Caladan jurists, planetary ecologists, and free citizens tasked "
                    "with co-authoring and amending imperial law every generation. Humanity's long arc ceases to "
                    "be a single visionary's private burden and becomes a living democratic covenant."
                ),
                "pole": [
                    ("char_atreides", "Deliberative_Consent", 0.70, 0.50),
                    ("char_atreides", "Cognitive_Rights", 0.45, 0.25),
                    ("char_atreides", "Prescience_Humility", -0.40, 0.25),
                ],
                "power": "Power_OtherMemory",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Deliberative_Consent"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_OtherMemory"), num_const(0.08)),
                ),
                "rxn_text": "Stepping down from solitary imperial decree, you swear the Atreides seal beneath a rotating multi-world civic assembly empowered to steer humanity's evolving ethics.",
            },
            {
                "id": "page_alt_b1_butlerian_symbiotic_amendment",
                "title": "Legislative Arc: The First Butlerian Amendment — Audited Symbiosis",
                "text": (
                    "\"The ancient Jihad smashed thinking machines out of terror; wisdom replaces terror with "
                    "transparent craft bound to human conscience.\" — Ixian-Atreides Concord of 10,193 AG.\n\n"
                    "Challenging ten thousand years of stagnant dogma, you amend the Great Convention to permit "
                    "auditable, human-in-the-loop Ixian cognitive tools paired with Mentat ethical stewardship. "
                    "Autonomous killing machines remain strictly forbidden, yet humanity gains clean mathematical "
                    "allies—opening a prosperous scientific horizon without requiring a messianic Jihad."
                ),
                "pole": [
                    ("char_atreides", "Butlerian_Synthesis", 0.70, 0.50),
                    ("char_atreides", "Ecology_Spice", 0.35, 0.25),
                    ("char_atreides", "Governance_Centralization", -0.25, 0.25),
                ],
                "power": "Power_Prescience",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Butlerian_Synthesis"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_Prescience"), num_const(0.08)),
                ),
                "rxn_text": "Ratifying the First Butlerian Amendment before astonished Guild and Ixian delegates, you replace blanket fear with auditable, human-aligned cognitive symbiosis.",
            },
        ]

    if book_num == 2:
        return [
            {
                "id": "page_alt_b2_oracular_redteam_tribunal",
                "title": "Legislative Arc: The Oracular Liability Tribunal",
                "text": (
                    "\"When an oracle's forecast burns sixty-one billion lives, vision itself must stand trial "
                    "before an adversarial bench.\" — Charter of the Blind Tribunal, 10,207 AG.\n\n"
                    "After the Stone Burner melts your eyes, you refuse to hide behind mystic infallibility. "
                    "Before stepping down, you establish an independent Oracular Red-Team Tribunal of Mentats, "
                    "jurists, and former victims empowered to audit, pause, and hold personally liable any "
                    "prescient forecast or superhuman system claiming necessity over human lives."
                ),
                "pole": [
                    ("char_atreides", "Governance_Centralization", 0.65, 0.45),
                    ("char_atreides", "Prescience_Humility", -0.45, 0.30),
                    ("char_atreides", "Jihad_Restraint", -0.45, 0.25),
                ],
                "power": "Power_Mentat",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Governance_Centralization"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_Mentat"), num_const(0.08)),
                ),
                "rxn_text": "Placing your own broken visions under independent adversarial audit, you codify mandatory red-teaming and strict legal liability for every high-risk predictive power.",
            },
            {
                "id": "page_alt_b2_anti_manipulation_edict",
                "title": "Legislative Arc: The Edict Against Engineered Souls",
                "text": (
                    "\"Bijaz's hummed trigger and Mohiam's breeding cage are twin faces of the same crime: "
                    "treating a human will as clay.\" — Duncan Idaho's Testimony to the Regency.\n\n"
                    "Spurred by Hayt's agonizing struggle against Tleilaxu assassination triggers and Korba's "
                    "Qizarate surveillance registries, you promulgate an absolute ban on hypnotic conditioning, "
                    "coerced bloodline breeding, and behavioral faith-scoring. Every citizen—born or ghola—"
                    "inherits irrevocable statutory protection over the sanctity of their own mind."
                ),
                "pole": [
                    ("char_atreides", "Cognitive_Rights", 0.70, 0.50),
                    ("char_atreides", "Ancestral_Self", 0.45, 0.25),
                    ("char_atreides", "Bene_Gesserit_Autonomy", 0.40, 0.25),
                ],
                "power": "Power_Voice",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Cognitive_Rights"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_Voice"), num_const(0.08)),
                ),
                "rxn_text": "Outlawing Tleilaxu triggers, Sisterhood coercion, and Qizarate faith-scoring in one sweeping statute, you anchor the Regency in inviolable cognitive autonomy.",
            },
            {
                "id": "page_alt_b2_decentralized_navigation_commons",
                "title": "Legislative Arc: The Open Navigation Commons",
                "text": (
                    "\"Edric hid behind orange gas because monopoly breeds conspiracy; open the star-lanes and "
                    "the shadows dissolve in daylight.\" — Bronso of Ix, Restored Commentary.\n\n"
                    "Instead of trading monopoly threats with Guild Navigator Edric, you open the imperial "
                    "treasury to fund non-prescient Ixian astrogation mathematics published freely to every "
                    "world. Breaking both Guild and Atreides chokeholds over spacefold travel, humanity spreads "
                    "through open commons that no conspiracy can capture."
                ),
                "pole": [
                    ("char_atreides", "Governance_Centralization", -0.68, 0.50),
                    ("char_atreides", "Butlerian_Synthesis", 0.40, 0.25),
                    ("char_atreides", "Tyranny_Scattering", 0.40, 0.25),
                ],
                "power": "Power_Prescience",
                "acc": op_or(
                    op_cmp("LTE", bptr("char_atreides", "Governance_Centralization"), num_const(0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_Prescience"), num_const(0.08)),
                ),
                "rxn_text": "Releasing open astrogation mathematics to break Edric's amber monopoly forever, you dismantle imperial regulatory capture and return the stars to a free commons.",
            },
            {
                "id": "page_alt_b2_four_powers_verification_pact",
                "title": "Legislative Arc: The Four-Powers Inspection Compact",
                "text": (
                    "\"Conspiracies flourish wherever treaties lack inspectors; bring Wallach IX, Bandalong, "
                    "and the Guild into one verified ledger.\" — Princess Irulan, Pact of Tabr.\n\n"
                    "Transforming the defeated conspiracy into a binding non-proliferation architecture, you "
                    "compel the Sisterhood, Spacing Guild, Bene Tleilax, and Atreides Keep to submit all "
                    "axolotl tanks, genetic vaults, and spice reserves to continuous four-party inspection—"
                    "securing the newborn twins' decade under enforceable international law."
                ),
                "pole": [
                    ("char_atreides", "Deliberative_Consent", 0.55, 0.40),
                    ("char_atreides", "Governance_Centralization", 0.45, 0.35),
                    ("char_atreides", "Fremen_Empire", -0.30, 0.25),
                ],
                "power": "Power_Mentat",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Deliberative_Consent"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_Mentat"), num_const(0.08)),
                ),
                "rxn_text": "Converting secret conspirators into mutually audited treaty signatories, you bind Wallach IX, Bandalong, the Guild, and Arrakeen under strict verification inspections.",
            },
            {
                "id": "page_alt_b2_blind_emperors_constitution",
                "title": "Legislative Arc: The Blind Emperor's Constitutional Abdication",
                "text": (
                    "\"A messiah who locks his throne with a sunset clause performs the only miracle worth "
                    "remembering.\" — Stilgar & Irulan, Regency Constitution of 10,207 AG.\n\n"
                    "Before walking blind into Shai-Hulud's deep erg, you strip the Regency of absolute power "
                    "and ratify a sunsetted civic constitution co-governed by elected sietch elders and "
                    "Landsraad delegates. Alia rules only under constitutional review, preventing solitary "
                    "autocracy while teaching the twins to serve law rather than worship."
                ),
                "pole": [
                    ("char_atreides", "Deliberative_Consent", 0.70, 0.50),
                    ("char_atreides", "Cognitive_Rights", 0.40, 0.25),
                    ("char_atreides", "Golden_Path", -0.35, 0.25),
                ],
                "power": "Power_DesertWay",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Deliberative_Consent"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_DesertWay"), num_const(0.08)),
                ),
                "rxn_text": "Binding Alia's Regency beneath a sunsetted civic constitution before stepping into the dunes, you transform abdication into humanity's first democratic check on prophecy.",
            },
            {
                "id": "page_alt_b2_hayt_aligned_autonomy",
                "title": "Legislative Arc: The Synthetic Personhood Statute",
                "text": (
                    "\"They built me in a tank with silver eyes, yet the choice to love my friends was mine "
                    "alone.\" — Duncan Idaho, First Signatory of the Personhood Charter.\n\n"
                    "Moved by Hayt's heroic refusal to obey Bijaz's kill-command, you enact landmark law "
                    "recognizing moral standing, bodily consent, and anti-backdoor rights for gholas, "
                    "cybernetic minds, and future synthetic intelligences. Rather than enslaving created "
                    "minds or exterminating them in fear, humanity commits to aligned partnership."
                ),
                "pole": [
                    ("char_atreides", "Butlerian_Synthesis", 0.70, 0.50),
                    ("char_atreides", "Cognitive_Rights", 0.45, 0.25),
                    ("char_atreides", "Ancestral_Self", 0.40, 0.25),
                ],
                "power": "Power_Weirding",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Butlerian_Synthesis"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_Weirding"), num_const(0.08)),
                ),
                "rxn_text": "Honoring Duncan Idaho's shattered conditioning, you proclaim the Synthetic Personhood Statute—outlawing hidden backdoors while welcoming engineered minds into moral fellowship.",
            },
        ]

    if book_num == 3:
        return [
            {
                "id": "page_alt_b3_preborn_safety_containment",
                "title": "Legislative Arc: The Pre-Born Alignment & Capability Protocol",
                "text": (
                    "\"Abomination is merely recursive value-drift wearing a familiar face; no heir may wield "
                    "ten thousand ancestors without verifiable alignment.\" — Leto II & Ghanima, Tabr Protocol.\n\n"
                    "Confronting the tragedy of Baron Harkonnen conquering St. Alia from within, you codify "
                    "strict frontier-alignment safeguards governing pre-born cognition, spice-trance thresholds, "
                    "and hereditary mental powers. Independent Truthsayer-Mentat panels verify psychological "
                    "coherence before any superhuman agency exercises state authority—preventing runaway drift."
                ),
                "pole": [
                    ("char_atreides", "Governance_Centralization", 0.65, 0.45),
                    ("char_atreides", "Ancestral_Self", 0.50, 0.30),
                    ("char_atreides", "Cognitive_Rights", 0.30, 0.25),
                ],
                "power": "Power_OtherMemory",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Governance_Centralization"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_OtherMemory"), num_const(0.08)),
                ),
                "rxn_text": "Turning St. Alia's tragic capture into rigorous frontier-alignment law, you establish independent verification protocols before any superhuman mind can govern.",
            },
            {
                "id": "page_alt_b3_ecological_fiduciary_law",
                "title": "Legislative Arc: The Biosphere Rights & Cognitive Commons Act",
                "text": (
                    "\"Neither a drowned desert nor a hypnotized populace can be called progress.\" "
                    "— Sietch Tabr & Planetologist Covenant, 10,219 AG.\n\n"
                    "Refusing both Alia's reckless qanat flood and corporate spice extortion, you enshrine "
                    "Shai-Hulud's desert biosphere and every human mind's freedom from coercive hypnosis as "
                    "irrevocable fiduciary rights. Courts guard both ecology and cognitive sovereignty above "
                    "imperial decree, proving preservation need not demand a 3,500-year tyrant."
                ),
                "pole": [
                    ("char_atreides", "Cognitive_Rights", 0.68, 0.45),
                    ("char_atreides", "Ecology_Spice", 0.55, 0.30),
                    ("char_atreides", "Fremen_Empire", 0.40, 0.25),
                ],
                "power": "Power_DesertWay",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Cognitive_Rights"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_DesertWay"), num_const(0.08)),
                ),
                "rxn_text": "Elevating Shai-Hulud's living desert and human cognitive freedom into irrevocable fiduciary law, you halt both ecological ruin and coercive imperial rule.",
            },
            {
                "id": "page_alt_b3_open_memory_federation",
                "title": "Legislative Arc: The Distributed Memory Federation",
                "text": (
                    "\"Why concentrate humanity's survival inside one immortal worm when a thousand free schools "
                    "can never be killed at once?\" — Ghanima Atreides, Open Manifesto.\n\n"
                    "Rejecting the solitary bottleneck of sandtrout divinity, Leto II and Ghanima open the "
                    "vaults of Mentat logic, prana-bindu discipline, and Fremen desert craft to a decentralized "
                    "federation of worlds. No single dynasty, Sisterhood, or priesthood holds the monopoly of "
                    "foresight; distributed resilience replaces the need for a tyrant's cage."
                ),
                "pole": [
                    ("char_atreides", "Governance_Centralization", -0.68, 0.50),
                    ("char_atreides", "Golden_Path", -0.40, 0.25),
                    ("char_atreides", "Tyranny_Scattering", 0.45, 0.25),
                ],
                "power": "Power_Weirding",
                "acc": op_or(
                    op_cmp("LTE", bptr("char_atreides", "Governance_Centralization"), num_const(0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_Weirding"), num_const(0.08)),
                ),
                "rxn_text": "Refusing the single-point bottleneck of a God Emperor, you seed open Mentat, prana-bindu, and desert schools across a thousand federated worlds.",
            },
            {
                "id": "page_alt_b3_salusa_arrakis_verification_court",
                "title": "Legislative Arc: The Salusa-Arrakis Verification Court",
                "text": (
                    "\"Sword and temple alike bend only when an independent court inspects both armories by "
                    "daylight.\" — Farad'n Corrino (Harq al-Ada), Judicial Charter.\n\n"
                    "Uniting Jessica's diplomacy, Farad'n's reformed House Corrino, and Ghanima's Atreides "
                    "legitimacy, you establish a permanent inter-house Verification Court with binding "
                    "inspection authority over Sardaukar levies, Qizarate temples, Bene Gesserit archives, "
                    "and Ixian laboratories—locking the Imperium into accountable rule of law."
                ),
                "pole": [
                    ("char_atreides", "Deliberative_Consent", 0.55, 0.40),
                    ("char_atreides", "Governance_Centralization", 0.45, 0.35),
                    ("char_atreides", "Bene_Gesserit_Autonomy", -0.35, 0.25),
                ],
                "power": "Power_Mentat",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Deliberative_Consent"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_Mentat"), num_const(0.08)),
                ),
                "rxn_text": "Joining Farad'n's reformed Corrino court with Arrakeen's jurists, you institute binding mutual inspections over every military, genetic, and technological power.",
            },
            {
                "id": "page_alt_b3_harum_deliberative_republic",
                "title": "Legislative Arc: The Deliberative Parliament of Harum",
                "text": (
                    "\"Harum kept my inner voices from tyranny through debate; let living citizens govern the "
                    "stars by the same parliament.\" — Leto II, Abdicating the Sandtrout.\n\n"
                    "Translating the inner parliamentary treaty that saved Leto from Abomination into outer "
                    "political reality, the twins dissolve absolute monarchy into a multi-world Deliberative "
                    "Republic. Rotating citizens' assemblies debate ecological balance, prescient limits, and "
                    "human destiny—earning the Golden Path through consent rather than terror."
                ),
                "pole": [
                    ("char_atreides", "Deliberative_Consent", 0.70, 0.50),
                    ("char_atreides", "Ancestral_Self", 0.45, 0.25),
                    ("char_atreides", "Jihad_Restraint", -0.40, 0.25),
                ],
                "power": "Power_Voice",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Deliberative_Consent"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_Voice"), num_const(0.08)),
                ),
                "rxn_text": "Casting off solitary dominion before the bronze Temple doors, you build Harum's inner council outward into a multi-world deliberative parliament of living citizens.",
            },
            {
                "id": "page_alt_b3_living_tool_covenant",
                "title": "Legislative Arc: The Post-Butlerian Wager of Jacurutu",
                "text": (
                    "\"If humanity fears autonomous hunter-seekers, let us build transparent navigation shields "
                    "as mortals rather than becoming a monster for three millennia.\" — Jacurutu Accord.\n\n"
                    "Refusing to sacrifice his humanity to four tons of sandtrout, Leto II partners with "
                    "Ghanima and audited Ixian craftspeople to legalize transparent no-fields and non-prescient "
                    "star-navigation centuries early. Humanity enters a free, machine-assisted Scattering as "
                    "mortal stewards—sparing the galaxy three thousand five hundred years of forced stagnation."
                ),
                "pole": [
                    ("char_atreides", "Butlerian_Synthesis", 0.70, 0.50),
                    ("char_atreides", "Golden_Path", -0.35, 0.25),
                    ("char_atreides", "Tyranny_Scattering", 0.45, 0.25),
                ],
                "power": "Power_Prescience",
                "acc": op_or(
                    op_cmp("GTE", bptr("char_atreides", "Butlerian_Synthesis"), num_const(-0.45)),
                    op_cmp("GTE", bptr("char_atreides", "Power_Prescience"), num_const(0.08)),
                ),
                "rxn_text": "Stripping away the living sandtrout before fusion seals, you authorize audited Ixian no-field navigation—launching the Scattering as mortal humans centuries ahead of schedule.",
            },
        ]

    # Book 4 (God Emperor of Dune — 13,724 AG)
    return [
        {
            "id": "page_alt_b4_siona_auditable_frontier_compact",
            "title": "Legislative Arc: The Frontier Alignment & Kralizec Prevention Act",
            "text": (
                "\"Siona's blood blinds the hunter-seeker, yet law must still forbid the forge that builds "
                "unchecked predators.\" — Leto II & Moneo, Final Sareer Codex, 13,724 AG.\n\n"
                "Before the Idaho River bridge falls, you bequeath a strict frontier-safety statute binding "
                "all post-Tyrant interstellar guilds: mandatory third-party audits, verifiable capability "
                "ceilings, and automatic kill-switches on any autonomous navigation or hunter-seeker engine. "
                "Humanity scatters with both Siona's biological shield and enduring precautionary law."
            ),
            "pole": [
                ("char_atreides", "Governance_Centralization", 0.65, 0.45),
                ("char_atreides", "Golden_Path", 0.45, 0.30),
                ("char_atreides", "Tyranny_Scattering", 0.40, 0.25),
            ],
            "power": "Power_Mentat",
            "acc": op_or(
                op_cmp("GTE", bptr("char_atreides", "Governance_Centralization"), num_const(-0.45)),
                op_cmp("GTE", bptr("char_atreides", "Power_Mentat"), num_const(0.08)),
            ),
            "rxn_text": "Sealing verifiable capability ceilings and anti-hunter-seeker liability into the post-Tyrant charter, you pair Siona's invisibility with durable frontier safety law.",
        },
        {
            "id": "page_alt_b4_unmonitorable_human_rights",
            "title": "Legislative Arc: The Siona Charter of Epistemic Privacy",
            "text": (
                "\"To be unpredicted is the first condition of being free; no machine, oracle, or sisterhood "
                "may score a human soul.\" — Siona Atreides, Founding Charter of the Diaspora.\n\n"
                "Uniting Siona's presciently invisible lineage with universal constitutional law, you enact "
                "an absolute interstellar prohibition on prescient profiling, mass behavioral scoring, and "
                "coercive cognitive engineering. Across a million scattered worlds, every human child is "
                "born into both genetic and legal immunity from predictive domination."
            ),
            "pole": [
                ("char_atreides", "Cognitive_Rights", 0.72, 0.50),
                ("char_atreides", "Prescience_Humility", -0.45, 0.25),
                ("char_atreides", "Bene_Gesserit_Autonomy", 0.45, 0.25),
            ],
            "power": "Power_DesertWay",
            "acc": op_or(
                op_cmp("GTE", bptr("char_atreides", "Cognitive_Rights"), num_const(-0.45)),
                op_cmp("GTE", bptr("char_atreides", "Power_DesertWay"), num_const(0.08)),
            ),
            "rxn_text": "Enshrining Siona's prescient blind spot into universal epistemic privacy law, you outlaw predictive profiling and behavioral control across the entire human diaspora.",
        },
        {
            "id": "page_alt_b4_open_scattering_commons",
            "title": "Legislative Arc: The Open-Weights Scattering Protocol",
            "text": (
                "\"Unseal Dar-es-Balat and broadcast every no-ship blueprint to every backwater moon at the "
                "same heartbeat; monopoly dies only in daylight.\" — Duncan & Siona, Broadcast #1.\n\n"
                "Rather than hoarding Ixian stealth craft, ridulian archives, and navigation equations for "
                "a successor cartel, you open-source the entire technological and historical vault "
                "simultaneously across ten thousand worlds. Neither Honored Matres, Bene Gesserit, nor "
                "Tleilaxu can re-capture the open commons of the Scattering."
            ),
            "pole": [
                ("char_atreides", "Governance_Centralization", -0.70, 0.50),
                ("char_atreides", "Tyranny_Scattering", 0.55, 0.25),
                ("char_atreides", "Butlerian_Synthesis", 0.35, 0.25),
            ],
            "power": "Power_Prescience",
            "acc": op_or(
                op_cmp("LTE", bptr("char_atreides", "Governance_Centralization"), num_const(0.45)),
                op_cmp("GTE", bptr("char_atreides", "Power_Prescience"), num_const(0.08)),
            ),
            "rxn_text": "Broadcasting no-ship schematics, open astrogation math, and Dar-es-Balat's archives to every world at once, you make post-Tyrant monopoly structurally impossible.",
        },
        {
            "id": "page_alt_b4_interstellar_nonproliferation_accord",
            "title": "Legislative Arc: The Interstellar Non-Proliferation Accord",
            "text": (
                "\"Between scattering chaos and dead stasis lies one hard road: sovereign worlds bound by "
                "mutual verification against extinction weapons.\" — Moneo Atreides, Tuono Treaty.\n\n"
                "Before your departure, Moneo, Siona, Fish Speaker commanders, Ixian technocrats, and "
                "Bene Gesserit mothers ratify a binding interstellar non-proliferation compact. Mutual "
                "inspectorates police self-replicating hunter-seekers and clandestine genetic slavery—"
                "replacing three millennia of unilateral tyranny with durable treaty accountability."
            ),
            "pole": [
                ("char_atreides", "Deliberative_Consent", 0.55, 0.40),
                ("char_atreides", "Governance_Centralization", 0.45, 0.35),
                ("char_atreides", "Jihad_Restraint", -0.35, 0.25),
            ],
            "power": "Power_Voice",
            "acc": op_or(
                op_cmp("GTE", bptr("char_atreides", "Deliberative_Consent"), num_const(-0.45)),
                op_cmp("GTE", bptr("char_atreides", "Power_Voice"), num_const(0.08)),
            ),
            "rxn_text": "Uniting Fish Speakers, Ix, Sisterhood, and rebels behind a verified non-proliferation treaty, you replace one Tyrant's grip with enforceable interstellar law.",
        },
        {
            "id": "page_alt_b4_hwi_moral_commonwealth",
            "title": "Legislative Arc: Hwi Noree's Intergenerational Moral Commonwealth",
            "text": (
                "\"Love does not command a species to grow up through cruelty; it builds a table where every "
                "generation learns to judge wisely together.\" — Hwi Noree, Last Address at Onn.\n\n"
                "Touched by Hwi Noree's luminous gentleness and Duncan's stubborn conscience, you guide "
                "the dissolution of the Peace into a federated Intergenerational Moral Commonwealth. "
                "Citizens' assemblies across the reborn worlds continuously revise the ethical statutes "
                "governing ecology, memory, and intelligence—healing the Tyrant's scar through shared consent."
            ),
            "pole": [
                ("char_atreides", "Deliberative_Consent", 0.72, 0.50),
                ("char_atreides", "Cognitive_Rights", 0.45, 0.25),
                ("char_atreides", "Ancestral_Self", 0.40, 0.25),
            ],
            "power": "Power_OtherMemory",
            "acc": op_or(
                op_cmp("GTE", bptr("char_atreides", "Deliberative_Consent"), num_const(-0.45)),
                op_cmp("GTE", bptr("char_atreides", "Power_OtherMemory"), num_const(0.08)),
            ),
            "rxn_text": "Honoring Hwi Noree's gentle wisdom, you hand the Golden Path to a federated moral commonwealth where scattered generations co-author their own ethical future.",
        },
        {
            "id": "page_alt_b4_ixian_human_coevolution",
            "title": "Legislative Arc: The Co-Evolutionary Golden Path",
            "text": (
                "\"Ten thousand years after the Butlerian fire, free unpredicted humans finally met aligned "
                "machine minds without either kneeling to the other.\" — Post-Scattering Chronicle.\n\n"
                "Ending the ancient terror of Kralizec not through eternal flight but through transparent "
                "constitutional symbiosis, Siona's presciently free humanity and legally bounded, auditable "
                "Ixian minds enter the Scattering as accountable partners. Astaghfirullah: no god rules "
                "from a worm's tower, and neither flesh nor mind enslaves the other beneath open stars."
            ),
            "pole": [
                ("char_atreides", "Butlerian_Synthesis", 0.72, 0.50),
                ("char_atreides", "Tyranny_Scattering", 0.45, 0.25),
                ("char_atreides", "Cognitive_Rights", 0.35, 0.25),
            ],
            "power": "Power_Weirding",
            "acc": op_or(
                op_cmp("GTE", bptr("char_atreides", "Butlerian_Synthesis"), num_const(-0.45)),
                op_cmp("GTE", bptr("char_atreides", "Power_Weirding"), num_const(0.08)),
            ),
            "rxn_text": "Bridging Siona's prescient freedom with legally bounded Ixian machine minds, you close the Butlerian war forever and launch humanity into co-evolutionary flight.",
        },
    ]


def _bridge_alt_options_to_next_book(
    book_num: int,
    epilogue_id: str,
    next_entry_id: str,
    next_spool_id: str,
) -> List[Dict[str, Any]]:
    """Interactive 3-option Chapter-Turn Bridge Epilogues carrying Atreides legislative & moral
    governance axes forward into Book B+1 inside the unified 1,272-encounter Quartet."""
    era_labels = {
        1: "Twelve Years Forward Under the Arrakeen Charter · Book II: Dune Messiah",
        2: "Nine Years Forward Under the Regency Statute · Book III: Children of Dune",
        3: "Three Thousand Five Hundred Years Forward Under the Living Covenant · Book IV: God Emperor",
    }
    choices = [
        ("Enforce strict capability thresholds, safety audits, and treaty inspections across the coming era.", "Governance_Centralization", 1.0, "Deliberative_Consent", 1.0, "Power_Mentat"),
        ("Defend cognitive sovereignty and open decentralized commons against imperial regulatory capture.", "Cognitive_Rights", 1.0, "Governance_Centralization", -1.0, "Power_Voice"),
        ("Advance audited post-Butlerian human-machine symbiosis and intergenerational moral consent.", "Butlerian_Synthesis", 1.0, "Deliberative_Consent", 1.0, "Power_Prescience"),
    ]
    ep_spool = f"b{book_num}_sp10_endings"
    era = era_labels[book_num]
    ep_clean = epilogue_id.replace("page_alt_", "").replace("_", " ")
    tags = [
        ("frontier audit statutes", "treaty compliance", "bureaucratic friction"),
        ("cognitive privacy law", "open commons", "unmonitored dissent"),
        ("symbiotic charters", "deliberative assemblies", "ancient Butlerian suspicion"),
    ]
    opts = []
    for oi, (ctext, ax, sgn, alt_ax, alt_sgn, pwr) in enumerate(choices):
        opt_id = f"opt_{epilogue_id}_govbridge_{oi}"
        t0, t1, t2 = tags[oi]
        rtexts = [
            f"Carrying {ep_clean} across {era}, your statutory architecture anchors {t0} firmly in Atreides custom as the next volume opens with your moral-governance state intact.",
            f"Across {era}, rival houses test the durability of {ep_clean} around {t1}, forcing your heirs to defend their constitutional ideals against fresh crisis on the opening page ahead.",
            f"Beneath the formal codices of {ep_clean} during {era}, quiet epistemic fractures gather around {t2}, setting unseen legislative tensions waiting for the next chapter.",
        ]
        rxns = []
        for ri, rtxt in enumerate(rtexts):
            if ri == 0:
                des = inclination_resonant(ax, alt_ax, pwr, "char_irulan", "char_jessica", sgn, alt_sgn)
            elif ri == 1:
                des = inclination_contested(ax, alt_ax, pwr, "char_irulan", "char_jessica", sgn, alt_sgn)
            else:
                des = inclination_epistemic_fracture(ax, pwr, "char_irulan", "char_jessica", bias_offset=-0.03)
            effs = [
                eff_coupled_nudge("char_atreides", ax, 0.05 * sgn, "char_irulan", f"p{ax}", 0.02),
                eff_metric_nudge("char_atreides", alt_ax, 0.04 * alt_sgn, "char_atreides", ax, 0.0, 0.02),
                eff_coupled_nudge("char_atreides", pwr, 0.04, "char_atreides", ax, 0.02),
                eff_coupled_nudge("char_irulan", f"p{ax}", 0.05 * sgn, "char_atreides", ax, 0.02),
                eff_nudge("char_jessica", f"p2{ax}", 0.04 * alt_sgn),
            ]
            rxns.append(
                make_reaction(
                    rxn_id=f"{opt_id}_r{ri}",
                    text=rtxt,
                    consequence_id=next_entry_id,
                    desirability_script=des,
                    after_effects=effs,
                    activate_spools=[next_spool_id],
                    deactivate_spools=[ep_spool],
                )
            )
        opts.append(make_option(opt_id=opt_id, text=ctext, reactions=rxns, visibility_script=True, performability_script=True))
    return opts


def build_book_alt_endings(
    book_num: int,
    start_index: int,
    bridge_indices_to_next: Optional[Tuple[List[int], str, str]] = None,
) -> List[Dict[str, Any]]:
    """Build all 6 AI-Legislation Moral-Arc Alternative Endings for Book `book_num`."""
    spool_id = f"b{book_num}_sp10_endings"
    specs = _alt_ending_specs_for_book(book_num)
    bridge_set = set(bridge_indices_to_next[0]) if bridge_indices_to_next else set()
    out: List[Dict[str, Any]] = []
    for offset, sp in enumerate(specs):
        eid = sp["id"]
        des = op_add(
            num_const(0.68),
            op_mul(weighted_l1_metric(sp["pole"]), num_const(-0.68)),
            op_mul(bptr("char_atreides", sp["power"], 1.0), num_const(0.20)),
        )
        opts = []
        if bridge_indices_to_next and offset in bridge_set:
            opts = _bridge_alt_options_to_next_book(book_num, eid, bridge_indices_to_next[1], bridge_indices_to_next[2])
        out.append(
            make_encounter(
                enc_id=eid,
                title=sp["title"],
                text=sp["text"],
                connected_spools=[spool_id],
                options=opts,
                creation_index=start_index + offset,
                earliest_turn=0,
                latest_turn=999,
                acceptability_script=sp["acc"],
                desirability_script=des,
                graph_x=(book_num - 1) * 5000 + 5200,
                graph_y=(12 + offset) * 160,
            )
        )
    return out


def build_charter_reckoning_router(
    book_num: int,
    creation_index: int,
    biases: Optional[Dict[str, float]] = None,
) -> Dict[str, Any]:
    """Build Arc 13's culminating Legislative & Moral-Arc Reckoning Router (`b{B}_a13_e12`).

    4 options x 3 reactions routing cleanly across all 6 AI-Legislation Alternative Endings:
      - Option 0 (open): Precautionary Safety, Cognitive Rights, or Verification Treaty (endings 0, 1, 3)
      - Option 1 (open): Open-Weights Pluralism, Moral Parliament, or Audited Symbiosis (endings 2, 4, 5)
      - Option 2 (Power-gated [MENTAT]/[VOICE]): Cross-coalition Institutional Law (endings 0, 2, 3)
      - Option 3 (Power-gated [PRESCIENCE]/[OTHER MEMORY], secret=True): Long-Horizon Moral Covenant (endings 1, 4, 5)
    """
    biases = biases or {}
    specs = _alt_ending_specs_for_book(book_num)
    enc_id = f"b{book_num}_a13_e12"
    spool_id = f"b{book_num}_sp09b_charter"
    end_spool = f"b{book_num}_sp10_endings"

    titles = {
        1: "Ratification of the Great Butlerian Charter",
        2: "The Blind Emperor's Statutory Verdict",
        3: "Constitutional Covenant Before the Bronze Doors",
        4: "Bequeathing the Post-Tyrant Moral Architecture",
    }
    proses = {
        1: (
            "\"Empires rise on crysknives, yet ten thousand years of human dignity turn on the quiet "
            "clauses written before the banners cool.\" — Arrakeen Constitutional Draft, 10,193 AG.\n\n"
            "Around the slate council table wait Lady Jessica, Naib Stilgar, Chani, Princess Irulan, "
            "and pale representatives of Ix and the Spacing Guild. Six incompatible moral architectures "
            "lie inked in ridulian crystal—frontier compute thresholds, deontological bans on cognitive "
            "manipulation, open-sietch pluralism, mutual verification treaties, a rotating moral "
            "parliament, or audited post-Butlerian symbiosis. Your seal chooses humanity's long moral arc."
        ),
        2: (
            "\"When an oracle blinds himself, the citizens must finally decide which laws bind foresight "
            "and engineered minds alike.\" — Regency Statutory Minutes, 10,207 AG.\n\n"
            "Silence falls across Sietch Tabr's council vault as awakened Duncan Idaho, penitent Irulan, "
            "Stilgar, St. Alia, and captured Guild envoys await the blind Emperor's final constitutional "
            "seal. Whether you impose adversarial red-team liability, outlaw engineered conditioning, "
            "open the navigation commons, bind the Four Powers in mutual inspection, ratify a sunsetted "
            "constitution, or grant gholas legal personhood will redefine humanity's ethics for millennia."
        ),
        3: (
            "\"Better to write hard law as mortal twins than to trap ten thousand worlds inside one "
            "immortal monster's pity.\" — Harq al-Ada & Ghanima Atreides, 10,219 AG.\n\n"
            "Before the bronze doors of Arrakeen's Temple, Leto II holds the living sandtrout poised "
            "above his wrists while Ghanima, Lady Jessica, Stilgar, and Farad'n lay six constitutional "
            "covenants upon the stone. Pre-born alignment protocols, biosphere fiduciary rights, a "
            "distributed school federation, the Salusa Verification Court, Harum's deliberative republic, "
            "or audited Jacurutu symbiosis—one statute now sets humanity's long arc."
        ),
        4: (
            "\"Every tyranny ends; only the moral grammar left behind determines whether the Scattering "
            "blooms in freedom or repeats the old cage.\" — Dar-es-Balat Constitutional Crystal, 13,724 AG.\n\n"
            "Twilight settles across the Sareer parapet as Siona Atreides, Duncan Idaho, Majordomo "
            "Moneo, Hwi Noree, and Ixian delegates gather around your armored royal cart before the "
            "journey toward the Idaho River. Six enduring legislative covenants stand ready to succeed "
            "three and a half millennia of solitary rule—binding frontier Kralizec prevention, epistemic "
            "privacy, open-weights scattering, non-proliferation, Hwi's moral commonwealth, or co-evolution."
        ),
    }

    opt_labels = {
        1: [
            "Enact binding frontier compute thresholds, inviolable cognitive rights, or the Great Convention verification treaty.",
            "Champion open-sietch anti-monopoly pluralism, a rotating moral parliament, or the First Butlerian symbiotic amendment.",
            "[MENTAT] Architect a calibrated institutional compact balancing capability liability, open access, and treaty inspections.",
            "[PRESCIENCE] Seal a ten-thousand-year moral covenant uniting cognitive liberty, intergenerational consent, and safe symbiosis.",
        ],
        2: [
            "Impose adversarial oracular liability, ban engineered soul-manipulation, or lock the Four Powers in mutual inspection.",
            "Open the star-navigation commons, ratify a sunsetted civic constitution, or enact Duncan's Synthetic Personhood Statute.",
            "[VOICE] Compel warring factions into disciplined accountability through liability tribunals, open lanes, or treaty audits.",
            "[OTHER MEMORY] Anchor the Regency's long moral arc in cognitive dignity, democratic consent, and aligned synthetic autonomy.",
        ],
        3: [
            "Codify pre-born alignment containment, biosphere fiduciary rights, or Farad'n's Salusa-Arrakis Verification Court.",
            "Launch the Distributed Memory Federation, scale Harum's deliberative parliament, or sign the Jacurutu symbiotic wager.",
            "[MENTAT] Bind superhuman cognition under verifiable containment, distributed schools, or independent judicial inspection.",
            "[OTHER MEMORY] Replace solitary worm-tyranny with inviolable biosphere rights, civic parliament, or post-Butlerian symbiosis.",
        ],
        4: [
            "Enact the Kralizec Frontier Prevention Act, Siona's Epistemic Privacy Charter, or the Interstellar Non-Proliferation Accord.",
            "Broadcast the Open-Weights Scattering Protocol, convene Hwi's Moral Commonwealth, or launch Human-Ixian Co-Evolution.",
            "[MENTAT] Engineer post-Tyrant stability via frontier ceilings, open blueprints, or verified interstellar non-proliferation.",
            "[PRESCIENCE] Bequeath humanity's long moral horizon through epistemic privacy, deliberative consent, or co-evolutionary flight.",
        ],
    }

    opt_powers = {
        1: ("Power_Mentat", "Power_DesertWay", "Power_Mentat", "Power_Prescience"),
        2: ("Power_Mentat", "Power_DesertWay", "Power_Voice", "Power_OtherMemory"),
        3: ("Power_OtherMemory", "Power_Weirding", "Power_Mentat", "Power_OtherMemory"),
        4: ("Power_Mentat", "Power_Prescience", "Power_Mentat", "Power_Prescience"),
    }[book_num]

    groups = [
        [0, 1, 3],  # Option 0 (open): Frontier Liability, Cognitive Rights, Verification Treaty
        [2, 4, 5],  # Option 1 (open): Open-Weights Pluralism, Moral Parliament, Audited Symbiosis
        [0, 2, 3],  # Option 2 (power-gated): Institutional / Structural Governance
        [1, 4, 5],  # Option 3 (power-gated secret): Rights / Deliberative / Symbiotic Horizon
    ]

    compiled_opts: List[Dict[str, Any]] = []
    for oi, grp in enumerate(groups):
        opt_id = f"opt_{enc_id}_{oi}"
        p_prop = opt_powers[oi]
        if oi in (0, 1):
            vis: Any = True
            perf: Any = True
        elif oi == 2:
            vis = power_gate_visibility(p_prop, 0.14, "Governance_Centralization", 0.0, max_metric_dist=1.05)
            perf = power_gate_performability(p_prop, 0.10, "char_irulan", "Governance_Centralization")
        else:
            vis = power_gate_visibility(p_prop, 0.16, "Deliberative_Consent", 0.15, max_metric_dist=1.05)
            perf = power_gate_performability(p_prop, 0.12, "char_jessica", "Deliberative_Consent")

        rxns: List[Dict[str, Any]] = []
        for ri, spec_idx in enumerate(grp):
            sp = specs[spec_idx]
            target_id = sp["id"]
            bias_val = biases.get(target_id, 0.0)
            des = op_add(
                num_const(0.75 + bias_val),
                op_mul(weighted_l1_metric(sp["pole"]), num_const(-0.88)),
                op_mul(bptr("char_atreides", sp["power"], 1.0), num_const(0.20)),
            )
            primary_pole = sp["pole"][0]
            p_axis = primary_pole[1]
            p_dir = 1.0 if primary_pole[2] >= 0 else -1.0
            effects = [
                eff_coupled_nudge("char_atreides", p_axis, 0.09 * p_dir, "char_atreides", p_prop, 0.03),
                eff_metric_nudge("char_atreides", p_prop, 0.06, "char_atreides", p_axis, 0.0, 0.03),
                eff_nudge("char_atreides", "Deliberative_Consent", 0.05 * (1.0 if spec_idx in (3, 4) else -0.5)),
                eff_coupled_nudge("char_irulan", f"p{p_axis}", 0.07 * p_dir, "char_atreides", p_axis, 0.03),
                eff_nudge("char_jessica", f"p2{p_axis}", 0.06 * p_dir),
            ]
            # Guarantee 100% unique reaction prose across options 0/1 vs 2/3 when sharing target endings!
            r_prefix = "" if oi < 2 else (
                "With calibrated institutional discipline, " if oi == 2 else "Looking ten millennia down the Golden Path, "
            )
            r_text = sp["rxn_text"]
            if r_prefix:
                r_text = r_prefix + r_text[0].lower() + r_text[1:]

            rxns.append(
                make_reaction(
                    rxn_id=f"{opt_id}_r{ri}",
                    text=r_text,
                    consequence_id=target_id,
                    desirability_script=des,
                    after_effects=effects,
                    activate_spools=[end_spool],
                    deactivate_spools=[spool_id],
                )
            )
        compiled_opts.append(
            make_option(
                opt_id=opt_id,
                text=opt_labels[book_num][oi],
                reactions=rxns,
                visibility_script=vis,
                performability_script=perf,
                secret=(oi == 3),
            )
        )

    enc_acc = op_or(
        op_cmp("LTE", l1_dist_point("char_atreides", "Deliberative_Consent", 0.0), num_const(1.05)),
        op_cmp("GTE", bptr("char_atreides", "Power_Mentat", 1.0), num_const(-1.0)),
    )
    enc_des = op_add(
        num_const(0.86),
        op_mul(l1_dist_point("char_atreides", "Deliberative_Consent", 0.35), num_const(-0.18)),
        op_mul(bptr("char_atreides", "Power_Mentat", 1.0), num_const(0.20)),
    )

    return make_encounter(
        enc_id=enc_id,
        title=titles[book_num],
        text=proses[book_num],
        connected_spools=[spool_id],
        options=compiled_opts,
        creation_index=creation_index,
        earliest_turn=0,
        latest_turn=999,
        acceptability_script=enc_acc,
        desirability_script=enc_des,
        graph_x=(book_num - 1) * 5000 + 4550,
        graph_y=1800,
    )
