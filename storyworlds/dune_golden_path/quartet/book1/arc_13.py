"""Book I (Dune) · Arc 13: The Butlerian Charter & Moral Architecture.

11 bespoke SweepWeave 0.1.9 encounters (b1_a13_e01 .. b1_a13_e11) convening
an emergency constitutional caucus on the eve of Arrakeen's surrender (10,193 AG).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b1_a13_e01",
        "title": "The Compute Threshold of the Guild",
        "prose": (
            "\"Every monopoly disguises its threshold of peril as a guild mystery, demanding trust where law demands a scale.\" "
            "—from Minutes of the Emergency Butlerian Commission, 10,193 AG. "
            "Dust from the breached Shield Wall still drifts through the basalt caucus hall above Arrakeen as Emperor Shaddam's shields flicker out below. "
            "Trembling Spacing Guild emissaries clutch spice-stained navigation ledgers beside Princess Irulan while Gurney Halleck's men seal the limestone doors. "
            "Before you sign the surrender terms, you must decide what legal ceiling governs frontier predictive compute, CHOAM spice-calculus, and foldspace foresight."
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Impose strict frontier licensing thresholds and catastrophic-harm liability bonds on any predictive engine exceeding planetary scale.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Princess Irulan records the quantitative threshold in crisp Corrino script while Guild factors pale, recognizing that unchecked spice-calculus now faces legally enforceable safety ceilings and bonded restitution.",
                        "next": "b1_a13_e04",
                    },
                    {
                        "text": "The senior Guild envoy objects sharply that licensing planetary foresight invites Landsraad sabotage, warning that slow imperial courts cannot certify foldspace curves before orbital trade starves.",
                        "next": "b1_a13_e05",
                    },
                    {
                        "text": "Even as Irulan praises your constitutional threshold, you notice Guild clerks quietly smiling—knowing high compliance bonds crush small Ixian rivals and cement the richest cartels in power.",
                        "next": "b1_a13_e06",
                    },
                ],
            },
            {
                "text": "Reject centralized licensing boards and break the Guild's spice-compute monopoly into open star-tables shared among all factions.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ixian delegates exhale in stunned relief as Stilgar nods curtly, welcoming a charter that dissolves CHOAM's secretive compute choke-point into transparent charts no single cartel can hoard.",
                        "next": "b1_a13_e05",
                    },
                    {
                        "text": "Lady Jessica and the Guild spokesmen unite in grim alarm, insisting that scattering high-order predictive methods to every reckless minor house guarantees an irreversible orbital catastrophe.",
                        "next": "b1_a13_e06",
                    },
                    {
                        "text": "Opening the star-tables earns enthusiastic applause from junior houses, yet Irulan's silent marginal note warns that open algorithms without spice access merely shift monopoly power down to the dunes.",
                        "next": "b1_a13_e04",
                    },
                ],
            },
            {
                "text": "Place all frontier predictive thresholds under unilateral Atreides crown charter, locking catastrophic foresight inside ducal vaults.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fedaykin captains hammer crysknife hilts against basalt tables while shocked Guild ambassadors bow low, accepting that House Atreides alone will weigh the threshold of stellar risk.",
                        "next": "b1_a13_e06",
                    },
                    {
                        "text": "Princess Irulan challenges your crown charter to your face, reminding the hall that replacing Corrino-Guild collusion with a solitary Atreides monopoly merely changes the tyrant's crest.",
                        "next": "b1_a13_e04",
                    },
                    {
                        "text": "Centralizing every predictive seal beneath your signet quiets the room instantly, yet Chani's narrowed gaze marks how effortlessly a conqueror learns the vocabulary of protective emergency rule.",
                        "next": "b1_a13_e05",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-index the Guild envoy's spice-gas consumption ledgers to prove their hidden navigation clusters already breach catastrophic thresholds.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Your razor Mentat audit exposes concealed amber-gas reserves powering unauthorized planetary simulations, stripping the Guild of plausible deniability and forcing immediate consent to binding frontier liability rules.",
                        "next": "b1_a13_e04",
                    },
                    {
                        "text": "Cornered by your arithmetic, the Guild spokesperson hisses that exposing raw spice-compute tolerances on the caucus floor risks panic across ten thousand worlds dependent on Heighliner transit.",
                        "next": "b1_a13_e05",
                    },
                    {
                        "text": "Your surgical proof dazzles Irulan and silences the cartels, though a cold Mentat postscript whispers inside your own skull: by every threshold you drafted, your mind breaches the law.",
                        "next": "b1_a13_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a13_e02",
        "title": "Banning the Missionaria's Subliminal Tongue",
        "prose": (
            "\"To bend a stranger's spine with pitched vowels is only polite slavery wearing velvet sleeves.\" "
            "—from Private Notebooks of the Princess Irulan. "
            "In the lamplit alcove beside the hall's water-basin, Lady Jessica stands poised between Chani's fierce desert stare and captured Missionaria Protectiva prayer scrolls. "
            "For centuries the Bene Gesserit planted engineered messiah myths across vulnerable worlds and wielded the Voice to command unguarded nerves. "
            "Now the caucus demands to know whether subliminal cognitive coercion belongs among unacceptable-risk crimes—or remains an indispensable scalpel of statecraft."
        ),
        "axis": "Cognitive_Rights",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Enact an absolute unacceptable-risk ban outlawing Bene Gesserit Voice coercion and Missionaria myth-seeding over every civilian population.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani grips your wrist with fierce desert gratitude as Naib delegates strike stone in approval, outlawing engineered prophecy and involuntary vocal compulsion as crimes against human conscience.",
                        "next": "b1_a13_e05",
                    },
                    {
                        "text": "Lady Jessica's jaw hardens in cold Bene Gesserit displeasure; she warns that stripping away bloodless vocal restraint leaves future rulers only knives and fire to halt frantic mobs.",
                        "next": "b1_a13_e06",
                    },
                    {
                        "text": "Your sweeping prohibition wins thunderous moral cheers across the caucus, yet you hear young Fedaykin outside still chanting Lisan al-Gaib—proof that banned code keeps running inside living believers.",
                        "next": "b1_a13_e07",
                    },
                ],
            },
            {
                "text": "Preserve the Voice and Missionaria statecraft as licensed consequentialist instruments to pacify volatile worlds with minimal bloodshed.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica inclines her head in measured approval while Corrino diplomats breathe easier, endorsing subtle psychological architecture over brute Sardaukar occupation across newly conquered star systems.",
                        "next": "b1_a13_e06",
                    },
                    {
                        "text": "Chani recoils as though you drew a Harkonnen lash, accusing you of keeping the Sisterhood's chains oiled so Atreides governors can harvest Fremen devotion like cheap water.",
                        "next": "b1_a13_e07",
                    },
                    {
                        "text": "The consequentialist argument carries the pragmatic diplomats, yet Jessica's watchful half-smile betrays her relief: any empire relying on subliminal myths remains quietly dependent on Wallach IX.",
                        "next": "b1_a13_e05",
                    },
                ],
            },
            {
                "text": "Permit cultural stewardship only under mandatory public provenance labels audited by joint Fremen and Landsraad consent panels.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan and Stilgar both lean forward as you draft strict disclosure rules, stripping covert mystique from Missionaria texts so every citizen sees whose hand penned the prophecy.",
                        "next": "b1_a13_e07",
                    },
                    {
                        "text": "Jessica scoffs that a labeled myth loses its survival shelter the instant an envoy needs sanctuary, while Chani argues transparent poison still blinds anyone thirsty enough to drink.",
                        "next": "b1_a13_e05",
                    },
                    {
                        "text": "Mandatory disclosure satisfies jurists seeking middle ground, though an ironic hush settles when Alia notes that true fanatics adore footnotes proving their messiah was foretold by secret scholars.",
                        "next": "b1_a13_e06",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch a brief, openly declared harmonic across the chamber so every delegate feels how covert compulsion hijacks choice.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "A single calibrated syllable makes hardened Naibs and noble envoys lift their hands involuntarily—then recoil in visceral comprehension, ratifying your unacceptable-risk ban on subliminal coercion without a single dissent.",
                        "next": "b1_a13_e05",
                    },
                    {
                        "text": "Lady Jessica steps between you and the trembling delegates, furiously charging that demonstrating sacred Sisterhood neuro-phonetics before off-world rivals shatters ten millennia of defensive discipline.",
                        "next": "b1_a13_e06",
                    },
                    {
                        "text": "Your pedagogical demonstration secures the deontological clause decisively, yet Chani whispers afterward that even using the Voice to prove its evil left fear lingering inside every chest.",
                        "next": "b1_a13_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a13_e03",
        "title": "The Open-Sietch Anti-Monopoly Manifesto",
        "prose": (
            "\"Whoever walls off the desert's grammar under royal seal prepares the next century's famine.\" "
            "—from Commentaries of Harq al-Ada. "
            "Spread across a battered copper map-table lie Liet-Kynes's secret ecological equations, stolen Harkonnen CHOAM tariff rolls, and raw Mentat training primers salvaged by Duncan Idaho's surviving pupils. "
            "Chani traces the southern windtrap networks with one dust-calloused thumb while Stilgar watches nervous Landsraad scribes. "
            "Should Arrakis publish its cognitive and ecological weights openly to break imperial capture—or lock dangerous knowledge behind licensed Atreides safety gates?"
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Publish Kynes's ecological models, Mentat logic primers, and star-charts into an unpatentable open-sietch public commons immediately.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's eyes shine with fierce pride as sietch scribes copy Kynes's catchment formulas onto filmbook sheets, ensuring no future CHOAM directorate can monopolize Arrakis's hydrological science.",
                        "next": "b1_a13_e06",
                    },
                    {
                        "text": "Guild and Corrino jurists protest vehemently that releasing open ecological triggers and raw Mentat curricula lets rogue smugglers disrupt spice blooms and destabilize fragile planetary markets.",
                        "next": "b1_a13_e07",
                    },
                    {
                        "text": "Your open-weights manifesto thrills free sietches across the basin, yet Stilgar mutters privately that off-world houses with deeper vaults will still harvest open Fremen wisdom faster than nomads.",
                        "next": "b1_a13_e04",
                    },
                ],
            },
            {
                "text": "Restrict Kynes's planetary models and Mentat curricula inside licensed Atreides-CHOAM safety registries against reckless weaponization.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "CHOAM auditors and royal Mentats endorse the tiered safety registry immediately, praising your discipline in guarding dual-use ecological triggers from amateur hands and hostile off-world raids.",
                        "next": "b1_a13_e07",
                    },
                    {
                        "text": "Chani sweeps a stack of sealed license writs off the copper table, demanding to know why Fremen children must beg Atreides clerks to study their own father's desert science.",
                        "next": "b1_a13_e04",
                    },
                    {
                        "text": "Tightening access stops clumsy tampering today, yet Stilgar's bitter silence warns that safety registries written by victorious dynasties inevitably turn into tollbooths defending incumbent privilege.",
                        "next": "b1_a13_e06",
                    },
                ],
            },
            {
                "text": "Entrust open ecological and Mentat archives to a federated guild of sietch water-masters and free city scholars.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar clasps Chani's forearm as village scholars and desert water-masters claim joint stewardship, building decentralized peer-review that answers neither to imperial thrones nor spice cartels.",
                        "next": "b1_a13_e04",
                    },
                    {
                        "text": "Imperial administrators warn that a patchwork of rival sietch councils will fracture ecological coordination, delaying urgent dew-collector repairs while regional factions argue over water credits.",
                        "next": "b1_a13_e06",
                    },
                    {
                        "text": "Shared civic custody looks balanced on parchment, though Duncan's old sword-heirs whisper that federated guilds quickly breed local priesthoods just as jealous of outsiders as any Great House.",
                        "next": "b1_a13_e07",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Lay open windtrap telemetry and worm-sign logs aloud, proving distributed desert stewardship outperforms imperial bottlenecks.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Reading live drum-sand shifts and moisture-seal tallies from twenty sietches without a single CHOAM clerk, you convince even skeptical Landsraad observers that open local telemetry outperforms centralized bureaucracy.",
                        "next": "b1_a13_e06",
                    },
                    {
                        "text": "A Guild envoy counters sharply that desert telemetry works only among tribes bound by blood-oaths, whereas interstellar trade still demands centralized compliance standards enforced from orbit.",
                        "next": "b1_a13_e07",
                    },
                    {
                        "text": "Your sandrider mastery wins the anti-monopoly plank hands down, yet Chani catches a quiet irony: every delegate followed your open proof only because Muad'Dib himself stood at the lectern.",
                        "next": "b1_a13_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a13_e04",
        "title": "Inspectors at Wallach IX and Ix",
        "prose": (
            "\"Treaties written without unannounced footsteps in the laboratory are merely lullabies for smugglers.\" "
            "—from The Stolen Journals, Dar-es-Balat Fragment. "
            "Princess Irulan spreads an ivory star-map linking Wallach IX, subterranean Ix, and the cloaked vats of Tleilax beside trembling emissaries of the technological houses. "
            "Without shared verification, every secret breeding index, forbidden computational loom, and axolotl laboratory breeds an existential arms race behind polite Great Convention smiles. "
            "How shall your Charter verify compliance across the Imperium's most secretive cognitive factories?"
        ),
        "axis": "Deliberative_Consent",
        "alt_axis": "Butlerian_Synthesis",
        "power": "Power_Weirding",
        "npc": "char_irulan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Create an independent mutual-inspection bureau empowered to audit Wallach IX breeding vaults, Ixian workshops, and Tleilaxu vats unannounced.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan drafts the reciprocal inspection articles with steady precision, binding Wallach IX, Ix, Bandalong, and Arrakeen alike to neutral auditors backed by joint Landsraad sanctions.",
                        "next": "b1_a13_e08",
                    },
                    {
                        "text": "Both the Ixian factor and Sisterhood observers bristle fiercely, insisting that foreign inspectors poking through deep workshops will steal lawful industrial secrets and sacred genetic archives.",
                        "next": "b1_a13_e09",
                    },
                    {
                        "text": "The mutual inspection treaty earns broad diplomatic praise, yet the Guild envoy quietly notes that whoever appoints the chief inspectors eventually inherits a shadow empire over every laboratory.",
                        "next": "b1_a13_e10",
                    },
                ],
            },
            {
                "text": "Exempt House Atreides and Fremen sietches from inspection while imposing unilateral imperial audits on Ix, Tleilax, and Wallach IX.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hardline Fedaykin commanders applaud your sovereign firmness while stunned Ixian and Bene Gesserit delegates bow before sheer military asymmetry, signing lopsided compliance pledges under silent duress.",
                        "next": "b1_a13_e09",
                    },
                    {
                        "text": "Princess Irulan lays down her stylus in stark warning, declaring that asymmetric treaties never breed peace—they merely teach every inspected house to dig deeper subterranean chambers.",
                        "next": "b1_a13_e10",
                    },
                    {
                        "text": "Shielding Arrakeen from outside eyes protects Fremen sanctuaries tonight, yet you already glimpse Tleilaxu couriers exchanging hidden finger-signs that guarantee clandestine work shifts into unmapped space.",
                        "next": "b1_a13_e08",
                    },
                ],
            },
            {
                "text": "Replace invasive imperial raids with verifiable cryptographic compliance proofs audited by rotating technical peers across rival worlds.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ixian engineers brighten immediately while Princess Irulan studies the mathematical sealing protocols, embracing zero-disclosure verification that certifies Butlerian safety ceilings without exposing sovereign workshop designs.",
                        "next": "b1_a13_e10",
                    },
                    {
                        "text": "Stilgar slams his fist against the map-table, snapping that desert law trusts scarred eyes and truth-oaths rather than clever Ixian ciphers designed to hide treachery behind numbers.",
                        "next": "b1_a13_e08",
                    },
                    {
                        "text": "Peer-verified seals bridge deep suspicion between Ix and Wallach IX, yet a cold irony lingers: certifying compliance through automated mathematical proofs already bends the ancient Butlerian boundary.",
                        "next": "b1_a13_e09",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Snatch a concealed Ixian sensor-needle from the air mid-flight, proving mutual verification requires swift physical enforcement.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Your prana-bindu blur plucks the humming micro-probe inches from Irulan's throat; dead silence falls over the embarrassed Ixian envoy, sealing unanimous backing for intrusive physical inspection teams.",
                        "next": "b1_a13_e08",
                    },
                    {
                        "text": "The Ixian ambassador protests furiously that the probe was a defensive Guild-gas detector, accusing you of theatrical intimidation to force harsh anti-technology patrols into sovereign workshops.",
                        "next": "b1_a13_e09",
                    },
                    {
                        "text": "Crushing the needle between two fingers proves no parchment stops concealed hardware, yet Irulan notices your superhuman speed unsettled the Landsraad delegates almost as much as Ix's gadget.",
                        "next": "b1_a13_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a13_e05",
        "title": "The Liability of the Prophet",
        "prose": (
            "\"When an oracle declares a massacre inevitable, ask first whether he foresaw the fire or struck the flint.\" "
            "—from Critical Essays on Muad'Dib by Harq al-Ada. "
            "Small, solemn, and impossibly ancient behind her spice-blue gaze, four-year-old St. Alia sits cross-legged beside Lady Jessica while battle telemetry scrolls across the stone gallery. "
            "Your own prescient forecasts guided Fremen legions to Arrakeen's breach—and already show fanatic banners burning across distant worlds. "
            "Must a prophet bear strict legal liability and hostile red-team scrutiny whenever foresight ignites mass violence?"
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Cognitive_Rights",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Subject even the Kwisatz Haderach to strict personal tort liability whenever prescient directives unleash foreseeable civilian violence.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani and Irulan witness your extraordinary concession in hushed awe as scribes bind imperial foresight to actionable damages, refusing to let prophecy excuse slaughter as destiny.",
                        "next": "b1_a13_e09",
                    },
                    {
                        "text": "Alia's child voice echoes with chilling ancestral mockery, warning that dragging an emperor into liability tribunals during active rebellion invites rival houses to weaponize litigation against survival.",
                        "next": "b1_a13_e10",
                    },
                    {
                        "text": "Accepting legal culpability strips away the aura of divine infallibility, yet Jessica quietly wonders what court on earth could ever collect damages from a ruler commanding ten million Fedaykin.",
                        "next": "b1_a13_e11",
                    },
                ],
            },
            {
                "text": "Grant oracular statecraft sovereign immunity from civil courts so a prophet can avert extinction without legal paralysis.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia nods with eerie adult certainty while Jessica folds her hands calmly, agreeing that existential stewardship cannot submit its hardest tragedies to blind magistrates who see only today.",
                        "next": "b1_a13_e10",
                    },
                    {
                        "text": "Landsraad envoys and Fremen elders erupt in rare joint outrage, warning that sovereign oracular immunity hands a blank murder warrant to every fanatic speaking in Muad'Dib's name.",
                        "next": "b1_a13_e11",
                    },
                    {
                        "text": "Securing prophetic immunity shields your strategic hand tonight, yet inside the quiet behind your eyes you hear the coming Jihad applauding a throne no human statute may ever indict.",
                        "next": "b1_a13_e09",
                    },
                ],
            },
            {
                "text": "Mandate an adversarial red-team tribunal of Mentats and rival delegates to stress-test every predictive campaign before deployment.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gurney's veteran officers and Corrino jurists welcome the red-team mandate enthusiastically, institutionalizing paid dissenters sworn to break every intoxicating vision before fleets ever lift orbit.",
                        "next": "b1_a13_e11",
                    },
                    {
                        "text": "Alia frowns with sudden ancient sharpness, protesting that adversarial tribunals leak vital operational vulnerabilities to enemy spies while mistaking slow Mentat cynicism for genuine prescient breadth.",
                        "next": "b1_a13_e09",
                    },
                    {
                        "text": "Building institutional opposition inside your own palace slows the drums of holy war, though Jessica observes dryly that red-teams appointed by emperors soon learn which doubts earn promotion.",
                        "next": "b1_a13_e10",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Submit your own golden timeline to hostile Mentat cross-examination, exposing self-fulfilling jihad loops hidden inside prophecy.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Dictating three branching disaster trajectories aloud for hostile cross-examination, you prove how locking onto one vision creates the bloodshed it predicts—forging unprecedented consensus for mandatory oracle red-teaming.",
                        "next": "b1_a13_e09",
                    },
                    {
                        "text": "Alia grips Jessica's sleeve in sudden terror as the room absorbs your confession; she whispers that exposing an oracle's blindness destroys the mythic shield keeping House Atreides alive.",
                        "next": "b1_a13_e10",
                    },
                    {
                        "text": "Your radical epistemic humility stuns every faction into respect, yet even as you lay bare the self-fulfilling loop, you sense a deeper track tightening because you chose to speak.",
                        "next": "b1_a13_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a13_e06",
        "title": "The Butlerian Taboo Under Cross-Examination",
        "prose": (
            "\"Thou shalt not make a machine in the likeness of a human mind—yet who forbade making human minds in the likeness of machines?\" "
            "—from Deliberations of the Arrakeen Butlerian Commission. "
            "On a dark slate plinth rests an illicit Ixian analytical core beside a battered Orange Catholic Bible. "
            "Guild and Ixian speakers argue that ten thousand years of blanket prohibition froze humanity inside feudal spice-serfdom, forcing Mentats and Navigators into stunted living calculators. "
            "Naib Stilgar's hand hovers over his crysknife as you cross-examine the foundational taboo of civilization."
        ),
        "axis": "Butlerian_Synthesis",
        "alt_axis": "Cognitive_Rights",
        "power": "Power_OtherMemory",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Amend the Butlerian prohibition to permit narrow, auditable computational tools bound by transparent logic and mandatory human overrides.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ixian artificers bow deeply while pragmatic Landsraad scholars nod, welcoming audited non-sentient instruments that liberate ordinary citizens from spice-addicted cartels without resurrecting autonomous machine masters.",
                        "next": "b1_a13_e10",
                    },
                    {
                        "text": "Stilgar draws two inches of milky crystal from its sheath in icy disgust, swearing that every machine tyrant in history began as a polite servant promising convenience.",
                        "next": "b1_a13_e11",
                    },
                    {
                        "text": "Careful legal boundaries between narrow tools and human-like minds reassure reformers, yet the Ixian delegate's quiet gleam reveals how eagerly engineers will test every millimeter of that border.",
                        "next": "b1_a13_e08",
                    },
                ],
            },
            {
                "text": "Reaffirm the absolute Butlerian ban unconditionally, smashing every quasi-sentient Ixian apparatus to defend biological human dignity.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar strikes his chest in solemn vindication as Fremen elders chant the ancient commandment, preserving human struggle, intuition, and moral courage against the seduction of mechanical proxies.",
                        "next": "b1_a13_e11",
                    },
                    {
                        "text": "The Ixian and Tleilaxu emissaries counter sharply that rigid biological purity merely keeps humanity chained to Arrakis's melange monopoly and breeds mutated guild castes in the dark.",
                        "next": "b1_a13_e08",
                    },
                    {
                        "text": "Shattering the slate-plinth core satisfies desert orthodoxy completely, yet Irulan whispers that outlawing every mechanical calculator leaves humanity helplessly dependent on superhuman dynasties like House Atreides.",
                        "next": "b1_a13_e10",
                    },
                ],
            },
            {
                "text": "Guarantee constitutional dignity for future synthetic or ghola minds while banning every faction from designing obedient servant intelligences.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A stunned silence yields to earnest philosophical debate as delegates grasp your deeper insight: the Butlerian sin was never silicon or flesh, but manufacturing enslaved minds for dominion.",
                        "next": "b1_a13_e08",
                    },
                    {
                        "text": "Tleilaxu factors recoil from a clause outlawing conditioned gholas while Fremen priests thunder that granting legal personhood to constructed minds blasphemes the soul of the Orange Catholic text.",
                        "next": "b1_a13_e10",
                    },
                    {
                        "text": "Protecting synthetic and ghola personhood anticipates perils centuries away, yet Stilgar remarks grimly that an empire still struggling to free living serfs risks losing itself in futuristic riddles.",
                        "next": "b1_a13_e11",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Channel ancestral witnesses from the Butlerian centuries to show how human laziness—not silicon alone—birthed machine tyranny.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Speaking with the cadence of forgotten pre-Guild refugees, you recount how willing abdication turned tools into wardens—anchoring the caucus in strict human moral accountability above mechanical ease.",
                        "next": "b1_a13_e10",
                    },
                    {
                        "text": "The Ixian spokesperson challenges your ancestral memory directly across the slate plinth, insisting that ten-thousand-year-old trauma must not condemn modern starfarers to feudal spice-poverty forever.",
                        "next": "b1_a13_e11",
                    },
                    {
                        "text": "Your living testimony silences technocratic bravado across the hall, yet Jessica watches your pale temples uneasily—fearing how loudly ancient voices now speak through her living son.",
                        "next": "b1_a13_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a13_e07",
        "title": "Voices of the Unborn Generations",
        "prose": (
            "\"Every tyrant claims to act for the unborn because the unborn can neither vote nor interrupt.\" "
            "—from The Stolen Journals, Early Arrakeen Codex. "
            "Naib Stilgar stands shoulder-to-shoulder with Princess Irulan beside an empty wooden chair left deliberately at the center of the caucus floor. "
            "Any charter governing spice ecology, prescient authority, and human-machine boundaries will shape ten thousand years of lives not yet conceived. "
            "Must those distant heirs rely on a rotating Landsraad-Fremen Moral Parliament—or on the swift custodian decree of House Atreides?"
        ),
        "axis": "Deliberative_Consent",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Establish a rotating Landsraad-Fremen Moral Parliament with citizen juries and a sworn ombudsman holding veto power for unborn generations.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar places his scarred hand on the empty wooden chair while Irulan codifies sortition rules, binding desert sietches and minor houses into a living intergenerational constitutional assembly.",
                        "next": "b1_a13_e11",
                    },
                    {
                        "text": "Imperial strategists and Bene Gesserit observers object sharply, warning that rotating lay juries will deadlock during existential crises while cynical noble blocs buy votes behind closed doors.",
                        "next": "b1_a13_e08",
                    },
                    {
                        "text": "Giving the unborn a formal constitutional advocate moves the gallery deeply, yet Irulan wonders privately how an ombudsman chosen by today's factions can avoid mistaking present bias for posterity.",
                        "next": "b1_a13_e09",
                    },
                ],
            },
            {
                "text": "Vest constitutional custody inside a streamlined Atreides executive council capable of decisive decrees without parliamentary delay.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Battle-weary Fedaykin commanders and CHOAM pragmatists breathe easier as you assert clear executive authority, promising swift, coherent stewardship rather than endless Landsraad floor quarrels.",
                        "next": "b1_a13_e08",
                    },
                    {
                        "text": "Stilgar's eyes darken with sudden grief and Irulan closes her ledger coldly, warning that a crown answering only to its own conscience soon forgets why the desert fought.",
                        "next": "b1_a13_e09",
                    },
                    {
                        "text": "Concentrating decree power streamlines every crisis protocol tonight, yet looking at the empty chair reminds you how quietly paternal custodianship hardens into hereditary imprisonment.",
                        "next": "b1_a13_e11",
                    },
                ],
            },
            {
                "text": "Devolve veto power over terraforming and high-risk cognition to local planetary charters and sovereign sietch assemblies.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sietch elders and provincial Landsraad envoys erupt in quiet relief, celebrating subsidiarity rules that let communities living beneath changed skies reject reckless off-world experiments directly.",
                        "next": "b1_a13_e09",
                    },
                    {
                        "text": "Guild representatives warn that ten thousand local vetoes will paralyze interstellar infrastructure, leaving cross-world ecological and compute hazards unregulated whenever a single rogue planet defects.",
                        "next": "b1_a13_e11",
                    },
                    {
                        "text": "Local consent protects fragile worlds from distant imperial whims, though Stilgar notes shrewdly that small sietches without shared interstellar defense remain vulnerable to richer predators.",
                        "next": "b1_a13_e08",
                    },
                ],
            },
            {
                "text": "[VOICE] Silence Corrino sneers and Fedaykin war-cries alike, binding the chamber to an unbreakable procedural oath protecting minority dissent.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Your resonant command cuts cleanly through partisan uproar without coercing any single vote, compelling bitter enemies to swear that human dissenters—never machines or crowns—retain permanent floor rights.",
                        "next": "b1_a13_e11",
                    },
                    {
                        "text": "Hot-blooded Fedaykin naibs grumble afterward that shielding beaten Corrino voices inside the new parliament insults every Fremen who bled beneath Harkonnen artillery across the Shield Wall.",
                        "next": "b1_a13_e08",
                    },
                    {
                        "text": "Every delegate swears the procedural compact in hushed reverence, yet Irulan catches the delicious paradox in her diary: democratic deliberation in Arrakeen began at the pitch of an Atreides Voice.",
                        "next": "b1_a13_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a13_e08",
        "title": "Kill-Switches on the Pre-Spice Mass",
        "prose": (
            "\"He who holds the kill-switch of a civilization holds a knife against every sleeper's throat—even when his hands never shake.\" "
            "—from Commentaries of the Butlerian Commission. "
            "Captured Harkonnen CHOAM factors kneel in iron cuffs beside Guild Steersmen while schematic slates display the Water of Death—your chain-reaction lever capable of extinguishing Arrakis's melange forever. "
            "With one planetary-scale predictive lever, a ruler can freeze ten thousand worlds overnight. "
            "How shall the Charter govern emergency shutdown mandates, capability ceilings, and existential fail-safes?"
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Weirding",
        "npc": "char_harkonnen",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Mandate multi-key emergency kill-switches and audited capability ceilings over every planetary predictive lever and spice-destruction trigger.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Trembling Guild envoys and disciplined Landsraad lawyers endorse the split-key shutdown treaty immediately, separating existential emergency brakes so neither emperor nor rogue cartel can trigger apocalypse alone.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "A captured Harkonnen lieutenant laughs bitterly from his chains, jeering that multi-key safety locks merely guarantee every committee stalls in debate while decisive enemies seize the trigger.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Institutionalizing audited kill-switches calms orbital panic tonight, yet Jessica's cool glance reminds you that codifying emergency shutdown levers quietly legitimizes keeping apocalyptic weapons armed in permanent readiness.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
            {
                "text": "Keep the Water of Death dead-man switch under solitary Atreides command as an absolute deterrent against Guild and Harkonnen betrayal.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Guild Steersmen sag visibly inside their spice-stained robes as your iron deterrent locks orbit shut, buying Arrakis total security from Great House bombardment through naked existential leverage.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Chani and Irulan protest in rare unison that holding an entire biosphere hostage turns Arrakis's liberator into the supreme blackmailer of the Known Universe.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "The Harkonnen prisoner's mocking grin lingers longest in your memory: by adopting the logic of absolute destruction, you just validated Giedi Prime's oldest axiom of power.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
            {
                "text": "Outlaw apocalyptic kill-switches altogether, replacing existential brinkmanship with decentralized ecological reserves and redundant spice sanctuaries.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar bows deeply as Fremen water-masters pledge to dismantle the Water of Death primers, betting Arrakis's survival on living ecological resilience rather than mutual suicide machinery.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Guild tacticians and Gurney's veteran captains warn starkly that disarming your sole planetary lever invites Shaddam's surviving fleets to burn Arrakeen from high orbit before dawn.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Banning planetary kill-switches elevates your Charter onto luminous moral ground, yet every navigator in the chamber still knows the chemical formula remains alive inside human memory.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Disarm a sabotaged Harkonnen water-poison detonator in half a heartbeat, proving crisis shutoffs require disciplined human custodians.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Moving faster than eye-blink, you wrench the hidden cyanide capsule from the shackled factor's boot before the primer fires—proving living human reflexes beat automated fail-safes under sabotage.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Ixian delegates argue fiercely afterward that betting planetary survival on rare Weirding prodigies guarantees catastrophe whenever an ordinary mortal governor inherits the midnight watch.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Neutralizing the Harkonnen trap saves the caucus floor in dramatic silence, yet the Guild envoy notes dryly that a fail-safe dependent on one superhuman guardian is hardly constitutional law.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a13_e09",
        "title": "The Right to an Unpredicted Life",
        "prose": (
            "\"To score a citizen's soul before he errs is to build a prison out of arithmetic.\" "
            "—from Private Chronicles of the Princess Irulan. "
            "Crates seized from Baron Harkonnen's Arrakeen intelligence vault spill open across the limestone floor: loyalty-score dossiers, Bene Gesserit pedigree indexes, and Guild behavioral projections mapping every water-seller's probable rebellion. "
            "Chani lifts a black ribbon marking Sietch Tabr's children as future insurgents. "
            "Before the final Charter vote, you must decide whether human minds possess an inviolable right to remain unscored and unpredicted."
        ),
        "axis": "Cognitive_Rights",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_harkonnen",
        "ally": "char_chani",
        "options": [
            {
                "text": "Codify an inviolable right to cognitive privacy, burning Harkonnen behavioral scoring ledgers and banning predictive citizen profiling.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani drops the Harkonnen dossier into a copper brazier as cheers sweep the Fremen benches, enshrining cognitive sanctuary and outlawing state behavioral scoring across every world.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Captured Harkonnen Mentat clerks and royal security chiefs warn grimly that burning predictive dossiers blinds your new police to poisoners and saboteurs already hidden inside Arrakeen.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Ash from the behavioral registries swirls sweetly across the basalt floor, yet Lady Jessica's silent blink reminds you that Bene Gesserit breeding books still survive intact off-world.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
            {
                "text": "Repurpose Harkonnen behavioral dossiers and Sisterhood loyalty scores into an Atreides early-warning registry against counter-revolution.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Security officers seal the intelligence crates swiftly while former Corrino bureaucrats offer obsequious assistance, trading citizen privacy for an airtight predictive dragnet against royal assassins.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Chani steps back from the table in cold heartbreak, asking what difference remains between Baron Harkonnen's black ledgers and an Atreides emperor who scores his neighbors' hearts.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Keeping the behavioral indexes neutralizes three immediate Sardaukar sleeper cells, yet the captive Harkonnen archivist smiles knowingly—watching his dead Baron's favorite instrument survive inside your palace.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
            {
                "text": "Commission open-source Ixian and Fremen no-field shields protecting ordinary households from oracular sight and Truthsayer intrusion.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ixian theorists and desert artisans clasp hands in unexpected alliance, funding public privacy-shield prototypes that guard ordinary citizens' thoughts through physics rather than promises alone.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Both Guild Steersmen and Reverend Mother observers protest sharply that mass-producing prescient blind spots will shelter smugglers, assassins, and forbidden thinking machines from every lawful audit.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Engineering technical shields for cognitive privacy inspires reformers across the caucus, though Alia murmurs softly that a world invisible to prophets will also drift unseen toward hidden reefs.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Voluntarily veil private sietch hearths from your own oracle, enshrining an unmapped sanctuary no seer may legally inspect.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Drawing an intentional disciplined boundary inside your spice-trance, you swear off peering into domestic hearths—electrifying Chani and sealing the Right to an Unpredicted Life into constitutional bedrock.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Lady Jessica whispers in urgent Bene Gesserit alarm that voluntary oracular blindness leaves your own infant bloodline exposed to silent conspiracies already ripening beyond Arrakis's atmosphere.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Your self-imposed sanctuary moves the entire hall to silence, yet in the dark corner of your mind you know choosing not to look still differs subtly from truly not being able to see.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a13_e10",
        "title": "Open Weights of the Desert",
        "prose": (
            "\"Lock the water-discipline inside a single dynasty and within three generations the desert remembers only slaves.\" "
            "—from Oral Histories of Sietch Tabr, collected by Harq al-Ada. "
            "Chani spreads weathered stillsuit patterns, maker-hook schematics, and Duncan Idaho's old Mentat combat drills beside St. Alia's watchful blue stare. "
            "Every empire survives by hoarding the cognitive and ecological weights that let ordinary people govern themselves. "
            "As the Arrakeen Charter nears ratification, how openly will you decentralize desert logic, water engineering, and planetary navigation?"
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Butlerian_Synthesis",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Release water-discipline blueprints, Mentat reasoning syllabi, and desert navigation charts as unpatentable open weights taught in every village.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani beams as town teachers and sietch elders gather the open filmbooks together, inoculating Arrakis permanently against any future dynasty trying to re-enslave the desert through ignorance.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Alia warns in an unsettlingly crisp voice that scattering Mentat logic and survival craft indiscriminately empowers splinter cults who will soon turn Arrakis's own lessons against House Atreides.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Open weights shatter guild elitism overnight, yet Gurney's veteran trainers observe dryly that free manuals still require stern desert teachers lest clever students mistake theory for water-discipline.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
            {
                "text": "Pair open Fremen ecological knowledge with audited Ixian moisture-computing tools so Arrakis achieves self-rule without Guild dependency.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Young Fremen engineers and chastened Ixian technicians sketch joint windtrap calculators together, blending open desert craft with inspectable micro-instruments freed from corporate black boxes.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Old-guard Naibs recoil from welding Ixian alloys into sacred sietch cisterns, warning that foreign components invite subtle mechanical dependency inside the beating heart of the erg.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "The hybrid open-tool accord promises astonishing ecological autonomy, yet Alia tilts her small head curiously—wondering how long audited tools stay obedient once every village improves their designs.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
            {
                "text": "Keep desert navigation and Mentat craft strictly closed inside pure biological human guilds, rejecting both open release and Ixian silicon.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Traditionalist Mentats and austere Fremen elders nod in quiet relief, safeguarding hard-won human mastery inside sworn brotherhoods untouched by commercial copying or Ixian machinery.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Chani counters fiercely that closed brotherhoods always decay into jealous castes, leaving ordinary Arrakeen laborers no freer under Atreides guilds than they were under Harkonnen overseers.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Preserving pure biological exclusivity honors ancient Butlerian discipline, yet Alia's bright stare notes how conveniently closed human guilds keep imperial leverage pooled inside familiar hands.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Teach the maker-hook harmonics and deep-erg star bearings openly, dismantling elite monopolies over Arrakis's living infrastructure forever.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Demonstrating thumper cadence and worm-ring balance before town-born youths and Landsraad observers alike, you transform sacred guerrilla secrets into shared planetary commons no crown can recapture.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Shocked Fedaykin veterans murmur darkly that giving Shai-Hulud's secret riding craft to unblooded city dwellers invites reckless deaths and dilutes the warrior bond of the sietches.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Your radical generosity earns Chani's deepest smile, yet Alia whispers softly beside your knee that teaching everyone to summon Shai-Hulud ensures Arrakis will never again know quiet sand.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a13_e11",
        "title": "Drafting the Great Charter of Arrakeen",
        "prose": (
            "\"Conquest occupies an afternoon; a constitution decides which nightmares your grandchildren are legally forbidden to repeat.\" "
            "—from Preamble Notes to the Great Charter by the Princess Irulan. "
            "Dawn breaks copper-red across the shattered Shield Wall as Shaddam IV's surrender envoy waits outside the basalt gallery. "
            "Lady Jessica, Princess Irulan, Naib Stilgar, Chani, Alia, and the hushed Guild and Ixian delegates gather around the final ridulian parchment. "
            "Before the full convocation casts its binding vote, which moral architecture will anchor the Great Charter of Arrakeen?"
        ),
        "axis": "Deliberative_Consent",
        "alt_axis": "Butlerian_Synthesis",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Anchor the Charter in inviolable cognitive rights, a rotating Moral Parliament, and binding mutual inspection treaties across all Houses.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan, Chani, and Stilgar set their seals beside yours in rare radiant unity, sending a rights-first deliberative Charter to the floor that binds conqueror and conquered under equal law.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Lady Jessica warns quietly beside your shoulder that binding a newborn dynasty to parliamentary consent and strict cognitive bans invites ruthless off-world houses to exploit every procedural delay.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "The constitutional preamble shines with luminous civic restraint, yet the trembling Guild factor wonders aloud whether ten million ecstatic Fremen outside will obey ink when they came seeking a messiah.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
            {
                "text": "Draft a frontier-safety compact pairing strict compute liability thresholds with audited human-machine symbiosis under a joint Guild-Landsraad commission.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ixian artificers, CHOAM jurists, and Guild reformers rally swiftly behind the regulated-symbiosis draft, trading ancient superstition for measurable capability ceilings and transparent joint governance.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Stilgar and orthodox Bene Gesserit voices unite in sharp defiance, condemning any Charter that cracks the Butlerian wall while empowering bureaucratic commissions over desert water-law.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Your pragmatic synthesis bridges modern science and frontier safety gracefully, though Irulan's quiet footnote warns that joint technical commissions drift steadily toward rule by whichever faction audits the auditors.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
            {
                "text": "Reject bureaucratic treaties and machine compromises alike, anchoring the Charter in fierce Butlerian purity and decentralized open-sietch pluralism.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sietch delegates lift naked crysknives in thunderous assent as your draft strips away imperial monopolies and Ixian machinery together, returning human destiny to free, unaugmented communities.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Irulan and the Guild emissaries warn bluntly that decentralized purity without enforceable interstellar inspection invites covert Tleilaxu and Ixian proliferation in the uncharted margins.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Refusing both central bureaucracy and thinking machines preserves fierce desert honor, yet Jessica observes silently that pluralism still rests upon the terrifying military shadow of your Fremen legions.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Invoke ten millennia of collapsed republics to argue for an emergency Atreides custodian mandate tempering ideals with survival.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Speaking with the sober weight of vanished empires, you hush romantic idealism across the gallery and secure emergency custodial reserve powers designed to outlast every coming predator.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Chani and Irulan stand together in pale resistance, refusing to let dead pharaohs inside Other Memory overrule living citizens demanding a lawful future free from permanent emergency rule.",
                        "next": "b1_a13_e12",
                    },
                    {
                        "text": "Your ancestral realism forces even hardened Guild statesmen to respect the draft's iron teeth, yet Lady Jessica shivers—hearing in your cadence the first distant rumble of a three-thousand-year throne.",
                        "next": "b1_a13_e12",
                    },
                ],
            },
        ],
    },
]
