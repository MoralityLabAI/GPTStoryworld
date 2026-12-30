#!/usr/bin/env python3
"""Book II (Dune Messiah) · Arc 03: Otheym's Dying House, Bijaz, Farok's Blind Son & Scytale as Lichna."""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b2_a03_e01",
        "title": "The Alley of Water-Sellers",
        "prose": (
            '"Empires rot first in the alleys where their earliest soldiers retire to count what victory '
            'cost them." —From "The Analysis of History: Muad\'Dib" by Bronso of Ix. Beneath the shadow '
            'of your basalt Keep, Arrakeen\'s old mud-brick quarter smells of burned spice-chaff, damp '
            'catchbasin lime, and the sweet incense of Qizarate begging shrines. Dressed in an unbadged '
            'desert jubba, you pause beside Stilgar where two narrow lanes converge toward the warrens of '
            'your retired Fedaykin veterans. Every shuttered roof watches your stride.'
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Dismiss the trailing Qizarate escort and enter the warren with Stilgar alone as simple sietch brothers.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar exhales with quiet relief as the robed priests fall back behind the market arch. Two scarred veterans lounging by a dry cistern straighten and press dusty knuckles to their brows in the old desert salute.",
                        "next": "b2_a03_e09",
                    },
                    {
                        "text": "A Qizarate warden protests in shrill High Galach that imperial blood cannot walk unwarded, drawing angry stares from mud-brick balconies before Stilgar silences him with one lethal hand on his crysknife.",
                        "next": "b2_a03_e10",
                    },
                    {
                        "text": "Even stripped of banners, your footsteps clear the lane too swiftly; the slum's silence is not old sietch reverence, but the practiced hush of men rehearsing an ambush behind barred doors.",
                        "next": "b2_a03_e11",
                    },
                ],
            },
            {
                "text": "Keep a discreet perimeter of uniformed imperial guards on the surrounding wind-catchers to map who flees.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "From the shadowed rooftops your spotters log three courier boys bolting toward the spice-merchants' square, sketching an unmistakable conspiracy spiderweb across the old Fedaykin district within five minutes.",
                        "next": "b2_a03_e10",
                    },
                    {
                        "text": "Iron-shod imperial boots scrape across mud plaster overhead, souring the lane instantly. Stilgar's jaw hardens as old comrades spit into the gutter rather than meet their Emperor's guarded eyes.",
                        "next": "b2_a03_e11",
                    },
                    {
                        "text": "Hayt observes from the arch below that your rooftop sentries expose only low couriers while whoever truly directs the old quarter watches calmly from a shuttered room already behind your guard line.",
                        "next": "b2_a03_e09",
                    },
                ],
            },
            {
                "text": "Stop at the dry water-seller's stall and pay the ancient desert water-toll before asking for Otheym's lane.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The toothless peddler weighs your tiny metal drachm ring, recognizes the clean Tabr seal-knot, and mutters that Farok's courtyard holds strange off-world guests tonight before pointing west.",
                        "next": "b2_a03_e11",
                    },
                    {
                        "text": "Your coin clinks awkwardly against cheap plasti-brass bazaar tokens, reminding everyone watching that imperial minting has already drowned the stern water-measure of the deep bled in soft gilded tribute.",
                        "next": "b2_a03_e09",
                    },
                    {
                        "text": "Beneath his ragged hood the water-seller's eyes never blink once as you speak, leaving a cold prickle along your spine that the Guild's hired eyes have bought even the beggars here.",
                        "next": "b2_a03_e10",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the wind-scoured dust ridges and boot-heel patterns along the flagstones to trace hidden traffic.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your eye separates native sand-walk heel prints from the heavy, flat-footed pace of off-world crates hauled into Otheym's street before dawn, letting Stilgar seal the northern bolt-hole silently.",
                        "next": "b2_a03_e09",
                    },
                    {
                        "text": "The dust confirms a wheeled cart passed through with leaden axle weight, yet fresh water spilled from an overflowing city qanat has washed out the return trail before the third corner.",
                        "next": "b2_a03_e10",
                    },
                    {
                        "text": "Stilgar bends beside you and catches the same alien stride-length in the grit—realizing with bitter shock that veterans who once fought Sardaukar beside him are now sheltering off-world assassins.",
                        "next": "b2_a03_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e02",
        "title": "Farok's Blue-Tinted Courtyard",
        "prose": (
            "Inside the sun-baked walls of Bashar Farok's compound, a single imported fern drinks from a "
            "sweating brass basin—an obscene luxury by old sietch measure. Farok, who led your Ninth "
            "Legion across three burning systems, sits cross-legged on faded blue silk cleaning a Maula "
            "pistol he no longer needs. Beside the doorway lingers a slender, mild-faced youth in a "
            "messenger's cloak whose posture seems subtly poured rather than grown. The courtyard air "
            "tastes of damp moss, stale melange, and unspoken betrayal."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Greet Farok by his desert campaign name and ask why a Fedaykin bashar keeps a weeping off-world fern.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farok's fingers freeze over the oiled spring; shame and old pride flicker across his weathered cheeks as he confesses the fern reminds him of worlds his legion turned to ash.",
                        "next": "b2_a03_e10",
                    },
                    {
                        "text": "Farok laughs without warmth and splashes a drop of basin water onto the dry flagstones, daring you to judge a man who learned wastefulness directly from Muad'Dib's golden palace.",
                        "next": "b2_a03_e11",
                    },
                    {
                        "text": "While Farok's voice rises in wounded defiance, the mild-faced messenger by the gate never shifts his gaze from your throat, measuring your reaction speed with clinical Tleilaxu stillness.",
                        "next": "b2_a03_e12",
                    },
                ],
            },
            {
                "text": "Ignore the veteran's posture and press the silent messenger sharply about who pays his guild-seal passage.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The messenger bows with practiced merchant humility, offering forged CHOAM spice-factor tallies whose ink-date misses the Arrakeen equinox by two days—a deliberate breadcrumb dropped for your inspection.",
                        "next": "b2_a03_e11",
                    },
                    {
                        "text": "Farok slams his pistol onto the rug and rises between you and his guest, invoking the sacred desert law of hospitality to rebuke an Emperor who interrogates guests beneath his roof.",
                        "next": "b2_a03_e12",
                    },
                    {
                        "text": "A faint tremor ripples along the messenger's jawline as he answers, revealing neither fear nor loyalty—only the amused poise of a Face Dancer testing how closely Muad'Dib still looks.",
                        "next": "b2_a03_e10",
                    },
                ],
            },
            {
                "text": "Speak softly of the dead of the Ninth Legion and offer imperial pension water to Farok's household.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Something tight unwinds in Farok's shoulders; he lowers his head toward the carpet and admits that Otheym sent word from the lower warren begging for one honest talk before fever takes him.",
                        "next": "b2_a03_e12",
                    },
                    {
                        "text": "Farok rejects the pension with quiet contempt, saying no bucket of imperial water can buy back the desert men who forgot how to die clean once they tasted looted seas.",
                        "next": "b2_a03_e10",
                    },
                    {
                        "text": "Stilgar notes under his breath that your mercy buys Farok's tears yet hardens the stranger beside the arch, who already knows guilt makes a sovereign easier to trap.",
                        "next": "b2_a03_e11",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-index the messenger's micro-expressions, damp collar salt, and Farok's glances to expose the cell structure.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Within three breaths your Mentat lattice locks into place: the youth is neither Fremen nor courier, his uncalloused palms smell of tank-gel, and Farok himself knows only half the plot.",
                        "next": "b2_a03_e10",
                    },
                    {
                        "text": "The stranger catches your sudden analytical focus and shifts his breathing rhythm instantaneously, blurring his muscular tells like water closing over a dropped stone while Farok watches in confusion.",
                        "next": "b2_a03_e11",
                    },
                    {
                        "text": "Your deduction reveals a chilling second layer: Scytale wanted this courtyard found, using Farok's grief as a lantern to draw your feet straight toward Otheym's prepared street.",
                        "next": "b2_a03_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e03",
        "title": "The Boy Who Drowned in Light",
        "prose": (
            "Farok pulls aside a woven curtain to reveal an inner alcove kept cool by wet clay jars. "
            "There sits his young son, eyes reduced to smooth white scar tissue where an enemy stone "
            "burner flashed across an off-world beach during the Jihad. The boy turns his face toward "
            "the sound of your robes with unnerving calm, rolling coarse salt crystals between his "
            "fingers. 'My father brought back silver from the stars,' he whispers, 'and left my sight "
            "floating on water that never ended.'"
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Kneel beside the blind boy and touch his scarred temples without invoking the majesty of the throne.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The boy lays his small salt-dusted palm over your knuckles and asks softly whether Muad'Dib also fears waking up in a brightness that burns away every familiar face.",
                        "next": "b2_a03_e11",
                    },
                    {
                        "text": "Farok stiffens behind the curtain, resenting a conqueror's tender gesture twelve years too late, while Stilgar averts his eyes from a wound no desert chant can close.",
                        "next": "b2_a03_e12",
                    },
                    {
                        "text": "As your fingers brush his smooth lids, a cold shard of prescience jolts your optic nerves—not his past flash, but your own eyes smoking in an alley not two nights ahead.",
                        "next": "b2_a03_e13",
                    },
                ],
            },
            {
                "text": "Promise the boy Tleilaxu replacement eyes from the imperial treasury so he may see Arrakis green.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farok's gaze flickers with sudden, bitter calculation at the mention of Tleilaxu metal eyes, confirming how deeply Bene Tleilax emissaries have already traded promises through the veteran quarters.",
                        "next": "b2_a03_e12",
                    },
                    {
                        "text": "The boy shakes his head firmly, whispering that metal eyes belong to slavers and machines, and that he would rather keep his last living blue horizon behind clean dark lids.",
                        "next": "b2_a03_e13",
                    },
                    {
                        "text": "Stilgar murmurs the ancient desert injunction that the blind belong to Shai-Hulud, exposing the raw fault-line between your compassionate imperial offer and the merciless water-code that crowned you.",
                        "next": "b2_a03_e11",
                    },
                ],
            },
            {
                "text": "Ask the youth to describe the exact flash that blinded him so you can judge the weapon's lineage.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "He recounts the low hum beneath wet sand and the purple glare that peeled skin from bone, giving you the precise metallurgical signature of an illicit atomic stone burner.",
                        "next": "b2_a03_e13",
                    },
                    {
                        "text": "Farok's voice cracks with fury as he orders his son silent, accusing you of treating a ruined child like a battlefield intelligence dossier while the Jihad keeps chewing through Fremen sons.",
                        "next": "b2_a03_e11",
                    },
                    {
                        "text": "Listening to his quiet recital, you realize your prescience never showed this boy's face during the conquest—proving how neatly grand oracular timelines erase the individual casualties beneath their arches.",
                        "next": "b2_a03_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e04",
        "title": "Salt Memory of an Off-World Sea",
        "prose": (
            "Farok's blind son tilts his chin toward the courtyard breeze, recalling how his father "
            "waded knee-deep into a living ocean without a stillsuit while whole legions stared in "
            "religious dread at water vast enough to drown a planet. Hayt stands motionless beneath the "
            "lintel, his Tleilaxu silver eyes reflecting the trembling blue water in the brass urn. "
            "'A desert man who touches an ocean,' the ghola murmurs, 'never truly returns to the dune. "
            "He carries a rival god inside his thirst.'"
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Answer Hayt by recalling Caladan's thunderous surf and confess how ocean memory still haunts your palace.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For an instant Hayt's polished steel eyes dilate strangely as the word Caladan strikes an unmapped nerve inside his ghola flesh, waking a faint phantom tremor in his sword hand.",
                        "next": "b2_a03_e12",
                    },
                    {
                        "text": "Stilgar frowns beside the clay jars, troubled to hear his Mahdi speak of Caladan's wasteful rain with longing while old desert men struggle to remember the discipline of the deep erg.",
                        "next": "b2_a03_e13",
                    },
                    {
                        "text": "Hayt recovers his Mentat composure with suspicious speed, noting that nostalgia for lost worlds is the exact crack through which Bene Tleilax craftsmen slip their deadliest counterfeit gifts.",
                        "next": "b2_a03_e14",
                    },
                ],
            },
            {
                "text": "Rebuke the romance of wet worlds and affirm that only Arrakis's harsh thirst forges enduring men.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's chin lifts in fierce agreement, and even Farok bows slightly toward the dry hearth—reminded why desert survival once burned cleaner than every conquered paradise across the Imperium.",
                        "next": "b2_a03_e13",
                    },
                    {
                        "text": "The blind boy lowers his salt crystals in quiet disappointment, whispering that hardness sounds noble only to men whose eyes were never boiled away in defense of a prophet's banner.",
                        "next": "b2_a03_e14",
                    },
                    {
                        "text": "Hayt smiles with dry Zensunni irony, pointing out that your own ecological qanats are steadily killing the very desert whose stern purity you invoke to silence grieving veterans.",
                        "next": "b2_a03_e12",
                    },
                ],
            },
            {
                "text": "Question Hayt closely on why the Tleilaxu taught a resurrected swordsman to speak in Zensunni riddles.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt meets your gaze evenly, admitting his masters built him to philosophize until his target doubts his own foundations—and that warning you of the trap is somehow part of the trap.",
                        "next": "b2_a03_e14",
                    },
                    {
                        "text": "Your sharp tone turns the courtyard chilly; Stilgar rests a hand on his waist-sash, still unable to look upon Duncan Idaho's resurrected face without smelling the axolotl vats.",
                        "next": "b2_a03_e12",
                    },
                    {
                        "text": "Between syllables Hayt's fingers tap a faint Caladanian fencing cadence against his thigh—evidence that buried beneath his Tleilaxu conditioning, the original Duncan watches both of you.",
                        "next": "b2_a03_e13",
                    },
                ],
            },
            {
                "text": "[MENTAT] Dissect Hayt's ocean metaphor against Farok's ledger to uncover why the Jihad veterans broke faith.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your calculation strips the sentiment bare: seeing unbounded water shattered the Fremen scarcity-myth, turning fanatical Fedaykin into bitter mercenaries ripe for Scytale's ideological harvest.",
                        "next": "b2_a03_e12",
                    },
                    {
                        "text": "Hayt nods with cool respect at your deduction yet counters that knowing the sociological disease offers no cure when the physician himself sits atop the throne that spreads the fever.",
                        "next": "b2_a03_e13",
                    },
                    {
                        "text": "Farok overhears the clinical cadence of your analysis and goes pale, realizing Muad'Dib views even his son's ruined eyes as variables inside an imperial stability equation.",
                        "next": "b2_a03_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e05",
        "title": "Scytale's Borrowed Skin",
        "prose": (
            '"Beware the mirror that learns your limp before it copies your smile." —From "Zensunni '
            'Notes on the Tleilaxu." Beyond Farok\'s shuttered back passage, a lantern flickers across '
            'cracked plaster where the mild-faced courier has slipped out of sight. Pressing your eye '
            'to a cedar vent slat, you catch a sickening quiet—the soft wet pop of cartilage '
            'unlocking. Before your breath finishes, the stranger\'s jaw narrows, freckles bloom across '
            'pale cheekbones, and Otheym\'s missing daughter Lichna fastens a stolen kerchief over her hair.'
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Weirding",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Burst through the cedar door immediately and pin the Face Dancer before the disguise settles.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Wood splinters inward under your shoulder, yet Scytale already rolls backward through an ash-chute like liquid mercury, dropping only a single silver water-ring bearing Lichna's genuine mark.",
                        "next": "b2_a03_e13",
                    },
                    {
                        "text": "Your sudden strike collides with two startled Fremen servants entering the hall, granting the shapeshifter the three heartbeats needed to melt seamlessly into the crowded bazaar outside.",
                        "next": "b2_a03_e14",
                    },
                    {
                        "text": "Even as the Face Dancer slips into the dark, he turns Lichna's weeping eyes back over his shoulder—proving he meant you to witness the mask so dread would guide your next step.",
                        "next": "b2_a03_e15",
                    },
                ],
            },
            {
                "text": "Remain motionless behind the vent slat and watch where the counterfeit Lichna carries her stolen tokens.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Holding your pulse down to forty beats, you see Scytale check a hidden vial beneath his sleeve and slip out the southern postern straight toward Otheym's fever-stricken house.",
                        "next": "b2_a03_e14",
                    },
                    {
                        "text": "Waiting costs you the chance to seize him unguarded; by the time you circle back through the courtyard, Hayt warns grimly that an unchained Face Dancer inside Arrakeen doubles every threat.",
                        "next": "b2_a03_e15",
                    },
                    {
                        "text": "As the counterfeit girl touches her own newly formed throat, you realize with icy nausea that the real Lichna must already lie cold in some Tleilaxu cellar to supply so exact a copy.",
                        "next": "b2_a03_e13",
                    },
                ],
            },
            {
                "text": "Signal Hayt silently to intercept the postern lane and test whether Tleilaxu kinship binds his hand.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt darts down the brick alley with effortless swordmaster economy, cornering the girl long enough to force her cloak back and verify the chalk-white Tleilaxu scar behind her ear.",
                        "next": "b2_a03_e15",
                    },
                    {
                        "text": "Hayt halts half a pace short of striking when Scytale whispers a single gutter-Tleilaxu syllable, exposing a terrifying mechanical hesitation buried deep inside the ghola's nervous system.",
                        "next": "b2_a03_e13",
                    },
                    {
                        "text": "Watching Hayt hesitate confirms your darkest calculus: the conspiracy did not send one assassin into Arrakeen, but nested keys designed to turn your own dead friend into the final blade.",
                        "next": "b2_a03_e14",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Slide through the latch without a sound and strike the Face Dancer's brachial nerve mid-shift.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your prana-bindu sprint crosses four meters before the lantern wick steadies; your knuckle jars his shoulder plexus, leaving half his face frozen in grotesque gray wax as he flees into the drain.",
                        "next": "b2_a03_e13",
                    },
                    {
                        "text": "Scytale absorbs your strike by dislocating his own collarbone voluntarily, sliding out of your grip like oiled eels while hissing that no blade can halt what already ticks beneath Otheym's street.",
                        "next": "b2_a03_e14",
                    },
                    {
                        "text": "A smear of synthetic skin-oil clings to your sleeve; when Hayt sniffs it calmly, his metal eyes betray a chilling familiarity with the exact nutrient broth used in Tleilaxu metamorphosis chambers.",
                        "next": "b2_a03_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e06",
        "title": "The Stolen Girl at the Gate",
        "prose": (
            "At the iron turnstile dividing the old quarter from the Keep's terraced approach, a young "
            "woman in frayed sietch linen begs the guards to let her reach Muad'Dib. She bears "
            "Otheym's worn Fedaykin water-rings and sobs that her father lies dying with treasonous "
            "names burning on his tongue. Her Arrakeen vowel-clip is flawless, her dust-streaked "
            "cheeks glistening with real salt tears—yet when Stilgar grips her wrist, her pulse stays "
            "as cool and metronomic as a Guild chronometer."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Play along with her plea and promise to visit Otheym's house personally at sunset without revealing your doubt.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The counterfeit Lichna presses her forehead to the flagstones in theatrical gratitude, unwittingly confirming by her sudden ease of breath that the conspirators require your presence at Otheym's threshold.",
                        "next": "b2_a03_e14",
                    },
                    {
                        "text": "Stilgar catches your elbow as she departs, arguing fiercely that walking knowingly into a bait-snare beneath the Guild's blind haze risks the entire Imperium on one man's stubbornness.",
                        "next": "b2_a03_e15",
                    },
                    {
                        "text": "As she turns the corner, you glimpse why the snare holds such strange pull: avoiding Otheym's house opens darker timeline branches where Chani's death arrives in slower, crueler agony.",
                        "next": "b2_a03_e16",
                    },
                ],
            },
            {
                "text": "Test her in archaic southern sietch cant that only Otheym's real blood-daughter could answer naturally.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "She answers the first two idioms impeccably, then hesitates a quarter-beat on the Tabr salt-blessing—a microscopic fracture that makes Stilgar's knuckles turn white around his hilt.",
                        "next": "b2_a03_e15",
                    },
                    {
                        "text": "Her tearful eyes widen with practiced innocence as she blames city schooling for dulling her mother-tongue, winning murmurs of sympathy from two young palace guards who never knew the deep bled.",
                        "next": "b2_a03_e16",
                    },
                    {
                        "text": "The ease with which she mimics Lichna's childhood idioms chills your blood: before taking the girl's face, the Tleilaxu must have extracted every living memory from her tongue.",
                        "next": "b2_a03_e14",
                    },
                ],
            },
            {
                "text": "Order the guards to detain her discreetly for questioning under Reverend Mother scrutiny inside the Keep.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Before your halberdiers can lock elbows, she hurls a smoke-pellet of ground spice-ash into the turnstile and vanishes into the pilgrim crush, leaving Otheym's authentic water-rings scattered on stone.",
                        "next": "b2_a03_e16",
                    },
                    {
                        "text": "Bystanders watching an imperial guard snatch a weeping Fedaykin daughter erupt into furious shouts against Qizarate tyranny, forcing Stilgar to spend precious minutes calming the riotous lane.",
                        "next": "b2_a03_e14",
                    },
                    {
                        "text": "Picking up Otheym's dropped rings, you notice fresh acid-etching inside the band—a dying veteran's secret warning that his house has already been boarded by an impostor.",
                        "next": "b2_a03_e15",
                    },
                ],
            },
            {
                "text": "[MENTAT] Measure the phase-lag between her tear secretion, carotid pulse, and speech cadence to lock her identity.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Every autonomic marker screams biological artifice: her tears flow without sympathetic adrenaline spike, confirming beyond doubt that Face Dancer Scytale stands three paces from your chest.",
                        "next": "b2_a03_e14",
                    },
                    {
                        "text": "Even as you complete the audit, Scytale catches your eye with a flicker of pure theatrical delight—letting you know the Tleilaxu anticipated a Mentat Emperor and built a deeper trap beneath the mask.",
                        "next": "b2_a03_e15",
                    },
                    {
                        "text": "Your cool precision unsettles Stilgar more than the spy does; he realizes Muad'Dib no longer greets a veteran's crying daughter with a human heart, only with a calculator's cold sieve.",
                        "next": "b2_a03_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e07",
        "title": "Hayt's Metallic Vigil",
        "prose": (
            "Above the crowded roofs of the Old Quarter, dry afternoon wind scours a crumbling watch "
            "terrace where Hayt balances an unmounted crysknife across his open palm. His faceted "
            "Tleilaxu eyes gleam like dark mercury as he studies the street map of Otheym's warren "
            "chalked on a slate tile. 'They gave me a Mentat's discipline and a dead man's scars,' "
            "he says without looking up. 'Tell me, Atreides: if I find the trap waiting below, whose "
            "orders am I obeying?'"
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Draw your own blade and spar three swift passes to test whether Duncan's true reflexes live inside Hayt.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your steel chimes three times in blinding sequence; Hayt parries with the exact low Caladanian wrist-hook Duncan taught you at twelve, then freezes in bewildered silence at his own muscle memory.",
                        "next": "b2_a03_e15",
                    },
                    {
                        "text": "Hayt refuses to step inside your guard, backing away with icy Mentat restraint and warning that emotional nostalgia is precisely how targets lower their shields before a ghola assassin.",
                        "next": "b2_a03_e16",
                    },
                    {
                        "text": "Alia watches from the stair-landing in troubled fascination, whispering afterward that the blade remembered Duncan Idaho faster than the mind—meaning his awakening will require unbearable grief.",
                        "next": "b2_a03_e09",
                    },
                ],
            },
            {
                "text": "Treat Hayt purely as a Mentat instrument and assign him to audit the Guild blind spot over Otheym's alley.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt accepts the slate with crisp professionalism, mapping three probable trajectories where Navigator Edric's spice-fog conceals a single high-energy device smuggled past the spaceport walls.",
                        "next": "b2_a03_e16",
                    },
                    {
                        "text": "His silver eyes cool further as he complies, remarking dryly that an Emperor who handles friends like calculating engines soon finds himself surrounded only by engines waiting to misfire.",
                        "next": "b2_a03_e09",
                    },
                    {
                        "text": "Alia's silent gaze pierces your shoulder; she senses you are keeping Hayt at arm's length less to protect the throne than to shield yourself from loving a dead friend twice.",
                        "next": "b2_a03_e15",
                    },
                ],
            },
            {
                "text": "Tell Hayt bluntly that you expect the Tleilaxu built him to kill you, yet keep him at your side anyway.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A sharp, almost human laugh escapes the ghola's throat; your brutal candor breaks through his rehearsed dialectic and earns a fierce pledge to watch your flank down in Otheym's lane.",
                        "next": "b2_a03_e09",
                    },
                    {
                        "text": "Hayt clenches his fingers around the crysknife handle until his knuckles pale, asking what madness drives a prescient monarch to keep a primed dagger warming beside his own heart.",
                        "next": "b2_a03_e15",
                    },
                    {
                        "text": "In the quiet after your words, you glimpse the cruelest paradox of all: only by letting the Tleilaxu weapon reach full tension can Duncan Idaho shatter his creators' cage.",
                        "next": "b2_a03_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e08",
        "title": "Whisper of the Blinded Legion",
        "prose": (
            "As dusk pools violet inside the sunken cistern court, a dozen maimed Fedaykin veterans "
            "huddle around a low brazier of creosote twigs. One holds a silver-rimmed badge from the "
            "storming of Arrakeen; another taps a prosthetic leg bought with Qizarate spoils. When "
            "your shadow crosses the steps, their bitter songs die. A scarred sergeant steps forward "
            "and presses an oil-stained parchment carrying Otheym's private desert cipher into your palm: "
            "'Come before moonrise, Usul. The priests have already bought the alley.'"
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Sit beside their brazier and recite the desert litany for fallen brothers before reading Otheym's note.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Rough voices join yours line by line until old tears cut tracks through city grime; the scarred sergeant whispers that a dwarf carrying strange verses arrived at Otheym's cellar at noon.",
                        "next": "b2_a03_e16",
                    },
                    {
                        "text": "Two bitter younger veterans refuse to kneel, muttering that prayers cost an Emperor no water while Korba's Qizarate tax-collectors strip their families of ancient sietch land rights.",
                        "next": "b2_a03_e09",
                    },
                    {
                        "text": "Reading the cipher by ember-light, you spot one inverted stroke in Otheym's seal—not a careless fever tremor, but a veteran's quiet distress code signaling enemy ears inside his house.",
                        "next": "b2_a03_e10",
                    },
                ],
            },
            {
                "text": "Demand the names of every Qizarate priest who visited the cistern court and promise swift imperial purge.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Frightened by the sudden imperial steel in your voice, the veterans blurt out two lesser shrine wardens working under Korba's secretariat who hired off-world porters yesterday.",
                        "next": "b2_a03_e09",
                    },
                    {
                        "text": "The circle closes inward like desert thorns against wind; the sergeant spits beside the embers and mutters that Muad'Dib now speaks with the exact cold snarl of a Harkonnen bailiff.",
                        "next": "b2_a03_e10",
                    },
                    {
                        "text": "Stilgar notices a hooded beggar slip up the back cistern stair while you shout, realizing your anger just gave the conspiracy's lookout a clean timetable of your approach.",
                        "next": "b2_a03_e16",
                    },
                ],
            },
            {
                "text": "Inspect the oil-stained cipher quietly and send Stilgar's scout back to verify Otheym's water-seals.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's runner returns within minutes confirming Otheym's inner moisture locks were pried open from outside two nights ago, corroborating your suspicion of Tleilaxu infiltration.",
                        "next": "b2_a03_e10",
                    },
                    {
                        "text": "The veterans mistake your caution for imperial cowardice, muttering behind their sleeves that Usul once rode worms into storm walls without needing scouts to taste a dying friend's doorway.",
                        "next": "b2_a03_e16",
                    },
                    {
                        "text": "When you rub the parchment's waxed corner between thumb and finger, faint traces of Ixian insulating resin smear onto your skin—the unmistakable chemical tang of smuggled heavy ordnance.",
                        "next": "b2_a03_e09",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Walk the cistern rim silently and read the dry wind-scents rising from Otheym's lower quarter.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Above woodsmoke and stale spice-beer, your desert nostrils catch hot ozone and wet off-world fungus—pinpointing both Otheym's fever chamber and a shielded power-cell hidden two alleys east.",
                        "next": "b2_a03_e16",
                    },
                    {
                        "text": "City sewage and damp qanat vapor tangle the thermal drift before you can triangulate the cellar, reminding you how swiftly greening Arrakeen blinds the senses that once ruled the open dunes.",
                        "next": "b2_a03_e09",
                    },
                    {
                        "text": "The scarred veterans watch you read the wind like a wild desert naib and fall suddenly hushed—remembering for one piercing moment the fierce youth they loved before the golden throne consumed him.",
                        "next": "b2_a03_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e09",
        "title": "Threshold of the Dying Fedaykin",
        "prose": (
            '"A warrior survives ten thousand blades only to drown at home in one drop of alien fever." '
            '—From "The Fedaykin Elegies." You duck beneath the low cracked lintel of Otheym\'s house '
            'in Arrakeen\'s slum quarter. Inside, heavy sietch hangings muffle the city\'s evening clamor, '
            'holding the sharp scent of roasted melange coffee against the sour medicinal oil of an '
            'off-world parasite wasting a desert fighter\'s lungs. Stilgar guards the outer latch while '
            'blue dusk bleeds through a narrow arrow-slit above the courtyard.'
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Unseal your stillsuit collar in the old guest gesture and cross directly to Otheym's low sick-pallet.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Otheym's sunken eyes brighten beneath his damp forehead cloth; seeing you enter without imperial armor restores the old desert bond before a single bitter word is spoken.",
                        "next": "b2_a03_e17",
                    },
                    {
                        "text": "Stilgar hisses softly from the doorway as you drop your guard, his own palm clamped tight over his crysknife while shadows shift suspiciously behind the kitchen curtain.",
                        "next": "b2_a03_e18",
                    },
                    {
                        "text": "Across the room the young woman tending the brazier lowers her eyes too smoothly—a practiced servant's bow wholly unlike the blunt Fremen girl Otheym raised in Sietch Tabr.",
                        "next": "b2_a03_e19",
                    },
                ],
            },
            {
                "text": "Sweep the mud-brick vestibule first, checking the ceiling beams and alcove hangings for concealed observers.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your swift glance catches fresh plaster dust below the roof vent and a small pair of gilded slippers peeking beneath the spice-chest curtain, denying the ambush its first surprise.",
                        "next": "b2_a03_e18",
                    },
                    {
                        "text": "Otheym coughs weakly from his rugs and asks with wounded irony whether Muad'Dib now inspects a dying Fedaykin's bedroom as though it were a Harkonnen snare.",
                        "next": "b2_a03_e19",
                    },
                    {
                        "text": "Every hidden corner you clear feels suspiciously staged, as if whoever owns this trap wants your eyes fixed on the hangings while the true engine waits beneath the street outside.",
                        "next": "b2_a03_e17",
                    },
                ],
            },
            {
                "text": "Whisper Chani's name as you enter and offer the spice-salve she prepared at Sietch Tabr for lung-rot.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "At the mention of Chani and pure desert salve, Otheym's trembling hand clutches the vial like water in the erg, thanking you for remembering the people before the priesthood.",
                        "next": "b2_a03_e19",
                    },
                    {
                        "text": "The girl beside the brazier intercepts the jar with smooth haste, insisting off-world healers forbid raw spice mixtures—an excuse that makes Stilgar's eyes narrow to razor slits.",
                        "next": "b2_a03_e17",
                    },
                    {
                        "text": "Even as Otheym breathes Chani's salve, his fevered eyes flick nervously toward the curtained alcove, pleading silently that you not trust the walls surrounding his bed.",
                        "next": "b2_a03_e18",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Taste the room's moisture balance and airflow to read how many lungs breathe behind the hangings.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through the damp spice-steam your desert senses isolate three distinct respiratory signatures: Otheym's ragged rasp, a dwarf's shallow bird-breath behind the screen, and an unnaturally slow pulse by the hearth.",
                        "next": "b2_a03_e17",
                    },
                    {
                        "text": "The air carries far too much raw city humidity for a true Fremen house; someone left the outer trapdoor cracked deliberately, venting sound straight out to listeners in the lane.",
                        "next": "b2_a03_e18",
                    },
                    {
                        "text": "You also detect a fourth faint chemical tang beneath the floorboards—ozone and heavy mineral shielding that has nothing to do with sickroom medicine and everything to do with atomic light.",
                        "next": "b2_a03_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e10",
        "title": "The Fever of Twelve Worlds",
        "prose": (
            "Otheym props himself up on frayed Tabr carpets, his once-iron forearms mottled gray by "
            "wet-world spores contracted during your Jihad's conquest of jungle planets. When he "
            "coughs into a linen square, flecks of dark blood darken the weave. 'We gave you an "
            "empire, Usul,' he rasps, his blue-within-blue eyes burning with fever and sorrow. 'Now "
            "Korba's fat priests sell pieces of your robe while the men who bled for you rot in "
            "slums. Listen before my water goes to the worms.'"
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Grip Otheym's mottled wrist and swear by the desert water-bond that his truth will outlive the priests.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A tear breaks free down Otheym's sunken cheek—precious moisture spent freely—as he leans close and confesses that Qizarate plotters met off-world agents beneath the Temple's spice cellars.",
                        "next": "b2_a03_e18",
                    },
                    {
                        "text": "Otheym pulls back in sudden coughing agony, gasping that oaths from a golden throne weigh less than dust unless Muad'Dib dares break his own priesthood before nightfall.",
                        "next": "b2_a03_e19",
                    },
                    {
                        "text": "Touching his fevered pulse, you feel the unmistakable chemical sting of a slow Tleilaxu accelerating toxin layered atop his jungle parasite—someone hurried his dying to fit tonight's timetable.",
                        "next": "b2_a03_e20",
                    },
                ],
            },
            {
                "text": "Press Otheym calmly for hard names, dates, and vault seals rather than grieving over the Jihad's ruin.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Discipline snaps back into the old Fedaykin's posture; ignoring his wheezing chest, he rattles off three Qizarate courier houses and insists his Tleilaxu dwarf holds every cipher verbatim.",
                        "next": "b2_a03_e19",
                    },
                    {
                        "text": "Stilgar winces at your dry interrogator's tone, watching Otheym shrink into his pillows as if the last remnant of young Usul just vanished behind the imperial mask.",
                        "next": "b2_a03_e20",
                    },
                    {
                        "text": "Hayt observes silently from the threshold that Otheym's facts are genuine—yet the frantic urgency pushing him to hand over his dwarf smells unmistakably of planted Tleilaxu coaching.",
                        "next": "b2_a03_e18",
                    },
                ],
            },
            {
                "text": "Acknowledge aloud that the Jihad escaped even Muad'Dib's reins and accept his anger without defense.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your stark humility stuns the sickroom into utter stillness; Otheym reaches out to steady your forearm, whispering that only a man still human enough to grieve deserves the truth.",
                        "next": "b2_a03_e20",
                    },
                    {
                        "text": "Stilgar mutters uneasily behind you, fearful that letting a dying soldier hear the Mahdi admit helplessness will shatter the final pillar holding Arrakeen from civil slaughter.",
                        "next": "b2_a03_e18",
                    },
                    {
                        "text": "Behind the brass coffee tray, false Lichna's lips tighten with fleeting irritation—your honest repentance threatens to win Otheym's full warning before her dwarf can redirect your attention.",
                        "next": "b2_a03_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Apply prana-bindu pressure to Otheym's thoracic nerve to clear his lungs and isolate the toxin.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Two swift finger-presses open his knotted diaphragm; breathing clear for the first time in weeks, Otheym whispers urgently that his daughter was replaced before his eyes and begs you to watch the street.",
                        "next": "b2_a03_e18",
                    },
                    {
                        "text": "The spore-clogged lungs ease only briefly before coughing surges back, yet your fingertips confirm artificial sedative residue laced straight into the fresh spice-tea beside his pillow.",
                        "next": "b2_a03_e19",
                    },
                    {
                        "text": "Across the rug, the girl pouring tea drops her brass spoon with a metallic ring—realizing too late that Bene Gesserit nerve-craft has woken Otheym past her drugged dosage.",
                        "next": "b2_a03_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e11",
        "title": "Tea Poured by a Dead Hand",
        "prose": (
            "Kneeling beside the low copper brazier, the woman calling herself Lichna pours steaming "
            "spice-tea into thimble cups with impeccable sietch economy. Not a single drop spills onto "
            "the woven mat. Yet as she lifts a cup toward your hand, lantern light skims across her "
            "unlined eyes—lacking the faint corneal scouring of a desert childhood—and beneath the "
            "collar of her robe, a subtle muscular seam shifts with alien cartilaginous precision."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Accept the brass cup steadily and neutralize any subtle spice-laced drug through Bene Gesserit metabolism.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Warm cinnamon-melange hits your tongue alongside a trace of memory-fogging ester; your body converts the poison to harmless salt while Scytale watches in silent, stunned respect.",
                        "next": "b2_a03_e19",
                    },
                    {
                        "text": "The metallic aftertaste warns you the cup carries no mortal poison, only a mild hypnotic primer meant to slow your reflexes three minutes later when the street trap fires.",
                        "next": "b2_a03_e20",
                    },
                    {
                        "text": "Hayt's silver eyes flash sharply as you drink, warning in one tight glance that proving your immunity openly may convince the Face Dancer to trigger his fallback weapon early.",
                        "next": "b2_a03_e21",
                    },
                ],
            },
            {
                "text": "Set the cup untouched beside Otheym's hearth and ask her softly where she hid the real Lichna's water.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Her trembling smile fractures for half a breath; the borrowed girl's voice drops an octave into smooth Tleilaxu irony as Scytale acknowledges your eyes are sharper than Edric boasted.",
                        "next": "b2_a03_e20",
                    },
                    {
                        "text": "Otheym cries out in delirious terror at your accusation, refusing to believe his child's gentle hands belong to an impostor while Scytale uses the old man's anguish as a living shield.",
                        "next": "b2_a03_e21",
                    },
                    {
                        "text": "Without answering, she tilts the copper pot to extinguish one hearth ember—an unmistakable coded signal that brings soft pattering footsteps scampering out from behind the back hanging.",
                        "next": "b2_a03_e19",
                    },
                ],
            },
            {
                "text": "Pass the cup silently to Hayt and watch how the Tleilaxu ghola and the Tleilaxu shapeshifter meet each other's gaze.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt takes the cup without flinching and sniffs the rim; an unspoken electric current arcs between creature and master before Hayt calmly spills the brew onto the dry hearth ash.",
                        "next": "b2_a03_e21",
                    },
                    {
                        "text": "Scytale-as-Lichna beams warmly at Hayt like a proud craftsman admiring a polished automaton, mocking your attempt to pit two Bene Tleilax products against one another inside a cramped room.",
                        "next": "b2_a03_e19",
                    },
                    {
                        "text": "That brief exchange exposes something even Scytale missed: Hayt's jaw twitches with sudden, unprogrammed revulsion at the sight of stolen human skin.",
                        "next": "b2_a03_e20",
                    },
                ],
            },
            {
                "text": "[MENTAT] Audit her pouring geometry, callous absence, and eye-track delay to reconstruct when Lichna was taken.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your synthesis clicks clean: she favors her left thumb awkwardly where Lichna bore an old knife-scar, proving the swap happened within forty-eight hours and the Tleilaxu staging cellar lies close.",
                        "next": "b2_a03_e19",
                    },
                    {
                        "text": "Realizing you have peeled away his craft layer by layer without drawing steel, Scytale subtly shifts weight onto his front toes, preparing either a desperate bargain or a rooftop bolt.",
                        "next": "b2_a03_e20",
                    },
                    {
                        "text": "Beneath your clinical inventory rises an icy realization: Scytale did not bother perfecting the scar because he never expected Muad'Dib to leave this house with living eyes.",
                        "next": "b2_a03_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e12",
        "title": "The Dwarf in the Spice-Smoke",
        "prose": (
            "The woven curtain parts with a whisper of dry beads, and Bijaz steps into the amber "
            "lantern pool. Barely waist-high, draped in cinnabar-stained silk, the Tleilaxu dwarf "
            "sweeps a mocking courtier's bow whose joints move with uncanny, doll-like grace. Before "
            "Otheym can speak his name, Bijaz hums three descending pentatonic notes that hang oddly "
            "in the cramped air. Beside the door, Hayt's shoulders stiffen by a fraction of an inch, "
            "as if a hidden wire just vibrated inside his spine."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Cut across the dwarf's humming immediately and order him to state his Tleilaxu master's true commission.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sharp cadence snaps the harmonic tremor before it can settle; Bijaz blinks with sudden bright malice and giggles that an Emperor who fears a little tune must carry fragile glass.",
                        "next": "b2_a03_e20",
                    },
                    {
                        "text": "Unfazed by imperial fury, Bijaz skips backward onto an overturned spice-trunk and replies in rhymed High Galach that he belongs only to dying Otheym—and soon to Muad'Dib's own palace.",
                        "next": "b2_a03_e21",
                    },
                    {
                        "text": "Hayt exhales slowly once the humming ceases, confirming silently that Bijaz's voice carries embedded Tleilaxu trigger-intervals tuned directly to the ghola's reconstructed cortex.",
                        "next": "b2_a03_e22",
                    },
                ],
            },
            {
                "text": "Listen in patient silence as Bijaz sings so you can memorize every tonal cue aimed at Hayt.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You map every micro-tonal inflection cleanly into memory, spotting two distinct trigger phrases—one tuned to summon obedience in Hayt, the other carrying a coded countdown for someone outside.",
                        "next": "b2_a03_e21",
                    },
                    {
                        "text": "Letting the dwarf sing costs you precious tension in the room; Hayt's pupils contract to pinpoints behind his silver irises, forcing you to grip his shoulder before his hand finds steel.",
                        "next": "b2_a03_e22",
                    },
                    {
                        "text": "Bijaz catches your intense cataloging gaze and winks cheerfully, twisting his final verse into a bitter nursery rhyme about a golden prophet who collects his own executioners as curiosities.",
                        "next": "b2_a03_e20",
                    },
                ],
            },
            {
                "text": "Direct Stilgar to bar the inner doorway and keep Hayt out of earshot while you examine the dwarf.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar ushers Hayt out into the windward vestibule without argument, breaking the acoustic leash before Bijaz can lay deeper hypnotic hooks into the ghola's mind.",
                        "next": "b2_a03_e22",
                    },
                    {
                        "text": "Hayt obeys with stiff Mentat courtesy, yet pauses at the jamb to warn that isolating him from Tleilaxu voices leaves you alone inside the room with two shapeshifting actors.",
                        "next": "b2_a03_e20",
                    },
                    {
                        "text": "Bijaz claps his tiny hands in mock delight at your precaution, chirping that separating the sword from the singer only proves Muad'Dib already hears the blades sharpening inside his own walls.",
                        "next": "b2_a03_e21",
                    },
                ],
            },
            {
                "text": "[VOICE] Lock Bijaz's vocal cords with a counter-pitched Bene Gesserit command before his next syllable forms.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your resonant pitch strikes his diaphragm like a struck iron bar; Bijaz drops to one knee gasping, his Tleilaxu conditioning briefly overturned as he blurts out Edric's hidden courier name.",
                        "next": "b2_a03_e20",
                    },
                    {
                        "text": "Trained against Sisterhood inflection in the tanks, Bijaz fights your compulsion with a rasping giggle, yielding only half a breath of stillness before slipping back behind rhymed deflection.",
                        "next": "b2_a03_e21",
                    },
                    {
                        "text": "Beside the hearth, false Lichna flinches reflexively at the pure Bene Gesserit frequency—betraying that even a Face Dancer fears the Voice when wielded at close quarters by an Atreides.",
                        "next": "b2_a03_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e13",
        "title": "Riddles of the Singing Memory",
        "prose": (
            '"A fool who records everything is more dangerous than an assassin, for he carries your '
            'enemies\' tongues intact inside his skull." —From "The Sayings of Muad\'Dib" by the '
            'Princess Irulan. Perched atop Otheym\'s iron-bound water-chest, Bijaz swings his tiny '
            'slippered heels and recites yesterday\'s Qizarate council minutes word for word, mimicking '
            'Korba\'s pompous rasp before dissolving into a riddle about blind kings, silver eyes, and '
            'clocks wound inside dead men\'s bones. Alia\'s whispered warnings echo faintly in your ears.'
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_alia",
        "options": [
            {
                "text": "Engage Bijaz in his own riddling cadence to pry loose which conspirators fund Korba's secret priesthood.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Delighted to meet an adversary who plays with irony, Bijaz slips a half-sung couplet linking Wallach IX's Reverend Mother to a Guild tanker anchored above Arrakeen's polar sink.",
                        "next": "b2_a03_e21",
                    },
                    {
                        "text": "Every verbal parry twists back into a trap of mirrors; Bijaz laughs shrilly as his rhymes leave Stilgar bewildered and turn your own royal decrees into absurd street jingles.",
                        "next": "b2_a03_e22",
                    },
                    {
                        "text": "Beneath his glittering mockery you catch a startling note of genuine sadness—Bijaz knows he too is a disposable Tleilaxu pawn built to be spent once his song wakes Hayt.",
                        "next": "b2_a03_e23",
                    },
                ],
            },
            {
                "text": "Refuse his theatrical riddles and command him flatly to recite the raw traitor list without ornament.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bijaz bows dramatically from the water-chest and rattles off seventeen Qizarate shrine-masters, merchant factors, and disaffected Fedaykin captains with uncanny, breathless phonographic precision.",
                        "next": "b2_a03_e22",
                    },
                    {
                        "text": "He complies with suspicious eagerness, flooding the room with fifty tangled minor names clearly blended to bury the true foreign architects beneath an avalanche of petty Arrakeen graft.",
                        "next": "b2_a03_e23",
                    },
                    {
                        "text": "As he recites, you realize he never once utters the name of Scytale or the Guild Navigator—the omission itself outlining the exact perimeter of the invisible cabal.",
                        "next": "b2_a03_e21",
                    },
                ],
            },
            {
                "text": "Watch Bijaz's eyes rather than his lips while asking what Alia's Temple priests fear most in the dark.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For one fleeting instant his bright court-jester mask slips, revealing genuine awe at the mention of Alia—the pre-born sister whose wild prescience none of their charts could fully cage.",
                        "next": "b2_a03_e23",
                    },
                    {
                        "text": "Bijaz answers with a cruel parody of Alia's prophetic trance, provoking a low snarl from Stilgar and sharpening your dread over the ancestral clamor already pressing on your sister's mind.",
                        "next": "b2_a03_e21",
                    },
                    {
                        "text": "His pupils dart involuntarily toward the shuttered street window whenever you speak of the dark, betraying that he counts the passing minutes until the blaze outside steals your vision.",
                        "next": "b2_a03_e22",
                    },
                ],
            },
            {
                "text": "[MENTAT] Strip the poetic meter from Bijaz's recital to isolate the buried Tleilaxu command architecture.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your analytical sieve extracts a stark double syntax: every third rhyme encodes a post-hypnotic wedge meant to pry Hayt's ghola loyalty apart whenever Muad'Dib cries out in sudden bereavement.",
                        "next": "b2_a03_e21",
                    },
                    {
                        "text": "Bijaz senses the exact heartbeat your Mentat grid pierces his song; his smile sharpens like a needle as he mutters that knowing the snare's spring never stopped a lion stepping down.",
                        "next": "b2_a03_e22",
                    },
                    {
                        "text": "Mapping his mnemonic triggers reveals a devastating corollary: the Tleilaxu engineered Bijaz to be captured and carried right inside your Keep, turning imperial mercy into their Trojan horse.",
                        "next": "b2_a03_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e14",
        "title": "The Naming of the Traitors",
        "prose": (
            "Otheym hauls himself upright on trembling elbows, seizing your dark cloak sleeve with "
            "fever-scorched knuckles. 'Take the little beast, Usul,' the dying Fedaykin pleads, spittle "
            "flecking his beard. 'His skull holds every traitor inside the Qizarate and every bribed "
            "Naib who whispered against Chani. If I die with him still under this roof, Korba's "
            "knives will burn him before dawn. Accept my last gift as a brother of the sand!'"
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_stilgar",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Accept Bijaz openly as Otheym's dying gift and bind him under Stilgar's personal guard for return to the Keep.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Otheym sighs as if a mountain lifted from his ruined lungs, while Bijaz folds his tiny wrists meekly for Stilgar's cord—an eerie docility that confirms the trap just snapped cleanly shut.",
                        "next": "b2_a03_e22",
                    },
                    {
                        "text": "Stilgar binds the dwarf's sleeves tight yet mutters darkly beside your ear that bringing a Tleilaxu recording-creature inside the Keep's water-sealed walls invites a scorpion beneath Chani's pillow.",
                        "next": "b2_a03_e23",
                    },
                    {
                        "text": "False Lichna's shoulders drop half a centimeter in quiet triumph as you claim the dwarf, signaling that every major piece of Scytale's design has now crossed your threshold.",
                        "next": "b2_a03_e24",
                    },
                ],
            },
            {
                "text": "Refuse to bring a Tleilaxu dwarf into the Keep and insist Stilgar interrogate him inside a sealed desert cave.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar nods grimly at the old desert wisdom; burying the dwarf inside dry stone miles from Hayt and Alia strips the conspirators of the palace proximity they clearly counted upon.",
                        "next": "b2_a03_e23",
                    },
                    {
                        "text": "Otheym's fevered eyes flash with heartbreak, fearing his final offering has been rejected as dirty goods, while Bijaz pouts and mocks your dread of a man half your height.",
                        "next": "b2_a03_e24",
                    },
                    {
                        "text": "Even as you order the desert transfer, a sudden cold certainty settles behind your ribs: whether Bijaz sits in stone or marble, the street outside Otheym's door must still be crossed.",
                        "next": "b2_a03_e22",
                    },
                ],
            },
            {
                "text": "Question Otheym gently about who first sold him Bijaz in the Arrakeen bazaar and what price he paid.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through cracked lips Otheym names a Guild-licensed trinket broker who demanded no solaris at all—only Otheym's promise to send for Muad'Dib once his lung-rot grew desperate.",
                        "next": "b2_a03_e24",
                    },
                    {
                        "text": "The realization that he was used as bait strikes the old warrior harder than his fever; his grip slackens in bitter shame as he stares at the painted dwarf crouching on his trunk.",
                        "next": "b2_a03_e22",
                    },
                    {
                        "text": "Bijaz applauds softly at your detective work, chirping that knowing the hook was free still leaves Muad'Dib staring at the only bait bright enough to save his Empire's ledger.",
                        "next": "b2_a03_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e15",
        "title": "Shadow of the Unseen Navigator",
        "prose": (
            "You close your eyes for one heartbeat to trace the corridor leading back toward the Keep, "
            "and your prescient vision strikes an opaque wall of muddy amber fog. Where clear "
            "crystalline branching futures stood an hour ago, only churning turbulence hangs over "
            "Otheym's street—the unmistakable psychic wake of Guild Navigator Edric floating somewhere "
            "in spice-gas above Arrakeen, blotting out the precise instant an enemy weapon is primed "
            "to strike."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Anchor your mind in immediate sensory reality and rely on steel, Stilgar, and mortal reflexes instead of vision.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Letting go of the fogged oracle restores sharp clarity to your limbs; you hear gravel shift beyond the adobe wall and spot the clean angle toward a sheltered side passage.",
                        "next": "b2_a03_e23",
                    },
                    {
                        "text": "Stripped of prescient certainty, every shadow inside Otheym's cramped house suddenly feels twice as lethal, reminding you how dangerously dependent twelve years on the throne made your sight.",
                        "next": "b2_a03_e24",
                    },
                    {
                        "text": "Hayt watches your jaw relax out of oracle trance and approves silently, remarking that a blind spot inside prophecy is also the sole chamber where true human choice still breathes.",
                        "next": "b2_a03_e17",
                    },
                ],
            },
            {
                "text": "Press harder against Edric's prescient cloud, tracing the bright edges of futures emerging on its far side.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Beyond the turbulent curtain you glimpse a single blazing white arc followed by smoke and blindness—yet also a narrow golden thread where Chani reaches Sietch Tabr alive.",
                        "next": "b2_a03_e24",
                    },
                    {
                        "text": "Forcing sight against another oracle's veil sends white-hot migraine lightning through your temples, drawing a thin line of blood at your nostril while Scytale watches closely from the stove.",
                        "next": "b2_a03_e17",
                    },
                    {
                        "text": "The far horizon splits into a terrifying question: if you refuse this murky street entirely, every unclouded branch beyond tomorrow collapses into brutal, uncontrollable religious civil war.",
                        "next": "b2_a03_e23",
                    },
                ],
            },
            {
                "text": "Share the exact radius of Edric's blind cloud with Hayt and ask his Mentat mind to infer what it conceals.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt calculates swiftly: a Guild Navigator risks spice exposure near a planetary surface only to shield a single violation of the Great Convention—an atomic device concealed at ground level.",
                        "next": "b2_a03_e17",
                    },
                    {
                        "text": "Hayt hesitates before finishing his chain of inference, admitting with troubled honesty that his own Tleilaxu origin makes him uncertain whether his advice guides you out of fire or deeper in.",
                        "next": "b2_a03_e23",
                    },
                    {
                        "text": "Hearing you consult the ghola openly, Bijaz lets out a delighted high laugh—proving that Edric's fog was never meant to hide the existence of a plot, only its exact heartbeat.",
                        "next": "b2_a03_e24",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Skim the negative silhouette around Edric's fog to locate the exact pivot-point your enemies cannot see.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Like reading a reef from the white surf breaking over it, you map the precise blind perimeter—discovering a narrow stone arch fifteen paces south where the blast will spare your lungs.",
                        "next": "b2_a03_e23",
                    },
                    {
                        "text": "Your vision locks onto the silhouette with terrible clarity: the Guild fish hides the blast, yet cannot hide the weight of your own choices waiting like an iron rail directly past the smoke.",
                        "next": "b2_a03_e24",
                    },
                    {
                        "text": "At the farthest rim of the fog flashes an impossible image—not one royal child in Chani's womb, nor one death, but a twin gleam that vanishes before your mind can name it.",
                        "next": "b2_a03_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e16",
        "title": "Lichna's Unblinking Smile",
        "prose": (
            "While Otheym sinks into a coughing spasm behind his sweat-soaked blanket, the counterfeit "
            "Lichna glides silently toward the heavy cedar latch opening onto the street. A faint, "
            "chemical tang of tank preservative clings to the hem of her cloak, and when her heel "
            "pivots on the packed clay floor, there is nothing of a desert child's sand-walk in the "
            "balance. She pauses with one slender hand on the wooden bar and turns back an unblinking, "
            "porcelain-calm smile."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Step directly into her exit path and demand she lower her stolen face before Stilgar draws his crysknife.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's milky tooth-blade flashes free behind you; cornered against the latch, Scytale drops the girl's frightened posture and studies you with the cool curiosity of a master vivisectionist.",
                        "next": "b2_a03_e24",
                    },
                    {
                        "text": "Scytale throws the heavy cedar bar aside anyway and slips out behind a sudden blast of street dust, leaving Otheym weeping blindly for a daughter who was never in the room.",
                        "next": "b2_a03_e17",
                    },
                    {
                        "text": "As your shadow falls across him, Scytale whispers softly that killing a Face Dancer in Otheym's doorway only seals the fate of the real woman he still holds in reserve—a cold lie designed to stay steel.",
                        "next": "b2_a03_e18",
                    },
                ],
            },
            {
                "text": "Let her unlatch the door unchallenged while signaling Stilgar to track where she goes down the twilight lane.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's shadow melts through the courtyard window a second behind her, tracing the shapeshifter straight past a shuttered salt-wain parked suspiciously close to the plaza crossroads.",
                        "next": "b2_a03_e17",
                    },
                    {
                        "text": "Allowing the Face Dancer free passage into the alleys leaves Bijaz grinning triumphantly on the water-chest, certain his master now has clear line-of-sight to trigger the final device.",
                        "next": "b2_a03_e18",
                    },
                    {
                        "text": "Watching the counterfeit girl vanish into copper dusk, you realize she never hurried—meaning the ambush does not depend on her hand at all, only on your departure.",
                        "next": "b2_a03_e24",
                    },
                ],
            },
            {
                "text": "Speak gently to Otheym's ears alone so the dying veteran does not learn his daughter's face was stolen.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet compassion spares an old comrade his last unbearable wound; Otheym grips your wrist gratefully, leaving you free to face Scytale outside without bloodying a dying brother's hearth.",
                        "next": "b2_a03_e18",
                    },
                    {
                        "text": "Stilgar glares hard at your mercy, whispering in desert tongue that sparing an old soldier's feelings while a shapeshifter walks off with his daughter's voice mocks Fremen vengeance.",
                        "next": "b2_a03_e24",
                    },
                    {
                        "text": "From the threshold Scytale catches your protective silence and bows with genuine aesthetic appreciation—marveling that the bloody Mahdi of sixty-one billion still guards one dying man's illusion.",
                        "next": "b2_a03_e17",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Close the distance in one silent breath and pin her wrist to the cedar jamb without alerting the street.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your hand clamps like plasteel before the bar lifts an inch; beneath your grip the false bones soften unnaturally as Scytale realizes Muad'Dib's prana-bindu speed still outstrips Tleilaxu muscle.",
                        "next": "b2_a03_e24",
                    },
                    {
                        "text": "Scytale tears free by sacrificing a strip of sleeve linen and hurling a flash-capsule of bitter spice-powder into the air, gaining just enough cover to bolt into the empty square.",
                        "next": "b2_a03_e17",
                    },
                    {
                        "text": "Pinned against the doorpost, Scytale whispers calmly in Lichna's soft treble that the stone burner already sits armed twenty paces down the lane—and killing him here will not disarm its timer.",
                        "next": "b2_a03_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e17",
        "title": "The Freight Beneath the Cobbles",
        "prose": (
            '"When an empire forbids atomics by treaty, its enemies learn to disguise atomic light '
            'inside the humble carts of salt-peddlers." —From "The Qizarate Secret Registers." Stepping '
            'out from Otheym\'s narrow threshold into the cooling violet street, you feel a faint, '
            'rhythmic sub-audible hum vibrating up through the soles of your desert boots. Twenty paces '
            'ahead sits a canvas-draped merchant wain abandoned in an eerily deserted alley, its wooden '
            'spokes groaning under impossible metallurgical weight.'
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Shout the desert storm-drop warning to Stilgar's troop and advance directly toward the humming cart.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your veteran guard drops flat behind mud parapets on pure reflex as you stride into the open lane, drawing the ambush's timing onto yourself before it can level Otheym's entire quarter.",
                        "next": "b2_a04_e01",
                    },
                    {
                        "text": "Stilgar roars your name in desperate protest and lunges forward to drag you back, exposing both of you to the blinding blue-white edge rising beneath the trembling wagon canvas.",
                        "next": "b2_a04_e02",
                    },
                    {
                        "text": "Even as the cobbles shudder underfoot, a piercing memory of Chani waiting beneath Sietch Tabr's quiet rock cuts across your chest—reminding you how narrow the margin left for her life has grown.",
                        "next": "b2_a08_e01",
                    },
                ],
            },
            {
                "text": "Order immediate retreat through Otheym's rear garden wall toward the clean desert road to Sietch Tabr.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Vaulting the crumbling garden masonry with Stilgar's vanguard, you put thick adobe arches between your party and the lane, choosing Chani's desert refuge over a staged martyr's trap.",
                        "next": "b2_a08_e01",
                    },
                    {
                        "text": "Even through two mud-brick walls, the buried core ignites with a dry subterranean thunderclap that cracks plaster overhead and forces your reeling escort back into the smoking street.",
                        "next": "b2_a04_e01",
                    },
                    {
                        "text": "Pulling back spares your guard the full blast, yet as you look south toward the Shield Wall you realize every delay lets Irulan's hidden contraceptives drain another priceless week from Chani.",
                        "next": "b2_a04_e02",
                    },
                ],
            },
            {
                "text": "Send Hayt's Mentat gaze down the alley while commanding your guard to evacuate nearby mud hovels first.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fedaykin runners hammer on bolted doors, dragging three stunned veteran families beneath deep water-cellars seconds before the metallic whine inside the wain climbs past hearing.",
                        "next": "b2_a04_e02",
                    },
                    {
                        "text": "Stopping to save the slum tenants eats the final twelve seconds of escape margin; Hayt's silver eyes widen sharply as the canvas rips apart in violet atomic corona.",
                        "next": "b2_a04_e01",
                    },
                    {
                        "text": "An old woman clutching her blind grandson blesses Usul's name as she flees—a raw moment of human grace that sharpens your hunger to carry Chani back to Sietch Tabr before imperial rot consumes you both.",
                        "next": "b2_a08_e01",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Press bare palms to the warm flagstones to gauge the buried fuel yield and safe blast-shadow.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Reading stone tremor the way you once judged an approaching grandfather worm, you recognize a dialed-down stone burner tuned to blind rather than vaporize—letting you angle Stilgar's guard behind basalt masonry.",
                        "next": "b2_a04_e01",
                    },
                    {
                        "text": "The vibration spikes sharply through your knuckles as remote triggers engage, proving the conspirators dialed enough fuel to melt every uncovered eye in the square if not the bedrock beneath.",
                        "next": "b2_a04_e02",
                    },
                    {
                        "text": "Beneath the unnatural metallic thrum you feel deep desert sand still waiting patiently below Arrakeen's foundations—drawing your resolve back toward Sietch Tabr and the ancient bloodline Chani guards.",
                        "next": "b2_a08_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e18",
        "title": "The Price of a Veteran's Water",
        "prose": (
            "Otheym collapses back onto his worn rugs, chest rattling like dry husks in an east wind. "
            "With his remaining strength he draws your ear close to his cracked lips. 'My Lichna never "
            "came home from the water-market two nights ago,' he whispers in broken desert cant. 'The "
            "thing pouring my tea had cool hands like wet clay. Keep my water from Korba's priests, "
            "Usul—and judge whether that singing dwarf brings salvation or a knife for your blood.'"
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Lay your palm on Otheym's brow and vow that his tribe's water and honor will stay cleanly in Sietch Tabr.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Peace settles over the old fighter's scarred features as his breath slips away cleanly; Stilgar covers his face with sietch linen and swears Chani's women will honor his water back in Tabr.",
                        "next": "b2_a08_e02",
                    },
                    {
                        "text": "No sooner does Otheym's pulse fade than shouting erupts from the street outside, dragging you straight from a brother's deathbed into the blinding metallic fury of the waiting snare.",
                        "next": "b2_a04_e02",
                    },
                    {
                        "text": "As Stilgar binds Otheym's water-rings for transport, Bijaz murmurs softly from the corner that dead veterans make wonderful saints—especially once their houses collapse in atomic fire.",
                        "next": "b2_a04_e03",
                    },
                ],
            },
            {
                "text": "Press Otheym in his final seconds for where the real Lichna was last seen by Qizarate wardens.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "He manages two ragged syllables—the spice-dyers' vault behind Temple Square—giving Stilgar's hunters a clean trail to Korba's accomplices even as the outer street begins to tremble.",
                        "next": "b2_a04_e02",
                    },
                    {
                        "text": "The effort breaks his fragile lungs into silence before the sentence completes, leaving Stilgar staring down with bitter grief at how harshly imperial necessity squeezes a dying friend.",
                        "next": "b2_a04_e03",
                    },
                    {
                        "text": "Seeing your own relentless hunger for intelligence mirror the cold priesthood Otheym hated shocks you back toward Chani's quieter wisdom waiting far out beyond the Shield Wall.",
                        "next": "b2_a08_e02",
                    },
                ],
            },
            {
                "text": "Lift the dying Fedaykin onto a litter and order your guard to carry both Otheym and Bijaz out immediately.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your Fedaykin shoulder the carpet litter cleanly and charge into the twilight square, stepping straight across the thermal trip-line the conspirators laid outside Otheym's lintel.",
                        "next": "b2_a04_e03",
                    },
                    {
                        "text": "Bijaz wriggles violently against his guards to slow the column in the narrow mouth of the alley, forcing Stilgar to gag the laughing dwarf as the ground hum rises to a shriek.",
                        "next": "b2_a04_e02",
                    },
                    {
                        "text": "Slipping out through the eastern mule-arch instead of the main bazaar, your litter bearers reach the waiting desert ornithopter and set course toward Chani's clean air at Sietch Tabr.",
                        "next": "b2_a08_e02",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Perform the ancient dry-palm death-watch to seal Otheym's water-debt before stepping into the fire.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every veteran guard in the room bows in hushed awe as you speak the old uncorrupted Tabr rite—rekindling fierce personal loyalty that holds firm when atomic brilliance rips the square moments later.",
                        "next": "b2_a04_e02",
                    },
                    {
                        "text": "The quiet ritual steadies your own racing breath, reminding you that a Fremen who accepts the desert's law cannot be broken even if J-rays steal the eyes from his skull.",
                        "next": "b2_a04_e03",
                    },
                    {
                        "text": "Feeling the desert's stern clarity wash away palace cobwebs, you vow silently to bring Chani home to Sietch Tabr before the Keep's court poisons finish stealing your unborn line.",
                        "next": "b2_a08_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e19",
        "title": "The Face Dancer's Confession",
        "prose": (
            "Cornered beside the mud-brick wind-trap in Otheym's side alley, Scytale lets Lichna's "
            "borrowed cheeks slacken for half a heartbeat into smooth, featureless Tleilaxu gray—a "
            "living wax mask staring through cool slate eyes. 'You already see the fire waiting down "
            "this lane, Emperor,' he murmurs in a dry, sexless whisper. 'We do not even need you dead. "
            "Only broken enough to bargain for what our axolotl tanks can return to your bed.'"
        ),
        "axis": "Golden_Path",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Strike cleanly for Scytale's throat with your crysknife to end the Tleilaxu ambassador before he escapes.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your milky blade shears through his linen shawl as Scytale folds backward down the wind-trap shaft, laughing thinly as the ground beneath the main alley surges with rising heat.",
                        "next": "b2_a04_e03",
                    },
                    {
                        "text": "Hayt blocks your follow-through by a hair's breadth—not to save Scytale, but because the Face Dancer's sleeve conceals a dead-man's igniter linked directly to the street cart.",
                        "next": "b2_a04_e04",
                    },
                    {
                        "text": "Scytale's parting taunt about returning Chani from a Tleilaxu tank burns colder than any blade, driving your thoughts urgently toward Sietch Tabr where she still lives in real flesh.",
                        "next": "b2_a08_e03",
                    },
                ],
            },
            {
                "text": "Hold your steel poised and demand what the Bene Tleilax truly want in exchange for sparing your house.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Scytale's gray face ripples with pleasure as he names their price: CHOAM's spice monopoly surrendered, your throne abdicated into exile, and an Atreides heir left pliable inside Guild hands.",
                        "next": "b2_a04_e04",
                    },
                    {
                        "text": "Talking buys Scytale the exact ten seconds needed for his rooftop accomplice to slip away; when you step back toward the courtyard, violet radiance already bleeds past the arch.",
                        "next": "b2_a04_e03",
                    },
                    {
                        "text": "Hearing the Tleilaxu barter human flesh like spice cargo fills you with fierce revulsion—hardening your will to flee Arrakeen's gilded corruption for Chani's clean desert cavern.",
                        "next": "b2_a08_e03",
                    },
                ],
            },
            {
                "text": "Reject his obscene tank-bargain aloud and swear that no Atreides will ever buy life from Tleilaxu vats.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your ringing refusal echoes off the narrow mud walls; even Hayt's faceted metal eyes flash with fierce, unprogrammed pride as Scytale retreats into the drain-vault shadows.",
                        "next": "b2_a08_e03",
                    },
                    {
                        "text": "Scytale shrugs his shifting shoulders with mocking pity, whispering that proud emperors always refuse the vats until the woman they love dies cold in childbirth before their sightless eyes.",
                        "next": "b2_a04_e03",
                    },
                    {
                        "text": "The shapeshifter drops a small brass chime onto the flagstones as he vanishes—the acoustic cue that wakes the subterranean roar building beneath the alley pavement.",
                        "next": "b2_a04_e04",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Disarm Scytale's concealed trigger-ring with a nerve-lock before his fingers can close the circuit.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your thumb finds the median nerve beneath his shifting wrist; the brass micro-switch clatters uselessly onto clay, forcing the conspirators onto their secondary blind timer down the street.",
                        "next": "b2_a04_e03",
                    },
                    {
                        "text": "Even with his trigger crushed, Scytale melts out of your elbow lock by flattening his ribs inhumanly, hissing that the stone burner was set on a mechanical fuse the moment you entered Otheym's door.",
                        "next": "b2_a04_e04",
                    },
                    {
                        "text": "Inspecting the captured Tleilaxu signet-ring reveals tiny etched symbols matching Wallach IX's Sisterhood seal—confirming Princess Irulan's quiet hand reaches straight into Chani's bedchamber.",
                        "next": "b2_a08_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e20",
        "title": "Bijaz's Humming Cadence",
        "prose": (
            "Bound securely between two towering Fedaykin guards at the courtyard arch, Bijaz tilts his "
            "oversized head toward Hayt's quiet silhouette and begins humming a bright, lilting nursery "
            "air. Every vowel lands like a tuning fork struck inside an empty vault. Hayt's hands flex "
            "once beside his empty belt, silver Tleilaxu eyes narrowing with sudden, painful confusion "
            "as buried mental locks rattle beneath his Mentat surface."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Clap a cloth gag over Bijaz's mouth immediately and pull Hayt out of the courtyard's acoustic funnel.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silence drops instantly; Hayt leans one palm against the warm adobe wall, shuddering as the hypnotic resonance drains from his skull before thanking you in Duncan's unmistakable gruff voice.",
                        "next": "b2_a04_e04",
                    },
                    {
                        "text": "Bijaz's eyes sparkle with wicked amusement above the knotted linen, having already planted the first half of his key-melody deep inside Hayt's memory for a darker night ahead.",
                        "next": "b2_a04_e05",
                    },
                    {
                        "text": "Seeing how easily Tleilaxu strings still twitch inside Duncan's resurrected shell convinces you to keep Chani safely walled away at Sietch Tabr until every hidden trigger is purged.",
                        "next": "b2_a08_e04",
                    },
                ],
            },
            {
                "text": "Speak Duncan Idaho's true memories of Caladan straight through Bijaz's song to anchor the ghola's own will.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You name the sea-wind off Castle Caladan and the boy you were when he taught you the blade; Hayt straightens through the singing haze, his silver eyes steady and fiercely his own.",
                        "next": "b2_a08_e04",
                    },
                    {
                        "text": "Bijaz raises his pitch mockingly to drown your cadence, turning the alley into a grotesque duel over a resurrected friend's soul just as heat shimmer begins boiling off the cobbles.",
                        "next": "b2_a04_e04",
                    },
                    {
                        "text": "Hayt blinks furiously against a sudden wave of phantom pain—your words did not break the Tleilaxu compulsion yet, only sharpened the agonizing collision waiting inside him.",
                        "next": "b2_a04_e05",
                    },
                ],
            },
            {
                "text": "Order Hayt to draw back to the Keep alone while you escort the captured dwarf through the slum square.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt retreats up the stairways reluctantly, stripping Bijaz of his living lever while leaving you exposed at the head of Stilgar's column as the square ahead seals shut.",
                        "next": "b2_a04_e05",
                    },
                    {
                        "text": "Separating the ghola saves him from further conditioning tonight, yet Stilgar mutters grimly that sending your sharpest Mentat away three minutes before an ambush tempts Shai-Hulud's jaws.",
                        "next": "b2_a04_e04",
                    },
                    {
                        "text": "As Hayt turns toward the palace roofs, he sends one quiet Mentat warning: examine Chani's imperial diet logs when you reach Tabr, for someone inside the Keep already tampers with her spice.",
                        "next": "b2_a08_e04",
                    },
                ],
            },
            {
                "text": "[MENTAT] Reverse-engineer Bijaz's musical intervals in real time and give Hayt a logical counter-paradox to shatter trance.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You feed Hayt a razor-sharp Zensunni contradiction timed to the dwarf's off-beat; the ghola's Mentat logic snaps back into command, leaving Bijaz staring in sudden, unfeigned alarm.",
                        "next": "b2_a04_e04",
                    },
                    {
                        "text": "Hayt absorbs your counter-paradox cleanly yet whispers hoarsely that breaking one musical hook only reveals a deeper emotional trigger wired to your grief—not to any sung syllable.",
                        "next": "b2_a04_e05",
                    },
                    {
                        "text": "Realizing the true trigger requires a moment of devastating personal loss makes your mind race straight to Chani's pregnancy, urging you to spirit her back to Sietch Tabr tonight.",
                        "next": "b2_a08_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e21",
        "title": "Echoes of an Ocean Boy",
        "prose": (
            '"The conquered world always invades the conqueror\'s sleep." —From "Chronicle of the '
            'Jihad." Passing Farok\'s narrow lane in the last copper smear of twilight, you hear the '
            "blind boy tapping a small brass bowl against his sill, softly chanting about cold green "
            "surf on a distant star. Beyond the alley's mouth, Qizarate banners flicker where unknown "
            "patrols have quietly sealed both avenues leading out of the old Fedaykin quarter. Every "
            "ancestral memory inside your skull stirs at once."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Pause beneath the boy's window and order Stilgar to escort Farok's household clear of the sealed street.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Two of Stilgar's veterans lift the stunned blind youth and pull Farok into the deep stone cistern seconds before harsh atomic brilliance begins tearing through the western stalls.",
                        "next": "b2_a04_e05",
                    },
                    {
                        "text": "Farok resists at first, refusing mercy from the Mahdi until the cobblestones heave underfoot—delaying your own sprint toward cover by three unforgiving heartbeats.",
                        "next": "b2_a04_e06",
                    },
                    {
                        "text": "Hearing the blind child whisper thanks for an ocean he will never see again awakens a terrible clarity about the centuries of suffering the Golden Path would demand of your children.",
                        "next": "b2_a08_e05",
                    },
                ],
            },
            {
                "text": "Push straight past the shuttered houses to break through the Qizarate cordon before the trap closes completely.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your vanguard punches hard through startled shrine guards at the crossroads, bursting into the open square at the precise heartbeat the camouflaged salt-cart cracks open in blinding light.",
                        "next": "b2_a04_e06",
                    },
                    {
                        "text": "Forcing the cordon fractures Qizarate discipline instantly, yet behind you Farok's courtyard disappears in swirling plaster dust as the stone burner's thermal wave sweeps down the lane.",
                        "next": "b2_a04_e05",
                    },
                    {
                        "text": "Once clear of the perimeter, Stilgar steers your column straight toward the desert cliff-road rather than the Keep, swearing Arrakeen's rotten streets are no longer fit for Muad'Dib or Chani.",
                        "next": "b2_a08_e05",
                    },
                ],
            },
            {
                "text": "Turn south through the old smuggler cistern tunnels that bypass Arrakeen's streets straight toward the open dunes.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cool subterranean sand-air greets your lungs as Stilgar lifts the rusted cistern grate, guiding your escort cleanly beneath the urban snare toward the ancient desert road to Sietch Tabr.",
                        "next": "b2_a08_e05",
                    },
                    {
                        "text": "A collapsed masonry vault blocks the third shaft—sabotaged deliberately with fresh mortar—forcing your column back up onto the blazing flagstones right beside the humming crossroads.",
                        "next": "b2_a04_e05",
                    },
                    {
                        "text": "Descending into the cistern spares your eyes for a few precious minutes, yet a roaring subterranean tremor rattles lime from the arches as the hidden weapon burns through the bedrock above.",
                        "next": "b2_a04_e06",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Consult the silent generations within your blood to weigh the cost of blindness against the Golden Path.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "A thousand dead desert ancestors whisper in sober chorus: flesh eyes are small coin beside the survival of humanity, yet even their iron counsel shudders before the 3,500-year metamorphosis awaiting your line.",
                        "next": "b2_a08_e05",
                    },
                    {
                        "text": "Duke Leto's quiet steadiness rises clearest out of the ancestral tide, steeling your spine to face the atomic blaze ahead without surrendering your humanity to Tleilaxu terror.",
                        "next": "b2_a04_e05",
                    },
                    {
                        "text": "For one sickening instant a harsher, mocking Harkonnen voice laughs inside the deep choir—relishing the smell of burning flesh and proving how razor-thin the wall guarding your own lineage remains.",
                        "next": "b2_a04_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e22",
        "title": "Perimeter of the Silent Guards",
        "prose": (
            "Across the flat mud-brick rooftops framing Otheym's square, Stilgar's elite Fedaykin crouch "
            "behind wind-catchers with crysknives bared. Their hand-signals tell a chilling story: "
            "every spice-peddler and water-porter cleared the bazaar twenty minutes before sundown, "
            "leaving only shutters nailed fast and one iron-rimmed wain sitting dead center where four "
            "narrow lanes intersect. No dogs bark. No birds wheel above the warm air currents. Only "
            "the hum of buried power fills the dusk."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Signal Stilgar's rooftop scouts to drop smoke-charges around the wain and blind any distant trigger-spotter.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Thick ochre spice-smoke swallows the crossroads in three breaths, scrambling visual lock long enough for half your guard to reach deep stone doorways before the white core ruptures.",
                        "next": "b2_a04_e06",
                    },
                    {
                        "text": "The conspirators anticipated tactical smoke and wired the device to pressure-vibration instead; as the canisters thud onto paving stones, the wain's canvas splits in searing purple fire.",
                        "next": "b2_a04_e07",
                    },
                    {
                        "text": "Under cover of the ochre cloud, Stilgar drags you back through a narrow bakery arch toward the southern thopter pad, swearing you must carry Chani out of Arrakeen tonight.",
                        "next": "b2_a08_e06",
                    },
                ],
            },
            {
                "text": "Order your Fedaykin off the exposed roofs immediately so atomic radiation does not shear them down.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your crisp battle-command drops twelve veteran warriors behind thick mud parapets a heartbeat before the crossroads ignites, preserving the core of Stilgar's loyal desert troop.",
                        "next": "b2_a04_e07",
                    },
                    {
                        "text": "Clearing the roofs surrenders high-ground observation to whatever Face Dancers still haunt the eaves, leaving you blind to the hooded figure throwing the remote switch two blocks north.",
                        "next": "b2_a04_e06",
                    },
                    {
                        "text": "Stilgar salutes your desert care for your men's water, whispering fiercely as you pull south that Sietch Tabr still holds clean stone walls where no Qizarate traitor walks unseen.",
                        "next": "b2_a08_e06",
                    },
                ],
            },
            {
                "text": "Hold the perimeter rock-still and command Hayt to identify which shuttered balcony hides the spotter's lens.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt's metallic eyes catch a tiny specular glint above the indigo-dyer's roof; a thrown Fedaykin knife shatters the spotter's relay prism just milliseconds after its pulse fires.",
                        "next": "b2_a04_e06",
                    },
                    {
                        "text": "Waiting for the triangulation freezes your column in the mouth of the lane; before Hayt finishes naming the third roof, unbearable solar glare erupts from the abandoned wain.",
                        "next": "b2_a04_e07",
                    },
                    {
                        "text": "The shattered relay bears no Tleilaxu cipher at all, only a royal Corrino house-mark—forcing you to confront how closely Princess Irulan's court intrigue presses against Chani's chambers.",
                        "next": "b2_a08_e06",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Sprint across the empty square yourself to wrench the heavy priming collar off the wain before detonation.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "You blur across twenty paces faster than mortal sight and wrench the lead shield half-downward, deflecting the lethal J-ray cone off your guards even as white fire sears across your own face.",
                        "next": "b2_a04_e06",
                    },
                    {
                        "text": "Your hands seize the blistering casing half a heartbeat too late; the stone burner's upper vent blossoms directly into your brow, hurling you backward onto the stones in smoking silence.",
                        "next": "b2_a04_e07",
                    },
                    {
                        "text": "Before your boots leave the stone, Hayt intercepts your shoulder with desperate strength, hauling you behind a basalt fountain and snapping that Chani needs an Emperor alive more than a dead hero.",
                        "next": "b2_a08_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e23",
        "title": "The Mentat's Last Calculation",
        "prose": (
            "In the narrow limestone breach between Otheym's wall and the empty bazaar square, Hayt "
            "halts beside you. His silver Tleilaxu eyes race across shadow angles, wind drift, and the "
            "distance to the abandoned cart twenty paces out. 'A stone burner tuned to minimal yield,' "
            "he says with surgical calm. 'Enough radiation to take your eyes and invoke Fremen custom "
            "against a blind sovereign, without enough blast to draw Landsraad atomic retaliation. "
            "Choose your vector now, Atreides.'"
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Accept Hayt's vector directly through the blazing margin so prescience locks the conspiracy into your hands.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You step cleanly onto the exact narrow axis you foresaw—paying your physical sight to deny the conspirators an untraceable assassination while locking Korba and Scytale into open exposure.",
                        "next": "b2_a04_e07",
                    },
                    {
                        "text": "Hayt stares at your deliberate stride with stunned horror, unable to compute why an Emperor possessing full warning chooses to walk straight into atomic blindness rather than break the script.",
                        "next": "b2_a04_e08",
                    },
                    {
                        "text": "Even as you brace for the white roar, your mind flashes beyond tonight to Sietch Tabr's shadowed birth-cavern—realizing this price buys Chani her final autumn free from assassins.",
                        "next": "b2_a08_e07",
                    },
                ],
            },
            {
                "text": "Break Hayt's clean game-theory script entirely and haul both him and Bijaz back toward the desert thopters.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Refusing the ordained script sends ripples through Edric's fog; hauling the shrieking dwarf down a hidden mule-lane, you break clear of the square and head south toward Sietch Tabr.",
                        "next": "b2_a08_e07",
                    },
                    {
                        "text": "Defying the trap rattles the conspirators into detonating early anyway; radiant J-rays bounce off the narrow limestone walls, scorching your cheek as Stilgar tackles you into a sunken doorway.",
                        "next": "b2_a04_e08",
                    },
                    {
                        "text": "Hayt vaults beside you through falling masonry, marveling aloud that by abandoning your own prescient certainty for one wild instant, you finally outran the Guild's deterministic snare.",
                        "next": "b2_a04_e07",
                    },
                ],
            },
            {
                "text": "Ask Hayt one last question before the core blows: whether he calculates as a Tleilaxu gift or as Duncan Idaho.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt steps squarely between your face and the shuddering wain without answering a word—his own steel eyes ready to burn beside yours in a loyalty no axolotl vat ever programmed.",
                        "next": "b2_a04_e08",
                    },
                    {
                        "text": "The pause hangs bitter and fragile; Hayt replies that honesty forbids him from claiming a dead man's soul before the crucible finishes burning away what the Tleilaxu wrote inside him.",
                        "next": "b2_a04_e07",
                    },
                    {
                        "text": "His quiet refusal to lie steadies your heart like cool desert rock—reminding you that truth still breathes outside the Keep's marble lies, waiting for you and Chani in Sietch Tabr.",
                        "next": "b2_a08_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a03_e24",
        "title": "The Second Before the J-Rays",
        "prose": (
            "Twilight dies into metallic copper stillness over Arrakeen's old quarter. Behind your "
            "guard, bound Bijaz lets out a sharp, gleeful trill; across the shadowed roof-edge, "
            "Lichna's stolen face dissolves into a cellar shadow. Twenty paces down the empty square, "
            "an unmistakable mechanical click echoes inside the abandoned salt-cart, followed by a "
            "thin needle of unbearable violet light piercing the canvas. The air smells suddenly of "
            "scorched sand and severed futures."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Shield Stilgar's eyes with your cloak and turn squarely into the violet glare to hold your inner vision.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your thick desert hood saves Stilgar's sight while searing J-rays melt your own eyes into smoking ash—yet even before you hit the cobbles, your locked prescience paints every brick in crystal relief.",
                        "next": "b2_a04_e08",
                    },
                    {
                        "text": "Agony detonates behind your sockets as the street boils upward in dry thunder; Stilgar's roar of grief rings through the smoke while Bijaz laughs wildly beside the collapsing wall.",
                        "next": "b2_a04_e01",
                    },
                    {
                        "text": "In the final instant of physical sight, you do not see the Keep or the Lion Throne—only Chani's fierce desert profile calling you back to Sietch Tabr's clean darkness.",
                        "next": "b2_a08_e08",
                    },
                ],
            },
            {
                "text": "Hurl yourself flat behind the stone water-trough and command every veteran to bury his face in dry sand.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your prana-bindu dive clears the direct beam by inches, yet reflected J-rays ricochet off the whitewashed arch straight across your lids as the square erupts in blinding atomic wind.",
                        "next": "b2_a04_e01",
                    },
                    {
                        "text": "Every veteran hits the paving stones in trained Fedaykin silence; when the roar subsides into glowing slag, half the alley lies scorched yet Stilgar's core guard rises still holding Bijaz.",
                        "next": "b2_a04_e08",
                    },
                    {
                        "text": "Shielded by thick basalt rim-stone, you emerge blinking through bitter ozone and order immediate extraction south—determined to reach Chani at Sietch Tabr before a second blade falls.",
                        "next": "b2_a08_e08",
                    },
                ],
            },
            {
                "text": "Seize Bijaz by the silk collar and vault backward through Otheym's inner vault before the blast wave hits.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dragging the squealing dwarf behind thick adobe masonry preserves your sole living key to the conspiracy, though stray radiation slashes hot across your brow as the lintel cracks inward.",
                        "next": "b2_a04_e01",
                    },
                    {
                        "text": "Otheym's dying house takes the outer concussion cleanly, collapsing the street arch behind you and leaving your smoke-choked escort cut off inside a glowing ring of fused glass.",
                        "next": "b2_a04_e08",
                    },
                    {
                        "text": "Dropping down Otheym's concealed water-cellar stair with the captive dwarf, you break out past the city skirt toward the silent erg—where Chani's truth waits beyond imperial stone.",
                        "next": "b2_a08_e08",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Drop instantly into the dry storm-fold posture, sealing nostrils and lids against the atomic flash-wave.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Desert instinct older than any throne curls your frame beneath the wind-shadow of the curb; though searing radiation still claims your eyes, your lungs stay clean and your command voice rings unbroken.",
                        "next": "b2_a04_e08",
                    },
                    {
                        "text": "The storm-fold spares your skin from flying vitrified brick as the stone burner burrows downward into Arrakis's crust, leaving a smoking shaft where Otheym's quiet crossroads stood a second ago.",
                        "next": "b2_a04_e01",
                    },
                    {
                        "text": "Even through seared smoke and molten glare, the ancient sandrider calm inside your chest turns like a compass needle away from Arrakeen's gilded ashes toward Sietch Tabr and the Golden Path.",
                        "next": "b2_a08_e08",
                    },
                ],
            },
        ],
    },
]
