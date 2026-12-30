"""Book II (Dune Messiah) · Arc 13: The Oracular Liability & Cognitive Charter.

11 bespoke SweepWeave 0.1.9 encounters (b2_a13_e01 .. b2_a13_e11) exploring
frontier oracular liability, anti-manipulation cognitive rights, open-weights
navigational commons, four-power mutual verification, synthetic personhood,
and constitutional sunset clauses in the aftermath of the Stone Burner.
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b2_a13_e01",
        "title": "The Tribunal of the Blind Oracle",
        "prose": (
            "\"No faculty capable of burning sixty-one billion worlds may certify its own innocence from inside a darkened throne room.\" "
            "—from Draft Articles on Oracular Liability by the Butlerian Commission. "
            "Stone Burner ash still hangs across Arrakeen's basalt vaults, stinging your bandaged sockets while Jihad casualty rolls lie unsealed on the council slab. "
            "Beside awakened Duncan Idaho, penitent Princess Irulan lays down an emergency safety writ: freeze every prescient war-decree above catastrophic threshold until independent Mentat red-teams audit your oracle's failure modes and bind the Atreides crown to strict liability."
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_irulan",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Order an immediate safety pause on imperial prescience and empower independent red-team Mentats to audit every threshold decree.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan exhales in stunned relief as wax hits parchment; Duncan salutes the first emperor willing to place his own terrible sight beneath hostile testing and legally enforceable frontier safety limits.",
                        "next": "b2_a13_e04",
                    },
                    {
                        "text": "Qizarate marshals slam their fists against the basalt rail, roaring that halting Muad'Dib's vision invites immediate Landsraad rebellion while rival Houses sharpen blades beyond Arrakis's unprotected orbital rings.",
                        "next": "b2_a13_e05",
                    },
                    {
                        "text": "Even while Duncan assembles the audit tribunal, Irulan's quill hesitates over one bitter paradox: certifying an oracle's safe thresholds quietly legitimizes whatever unpaused visions slip beneath the legal ceiling.",
                        "next": "b2_a13_e06",
                    },
                ],
            },
            {
                "text": "Reject any central licensing throne and publish the raw Jihad ledgers so every Great House audits prophecy openly.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your decree shatters the palace's monopoly on truth; couriers carry unredacted casualty rolls toward minor Houses, forcing priests and ministers alike to answer before outraged worlds rather than hidden judges.",
                        "next": "b2_a13_e05",
                    },
                    {
                        "text": "Irulan warns sharply that scattering raw imperial archives without binding safety enforcement merely arms embittered Houses with grievance pamphlets while leaving future prophets free to strike unchecked.",
                        "next": "b2_a13_e06",
                    },
                    {
                        "text": "Duncan listens to the couriers' retreating boots and notes a chilling irony: public transparency exposes the sixty-one billion dead, yet tempts desperate worlds to hire secret oracles of their own.",
                        "next": "b2_a13_e04",
                    },
                ],
            },
            {
                "text": "Refuse external audits during active conspiracy and retain solitary Atreides custody over prescience until every traitor falls.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your uncompromising command steadies nervous Fedaykin guards along the blackened colonnade; with Wallach IX and Tleilaxu plotters still uncounted, solitary Atreides resolve prevents panic from fracturing the Keep.",
                        "next": "b2_a13_e06",
                    },
                    {
                        "text": "Irulan folds her rejected charter with tight-lipped grief, reminding you that every tyrant in Corrino history pleaded temporary emergency while the dead piled higher outside the council bronze doors.",
                        "next": "b2_a13_e04",
                    },
                    {
                        "text": "Standing guard beside your chair, Duncan notices how swiftly your sightless chin tilts toward empty air, realizing you now defend an imperial monopoly over a vision already fracturing inside your skull.",
                        "next": "b2_a13_e05",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Expose your own Stone Burner blind spots before the tribunal, binding all Atreides seers to catastrophic liability.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Dictating the exact blind corridors where Edric's fog hid the Stone Burner, you give jurists forensic proof that prophecy fails catastrophically—forging an iron precedent of strict imperial accountability.",
                        "next": "b2_a13_e04",
                    },
                    {
                        "text": "Temple elders recoil in horror as you strip away the myth of infallible divinity, warning that confessing prescient error will turn grief-stricken veterans against both House Atreides and the Regency.",
                        "next": "b2_a13_e05",
                    },
                    {
                        "text": "Duncan studies the trembling scribes recording your confession and catches an uneasy tremor: even while dismantling your own oracle, you still speak with the hypnotic certainty of a prophet.",
                        "next": "b2_a13_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a13_e02",
        "title": "Trial of the Engineered Soul",
        "prose": (
            "\"A chain forged of pitched vowels or whispered hums enslaves more completely than any collar of plasteel.\" "
            "—from Minutes of the Arrakeen Conclave by Princess Irulan. "
            "On the limestone dais, Duncan Idaho still grips the crysknife that nearly struck your throat when Bijaz's implanted trigger detonated inside his synthetic skull. "
            "St. Alia watches with fierce precision beside shackled Tleilaxu clerks and pale Wallach IX observers. "
            "Constitutional jurists now demand an absolute risk-tiered prohibition outlawing hypnotic backdoors, Voice compulsion, and genetic coercion across every House—stripping Atreides and Sisterhood alike of their quietest weapons."
        ),
        "axis": "Cognitive_Rights",
        "alt_axis": "Butlerian_Synthesis",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Enact an unconditional imperial ban outlawing hypnotic backdoors, Voice compulsion, and biometric coercion by every House or Order.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan sets the crysknife flat across the treaty desk with steady hands; for the first time since the Butlerian Jihad, human minds win sovereign protection against covert psychological and genetic capture.",
                        "next": "b2_a13_e05",
                    },
                    {
                        "text": "Alia's mouth tightens as Wallach IX envoys protest that banning Bene Gesserit Voice equates ancient prana-bindu statecraft with Tleilaxu murder triggers, stripping the Regency of bloodless restraint.",
                        "next": "b2_a13_e06",
                    },
                    {
                        "text": "Reading the newly carved statute, Alia catches a quiet contradiction echoing through her ancestral choir: outlawing vocal compulsion requires imperial inspectors trained in the very nuances they are sworn to forbid.",
                        "next": "b2_a13_e07",
                    },
                ],
            },
            {
                "text": "Outlaw Tleilaxu murder triggers while preserving licensed Atreides Voice and psychological profiling for imperial security triage.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Security chiefs endorse your tiered compromise immediately; Tleilaxu conditioning cells face execution while Atreides interrogators keep calibrated vocal leverage to unmask hidden Face Dancers before blood spills.",
                        "next": "b2_a13_e06",
                    },
                    {
                        "text": "Duncan's metallic eyes flash with bitter fury as he asks what distinguishes an imperial trigger from a Tleilaxu hum once a throne decides which citizens deserve sovereign thoughts.",
                        "next": "b2_a13_e07",
                    },
                    {
                        "text": "Alia smiles with unsettling smoothness at the carve-out, revealing how swiftly consequentialist exceptions widen until every political rival looks like an urgent security crisis demanding mental override.",
                        "next": "b2_a13_e05",
                    },
                ],
            },
            {
                "text": "Declare every Tleilaxu ghola and neuro-engineered artifact contraband under strict Butlerian law to purge cognitive tampering completely.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Orthodox Naibs strike their spear-butts against stone in fierce approval, praising a clean desert knife that severs Tleilaxu mind-forging at the root before synthetic slavery spreads further.",
                        "next": "b2_a13_e07",
                    },
                    {
                        "text": "Duncan stiffens beside the dais as the wording hangs like a sentence over his own breathing ribs, forcing Alia to argue sharply that punishing the weapon spares neither victim nor conscience.",
                        "next": "b2_a13_e05",
                    },
                    {
                        "text": "Shackled Tleilaxu clerks exchange covert glances beneath lowered hoods, knowing absolute bans merely drive axolotl conditioning into unmapped no-spaces beyond imperial inspection or ethical accounting.",
                        "next": "b2_a13_e06",
                    },
                ],
            },
            {
                "text": "[VOICE] Demonstrate vocal override briefly on a consenting jurist, proving why an irrevocable ban on compulsion is essential.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "One calibrated syllable freezes the jurist's hand mid-air before releasing him unharmed; shaken witnesses vote unanimously to ban cognitive coercion across every guild, temple, and royal chamber.",
                        "next": "b2_a13_e05",
                    },
                    {
                        "text": "Bene Gesserit observers hiss in cold betrayal, accusing you of exposing the Sisterhood's deepest trade secret in open court merely to bind Alia and future heirs beneath populist statutes.",
                        "next": "b2_a13_e06",
                    },
                    {
                        "text": "Long after the chamber empties, Duncan remembers the tremor in the jurist's released fingers and wonders whether displaying absolute mental dominion only taught ambitious onlookers how intoxicating it feels.",
                        "next": "b2_a13_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a13_e03",
        "title": "Shattering Edric's Amber Monopoly",
        "prose": (
            "\"Whenever a cartel pleads for safety rules that only its own tanks can pass, read the tariff column before the liturgy.\" "
            "—from Commentary on the Guild Charter by Harq al-Ada. "
            "Through the swirling orange spice-gas of his mobile tank, Navigator Edric's envoy insists that only licensed Guild Steersmen can fold space without losing ships to the void. "
            "Yet Ixian mathematicians have smuggled open non-prescient star-charts into Arrakeen—verifiable foldspace tables any free world can publish without melange fog or Guild tolls. "
            "Stilgar rests his thumb on his crysknife, watching whether you break regulatory capture or guard the amber bottleneck."
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Butlerian_Synthesis",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Fund open Ixian non-prescient star-charts and publish their foldspace mathematics freely to break the Guild's amber choke-point.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Edric's webbed fingers slam against the amber viewport as free-world delegates cheer; open verifiable navigation strips the Spacing Guild of extortionate freight levies and secret orbital immunity overnight.",
                        "next": "b2_a13_e06",
                    },
                    {
                        "text": "Guild bankers threaten to strand Arrakis's grain transports immediately, while cautious Stilgar warns that unvetted Ixian math could hand rogue Houses unmonitored foldspace fleets within a decade.",
                        "next": "b2_a13_e07",
                    },
                    {
                        "text": "Watching the Ixian clerks celebrate, Stilgar murmurs into his beard that shattering Edric's spice-fed monopoly quietly erodes Arrakis's own ancient leverage over every proud world in the Imperium.",
                        "next": "b2_a13_e04",
                    },
                ],
            },
            {
                "text": "Preserve Guild navigational licensing under strict Imperial tariff caps and mandatory passenger screening for foldspace safety.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Guild envoy inclines his pale head inside the melange mist; shipping lanes stay insured and orderly while Imperial tariff auditors gain formal seats inside every Heighliner clearinghouse.",
                        "next": "b2_a13_e07",
                    },
                    {
                        "text": "Minor House emissaries denounce your compromise as classic regulatory capture, charging that the lion throne and the amber tank merely split humanity's travel toll between two monopolists.",
                        "next": "b2_a13_e04",
                    },
                    {
                        "text": "Stilgar notes how quickly Guild clerks volunteer passenger-tracking rosters as proof of compliance, proving that centralized safety licensing effortlessly births an interstellar surveillance web.",
                        "next": "b2_a13_e06",
                    },
                ],
            },
            {
                "text": "Confiscate Ixian navigational devices as Butlerian heresy and bind starlane access to Fremen-audited spice quotas instead.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar nods with fierce desert pride as Ixian calculating prisms are locked under Butlerian seal; no mechanical brain replaces human nerve while Fremen water-law disciplines the spice vaults.",
                        "next": "b2_a13_e04",
                    },
                    {
                        "text": "Ixian scholars protest that non-prescient star-tables are pure human mathematics, warning that branding open tools heresy hands Edric's secret cabal another century of extortion over starving worlds.",
                        "next": "b2_a13_e06",
                    },
                    {
                        "text": "Behind the cloudy glass, the Guild envoy barely conceals his relief: orthodox Butlerian fury just destroyed the only open alternative capable of challenging the Navigators' closed monopoly.",
                        "next": "b2_a13_e07",
                    },
                ],
            },
            {
                "text": "[MENTAT] Dissect Edric's hidden CHOAM capture clauses line by line, rallying minor Houses behind open verifiable star-charts.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Your relentless Mentat cross-examination exposes twelve buried surcharges disguised as safety covenants; Landsraad delegates break Guild ranks on the floor and endorse open public navigational standards.",
                        "next": "b2_a13_e06",
                    },
                    {
                        "text": "Edric's amber tank clouds with startled spice eddies as Guild counsel accuses you of inciting economic mutiny that will sink uninsured freighters across the outer rim within months.",
                        "next": "b2_a13_e07",
                    },
                    {
                        "text": "Stilgar admires the surgical takedown yet whispers a sober desert truth: breaking one cartel through sheer Mentat brilliance still leaves free worlds wondering what stops the next House from cornering Ix.",
                        "next": "b2_a13_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a13_e04",
        "title": "The Four-Powers Verification Accord",
        "prose": (
            "\"Trust between conspirators is merely deferred murder; only reciprocal inspection with sealed ledgers holds four empires from the abyss.\" "
            "—from the Four-Powers Protocol by the Butlerian Commission. "
            "Four wary delegations ring Arrakeen's basalt chamber beneath truce lanterns: Lady Jessica's truth-sealed Caladan envoy speaking for a chastened Wallach IX, Spacing Guild liaisons, trembling Tleilaxu masters, and Atreides jurists. "
            "With the assassination plot unmasked, no faction will disarm unilaterally. "
            "Before your sightless face rests a binding mutual verification treaty opening axolotl tanks, Bene Gesserit breeding books, Guild bays, and imperial spice silos to rotating four-power inspectors."
        ),
        "axis": "Deliberative_Consent",
        "alt_axis": "Governance_Centralization",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Ratify binding mutual inspections opening Atreides spice silos alongside Wallach IX breeding indexes and Tleilaxu tanks equally.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica's envoy presses the Caladan ring into hot wax beside Guild and Tleilaxu seals; reciprocal verification replaces shadow assassination with verifiable, enforceable inspection windows across all four houses of power.",
                        "next": "b2_a13_e08",
                    },
                    {
                        "text": "Fremen captains mutter furiously that letting Wallach IX and Tleilaxu eyes inside Arrakis's spice stockpiles rewards treason, while Sisterhood purists hiss over surrendering ninety generations of breeding charts.",
                        "next": "b2_a13_e09",
                    },
                    {
                        "text": "Guild and Tleilaxu delegates sign with suspicious promptness, prompting Jessica's envoy to note dryly that inspected fronts often inspire far subtler laboratories hidden inside unmapped no-chambers.",
                        "next": "b2_a13_e10",
                    },
                ],
            },
            {
                "text": "Send unilateral Atreides inspectors to shutter Tleilaxu tanks and Wallach IX archives while keeping imperial vaults sealed.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fedaykin inspection brigades seize Tleilaxu shipping manifests and Bene Gesserit couriers before dawn, crushing immediate bio-weapon production while keeping Arrakis's deepest strategic reserves safely veiled.",
                        "next": "b2_a13_e09",
                    },
                    {
                        "text": "Jessica's courier delivers a blistering reprimand from Caladan, warning that one-sided disarmament treaties hold only at spearpoint and will unite Wallach IX, Ix, and Tleilax in permanent underground war.",
                        "next": "b2_a13_e10",
                    },
                    {
                        "text": "Tleilaxu masters bow with silky obedience while quietly rerouting their richest genetic samples off-ledger, turning your unilateral enforcement into an inadvertent blueprint for deeper clandestine proliferation.",
                        "next": "b2_a13_e08",
                    },
                ],
            },
            {
                "text": "Decentralize verification to rotating Landsraad and Fremen citizen panels so no secret four-power directorate can collude behind doors.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Minor House observers and sietch water-masters applaud as citizen auditors win rotating inspection credentials, ensuring the four great powers cannot quietly bury one another's treaty breaches.",
                        "next": "b2_a13_e10",
                    },
                    {
                        "text": "Jessica's envoy warns coolly that untrained citizen panels lack the prana-bindu and Mentat acuity to recognize a Face Dancer forgery or trace an altered genetic pedigree line.",
                        "next": "b2_a13_e08",
                    },
                    {
                        "text": "Watching Guild brokers already courting provincial delegates in the corridor, you realize broader inspection rosters resist palace collusion only if ordinary worlds stay immune to quiet spice bribes.",
                        "next": "b2_a13_e09",
                    },
                ],
            },
            {
                "text": "[VOICE] Cut through Wallach IX evasion and Tleilaxu stalling, locking all four powers into irrevocable reciprocal verification.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Your resonant command strips away three hours of diplomatic fog; startled delegates commit to snap reciprocal inspections, binding Wallach IX, Guild, Tleilaxu, and Atreides under identical nonproliferation law.",
                        "next": "b2_a13_e08",
                    },
                    {
                        "text": "Jessica's envoy resists the vocal cadence with rigid Bene Gesserit poise, rebuking you softly for using compulsive pitch inside a hall meant to forge voluntary constitutional peace.",
                        "next": "b2_a13_e09",
                    },
                    {
                        "text": "Even as the ink dries across all four seals, Tleilaxu masters whisper an ironic question: how freely binding is a mutual consent treaty signed while an emperor's Voice still rings in the rafters?",
                        "next": "b2_a13_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a13_e05",
        "title": "Rights of the Awakened Ghola",
        "prose": (
            "\"Ask a resurrected swordmaster whether metal eyes or reborn flesh make a man property, and watch where his hand settles.\" "
            "—from Fragment on Ghola Standing in the Stolen Journals. "
            "Beneath the silver sheen of Tleilaxu lenses, Duncan Idaho stands before the Great Naibs neither ghost nor heirloom weapon, having shattered Bijaz's implanted compulsion by sheer human devotion. "
            "Tleilaxu factors still assert proprietary salvage title over every axolotl-grown vessel, while orthodox priests hiss that engineered flesh holds no sovereign soul. "
            "Stilgar leans forward, waiting to hear whether your charter grants awakened gholas full citizen personhood and anti-backdoor rights."
        ),
        "axis": "Butlerian_Synthesis",
        "alt_axis": "Cognitive_Rights",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Codify full synthetic personhood for awakened gholas, voiding Tleilaxu ownership claims and outlawing hidden neurological kill-switches forever.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan bows his dark head in quiet dignity as the clerk reads the Personhood Statute aloud; no lab may henceforth claim title over an awakened mind or embed hidden obedience switches.",
                        "next": "b2_a13_e09",
                    },
                    {
                        "text": "Qizarate elders tear their robes in fury, insisting that granting full legal souls to Tleilaxu-grown vessels opens the Imperium's floodgates to synthetic dynasties that defy the Orange Catholic Bible.",
                        "next": "b2_a13_e10",
                    },
                    {
                        "text": "Stilgar honors Duncan's freedom yet murmurs a sobering doubt: once law recognizes synthetic personhood, wealthy Great Houses may queue at Tleilaxu tanks seeking endless immortal copies of themselves.",
                        "next": "b2_a13_e11",
                    },
                ],
            },
            {
                "text": "Recognize Duncan's singular recovered soul while banning all future axolotl resurrections as an abomination against mortal water.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar clasps Duncan's forearm as a true sietch brother while sealing the ban on future tanks; desert water-law honors the dead by refusing to manufacture endlessly repeating ghosts.",
                        "next": "b2_a13_e10",
                    },
                    {
                        "text": "Duncan frowns softly at the personal exemption, reminding you that a law protecting one friend of the Emperor while condemning every other engineered soul is privilege rather than justice.",
                        "next": "b2_a13_e11",
                    },
                    {
                        "text": "In the quiet gallery, a Tleilaxu witness smiles faintly behind gloved fingers, realizing a single royal exception proves how easily grief can bend even the fiercest Butlerian prohibition.",
                        "next": "b2_a13_e09",
                    },
                ],
            },
            {
                "text": "Classify gholas as bonded imperial wards requiring continuous Mentat behavioral monitoring until every buried trigger is disproven.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Security counselors applaud your cautious guardianship, placing Duncan and any future synthetic citizens under structured executive vetting so no sleeper assassin can approach the infant heirs unscreened.",
                        "next": "b2_a13_e11",
                    },
                    {
                        "text": "Duncan's voice drops to Caladan granite as he tells you plainly that swapping a Tleilaxu leash for an imperial surveillance collar leaves him no freer than the night he arrived.",
                        "next": "b2_a13_e09",
                    },
                    {
                        "text": "Stilgar watches the wardship clauses expand across three parchment pages, seeing with desert clarity that an unprovable negative—proving no hidden trigger exists—turns temporary custody into lifelong bondage.",
                        "next": "b2_a13_e10",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Spar unarmed beside Duncan in the council ring, proving his autonomous reflexes belong to no Tleilaxu master.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Blinding prana-bindu parries blur through lamplit dust until Duncan halts a palm's breadth from your unguarded throat by pure chosen loyalty—silencing every priest who called him a meat puppet.",
                        "next": "b2_a13_e09",
                    },
                    {
                        "text": "Stilgar steps sharply between you once the bout ends, scolding a blind Emperor for wagering his own jugular on combat theater while Tleilaxu jurists still contest the written law.",
                        "next": "b2_a13_e10",
                    },
                    {
                        "text": "Breathing hard beside you, Duncan realizes with quiet awe and unease that proving his humanity required surpassing ordinary mortal reflexes—leaving lesser engineered minds without a swordmaster's shield.",
                        "next": "b2_a13_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a13_e06",
        "title": "Sunset Clauses on the Messiah's Throne",
        "prose": (
            "\"Emergency crowns never fall of their own weight; unless a prophet writes the hour of his own obsolescence, priests will canonize his shadow.\" "
            "—from Constitutional Drafts by Princess Irulan. "
            "Outside Sietch Tabr's curtained alcove—where Chani's hushed, fierce final plea begged you never to condemn your unborn children to godhood—Princess Irulan and Stilgar spread a stark abdication statute. "
            "It binds the Messiah's throne to an automatic ten-year sunset, devolving taxation, water law, and war powers onto elected assemblies of sietches and free worlds. "
            "Yet Alia warns that quarrelsome parliaments could splinter the Imperium back into civil carnage."
        ),
        "axis": "Deliberative_Consent",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Sign the binding sunset clause transferring throne authority automatically to elected sietch and Great House citizen assemblies.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's fingers tremble with fierce vindication as the imperial wax cools; honoring Chani's deepest hope, your own signature sets an unappealable countdown ending messianic autocracy across ten thousand worlds.",
                        "next": "b2_a13_e10",
                    },
                    {
                        "text": "Alia protests bitterly that handing a battered galaxy to squabbling electoral assemblies invites every surviving Great House to buy votes with melange bribes and reignite planetary feuds.",
                        "next": "b2_a13_e11",
                    },
                    {
                        "text": "Touching Chani's woven desert shawl beside the parchment, Irulan recognizes a poignant constitutional trap: the very citizen assemblies you liberate must first learn not to elect a new prophet.",
                        "next": "b2_a13_e08",
                    },
                ],
            },
            {
                "text": "Reject fixed sunset dates and keep emergency Regency authority intact so Atreides stewards can guide humanity's survival.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Temple governors and cautious generals rally swiftly around the unbroken Regency; with conspirators still unrooted, centralized Atreides stewardship promises steady grain lanes and swift crisis command.",
                        "next": "b2_a13_e11",
                    },
                    {
                        "text": "Irulan closes her ledger with cold sorrow, reminding you that Chani feared nothing more than watching her children inherit an endless emergency throne that devours every human warmth.",
                        "next": "b2_a13_e08",
                    },
                    {
                        "text": "Even Stilgar lowers his gaze from your linen blindfold, silently calculating how an un-sunsetted Regency slowly trains proud Fremen Naibs into obedient palace servants waiting on royal moods.",
                        "next": "b2_a13_e10",
                    },
                ],
            },
            {
                "text": "Pair an elected citizen parliament with a vetted constitutional court holding strict veto over frontier abuses and decrees.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan refines the bicameral clauses with scholar's delight; elected worlds hold the purse and laws while an independent constitutional bench checks both royal edicts and demagogic passions.",
                        "next": "b2_a13_e08",
                    },
                    {
                        "text": "Desert traditionalists grumble that layering a high imperial court above citizen assemblies merely gives former Corrino jurists and Wallach IX lawyers a quiet velvet veto over Fremen freedom.",
                        "next": "b2_a13_e10",
                    },
                    {
                        "text": "Remembering Chani's scorn for gilded courts, you sense the delicate gamble in balanced institutions: constitutional guardrails protect minorities until ambitious factions capture the bench itself.",
                        "next": "b2_a13_e11",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Invoke ancient Fremen Naib accountability, sealing your abdication by desert water-law so no priest may annul it.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Speaking the stark water-oath of Sietch Tabr, you bind the sunset to Fremen custom itself; no Qizarate priest or mechanical bureau can override a Naib who yields leadership by desert law.",
                        "next": "b2_a13_e10",
                    },
                    {
                        "text": "Off-world legal scholars object that anchoring galactic constitutional transition in harsh Fremen ritual alienates urbanized Landsraad populations who dread sietch rule as much as Qizarate rule.",
                        "next": "b2_a13_e11",
                    },
                    {
                        "text": "Irulan records the water-oath beside Chani's name and perceives its sharp edge: tying abdication to desert honor frees Arrakis from theocracy only if Fremen themselves resist becoming an aristocracy.",
                        "next": "b2_a13_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a13_e07",
        "title": "Qizarate Faith-Scoring and the Right to Doubt",
        "prose": (
            "\"When a temple scores every citizen's devotion to allocate water and passage, piety becomes an accounting fraud and doubt becomes treason.\" "
            "—from Inquiry into the Qizarate by Harq al-Ada. "
            "Beneath St. Alia's bronze Temple, captured archivists wheel out crystal spools compiled by Korba's Panegyrists: behavioral faith-scores ranking three million Arrakeen residents by shrine attendance, spice tithes, and overheard skepticism. "
            "Citizens falling below threshold quietly lose water permits and off-world transit passes. "
            "Alia's eyes gleam with ancestral calculation over how scoring prevents riots, yet Stilgar spits on the mosaic floor, demanding you burn the ledgers and enshrine the right to doubt."
        ),
        "axis": "Cognitive_Rights",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Smash Korba's behavioral scoring crystals publicly and write an ironclad right to religious doubt into Imperial civil law.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Blue crystal shards rain across the Temple courtyard as Stilgar watches citizens weep in sudden relief; water and travel return to equal civil standing, and doubting Muad'Dib ceases to be a crime.",
                        "next": "b2_a13_e11",
                    },
                    {
                        "text": "Alia clenches her silver-ringed fists as shattered data scatters, warning that stripping the Regency's early-warning registries leaves underground fanatics and Fedaykin mutineers invisible until blades flash.",
                        "next": "b2_a13_e08",
                    },
                    {
                        "text": "Watching ecstatic pilgrims gather crystal splinters as holy relics of Muad'Dib's mercy, Stilgar mutters darkly that zealots can turn even the abolition of faith-scoring into a fresh liturgical test.",
                        "next": "b2_a13_e09",
                    },
                ],
            },
            {
                "text": "Strip Korba's priests of custody but transfer the behavioral registries to secular imperial auditors to detect insurgent cells.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia approves the cold administrative pivot immediately; freed from Korba's clumsy theology, secular Mentat analysts refine Arrakeen's behavioral indices to flag smuggler rings and Face Dancer infiltrators early.",
                        "next": "b2_a13_e08",
                    },
                    {
                        "text": "Stilgar strides toward the door in disgust, declaring that trading priestly spies for palace bureaucrats changes only the robe worn by the man measuring a free citizen's private heart.",
                        "next": "b2_a13_e09",
                    },
                    {
                        "text": "As Alia seals the transfer writ, an ancestral whisper laughs softly behind her ribs: secular security scores always grow harsher than religious ones because efficiency knows no Sabbath or forgiveness.",
                        "next": "b2_a13_e11",
                    },
                ],
            },
            {
                "text": "Outlaw centralized devotion databases entirely and return water allocation to transparent local sietch and neighborhood water-masters.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's grim features soften into genuine pride as Arrakeen's districts reclaim their own water-rings; abolishing imperial behavioral files restores face-to-face community trust where every ledger stands in daylight.",
                        "next": "b2_a13_e09",
                    },
                    {
                        "text": "Alia argues coldly that decentralized neighborhood committees breed petty clan vendettas, letting conservative quarters starve off-world pilgrims while the central throne loses visibility over famine.",
                        "next": "b2_a13_e11",
                    },
                    {
                        "text": "Handing custody back to local elders reveals an older desert lesson: small communities rarely need crystal scoring engines to enforce conformity when every neighbor already counts your footsteps.",
                        "next": "b2_a13_e08",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Channel millennia of ruined inquisitions to show Alia how faith-scoring hollows both subject and ruler alike.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Sharing the raw ancestral ache of twenty dead police states, you steady Alia's trembling mind; together you outlaw predictive behavioral scoring and anchor the Temple inside strict cognitive liberty.",
                        "next": "b2_a13_e11",
                    },
                    {
                        "text": "Alia recoils half a pace as the ancestral flood brushes a darker, chuckling voice buried inside her skull, snapping back that only weak empires abandon tools that keep fanatic mobs docile.",
                        "next": "b2_a13_e08",
                    },
                    {
                        "text": "Stilgar watches brother and sister speak across dead centuries and shivers silently, realizing how perilously close pre-born memory itself resembles an inescapable tribunal inside one human breast.",
                        "next": "b2_a13_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a13_e08",
        "title": "Auditing the Prescient Black Box",
        "prose": (
            "\"An oracle that cannot state its premises before mortal minds demands obedience indistinguishable from ancient thinking-machine tyranny.\" "
            "—from the Interpretability Standard by the Butlerian Commission. "
            "Fedaykin marshals still clamor to launch preemptive strike fleets against suspect Outer Reach worlds based solely on Alia's fevered trance fragments. "
            "Beside Arrakeen's brass astrolabe, Duncan Idaho's Mentat rigor and Irulan's legal scribes confront the opaque black box of spice-sight: no mortal can cross-examine a vision locked inside one skull. "
            "They propose an auditable interpretability rule—no prescient decree may mobilize legions until independent Mentats trace its causal chain and adversarial red-teams test its blind spots."
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Cognitive_Rights",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Mandate transparent Mentat causal reconstruction and hostile red-team sign-off before any oracular warning can mobilize imperial legions.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan lays out the adversarial review matrix while Irulan countersigns; henceforth no prophet's nightmare launches a fleet unless independent minds reconstruct verifiable evidence and clear red-team stress checks.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Veteran Fedaykin commanders protest bitterly that forcing prophetic warnings through Mentat cross-examination strips Arrakis of strategic surprise, inviting patient conspirators to strike during slow courtroom delays.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Irulan observes a subtle peril as the first Mentat board convenes: translating ineffable spice visions into neat causal briefs can tempt clerks to fabricate tidy rationalizations for royal hunches.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
            {
                "text": "Bar opaque prophetic testimony from war councils altogether, restricting imperial strategy to fallible human intelligence open to debate.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A sharp hush breaks into fierce applause from secular commanders; banishing mystical evidence from war planning restores human agency, ensuring every campaign must persuade ordinary eyes and mortal consciences.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Duncan warns cautiously that blinding statecraft to genuine prescient intelligence while Guild Navigators still peer through spice fog leaves free worlds fighting half-blind against stealthy foes.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Irulan notes quietly in her private margin that outlawing oracular testimony in open council may simply push future Atreides heirs to disguise visions as lucky scouting reports.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
            {
                "text": "Exempt urgent military visions from Mentat review and council consent so Atreides commanders can neutralize threats instantly.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fleet marshals salute crisply as the security carve-out seals; preserving unencumbered rapid-strike oracle authority keeps rebellious Houses terrified of moving first against Arrakeen's fragile Regency.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Duncan slams his Mentat slate onto the brass rail, reminding you that sixty-one billion graves began with commanders declaring one more military vision too urgent for mortal questioning.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Irulan watches marshals already drafting broad definitions of military urgency, realizing an unreviewed emergency exception swallows an entire interpretability charter before its first winter ends.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Blueprint dual-ledger interpretability protocols pitting rival Mentat schools against each oracular claim before sealing mobilization orders.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Your crisp structural design pairs an advocating Mentat against an incentivized falsification team on every oracle decree—earning Duncan's rare grin and Irulan's seal on a gold-standard audit regime.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Palace ministers recoil at the institutional friction, arguing that funding professional royal contrarians to dismantle the Emperor's own visions will paralyze every border garrison across the Imperium.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "While sketching the adversarial ledgers, Duncan catches an ironic shimmer: even the most rigorous Mentat duel depends upon whether the final ruler has humility enough to heed a red-team defeat.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a13_e09",
        "title": "The Commons of Uncharted Lanes",
        "prose": (
            "\"Whoever owns the single bridge across the dark will eventually charge souls for toll, whether he wears a Guild respirator or an Atreides signet.\" "
            "—from Treatise on Choke-Points in the Stolen Journals. "
            "Envoys from Ix and minor Landsraad worlds crowd Arrakeen's wind-scoured court while Spacing Guild factors threaten an immediate cargo blockade. "
            "Before you rest twelve ridulian crystal masters encoding open, human-auditable navigational mathematics—tables capable of ending both Edric's amber cartel and your own spice-hostage choke-point over interstellar shipping. "
            "Stilgar squints through stinging grit, weighing whether freeing the starlanes liberates humanity or strips Arrakis defenseless."
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Butlerian_Synthesis",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Broadcast the open navigational mathematics to every Great House and colony, dismantling imperial and Guild travel monopolies simultaneously.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Twelve crystal broadcasts flash across courier relays before Guild factors can jam the spire; open navigational tables turn interstellar transit into an uncapturable human commons beyond any single throne.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Stilgar grips his cloak against the rising sandwind, warning that surrendering Arrakis's melange leverage lets vengeful Great Houses rebuild independent warships without asking a Fremen Naib's leave.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Watching Guild brokers scramble to rewrite their freight contracts, you perceive a subtle counter-move: once star-charts become free, entrenched cartels immediately pivot to monopolizing the shipyards instead.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
            {
                "text": "Lock the navigational crystals inside a licensed Imperial vault, releasing vetted routes only to worlds honoring arms limits.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Imperial stewards seal the twelve crystals behind vaulted stone; conditional starlane licensing breaks the Guild's unchecked extortion while preserving strong diplomatic leverage to enforce galactic disarmament.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Free-world ambassadors denounce the vault bitterly, saying you merely traded Edric's amber spice tank for an Atreides tollgate where every planet's commerce depends on palace favor.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Guild representatives quietly breathe easier beneath their respirators: a single imperial gatekeeper is far simpler to lobby, capture, or outlast than ten thousand worlds sharing open mathematics.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
            {
                "text": "Destroy Ixian calculation tables while breaking Guild shipping into competing human-steered regional cooperatives bound by desert treaties.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar salutes the fierce two-front strike as Ixian prisms shatter and Guild regional charters split into rival human-led fleets—preserving Butlerian purity while shattering monolithic transport tyranny.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Guild navigators warn grimly that fragmenting Steersman training across regional cooperatives will starve smaller shipping lanes of spice reserves and trigger catastrophic foldspace losses within two years.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "As crystal dust blows across the flagstones, Ixian observers note with dry irony that shattered charts survive in human memory, guaranteeing underground calculation looms will outlive the bonfire.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Likening starlanes to open erg dunes no tribe may fence, decree interstellar navigation an unmonopolizable human commons.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Your desert parable moves even weathered Naibs to lower their blades; proclaiming open starlanes a sacred commons like the deep bled launches humanity toward an unmapped, uncapturable horizon.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Guild emissaries stiffen in horrified fury while CHOAM factors tally plunging spice futures, warning that turning foldspace into an unfenced erg will dissolve the Imperium's economic spine overnight.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Stilgar hears the ancient wind in your cadence and grasps the hidden sacrifice: freeing the stars like open sand guarantees that one day even Arrakis will cease to be the universe's center.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a13_e10",
        "title": "Regulating the Axolotl and the Mind",
        "prose": (
            "\"We swore never to make a machine in the likeness of a human mind—yet forgot that breeding minds in the likeness of a machine is the deeper sin.\" "
            "—from Revised Statute IX by the Butlerian Commission. "
            "Inside the sealed judicial vault stand two perilous exhibits: a Tleilaxu axolotl ledger detailing Face Dancer obedience conditioning, and an Ixian optical calculation loom built strictly as an open human aid without autonomous will. "
            "Orthodox Naibs demand both be pulverized beneath the Orange Catholic Bible. "
            "Awakened Duncan watches beside pale Tleilaxu witnesses, challenging you to draw the statutory line between outlawed servitude and audited human-synthetic partnership."
        ),
        "axis": "Butlerian_Synthesis",
        "alt_axis": "Cognitive_Rights",
        "power": "Power_OtherMemory",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Permit audited transparent Ixian instruments and voluntary synthetic partnership while outlawing coercive ghola conditioning and Face Dancer servitude.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan nods in measured approval as your statute separates consenting human-aid tools from coercive bio-slavery—modernizing the Great Convention so open transparency, not blind fear, guards human dignity.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Orthodox Butlerian preachers roar heresy from the gallery, insisting that licensing even transparent Ixian calculation looms cracks open the ancient dam holding thinking machines at bay.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Watching Tleilaxu clerks study the fine print of voluntary partnership, Duncan notes grimly that every line between tool and master requires restless human vigilance lest convenience blur it.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
            {
                "text": "Reaffirm absolute Butlerian prohibition, ordering both Ixian analytical looms and Tleilaxu axolotl tanks dismantled under desert witness.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Heavy hammers reduce both the glowing Ixian loom and the Tleilaxu glass vat to harmless rubble; Fremen witnesses chant the ancient oath that human flesh alone shall steer human destiny.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Ixian envoys and Tleilaxu masters protest in rare alliance that indiscriminate prohibition punishes transparent healing instruments alongside covert assassins, starving outer worlds of medical and navigational advances.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Duncan sweeps a sliver of crushed Ixian quartz with his boot and wonders silently whether smashing visible machines merely guarantees the next forbidden synthesis matures deep inside hidden moons.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
            {
                "text": "License covert Imperial bio-synthesis and analytical looms behind classified vaults to outpace unseen off-world rivals.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tleilaxu specialists bow deeply as imperial seals transfer both exhibits into fortified palace basements; state-directed synthesis gives House Atreides decisive technological superiority over every plotting rival.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Duncan steps away from the dais with cold disappointment, warning that a crown secretly employing banned conditioning looms becomes indistinguishable from the Bene Tleilax masters it claimed to judge.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Closing the vault doors behind classified locks, you taste an unmistakable imperial irony: the loudest defenders of public Butlerian orthodoxy are almost always its busiest clandestine customers.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Recall pre-Jihad machine bondage directly, crafting an auditable, consent-bound symbiosis statute anchored in human sovereignty.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Speaking with the raw memory of ancestors who surrendered judgment to comfortable engines, you forge a living symbiosis charter—permitting audited instruments while outlawing every opaque surrender of human will.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Tleilaxu masters bristle at the strict consent audits while orthodox priests recoil from your nuance, leaving both purists and bio-engineers accusing the blind Emperor of rewriting sacred scripture.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Duncan listens to the ancient sorrow trembling beneath your statutory prose and understands that the true Butlerian danger was never silicon or flesh, but human eagerness to abdicate responsibility.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a13_e11",
        "title": "The Blind Emperor's Constitutional Seal",
        "prose": (
            "\"Before stepping sightless into the deep bled, Muad'Dib left two infants in a stone room and asked whether law could bind what prophecy could not.\" "
            "—from Final Sietch Chronicle by Princess Irulan. "
            "Inside Sietch Tabr's lamplit birth chamber, newborn Leto and Ghanima breathe softly beside Chani's cooling desert shroud and her final water-rings. "
            "Around the stone slab stand awakened Duncan Idaho, watchful St. Alia, grim Stilgar, and penitent Princess Irulan holding molten gold wax. "
            "Before you walk blind into Shai-Hulud's wilderness, one culminating constitutional seal must govern the Regency and your children's fractured Imperium."
        ),
        "axis": "Deliberative_Consent",
        "alt_axis": "Governance_Centralization",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Seal the Constitutional Parliament Charter binding Alia's Regency to elected assemblies, anti-manipulation rights, and mutual inspection.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duke Leto's signet presses cleanly into warm gold beside Chani's cooling hand; your infants inherit a constitutional commonwealth guarded by elected assemblies, cognitive liberty, and verifiable four-power peace.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Alia accepts the Regency oath with taut unease, warning beside the woven crib that binding her hands inside parliamentary checks could delay swift action if Corrino remnants strike Tabr.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Watching the twin infants blink with impossibly ancient awareness, Irulan whispers that no parchment constitution has yet been tested by pre-born children who remember every loophole in human history.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
            {
                "text": "Seal the Oracular Liability and Symbiosis Compact placing prescience and synthetic partnerships under rigorous red-team threshold courts.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The heavy hawk signet anchors a disciplined regulatory order; independent Mentat courts now audit every high-risk vision, Ixian chart, and ghola right so power never again outruns accountable scrutiny.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Stilgar frowns above Chani's quiet shroud, lamenting that your grand institutional tribunals hand Arrakis's future to clever urban judges rather than simple desert honor and water-discipline.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Alia traces the cooling gold seal with a subtle chill, sensing how a strong licensing bench might either save her from ancestral madness or become the very instrument a clever tyrant seizes.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
            {
                "text": "Reject imperial charters and parliaments alike, dispersing open star-charts while leaving Tabr's lone Naib guardianship over your twins.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You snap the golden wax bar cleanly in two before the stunned chamber; freeing interstellar lanes while returning Leto and Ghanima to Sietch Tabr's desert hearth ends imperial paternalism at its root.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Irulan cries out softly as months of constitutional work fall unsealed, warning that abandoning central charters altogether leaves Arrakis exposed to fracturing Qizarate warlords and predatory Great Houses.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Standing sentinel beside Chani's bier, Alia recognizes the fierce Fremen paradox of your refusal: walking away from every written charter spares your soul while transferring the storm onto your heirs.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Foresee the three-thousand-year Tyrant shadow and seal a strict Butlerian assembly guardrail so your twins never rule unchecked.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "A last blinding flash reveals sandtrout armor and three millennia of lonely tyranny; you seal an orthodox Butlerian constitutional guardrail empowering free assemblies to restrain even a god-emperor.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Beside the crib, Alia shudders as infant Leto turns his startlingly lucid gaze directly toward your bandaged eyes—silently contesting whether mortal assemblies can survive the unseen storm ahead.",
                        "next": "b2_a13_e12",
                    },
                    {
                        "text": "Lowering your hand from the cooling wax above Chani's shroud, you realize the final irony of blind prophecy: only by trusting fallible citizens can you hope to make your own Golden Path unnecessary.",
                        "next": "b2_a13_e12",
                    },
                ],
            },
        ],
    },
]
