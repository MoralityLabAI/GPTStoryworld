#!/usr/bin/env python3
"""Book II (Dune Messiah) — Part 1: Act I & Act II-A (15 Encounters).

Spools covered:
  - spool_b2_act1 (7 encounters)
  - spool_b2_act2_conspiracy (8 encounters)
"""

from __future__ import annotations

from typing import Any, Dict, List

BOOK2_PART1_SPECS: List[Dict[str, Any]] = [
    # =========================================================================
    # SPOOL: spool_b2_act1 — The Twelve-Year Jihad (7 encounters)
    # =========================================================================
    {
        "id": "b2_keep_of_muaddib",
        "title": "The Keep of Muad'Dib",
        "prose": (
            "\"History is not built by saints; it is carved by appetites wearing saintly masks.\" "
            "— Bronso of Ix, Analysis of History.\n\n"
            "Twelve years after Arrakeen's storm, Paul stands on the wind-scoured parapet of his basalt "
            "Keep, a fortress vast enough to swallow whole capitals of Old Earth. Below, Qizarate banners "
            "snap over irrigated palms while Naib Stilgar reads the latest Jihad ledger: sixty-one billion "
            "dead, ninety worlds sterilized, five hundred purged. Behind Paul, Chani watches his knuckles "
            "whiten on the stone rail. The cinnamon-hot air tastes of triumph gone rancid in the mouth of "
            "a living god who cannot stop his own worshipers."
        ),
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_chani",
        "graph_x": 1200,
        "graph_y": 0,
        "options": [
            {
                "text": "Order Stilgar to audit every Qizarate levy and recall the fanatical legions from the rim worlds.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Stilgar bows stiffly, relieved to hear desert measure beneath imperial robes. Yet as clerks seal the recall writs, a silent message flashes off-world—proving someone on Wallach IX anticipated your hesitation before ink touched shigawire.",
                        "next": "b2_conspiracy_wallach",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Stilgar warns bluntly that Korba's priests will read mercy as failing nerve. Before the argument cools, a Guild courier announces an extraordinary diplomatic tribute waiting in the Grand Hall: a gift shaped like a dead friend.",
                        "next": "b2_hayt_gift",
                        "slope": "contested",
                    },
                    {
                        "text": "Chani catches the tremor in your restraint and whispers that armies drunk on blood never obey paper decrees. Through your spice-trance haze, four distant conspirators stir behind a sudden curtain of Guild blindness.",
                        "next": "b2_conspiracy_wallach",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Confirm the crimson tallies before the priesthood so no Great House mistakes your grief for weakness.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Stilgar records your iron sanction without flinching, though Chani turns her face toward the dry southern horizon. In the cavernous hall below, Guild envoys wheel forward a hooded figure whose stride echoes Caladan's lost years.",
                        "next": "b2_hayt_gift",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Even hardened Fedaykin murmur as the casualty scrolls swell into myth rather than reckoning. Far beyond Arrakeen's shield wall, terrified rivals—Sisterhood, Guild, and Tleilaxu—clasp hands against an emperor grown too vast to endure.",
                        "next": "b2_conspiracy_wallach",
                        "slope": "contested",
                    },
                    {
                        "text": "Your brutal endorsement feeds the Qizarate hymnbook while hollowing your own voice. That same twilight, a Spacing Guild delegate offers a living insult wrapped in velvet homage, hoping to split the Emperor from the man.",
                        "next": "b2_hayt_gift",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Strip off imperial regalia and consult Chani and Stilgar under strict Sietch water-discipline.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Seated cross-legged on rough desert rugs, Stilgar softens from bureaucrat back into Naib. Together you dissect the unnatural silence around Princess Irulan's off-world correspondence, tracing four hostile houses converging in shadow.",
                        "next": "b2_conspiracy_wallach",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Chani welcomes the old sietch frankness, yet reminds you that Arrakeen's marble walls no longer keep desert secrets. At the chamber seal, a steward reports a Guild-escorted ghola demanding audience in Duncan Idaho's name.",
                        "next": "b2_hayt_gift",
                        "slope": "contested",
                    },
                    {
                        "text": "Reviving tribal candor exposes how thoroughly the Qizarate now polices your court. Stilgar admits even his water-counters whisper of Tleilaxu bargains woven somewhere beyond the reach of your prescient sight.",
                        "next": "b2_conspiracy_wallach",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Mock the casualty scrolls aloud, comparing your own legend to ancient tyrants to shatter Stilgar's blind awe.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "secret": True,
                "reactions": [
                    {
                        "text": "Stilgar blinks in baffled dismay as you cite Genghis and ancient emperors, unable to separate sarcasm from scripture. Down in the reception court, a Mentat ghola with silver eyes awaits someone sharp enough to spar.",
                        "next": "b2_hayt_gift",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your bitter irony wounds Stilgar's simple fidelity without slowing a single legion. Watching your shoulders slump, Chani senses that an unseen cabal has already begun sharpening its knives inside your own household.",
                        "next": "b2_conspiracy_wallach",
                        "slope": "contested",
                    },
                    {
                        "text": "Ridiculing godhood briefly cracks the gold-leaf prison around your throne, yet leaves an eerie echo. Guild heralds enter unannounced, bearing a Tleilaxu resurrection engineered to exploit every fracture in your conscience.",
                        "next": "b2_hayt_gift",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_conspiracy_wallach",
        "title": "Shadows Over Wallach IX",
        "prose": (
            "Paul closes his eyes inside the spice-heavy dimness of the solar, reaching across starlight "
            "toward Wallach IX—and strikes an opaque wall of drifting orange fog. Somewhere behind that "
            "murk, Reverend Mother Gaius Helen Mohiam, the Tleilaxu Face Dancer Scytale, and Princess "
            "Irulan sit in council with Edric, a Guild Navigator whose presence cancels prescience like "
            "water drowning embers. Moments later, Irulan glides into the Keep's corridor, cool in white "
            "silk, her pulse steady as a Bene Gesserit metronome while unseen venom settles into the house."
        ),
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_irulan",
        "ally_npc": "char_guild_tleilax",
        "graph_x": 1320,
        "graph_y": -140,
        "options": [
            {
                "text": "Confront Irulan openly over the blanked vision, forcing her voice through Truthsay scrutiny.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Irulan answers with textbook Sisterhood evasion, yet her breathing hitches when you mention Wallach IX. Her slight flinch redirects your attention straight to Chani's untouched wine cup and the barren decade behind her.",
                        "next": "b2_chani_fertility",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The Princess turns your interrogation into a cold counter-thrust, reminding you that a throne built on secret marriages breeds secret plots. From the outer archway, Ambassador Edric's mobile tank hums toward the council hall.",
                        "next": "b2_edric_audience",
                        "slope": "contested",
                    },
                    {
                        "text": "Pressing Irulan reveals a deeper alarm: she is not the conspiracy's sole blade inside the Keep. Down in the Temple vaults, young Alia trembles under a chorus of ancestral voices screaming that the snare is already closing.",
                        "next": "b2_alia_temple_burden",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Feign ignorance of the Wallach pact so the conspirators expose their hand under false confidence.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Your serene mask deceives even Irulan's trained eye, letting her withdraw believing the Guild veil holds firm. Quietly you summon Edric to formal audience, determined to measure the Navigator's blind spot face to face.",
                        "next": "b2_edric_audience",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Playing the drowsy monarch grants the plotters breathing room they spend without mercy. That evening, Chani collapses in quiet frustration after another barren lunar cycle, her grief sharpening into dark suspicion of the Princess.",
                        "next": "b2_chani_fertility",
                        "slope": "contested",
                    },
                    {
                        "text": "Leaving the snare untouched weighs heavily on Alia, whose pre-born senses smell Tleilaxu deceit without seeing its shape. She sends an urgent summons from her Temple training floor, knives singing against steel.",
                        "next": "b2_alia_temple_burden",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Use Bene Gesserit prana-bindu control to read the micro-tremors in Irulan's private courier seals.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": "Trace spice-ink residue confirms Sisterhood ciphers routed through Guild pouches. Rather than arrest your barren wife, you walk straight to Chani's quarters to confront the quiet chemical war waged against your unborn house.",
                        "next": "b2_chani_fertility",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The seals yield only layered decoys crafted to flatter an Atreides ego. While you examine the wax, Edric glides into the Keep's vestibule inside his orange melange globe, wearing polite insolence like armor.",
                        "next": "b2_edric_audience",
                        "slope": "contested",
                    },
                    {
                        "text": "Every Sisterhood cipher smells of Mohiam's hand, stirring Jessica's old warning in your blood. Alia intercepts you on the colonnade, eyes bright with perilous spice-trance, begging to hunt the conspirators herself.",
                        "next": "b2_alia_temple_burden",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Force your prescience against the Navigator's fog, burning spice reserves to glimpse the hidden fourth voice.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "Searing blue fire tears across your inner sight; the fog parts only long enough to show Alia standing alone above an abyss of ancestral screaming. You stride straight for St. Alia's Temple before the echo fades.",
                        "next": "b2_alia_temple_burden",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The over-strain leaves metallic blood on your tongue and a narrower corridor ahead. Every path that breaks the Guild veil runs straight through Edric's plaz tank in the Imperial council chamber.",
                        "next": "b2_edric_audience",
                        "slope": "contested",
                    },
                    {
                        "text": "Rather than unveiling Wallach IX, the forced trance drops a cold knife onto your own chest: Chani dies the hour she gives birth. Staggering upright, you go to hold her while breath still warms her ribs.",
                        "next": "b2_chani_fertility",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_hayt_gift",
        "title": "The Ghola Named Hayt",
        "prose": (
            "Beneath the towering basalt arches of the Audience Hall, Guild emissaries draw back a dark "
            "hood and present the strangest tribute ever laid before an Emperor. He has Duncan Idaho's "
            "black goat-curls, squared chin, and swordmaster's poised shoulder—yet two faceted Tleilaxu "
            "metal orbs gleam where warm eyes once watched over Paul on Caladan. They call him Hayt: "
            "regenerated flesh trained as Mentat and Zensunni philosopher. Stilgar's knuckles whiten on "
            "his crysknife. Beside the throne, Alia leans forward with breathless, perilous recognition."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_duncan",
        "ally_npc": "char_guild_tleilax",
        "graph_x": 1320,
        "graph_y": 140,
        "options": [
            {
                "text": "Accept Hayt into the household openly, testing whether Duncan's loyalty can outgrow Tleilaxu metal.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Hayt inclines his head with uncanny Caladan grace, warning you dryly that gifts from the Bene Tleilax always carry teeth. Alia watches him depart with an intensity that sends you straight to her Temple chamber.",
                        "next": "b2_alia_temple_burden",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Stilgar protests fiercely that admitting a flesh-machine invites an assassin into your bedchamber. Before you calm the Naib, Guild retainers announce that Ambassador Edric awaits your gratitude in the council wing.",
                        "next": "b2_edric_audience",
                        "slope": "contested",
                    },
                    {
                        "text": "Accepting the ghola unsettles Chani more than any Sardaukar blade; she sees how easily dead faces stir your longing. In her quarters she confronts you about the living heir your dynasty still lacks.",
                        "next": "b2_chani_fertility",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Place Hayt under strict Fedaykin surveillance and demand the Guild declare its true price.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Hayt smiles faintly as guards flank him, remarking that cages suit philosophers better than emperors. Your challenge draws Navigator Edric directly into the Imperial council chamber to defend the Guild's 'harmless' gesture.",
                        "next": "b2_edric_audience",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The cold reception disappoints Alia, who mutters that her brother fears ghosts because he cannot compute them. Sensing her gathering storm, you follow her down the amber steps toward her Temple sanctuary.",
                        "next": "b2_alia_temple_burden",
                        "slope": "contested",
                    },
                    {
                        "text": "Even under armed watch, Hayt's Mentat gaze lingers on Princess Irulan's smug poise, noting an unspoken medical secret. His parting whisper sends you hurrying back to Chani's private rooms with dread tightening your throat.",
                        "next": "b2_chani_fertility",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Engage Hayt immediately in Zensunni riddle-play to probe the depth of his buried memories.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "When you invoke the old sea-cliffs of Caladan, Hayt's left hand twitches toward an absent sword hilt before his Mentat logic masks the tremor. Watching from the dais, Alia catches her breath in sudden, dangerous fascination.",
                        "next": "b2_alia_temple_burden",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Hayt parries every memory-bait with cool Tleilaxu paradoxes, turning the riddle back on your own blind spots. His oblique reference to barren royal tables drives you straight to Chani's secluded apartments.",
                        "next": "b2_chani_fertility",
                        "slope": "contested",
                    },
                    {
                        "text": "The duel of aphorisms convinces the Guild envoys that you have swallowed their hook. Edric's tank glides forward behind the pillars, orange gas swirling thickly enough to blot out tomorrow's sharpest lines.",
                        "next": "b2_edric_audience",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Order Hayt returned to the Guild envoys as an abomination—only to pause when his metal eyes mirror your own trap.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "Hayt calmly asks whether rejecting a resurrected servant frees a prophet from his own resurrected myth. Shaken by his candor, you keep him—and stride directly to confront Edric over the Guild's venomous humor.",
                        "next": "b2_edric_audience",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your momentary recoil confirms Chani's fear that even death obeys politics inside Arrakeen. She waits for you behind the moisture seals, insisting you strip away imperial masks and speak honestly of your bloodline.",
                        "next": "b2_chani_fertility",
                        "slope": "contested",
                    },
                    {
                        "text": "Alia steps between you and the guards, claiming jurisdiction over any soul caught between dead flesh and living memory. Her startling command pulls you into the shadows of St. Alia's Temple to judge who truly rules her.",
                        "next": "b2_alia_temple_burden",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_chani_fertility",
        "title": "The Barren Years of Sihaya",
        "prose": (
            "Inside the cool, water-sealed rooms hung with woven banners of Sietch Tabr, Chani sets down "
            "a bitter desert tisane and meets Paul's eyes without blinking. Twelve years since infant "
            "Leto's slaughter, and her womb stays stubbornly silent. She knows Princess Irulan slips "
            "contraceptives into her imperial meals, yet what burns deeper is Paul's refusal to stop it. "
            "Paul tastes ash behind his teeth: every prescient thread shows the same cruel equation—the "
            "day Chani conceives his heir is the day her life begins counting down to the birthing stone."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_chani",
        "ally_npc": "char_irulan",
        "graph_x": 1440,
        "graph_y": -180,
        "options": [
            {
                "text": "Shield Chani from the truth and allow Irulan's quiet doses a few more seasons to buy her breath.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Chani senses the tenderness wrapped around your silence and softens, yet her Fremen pride bristles at being managed like a fragile courtier. Outside, two urgent messages converge on your solar, fracturing the fragile peace.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Refusing to expel Irulan's kitchen spies sparks a fierce desert quarrel; Chani swears she will return to the ancient Fremen fertility diet with or without your consent. By dawn, new crises demand your decision.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": "Buying Chani borrowed months leaves Irulan convinced you secretly tolerate her treason—deepening the conspiracy's illusion of control. When you climb back to the parapet, the blind spot in your sight has doubled.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Purge Irulan's spies from the kitchens and honor Chani's right to bear the Atreides heir.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Chani's fierce desert smile breaks like sun over the Shield Wall as you smash the drugged amphora against the tiles. You embrace her knowing every kiss accelerates the fatal hourglass ticking beneath Arrakeen.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Banishing Irulan's attendants sends shockwaves through the Imperial household, alarming the Bene Gesserit envoy and sharpening the plotters' timetable. Before nightfall, urgent couriers force your hand at the crossroads.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": "Chani catches the brief flash of terror behind your blue-within-blue gaze and whispers that Fremen women do not fear death when it buys their tribe tomorrow. Her courage strips away your last prescient excuse.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Confess the entire prescient doom to Chani—that conceiving your child will cost her life.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Rather than weeping, Chani presses her warm palm against your cheek and answers with the dry clarity of the bled: a life hoarded in fear is already spilled water. Together you face the gathering storm unmasked.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your confession hangs between you like drawn crysknives; Chani resents that you weighed her heartbeat in secret against Irulan's poisons. Even reconciled, the shadow of the unborn follows you into the solar.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": "Speaking the vision aloud breaks its cold spell for a single breath—revealing a faint, inexplicable blank space past the birthing bed that neither your eyes nor Irulan's schemes can account for.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Demand Irulan supply the antidote herself while warning that her bloodline will never touch the throne.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "Irulan complies with icy humiliation, her carefully curated chronicles trembling in her lap. Chani watches the Princess retreat, murmuring that a cornered Corrino grows far deadlier than an indulged one.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The public humiliation fractures the thin truce between throne and Sisterhood, prompting Irulan to seek desperate cover from her Wallach allies. By morning, Arrakeen's streets hum with rumors of Fedaykin unrest.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": "Even as Irulan surrenders the phials, her bleak eyes linger on Chani with something closer to envy than malice. You realize too late that the Princess is no longer sure which side of the conspiracy she truly serves.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_alia_temple_burden",
        "title": "St. Alia's Amber Vault",
        "prose": (
            "Inside the vast amber-ribbed dome of St. Alia's Temple, sixteen-year-old Alia whirls naked "
            "through a storm of steel, parrying a seven-bladed training hunter-dummy set past lethal "
            "velocity. Sweat shines along her ribs as she slices the machine's neck-pin and collapses "
            "breathing hard against the cushions. Pre-born in the Water of Life, she carries ten thousand "
            "ancestral tongues behind her skull—Reverend Mothers, lovers, and darker, uninvited shadows. "
            "Priests chant her miracles outside the bronze doors while her eyes beg her brother for an "
            "anchor no god can forge."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Jihad_Restraint",
        "focal_npc": "char_alia",
        "ally_npc": "char_jessica",
        "graph_x": 1440,
        "graph_y": 0,
        "options": [
            {
                "text": "Sit beside Alia as a mortal brother, grounding her in present breath and shared Caladan memory.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Alia pulls her robe tight and rests her temple against your sleeve, the clattering ancestral voices ebbing to a distant surf. Steadied for a fragile hour, she warns you that two sharp futures are converging upstairs.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your gentle tone triggers a flash of wounded pride; Alia snaps that she is not a Caladan child to be patted while priests kneel at her hem. Yet she lowers her practice blades before you depart.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": "For an instant, as Alia smiles in gratitude, a wholly alien cadence flickers across her lip—too theatrical, too hungry. You leave the Temple chilled by a shadow neither Jessica nor the Sisterhood named.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Channel Alia's fierce precision into policing the Qizarate priesthood and rooting out Temple sedition.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Alia's eyes kindle with sharp executive hunger; command quiets the inner crowd far better than prayer. She swears Korba's priests will answer for every whispered heresy while you turn toward the Keep's crossroads.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Handing her the whip over the priesthood only deepens the awe isolating her from human touch. Lady Jessica's distant letters from Caladan warned against feeding the Temple's appetite, and the warning rings louder now.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": "As Alia sketches her purge of suspect priests, her tactical cunning gleams with a cruel, baroque relish wholly unlike Atreides honor. Something older inside her blood applauds the smell of absolute power.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Invoke Lady Jessica's Bene Gesserit centering litanies and urge Alia to write back to Caladan.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Alia's breathing slows into the Sisterhood's ancient rhythm, though bitterness flickers at your mother's long exile across the stars. She admits she misses Jessica's stern voice more than she dares tell her priests.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Mentioning Jessica draws a scathing laugh from Alia: the Reverend Mother who made her Abomination fled to Caladan's rains while her daughter holds Arrakis alone. The silence after her outburst cuts deep.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": "The centering litany quiets the female chorus—only to expose a lone male chuckle lingering beneath the floor of Alia's memory. Neither of you speaks his name, yet both hear the iron echo of Giedi Prime.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Warn Alia sharply against spice-trance excess and forbid her from testing her loneliness against Hayt.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.20,
                "reactions": [
                    {
                        "text": "Alia studies your face with devastating pre-born candor, noting how easily you forbid others the gamble of feeling alive. Still, your caution plants a seed of vigilance before the next crisis strikes.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your prohibition acts like oil on desert tinder; Alia's chin lifts with rebellious fire as she vows no brother will cage her heart alongside her priesthood. She already intends to seek the ghola out.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": "Speaking Hayt's name makes Alia's pulse leap—not with innocent longing, but with the uncanny certainty that the ghola is the only creature in Arrakeen not blinded by her brother's myth.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_edric_audience",
        "title": "The Tank of Orange Mist",
        "prose": (
            "Suspended inside a rolling plaz capsule choked with amber melange gas, Guild Ambassador "
            "Edric flips lazily with webbed extremities, his elongated fish-face pressing close to the "
            "transparent wall. In the Imperial council chamber, his translated voice purrs complaints "
            "about Heighliner tariffs, planetary ecology, and the unruly Fremen priesthood. Yet Paul "
            "scarcely hears the clauses: every syllable Edric utters radiates a dull prescient static, "
            "like sand thrown into fine clockwork. Stilgar glares at the floating mutant while Paul "
            "measures the blind spot walking boldly into his own court."
        ),
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Ecology_Spice",
        "focal_npc": "char_guild_tleilax",
        "ally_npc": "char_stilgar",
        "graph_x": 1440,
        "graph_y": 180,
        "options": [
            {
                "text": "Threaten the Guild's melange allocation directly, reminding Edric who commands the living sandworms.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Orange gas swirls violently as Edric flinches backward, his gills flaring in instinctive terror of spice withdrawal. You score a sharp tactical victory—yet confirm the Guild's frantic resolve to remove you by any hidden means.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Edric recovers smoothly, reminding you that starving the Guild collapses imperial commerce and leaves sixty billion pilgrims marooned across the stars. Stilgar grunts sourly as the stalemate settles over the chamber.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": "Wielding melange like a garrote thrills the Qizarate observers while repulsing your own desert conscience. Through the thinning mist, Edric's eyes glint with quiet relief: an angry tyrant rarely looks down at his own feet.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Smile through the blind fog and grant Edric minor shipping concessions to study his subtle tells.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Lulled by your apparent reasonableness, Edric lets slip a single smug phrase about Tleilaxu craftsmanship and 'ancient desert customs.' You dismiss him politely, carrying that verbal splinter straight up to your solar.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Stilgar fumes after the tank rolls out, muttering that a Fremen Naib does not pour water for a spice-bloated thief. Worse, the concessions embolden Guild couriers smuggling strange cargo into Arrakeen's old quarter.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": "Yielding ground inside Edric's veil teaches you a sobering lesson: without prescience, politics becomes human again—slippery, mortal, and perilous. For the first time in years, you do not know the next turn.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Question Edric pointedly about illicit attempts to smuggle sandworms off Arrakis to break your monopoly.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Edric's webbed hands freeze against the plaz—an unmistakable hit. Every transplanted worm has died on foreign sand, leaving the Guild shackled to Dune's living desert and desperate enough for murder.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The Navigator deflects with silky disdain, observing that your own water-canals threaten the Makers far faster than any off-world smuggler. Stilgar's jaw clenches at the stinging grain of truth inside the insult.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": "Exposing the worm-smuggling plot reveals an uglier realization: even the ecology of Dune has become an imperial hostage. As the tank withdraws, two urgent summonses force you toward the next abyss.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Let Stilgar stand silent with bare crysknife while you speak straight to the conspiracy hiding behind Edric's shield.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "Edric trembles inside his amber soup as you address absent listeners—Sisterhood, Face Dancer, and royal scribe alike. Knowing you suspect their alliance rattles the Navigator's nerve, hastening whatever trap waits in Arrakeen.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your theatrical warning looks to court spies like a prophet bluffing in the dark. Edric departs with exaggerated courtesy, confident that his living veil still hides the exact blade poised at your throat.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": "Even Stilgar glances sideways at your eerie monologue, wondering whether Muad'Dib sees invisible enemies or is beginning to invent them. Leaving the hall, you step straight onto the razor's edge.",
                        "next": "b2_blind_spot_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_blind_spot_crossroads",
        "title": "The Crossroads of the Blind Spot",
        "prose": (
            "\"To know the future absolutely is to be locked inside a coffin of one's own devising; "
            "only the blind spot breathes.\" — Words of Muad'Dib, Apocrypha.\n\n"
            "Twilight bleeds rust across the basalt parapet as two urgent paths divide before Paul. "
            "From the crumbling mud-brick quarters of old Arrakeen comes a clandestine plea from Otheym, "
            "the dying Fedaykin who marched beside Muad'Dib across the stars and now claims proof of "
            "Qizarate treason. Meanwhile, down in the wind-swept date-palm court, the ghola Hayt awaits "
            "a private Mentat reckoning—steel eyes fixed on the flaw at the center of Paul's throne."
        ),
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Golden_Path",
        "focal_npc": "char_duncan",
        "ally_npc": "char_stilgar",
        "graph_x": 1540,
        "graph_y": 0,
        "options": [
            {
                "text": "Answer Otheym's desperate summons in person, honoring the blood-bond of an old Fedaykin comrade.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "You wrap a worn stillsuit cloak over imperial silk and slip past the Qizarate watch with Stilgar's bitter blessing. Somewhere in the dark alleys below, Otheym waits inside the exact haze your oracle cannot pierce.",
                        "next": "b2_otheym_summons",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Stilgar begs you to send Fedaykin squads instead, smelling an ambush in every mud doorway. Overruling him, you step toward Otheym's quarter—knowing that to refuse an old comrade kills the Fremen left in you.",
                        "next": "b2_otheym_summons",
                        "slope": "contested",
                    },
                    {
                        "text": "Before you reach the postern gate, Hayt steps across the shadowed colonnade, challenging your instinct with a single devastating Mentat question that stops your boots cold on the flagstones.",
                        "next": "b2_hayt_mentat_duel",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Descend to the palm court first to test Hayt's Mentat logic and unmask the Tleilaxu poison inside him.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Dry fronds rattle overhead as you enter the pavilion where Hayt stands poised beside an empty chess board. Tonight the battle will be fought with paradox and memory rather than crysknives.",
                        "next": "b2_hayt_mentat_duel",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Stilgar mutters that trading riddles with a Tleilaxu construct wastes precious hours while treason festers among your priests. Yet Hayt's metallic stare already holds the key to your empire's deepest rot.",
                        "next": "b2_hayt_mentat_duel",
                        "slope": "contested",
                    },
                    {
                        "text": "Midway down the stair, a breathless Fedaykin runner collapses at your knee with Otheym's water-ring—signaling immediate peril in the old city that forces you out into the dust before Hayt can speak.",
                        "next": "b2_otheym_summons",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Walk directly into the unmapped shadow where Edric's fog thickens, trusting instinct over prescient certainty.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.30,
                "reactions": [
                    {
                        "text": "Deliberately releasing the golden thread of foresight feels like stepping off a cliff into cool night wind. Your boots carry you straight through the ancient mud-brick warren toward Otheym's shuttered house.",
                        "next": "b2_otheym_summons",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Abandoning the oracle draws you toward the one mind in Arrakeen trained to think outside prophecy: Hayt awaits beneath the palms, ready to dissect your surrender with Zensunni precision.",
                        "next": "b2_hayt_mentat_duel",
                        "slope": "contested",
                    },
                    {
                        "text": "The moment you stop trying to steer tomorrow, every guard and priest in the Keep seems strangely small. Otheym's silent house looms ahead through the salt-dry dusk like an unasked question.",
                        "next": "b2_otheym_summons",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Cross-reference Otheym's warning with Hayt's presence in full spice-trance to map the trap's double hinge.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "GTE",
                "gate_threshold": -0.20,
                "reactions": [
                    {
                        "text": "The double hinge snaps into terrible relief: both roads lead to ruin, yet only Hayt holds the mirror capable of breaking your prescient cage from inside. You descend to meet the ghola.",
                        "next": "b2_hayt_mentat_duel",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your cold calculation flags Otheym's house as the immediate fuse of a physical strike against your throne. Rather than wait for the blast to reach Chani, you march straight into the veterans' quarter.",
                        "next": "b2_otheym_summons",
                        "slope": "contested",
                    },
                    {
                        "text": "Mapping both hinges leaves a bitter copper taste on your tongue: even seeing the snare does not loosen its wire. You step into Hayt's courtyard, eager to hear a dead man judge your calculus.",
                        "next": "b2_hayt_mentat_duel",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    # =========================================================================
    # SPOOL: spool_b2_act2_conspiracy — Act II-A: Stone Burner & Qizarate (8)
    # =========================================================================
    {
        "id": "b2_otheym_summons",
        "title": "The Dying Fedaykin",
        "prose": (
            "\"We conquered oceans of water we never wanted, and brought home rot in our lungs.\" "
            "— Otheym's Last Testament, Sietch Tabr Ledger.\n\n"
            "Dust hangs thick in the mud-brick labyrinth of old Arrakeen where Otheym lies propped on "
            "worn desert cushions, his limbs wasted by a fungal fever caught on some drowned rim world. "
            "Around the courtyard, old Fedaykin veterans nurse bitter silences over the Qizarate's gold. "
            "Otheym grips Paul's wrist with dry, trembling fingers, whispering that priests and off-worlders "
            "are plotting Muad'Dib's martyrdom—and offers his strange dwarf servant, Bijaz, as a living "
            "witness to every traitor's name."
        ),
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Jihad_Restraint",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_chani",
        "graph_x": 1640,
        "graph_y": -260,
        "options": [
            {
                "text": "Kneel by Otheym as Usul of Sietch Tabr, accepting Bijaz into your custody while listening to every name.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Tears cut dry tracks through Otheym's dust-gray beard as he hears your sietch name again. In the shadowy entry passage behind him, his daughter Lichna steps forward—her gait carrying a hairline, unnatural tremor.",
                        "next": "b2_lichna_impostor",
                        "slope": "ascendant",
                    },
                    {
                        "text": "You take Bijaz's small, strangely cool hand while Otheym murmurs the roster of rebel priests. Suddenly the flagstones beneath your knees hum with an impossible subsonic whine—atomic fire waking under the mortar.",
                        "next": "b2_stone_burner_blast",
                        "slope": "contested",
                    },
                    {
                        "text": "Otheym's fading eyes flick past your shoulder toward the threshold where Lichna watches without blinking. Something in the girl's borrowed Fremen accent makes every prana-bindu nerve along your spine scream warning.",
                        "next": "b2_lichna_impostor",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Order your guard perimeter doubled outside the alley before accepting a single word from the dwarf.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Your command seals the mud lane, yet no patrol checks the bedrock beneath the cistern. Before the guards finish bolting the courtyard door, blinding violet heat ruptures straight up through the paving stones.",
                        "next": "b2_stone_burner_blast",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Otheym winces at the imperial distrust, reminding you bitterly that once Muad'Dib needed no shields among Fedaykin. At the inner curtain, his daughter Lichna offers spiced tea with unsettlingly smooth composure.",
                        "next": "b2_lichna_impostor",
                        "slope": "contested",
                    },
                    {
                        "text": "Hardening the outer perimeter traps your own escort inside the killing box. A faint metallic scent—hot fuel and ozone—leaks up between the dry bricks seconds before the hidden stone burner ignites.",
                        "next": "b2_stone_burner_blast",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Question Otheym gently about his daughter Lichna and who last crossed his threshold from the Temple.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Otheym frowns in feverish confusion, admitting Lichna grew strangely quiet after returning from the water market last night. Turning swiftly, you catch the impostor standing motionless beside the brass oil lamp.",
                        "next": "b2_lichna_impostor",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your probing unsettles the watching figure in the doorway; instead of answering, she vanishes behind the plaster arch and triggers the subterranean relay. A thunderclap of forbidden light splits the courtyard open.",
                        "next": "b2_stone_burner_blast",
                        "slope": "contested",
                    },
                    {
                        "text": "Even half-delirious, Otheym realizes his real child is already dead. Grief hardens his whisper as he nods toward the curtain where the Face Dancer wears his daughter's face like stolen linen.",
                        "next": "b2_lichna_impostor",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Tell Otheym to flee the compound with his household at once—smelling an atomic device buried below.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "You shove Stilgar's guards toward the street and drag Bijaz clear of the doorway just as the earth splits beneath Otheym's mats. Violet J-rays hammer upward, swallowing the lane in molten roar.",
                        "next": "b2_stone_burner_blast",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Otheym refuses to abandon his sickbed, pressing Bijaz into your arms as Lichna blocks the narrow arch with uncanny speed—her smiling cheeks rippling like warm wax under the lantern glare.",
                        "next": "b2_lichna_impostor",
                        "slope": "contested",
                    },
                    {
                        "text": "Your sudden shout saves half your escort from instant incineration, yet triggers the conspirators' dead-man switch early. The floor tears open in radioactive fury straight into your unshielded eyes.",
                        "next": "b2_stone_burner_blast",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_lichna_impostor",
        "title": "The Mask of Lichna",
        "prose": (
            "In the narrow plaster vestibule of Otheym's house, the young woman wearing Lichna's "
            "stillsuit smiles a fraction too symmetrically. Her skin holds the faintest warm sheen of "
            "unnatural plasticity, and her Fremen vowels lack the grit of deep-desert wind. Paul knows "
            "at once what stands three paces away: Scytale, a Tleilaxu Face Dancer who murdered Otheym's "
            "child to slip inside the blind spot. Beneath the courtyard bricks, a low harmonic throb "
            "rises through Paul's soles—the unmistakable signature of a smuggled atomic stone burner "
            "building toward critical burn."
        ),
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_guild_tleilax",
        "ally_npc": "char_stilgar",
        "graph_x": 1730,
        "graph_y": -340,
        "options": [
            {
                "text": "Use the Bene Gesserit Voice to freeze the Face Dancer in mid-stride and demand who armed the floor.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "The Voice locks Scytale's knees for a heartbeat, forcing Lichna's stolen features to blur into gray clay. Yet his thumb has already depressed the palm-relay; the bedrock erupts in searing violet fire.",
                        "next": "b2_stone_burner_blast",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Tleilaxu nerve conditioning dulls the edge of your command; Scytale laughs through Lichna's stolen mouth and dives backward through a hidden plaster slide as the subterranean burner detonates beneath your boots.",
                        "next": "b2_stone_burner_blast",
                        "slope": "contested",
                    },
                    {
                        "text": "For one crystal second Scytale's shifting eyes betray a strange pity—not triumph—as he murmurs that blind emperors are easier to bargain with. Then white-violet radiance swallows the vestibule whole.",
                        "next": "b2_stone_burner_blast",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Draw your crysknife and lunge to cut down the impostor before the conspirator escapes into the alleys.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Your milk-white blade shears across Scytale's shoulder, drawing strange pale blood before he tumbles through the rear shutter. The impact shakes the cistern wall, unleashing the waiting atomic furnace below.",
                        "next": "b2_stone_burner_blast",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Lunging forward pulls you directly over the stone burner's vertical shaft. Scytale slips sideways like spilled mercury while forbidden radiation blasts upward through the splintered flagstones into your face.",
                        "next": "b2_stone_burner_blast",
                        "slope": "contested",
                    },
                    {
                        "text": "Otheym's dying cry stops your second stroke just enough for Scytale to vanish with a mocking bow. Your Fremen wrath buys nothing against a weapon that respects neither knife nor honor.",
                        "next": "b2_stone_burner_blast",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Hold your ground calmly and name Scytale aloud, forcing him to carry your defiance back to Edric.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": "Naming the Face Dancer strips his theatrical poise to bare astonishment. He slips out the rear slit rattled and off-balance—leaving the timer behind to roar up in blinding atomic flame.",
                        "next": "b2_stone_burner_blast",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Scytale bows with Lichna's dead grace, promising you will hear his offer again once darkness teaches you humility. Seconds later, the courtyard collapses in a furnace of J-rays.",
                        "next": "b2_stone_burner_blast",
                        "slope": "contested",
                    },
                    {
                        "text": "Facing the impostor without reaching for steel proves you have stopped pretending the oracle makes you untouchable. Yet mortal flesh still pays in full when the stone burner splits the night.",
                        "next": "b2_stone_burner_blast",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Shield Bijaz and the wounded Fedaykin behind the heavy cistern lintel rather than chasing the Face Dancer.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "LTE",
                "gate_threshold": 0.15,
                "reactions": [
                    {
                        "text": "Throwing your cloak over the dwarf and dragging two old comrades behind basalt masonry spares their lives even as Scytale slips away. Turning back toward the crater, your unguarded eyes take the full violet glare.",
                        "next": "b2_stone_burner_blast",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your mercy buys three desert breathers another dawn at the cost of letting the assassin flee unharmed. When the atomic plume erupts, searing heat chars your lashes before you can duck.",
                        "next": "b2_stone_burner_blast",
                        "slope": "contested",
                    },
                    {
                        "text": "Protected beneath your arm, Bijaz giggles softly into the thunder, whispering that a savior who shelters a trap has already signed half its contract. The ground explodes in terrible blue-white light.",
                        "next": "b2_stone_burner_blast",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_stone_burner_blast",
        "title": "The Violet Fire of the Stone Burner",
        "prose": (
            "\"Under the Great Convention, atomic weapons against human targets are forbidden; therefore "
            "men invent gentler names for the fire that eats planets.\" — Imperial Military Codices.\n\n"
            "The floor beneath Otheym's compound liquefies into roaring amethyst glare. Forbidden atomic "
            "fuel burns downward toward Arrakis's core, vomiting a geyser of molten dust and blinding "
            "J-rays through the shattered mud walls. Paul feels twin knives of white heat sear straight "
            "through his corneas into the dark behind his brow; his blue-within-blue eyes shrivel in "
            "their sockets. Screams rise from the collapsing lane while choking ozone and melted stone "
            "rain across the fallen Emperor."
        ),
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Golden_Path",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_chani",
        "graph_x": 1820,
        "graph_y": -260,
        "options": [
            {
                "text": "Lock straight onto the rigid track of prescient vision and rise unaided through the smoking rubble.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "With charred sockets open to the ash, you step over fallen beams as smoothly as a man in midday sun. Terrified survivors drop to their knees, whispering that Muad'Dib sees without flesh—and tightening your golden cage.",
                        "next": "b2_eyeless_walk",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Forcing memory of the future to replace living sight costs a splitting migraine that nearly drops you to the gravel. Still, your unerring step through the crater awes Stilgar's rescue squad.",
                        "next": "b2_eyeless_walk",
                        "slope": "contested",
                    },
                    {
                        "text": "Through the smoke, Bijaz's sing-song voice cuts cleanly across the rigid vision, reminding you that a blind man riding a memorized track can be derailed by one unpredicted rhyme.",
                        "next": "b2_bijaz_riddles",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Refuse all Tleilaxu eye-implants on the spot and lean on Stilgar's arm as an honestly blinded Fremen.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Stilgar groans in fierce, heartbroken reverence as you grip his shoulder, swearing by Shai-Hulud that no Tleilaxu metal will ever pollute your skull. Yet every veteran knows what desert law demands of the blind.",
                        "next": "b2_eyeless_walk",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Accepting mortal darkness spares you from becoming a puppet of the oracle, though Qizarate healers panic at seeing their Messiah bleed like common clay. Amid the triage tents, Bijaz demands to speak with you alone.",
                        "next": "b2_bijaz_riddles",
                        "slope": "contested",
                    },
                    {
                        "text": "Even leaning on Stilgar, your ears catch every trembling breath around the crater—and reveal how swiftly Korba's priests are already drafting eulogies for a fallen Emperor.",
                        "next": "b2_eyeless_walk",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Pull the dwarf Bijaz out of the ash beside you first, refusing to lose Otheym's living witness.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Your scorched fingers close around Bijaz's collar before Qizarate blades can silence him in the confusion. Back in the Keep's stone vault, the dwarf perches like an ironic owl, ready to sing the conspiracy's secrets.",
                        "next": "b2_bijaz_riddles",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Rescuing the strange dwarf while your own face streams ash baffles your Fedaykin rescuers. Stilgar binds linen across your brow and escorts both Emperor and riddle-maker back through hushed crowds.",
                        "next": "b2_bijaz_riddles",
                        "slope": "contested",
                    },
                    {
                        "text": "Bijaz laughs softly against your seared cheek, remarking how faithfully you protect the very trigger sent to unmake your closest servant. Rising blind from the ruins, you feel eyes watching from every rooftop.",
                        "next": "b2_eyeless_walk",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Declare the stone burner an imperial violation of the Great Convention and seal every spaceport on Arrakis.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "Your blind command snaps shut Arrakeen's orbital lanes, trapping Reverend Mother Mohiam's Guild lighter in dock before she can vanish. Walking sightless back toward the Keep, you feel the trap reverse upon its makers.",
                        "next": "b2_eyeless_walk",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Locking down the starports panics Guild factors and infuriates CHOAM directors, turning Arrakeen into a pressure-cooker. Inside the detention cells, Bijaz claps softly at the furious tempo you have set.",
                        "next": "b2_bijaz_riddles",
                        "slope": "contested",
                    },
                    {
                        "text": "Invoking the Great Convention while blinding smoke rises from your own sockets carries bitter irony—yet it buys one narrow corridor where the dwarf witness can still be squeezed for names.",
                        "next": "b2_bijaz_riddles",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_eyeless_walk",
        "title": "The Eyeless Messiah",
        "prose": (
            "Bandages rejected, charred eye-sockets open to the harsh Arrakeen light, Paul walks the "
            "length of the Keep's basalt colonnade without a staff or guiding hand. He greets each guard "
            "by name, steps cleanly over an overturned brazier, and turns toward Chani's hushed breath "
            "before her slippers scrape the stone. Terror ripples through both Fedaykin and priesthood: "
            "by ancient desert law the blind belong to Shai-Hulud, yet Muad'Dib moves with eerie, "
            "clockwork precision—a prisoner of his own vision masquerading as a miracle."
        ),
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_duncan",
        "graph_x": 1910,
        "graph_y": -320,
        "options": [
            {
                "text": "Exploit the terrifying spectacle of sightless vision to summon the Fremen Council and put Korba on trial.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Panegyrist Korba's knees buckle as your empty sockets lock straight onto his sweating throat. Before the priests can rally, Stilgar drags the Qizarate leader before the basalt judgment bench.",
                        "next": "b2_korba_trial",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Weaponizing your blindness deepens the rift between old Fedaykin and Temple fanatics; whispers of sacrilege spill straight onto the Plaza steps, threatening open street fighting between rival factions.",
                        "next": "b2_qizarate_schism",
                        "slope": "contested",
                    },
                    {
                        "text": "As Korba's allies scatter, guards report that your starport lockdown has netted a far older predator: Reverend Mother Mohiam sits waiting in your deep stone dungeons.",
                        "next": "b2_mohiam_prison",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Admit privately to Stilgar and Hayt that your 'miracle' is a rigid memory-rail—one surprise will break it.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Hayt's metallic eyes gleam with quiet respect while Stilgar grips your sleeve, swearing to stand between you and Korba's schemers. Together you descend toward the dungeon where Mohiam awaits your word.",
                        "next": "b2_mohiam_prison",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your candor unsettles Stilgar's faith without slowing the Qizarate rumor mill; outside the Keep, priests split violently over whether a blind Prophet still carries Shai-Hulud's mandate.",
                        "next": "b2_qizarate_schism",
                        "slope": "contested",
                    },
                    {
                        "text": "Confessing the fragility of vision sharpens Hayt's Mentat warning: Korba's trial cannot wait until the oracle cracks. You turn your eyeless gaze toward the Fremen Council chamber.",
                        "next": "b2_korba_trial",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Walk directly into the Temple Plaza to address the murmuring Fedaykin under ancient desert custom.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Stepping bareheaded before the desert veterans confronts the whispered law head-on. Yet Qizarate acolytes drown out the old Naibs with fevered chants, splitting the square into roaring halves.",
                        "next": "b2_qizarate_schism",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The old Fedaykin demand blood proof against the priests who betrayed Otheym; chanting your sietch name, they escort you straight back into the judgment hall where Korba trembles in chains.",
                        "next": "b2_korba_trial",
                        "slope": "contested",
                    },
                    {
                        "text": "Standing among the dusty crowd reminds you whose cold hand first engineered your legend across the Imperium. Dismissing the plaza watch, you stride down to face Reverend Mother Mohiam in her cell.",
                        "next": "b2_mohiam_prison",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Use your unnerving precision to descend straight to the Keep's cells and confront Mohiam before she learns your state.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "Descending the spiral stone without a single missed tread preserves your aura long enough to catch Mohiam unguarded. The old Truthsayer rises stiffly from her iron cot as your shadow fills the grate.",
                        "next": "b2_mohiam_prison",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Before you reach the lower gate, Alia intercepts you with urgent intelligence: Korba is burning Qizarate ledgers in the vestry. Duty drags you sideways into the Council tribunal.",
                        "next": "b2_korba_trial",
                        "slope": "contested",
                    },
                    {
                        "text": "Word that the blind Emperor has vanished below ground sparks wild rumors of your death across the Temple steps, igniting a full schism between Alia's guard and Korba's fanatics.",
                        "next": "b2_qizarate_schism",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_bijaz_riddles",
        "title": "The Songs of Bijaz",
        "prose": (
            "Perched on a low silk cushion inside the Keep's sound-damped interrogation vault, the "
            "Tleilaxu dwarf Bijaz swings his short boots and hums nursery verses thick with double-edged "
            "venom. Trained as a living recorder—and a concealed hypnotic weapon wired for a single "
            "lethal hour—he reels off names of Qizarate traitors with gleeful precision, yet every "
            "stanza circles back to Hayt's resurrected flesh and a whispered promise from Bandalong's "
            "axolotl tanks. Standing rigid beside Paul's stone chair, Hayt stiffens subtly whenever "
            "Bijaz strikes a particular whistling cadence."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_guild_tleilax",
        "ally_npc": "char_duncan",
        "graph_x": 1910,
        "graph_y": -200,
        "options": [
            {
                "text": "Press Bijaz ruthlessly for Korba's full Qizarate conspiracy roster, ignoring his lyrical distractions.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Bijaz obliges with delighted malice, reciting dates, bribes, and Korba's exact blueprint to turn Muad'Dib into a safer dead saint. Armed with iron testimony, you order the Panegyrist dragged before the Council.",
                        "next": "b2_korba_trial",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The dwarf's torrent of names implicates half the Temple hierarchy, sending shockwaves straight through the priesthood before the vault door even opens. Out on the Plaza, rival clerics draw blades.",
                        "next": "b2_qizarate_schism",
                        "slope": "contested",
                    },
                    {
                        "text": "Among Korba's Qizarate co-conspirators, Bijaz slips in one deliberate Sisterhood cipher pointing straight down to the basalt detention cells where Reverend Mother Mohiam waits behind plaz bars.",
                        "next": "b2_mohiam_prison",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Silence Bijaz the instant his humming vibrates against Hayt's conditioning and isolate the ghola.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Your sharp bark cuts off the dwarf's hypnotic phrase mid-syllable; Hayt exhales shakily, realizing how narrow a wire nearly snapped inside his skull. Leaving Bijaz locked tight, you turn to Mohiam's interrogation.",
                        "next": "b2_mohiam_prison",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Halting the dwarf's song keeps Hayt whole for now, yet leaves half the Qizarate traitor list unspoken. Upstairs, Korba's panicked allies spread rumors that the Emperor is hiding treason inside his own guard.",
                        "next": "b2_qizarate_schism",
                        "slope": "contested",
                    },
                    {
                        "text": "Bijaz grins knowingly as guards gag his whistling, having already learned how dearly you value Duncan's shell. Still, his initial depositions give Stilgar enough timber to indict Korba before the Naibs.",
                        "next": "b2_korba_trial",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Match Bijaz's riddles verse for verse, turning his own Tleilaxu irony back onto the conspiracy's cracks.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Delighted by a worthy sparring partner, Bijaz lets slip that the Sisterhood and Tleilaxu already despise each other's aims—giving you fresh leverage as you descend to face Mohiam in prison.",
                        "next": "b2_mohiam_prison",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The word-play exposes Korba as a mere useful fool whom the Tleilaxu intended to discard after the blast. Bijaz willingly signs his mark on the indictment that brings Korba to judgment.",
                        "next": "b2_korba_trial",
                        "slope": "contested",
                    },
                    {
                        "text": "Trading jokes with a Tleilaxu creature while blood still dries in old Arrakeen scandalizes the Fedaykin guards outside the door, fueling the fiery schism ripping through the Qizarate faithful.",
                        "next": "b2_qizarate_schism",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Let Bijaz finish his hidden cadence while watching Hayt's pulse—gambling that exposure will break the trigger early.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "secret": True,
                "reactions": [
                    {
                        "text": "Hayt's metal eyes blaze with sudden agony as buried memories scrape against Tleilaxu compulsion—he does not strike, yet the hairline crack is born. Shaken, you leave him to recover and face the splintering Qizarate.",
                        "next": "b2_qizarate_schism",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The reckless experiment nearly costs your throat; Hayt catches his own lunge against the stone table, whispering hoarsely that the trigger is tied to Chani's death. You stride out to confront Mohiam in cold fury.",
                        "next": "b2_mohiam_prison",
                        "slope": "contested",
                    },
                    {
                        "text": "Bijaz claps in cruel rapture, declaring that the clockwork inside the ghola is now irreversibly wound. Before you can weigh the price, Stilgar summons you to preside over Korba's clamorous trial.",
                        "next": "b2_korba_trial",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_mohiam_prison",
        "title": "The Witch in the Basalt Cell",
        "prose": (
            "Far below the Keep's gilded banqueting floors, Reverend Mother Gaius Helen Mohiam sits "
            "ramrod straight upon a narrow stone bench, her aged hands folded inside black sleeves. "
            "Seized when your lockdown caught her Guild ship in Arrakeen's orbital web, she neither "
            "pleads nor trembles before your seared, sightless sockets. Instead she bargains with icy "
            "Bene Gesserit arithmetic: let the Sisterhood preserve the Atreides genetic line through "
            "Irulan—or even through Alia—and Wallach IX will abandon the plotters. Refuse, and the "
            "breeding program of ten millennia dies in your stubborn pride."
        ),
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Golden_Path",
        "focal_npc": "char_jessica",
        "ally_npc": "char_irulan",
        "graph_x": 2020,
        "graph_y": -360,
        "options": [
            {
                "text": "Reject the breeding ledger flatly, swearing your lineage belongs to Chani and the desert alone.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Mohiam's lips curl in ancient fury as you refuse to sell your blood like stud-stock. Turning from her cell, you receive desperate word from Sietch Tabr: Chani has entered early, perilous labor.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The Truthsayer warns harshly that your desert sentiment will hand the Imperium to Tleilaxu flesh-peddlers instead. Upstairs, Hayt waits in tense stillness, his metal eyes tracking the storm gathering around Sietch Tabr.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "As you walk away, Mohiam calls out your mother Jessica's name—reminding you that defiance of the Sisterhood began with a single woman's love and now ends in Chani's birthing blood.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Offer Mohiam a ruthless counter-bargain: artificial insemination for Irulan in exchange for Chani's safety.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Mohiam recoils in horrified orthodoxy—to the Sisterhood, artificial seed smells of Tleilaxu heresy—yet your calculated cynicism rattles her composure. Before she can counter, a courier bursts in from Sietch Tabr.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Even bargaining in cold blood degrades your Fremen honor in Stilgar's eyes while failing to secure a single day of mercy. Above ground, the ghola Hayt senses the conspiracy's final cue approaching.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Hearing your clinical proposal through the grate, Princess Irulan quietly breaks—realizing she cannot stomach her own Sisters' trade. Outside, Hayt draws near as the crisis pivots toward Sietch Tabr.",
                        "next": "b2_hayt_awakening",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Spare Mohiam's life under guarded exile, denying Alia's bloodthirsty priests the satisfaction of her execution.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": "Mohiam studies your eyeless calm with grudging awe; for once, the Kwisatz Haderach refuses the petty vengeance she expected. Yet your clemency cannot halt the fever already seizing Chani in the deep sietch.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Leaving the old witch breathing infuriates Alia, who mutters that her brother's softness invites knives into the nursery. In the hallway, Hayt struggles against a rising inner tremor tied to your mercy.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Mercy toward Jessica's former teacher leaves an unexpected echo in Mohiam's voice: she whispers a single warning about Tleilaxu contingencies inside Sietch Tabr just before the runner arrives from the desert.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Tell Mohiam plainly that the Sisterhood's breeding plan succeeded too well—and produced something far past their cage.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "For the first time since Caladan's gom jabbar, genuine dread chills Mohiam's bone-thin wrists. Leaving her in the dark, you feel the next generation stirring already inside Sietch Tabr's stone.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Mohiam hisses that your arrogance will shatter humanity just as surely as your Jihad did. Climbing out of the dungeon, you meet Hayt on the wind-swept stair—steel eyes fixed on an approaching reckoning.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Declaring the breeding program obsolete breaks your last tether to Wallach IX—and leaves you wholly dependent on the awakened loyalties of mortal friends as Hayt's hidden programming begins to stir.",
                        "next": "b2_hayt_awakening",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_korba_trial",
        "title": "The Trial of Korba the Panegyrist",
        "prose": (
            "Before the gathered Naibs and Fedaykin elders in the Keep's basalt judgment hall, Korba "
            "stands stripped of his golden Qizarate stole, sweat glistening along his shaved brow. Once "
            "a desert fighter, now a theologian of empire, he pleads with trembling eloquence that he "
            "sought only to preserve Muad'Dib's sacred legend—even if it meant burying the troublesome "
            "flesh of Paul Atreides beneath a cleaner myth. Stilgar sits grim as dry rock beside the "
            "dais while Alia's gaze burns with lethal impatience for the water-knife."
        ),
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_alia",
        "graph_x": 2020,
        "graph_y": -260,
        "options": [
            {
                "text": "Deliver Korba to Stilgar's strict Fremen water-judgment, refusing to sanctify treason with a church trial.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Stilgar strikes his staff once against the flagstones, reclaiming tribal law from gilded theology. As Korba is led out weeping, an urgent thopter lands from Sietch Tabr bearing fateful news of Chani.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The old Fedaykin cheer your verdict, yet Korba's terrified cry—that a dead priest only multiplies martyrs—hangs sourly in the vault. Outside the doors, Hayt watches the triumphant crowd with deep unease.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Honoring desert law binds Stilgar's loyalty tight as braided leather just as you need it most. Moments later, his hand steadies your elbow as word arrives that Chani's birthing hour has begun.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Expose Korba's ledgers publicly to break the priesthood's mystique, then strip him to beggar's exile.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Reading Korba's embezzlements aloud deflates the Qizarate aura faster than any executioner's blade. Denied martyrdom, the disgraced priest slinks out in shame—while Hayt studies your rare restraint with waking wonder.",
                        "next": "b2_hayt_awakening",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Alia flares in cold indignation, protesting that sparing traitors undermines the Regency she will soon inherit. Before the sibling quarrel deepens, a breathless messenger summons you back to Sietch Tabr.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "contested",
                    },
                    {
                        "text": "Turning the courtroom into an accounting audit reminds the whole Imperium that Muad'Dib is a ruler of bone and water, not ink. Yet even mockery cannot delay Chani's terrible hour in the desert.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Call Korba's own Qizarate subordinates as witnesses, forcing the church to dismantle its own conspiracy.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": "Terrified acolytes trip over one another denouncing their master, shattering Qizarate solidarity in a single hour. Hayt leans near your shoulder, murmuring that only one hidden blade remains unmasked in the house.",
                        "next": "b2_hayt_awakening",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The mutual denunciations spiral into venomous theater that delights Alia's darkest instincts while sickening Stilgar. Amid the clamor, a desert runner breaks through the ranks carrying Chani's water-ring.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "contested",
                    },
                    {
                        "text": "Forcing priests to judge priests buys short-lived order while leaving their hunger for a controllable deity wholly intact. Leaving the hall, you feel Hayt's tense shadow matching your blind stride.",
                        "next": "b2_hayt_awakening",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Hand the verdict wholly to Alia so the priesthood learns to fear the blade of her coming Regency.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "LTE",
                "gate_threshold": 0.20,
                "reactions": [
                    {
                        "text": "Alia pronounces Korba's doom with terrifying, theatrical relish, her voice briefly pitching deeper than any girl's throat should reach. Hayt stiffens beside you, sensing the ancestral abyss yawning beneath her robe.",
                        "next": "b2_hayt_awakening",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The Council kneels instantly to St. Alia of the Knife, yet Stilgar's weathered face darkens with unspoken grief. You turn away from the blood-scented hall as urgent cries announce Chani's labor.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "contested",
                    },
                    {
                        "text": "Ceding judgment to your sister secures the throne's iron grip while feeding the very voices threatening to swallow her soul. Even so, time runs dry—the thopter to Sietch Tabr already warms on the roof.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_qizarate_schism",
        "title": "Schism on the Temple Plaza",
        "prose": (
            "Hot afternoon wind whips cinnamon grit across the wide marble of Temple Plaza as two halves "
            "of Muad'Dib's creation square off with drawn steel. On the upper steps stand crimson-robed "
            "Qizarate zealots proclaiming that a blinded Messiah transcends every tribal custom; below "
            "them wait scarred Fedaykin veterans in patched desert robes who still honor the harsh mercy "
            "of Shai-Hulud—that the blind belong to the sand. Alia's personal guard fingers its lasguns "
            "while Stilgar looks to your scarred, sightless brow for a single commanding gesture."
        ),
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_alia",
        "ally_npc": "char_stilgar",
        "graph_x": 2020,
        "graph_y": -160,
        "options": [
            {
                "text": "Affirm the ancient Fremen law aloud before the square—promising the desert will claim you when your duty ends.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "A stunned, weeping hush rolls across the Plaza as old Fedaykin sheathe their crysknives and press fists to brows. Your oath ends the bloodshed—just as a courier brings word of Chani's birthing agony.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Qizarate priests wail in panic at hearing their living deity validate his own departure, clutching at Alia's robes for reassurance. Beside the colonnade, Hayt watches your mortal poise with a strange inner shiver.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Invoking Shai-Hulud's ancient sentence breaks the priesthood's choke-hold over the square while sealing your own final road. Stilgar silently clears a path toward the waiting desert ornithopter.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Order Alia's temple guard to disarm both factions and impose martial curfew across Arrakeen.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Disciplined ranks sweep the marble cleanly, restoring iron silence without a full massacre. Yet Stilgar's shoulders sag at seeing desert men herded like city rabble, and urgent news calls you south to Sietch Tabr.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Curfew locks down the streets while driving Fremen bitterness straight underground. Returning inside the Keep, you find Hayt pacing like a caged blade, his Tleilaxu conditioning humming against the rising pressure.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Alia executes your crackdown with frightening efficiency, her eyes bright as cut obsidian. Watching her savor obedience, Hayt whispers grimly that the empire's fever has finally reached its crest.",
                        "next": "b2_hayt_awakening",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Step down between the drawn blades unarmed, reminding veterans and priests alike of the blood they shed together.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": "No man on Arrakis dares cut down an unarmed, sightless Muad'Dib. Shame washes over both lines; weapons dip toward the dust just before an emergency flare streaks up from the southern desert.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your gamble stops a riot yet terrifies Alia and Stilgar alike—who now realize you no longer guard your own pulse. Back inside the shade, Hayt catches your elbow with startling, familiar urgency.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Walking naked into the gap between fanatics proves you still breathe outside the statue they carved for you. Yet Chani's faint voice calls louder than any crowd from the stone vaults of Sietch Tabr.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Dissolve the Qizarate's militant missionary arm on the spot, returning spiritual stewardship to the desert Naibs.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "Your thunderous decree tears the golden chain off Arrakeen's neck; Fedaykin roar in fierce vindication while stunned clerics scatter. Hayt inclines his head, recognizing at last the Duke Duncan Idaho died serving.",
                        "next": "b2_hayt_awakening",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Stripping the church's legions wins the square at the price of a hundred desperate zealots fleeing into the warrens. Before their plots can ripen, Chani's urgent summons pulls you back to the sietch.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "contested",
                    },
                    {
                        "text": "Breaking the Qizarate war-arm leaves Alia gripping an empty scepter—and drives her even closer to Hayt's steadying presence as the final trap closes around your house.",
                        "next": "b2_hayt_awakening",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
]
