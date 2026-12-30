"""Book III (Children of Dune) · Arc 13: Pre-Born Alignment & Harum's Constitutional Law.

11 bespoke SweepWeave 0.1.9 encounters (b3_a13_e01 .. b3_a13_e11) leading into
the legislative statute router b3_a13_e12 and Book III's six moral-architecture endings.
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b3_a13_e01",
        "title": "The Alignment Failure of St. Alia",
        "prose": (
            "\"When a mind absorbs generations without a verifiable boundary, ancestral memory ceases to counsel and begins to overwrite the steward.\" "
            "—from the Proceedings of the Butlerian Commission, Arrakeen Inquiry. "
            "Incense hangs acrid over the Regent's obsidian council table while St. Alia paces behind velvet screens, Baron Vladimir Harkonnen's predatory cadence bleeding through her laugh. "
            "Her Abomination exposes a terror beyond palace treason: superhuman intelligence drifting recursively from its founders' values without halt or audit. "
            "Beside you, Ghanima steadies nine-year-old shoulders while Lady Jessica spreads red-inked containment statutes before the trembling Regency wardens."
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Mandate statutory licensing, independent Mentat red-teaming, and strict liability seals on every pre-born or prescient capability crossing threshold.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica stamps the licensing threshold with quiet resolve while senior Mentats begin logging Alia's vocal anomalies, proving catastrophic drift demands pre-deployment containment before it claims a throne.",
                        "next": "b3_a13_e04",
                    },
                    {
                        "text": "Alia hurls a gilded inkwell across the marble floor, Baron Harkonnen's baritone roaring that bureaucratic ledgers cannot cage an awakened bloodline once the spice threshold has already broken.",
                        "next": "b3_a13_e05",
                    },
                    {
                        "text": "Drafting strict liability thresholds exposes a sobering paradox: whoever certifies the safe ceiling of ancestral minds swiftly inherits the very monopoly power those thresholds were meant to restrain.",
                        "next": "b3_a13_e06",
                    },
                ],
            },
            {
                "text": "Outlaw pre-born spice-agony rites and covert mental conditioning, enshrining inviolable human cognitive sanctity above imperial expediency.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear prohibition hushes the chamber as Ghanima clasps your wrist in solidarity, drawing a permanent moral boundary around unborn minds that neither priesthood nor Sisterhood may breach.",
                        "next": "b3_a13_e05",
                    },
                    {
                        "text": "Jessica's jaw tightens under her black cowl; she warns coolly that outlawing every frontier mental discipline leaves humanity defenseless against rival houses refining hidden weapons beyond Arrakis.",
                        "next": "b3_a13_e06",
                    },
                    {
                        "text": "Even while declaring human minds untouchable, you hear Alia weeping softly behind Harkonnen's sneer, realizing prohibition alone cannot heal an intelligence already fractured by its makers' ambition.",
                        "next": "b3_a13_e04",
                    },
                ],
            },
            {
                "text": "Reject centralized palace censorship and summon decentralized sietch peer-review panels to witness, test, and restrain ancestral drift openly.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Desert Naibs along the colonnade strike their crysknife hilts in approval, eager to drag Alia's secretive inner court into open sietch scrutiny where flatterers cannot disguise possession.",
                        "next": "b3_a13_e06",
                    },
                    {
                        "text": "Qizarate jurists scoff that unlettered desert elders lack the subtlety to spot Harkonnen mimicry, warning that open hearings will turn Abomination into sectarian riot across Arrakeen.",
                        "next": "b3_a13_e04",
                    },
                    {
                        "text": "Inviting many eyes onto Alia's collapse strips away priestly mystique, yet you notice the Baron smiling through her teeth as he calculates how easily crowds split when frightened.",
                        "next": "b3_a13_e05",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Probe Alia's unguarded ancestral stream directly to map Harkonnen value-drift and derive empirical containment thresholds.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Plunging through shared Atreides memory isolates the exact synaptic seam where Harkonnen appetite hijacked Alia's mercy, yielding hard diagnostic biomarkers for every future pre-born containment statute.",
                        "next": "b3_a13_e04",
                    },
                    {
                        "text": "Alia recoils with a blood-chilling shriek as the Baron slams ancestral shutters against your intrusion, leaving Jessica pale at how violently an audited mind retaliates when cornered.",
                        "next": "b3_a13_e05",
                    },
                    {
                        "text": "Your clinical breach extracts exact red-line metrics from your aunt's agony, forcing you to confront how swiftly protective red-teaming can mirror the very mental violation it condemns.",
                        "next": "b3_a13_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a13_e02",
        "title": "Fiduciary Law of the Living Desert",
        "prose": (
            "\"An empire that prices living sand solely by its melange tonnage learns too late that ecological debt forecloses faster than any CHOAM ledger.\" "
            "—from Chronicles of the Greening by the Princess Irulan. "
            "Warm rain beads across Arrakeen's limestone parapet, smelling of wet weeds that slowly poison the deep erg's wild sandtrout. "
            "Below the qanat aqueducts, Stilgar's desert Naibs confront imperial hydrologists and spice factors over who owns Dune's climate. "
            "With Irulan holding the planetary charter draft, you must decide whether Shai-Hulud's biosphere and Fremen water-autonomy stand above imperial decree."
        ),
        "axis": "Cognitive_Rights",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Codify Shai-Hulud's living sand-cycle and sietch water-autonomy as inviolable fiduciary rights beyond imperial terraforming or spice cartels.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar bows his graying head as Irulan inks the non-derogable desert covenant, granting the open erg legal standing that neither CHOAM factors nor Qizarate governors can revoke.",
                        "next": "b3_a13_e05",
                    },
                    {
                        "text": "Arrakeen's water-barons erupt in fury along the gallery, insisting that halting canal expansion starves millions of urban pilgrims who moved to Dune expecting Muad'Dib's promised paradise.",
                        "next": "b3_a13_e06",
                    },
                    {
                        "text": "Naming the worm's habitat a sovereign right rescues wild dunes from greed, yet Ghanima quietly notes that even sacred ecology becomes a cage when carved in stone.",
                        "next": "b3_a13_e07",
                    },
                ],
            },
            {
                "text": "Establish a unified imperial hydrological bureau optimizing rain-catchments, spice quotas, and urban welfare through predictive custodial metrics.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's administrative scribes applaud your balanced yield curves, swiftly drafting water-ration schedules that stabilize both melange exports and Arrakeen's swelling orchard districts without immediate famine.",
                        "next": "b3_a13_e06",
                    },
                    {
                        "text": "Stilgar spits dryly beside the marble trough, warning that Fremen did not shed blood across the Shield Wall to have stillsuit quotas scored by palace clerks.",
                        "next": "b3_a13_e07",
                    },
                    {
                        "text": "Your predictive hydrology charts solve this decade's drought cleanly while reducing living sietches to managed variables—proof that benevolent optimization erases autonomy faster than open conquest.",
                        "next": "b3_a13_e05",
                    },
                ],
            },
            {
                "text": "Dismantle off-world terraforming engines and weather-monitors under strict Butlerian custom, restoring the desert by human discipline alone.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Old Fedaykin veterans lift their crysknives in fierce relief as Ixian climate-relays are unbolted from the aqueduct walls, returning stewardship of sand and dew to weathered hands.",
                        "next": "b3_a13_e07",
                    },
                    {
                        "text": "Irulan cautions that tearing out orbital moisture gauges blinds Arrakis to accelerating ecological tipping points, risking total worm extinction before bare desert eyes notice the collapse.",
                        "next": "b3_a13_e05",
                    },
                    {
                        "text": "Purging every mechanical sensor satisfies Butlerian purity, yet watching rain clouds still gather unmeasured overhead reveals how stubbornly nature ignores nostalgic prohibitions once climate momentum begins.",
                        "next": "b3_a13_e06",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read deep erg salt-gradients to anchor desert fiduciary law in decentralized sietch telemetry instead of palace registries.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Tracing moisture-scent along the wind lets you mark surviving sandtrout breeding basins exactly, empowering independent southern sietches to trigger mandatory qanat closures whenever dune salinity falls.",
                        "next": "b3_a13_e05",
                    },
                    {
                        "text": "CHOAM envoys protest furiously that handing legal veto triggers to scattered desert tribes turns imperial spice stability into a hostage of rival Naib blood-feuds.",
                        "next": "b3_a13_e06",
                    },
                    {
                        "text": "Ground-truth desert signs outstrip every Arrakeen ledger, yet decentralizing ecological custody forces you to accept that free tribes may sometimes choose pastures over ancient makers.",
                        "next": "b3_a13_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a13_e03",
        "title": "Refusing the Single Sovereign Bottleneck",
        "prose": (
            "\"Put all survival inside one immortal skull and you have not secured humanity; you have merely built extinction a single door.\" "
            "—from Notes on Imperial Bottlenecks by Harq al-Ada. "
            "Inside Sietch Tabr's dim limestone council chamber, Ghanima folds her small desert-stained hands across an open star-chart spanning ten thousand worlds. "
            "Stilgar stands iron-backed beside her while Lady Jessica watches your faint sandtrout shimmer in silent dread. "
            "They challenge the Golden Path's solitary Tyrant with an audacious counter-architecture: a decentralized federation of open Mentat, Bene Gesserit, and Fremen schools."
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Deliberative_Consent",
        "power": "Power_Mentat",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Champion Ghanima's decentralized federation dispersing Mentat logic, prana-bindu, and desert science openly across a thousand autonomous worlds.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima's eyes flash with fierce relief as Stilgar pledges Tabr's couriers to carry open training primers off-world, shattering CHOAM and Qizarate gatekeeping before a single Tyrant hardens.",
                        "next": "b3_a13_e06",
                    },
                    {
                        "text": "Jessica steps forward with cold Bene Gesserit precision, warning that scattering unguarded mental arts into feudal hands guarantees a dozen rival warlords breeding reckless Kwisatz Haderachs.",
                        "next": "b3_a13_e07",
                    },
                    {
                        "text": "Endorsing plural schools lifts the crushing solitude from your shoulders, though a chill whisper inside ancestral memory asks whether a thousand divided academies can ever foresee Kralizec.",
                        "next": "b3_a13_e04",
                    },
                ],
            },
            {
                "text": "Warn Stilgar that unvetted diffusion invites rogue superhumans, insisting one licensed imperial steward must govern frontier cognitive craft.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica inclines her head in guarded agreement, noting that strict central licensing of Mentat and prana-bindu faculties keeps catastrophic capability from leaking into vengeful minor houses.",
                        "next": "b3_a13_e07",
                    },
                    {
                        "text": "Ghanima slams her palm flat onto the star-chart, accusing you of echoing Baron Harkonnen's hunger for monopoly behind the polite disguise of public safety and parental care.",
                        "next": "b3_a13_e04",
                    },
                    {
                        "text": "Closing the bottleneck protects the Imperium from chaotic splintering today, yet Stilgar's sorrowful gaze reminds you how quickly every protective monopoly calcifies into an unassailable cage.",
                        "next": "b3_a13_e06",
                    },
                ],
            },
            {
                "text": "Charter rotating inter-world review councils that audit every school's curricula while outlawing secret Guild or Sisterhood monopolies.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Both Stilgar and Ghanima study the rotating council diagram with grudging admiration, seeing a constitutional balance that breaks closed brotherhoods without abandoning shared planetary standards.",
                        "next": "b3_a13_e04",
                    },
                    {
                        "text": "Jessica laughs softly without humor, reminding you that the Sisterhood outlasted twenty Landsraad committees by hiding its true curriculum behind courteous public charters and compliant clerks.",
                        "next": "b3_a13_e06",
                    },
                    {
                        "text": "Rotating oversight prevents one house from seizing the curriculum permanently, yet you sense how bitterly rival orders will lobby to pack those very review benches within a generation.",
                        "next": "b3_a13_e07",
                    },
                ],
            },
            {
                "text": "[MENTAT] Compute thousand-world resilience curves proving open federated schools endure shocks that shatter any solitary immortal sovereign.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Your rapid failure-tree analysis strips bare the fragility of single-point rule, silencing Jessica's objections as the numbers confirm distributed diversity outperforms one brittle oracle under crisis.",
                        "next": "b3_a13_e06",
                    },
                    {
                        "text": "Stilgar frowns over the chalked probability arcs, muttering that Mentat equations discount human cowardice—the ease with which free worlds trade liberty for spice during lean years.",
                        "next": "b3_a13_e07",
                    },
                    {
                        "text": "The calculus vindicates pluralism on paper, yet a haunting residual term flashes behind your eyes: open networks survive extinction only if their citizens choose vigilance over comfort.",
                        "next": "b3_a13_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a13_e04",
        "title": "Farad'n's Salusa-Arrakis Verification Court",
        "prose": (
            "\"Trust between former enemies is a literary ornament; peace endures only where every house submits its hidden vaults to reciprocal inspection.\" "
            "—from The Salusa-Arrakis Protocol by Harq al-Ada. "
            "Beneath neutral copper pennants between Corrino and Atreides guards, Prince Farad'n lays a leather-bound verification covenant before you and Princess Irulan. "
            "Trained in prana-bindu discipline by Jessica, the Corrino heir proposes an independent cross-house tribunal empowered to inspect Sardaukar barracks, Qizarate temples, Tleilaxu tanks, and Ixian workshops without imperial veto."
        ),
        "axis": "Deliberative_Consent",
        "alt_axis": "Governance_Centralization",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Ratify reciprocal inspection warrants binding Corrino, Atreides, Guild, and Ixian laboratories equally under one independent verification tribunal.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n exhales in measured satisfaction while Irulan countersigns the inspection schedules, founding the first cross-house arms and capability tribunal since the original Great Convention.",
                        "next": "b3_a13_e08",
                    },
                    {
                        "text": "Guild and Tleilaxu observers stiffen behind their spice-filtered masks, muttering that opening deep navigation tanks and axolotl vaults to Salusan bailiffs violates ten millennia of commercial secrecy.",
                        "next": "b3_a13_e09",
                    },
                    {
                        "text": "Submitting Atreides chambers to Corrino-nominated inspectors proves your good faith, yet you perceive immediately how intelligence services will compete to infiltrate the Court's supposedly neutral auditors.",
                        "next": "b3_a13_e10",
                    },
                ],
            },
            {
                "text": "Exempt Atreides prescient archives from external warrants so House Corrino cannot weaponize legal oversight against Arrakis.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hardline Fedaykin wardens relax at your carve-out, safeguarding Arrakis's deepest spice-trance dossiers while still compelling Salusa Secundus and Ix to bare their workshops before tribunal eyes.",
                        "next": "b3_a13_e09",
                    },
                    {
                        "text": "Farad'n snaps the leather folio shut with chill dignity, observing that an inspection court binding only the defeated is merely imperial occupation dressed in judicial robes.",
                        "next": "b3_a13_e10",
                    },
                    {
                        "text": "Protecting Atreides secrets preserves tactical leverage today, yet Irulan's saddened look confirms that one-sided transparency quietly teaches every signatory to build deeper secret chambers underground.",
                        "next": "b3_a13_e08",
                    },
                ],
            },
            {
                "text": "Authorize the Verification Court to certify audited Ixian instruments and Tleilaxu gholas under transparent non-proliferation covenants.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ixian artificers lean forward eagerly as Farad'n endorses tiered certification seals, pulling forbidden subterranean research into the daylight of public safety audits and binding treaty law.",
                        "next": "b3_a13_e10",
                    },
                    {
                        "text": "Orthodox Qizarate observers hiss through clenched teeth, accusing Irulan and Farad'n of smuggling machine heresy into the Imperium behind polite phrases about verification and shared compliance.",
                        "next": "b3_a13_e08",
                    },
                    {
                        "text": "Regulating Ixian and Tleilaxu craft replaces blind prohibition with inspectable norms, though you note the Guild envoy already calculating how certification fees might squeeze smaller inventive worlds.",
                        "next": "b3_a13_e09",
                    },
                ],
            },
            {
                "text": "[MENTAT] Expose buried Guild-Tleilaxu loophole clauses in the treaty draft and seal them with verifiable audit hooks.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Your finger lands directly on Article Nine's concealed Face Dancer exemption, winning Farad'n's startled admiration as Irulan replaces the hollow clause with continuous cross-checked audit protocols.",
                        "next": "b3_a13_e08",
                    },
                    {
                        "text": "The Guild-Tleilaxu delegate turns ash-gray behind amber goggles and threatens immediate transport surcharges on Arrakis unless your invasive technical inspection annexes are softened before ratification.",
                        "next": "b3_a13_e09",
                    },
                    {
                        "text": "Closing every legal escape hatch turns the Verification Court into a formidable machine of statecraft, forcing you to wonder whether flawless enforcement leaves room for necessary dissent.",
                        "next": "b3_a13_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a13_e05",
        "title": "Scaling the Parliament of Harum",
        "prose": (
            "\"Inside my skull, Pharaoh Harum keeps ten thousand ancestors from devouring one boy only by forcing them to argue in turn; why should living worlds deserve less?\" "
            "—from The Stolen Journals, Early Arrakeen Drafts. "
            "Sunlight slants across the stepped amphitheater where delegates from twelve Landsraad worlds sit knee-to-knee with Fremen Naibs, Bene Gesserit proctors, and Guild factors. "
            "Jessica watches your inner stillness with wary hope while Stilgar grips his crysknife. "
            "Can Harum's delicate internal treaty scale outward into a genuine multi-world moral parliament?"
        ),
        "axis": "Deliberative_Consent",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Externalize Harum's rule into a rotating multi-world civic assembly that must renew imperial mandates through iterative moral consent.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Murmurs of stunned relief ripple up the limestone tiers as Stilgar and off-world envoys endorse fixed sunset clauses, proving legitimacy can grow from recurring consent rather than worship.",
                        "next": "b3_a13_e09",
                    },
                    {
                        "text": "Jessica's sharp question slices the applause: what happens when a terrified assembly votes away minority worlds' water or knowledge during the first harvest crisis after sunset?",
                        "next": "b3_a13_e10",
                    },
                    {
                        "text": "Translating your private ancestral council into public law frees you from becoming an eternal warder, yet Harum whispers within that real parliaments fracture far uglier than memories.",
                        "next": "b3_a13_e11",
                    },
                ],
            },
            {
                "text": "Declare that slow mortal assemblies invite catastrophe before Kralizec, reserving supreme emergency override for one awakened Atreides.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Anxious planetary governors exhale visibly at the promise of swift executive shelter, willing to trade messy parliamentary debate for the iron certainty of Atreides foresight during upheaval.",
                        "next": "b3_a13_e10",
                    },
                    {
                        "text": "Stilgar rises abruptly from the stone bench, declaring that Fremen never chose a Naib who forbade challenge—and warning that unchallengeable emergency power never surrenders itself willingly.",
                        "next": "b3_a13_e11",
                    },
                    {
                        "text": "Claiming emergency guardianship feels merciful when extinction looms across your vision, yet watching delegates bow reflexively confirms how instantly paternalism trains citizens to stop thinking.",
                        "next": "b3_a13_e09",
                    },
                ],
            },
            {
                "text": "Forbid Bene Gesserit Voice, spice-trance rhetoric, and emotional scoring inside parliamentary chambers so consent rests on uncoerced argument.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Truthsayer monitors and Mentat scribes establish clean acoustic protocols across the limestone amphitheater, guaranteeing every planetary delegate debates charter articles without subliminal pitch-control or priestly intimidation.",
                        "next": "b3_a13_e11",
                    },
                    {
                        "text": "Jessica arches one poised brow, observing that stripping trained cadence from public speech merely shifts advantage to the wealthiest rhetoricians and loudest demagogues on the floor.",
                        "next": "b3_a13_e09",
                    },
                    {
                        "text": "Guarding the chamber against Voice preserves genuine deliberation, yet you recognize a subtler trap: even plain words spoken by Muad'Dib's son carry inherited awe no statute silences.",
                        "next": "b3_a13_e10",
                    },
                ],
            },
            {
                "text": "[VOICE] Tune Fremen and Landsraad tongues into one lucid harmonic register to bridge their deadlock and accelerate charter consensus.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Your calibrated resonance melts ten years of sectarian bitterness across the amphitheater, guiding rival delegates past wounded pride into signing the framework of Harum's External Assembly.",
                        "next": "b3_a13_e09",
                    },
                    {
                        "text": "Jessica's sharp hand-sign halts the hall as she exposes your subtle vocal steering, shaming delegates who nearly signed a liberty charter under Bene Gesserit compulsion.",
                        "next": "b3_a13_e10",
                    },
                    {
                        "text": "The chamber cheers an accord born of your velvet acoustic nudge, leaving a bitter question coiled behind your tongue: does engineered harmony count as free consent at all?",
                        "next": "b3_a13_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a13_e06",
        "title": "The Post-Butlerian Wager of Jacurutu",
        "prose": (
            "\"We smashed thinking machines to reclaim our souls, then bred human calculators and spice-mutants to serve the same thrones—call that purity if you dare.\" "
            "—from the Minority Dissent of the Butlerian Commission. "
            "Deep beneath Jacurutu's stolen water-vaults, an Ixian envoy uncovers humming blue crystal schematics: proto-no-fields blocking prescient sight and mechanical foldspace compasses. "
            "Beside the stone table stands Duncan Idaho—a Tleilaxu-forged ghola who won back his human conscience through sheer suffering. "
            "The wager cuts straight to your skin: can audited human-machine symbiosis deliver the Scattering cleanly without trapping you inside a worm?"
        ),
        "axis": "Butlerian_Synthesis",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Amend the Butlerian Covenant to permit open-audit Ixian navigation machines and recognize awakened gholas as full moral persons.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan's metal-gray eyes gleam with quiet vindication while the Ixian engineer seals open inspection blueprints into the record, grounding post-Butlerian cooperation in human dignity and transparent mechanics.",
                        "next": "b3_a13_e10",
                    },
                    {
                        "text": "A Guild observer shudders violently inside his spice-mist collar, warning that legalizing navigation machines and synthetic citizens will ignite religious war across every conservative Landsraad fief.",
                        "next": "b3_a13_e11",
                    },
                    {
                        "text": "Granting gholas equal personhood and machines inspectable charters breaks the Imperium's ancient hypocrisy, yet you glimpse Tleilaxu Masters quietly scheming to turn synthetic rights into commercial leverage.",
                        "next": "b3_a13_e08",
                    },
                ],
            },
            {
                "text": "Uphold the Orange Catholic ban without exception, shattering the Ixian crystals lest autonomous minds re-enslave humanity.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Blue crystal splinters across Jacurutu's damp stone beneath your boot, reaffirming humanity's vow never again to surrender navigation or moral judgment to cold silicon likenesses.",
                        "next": "b3_a13_e11",
                    },
                    {
                        "text": "Duncan catches your sleeve with scarred fingers, asking harshly whether preserving Butlerian orthodoxy is worth condemning both you and humanity to three millennia of biological tyranny.",
                        "next": "b3_a13_e08",
                    },
                    {
                        "text": "Destroying the prototypes keeps the commandment intact in daylight, yet the Ixian envoy's faint, practiced smile tells you identical crystal matrices already hum ten kilometers beneath Ix.",
                        "next": "b3_a13_e10",
                    },
                ],
            },
            {
                "text": "Permit strictly bounded Ixian no-fields as auditable privacy shields against prescient surveillance while outlawing autonomous weapons.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan nods once in brisk approval as the Ixian drafts strict risk tiers: defensive no-fields licensed openly to shield citizens from oracles, lethal hunter-seeker autonomy banned unconditionally.",
                        "next": "b3_a13_e08",
                    },
                    {
                        "text": "The Tleilaxu representative murmurs dryly that every shield engineered to hide free citizens from prophets will just as effortlessly hide assassins, smugglers, and rogue bio-forges.",
                        "next": "b3_a13_e10",
                    },
                    {
                        "text": "Drawing a clean statutory border between defensive privacy tools and autonomous predators sounds elegant in Jacurutu's dark, until you realize dual-use optics blur that border overnight.",
                        "next": "b3_a13_e11",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace whether audited Ixian navigation and no-fields sever Kralizec's extinction vectors without requiring worm-metamorphosis.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Opening your spice-sight onto the crystal matrix fractures the iron tunnel of your vision into brilliant unseen haze—proof that audited no-fields can shield diaspora without a Tyrant.",
                        "next": "b3_a13_e10",
                    },
                    {
                        "text": "A razor edge of unseen void slices back across your optic nerves, terrifying the Guild witness as dark mechanical blind spots swallow entire sectors of Atreides foresight.",
                        "next": "b3_a13_e11",
                    },
                    {
                        "text": "The vision's sudden blindness exhilarates and humbles you simultaneously: welcoming no-fields means surrendering your certainty that humanity will survive, trusting free strangers to choose life themselves.",
                        "next": "b3_a13_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a13_e07",
        "title": "The Preacher's Indictment of Paternalism",
        "prose": (
            "\"Give mortals a merciful god, a faultless oracle, or an infallible judge, and within three generations they forget how to lift a moral weight of their own.\" "
            "—from The Stolen Journals, Transcript of the Blind Sermon. "
            "Noon glare beats across Arrakeen's Temple Plaza as the ragged blind Preacher—Paul Muad'Dib returned from the erg—rests one dusty hand on Duncan Idaho's shoulder. "
            "Turning burned sockets toward Alia's gilded balcony and your small silhouette alike, he denounces every benevolent custodian—prophetic, clerical, or predictive—for crippling human agency."
        ),
        "axis": "Cognitive_Rights",
        "alt_axis": "Deliberative_Consent",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Enact an unqualified deontological ban on Qizarate loyalty-scoring, subliminal Voice persuasion, and prophetic decrees over citizens.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A rare, terrible smile softens the Preacher's weathered mouth as Duncan lifts your written proclamation above the hushed crowd, dismantling the Qizarate's predictive loyalty indices on the spot.",
                        "next": "b3_a13_e11",
                    },
                    {
                        "text": "Alia's armored temple guards slam pikes across the porphyry steps, shrieking that stripping prophetic authority invites provincial rebellion across sixty conquered worlds before sunset.",
                        "next": "b3_a13_e08",
                    },
                    {
                        "text": "Outlawing paternalistic persuasion honors your father's bitter wisdom, yet watching stunned pilgrims beg someone to tell them how to pray reveals how deeply dependency already took root.",
                        "next": "b3_a13_e09",
                    },
                ],
            },
            {
                "text": "Answer the Preacher gently that disciplined custodial foresight still spares billions from sectarian chaos and famine.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Merchants and fearful mothers along the colonnade weep in gratitude at your steady assurance, preferring supervised peace under an Atreides shepherd to the jagged risks of liberty.",
                        "next": "b3_a13_e08",
                    },
                    {
                        "text": "Duncan steps angrily between you and the blind prophet, swearing he did not die twice for House Atreides merely to watch Paul's son refine a gentler prison.",
                        "next": "b3_a13_e09",
                    },
                    {
                        "text": "Your father says nothing—he only turns his eyeless face away in desolate recognition, proving that every empire justifies its chains by pointing accurately at the graves outside.",
                        "next": "b3_a13_e11",
                    },
                ],
            },
            {
                "text": "Shatter Qizarate information capture by publishing the Preacher's unedited sermons alongside every imperial census and audit.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Guild courier presses and sietch storytellers seize the unredacted transcripts before dusk, breaking the priesthood's monopoly over public truth without raising a single palace banner.",
                        "next": "b3_a13_e09",
                    },
                    {
                        "text": "Alia's censors burn the first bundles in the plaza braziers, warning that flooding restless pilgrims with heretical forecasts will tear Arrakeen's fragile grain supply lines apart.",
                        "next": "b3_a13_e11",
                    },
                    {
                        "text": "Opening the archives strips priests of hidden leverage, though Duncan mutters wryly beside you that radical transparency still leaves the crowd drowning in contradictory prophecies.",
                        "next": "b3_a13_e08",
                    },
                ],
            },
            {
                "text": "[VOICE] Cancel every hypnotic harmonic on the Temple speakers so the plaza hears the Preacher's plain warning unmanipulated.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Your counter-frequency strips away the Qizarate choir's trance-inducing drone, letting Paul's raw mortal voice cut cleanly through fanaticism until armed zealots lower their knives in silence.",
                        "next": "b3_a13_e11",
                    },
                    {
                        "text": "Temple acousticians crank their bronze horns higher in panic, twisting the square into jarring static while Alia snarls from the parapet that you have profaned sacred ritual.",
                        "next": "b3_a13_e08",
                    },
                    {
                        "text": "Using Bene Gesserit mastery solely to silence manipulation clears the plaza air, yet you taste the subtle irony of deploying esoteric vocal power to defend ordinary listeners.",
                        "next": "b3_a13_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a13_e08",
        "title": "Recursive Value-Drift and the Spice Threshold",
        "prose": (
            "\"Every catastrophic crossing begins one step below the threshold, where its architects swear that one more drop of spice merely sharpens prudence.\" "
            "—from the Butlerian Commission, On Thresholds of Unbound Mind. "
            "Inside Arrakeen's vaulted Scriptorium, Lady Jessica unrolls the Sisterhood's ancient breeding charts opposite Alia's erratic decrees, Baron Harkonnen's mockery still tainting the Regency archives. "
            "Here the charter's sharpest teeth are forged: statutory caps on hereditary prescience, binding red-lines against unverified ancestral downloads, and criminal liability for covert genetic optimization."
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Enact hard statutory spice-trance thresholds requiring independent risk audits before any oracle projects multi-world futures.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica signs the threshold schedule with sober discipline, establishing measurable dosage and projection ceilings that force both Atreides heirs and Guild Navigators into accountable safety review.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "An intercepted Harkonnen cipher tucked inside Alia's ledger mocks your neat legal boundaries, boasting that desperate houses always cross forbidden thresholds behind closed vault doors.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Setting numeric caps on prescience acknowledges human fallibility honestly, yet you recognize how swiftly clever practitioners will split one colossal forecast into ten seemingly compliant whispers.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
            {
                "text": "Abolish the Sisterhood's secret breeding index and publish all genealogical registries to safeguard unborn cognitive autonomy.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Breaking the wax seal over ninety generations of engineered bloodlines sends tremors through Wallach IX while freeing future children from serving as pawns in an unconsented messiah project.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Jessica's fingers whiten along the parchment rim; she warns fiercely that opening raw genetic indices hands Tleilaxu slavers and Harkonnen remnants a ready map to target Atreides kin.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Destroying the breeding monopoly affirms that no human life is raw experimental clay, though an ancient Reverend Mother within your memory murmurs that blind chance breeds monsters too.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
            {
                "text": "Keep a classified Atreides prescient reserve above the statutory threshold so imperial wardens can preempt hidden plots.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Palace security captains endorse your sovereign exception briskly, keeping an unmatched Atreides spice-trance watch over House Corrino and Tleilaxu Face Dancers while capping every rival faction.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Jessica fixes you with a devastating, clear-eyed stare, reminding you that Alia claimed the exact same indispensable emergency exemption the month before Baron Harkonnen swallowed her conscience.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Preserving secret foresight above your own law feels prudent against assassins tonight, yet it silently inscribes the Baron's favorite maxim into the foundation of your new republic.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Pinpoint the exact recursive inflection where oracle sight locks humanity into fatalism and codify that red-line.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Skimming the edge of golden vertigo lets you mark the precise horizon where prediction collapses free choice into determinism, locking an unbreakable technical ceiling into constitutional statute.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Jessica protests that deriving supreme law from a private trance no mortal jurist can independently replicate still leaves the Imperium kneeling before one Atreides oracle's word.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Mapping the fatalism boundary grants the charter surgical precision, even as the very act of gazing so far forward stains your hands with the prescient arrogance you outlaw.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a13_e09",
        "title": "Water Rights Beyond Imperial Decree",
        "prose": (
            "\"Constitutions fail when they defend thrones before wells; write water and conscience into bedrock first, and let emperors beg at the door.\" "
            "—from Constitutional Commentary on the Water-Pact by the Princess Irulan. "
            "Cool condensation beads across Sietch Tabr's black catchment cisterns where Stilgar and Duncan Idaho stand witness over Arrakis's irrevocable planetary constitution. "
            "Every liter of desert water and every citizen's unpoliced inner thought are weighed against emergency imperial authority, testing whether ecological commons and cognitive autonomy truly outrank crown decree."
        ),
        "axis": "Cognitive_Rights",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Entrench Fremen water-commons and inviolable mental privacy behind an unamendable constitutional lock above every imperial emergency decree.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar touches water-dampened fingers to his brow while Duncan seals the parchment with an Atreides signet, placing living sietch wells and human conscience forever beyond crown confiscation.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Imperial tax proctors warn bitterly from the tunnel stair that an untouchable desert commons strips Arrakeen of revenue needed to maintain off-world fleets and urban grain reserves.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Carving unamendable rights into Tabr's black stone guards citizens from future tyrants, though you wonder quietly what happens when an unforeseen ecological storm demands powers the charter forbids.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
            {
                "text": "Retain a narrow imperial crisis clause permitting temporary water-rationing and loyalty surveillance whenever galactic war threatens Arrakis.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pragmatic court jurists welcome the crisis valve as essential survival realism, ensuring a constitutional Imperium can still mobilize spice, water, and intelligence if rival houses strike.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Duncan steps forward in cold disgust, noting that every tyrant in recorded history kept emergency clauses permanently open simply by declaring the next threat just beyond the horizon.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Your narrow caveat looks disciplined in clean ink beside the cistern, yet Stilgar's silence weighs heavier than stone—he knows how swiftly temporary palace powers swallow desert custom.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
            {
                "text": "Bar all Ixian atmospheric engines and Tleilaxu engineered crops from Arrakis under strict Butlerian ecological austerity.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Traditionalist desert wardens hail your austere edict, sealing Arrakis's fragile dune-web against synthetic bio-tinkering and foreign climate machines so Shai-Hulud endures on native terms.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Duncan shakes his head grimly, reminding you that he himself walks Tabr's corridors thanks to Tleilaxu cells—and asking where pure biological orthodoxy draws its line against the living.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Banishing off-world machines guards dune purity today, yet you sense the subtle pride of isolation creeping into Tabr's elders as if Arrakis could seal itself from the wider cosmos.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Bind constitutional enforcement to decentralized sietch sandworm censuses conducted by unassisted human riders across the erg.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Tying legal remedies directly to maker-hook riders' seasonal desert counts places enforcement beyond palace tampering and machine spoofing alike, anchoring Arrakis's constitution in living Fremen craft.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Off-world legal envoys balk angrily at tying binding CHOAM spice-contract validity to unmechanized desert patrols whose sandworm counts no Landsraad chamber can verify from orbit.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Entrusting constitutional triggers to bare sandriders honors Tabr's soul, even while quietly binding future Fremen generations to stay desert guardians whether their children wish it or not.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a13_e10",
        "title": "Open Schools of the Scattering",
        "prose": (
            "\"Hoarded wisdom rots into priesthood; scatter the methods across ten thousand stars and no single tyrant can ever starve the human mind again.\" "
            "—from Treatise on Open Craft and Diaspora by Harq al-Ada. "
            "Dust rises across the training courtyard where Duncan Idaho coaches young Fremen beside skeptical Ixian technicians and Guild apprentices. "
            "Before you lie the sealed curricula of Mentat computation, Bene Gesserit prana-bindu, and desert hydrology—tools hoarded for millennia to sustain imperial capture. "
            "Opening them breaks every monopoly at once, yet strips away every traditional gatekeeper."
        ),
        "axis": "Butlerian_Synthesis",
        "alt_axis": "Governance_Centralization",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Publish open Mentat, prana-bindu, and ecological science manuals freely along every Guild route to shatter monopolistic capture.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan grins as young apprentices pack ridulian primers into outward-bound freight chests, seeding cognitive independence across distant rim worlds where neither Qizarate nor Wallach IX holds sway.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "A Guild factor warns curtly that dumping uncurated Mentat and Voice techniques onto frontier worlds will arm pirate barons and fracture the fragile commercial peace.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Opening the great schools detonates ten millennia of aristocratic hoarding cleanly, though you feel a sudden vertigo watching sovereign knowledge sail beyond any steward's power to recall.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
            {
                "text": "Pair open human schools with inspectable Ixian diagnostic tools and equal civic charters for awakened Tleilaxu gholas.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ixian engineers and Duncan clasp forearms beneath the sunlit colonnade, weaving open human discipline, transparent tools, and ghola citizenship into a resilient commonwealth ready for the Scattering.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Fremen traditionalists along the wall mutter darkly that welcoming Ixian hardware and tank-born citizens into open schools dilutes the desert forge that made humanity fierce.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Uniting biological and mechanical craft under open norms dissolves ancient taboos, yet the Tleilaxu envoy's polite bow hints they already plan proprietary upgrades riding atop your open commons.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
            {
                "text": "Confine Mentat and prana-bindu instruction to licensed Butlerian academies while quarantining Ixian hardware behind strict Guild customs.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Guild customs officers and traditional human instructors embrace your tight accreditation border, keeping human mental mastery pure while holding questionable Ixian instrumentation under firm inspection.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Duncan drops his practice blade into the dust with bitter precision, accusing you of trading Alia's priests for a licensed academy cartel that still hoards capability.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Licensed purity keeps wild frontier experimentation contained for now, yet every smuggler's freight manifest across the courtyard reminds you how poorly customs barriers hold against hungry minds.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Demonstrate unguarded somatic toxin-transmutation openly before rival schools so no order can monopolize bodily mastery again.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Moving with crystal clarity rather than theatrical mystery, you break down prana-bindu cellular control step by step until ordinary students grasp how to resist chemical and vocal coercion.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Bene Gesserit observers recoil in horrified outrage across the courtyard, warning that demystifying sacred metabolic discipline strips the Sisterhood of its last quiet lever over violent rulers.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Giving away your body's deadliest defensive art frees ordinary citizens from fear of poisoners, even as Duncan quietly notes that every liberated defensive skill doubles as an assassin's weapon.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a13_e11",
        "title": "Before the Bronze Doors: Law or Metamorphosis",
        "prose": (
            "\"To refuse godhood when your own skin already hums with immortality is the only true revolution left to an Atreides.\" "
            "—from The Stolen Journals, The Rejected Skin. "
            "Dusk cools the splintered bronze doors of Alia's Great Audience Hall to dark embers. "
            "Ghanima stands beside you in plain desert wool while Lady Jessica bears the Bene Gesserit seal, Princess Irulan cradles the final charter plates, and Prince Farad'n awaits your signature. "
            "Beneath your ribs, living sandtrout plates still whisper promises of three thousand five hundred years of absolute control. "
            "Law or metamorphosis—the statute awaits beyond the threshold."
        ),
        "axis": "Deliberative_Consent",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Peel away the living sandtrout mantle before Farad'n and Jessica, entrusting humanity's survival to constitutional law and consent.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silver sandtrout detach cleanly onto the desert stone as Ghanima catches you in fierce, mortal embrace, proving Atreides greatness can end in shared citizenship rather than solitary monstrosity.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Jessica whispers a trembling prayer of awe and terror alike, warning that without an immortal predator to drive humanity outward, comfortable worlds may yet sleepwalk toward extinction.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Standing vulnerable in nine-year-old skin beside Irulan's bronze charter feels simultaneously radiant and terrifying: you have traded omniscient certainty for a fragile gamble on human courage.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
            {
                "text": "Keep the sandtrout armor coiled beneath royal robes, reducing Farad'n's charter to advisory counsel beneath solitary Atreides stewardship.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pearl-sheened cilia lock warmly over your pulse as Farad'n bows to inevitability, accepting a constitutional chronicle that softens your millennial reign without ever binding your hand.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Ghanima steps two paces backward as if from a cooling volcano, mourning aloud that you defeated Alia's Baron only to enthrone a grander, patient tyrant inside your own flesh.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Retaining the living armor guarantees you can shepherd humanity past every visible trap, yet Irulan's dry tear confirms that a guarded flock never learns to fly until its keeper dies.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
            {
                "text": "Seal a strict Butlerian constitutional pact: neither thinking machines nor immortal worm-gods, only mortal human accountability under treaty.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica and Farad'n clasp hands over the cool bronze tablet, binding Atreides, Corrino, and Sisterhood alike to strictly human craft governed by open, revocable constitutional law.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Irulan notes with quiet historian's melancholy that refusing both sandtrout immortality and Ixian navigation machines leaves humanity walking a razor's edge with neither shield nor engine.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Rejecting both machine minds and divine mutants restores noble human scale to the Imperium, while leaving an unspoken test: whether unaugmented mortals can outgrow their ancient feudal instincts.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Convene Harum, Paul, and ancient synthetic-era witnesses to bind human, pre-born, and Ixian powers under one verifiable statute.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Ten thousand ancestral voices quiet into solemn chorus behind your gaze as you dictate verifiable thresholds governing oracles, breeding programs, and Ixian tools alike before Farad'n's seal.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Jessica shudders at the ancient pre-Butlerian echoes rolling through your boyish throat, warning that invoking forgotten machine-age jurisprudence risks awakening hubris better left buried beneath dust.",
                        "next": "b3_a13_e12",
                    },
                    {
                        "text": "Bridging Harum's antiquity with Farad'n's constitutional future crowns your inner parliament in public law, yet you feel the immense gravity of speaking for dead billions before living strangers.",
                        "next": "b3_a13_e12",
                    },
                ],
            },
        ],
    },
]
