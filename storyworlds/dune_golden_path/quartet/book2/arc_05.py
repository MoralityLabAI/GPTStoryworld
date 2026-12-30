"""Book II (Dune Messiah) — Arc 05: Bijaz's Triggers, Mohiam's Cage & Korba's Trial.

24 bespoke SweepWeave 0.1.9 encounters (b2_a05_e01 .. b2_a05_e24).
"""

from __future__ import annotations

ARC_SPECS: list[dict] = [
    {
        "id": "b2_a05_e01",
        "title": "The Dwarf in the Basalt Cell",
        "prose": (
            '"Beware the fool who sings in keys older than your guards." — From the Arrakeen Interrogation Rolls. '
            "Beneath the monumental Keep, the detention chamber reeks of charred ozone from the Stone Burner and stale melange tea. "
            "Paul walks unguided to the iron grille, his burned eye sockets shadowed beneath a silver brow-band. "
            "Inside, captured from Otheym's ruined hovel, the Tleilaxu dwarf Bijaz perches cross-legged on a dry cushion, smiling with wet, triangular teeth and humming a gentle nursery rhythm."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Stand motionless at the bars and force Bijaz to exhaust his riddles into unbroken imperial silence.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unblinking stillness unnerves the dwarf until his nursery cadence falters into clipped breathing, while Stilgar marvels quietly that an eyeless Emperor still reads every tremor in the vault.",
                        "next": "b2_a05_e09",
                    },
                    {
                        "text": "Bijaz claps softly and laughs at your stone posture, mocking a blind statue that thinks silence hides the tremble of grief behind its burned brow-band.",
                        "next": "b2_a05_e10",
                    },
                    {
                        "text": "The dwarf stops singing and bows deeply, yet his sudden compliance feels rehearsed—as though he wanted to measure exactly how many seconds pass before your sight slips.",
                        "next": "b2_a05_e11",
                    },
                ],
            },
            {
                "text": "Demand who bought Otheym's silence and threaten to hand Bijaz over to the Qizarate interrogators.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "At the mention of Qizarate chains, Bijaz's tongue flicks dryly across his lips and he slips out the nickname of Korba's courier before catching himself with a forced giggle.",
                        "next": "b2_a05_e10",
                    },
                    {
                        "text": "Stilgar stiffens beside you, warning under his breath that priestly torturers sully Fremen water-justice, while Bijaz grins wider because fury makes even a prophet sloppy.",
                        "next": "b2_a05_e11",
                    },
                    {
                        "text": "Bijaz feigns terror and babbles three false names in breathless cadence, letting you realize too late that his panic was staged to test your guards' loyalties.",
                        "next": "b2_a05_e09",
                    },
                ],
            },
            {
                "text": "Order Stilgar to bring clean spice coffee so the prisoner mistakes courtesy for relaxed vigilance.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cupping the warm mug, Bijaz relaxes his hunched shoulders and lets a stray Bene Tleilax proverb surface about vessels molded to carry another master's tune.",
                        "next": "b2_a05_e11",
                    },
                    {
                        "text": "The dwarf spills half the cup across the flagstones in theatrical clumsiness, sneering that desert hospitality cannot sweeten a cage built atop sixty-one billion graves.",
                        "next": "b2_a05_e09",
                    },
                    {
                        "text": "Stilgar approves your calm desert manners, never suspecting Bijaz just used the steaming cup to gauge the airflow and acoustic carry down the outer guard corridor.",
                        "next": "b2_a05_e10",
                    },
                ],
            },
            {
                "text": "[MENTAT] Map the interval between Bijaz's hummed syllables against known Tleilaxu hypnotic conditioning cadence.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The pattern snaps into crisp relief: Bijaz is no mere spy, but a living distorter engineered to strike a concealed tonal trigger buried inside another listener's cortex.",
                        "next": "b2_a05_e09",
                    },
                    {
                        "text": "Sensing your rapid calculation, Bijaz instantly scrambles his humming into discordant market rhymes, refusing to yield another clean sample without a steep verbal price.",
                        "next": "b2_a05_e11",
                    },
                    {
                        "text": "Your deduction locks onto the exact frequency, yet a colder tremor follows: the cadence matches not your own reflexes, but the rhythm of Duncan Idaho's old sword-drills.",
                        "next": "b2_a05_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e02",
        "title": "Harmonics of the Trigger-Phrase",
        "prose": (
            "The basalt vault rings like an upturned bronze bowl as Bijaz alters his pitch by a quarter-tone. "
            "His voice drops from childish squeak to velvety resonance, layering soft sibilants that crawl down the spine like desert centipedes. "
            "Paul senses the craftsmanship immediately—not pure Bene Gesserit Voice, yet an ugly Tleilaxu cousin fashioned to bypass rational judgment. "
            "Beyond the double plastone doors, Hayt waits on guard, his silver Tleilaxu eyes turned motionless toward the damp stone corridor."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Seal the outer baffle door immediately so not a single hummed overtone reaches Hayt's corridor.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Heavy felt-lined valves hiss shut around the threshold, draining the smirk from Bijaz's mouth as he realizes his carefully tuned snare has lost its intended target.",
                        "next": "b2_a05_e10",
                    },
                    {
                        "text": "Bijaz drums his small heels loudly against the iron frame, crowing that sealed doors only prove the mighty Emperor fears what his resurrected friend might suddenly remember.",
                        "next": "b2_a05_e11",
                    },
                    {
                        "text": "Hayt remains untouched in the hallway, yet your haste confirms to the dwarf exactly which member of the Keep carries a latent Tleilaxu compulsion inside his skull.",
                        "next": "b2_a05_e12",
                    },
                ],
            },
            {
                "text": "Let Bijaz complete the verse aloud while you record every syllable to dissect its command structure.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Listening without flinching, you isolate three inverted verbs that serve as key-words—a priming sequence meant to bind obedience to grief rather than direct threat.",
                        "next": "b2_a05_e11",
                    },
                    {
                        "text": "The final cadence leaks faintly beneath the sill, making Hayt's palm twitch toward his hilt before the ghola catches himself and stares down at his own fingers in dread.",
                        "next": "b2_a05_e12",
                    },
                    {
                        "text": "Bijaz finishes with a mocking bow, having slipped a secondary sleeper-word into the rhyme that bypassed your conscious ear and lodged quietly in the vault guards.",
                        "next": "b2_a05_e10",
                    },
                ],
            },
            {
                "text": "Disrupt his acoustic rhythm by tapping a harsh Fremen desert signal against the iron bars.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The uneven sand-walk percussion shatters Bijaz's smooth harmonic loop, leaving him coughing irritably as the stone walls refuse to carry his manufactured lullaby.",
                        "next": "b2_a05_e12",
                    },
                    {
                        "text": "The dwarf pivots seamlessly into matching your irregular beat with clapping hands, turning a desert survival code into an insolent parody of Fremen rhythm.",
                        "next": "b2_a05_e10",
                    },
                    {
                        "text": "Your jagged tapping breaks the trance, though Hayt outside recognizes the old desert watch-signal and wonders quietly why Muad'Dib suddenly distrusts a bound dwarf's voice.",
                        "next": "b2_a05_e11",
                    },
                ],
            },
            {
                "text": "[VOICE] Strike a counter-pitch through Bijaz's throat muscles that locks his vocal cords mid-cadence.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "One razor-calibrated syllable snaps Bijaz's jaw shut and pins him trembling against the stone bench, exposing the raw terror beneath his Tleilaxu theatrical mask.",
                        "next": "b2_a05_e10",
                    },
                    {
                        "text": "Bijaz gags against the vocal compulsion yet fights back with a high, wheezing whistle—proof his masters bred partial resistance to Bene Gesserit modulation into his nerves.",
                        "next": "b2_a05_e12",
                    },
                    {
                        "text": "The command silences the cell completely, yet as the echo fades you taste bitter irony: you just fought Tleilaxu conditioning using the Sisterhood's own oldest chain.",
                        "next": "b2_a05_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e03",
        "title": "The Living Recorder of Otheym's Alley",
        "prose": (
            "On a slate tray between the bars lie charred scraps recovered from Otheym's collapsed courtyard: a brass oil-lamp, a shredded courier seal, and the list of traitors the dying Fedaykin swore Bijaz knew by heart. "
            "Instead of answering directly, Bijaz curls his stubby fingers around his knees and recites riddles about a fat priest polishing a borrowed crown, a witch counting drops of royal seed, and a dancer with borrowed skin. "
            "Every word arrives wrapped in deliberate distortion."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Press Bijaz specifically on the gilded priest and demand the names of Korba's Qizarate accomplices.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bijaz tilts his round head and purrs that Korba loves a dead god far more than a walking one, inadvertently confirming the Panegyrist financed the Stone Burner's safe-house.",
                        "next": "b2_a05_e11",
                    },
                    {
                        "text": "The dwarf answers with six contradictory lists of lesser scribes, clouding the trail so thickly that Princess Irulan's listening-note records only babble and rumor.",
                        "next": "b2_a05_e12",
                    },
                    {
                        "text": "He hands you Korba's guilt with suspicious eagerness, leaving you certain the deeper conspirators sacrificed the loud priest precisely to keep your wrath occupied at court.",
                        "next": "b2_a05_e13",
                    },
                ],
            },
            {
                "text": "Question him about the dancer with borrowed skin who posed as Otheym's daughter Lichna.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A tiny flare of pride betrays Bijaz as he praises Scytale's artistry, letting slip that the Face Dancer still walks within Arrakeen wearing a modest servant's face.",
                        "next": "b2_a05_e12",
                    },
                    {
                        "text": "Bijaz shrinks back into wide-eyed innocence, insisting he remembers only a grieving girl bringing water to her father while imperial guards burned an entire street.",
                        "next": "b2_a05_e13",
                    },
                    {
                        "text": "Every detail he offers about Lichna matches Otheym's tragedy too smoothly, warning you that Scytale rehearsed Bijaz's confessions long before the Stone Burner flashed.",
                        "next": "b2_a05_e11",
                    },
                ],
            },
            {
                "text": "Have Irulan read Otheym's charred fragments aloud to watch which broken phrase breaks Bijaz's composure.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's trained imperial diction cuts crisply through the cell, catching a sharp blink from Bijaz when she reads the water-weight code linking the bomb to Guild freight.",
                        "next": "b2_a05_e13",
                    },
                    {
                        "text": "Bijaz mocks the Princess directly, calling her a sterile inkpot who writes histories because she cannot bear heirs—forcing Irulan's fingers to whiten around the parchment.",
                        "next": "b2_a05_e11",
                    },
                    {
                        "text": "Irulan conceals a subtle Bene Gesserit cadence inside her reading, signaling Bijaz silently while pretending to help you extract the names of her own fellow plotters.",
                        "next": "b2_a05_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Invert Bijaz's mirrored syntax word for word to reconstruct the unencrypted witness list.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Reversing every antonym strips away the jester's glaze: three Qizarate stewards, one Guild factor, and a Wallach IX courier step out of the nursery rhyme like ghosts.",
                        "next": "b2_a05_e11",
                    },
                    {
                        "text": "When you speak the decoded names aloud, Bijaz rocks violently and bites his own knuckle until blood wells—refusing to validate the final link leading back to Wallach IX.",
                        "next": "b2_a05_e13",
                    },
                    {
                        "text": "The inversion reveals the traitors cleanly, yet the last inverted couplet reads not as an indictment of enemies, but as a timetable for Chani's coming labor.",
                        "next": "b2_a05_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e04",
        "title": "Hayt's Metal Eyes in the Doorway",
        "prose": (
            "Bootsteps ring down the vaulted corridor, and Hayt enters carrying a sealed dispatch cylinder. "
            "The instant his metallic Tleilaxu eyes catch the glowglobe light, Bijaz stops slouching and sits rigid as a drawn bowstring. "
            "'Ah, little brother,' the dwarf coos in a syrupy alto, 'how heavy are the dead hands they stitched onto your wrists?' "
            "Hayt's jaw locks, a tiny tremor racing across his cheekbone as Zensunni stillness collides with buried laboratory conditioning."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Dismiss Hayt sharply from the vault before Bijaz can string two trigger-words together in his hearing.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt bows stiffly and withdraws at once, pausing at the archway just long enough to murmur his gratitude that you shielded a mind he himself cannot fully trust.",
                        "next": "b2_a05_e12",
                    },
                    {
                        "text": "The ghola bristles at being treated like an unstable blade, reminding you coldly that a Mentat cannot dissect a trap when his master hides the bait from him.",
                        "next": "b2_a05_e13",
                    },
                    {
                        "text": "Your swift order saves Hayt from the full refrain, yet Bijaz's pleased sigh confirms that even the two words 'little brother' left a tiny hairline crack behind.",
                        "next": "b2_a05_e14",
                    },
                ],
            },
            {
                "text": "Invite Hayt to stand beside the grille and analyze Bijaz's speech like a Mentat examining a forged tool.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Focusing his analytical trance cuts clean through the dwarf's syrupy cadence; Hayt identifies three planted guilt-anchors and steps back steadier than when he entered.",
                        "next": "b2_a05_e13",
                    },
                    {
                        "text": "Mid-sentence, Bijaz drops an octave and whispers of Atreides blood spilling on Caladan clay, sending Hayt's silver eyes widening in sudden, unexplained nausea.",
                        "next": "b2_a05_e14",
                    },
                    {
                        "text": "Hayt coolly catalogs the Tleilaxu syntax as a weapon aimed at you, never noticing his own thumb silently testing the catch on his concealed belt-knife.",
                        "next": "b2_a05_e12",
                    },
                ],
            },
            {
                "text": "Place your hand openly upon Hayt's unarmored shoulder to show Bijaz no whisper can wedge between you.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Beneath your palm you feel Hayt's pulse slow from combat speed to warm steadiness, as the old loyalty of Duncan Idaho stirs faintly beneath sterile Tleilaxu flesh.",
                        "next": "b2_a05_e14",
                    },
                    {
                        "text": "Bijaz titters darkly at the tableau, warning that a master who leans on a poisoned cane deserves the splinter when the wood snaps in his ribs.",
                        "next": "b2_a05_e12",
                    },
                    {
                        "text": "The gesture calms Hayt's surface tension, yet your fingertips register an unnatural flinch—not hatred of you, but a programmed horror at being touched by a blind prophet.",
                        "next": "b2_a05_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e05",
        "title": "The Scent of Axolotl Spice",
        "prose": (
            "Lowering his voice to an intimate purr, Bijaz leans his forehead against the cold iron until his breath mists the dark steel. "
            "'What is a dead beloved to the masters of Bandalong?' he whispers, rolling a single dry spice grain between thumb and forefinger. "
            "'Nothing but a recipe waiting for a warm tank and a lonely Emperor's signature.' "
            "Even inside his iron prescient track, Paul feels Chani's faint mortal fragrance rise painfully in memory—and realizes the Tleilaxu are already rehearsing their final ransom."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_OtherMemory",
        "npc": "char_guild_tleilax",
        "ally": "char_chani",
        "options": [
            {
                "text": "Reject the taunt with ice-cold calm, declaring that what lives once in desert flesh will never be bought from a vat.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your desert certainty strikes deeper than anger; Bijaz pulls back from the bars, momentarily rattled that an Emperor who loves fiercely still refuses the axolotl lure.",
                        "next": "b2_a05_e13",
                    },
                    {
                        "text": "Bijaz smiles thinly and replies that every grieving man swears high oaths while his woman still breathes, yet bargains differently beside a cooling water-shroud.",
                        "next": "b2_a05_e14",
                    },
                    {
                        "text": "Your refusal honors Fremen water-truth, though a dark crease widens in your inner vision: Chani's future remains shadowed precisely where the dwarf's cruel prophecy pointed.",
                        "next": "b2_a05_e15",
                    },
                ],
            },
            {
                "text": "Feign sudden hunger for Tleilaxu resurrection lore so Bijaz reveals who authorized the ransom offer.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Taking the bait greedily, Bijaz boasts that the price will be your CHOAM holdings and exile to Tupile—exposing the exact leverage Scytale intends to spring.",
                        "next": "b2_a05_e14",
                    },
                    {
                        "text": "The dwarf's sharp ears catch the slight hollowness in your breath; he wags a chiding finger and refuses to discuss Bandalong's prices with a dishonest buyer.",
                        "next": "b2_a05_e15",
                    },
                    {
                        "text": "You pry loose the outline of their bargain, yet merely speaking the possibility aloud leaves a bitter ache that feels dangerously close to real temptation.",
                        "next": "b2_a05_e13",
                    },
                ],
            },
            {
                "text": "Warn Bijaz that speaking Chani's name inside this Keep forfeits his life under Fremen kanly law.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The sudden lethality in your desert oath flattens Bijaz against the rear masonry, silencing his taunts as even a Tleilaxu instrument recognizes the scent of imminent blades.",
                        "next": "b2_a05_e15",
                    },
                    {
                        "text": "Bijaz spreads his palms meekly, reminding you that he never spoke a single name—and that your own leap to Chani told him everything he needed to know.",
                        "next": "b2_a05_e13",
                    },
                    {
                        "text": "The threat enforces immediate respect in the vault, yet word of your sudden flare soon reaches Chani's ears, sharpening her quiet dread over what your visions conceal.",
                        "next": "b2_a05_e14",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Anchor your grief in ancestral Fremen mourning-rites so the Tleilaxu lure finds no crack.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Generations of desert women who gave their dead clean to the moisture stills steady your pulse, turning Bijaz's monstrous promise into vulgar off-world noise.",
                        "next": "b2_a05_e13",
                    },
                    {
                        "text": "The ancient voices steady your posture, yet one harsh ancestral whisper mocks your tenderness, urging you to burn the dwarf and seize absolute control of the tanks.",
                        "next": "b2_a05_e15",
                    },
                    {
                        "text": "Bijaz stares in baffled frustration at your sudden serenity, realizing too late that his emotional scalpel slid harmlessly off a grief far older than one lifetime.",
                        "next": "b2_a05_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e06",
        "title": "Echoes of the Guild Tank",
        "prose": (
            "Paul presses the interrogation toward the misty blind spot hanging over every vision of the conspiracy: the Spacing Guild Navigator Edric, floating inside his amber tank of melange gas. "
            "Bijaz puffs his cheeks out, mimics the wet burble of a Steersman's gills, and sways side to side in cruel pantomime. "
            "'Muddy water hides the fish from the hawk,' he sings softly. "
            "Every time Paul strains his inner sight toward Wallach IX, that swirling orange haze smears the causal threads into opaque static."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Trace the outer rim of Edric's blind spot by questioning every Guild freight manifest Bijaz remembers.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even if the Navigator clouds the room, the spice tonnage needed to keep Edric's tank saturated leaves unmistakable ledgers—and Bijaz lets slip two off-world customs seals.",
                        "next": "b2_a05_e14",
                    },
                    {
                        "text": "Bijaz delights in reciting thirty bogus shipping schedules at dizzying speed, forcing Stilgar to snarl for quiet as the dwarf turns financial cross-examination into farce.",
                        "next": "b2_a05_e15",
                    },
                    {
                        "text": "Mapping the spice-gas shipments tightens your noose around the Guild embassy, though Edric's sudden silence warns that the Steersman now knows how you hunt him.",
                        "next": "b2_a05_e16",
                    },
                ],
            },
            {
                "text": "Threaten to starve the Guild's melange quota unless Edric withdraws his prescient shroud from Arrakeen.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bijaz's watery mockery stiffens at the reminder of your ultimate lever: whoever can destroy a thing controls it, and the Guild trembles whenever Muad'Dib touches spice flow.",
                        "next": "b2_a05_e15",
                    },
                    {
                        "text": "Stilgar mutters darkly that strangling the Guild drives desperate Navigators straight into the arms of Tleilaxu spice-synthetic experiments, a gamble even the desert fears.",
                        "next": "b2_a05_e16",
                    },
                    {
                        "text": "Your ultimatum shakes the dwarf's grin, yet a cold realization follows: threatening the spice cycle only accelerates the conspiracy's timetable before Chani reaches safety.",
                        "next": "b2_a05_e14",
                    },
                ],
            },
            {
                "text": "Accept the blind spot openly and ask Stilgar to hunt the plotters by old Fremen scout-craft instead.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's spine straightens with fierce relief; no Navigator's amber gas can blind desert trackers who read footprints, water-leaks, and bribed couriers in plain dust.",
                        "next": "b2_a05_e16",
                    },
                    {
                        "text": "Bijaz jeers that Fremen trackers move too slowly in marble corridors, claiming an invisible fish swims circles around sand-dwellers who have grown soft on imperial carpets.",
                        "next": "b2_a05_e14",
                    },
                    {
                        "text": "Relying on mortal scouts loosens prescience's suffocating grip on your mind, yet also exposes how thoroughly your own priesthood now resents Stilgar's old-guard authority.",
                        "next": "b2_a05_e15",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your inner gaze around Edric's smoky vortex to infer the missing mass from its wake.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Where time bends sharply around emptiness, you read the gravity of hidden actors: Reverend Mother Mohiam has already broken exile and descended into Arrakeen's orbit.",
                        "next": "b2_a05_e14",
                    },
                    {
                        "text": "Straining against the Navigator's interference sends knives of white fire behind your scorched eye sockets, leaving you gripping the grille while Bijaz watches hungrily.",
                        "next": "b2_a05_e16",
                    },
                    {
                        "text": "The gravitational inference exposes Mohiam's arrival cleanly, yet the price of staring into that vortex is tighter captivity to the single razor-thin future you dare walk.",
                        "next": "b2_a05_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e07",
        "title": "Alia's Warning at the Vault Gate",
        "prose": (
            "Alia glides into the subterranean corridor wrapped in emerald silk that smells sharply of raw spice essence and temple incense. "
            "Barely sixteen yet carrying millennia behind her brilliant blue-within-blue gaze, she stops short when Bijaz resumes his humming. "
            "Her slender hand flies to the crysknife at her hip. "
            "'Kill the dwarf tonight, Paul,' she murmurs too swiftly, her voice faintly layered with older, hungrier undertones. "
            "'His cadence wakes things inside my skull that should stay behind bolted doors.'"
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Refuse execution and order Alia away from the detention level until her spice-trance clears.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia flinches at the gentleness beneath your command, stepping back from the humming bars as the strained twin-tone fades from her breathing and her own youth returns.",
                        "next": "b2_a05_e15",
                    },
                    {
                        "text": "Her eyes flash with imperial wounded pride as she snaps that you treat your Regent like a fragile novice while conspirators bleed your household dry.",
                        "next": "b2_a05_e16",
                    },
                    {
                        "text": "She obeys and climbs toward the sunlit Temple, yet Bijaz's soft chuckle behind the steel tells you he already measured how dangerously close Alia walks to Abomination.",
                        "next": "b2_a05_e09",
                    },
                ],
            },
            {
                "text": "Ask Alia which ancestral voices stirred at Bijaz's song so you can map the Tleilaxu resonance.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Swallowing hard, Alia whispers that ancient Sisterhood memories recognized a broken breeding-chant—proof the Tleilaxu stole acoustic fragments directly from Wallach IX archives.",
                        "next": "b2_a05_e16",
                    },
                    {
                        "text": "Probing the clamoring voices rattles her fragile inner shield; she hisses in sudden vertigo and grips the basalt wall until her knuckles turn pale.",
                        "next": "b2_a05_e09",
                    },
                    {
                        "text": "Her admission hands you a vital clue against Mohiam, yet a cold shadow crosses your mind as a gravelly, uninvited laugh almost slips past Alia's lips.",
                        "next": "b2_a05_e15",
                    },
                ],
            },
            {
                "text": "Test her resolve by letting Alia question Bijaz directly under your silent blind watch.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia lashes Bijaz with lethal, crystalline precision that strips away his playful mask, forcing the dwarf to retreat to the back corner with trembling hands.",
                        "next": "b2_a05_e09",
                    },
                    {
                        "text": "Bijaz bows mockingly to 'Saint Alia of the Knife' and calls her a crowded house with thin walls, nearly provoking her to draw steel across the bars.",
                        "next": "b2_a05_e15",
                    },
                    {
                        "text": "She dominates the dwarf effortlessly, yet her sudden taste for cruelty frightens you more than Bijaz's riddles—for the priesthood already worships her fiercest moods.",
                        "next": "b2_a05_e16",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Share a steadying ancestral cadence with Alia to quiet the swarm behind her eyes.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your quiet brotherly cadence parts the clamoring ghosts like wind across sand, restoring Alia's clear composure as she breathes out in sudden, tear-rimmed relief.",
                        "next": "b2_a05_e15",
                    },
                    {
                        "text": "Something massive and rancorous inside her memory lunges against your offered bridge, forcing you to sever the link sharply before its malice spills into your own mind.",
                        "next": "b2_a05_e09",
                    },
                    {
                        "text": "Alia steadies and thanks you fiercely, yet you walk away chilled by what you glimpsed waiting patiently in the dark behind her adolescent courage.",
                        "next": "b2_a05_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e08",
        "title": "The Sealed Silence of Bijaz",
        "prose": (
            "Before Paul turns upward toward the upper prison wing where Reverend Mother Mohiam awaits, Bijaz's custody must be settled. "
            "Stilgar stands ready with a leather desert gag and acoustic baffles, while court Mentats argue that an unmuzzled dwarf under secret listening-cones may still betray Scytale's next signal. "
            "Squatting calmly in the shadow of the stone bench, Bijaz watches both men with bright, amused eyes—like a knife resting patiently inside a velvet sheath."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Seal Bijaz inside an acoustic isolation vault where neither Hayt nor any servant may hear his hum.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar bolts the triple-baffled vault himself and posts deafened veteran Fedaykin outside, severing Bijaz's acoustic reach across the Keep with clean desert thoroughness.",
                        "next": "b2_a05_e16",
                    },
                    {
                        "text": "Court analysts complain that locking the dwarf in total silence blinds your intelligence bureau right before Korba's trial, leaving Scytale free to improvise unseen.",
                        "next": "b2_a05_e09",
                    },
                    {
                        "text": "The isolation buys precious days for Hayt, yet Bijaz smiles serenely as the heavy door closes—confident that every wall in Arrakeen eventually leaks when grief strikes.",
                        "next": "b2_a05_e10",
                    },
                ],
            },
            {
                "text": "Leave Bijaz unmuzzled under hidden Mentat listening-cones so every muttered word is logged for clues.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Within two hours the acoustic cones capture Bijaz rehearsing a whispered timetable in Tleilaxu dialect, handing your analysts a clear link between Mohiam's arrival and the trial.",
                        "next": "b2_a05_e09",
                    },
                    {
                        "text": "Stilgar spits on the flagstones in disgust, warning that leaving a serpent's mouth unbound inside your own sietch invites a bite no clever scribe can cure.",
                        "next": "b2_a05_e10",
                    },
                    {
                        "text": "The listening-cones fill scroll after scroll with brilliant hints, though you suspect Bijaz detected the copper pickups immediately and is feeding you curated poison.",
                        "next": "b2_a05_e16",
                    },
                ],
            },
            {
                "text": "Transfer Bijaz quietly into Stilgar's personal desert custody outside the Qizarate's corrupt jurisdiction.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Removed from priestly jailers who might sell access to Korba's faction, Bijaz loses his easy messengers while Stilgar's fierce loyalty seals the cell tighter than iron.",
                        "next": "b2_a05_e10",
                    },
                    {
                        "text": "Korba's Qizarate marshals protest furiously at the bypass of temple authority, widening the breach between Arrakeen's gilded priests and the old desert Naibs.",
                        "next": "b2_a05_e16",
                    },
                    {
                        "text": "Stilgar guards the dwarf faithfully, never realizing that moving Bijaz near the Sietch Tabr courier route brings the little distorter one perilous step closer to Chani.",
                        "next": "b2_a05_e09",
                    },
                ],
            },
            {
                "text": "[VOICE] Plant a post-hypnotic stutter in Bijaz's tongue whenever he tries to sing a trigger-note.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Layered softly beneath a parting command, your vocal snare catches Bijaz's palate mid-hum and turns his weaponized melody into an awkward, harmless cough.",
                        "next": "b2_a05_e16",
                    },
                    {
                        "text": "The dwarf's eyes bulge as the stutter grips his throat, yet through sheer Tleilaxu muscle-discipline he forces out a dry hiss vowing his masters will unpick your knot.",
                        "next": "b2_a05_e10",
                    },
                    {
                        "text": "The vocal knot holds through the night, though Stilgar watches in uneasy reverence—wondering how thin the line has grown between Muad'Dib and the witches he imprisons.",
                        "next": "b2_a05_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e09",
        "title": "The Spider in the Imperial Cage",
        "prose": (
            '"She who weaves dynasties in darkness forgets that stone walls also listen." — From the Private Reflections of Muad\'Dib. '
            "In the Keep's highest detention chamber, Reverend Mother Gaius Helen Mohiam sits erect upon an austere basalt bench, her black Bene Gesserit aba draped like folded wings. "
            "Captured stepping off a Guild shuttle in defiance of imperial exile, the aged Truthsayer studies Paul's charred, sightless eye sockets without a flicker of pity—only the cold appraisal of a breeder inspecting a damaged prize."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Greet Mohiam by her formal Truthsayer title and remind her that she broke imperial banishment to enter Arrakeen.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your measured legal formality denies Mohiam the satisfaction of rattling you, forcing the old witch to drop her grand condescension and state her bargain plainly.",
                        "next": "b2_a05_e17",
                    },
                    {
                        "text": "Mohiam scoffs that imperial decrees are parchment blown across sand, insisting the Sisterhood answers to ten thousand years of human survival rather than a blind messiah.",
                        "next": "b2_a05_e18",
                    },
                    {
                        "text": "Irulan records your cool restraint from the viewing screen, secretly relieved that you have not ordered her mentor's immediate execution—yet terrified of what you know instead.",
                        "next": "b2_a05_e19",
                    },
                ],
            },
            {
                "text": "Confront her bluntly with the burned craters of your face and accuse Wallach IX of funding the Stone Burner.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "At the sight of raw J-ray scarring turned squarely toward her, Mohiam's Truthsayer composure cracks for half a heartbeat—proving the atomic weapon exceeded even her ruthless brief.",
                        "next": "b2_a05_e18",
                    },
                    {
                        "text": "The Reverend Mother replies icily that an Emperor who builds a fortress of fanaticism cannot weep when desperate enemies answer with forbidden fire.",
                        "next": "b2_a05_e19",
                    },
                    {
                        "text": "Her denial of the Stone Burner rings genuinely true in her throat muscles, warning you that Scytale and Edric are already double-crossing the Sisterhood inside their own cabal.",
                        "next": "b2_a05_e17",
                    },
                ],
            },
            {
                "text": "Invoke Lady Jessica's distant exile on Caladan to test whether Mohiam still blames her renegade pupil.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A flash of old bitterness crosses Mohiam's withered lips as she concedes Jessica's defiance bore a monster too brilliant for the Sisterhood to bridle.",
                        "next": "b2_a05_e19",
                    },
                    {
                        "text": "Mohiam snaps that your mother fled to green Caladan because she could not stomach watching her son drown the Imperium in holy blood.",
                        "next": "b2_a05_e17",
                    },
                    {
                        "text": "Mentioning Jessica softens the Truthsayer's guard for one instant, revealing that Wallach IX still exchanges coded letters with Caladan behind your back.",
                        "next": "b2_a05_e18",
                    },
                ],
            },
            {
                "text": "[VOICE] Command Mohiam to lower her Truthsayer gaze and sit silent until Muad'Dib grants leave to speak.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The pitch hits the exact nerve-center taught only to Reverend Mothers; Mohiam's chin drops against her will, and her gnarled fingers dig white furrows into her black sleeves.",
                        "next": "b2_a05_e17",
                    },
                    {
                        "text": "She trembles under the compulsion yet forces her chin half-upright through sheer prana-bindu agony, rasping that a boy who stole his mother's art still lacks wisdom.",
                        "next": "b2_a05_e19",
                    },
                    {
                        "text": "You bend the greatest Truthsayer of the Sisterhood to your cadence, yet the triumph tastes faintly of Harkonnen iron—exactly the tyranny you swore never to resemble.",
                        "next": "b2_a05_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e10",
        "title": "The Seed of Atreides",
        "prose": (
            "Mohiam leans forward, her wrinkled palms pressed together like dry parchment. "
            "With clinical serenity she lays bare why she risked death to enter Arrakeen: the Sisterhood will not let the priceless Kwisatz Haderach genes perish in desert strife. "
            "She proposes a cold bargain—surrender Atreides seed for artificial insemination on Wallach IX, or preserve the line through union with his own sister Alia, as ancient pharaohs once did. "
            "In return, the Bene Gesserit will stay their hand against Chani."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Spurn the Sisterhood's breeding ledger outright and declare that Atreides blood will never become cattle for Wallach IX.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your fierce revulsion rings clean across the stone room; Mohiam's eyelids flutter shut in bitter defeat as she grasps that threats cannot bend Atreides sovereignty.",
                        "next": "b2_a05_e18",
                    },
                    {
                        "text": "Mohiam hisses that ninety generations of disciplined breeding are worth more than one stubborn prophet's pride, warning that nature will punish your refusal ruthlessly.",
                        "next": "b2_a05_e19",
                    },
                    {
                        "text": "Denying her preserves your autonomy, yet deep inside your vision you recognize a chilling truth: the Sisterhood's desperation means Chani's pregnancy has already escaped their control.",
                        "next": "b2_a05_e20",
                    },
                ],
            },
            {
                "text": "Counter-bargain coldly: promise Chani's child will live free of Sisterhood plots in exchange for Mohiam's life.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mohiam weighs your counter-offer with sharp political realism, acknowledging that a living Atreides heir bred openly is still better for Wallach IX than an extinguished line.",
                        "next": "b2_a05_e19",
                    },
                    {
                        "text": "She sneers that an old woman's remaining breath is cheap coin compared to the Kwisatz Haderach genome, daring you to summon the executioner right now.",
                        "next": "b2_a05_e20",
                    },
                    {
                        "text": "The negotiation pauses open hostilities, though Alia—listening through the ceiling vent—grows cold with fury that you would bargain even an inch with the witches who named her Abomination.",
                        "next": "b2_a05_e18",
                    },
                ],
            },
            {
                "text": "Explode with desert fury at her mention of Alia and remind Mohiam that Fremen law flays violators of kin.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your desert thunder slams Mohiam back against the stone, reminding the Sisterhood that Muad'Dib is not some decadent Corrino princeling to be mated like a show-hound.",
                        "next": "b2_a05_e20",
                    },
                    {
                        "text": "Mohiam smiles thinly through her shock, observing that outraged morality sounds quaint from an Emperor whose legions have already sterilized ninety planets.",
                        "next": "b2_a05_e18",
                    },
                    {
                        "text": "Your fierce defense shields Alia's honor, yet your very rage confirms to the sharp-eared Truthsayer how vulnerable your pre-born sister truly is inside the Temple.",
                        "next": "b2_a05_e19",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Confront Mohiam with the Sisterhood's own buried failure—the genetic dead end their breeding plan risks.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Speaking in rhythms drawn from both male and female ancestral gulfs, you expose how Wallach IX's narrow inbreeding courts stagnation—leaving Mohiam pale and utterly speechless.",
                        "next": "b2_a05_e18",
                    },
                    {
                        "text": "Mohiam recoils as though struck by lightning, whispering the forbidden curse 'Abomination' while trying desperately to shut her ears against the male ancestral abyss.",
                        "next": "b2_a05_e20",
                    },
                    {
                        "text": "Your revelation shatters her breeding pride, yet glimpsing the long genetic horizon ahead forces your own breath to hitch at the monstrous sacrifice the Golden Path demands.",
                        "next": "b2_a05_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e11",
        "title": "The Shadow of Caladan's Gom Jabbar",
        "prose": (
            "Twelve years collapse into the stale air of the basalt cell. "
            "Mohiam lifts two gnarled fingers slowly, mimicking the poisoned meta-cyanide needle she once held at Paul's neck in Castle Caladan's morning room. "
            "'Your hand stayed inside the box of pain, Paul Atreides,' she murmurs softly, testing the cadence of her old mastery. "
            "'You proved yourself human then. Tell me now, blind Emperor of sixty-one billion corpses: is it still a human standing in front of my cage?'"
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Answer steadily that a human endures terrible choices without handing humanity over to secret breeders.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unhurried reply strips the needle-memory of its sting; even Mohiam's keen Truthsayer ear finds neither boast nor self-deception in the quiet gravity of your tone.",
                        "next": "b2_a05_e19",
                    },
                    {
                        "text": "Mohiam lets out a dry rasp of laughter, insisting that every tyrant in recorded history calls his slaughter a painful necessity endured for the species.",
                        "next": "b2_a05_e20",
                    },
                    {
                        "text": "You claim humanity aloud with firm pride, yet Princess Irulan outside wonders silently whether an oracle trapped inside his own future still possesses free human will.",
                        "next": "b2_a05_e21",
                    },
                ],
            },
            {
                "text": "Admit the blood of the Jihad openly and tell Mohiam that the Sisterhood's Missionaria myths forged the furnace.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Turning the indictment squarely back onto the Missionaria Protectiva shakes Mohiam's posture; she cannot deny the Sisterhood planted the Lisan al-Gaib legends in Fremen blood.",
                        "next": "b2_a05_e20",
                    },
                    {
                        "text": "Mohiam fires back that legends are mere shelter in a storm—it was Paul Muad'Dib who chose to ride that shelter across ten thousand burning worlds.",
                        "next": "b2_a05_e21",
                    },
                    {
                        "text": "Your candid reckoning forces a grudging silence between captor and prisoner, yet leaves Irulan scribbling furiously—knowing this confession could shatter the Qizarate's orthodoxy.",
                        "next": "b2_a05_e19",
                    },
                ],
            },
            {
                "text": "Remind her that the animal chews off its own leg to escape a trap, while you still choose which snare to spring.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Throwing her own Caladan maxim back across the years silences the Reverend Mother; she bows her hooded head a fraction, acknowledging the terrifying scale of your patience.",
                        "next": "b2_a05_e21",
                    },
                    {
                        "text": "Mohiam murmurs bitterly that a hunter who waits too long inside his own snare bleeds out before the quarry ever steps within reach of his teeth.",
                        "next": "b2_a05_e19",
                    },
                    {
                        "text": "Your cold proverb awes the listening guards, yet deep inside your chest you recognize the cruel joke: right now, prescience is the box burning your flesh.",
                        "next": "b2_a05_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e12",
        "title": "Irulan's Silver Vial",
        "prose": (
            "Paul shifts half a pace toward the lattice screen where Princess Irulan stands frozen in pearl-gray silk. "
            "Between Mohiam's quiet cage and Chani's dining table stretches an invisible thread: the tasteless Bene Gesserit contraceptive slipped daily into Chani's meals to deny the Emperor a Fremen heir. "
            "Neither woman speaks, yet the silence in the corridor smells of bitter almonds and old court betrayal. "
            "Mohiam's pale eyes flick once toward her royal pupil, calculating whether Paul already holds the proof."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Spare Irulan public exposure before Mohiam, letting her know privately that her secret poison saved Chani's life longer.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A sharp, silent intake of breath escapes Irulan behind the lattice as she grasps the awful mercy in your voice—turning her guilt into stunned, fragile devotion.",
                        "next": "b2_a05_e20",
                    },
                    {
                        "text": "Mohiam guesses your forbearance instantly and mocks you for sparing a barren wife out of sentimental grief, widening the gulf between Princess and Truthsayer.",
                        "next": "b2_a05_e21",
                    },
                    {
                        "text": "Shielding Irulan protects the fragile days you have left with Chani, yet your hidden prescient reason feels crueler than wrath—for childbirth itself is Chani's doom.",
                        "next": "b2_a05_e22",
                    },
                ],
            },
            {
                "text": "Summon Irulan directly before the bars and expose the contraceptive conspiracy between pupil and Reverend Mother.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan steps forward pale as chalk, her careful imperial poise cracking as she confesses she acted to stop a war of succession—breaking Mohiam's hold over her at last.",
                        "next": "b2_a05_e21",
                    },
                    {
                        "text": "Mohiam shields her pupil coldly, declaring that Princess Irulan merely obeyed the legitimate dynastic contract sealed when House Atreides seized the Lion Throne.",
                        "next": "b2_a05_e22",
                    },
                    {
                        "text": "The confrontation breaks the poison chain immediately, yet accelerates the very fertility diet Chani will soon demand—pulling the shadow of the birth-chamber closer.",
                        "next": "b2_a05_e20",
                    },
                ],
            },
            {
                "text": "Forbid Irulan any further private audience with Mohiam and place her correspondence under Fedaykin seal.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cutting the courier wire between cell and royal wing isolates Mohiam completely, leaving Irulan bowing stiffly with an unexpected flicker of relief in her posture.",
                        "next": "b2_a05_e22",
                    },
                    {
                        "text": "Irulan protests calmly that sealing a Princess Consort's letters like a common felon will scandalize the Landsraad houses already whispering of tyranny on Arrakis.",
                        "next": "b2_a05_e20",
                    },
                    {
                        "text": "Your guards seize her silver ink-case cleanly, yet Mohiam's serene smile reveals the Sisterhood's instructions were memorized by Irulan months before the Stone Burner flashed.",
                        "next": "b2_a05_e21",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-check the pharmacy seals on Irulan's tray to trace whether Scytale tampered with the dosage.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Minute metabolic discrepancies expose a chilling twist: Irulan's contraceptive was pure Sisterhood craft, yet a Tleilaxu kitchen-substitute was poised to switch it for lethal toxin.",
                        "next": "b2_a05_e20",
                    },
                    {
                        "text": "Irulan gasps aloud at your deduction, realizing how narrowly the Tleilaxu used her jealousy as cover for murder—while Mohiam's face turns stone-hard with furious betrayal.",
                        "next": "b2_a05_e22",
                    },
                    {
                        "text": "Your analysis saves Chani from immediate poisoning and fractures the conspiracy from within, yet confirms that no meal inside the monumental Keep is safe any longer.",
                        "next": "b2_a05_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e13",
        "title": "The Truthsayer's Blindness",
        "prose": (
            '"To walk without eyes along a path already seen is to learn how heavy every footstep truly weighs." — From the Zensunni Chronicles of Arrakeen. '
            "Reverend Mother Mohiam lifts her dark sleeve suddenly, testing Paul with a silent feint toward the steel lattice. "
            "Without a flicker of hesitation, Paul turns his charred, empty sockets precisely toward the blue vein beating beneath her ear. "
            "For the first time in a century, genuine chill touches the Truthsayer's bones as she watches a blind man look straight through stone and darkness."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Describe the exact stitch of her frayed hem so Mohiam dreads a sight beyond Sisterhood comprehension.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mohiam's fingers freeze mid-gesture and draw slowly back into her sleeves, awed into reluctant silence as Stilgar nods fiercely beside the doorway at Muad'Dib's uncanny sight.",
                        "next": "b2_a05_e21",
                    },
                    {
                        "text": "Recovering swiftly, the Truthsayer calls your vision a brittle parlor trick—deducing aloud that any shock outside your memorized script will plunge you into helpless darkness.",
                        "next": "b2_a05_e22",
                    },
                    {
                        "text": "Your eerie accuracy terrifies the Reverend Mother cleanly, yet performing the miracle traps you even tighter inside the exact second-by-second track you dare not deviate from.",
                        "next": "b2_a05_e23",
                    },
                ],
            },
            {
                "text": "Confess candidly that vision is a cage rather than freedom, challenging Mohiam to imagine living inside stone time.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "An unexpected flicker of pity softens Mohiam's hawkish gaze; for one fleeting moment she sees not a rogue Kwisatz Haderach, but a prisoner bound to a terrible loom.",
                        "next": "b2_a05_e22",
                    },
                    {
                        "text": "Stilgar shifts uncomfortably behind you, unsettled to hear his Mahdi admit weakness before a captive Bene Gesserit witch who still conspires against House Atreides.",
                        "next": "b2_a05_e23",
                    },
                    {
                        "text": "Your honesty humbles the room, yet Mohiam's keen mind immediately files the confession away—recognizing that a prophet who hates his script longs secretly for someone to break it.",
                        "next": "b2_a05_e21",
                    },
                ],
            },
            {
                "text": "Ignore her feint completely and ask Stilgar to inspect the room's air-vents as if Mohiam were already dust.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Treating the Sisterhood's senior Truthsayer like a passing windstorm wounds her pride deeper than any insult, while Stilgar grins thinly and inspects the seals with quiet satisfaction.",
                        "next": "b2_a05_e23",
                    },
                    {
                        "text": "Mohiam snaps that pretending not to see a dagger never stopped steel from opening a belly, warning that your desert arrogance blinds you worse than J-rays ever did.",
                        "next": "b2_a05_e21",
                    },
                    {
                        "text": "Your cool dismissal wins Stilgar's approval, yet your turned shoulder lets Mohiam trade one brief, silent finger-sign with an unnoticed servant sweeping the outer threshold.",
                        "next": "b2_a05_e22",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the unspooled moment three seconds ahead and answer Mohiam's question before she speaks it.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "When your calm reply matches the exact words forming on her tongue, Mohiam actually steps backward—shaken to her marrow by an oracle who outpaces even Truthsayer perception.",
                        "next": "b2_a05_e21",
                    },
                    {
                        "text": "The three-second leap costs a blinding spike of vertigo behind your temple; Mohiam spots the hairline tremor in your jaw and smiles with grim, clinical triumph.",
                        "next": "b2_a05_e23",
                    },
                    {
                        "text": "Stilgar murmurs a protective prayer to Shai-Hulud in hushed awe, yet you feel the terrifying cost: speaking the future early locks its iron teeth irreversibly shut.",
                        "next": "b2_a05_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e14",
        "title": "Chani's Mercy and the Iron Bar",
        "prose": (
            "Mohiam lowers her voice until only Paul can hear across the cold bronze grate, dropping imperial politics for the single raw nerve inside his chest. "
            "'Chani carries the mark of shortened breath, Muad'Dib,' she murmurs softly. "
            "'Even your desert herbalists cannot save her once the birth-hour strikes—unless the Sisterhood's secret physiological arts attend her bed.' "
            "Her dark eyes glitter with patient calculation: trade one sterile phial of Atreides seed for Wallach IX, and she promises to bargain with death itself on Chani's behalf."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Refuse her medical bargain fiercely and swear Chani will bear her child among Fremen water-sisters, never witches.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your fierce refusal cuts straight through Mohiam's bargaining table; she draws her black hood closer, recognizing that desert loyalty will not trade its beloved to laboratory hands.",
                        "next": "b2_a05_e22",
                    },
                    {
                        "text": "Mohiam whispers pitilessly that Fremen midwives cannot mend metabolic damage left by long poisoning, calling your stubborn devotion the quiet murder of the woman you love.",
                        "next": "b2_a05_e23",
                    },
                    {
                        "text": "You keep Chani free of Wallach IX's talons, yet walk away from the grate carrying a leaden certainty that neither witch nor midwife can unwrite Sietch Tabr's night.",
                        "next": "b2_a05_e24",
                    },
                ],
            },
            {
                "text": "Demand proof that Bene Gesserit physicians can actually prolong Chani's life without enslaving her unborn child.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pressed for clinical specifics, Mohiam hesitates a fraction too long—betraying that Wallach IX has no true cure, only desperation to get their hands inside the birth-chamber.",
                        "next": "b2_a05_e23",
                    },
                    {
                        "text": "Mohiam insists no physician reveals secrets to an unbelieving jailer, dangling the faint possibility of Chani's survival just far enough to bruise your iron composure.",
                        "next": "b2_a05_e24",
                    },
                    {
                        "text": "Your brief willingness to listen reveals the exact width of your mortal wound, convincing Mohiam that love—not armies—remains the surest blade against the Atreides throne.",
                        "next": "b2_a05_e22",
                    },
                ],
            },
            {
                "text": "Warn Mohiam softly that if Chani dies with Sisterhood poison in her veins, no sanctuary on Wallach IX will endure.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The quiet, absolute gravity of your vow drains the blood from Mohiam's cheeks; for once she understands that Muad'Dib does not bluster when naming a blood-debt.",
                        "next": "b2_a05_e24",
                    },
                    {
                        "text": "Mohiam tilts her chin upward in grim defiance, answering that the Sisterhood outlived far fiercer emperors and will endure even if Arrakis burns its own throne.",
                        "next": "b2_a05_e22",
                    },
                    {
                        "text": "Your threat silences her bargaining instantly, yet you hear the hollow echo of the Jihad inside your own words—reminding you how easily love turns an Emperor into a scourge.",
                        "next": "b2_a05_e23",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Reach into Jessica's taught prana-bindu lore to test Mohiam's claim against true Sisterhood physiology.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ancient Bene Gesserit medical memory confirms your dread and frees you from her trap: the accelerated spice fertility diet cannot be reversed, proving Mohiam's offer is pure bluff.",
                        "next": "b2_a05_e22",
                    },
                    {
                        "text": "Calling upon Jessica's bitter maternal memories stirs an ache of homesickness for Caladan's rain, forcing you to steady your voice before Mohiam reads the crack.",
                        "next": "b2_a05_e24",
                    },
                    {
                        "text": "You dismantle her lie with quiet clinical precision, yet the ancient healers inside your memory whisper an even stranger warning: Chani carries not one blazing heartbeat, but a veiled shadow.",
                        "next": "b2_a05_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e15",
        "title": "The Wallach IX Ledger of Conspirators",
        "prose": (
            "Paul lays three intercepted wax seals along the brass sill between them: the amber signet of Guild Navigator Edric, the pale silver glyph of Tleilaxu Face Dancer Scytale, and the faint crimson cipher of Wallach IX. "
            "For millennia the Sisterhood despised Tleilaxu flesh-vats as filthy abominations; seeing their marks linked upon one parchment smells of desperate panic. "
            "Mohiam's fingers twitch slightly inside her dark sleeves as Paul turns the interrogation from dynastic seed to outright treason against the Imperium."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Expose the hypocrisy of Reverend Mothers climbing into bed with dirty Tleilaxu axolotl masters to topple an Atreides.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A flash of genuine revulsion breaks across Mohiam's face—confirming the Sisterhood loathes Scytale almost as fiercely as you do, and that their coalition is already rotting apart.",
                        "next": "b2_a05_e23",
                    },
                    {
                        "text": "Mohiam answers coldly that drowning women do not inspect the lineage of the driftwood they seize, declaring your prescient tyranny forced old rivals into one boat.",
                        "next": "b2_a05_e24",
                    },
                    {
                        "text": "Your taunt drives a sharp wedge between Wallach IX and Bandalong, yet also warns Mohiam that you have not yet traced which third faction bankrolled the Qizarate rebels.",
                        "next": "b2_a05_e17",
                    },
                ],
            },
            {
                "text": "Offer Mohiam quiet exile back to Wallach IX if she signs a Truthsayer affidavit naming Korba and Edric's intermediaries.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Recognizing Korba as expendable chaff, Mohiam trades two Qizarate courier names for the promise of leniency—tightening the legal noose ahead of the Naibs' tribunal.",
                        "next": "b2_a05_e24",
                    },
                    {
                        "text": "Mohiam spits dryly at the parchment, refusing to betray Guild passage rights when Wallach IX depends upon Heighliners to move every Sister across the Known Universe.",
                        "next": "b2_a05_e17",
                    },
                    {
                        "text": "She offers half-truths naming Korba's minor clerks while artfully protecting Edric's amber tank, reminding you that even a caged witch bargains for the next century.",
                        "next": "b2_a05_e23",
                    },
                ],
            },
            {
                "text": "Seal the three wax tokens into evidence to display before the Council of Naibs as proof of foreign encirclement.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mohiam's jaw tightens as she realizes the Naibs will read foreign collusion as blood-treason, uniting wavering desert tribes behind your throne before Korba can preach.",
                        "next": "b2_a05_e17",
                    },
                    {
                        "text": "She warns calmly that whipping Fremen xenophobia higher will only ignite fresh planetary slaughters your own priests can no longer control once the banners lift.",
                        "next": "b2_a05_e23",
                    },
                    {
                        "text": "The seals guarantee Korba's condemnation in the Great Hall, yet displaying foreign plots publicly hands Alia's zealots the exact pretext they crave for a temple purge.",
                        "next": "b2_a05_e24",
                    },
                ],
            },
            {
                "text": "[MENTAT] Trace the Guild tariff stamps on the wax seals to pinpoint which off-world shipping lane carried the Stone Burner.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "By weight-class and customs ink you reconstruct the exact Heighliner transit: Korba's pilgrimage barges smuggled the weapon through Arrakeen port beneath holy Qizarate seals.",
                        "next": "b2_a05_e23",
                    },
                    {
                        "text": "Mohiam watches your rapid deduction with cold dread, yet refuses to confirm whether Edric or Korba signed the final unloading manifest at the desert spaceport.",
                        "next": "b2_a05_e17",
                    },
                    {
                        "text": "Your computation seals Korba's guilt beyond question, yet leaves one disturbing anomaly dangling in the cargo tonnage—something far smaller than an atomic device also entered the city.",
                        "next": "b2_a05_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e16",
        "title": "Sentence Beneath the Stone Vault",
        "prose": (
            "The interrogation ends with neither blood spilled nor pardon signed. "
            "Paul stands at the heavy bronze door while Stilgar waits with iron manacles and a blank execution warrant bearing Alia's eager crimson ink. "
            "Inside the bare cell, Reverend Mother Mohiam folds her weathered hands serenely into her black sleeves, prepared to embrace martyrdom if it rouses the Sisterhood—or wait out a blind Emperor if he shows mercy. "
            "Every word Paul leaves behind will echo down the corridors of the Keep."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Deny Mohiam martyrdom: keep her alive in strict basalt isolation and forbid Alia from entering her cell.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar seals the warrant unexecuted and posts his oldest desert veterans at the lock, depriving Wallach IX of a martyred saint while holding their senior voice hostage.",
                        "next": "b2_a05_e24",
                    },
                    {
                        "text": "Mohiam murmurs with dry irony that sparing a caged spider only works so long as the jailer never turns his eyes away—and reminds you that your own sister hates mercy.",
                        "next": "b2_a05_e17",
                    },
                    {
                        "text": "Your restraint honors imperial law today, yet Stilgar quietly warns you that Alia's fierce impatience in the Temple may not wait forever for your permission.",
                        "next": "b2_a05_e18",
                    },
                ],
            },
            {
                "text": "Condemn her quietly under conditional decree: her life remains forfeit the moment any conspirator harms Chani.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Binding Mohiam's neck directly to Chani's safety speaks a desert blood-oath even Wallach IX respects; the Truthsayer inclines her head slowly, accepting the grim equation.",
                        "next": "b2_a05_e17",
                    },
                    {
                        "text": "Stilgar frowns over the half-measure, muttering that a viper kept alive as a wager still strikes the hand feeding it when the keeper grows tired.",
                        "next": "b2_a05_e18",
                    },
                    {
                        "text": "The conditional sentence chills the cell into submission, yet you feel the weight of prophecy behind your own oath—knowing how perilously thin Chani's thread already runs.",
                        "next": "b2_a05_e24",
                    },
                ],
            },
            {
                "text": "Strip her of every Bene Gesserit cipher and order her held as an unindicted witness for Korba's public tribunal.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Reducing a Reverend Mother to a subpoenaed witness in a Fremen courtroom stings Mohiam's ancient dignity sharply while arming your tribunal with terrifying credibility.",
                        "next": "b2_a05_e18",
                    },
                    {
                        "text": "Stilgar warns bluntly that bringing a witch into the Naibs' hall invites Vocal manipulation among the younger sietch leaders who never learned to guard their ears.",
                        "next": "b2_a05_e24",
                    },
                    {
                        "text": "Your legal maneuver traps Mohiam inside imperial bureaucracy, though her calm smile as the bronze bolt slides shut hints she welcomes any stage with a crowded gallery.",
                        "next": "b2_a05_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e17",
        "title": "The Hall of the Gilded Qizarate",
        "prose": (
            '"The priesthood always loves the prophet best after the desert has claimed his tongue." — From Princess Irulan\'s Analysis of the Arrakeen Crisis. '
            "Beneath towering amber-stained lancets in the Keep's Great Hall, twenty-four desert Naibs sit in rough stillsuit cloaks facing rows of perfumed Qizarate prelates. "
            "At the center stands Korba the Panegyrist—once a fierce Fedaykin fighter, now sleek in gold-hemmed vestments—smiling tightly as Stilgar lays an unsheathed crysknife across the black basalt judgment table."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Open the tribunal under austere Fremen sietch law, stripping away every gilded Qizarate liturgical title.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A deep murmur of desert approval ripples through the older Naibs as Stilgar taps his blade once—reminding Korba that before he became Panegyrist, he swore a water-oath in dust.",
                        "next": "b2_a06_e01",
                    },
                    {
                        "text": "Younger off-world priests hiss behind their velvet sleeves, whispering that discarding sacred protocol insults the very pilgrims whose tithes built Arrakeen's monumental Keep.",
                        "next": "b2_a06_e02",
                    },
                    {
                        "text": "Invoking raw desert law humbles Korba's clerical pride immediately, yet Princess Irulan notes quietly how sharply the old code cuts against an eyeless Emperor standing on the dais.",
                        "next": "b2_a11_e01",
                    },
                ],
            },
            {
                "text": "Allow Korba full imperial ceremony so the Naibs witness his bloated vanity contrasting with their desert scars.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Korba struts into the trap immediately, his jeweled rings flashing beneath incense smoke while weathered sietch elders exchange disgusted glances over his perfumed soft hands.",
                        "next": "b2_a06_e02",
                    },
                    {
                        "text": "The theatrical pomp works on the crowded pilgrim balcony, where hundreds of off-world devotees bow instinctively at Korba's sweeping blessings and chant his holy verses.",
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": "Giving Korba rope exposes his corruption clearly to the Naibs, though Stilgar frowns in bitter grief seeing how deeply off-world theater has rotted the Fremen council.",
                        "next": "b2_a06_e01",
                    },
                ],
            },
            {
                "text": "Have Irulan read the formal imperial bill of indictment aloud before Korba can seize the room with oratory.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's cool, unadorned imperial voice lists stolen tithes and smuggled atomic seals without flourish, pinning Korba beneath cold dates and water-weights before he can preach.",
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": "Korba interrupts smoothly, mocking the Council for letting a Corrino princess who never rode a sandworm pronounce judgment over a veteran of the Shield Wall.",
                        "next": "b2_a06_e01",
                    },
                    {
                        "text": "The crisp legal opening steadies the tribunal, yet the sight of Irulan reading treason charges quietly chills her fellow conspirators watching from the shaded pillars.",
                        "next": "b2_a06_e02",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop a low imperial command across the echoing hall that silences every Qizarate whisper at once.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Every gilded prelate freezes mid-breath as the calibrated undertone vibrates through the basalt floor, stripping Korba of his cheering choir in a single effortless stroke.",
                        "next": "b2_a06_e01",
                    },
                    {
                        "text": "The hall obeys instantly, yet Korba's eyes gleam beneath his lowered brow as he mutters softly that only a frightened tyrant silences priests inside his own temple.",
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": "Total stillness settles across the chamber, though Stilgar glances sidelong at your blind face—disturbed by how effortlessly your Voice bends free Fremen like obedient servants.",
                        "next": "b2_a06_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e18",
        "title": "The Accusation of the Stone Burner",
        "prose": (
            "Paul descends three basalt steps without a guide, halting exactly one palm's breadth from the judgment table. "
            "Slowly he lifts his silver brow-band just high enough for the front tier of Naibs to look directly into the dark, scorched hollows where J-rays melted his eyes. "
            "A sharp collective hiss cuts through the chamber as Paul lays out the courier path linking the outlawed atomic Stone Burner from Otheym's ruined alley straight back to Korba's Qizarate grain-barges."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_stilgar",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Trace every port seal and bribed steward calmly until Korba's alibi collapses beneath undeniable logistics.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Date by date, cargo-weight by cargo-weight, your unadorned evidence strips away Korba's bluster until even his Qizarate deputies pull their robes away from his bench.",
                        "next": "b2_a06_e02",
                    },
                    {
                        "text": "Korba protests loudly that rogue lower clerks forged his holy seal, insisting no veteran who bled beside Muad'Dib at Arrakeen would touch a Landsraad-banned atomic.",
                        "next": "b2_a06_e03",
                    },
                    {
                        "text": "Your methodical case convinces the Naibs cleanly, yet a quiet Guild observer in the balcony slips out through a side arch—carrying news of your precision straight to Scytale.",
                        "next": "b2_a11_e02",
                    },
                ],
            },
            {
                "text": "Appeal straight to the Naibs' blood-memory of the Great Convention and the horror of atomic fire in Arrakeen's slums.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invoking the shattered families and blinded children of the old quarter ignites honest desert outrage, turning even hesitant young Naibs fiercely against the gilded priest.",
                        "next": "b2_a06_e03",
                    },
                    {
                        "text": "One hard-eyed Fedaykin commander mutters darkly that House Atreides itself broke the Shield Wall with atomics twelve years ago, blurring the moral boundary you tried to draw.",
                        "next": "b2_a11_e02",
                    },
                    {
                        "text": "The chamber roars for Korba's blood, yet Stilgar grips your elbow tightly—warning that rage awakened in this hall will soon spill out across the Temple Plaza.",
                        "next": "b2_a06_e02",
                    },
                ],
            },
            {
                "text": "Challenge Korba to swear upon his own water before Stilgar's naked crysknife that he never met Scytale's couriers.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Faced with the sacred desert blade he once revered, Korba's throat spasms and his glib eloquence dies completely—damning him in Fremen eyes faster than any scroll.",
                        "next": "b2_a11_e02",
                    },
                    {
                        "text": "Korba lays his fat palm brazenly over the crysknife and swears a glib false oath, banking on the younger city-born guards no longer fearing the desert's old curse.",
                        "next": "b2_a06_e02",
                    },
                    {
                        "text": "The desert challenge splits the room right down the seam between Sietch Tabr veterans and Arrakeen bureaucrats, exposing how irreconcilable your two empires have become.",
                        "next": "b2_a06_e03",
                    },
                ],
            },
            {
                "text": "[MENTAT] Expose the exact metallurgical trace linking the Stone Burner's fuel casing to Korba's smuggled spice-tithe vaults.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Citing isotopic alloys stamped only on Ixian-forged reliquary crates leaves Korba gasping like a landed fish as Stilgar orders two bailiffs directly behind the Panegyrist's chair.",
                        "next": "b2_a06_e02",
                    },
                    {
                        "text": "Your clinical reconstruction dazzles the scribes, yet several old Naibs scowl suspiciously at off-world metallurgical jargon they cannot verify with their own hands.",
                        "next": "b2_a11_e02",
                    },
                    {
                        "text": "The forensic trail locks Korba's vault to the detonation, yet proves he was merely the mule—someone far subtler engineered the casing to leave your eyes burned rather than your skull vaporized.",
                        "next": "b2_a06_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e19",
        "title": "Korba's Sermon of the Sacred Martyr",
        "prose": (
            "Cornered before the judgment table, Korba abandons cringing defense and spreads his golden sleeves wide toward the packed pilgrim gallery. "
            "His voice swells with practiced cathedral resonance: he declares that Muad'Dib has grown too vast, too mythic, to be wasted in fragile mortal flesh. "
            "'If I dreamed of a martyr's crown for our Mahdi,' Korba cries dramatically, 'it was only to save his holy church from crumbling into desert dust!' "
            "Around the dais, Alia's fingertips whiten on her crysknife hilt."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Mock Korba's pious theater aloud, exposing how every bureaucracy longs to embalm its founder so clerks can spend the tithes.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dry, biting laughter cracks through the solemn Naibs' ranks, puncturing Korba's swollen sermon until his crimson cheeks burn beneath the golden miter.",
                        "next": "b2_a06_e03",
                    },
                    {
                        "text": "Pilgrims in the upper gallery gasp in shocked offense at hearing Muad'Dib himself deride his own church, giving Korba's fanatics fresh whispers of heresy.",
                        "next": "b2_a06_e04",
                    },
                    {
                        "text": "Your bitter clarity wins Stilgar's solemn nod, yet Alia narrows her eyes uneasily—for the Temple she rules as Regent runs on the very liturgy you just tore to shreds.",
                        "next": "b2_a11_e03",
                    },
                ],
            },
            {
                "text": "Remind the gallery that a living Emperor commands both sword and law, and that anyone preaching his death preaches treason.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Iron authority snaps the gallery back into hushed obedience as Fedaykin halberds clash once on the basalt floor, leaving Korba isolated beneath two hundred unforgiving stares.",
                        "next": "b2_a06_e04",
                    },
                    {
                        "text": "Several gray-bearded Naibs frown beneath their hoods, remembering how Emperor Shaddam IV once spoke with that same rigid majesty before the desert broke his throne.",
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": "Your stern assertion crushes Korba's appeal on the spot, yet feeds the very god-king aura that draws fanatics to Alia's plaza while hollowing out Paul Atreides.",
                        "next": "b2_a06_e03",
                    },
                ],
            },
            {
                "text": "Turn silently to Stilgar and ask whether the old sietches ever traded a living leader for a painted statue.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar rises tall in his scarred stillsuit and spits cleanly onto the marble tile before Korba's slippers—an ancient desert verdict louder than any lawyer's brief.",
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": "Korba seizes the opening fiercely, crying that old sietch customs died the day Fremen legions marched off Arrakis to conquer twelve thousand green worlds.",
                        "next": "b2_a06_e03",
                    },
                    {
                        "text": "Stilgar stands faithfully beside you before the assembly, yet his tired voice trembles slightly—grieving because half the men listening no longer understand the old gesture.",
                        "next": "b2_a06_e04",
                    },
                ],
            },
            {
                "text": "[VOICE] Catch Korba's trembling breath mid-sentence and force him to confess aloud whom he hoped to serve after your burial.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your surgical cadence wrenches truth straight out of Korba's throat: he blurts out that a dead Messiah leaves the Qizarate High Council supreme over the infant heir.",
                        "next": "b2_a06_e03",
                    },
                    {
                        "text": "Korba chokes and claws at his golden collar against the vocal grip, shrieking to the pilgrims that a Bene Gesserit sorcery has stolen his tongue inside the sacred court.",
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": "His involuntary confession destroys his defense utterly, yet Alia smiles with terrifying delight—taking eager notes on how easily Voice breaks unruly priests in public.",
                        "next": "b2_a06_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e20",
        "title": "The Testimony of the Blind Fedaykin",
        "prose": (
            "At Stilgar's signal, the tall bronze doors part and six blinded Fedaykin veterans shuffle into the center aisle, each gripping the shoulder of the man ahead. "
            "Their faces bear the same purple-gray J-ray burns Paul carries, acquired holding the perimeter of Otheym's alley when Korba's weapon flashed. "
            "They wear no gilded ribbons—only patched desert cloaks and faded water-rings. "
            "When the eldest turns his empty sockets toward Korba's perfumed robes, the entire hall drops into breathless, suffocating quiet."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Step down beside the blinded veterans and speak their full desert troop-names before asking for their testimony.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hearing Muad'Dib speak every sietch name and dead comrade from memory brings silent tears—precious water given openly—across weathered cheeks, shattering Korba's last shred of sympathy.",
                        "next": "b2_a06_e04",
                    },
                    {
                        "text": "Korba lowers his head in false contrition and prays loudly for the wounded heroes, hoping to paint himself as a fellow mourner of an unfortunate military accident.",
                        "next": "b2_a06_e05",
                    },
                    {
                        "text": "Your solidarity binds the veterans fiercely to your throne, yet Chani watching from the side arch stiffens in grief—seeing how your shared blindness foreshadows the deep desert walk.",
                        "next": "b2_a11_e04",
                    },
                ],
            },
            {
                "text": "Let the eldest veteran recount Otheym's dying curse against the Qizarate without a single imperial interruption.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The old fighter's rasping, unpolished account of Otheym's last breath cuts deeper than statecraft, turning the Naibs' faces into granite as Korba shrinks inside his collar.",
                        "next": "b2_a06_e05",
                    },
                    {
                        "text": "Midway through his testimony, the veteran turns his indictment toward Arrakeen's wealth itself—bitterly asking why Fremen bled across the stars only to watch water-barons grow fat.",
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": "His raw grief convicts Korba utterly, yet plants a dangerous ember among the watching Fedaykin—who begin murmuring that purging one priest will not cleanse a rotten capital.",
                        "next": "b2_a06_e04",
                    },
                ],
            },
            {
                "text": "Refuse to display wounded comrades like courtroom props and enter their sworn water-depositions into the record instead.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sparing the proud fighters public pity earns quiet, fierce gratitude from their kin in the gallery, while Stilgar commends your restraint with a single solemn bow.",
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": "Korba's advocates immediately challenge the written depositions as hearsay assembled in secret, forcing Stilgar to snarl at the scribes to hold their tongues.",
                        "next": "b2_a06_e04",
                    },
                    {
                        "text": "Your mercy preserves the veterans' desert dignity, yet leaves the off-world pilgrims untouched by the human cost of the Stone Burner outside the palace gates.",
                        "next": "b2_a06_e05",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Perform the ancient Fremen water-salute of equals to the blind fighters, honoring them above every priest present.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pressing knuckles to temple and heart in the old deep-erg greeting brings every Naib instantly to his feet, sweeping Korba's Qizarate liturgy out of the room like dry chaff.",
                        "next": "b2_a06_e04",
                    },
                    {
                        "text": "The desert salute moves the elders deeply, yet the eldest blind fighter murmurs low beside your shoulder: 'Then keep the law with us, Usul—when darkness claims the eyes.'",
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": "You reclaim the soul of Sietch Tabr inside a gilded palace, though the triumph carries a bittersweet edge: honoring the old desert code means its final sentence applies to you too.",
                        "next": "b2_a06_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e21",
        "title": "Stilgar's Desert Law Against the Blind",
        "prose": (
            '"The blind belong to Shai-Hulud, lest their footsteps spill the tribe\'s water on the rocks." — Old Sietch Code of Arrakis. '
            "Sensing his final weapon, Korba points a shaking, jeweled finger straight at Paul's scorched brow-band and cries out to Stilgar before every Naib in the hall. "
            "'You sit in judgment under desert law, Naib of Tabr! Then obey the oldest law of all! Why has this eyeless man not been led out into the deep erg to meet the Maker?' "
            "Every crysknife hilt in the room turns taut beneath calloused palms."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Answer Korba yourself by walking directly between two narrow basalt pillars and naming every Naib's silent stance.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Calling out the exact tilt of Stilgar's scarf and the fresh nick on a Naib's water-ring stuns the assembly into awe—proving Muad'Dib is not truly blind while vision holds.",
                        "next": "b2_a06_e05",
                    },
                    {
                        "text": "Korba snarls that sorcerous sight is not human eyesight, insisting that a prophet who sees through unseen ghosts breaks natural desert law even worse than a blind beggar.",
                        "next": "b2_a06_e06",
                    },
                    {
                        "text": "Your miraculous walk saves the day and silences the knives, yet a cold dread settles behind your ribs: the exact hour your vision snaps shut, this very law will claim you.",
                        "next": "b2_a11_e05",
                    },
                ],
            },
            {
                "text": "Affirm the desert law openly and vow before every Naib that when true darkness falls, you will walk into the erg unescorted.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your solemn acceptance steals Korba's thunder utterly; Stilgar bows his grizzled head in fierce, heartbreaking respect as the old sietch chiefs sheath their restless blades.",
                        "next": "b2_a06_e06",
                    },
                    {
                        "text": "Qizarate prelates erupt in frantic protest at the mere suggestion their divine Emperor could ever surrender himself to the worms, exposing how little they care for Fremen law.",
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": "Keeping faith with Shai-Hulud binds the Naibs back to your honor, yet every listener in the hall suddenly realizes they are watching the twilight of Muad'Dib's reign.",
                        "next": "b2_a06_e05",
                    },
                ],
            },
            {
                "text": "Let Stilgar answer Korba himself so the Naib of Sietch Tabr must choose publicly between old custom and Atreides loyalty.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar rises grimly and declares that a man who walks straighter than sighted traitors is no burden to the tribe, crushing Korba's challenge beneath his own storied reputation.",
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": "A flash of deep anguish crosses Stilgar's weathered features as he stammers briefly before answering—revealing to the sharp-eyed priests how badly the oath tears his desert conscience.",
                        "next": "b2_a06_e05",
                    },
                    {
                        "text": "Stilgar defends you faithfully before the Council, yet you taste bitter sorrow knowing you just forced a proud Fremen Naib to bend his tribe's oldest code for an Emperor.",
                        "next": "b2_a06_e06",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Speak with the cadence of ancient Fremen Sayyadinas, weaving prescient sight into the oldest legends of Shai-Hulud.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Echoing forgotten chants from the earliest Zensunni migrations hushes the hall into sacred reverence; even the sternest elders lower their eyes, conceding that Shai-Hulud walks inside your vision.",
                        "next": "b2_a06_e05",
                    },
                    {
                        "text": "Using old Sayyadina cadences unnerves two traditionalist Naibs who whisper that no man should speak with the women's water-memory inside a council of warriors.",
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": "You master the hall effortlessly through ancestral rhythm, yet Lady Jessica's remembered warning rings sharply in your ear: wielding myth to survive turns truth itself into chains.",
                        "next": "b2_a06_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e22",
        "title": "The Missing Witness and the Stolen Ledger",
        "prose": (
            "Sweat beads along Korba's plump jawline as he grasps at one last procedural escape: Otheym is dead beneath the rubble, Bijaz is a mad Tleilaxu jester, and the Qizarate treasury books sit locked in Temple vaults beyond Stilgar's reach. "
            "'Where is your living accuser, Emperor?' Korba demands shrilly. "
            "Beside the dais, Princess Irulan quietly opens a slim ridulian ledger bearing duplicate Guild-bank water-drafts—records she herself quietly copied while half-aligned with the conspiracy."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Accept Irulan's duplicate Guild ledgers openly, turning her past complicity into the final nail in Korba's coffin.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan steps forward steadily and reads the mirrored account numbers linking Korba's pilgrimage charity straight to Guild transfer-drafts, collapsing the Panegyrist's defense in total silence.",
                        "next": "b2_a06_e06",
                    },
                    {
                        "text": "Korba shrieks that Princess Irulan sat in council with Guild Navigators herself—forcing an ugly hush across the hall as every Naib suddenly studies your quiet wife with suspicion.",
                        "next": "b2_a06_e07",
                    },
                    {
                        "text": "The ledgers seal Korba's guilt effortlessly, yet by stepping forward publicly Irulan has burned every bridge back to Edric and Scytale—binding her fate irreversibly to your house.",
                        "next": "b2_a11_e06",
                    },
                ],
            },
            {
                "text": "Leave Irulan's ledgers unopened and cite the exact unrecorded transfer sums directly from Bijaz's decoded interrogation.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "When your recited totals match the hidden Qizarate balance sheets down to the last deciliter of water-credit, Korba's knees buckle and he grips the judgment table for support.",
                        "next": "b2_a06_e07",
                    },
                    {
                        "text": "Several Qizarate elders object sharply to convicting a high priest on numbers extracted from a captive Tleilaxu dwarf, muttering that the Keep relies on dirty off-world sorcery.",
                        "next": "b2_a11_e06",
                    },
                    {
                        "text": "You shield Irulan from public scandal cleanly, earning a brief, stunned nod from the Princess—yet she quietly wonders how deeply your blind sight penetrated her own private rooms.",
                        "next": "b2_a06_e06",
                    },
                ],
            },
            {
                "text": "Order Fedaykin bailiffs to seize the Temple treasury vaults immediately before Korba's clerks can burn the originals.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Swift desert discipline catches Korba's scribes mid-ash in the upper wing; within minutes charred cipher-folios hit the basalt table, drowning every clerical denial in smoke.",
                        "next": "b2_a11_e06",
                    },
                    {
                        "text": "Armed Fedaykin storming the holy vaults sparks panicked shouts across the outer colonnade, turning a courtroom indictment into an open clash between desert troops and temple guards.",
                        "next": "b2_a06_e06",
                    },
                    {
                        "text": "The raid secures the financial proof, yet the smoke drifting into the plaza warns Arrakeen's pilgrims that Muad'Dib is now at open war with his own priesthood.",
                        "next": "b2_a06_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e23",
        "title": "Irulan and Alia at the Dais Edge",
        "prose": (
            "As the Naibs lean together in low, fierce deliberation, the air beside the high dais crackles with rival currents. "
            "On Paul's right, Princess Irulan keeps her stylus poised over her chronicle tablet, whispering softly that a bloody spectacle will frighten the Landsraad into backing Edric's cabal. "
            "On Paul's left, Alia trembles with dark, intoxicating urgency, urging him to make Korba's execution a cleansing thunderbolt that reminds every priest and conspirator who owns Arrakeen."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Side with Irulan's caution: temper the sentence into stripped rank and chain so the trial ends as law, not slaughter.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan exhales softly and records your measured restraint with genuine admiration, recognizing that legal dignity starves the conspiracy of fresh martyrs across the Landsraad.",
                        "next": "b2_a06_e07",
                    },
                    {
                        "text": "Alia's smile turns brittle and icy as she whispers that mercy toward traitors is merely cowardice dressed in velvet, turning sharply away from your blind face.",
                        "next": "b2_a06_e08",
                    },
                    {
                        "text": "Restraint keeps blood off the Great Hall's tiles today, yet you sense Alia already plotting behind her Temple doors to collect the executions you refused to sign.",
                        "next": "b2_a11_e07",
                    },
                ],
            },
            {
                "text": "Back Alia's fierce warning and let the Qizarate see that treason against House Atreides carries swift desert steel.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's dark eyes blaze with fierce vindication as the murmuring prelates shrink beneath her gaze, instantly breaking the spine of Korba's remaining clerical faction.",
                        "next": "b2_a06_e08",
                    },
                    {
                        "text": "Irulan lowers her stylus in bleak disappointment, murmuring that every drop of public blood spilled in this hall brings the Jihad's madness straight home to Arrakeen.",
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": "Unleashing Alia's steel silences the Qizarate overnight, yet the feral delight rippling through your sister's posture warns you how eagerly the ancestors inside her drink fear.",
                        "next": "b2_a06_e07",
                    },
                ],
            },
            {
                "text": "Silence both women equally and remind the dais that only the Council of Naibs—not palace whispers—owns this verdict.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stepping back to let the desert elders speak without imperial coaching restores real weight to the tribunal, drawing a grateful, steady nod from both Stilgar and the senior Naibs.",
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": "Both Irulan and Alia fall coldly silent beside your elbows, united for one rare instant in resentment at being dismissed like squabbling courtiers before rough desert chiefs.",
                        "next": "b2_a06_e07",
                    },
                    {
                        "text": "Handing the verdict cleanly to the Naibs honors Fremen sovereignty, yet exposes how lonely the summit of the Lion Throne has become when neither wife nor sister shares your measure.",
                        "next": "b2_a06_e08",
                    },
                ],
            },
            {
                "text": "[VOICE] Anchor Alia's rising tremor with a gentle, sub-audible brotherly command only her pre-born nerves can read.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The quiet familial chord slips right past the bustling court and steadies Alia's racing pulse; her hand drops from her crysknife as the ancient hunger recedes behind her eyes.",
                        "next": "b2_a06_e07",
                    },
                    {
                        "text": "Alia flinches sharply at the intimate probe, hissing under her breath that you have no right to reach inside her skull like a Reverend Mother correcting a child.",
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": "Irulan misses the hidden vocal pitch completely, yet catches Alia's sudden stillness—realizing with quiet awe how dangerously balanced the Atreides bloodline stands above an abyss.",
                        "next": "b2_a06_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a05_e24",
        "title": "The Verdict of the Naibs",
        "prose": (
            '"When the court casts down its priest, look quickly toward the plaza—for the faithful rarely forgive losing their mirror." — From the Collected Sayings of Muad\'Dib. '
            "Stilgar strikes the basalt table once with the flat of his crysknife, and the twenty-four Naibs speak as one: Korba the Panegyrist stands condemned of water-treason and atomic conspiracy. "
            "Fedaykin strip the gold-embroidered Qizarate mantle from Korba's slumped shoulders as distant shouting swells outside the bronze gates—and a runner from Sietch Tabr bursts breathlessly toward the dais bearing word of Chani."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Commit Korba into Stilgar's strict chains awaiting final decree and turn immediately toward the restless Temple Plaza.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar binds Korba cleanly without spectacle and forms a disciplined Fedaykin wedge at the bronze doors, buying you precious clarity as Arrakeen's simmering schism breaks open.",
                        "next": "b2_a06_e08",
                    },
                    {
                        "text": "Dragged backward in rags, Korba screams curses across the gallery that the blind Emperor has sold the faithful to witches—igniting angry cries among the outer pilgrims.",
                        "next": "b2_a06_e01",
                    },
                    {
                        "text": "You hold Arrakeen steady for another hour, yet the runner from Sietch Tabr presses a sealed spice-cloth into your palm whose faint desert scent stops your breath cold.",
                        "next": "b2_a11_e08",
                    },
                ],
            },
            {
                "text": "Confirm immediate Fremen execution for Korba's treason so no Qizarate faction dares plot a prison rescue.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The stark desert sentence drops heavy as basalt across the hall; Stilgar accepts the blood-warrant grimly, ending Korba's gilded schemes before his temple allies can rally.",
                        "next": "b2_a06_e01",
                    },
                    {
                        "text": "Irulan shuts her chronicle tablet with a sharp snap as off-world delegates recoil in terror, whispering that Muad'Dib's justice has turned unforgiving as the noon erg.",
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": "Korba's fall removes one traitor cleanly, yet his martyrdom instantly hands the Temple Plaza agitators the exact bloody banner they need to clash with old Fedaykin.",
                        "next": "b2_a06_e08",
                    },
                ],
            },
            {
                "text": "Leave Stilgar to enforce the Council's judgment and seize the courier's message from Sietch Tabr without another glance at Korba.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your swift pivot leaves Korba forgotten like dry husk on the floor; breaking the runner's seal, you learn Chani's hour approaches fast inside Sietch Tabr's deep stone.",
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": "Abandoning the Great Hall before the formalities close unsettles several Naibs, who murmur that imperial grief is pulling Muad'Dib's hand off Arrakeen's turbulent helm.",
                        "next": "b2_a06_e08",
                    },
                    {
                        "text": "Stilgar shoulders the hall's chaos faithfully behind you, yet as you hurry toward the ornithopter pads you hear the distant roar of the Temple Plaza swelling like an incoming storm.",
                        "next": "b2_a06_e01",
                    },
                ],
            },
            {
                "text": "[MENTAT] Read the hidden timing convergence linking Korba's outburst, the plaza riot, and the runner from Sietch Tabr.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Every disjointed thread locks together with chilling clarity: Korba's trial was merely the noisy diversion meant to pin Stilgar in Arrakeen while Scytale and Bijaz close in on Sietch Tabr.",
                        "next": "b2_a06_e08",
                    },
                    {
                        "text": "Your warning snaps Stilgar and Irulan into urgent motion, yet Arrakeen's choked pilgrim avenues already roar outside—delaying every ornithopter bound for the deep desert.",
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": "Seeing the full trap confirms your Mentat mastery, yet offers no easy exit: whichever gate you choose now, both the Temple schism and Chani's dark birth-chamber demand their toll.",
                        "next": "b2_a06_e01",
                    },
                ],
            },
        ],
    },
]

