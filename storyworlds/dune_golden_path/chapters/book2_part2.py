#!/usr/bin/env python3
"""Book II (Dune Messiah) — Part 2: Act II-B & Act III Climax (15 Encounters).

Spools covered:
  - spool_b2_act2_vision (8 encounters)
  - spool_b2_act3_climax (7 encounters)
"""

from __future__ import annotations

from typing import Any, Dict, List

from schema_dsl import des_linear

BOOK2_PART2_SPECS: List[Dict[str, Any]] = [
    # =========================================================================
    # SPOOL: spool_b2_act2_vision — Act II-B: Hayt's Paradox & Prescient Cage (8)
    # =========================================================================
    {
        "id": "b2_hayt_mentat_duel",
        "title": "The Mentat and the Prophet",
        "prose": (
            "\"Prophecy and logic share one fatal vanity: each believes the universe must keep its "
            "appointment.\" — Hayt, Mentat Notebooks.\n\n"
            "Dry palms hiss against the shield wall of the Keep's inner court as Paul faces Hayt across "
            "a low stone table. Beneath Duncan Idaho's remembered brow, Tleilaxu steel eyes catch the "
            "slanting ochre light like polished knives. With calm Zensunni detachment, the ghola lays "
            "bare the hidden theorem of your reign: every miracle Muad'Dib performs strengthens the "
            "Qizarate cage around Paul Atreides. He asks without malice whether a living god still owns "
            "a single unscripted breath—or only the slow suffocation of perfected foresight."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_duncan",
        "ally_npc": "char_alia",
        "graph_x": 1640,
        "graph_y": 240,
        "options": [
            {
                "text": "Challenge Hayt's Zensunni paradoxes directly, probing whether any true loyalty survives inside Tleilaxu conditioning.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Hayt pauses mid-syllable, his fingers involuntarily gripping the table rim in Duncan's old swordmaster stance. Shaken by that unprogrammed tremor, he retreats toward Alia's spice sanctum seeking an anchor.",
                        "next": "b2_alia_hayt_trance",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The ghola deflects your memory-probe with cold Mentat symmetry, warning that sentiment blinds emperors faster than poison. His pointed glance toward the royal apartments draws you back to Chani's worried threshold.",
                        "next": "b2_chani_sietch_return",
                        "slope": "contested",
                    },
                    {
                        "text": "Pushing Hayt forces him to confess a strange horror: he suspects he was built to destroy you by loving what you love. Leaving the courtyard, he walks straight into Alia's spice-heavy trance chamber.",
                        "next": "b2_alia_hayt_trance",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Defend the necessity of prescient rule, arguing that without your steady hand the Jihad would burn the cosmos clean.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Hayt bows with glacial irony, observing that every tyrant claims his whip prevents a worse fire. The barb follows you indoors where Chani is already packing desert robes for Sietch Tabr.",
                        "next": "b2_chani_sietch_return",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your imperial rationale strikes an unexpected chord against Hayt's own buried memory of Caladan's Duke Leto. Troubled by the mismatch, he slips away to question Alia about the ghosts riding Atreides blood.",
                        "next": "b2_alia_hayt_trance",
                        "slope": "contested",
                    },
                    {
                        "text": "As you speak of containment, your own voice sounds alarmingly like Korba's scripture. Disgusted with the marble walls of Arrakeen, you seek out Chani to feel the dry honesty of desert wool.",
                        "next": "b2_chani_sietch_return",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Ask Hayt as a Mentat to calculate the one blind move no conspirator—not even Edric—could foresee.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": "Steel eyes narrow in swift Mentat trance; Hayt's answer lands like a wet stone—step off the throne voluntarily before they make a martyr of you. His counsel sends you hurrying to Chani.",
                        "next": "b2_chani_sietch_return",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Hayt warns that a Mentat who feeds an oracle unmapped choices risks becoming the oracle's executioner. Deeply rattled by his own computation, he goes to test his sanity beside Alia's amber brazier.",
                        "next": "b2_alia_hayt_trance",
                        "slope": "contested",
                    },
                    {
                        "text": "Inviting a Tleilaxu weapon to rewrite your strategy unsettles even your own guards—yet cracks open a fresh, human silence where Chani waits with news of the life quickening inside her.",
                        "next": "b2_chani_sietch_return",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Speak softly of the night Duncan held the sealed rock passage against Sardaukar blades so you and Jessica might live.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "A sharp spasm crosses Hayt's jaw; phantom blood seems to stain his knuckles as the buried corpse stirs beneath Tleilaxu flesh. Reeling from the sudden ache, he stumbles toward Alia's chamber for stillness.",
                        "next": "b2_alia_hayt_trance",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Hayt forces his pulse flat with brutal Mentat discipline, rebuking you for pulling strings on dead muscle. Yet his cold tone softens as he advises you to take Chani back to the clean air of the sietch.",
                        "next": "b2_chani_sietch_return",
                        "slope": "contested",
                    },
                    {
                        "text": "Evoking Duncan's sacrifice wakes something far sharper than nostalgia: Hayt whispers that Alia already trembles on the same knife-edge between dead memories and living self, urging you to watch your sister closely.",
                        "next": "b2_alia_hayt_trance",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_alia_hayt_trance",
        "title": "The Spice Trance of St. Alia",
        "prose": (
            "Thick cinnamon incense coils beneath the darkened ceiling of Alia's private chamber, where "
            "she lies gasping on blue silk after swallowing an overdose of pure melange essence to rip "
            "through Edric's prescient fog. Thousands of ancestral voices clamor behind her pupils, "
            "threatening to drown the sixteen-year-old girl inside her own skull. Kneeling beside her "
            "couch, Hayt catches her rigid wrists and speaks quiet Zensunni cadences until her shuddering "
            "eases. When Paul steps through the moisture seal, the fierce, unguarded hunger in Alia's "
            "eyes as she clings to the ghola strikes like cold steel."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_alia",
        "ally_npc": "char_duncan",
        "graph_x": 1740,
        "graph_y": 170,
        "options": [
            {
                "text": "Let Hayt keep grounding Alia's mind, acknowledging that her survival requires a mortal anchor beyond your own shadow.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Alia exhales a long, tearing sob and steadies against Hayt's forearm, the roaring chorus receding to a whisper. Stepping onto the cooling parapet outside, Paul looks up at Arrakis's moons and glimpses a terrible shining road.",
                        "next": "b2_golden_path_glimpse",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your quiet permission leaves Alia deeply indebted to a Tleilaxu construct whose hidden purpose remains unknown. In the outer gallery, Princess Irulan intercepts you, pale with sudden terror over what the plotters have loosed.",
                        "next": "b2_irulan_confession",
                        "slope": "contested",
                    },
                    {
                        "text": "Hayt lifts his metal eyes to yours over Alia's trembling shoulder, silently swearing to guard her against both ancestors and priests—even as a chilling prescient rift opens beneath your boots.",
                        "next": "b2_golden_path_glimpse",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Pull Alia away from the ghola sharply and forbid any further spice-overdoses inside the Temple.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Alia snarls with startling, multi-voiced fury, accusing you of hoarding both vision and love while she drowns alone. Leaving her seething behind the drapes, you find Princess Irulan waiting in the library shadow.",
                        "next": "b2_irulan_confession",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Hayt yields the bedside without resistance, yet warns softly that starving a pre-born mind of touch only speeds the wolves waiting in her blood. Haunted, you climb alone to the moonlit roof.",
                        "next": "b2_golden_path_glimpse",
                        "slope": "contested",
                    },
                    {
                        "text": "Separating them snaps the fragile tether holding Alia's ego together; her departing laugh carries an echo far too broad and cruel for a teenage throat. Down the hall, Irulan begs a desperate private word.",
                        "next": "b2_irulan_confession",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Enter the fading rim of Alia's trance yourself to see what tore through the Navigator's orange fog.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Sharing her spice-breath strips away the polite veil of your twelve-year reign: you see humanity stagnating toward silent extinction unless some monster seizes history by the throat. Staggering onto the terrace, you stare into the Golden Path.",
                        "next": "b2_golden_path_glimpse",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Alia's inner storm nearly drags your own identity under before Hayt's steady palm breaks the contact. Shaken by how close the Sisterhood's breeding web came to shattering you both, you confront Irulan.",
                        "next": "b2_irulan_confession",
                        "slope": "contested",
                    },
                    {
                        "text": "Inside the mingled vision you glimpse neither armies nor crowns, only two small blue-eyed shadows waiting beyond Chani's pain—and an unthinkable metamorphosis stretching three millennia ahead.",
                        "next": "b2_golden_path_glimpse",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Question Alia gently about the single male voice that lingers loudest whenever her Bene Gesserit barrier slips.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "Alia goes white to her lips and hides her face against the silk—proving the Baron's phantom already whispers at the cellar door. Recognizing the Sisterhood's poisoned legacy, you stride straight to Irulan's archive.",
                        "next": "b2_irulan_confession",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Hayt catches the unspoken Harkonnen shadow in Alia's flinch and vows silently to study every Bene Gesserit defense against Abomination. Alone afterward on the balcony, you weigh the millennia of horror awaiting your house.",
                        "next": "b2_golden_path_glimpse",
                        "slope": "contested",
                    },
                    {
                        "text": "Naming the nameless predator breaks Alia's silence long enough for her to warn you about Princess Irulan's shifting loyalties—sending you down to the candlelit stacks where the royal chronicler waits in tears.",
                        "next": "b2_irulan_confession",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_chani_sietch_return",
        "title": "Return to Sietch Tabr",
        "prose": (
            "Far from Arrakeen's smothering granite and Qizarate censers, the rock-cool tunnels of "
            "Sietch Tabr smell of recycled air, roasted melange, and dry stillsuit leather. Heavy with "
            "a pregnancy accelerating at an alarming Fremen metabolic pace, Chani sits beside the hidden "
            "wind-trap reservoir and presses Paul's hand over the fierce pulse beneath her ribs. "
            "Stilgar guards the moisture-seal outside. Here, stripped of banners and priests, Chani asks "
            "only one thing of Usul: stop living inside tomorrow's shadow and remain with her in the hour "
            "that still belongs to flesh."
        ),
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Golden_Path",
        "focal_npc": "char_chani",
        "ally_npc": "char_stilgar",
        "graph_x": 1740,
        "graph_y": 310,
        "options": [
            {
                "text": "Shut down every prescient ledger for one night and hold Chani in the stone dark as plain Usul.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Chani laughs softly into your shoulder, the harsh lines of court suspicion melting from her desert face. Yet when you step to the sietch ledge before dawn, the blazing horizon forces a terrifying cosmic vision upon your eyes.",
                        "next": "b2_golden_path_glimpse",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your tender vigil heals the twelve-year chill between you, yet Stilgar wakes you at first light with grim news: Princess Irulan has flown secretly from Arrakeen to beg an urgent, unguarded confession.",
                        "next": "b2_irulan_confession",
                        "slope": "contested",
                    },
                    {
                        "text": "Feeling Chani's feverish warmth makes the price of every future unbearable—confirming why no mortal man would ever willingly walk the inhuman furrow waiting just past her final breath.",
                        "next": "b2_golden_path_glimpse",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Summon Imperial Suk physicians from Arrakeen despite Chani's fierce objection to off-world instruments.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Chani submits only out of love for your trembling hands, while the Suk doctor's whispered diagnosis confirms an accelerated, dangerous gestation. Outside the medical tent, Princess Irulan stands trembling with guilty knowledge.",
                        "next": "b2_irulan_confession",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Bringing imperial physicians into Sietch Tabr offends the old water-mothers and confirms Stilgar's sorrow that the desert has become a museum. Alone on the rock rim, you confront the brutal necessity ahead.",
                        "next": "b2_golden_path_glimpse",
                        "slope": "contested",
                    },
                    {
                        "text": "The Suk scanner detects a strange double resonance in the womb—and a trace of Irulan's lingering Sisterhood compounds, sending you straight back to confront the Princess over what she poisoned.",
                        "next": "b2_irulan_confession",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Swear with Stilgar before the sietch water-basin that your child will grow up Fremen, never a palace hostage.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Stilgar touches his brow to the carved stone, weeping openly as he accepts the ancient guardianship of your blood. Stepping out under the stars afterward, you see at last what monstrous shield your child will have to become.",
                        "next": "b2_golden_path_glimpse",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Chani beams with radiant, fatal peace—satisfied that whatever takes her, her seed stays rooted in the erg. Her calm sharpens Irulan's remorse when the Princess arrives bearing dark intelligence from Wallach IX.",
                        "next": "b2_irulan_confession",
                        "slope": "contested",
                    },
                    {
                        "text": "Binding your unborn child to Sietch Tabr cuts the Sisterhood's breeding web clean through—and forces the Golden Path into razor-sharp focus against the twin moons rising over the erg.",
                        "next": "b2_golden_path_glimpse",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Ask Chani quietly whether she would forgive a father who fled the throne to save her one more winter.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": "Chani grips your jaw firmly and answers that she married a desert fighter, not a runaway ghost hiding on Tupile. Her fierce integrity strips away illusion just before Irulan's shuttle touches the landing shelf.",
                        "next": "b2_irulan_confession",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Even asking the question makes Chani's eyes glisten with unspoken ache; she knows how heavy the Jihad sits on your ribs. Watching her sleep, you step onto the dune-crest and face the dread of Secher Nbiw.",
                        "next": "b2_golden_path_glimpse",
                        "slope": "contested",
                    },
                    {
                        "text": "Your whisper of flight echoes far outside the rock chamber—reaching ears attuned to Tleilaxu bargains, while inside the guest niche Princess Irulan waits to confess her own shattered faith in the conspiracy.",
                        "next": "b2_irulan_confession",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_golden_path_glimpse",
        "title": "The Horizon of Secher Nbiw",
        "prose": (
            "\"My father saw the Golden Path and flinched from its skin; who among the warm-blooded can "
            "blame him?\" — The Stolen Journals, Dar-es-Balat.\n\n"
            "Alone on the wind-bitten crest beneath Arrakis's twin moons, Paul lets his prescience push "
            "past the Jihad's embers into the centuries beyond—and recoils as though scalded. Every easy "
            "future ends in quiet human extinction: predictable, tame, slaughtered by unseen hunter-seekers "
            "in the dark. Only one narrow blazing furrow survives—*Secher Nbiw*, the Golden Path—demanding "
            "three thousand years of pitiless tyranny and a surrender of human flesh itself. Paul's knees "
            "strike the sand; he cannot bear to become that monster."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Tyranny_Scattering",
        "focal_npc": "char_chani",
        "ally_npc": "char_duncan",
        "graph_x": 1850,
        "graph_y": 170,
        "options": [
            {
                "text": "Turn away from the monstrous metamorphosis, swearing to preserve what remains of your mortal humanity.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Refusing the inhuman skin brings bitter relief—and leaves the door ajar for mortal temptation. In the moonlit colonnade below, a servant's face ripples smoothly into Scytale's amused Tleilaxu mask.",
                        "next": "b2_scytale_whisper",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Even as you reject the three-thousand-year tyranny, your own prescient web begins cracking under its contradictions; a sudden blind fissure slices straight across tomorrow's silent birth-chamber.",
                        "next": "b2_oracle_fracture",
                        "slope": "contested",
                    },
                    {
                        "text": "Turning back toward human mercy leaves Arrakis's ecological tensions unhealed: burning smoke rises over the northern qanats where angry Fremen water-barons have torched an imperial spice crawler.",
                        "next": "b2_water_barons_revolt",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Record the terrifying truth of Secher Nbiw in coded Fremen metaphors so an heir stronger than you may seize it.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "As you trace the secret warnings in memory, a shocking emptiness opens just past Chani's labor—an unmapped presence inside your own bloodline that your brightest visions failed to count.",
                        "next": "b2_oracle_fracture",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Passing the monstrous burden to an unborn child tastes like cowardice in your throat. Down in the northern irrigation basins, rebel water-barons force an immediate reckoning over Dune's dying desert.",
                        "next": "b2_water_barons_revolt",
                        "slope": "contested",
                    },
                    {
                        "text": "Your silent hesitation does not escape the conspiracy's keenest hunter: as you descend the stone stair, Scytale steps from the shadows offering an exit bathed in false compassion.",
                        "next": "b2_scytale_whisper",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Weigh the ecological price of Arrakis's transformation—seeing that drowning the worms would kill the Path before birth.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Realizing how swiftly irrigated gardens are suffocating Shai-Hulud sends you flying north at dawn, straight into a raging standoff between conservative Fremen water-barons and imperial engineers.",
                        "next": "b2_water_barons_revolt",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The ecological paradox splits your foresight in half: save the dream of Kynes and starve the cosmos, or save the worms and condemn Arrakis to eternal sand. Beneath the strain, the oracle fractures.",
                        "next": "b2_oracle_fracture",
                        "slope": "contested",
                    },
                    {
                        "text": "Before you can order the qanats halted, a quiet Tleilaxu emissary slips through your guard perimeter—reminding you that the Masters of Bandalong already covet synthetic answers to Dune's dying spice.",
                        "next": "b2_scytale_whisper",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Stare straight into the three-thousand-year abyss until your ego cracks—demanding whether any free will still exists.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.20,
                "secret": True,
                "reactions": [
                    {
                        "text": "The abyss answers with mercy disguised as shatter: your seamless golden tapestry snaps into jagged, unpredictable shards. For the first time since drinking the Water of Life, tomorrow goes gloriously dark.",
                        "next": "b2_oracle_fracture",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Testing the rim of prescient madness leaves you exposed in the quiet twilight gallery where Scytale waits with spiced coffee and an impossible wager on Chani's mortality.",
                        "next": "b2_scytale_whisper",
                        "slope": "contested",
                    },
                    {
                        "text": "Rising from the sand humbled and shivering, you hear distant thopter sirens echoing off the Shield Wall: rebellious desert water-barons have struck the imperial harvesting line in open defiance.",
                        "next": "b2_water_barons_revolt",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_irulan_confession",
        "title": "The Chronicler's Confession",
        "prose": (
            "Amid tall shelves of shigawire reels and half-finished imperial histories, Princess Irulan "
            "sets down her stylus and drops the glacial Corrino mask she has worn for twelve loveless "
            "years. Her hands tremble slightly against her white robe as she confesses everything: the "
            "Wallach IX pact with Edric and Mohiam, the contraceptives slipped into Chani's food, and "
            "her growing horror at Scytale's lethal appetite. Stripped of throne and husband alike, "
            "she meets Paul's gaze with ragged, startling honesty—begging him to save his children "
            "before her own co-conspirators burn Arrakeen down."
        ),
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_irulan",
        "ally_npc": "char_chani",
        "graph_x": 1850,
        "graph_y": 310,
        "options": [
            {
                "text": "Absolve Irulan quietly and recruit her broken loyalty to shield your coming heir from the Sisterhood.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Shocked tears spill down Irulan's proud cheeks; for the first time she vows allegiance to a household rather than a breeding ledger. Yet as she reveals Scytale's presence in the Keep, the Face Dancer steps from an alcove.",
                        "next": "b2_scytale_whisper",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Extending mercy to Chani's poisoner risks infuriating Sietch Tabr, yet Irulan repays you immediately with intelligence that rebel water-barons are preparing to sabotage the northern spice fields tonight.",
                        "next": "b2_water_barons_revolt",
                        "slope": "contested",
                    },
                    {
                        "text": "As Irulan whispers the dates of her Sisterhood plots, a sudden chasm opens inside your prescient memory: her repentance was never in your script, splitting the oracle cleanly down the middle.",
                        "next": "b2_oracle_fracture",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Condemn Irulan's betrayal coldly and place her under armed Fremen house arrest until the conspiracy is crushed.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Irulan lifts her chin in tragic Corrino dignity as Fedaykin seal the library doors behind her. Before you reach the courtyard, sirens howl from the northern dunes where water-barons have torched a harvester.",
                        "next": "b2_water_barons_revolt",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Silencing the Princess shuts off your clearest window into Wallach IX's movements—and leaves you blind when a familiar servant bows in the dim colonnade with Scytale's shifting smile.",
                        "next": "b2_scytale_whisper",
                        "slope": "contested",
                    },
                    {
                        "text": "Even behind locked basalt doors, Princess Irulan's parting cry—that you cannot see the hidden twin shadow waiting inside Chani's womb—shatters the smooth certainty of your prescient sight.",
                        "next": "b2_oracle_fracture",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Extract every operational code of the Guild and Tleilaxu cell from Irulan without promising her forgiveness.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Irulan surrenders cipher after cipher with desperate precision, exposing how Scytale has infiltrated your own domestic staff. Minutes later, you catch the Face Dancer pouring spice coffee in the twilight gallery.",
                        "next": "b2_scytale_whisper",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Her ledgers point straight to smuggler payoffs funding rebellious Fremen water-barons out beyond the Shield Wall. Mounting a fast thopter, you race north to contain the ecological flashpoint.",
                        "next": "b2_water_barons_revolt",
                        "slope": "contested",
                    },
                    {
                        "text": "Cross-checking Irulan's ciphers against your vision exposes an impossible blank spot at the climax of the week—proof that someone inside your own bloodline is already blinding the oracle.",
                        "next": "b2_oracle_fracture",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Tell Irulan to keep writing her chronicles faithfully—for history will need one honest witness when Muad'Dib falls.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": "Your quiet acceptance of mortality leaves Irulan speechless with sudden reverence; her weeping hands steady over the shigawire stylus just as your inner sight splinters into wild, uncharted lightning.",
                        "next": "b2_oracle_fracture",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Handing the pen of memory to your rival wife unsettles Fedaykin listeners outside the door. Yet before debate spreads, rebel water-barons ignite an uprising along the irrigated canals.",
                        "next": "b2_water_barons_revolt",
                        "slope": "contested",
                    },
                    {
                        "text": "Speaking openly of your fall lures the Tleilaxu fox straight out of his burrow: Scytale intercepts you on the twilight colonnade, eager to offer a soft exile before the sand takes you.",
                        "next": "b2_scytale_whisper",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_water_barons_revolt",
        "title": "Revolt of the Water-Barons",
        "prose": (
            "Out where newly cut imperial qanats bleed silver water into red clay, a sabotaged spice "
            "crawler burns against the dusk sky, throwing oily soot over young eucalyptus windbreaks. "
            "Disaffected Fremen water-barons and smuggler renegades stand ring-armed across the berm, "
            "shouting that Muad'Dib has traded Shai-Hulud's sacred dryness for soft off-world canals "
            "and paper taxes. Stilgar stands tense beside Paul—when a hidden Tleilaxu charge concealed "
            "inside the wrecked harvester hums with forbidden atomic heat, threatening to turn rebellion "
            "into a blinding trap."
        ),
        "primary_axis": "Ecology_Spice",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_guild_tleilax",
        "graph_x": 1980,
        "graph_y": 140,
        "options": [
            {
                "text": "Halt the northern qanat expansion immediately and restore ancestral sand-sanctuaries to the desert tribes.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "The desert rebels drop their maula pistols in stunned relief—too late to stop a hidden Face Dancer detonating a smuggled stone-burner charge inside the crawler. Blinded by violet fire, you are flown straight to Chani's labor bed.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Honoring the living desert wins Stilgar's fiercest loyalty even as a concealed J-ray flare sears your corneas white. Borne sightless back to Sietch Tabr, you hear Hayt's boots pacing tensely beside your door.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Conceding to the water-barons alarms CHOAM directors while binding the old Naibs to your bloodline—just as the conspiracy's sabotaged blast robs your eyes and an urgent cry rises from Chani's chamber.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Break the water-baron ambush with Fedaykin discipline and defend Kynes's greening dream by imperial decree.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Your command scatters the insurgents across the irrigation dikes, yet a desperate smuggler triggers the buried stone-burner core. Seared blind in the purple flash, you return to Sietch Tabr as Hayt's conditioning nears eruption.",
                        "next": "b2_hayt_awakening",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Crushing desert traditionalists deepens the bitterness gnawing at Stilgar's heart. Worse, the atomic flash from the wrecked crawler strips your physical sight hours before Chani cries out in the birthing vault.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "contested",
                    },
                    {
                        "text": "Enforcing the greening canals proves Arrakis can never return to innocent sand—and leaves you eyeless in the smoke as the conspirators spring their final ghola mechanism back in Sietch Tabr.",
                        "next": "b2_hayt_awakening",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Walk forward alone to challenge the rebel leader under Tahaddi desert law, exposing the off-world coin in his purse.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Shamed before Stilgar when Guild gold spills from his sash, the rebel kneels—only for a disguised Tleilaxu agent to fire the buried J-ray canister. Sightless yet unbroken, you fly south to Chani's side.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Exposing the conspirators' gold turns the water-barons' rifles toward the retreating smugglers. Though the parting atomic flash scorches your eyes forever, Hayt meets your thopter with taut, waking intensity.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Unmasking Guild bribes among Fremen Naibs breaks the illusion that desert purity can outlive empire. Blinded by the ambush's violet flare, you ride the prescient track straight to Sietch Tabr's birthing stone.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Order the crawler evacuated before the Tleilaxu stone-burner core detonates, absorbing the violet edge to save your men.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": "Shoving Stilgar and three crews behind the basalt berm spares their eyes while white-violet radiation burns your own sockets clean. Carried blind into Sietch Tabr, you feel Hayt trembling beside your cloak.",
                        "next": "b2_hayt_awakening",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your sacrifice stuns the rebel barons into weeping surrender; they escort their blinded Emperor back toward Sietch Tabr just as urgent messengers announce Chani's agonizing early labor.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "contested",
                    },
                    {
                        "text": "Choosing mortal comrades over your own sight breaks the Qizarate image of a remote god forever—and echoes sharply inside Hayt's skull as Duncan Idaho's buried loyalty strains against Tleilaxu chains.",
                        "next": "b2_hayt_awakening",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_scytale_whisper",
        "title": "The Whisper of the Face Dancer",
        "prose": (
            "In the amber quiet of the twilight colonnade, a linen-robed steward pours spiced coffee—and "
            "his cheekbones soften like tallow, shifting smoothly into the round, unremarkable mask of "
            "Scytale the Face Dancer. Unarmed and utterly calm, the Tleilaxu master slides a folded "
            "Guild transit token beside your cup. His terms are velvet and poison: surrender CHOAM, "
            "abdicate the Lion Throne, accept gilded exile on hidden Tupile—and when Chani dies in "
            "childbirth, Bandalong's axolotl tanks will return her flesh warm and breathing to your arms."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_guild_tleilax",
        "ally_npc": "char_chani",
        "graph_x": 1980,
        "graph_y": 240,
        "options": [
            {
                "text": "Smash the spice cup against the stone and reject the axolotl bargain—Chani is not meat to be cloned.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Scytale merely bows through the steaming shards, murmuring that grief argues better than reason—before dropping a concealed J-ray flash-mine behind his cloak. Blinded in the smoke, you rush south to Chani's birthing cave.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your fierce refusal thrills Stilgar's watching guards, yet Scytale slips over the parapet leaving a searing atomic charge that burns out your eyes. Sightless in Sietch Tabr, you feel Hayt's hidden wire tighten.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Refusing the resurrected shadow proves you will not sell humanity's spine for a painted ghost—even as the Face Dancer's parting violet flash plunges your world into dark and Chani's hour strikes.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Keep your voice level and ask Scytale the exact technical price of a resurrected Chani—stalling for time.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Scytale's eyes shine with triumphant calculation; merely hearing you weigh the terms convinces him your armor has cracked. He vanishes in a blinding J-ray flare, leaving you sightless as Hayt closes in.",
                        "next": "b2_hayt_awakening",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Probing the Tleilaxu promise buys minutes while planting a venomous ache beneath your ribs. When Scytale triggers his blinding escape-charge and flees, your scorched eyes turn desperately toward Sietch Tabr.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "contested",
                    },
                    {
                        "text": "Playing the tempted husband fools Scytale completely—yet frightens you worse, because a corner of your heart genuinely longed to sign. Sightless from his parting flash, you face the awakening ghola.",
                        "next": "b2_hayt_awakening",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Counter-threaten the Bene Tleilax openly, swearing that if Chani is touched you will starve every tank of melange.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "A genuine flicker of alarm ripples across Scytale's plastic face; Bandalong fears the spice-chokehold above all armies. He flees behind a blinding stone-burner flare just as news of Chani's labor shatters the night.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Scytale counters coolly that a dead or blind emperor cannot starve anyone—then ignites his violet escape-mine in your face. Guided sightless back to Sietch Tabr, you confront the coiled tension inside Hayt.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Brandishing the spice monopoly buys fierce respect from the Face Dancer while accelerating his timetable to the hour of Chani's birth. Scorched blind in the hallway blast, you fly straight to Sietch Tabr.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Ask Scytale quietly why the Tleilaxu truly built Hayt—knowing no master gives away a ghola without a hidden resurrection key.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "Scytale smiles with genuine artistic pride: if love and agony can shatter ghola amnesia once, the Bene Tleilax unlock immortality itself. He vanishes in a blinding J-ray flash, leaving Hayt poised on the threshold of awakening.",
                        "next": "b2_hayt_awakening",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Unmasking the Tleilaxu's deepest experiment thrills Scytale into revealing his hand a breath too soon—before his escape-flash sears your eyes and urgent cries summon you to Chani's birthing vault.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "contested",
                    },
                    {
                        "text": "Understanding that Hayt is both weapon and crucible flips the entire board inside your mind, even as Scytale's violet flash strips your sight and drives you straight into Duncan's breaking moment.",
                        "next": "b2_hayt_awakening",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_oracle_fracture",
        "title": "The Shattering of the Oracle",
        "prose": (
            "Standing beneath the stone arch of the inner court, Paul feels twelve years of unbroken "
            "prescient architecture crack like baked salt-pan under an iron boot. Every step he mapped "
            "to keep Chani alive—every turn of wrist, every guarded syllable—suddenly ends at an "
            "impenetrable wall of luminous white silence. Seconds later, a sabotaged perimeter stone "
            "burner erupts down the outer alley, bathing the courtyard in violet J-rays that sear Paul's "
            "eyes to ash. Blind in flesh and half-blind in vision, the Emperor stands naked before "
            "tomorrow's unscripted mercy."
        ),
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Golden_Path",
        "focal_npc": "char_duncan",
        "ally_npc": "char_alia",
        "graph_x": 1980,
        "graph_y": 340,
        "options": [
            {
                "text": "Welcome the terrifying darkness as liberation—stepping off the memorized rail into genuine human uncertainty.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Pain blazes across your charred sockets, yet your chest expands with bizarre, wild air: for the first time since Caladan, you are not reading a dead script. Guided by sound alone, you hurry to Chani's birthing chamber.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Alia screams in panic at your seared face while Hayt catches your elbow with iron steadiness—the shock of seeing Muad'Dib bleed like an ordinary man hammering sharply against his Tleilaxu wall.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Releasing the oracle's iron lock lets you hear the faint, inexplicable twin rhythm already pulsing inside Sietch Tabr's stone—an unseen desert gift hiding beyond your ruined eyes.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Cling fiercely to every remembered fragment of the vision-track, refusing to stumble before court or conspirators.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "You force your scorched brow upward and stride straight through the swirling ash by sheer memorized geometry. Hayt matches your pace with uneasy awe, his metal eyes tracking every hairline tremor in your gait.",
                        "next": "b2_hayt_awakening",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Holding the crumbling vision by willpower tears fresh blood from your nose and narrows your steps into brittle clockwork—leading straight toward the shattering surprise waiting in Chani's cave.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "contested",
                    },
                    {
                        "text": "Even walking on memory cannot hide the blank abyss waiting an hour ahead; Alia grips your cold sleeve, whispering that whatever is being born in Sietch Tabr has already slipped past both your sights.",
                        "next": "b2_hayt_awakening",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Entrust your blinded arm directly to Hayt, daring the Tleilaxu weapon to choose between master and friend.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Placing your helpless wrist in the ghola's palm strikes his conditioning like a hammer on glass. Hayt's breath hitches fiercely as he guides you toward the desert thopter—one syllable away from breaking free.",
                        "next": "b2_hayt_awakening",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Alia gasps at your reckless trust, yet Hayt leads you smoothly through the coughing guards toward Sietch Tabr, where Chani's midwives are already lighting the blue spice lamps.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "contested",
                    },
                    {
                        "text": "Leaning on Duncan's cloned shoulder strips the last god-mask from your shoulders; beneath his calm Mentat pulse, you feel the furious stirrings of a dead swordmaster fighting to wake.",
                        "next": "b2_hayt_awakening",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Order Alia to seal Sietch Tabr against every off-worlder at once, sensing the final knife closing on Chani's bed.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "Alia relays your blind decree across the Fedaykin channels before the smoke clears, locking the northern approaches—yet one Face Dancer already waits inside the sietch as Chani's labor reaches its fierce climax.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Sealing Sietch Tabr traps every ally and hidden weapon inside the same stone cauldron: Hayt enters the passage right behind your litter, steel eyes flaring against an approaching command.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Even blinded and bleeding, your swift command saves Stilgar's outer guard from secondary ambushes—buying just enough space to reach Chani before the desert takes her water.",
                        "next": "b2_sietch_birth_agony",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    # =========================================================================
    # SPOOL: spool_b2_act3_climax — Act III: The Twins & The Blind Walk (7)
    # =========================================================================
    {
        "id": "b2_sietch_birth_agony",
        "title": "Twins in the Stone Dark",
        "prose": (
            "\"She gave her water to the tribe twice over, and left two stars burning in the rock.\" "
            "— Chani's Lament, Sietch Tabr Oral Record.\n\n"
            "Inside the warm, creosote-scented birthing vault of Sietch Tabr, Chani fights through "
            "hemorrhage and fever until the stone floor drinks her strength. Paul sits blind beside "
            "her pallet, feeling every vision collapse into awe and terror: his oracle promised one "
            "daughter, yet two cries split the cave—a boy, Leto, and a girl, Ghanima, both already "
            "pre-born and terribly awake behind spice-blue eyes. Chani lifts trembling fingers to Paul's "
            "charred brow, whispers *Usul*, and slips quietly into the desert dark."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_chani",
        "ally_npc": "char_stilgar",
        "graph_x": 2100,
        "graph_y": 0,
        "options": [
            {
                "text": "Speak Chani's death aloud in Fremen grief, holding the newborn twins against your breast while your sight goes black.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "The instant *She is gone* leaves your lips, every prescient image vanishes—leaving true, total blindness. Across the chamber, that exact phrase detonates the hidden Tleilaxu command buried inside Hayt's skull.",
                        "next": "b2_hayt_awakening",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your tear-wet voice honors Sietch Tabr's dead while plunging your mind into unmapped night. Through the curtain beside the twins' cradle slides a hushed figure whose hand already closes on a poisoned crysknife.",
                        "next": "b2_scytale_crysknife",
                        "slope": "contested",
                    },
                    {
                        "text": "Cradling the unexpected son who blinded your oracle breaks the final chain of prophecy—just as Hayt staggers backward against the basalt wall, clawing at his steel eyes while a killer's compulsion takes hold.",
                        "next": "b2_hayt_awakening",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Name the boy Leto and the girl Ghanima with iron calm, commanding Stilgar to ring the nursery with blades.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Stilgar seals the outer corridor, yet a Face Dancer disguised among the midwives already stands inside the nursery—dropping his veil with a milk-white crysknife poised above your screaming infants.",
                        "next": "b2_scytale_crysknife",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Pronouncing Chani's passing with imperial composure cannot mute the trigger words inside your words; Hayt jerks upright at the threshold, his hand leaping automatically toward a hidden dagger.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Even through blinding grief, naming your son for your murdered father binds the boy's awakening mind to yours—a silent link already humming as Scytale steps toward the cradle.",
                        "next": "b2_scytale_crysknife",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Bend low to touch infant Leto's brow, sensing the impossible ancient awareness already looking back from his cradle.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "A silent lightning-bridge flashes between father and newborn son: Leto is the blind spot that broke your vision, and his eyes are crystal clear. Behind you, Scytale draws his poisoned crysknife.",
                        "next": "b2_scytale_crysknife",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Touching the pre-born infant confirms the Golden Path now rests in flesh stronger than your own. Before you can draw breath, Hayt's boots scrape sharply behind you as the Tleilaxu master-key ignites.",
                        "next": "b2_hayt_awakening",
                        "slope": "contested",
                    },
                    {
                        "text": "Infant Leto's tiny fingers curl around your thumb with startling calm, anchoring your mind in the dark while the Face Dancer inside the room prepares his cruelest wager.",
                        "next": "b2_scytale_crysknife",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Whisper a shattered prayer to keep Chani's warmth beside you—refusing for one heart-stopping breath to let her go.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": "Your broken whisper trips the exact emotional key the Bene Tleilax wired into Hayt's nervous system: across the stone room, the ghola rises with terrible, mechanical grace and draws steel.",
                        "next": "b2_hayt_awakening",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Chani's cooling hand slips gently from yours while a soft, familiar voice murmurs from the nursery shadows—Scytale, blade lifted above your newborn children, offering to grow her back.",
                        "next": "b2_scytale_crysknife",
                        "slope": "contested",
                    },
                    {
                        "text": "Clinging to Chani's still, cooling wrist floods the carved stone chamber with unbearable mortal sorrow—the exact emotional crucible engineered to snap Hayt's manufactured Tleilaxu soul cleanly in half.",
                        "next": "b2_hayt_awakening",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_hayt_awakening",
        "title": "The Awakening of Duncan Idaho",
        "prose": (
            "\"To wake the dead, break the heart between two loves that cannot survive together.\" "
            "— Records of the Tleilaxu Masters, Bandalong.\n\n"
            "The moment grief over Chani's death rips through the stone room, the Bene Tleilax master "
            "compulsion detonates inside Hayt's cortex. His muscles surge forward with lethal swordmaster "
            "speed, blade gleaming toward your unguarded ribs while his mouth recites the programmed "
            "Tleilaxu litany offering a resurrected Chani. Yet mid-lunge, the horror of murdering his "
            "young Duke collides head-on with Tleilaxu wiring. Hayt screams, drops to his knees clutching "
            "his skull—and lifts his Tleilaxu eyes burning with the fully restored soul of Duncan Idaho."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_duncan",
        "ally_npc": "char_alia",
        "graph_x": 2180,
        "graph_y": -80,
        "options": [
            {
                "text": "Stand utterly motionless and speak his true name—Duncan—trusting your dead swordmaster to shatter the tank's chain.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "The blade stops a hair's breadth from your silk tunic, clattering onto the basalt as tears spill past metal rims. Duncan Idaho rises whole—just in time to hear Scytale hiss inside the twins' nursery.",
                        "next": "b2_scytale_crysknife",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Duncan groans through tearing psychic pain, smashing his own conditioning until Caladan's sea-wind returns to his eyes. Together you turn toward the doorway where Bijaz waits humming his last temptation.",
                        "next": "b2_bijaz_execution",
                        "slope": "contested",
                    },
                    {
                        "text": "Alia rushes to catch Duncan's trembling shoulders, weeping with fierce joy as the man returns from the machine—even as a sharp infant cry warns that Scytale has already reached the cradle.",
                        "next": "b2_scytale_crysknife",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Parry Hayt's lunge blind by sound and breath, fighting him hand to hand until the old muscle memory wakes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Your forearm meets his wrist in the exact Caladan drill he taught you at twelve years old. Recognition explodes like thunder behind his metal eyes; Duncan wrenches free of the compulsion and charges toward the nursery.",
                        "next": "b2_scytale_crysknife",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Fighting sightless draws a red line across your sleeve before Duncan hurls his own blade into the wall, cursing the Tleilaxu masters. Breathless and reborn, he turns his fury toward the waiting dwarf Bijaz.",
                        "next": "b2_bijaz_execution",
                        "slope": "contested",
                    },
                    {
                        "text": "Every blow you trade shakes loose another buried layer of Ginaz sword-training until Hayt vanishes completely and Duncan stands grinning fiercely through blood—just as Scytale's voice rings from the next chamber.",
                        "next": "b2_scytale_crysknife",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Call Alia to catch Duncan's gaze while you anchor him with the old Atreides hawk-oath of Caladan.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Alia's hand on his cheek and the hawk-oath in your voice snap every Tleilaxu wire cleanly. Duncan Idaho kneels, newly sworn to both siblings, and rises ready to silence Bijaz's treacherous tongue.",
                        "next": "b2_bijaz_execution",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The joint anchor pulls Duncan back from the abyss faster than any Mentat formula, though Alia's fierce possessive grip hints at storms ahead. Together you rush toward the nursery where Scytale holds steel.",
                        "next": "b2_scytale_crysknife",
                        "slope": "contested",
                    },
                    {
                        "text": "Restoring Duncan Idaho through human love rather than tank-bred terror creates an unprecedented miracle—one that chills the Tleilaxu master waiting down the corridor with Bijaz's final bargain.",
                        "next": "b2_bijaz_execution",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Order Duncan sharply to seize Bijaz the instant his mind clears, realizing the Bene Tleilax just proved immortality possible.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "Your crisp tactical command snaps Duncan's warrior discipline straight back into place; he salutes with fierce Caladan eyes and stalks down the passage to corner the singing dwarf.",
                        "next": "b2_bijaz_execution",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Before Duncan can reach Bijaz's cell, a sharp metallic scrape echoes from the birthing chamber—Scytale has dropped his Lichna-guise and seized the ultimate leverage over your bloodline.",
                        "next": "b2_scytale_crysknife",
                        "slope": "contested",
                    },
                    {
                        "text": "Grasping instantly that Duncan's rebirth changes human history forever, you keep your blind head high while your resurrected swordmaster steps beside you to end Bijaz's riddle-trap.",
                        "next": "b2_bijaz_execution",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_scytale_crysknife",
        "title": "Through the Eyes of the Son",
        "prose": (
            "Inside the stone nursery of Sietch Tabr, the midwife's robes fall away as Scytale drops "
            "his stolen skin and holds a gleaming poisoned crysknife across the tiny throats of newborn "
            "Leto and Ghanima. Calm as a merchant weighing spice, the Face Dancer delivers the conspiracy's "
            "last ultimatum: sign away CHOAM and throne for Tupile, and Chani will live again from "
            "Tleilaxu tanks; refuse, and your infants die here. Paul stands totally blind, empty-handed—"
            "until suddenly the dim room snaps into crisp, low-angle focus through the open eyes of his "
            "infant son Leto."
        ),
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Golden_Path",
        "focal_npc": "char_guild_tleilax",
        "ally_npc": "char_duncan",
        "graph_x": 2250,
        "graph_y": 20,
        "options": [
            {
                "text": "Borrow infant Leto's crystal sight for one breathless instant and hurl a Fremen dagger straight through Scytale's brow.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Guided through your newborn son's eyes, your arm snaps like a viper; steel buries itself between Scytale's eyebrows before his wrist can twitch. Across the cooling body, Bijaz shuffles out singing one last lure.",
                        "next": "b2_bijaz_execution",
                        "slope": "ascendant",
                    },
                    {
                        "text": "The impossible blind throw drops Scytale dead without scratching either child, leaving Duncan and Stilgar awestruck in the doorway. With the assassin gone, the grim duty of the Regency presses down.",
                        "next": "b2_regency_transfer",
                        "slope": "contested",
                    },
                    {
                        "text": "Killing through Leto's gaze saves both twins yet chills your marrow: your newborn boy did not even blink at the blood. From the shadow behind the tapestry, Bijaz applauds softly.",
                        "next": "b2_bijaz_execution",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Step slowly toward the cradle using Voice and Leto's shared sight to force Scytale's wrist upward, then disarm him.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Your Voice jerks Scytale's elbow half an inch high while Duncan's blade finishes the work cleanly, sparing the infants a shower of blood. Outside the nursery, Bijaz still waits with his Tleilaxu bargain.",
                        "next": "b2_bijaz_execution",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Scytale's dying gasp curses your uncanny sightless aim as Stilgar gathers the wailing twins into desert wool. Silence falls over Sietch Tabr—leaving only the question of who will hold the throne.",
                        "next": "b2_regency_transfer",
                        "slope": "contested",
                    },
                    {
                        "text": "Refusing to let infant Leto witness your own knife strike spares the boy's first hour from violence, yet leaves Duncan eyeing the trembling dwarf still crouching near Chani's bier.",
                        "next": "b2_bijaz_execution",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Signal awakened Duncan silently through Leto's sightline so your swordmaster takes Scytale from the blind angle.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "A tiny tilt of your blind chin gives Duncan the exact vector; his blade flashes before Scytale can breathe, sealing the resurrected swordmaster's loyalty in blood. Now the Council awaits your Regency decree.",
                        "next": "b2_regency_transfer",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Duncan cuts Scytale down cleanly and lifts tiny Leto with shaking reverence—yet his eyes harden instantly as Bijaz emerges from the archway still clutching a sterile tissue phial.",
                        "next": "b2_bijaz_execution",
                        "slope": "contested",
                    },
                    {
                        "text": "Trusting Duncan with your children's breath binds him to the Atreides heirs across centuries to come. With Scytale's body dragged away, Stilgar summons Alia and Irulan to the assembly cavern.",
                        "next": "b2_regency_transfer",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Speak straight through the shared mind-link to infant Leto as you strike—acknowledging your son as heir to the unseen Path.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "secret": True,
                "reactions": [
                    {
                        "text": "Your thrown crysknife nails Scytale to the beam in perfect unison with Leto's unblinking blue stare. The newborn answers in silent resonance—already older than his father—as you turn toward the Regency transfer.",
                        "next": "b2_regency_transfer",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Scytale crumples beside the cradle, his final sneer frozen in disbelief at an eyeless killer. Yet the Tleilaxu trap has one last tongue left: Bijaz kneels by the curtain whispering Chani's name.",
                        "next": "b2_bijaz_execution",
                        "slope": "contested",
                    },
                    {
                        "text": "Passing the unspoken torch in the moment of bloodshed leaves your blind sockets dry with terrible relief: you need not walk the Golden Path, for your son has already opened his eyes upon it.",
                        "next": "b2_regency_transfer",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_bijaz_execution",
        "title": "The Last Temptation of Bijaz",
        "prose": (
            "With Scytale's gray corpse hauled from the carpets, the dwarf Bijaz shuffles softly into "
            "the center of the chamber, clutching a cold silver tissue-vial. His mocking nursery tone "
            "melts into something almost tender as he murmurs the Tleilaxu's final snare: *Give me one "
            "scrap of Chani's cooling flesh before the deathstills claim her, and I alone will sing her "
            "back warm and laughing from the tanks.* Awakened Duncan Idaho stands beside Paul's blind "
            "shoulder, crysknife bare and trembling, awaiting a single syllable to kill the lure forever."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_duncan",
        "ally_npc": "char_guild_tleilax",
        "graph_x": 2300,
        "graph_y": -60,
        "options": [
            {
                "text": "Command Duncan clearly: 'Kill him'—refusing to reduce Chani's desert spirit into a Tleilaxu leash.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Duncan strikes once, swift and merciful, silencing the dwarf's seductive song before your own grief can betray you. Leaving the dark stain behind, you walk into the cavern to transfer the Imperial Regency.",
                        "next": "b2_regency_transfer",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Bijaz dies smiling as though even his death completes a subtle Tleilaxu verse. Stripped of every remaining temptation, you feel the dry desert wind already calling your boots toward Sietch Tabr's threshold.",
                        "next": "b2_desert_threshold",
                        "slope": "contested",
                    },
                    {
                        "text": "Duncan wipes his milk-white blade with a shudder—knowing how intimately he shares the dwarf's tank-born origin—and silently escorts your blind stride into the assembly hall where Alia waits.",
                        "next": "b2_regency_transfer",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Spare Bijaz's miserable life under strict lifetime confinement, refusing to add one more corpse to Chani's death-night.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Duncan sheathes his knife reluctantly while Stilgar binds the dwarf's wrists and smashes the silver tissue-vial beneath his boot. Yet sparing Bijaz leaves a faint, lingering whisper of Tupile hanging behind your ear.",
                        "next": "b2_regency_transfer",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Alia protests bitterly that mercy toward a Tleilaxu master invites snakes back into the nursery. Tired of every voice in the palace, you turn away from court intrigue straight toward the desert door.",
                        "next": "b2_desert_threshold",
                        "slope": "contested",
                    },
                    {
                        "text": "Led away alive, Bijaz hums a soft parting rhyme promising that another Tleilaxu courier still waits outside the basalt threshold—just in case blind grief outvotes imperial duty.",
                        "next": "b2_regency_transfer",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Smash the silver phial with your own blind heel and let Duncan judge the dwarf as a freed ghola.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Glass crunches beneath your desert boot. Duncan looks long into his maker's terrified servant, then ends Bijaz cleanly—declaring no human soul belongs to Bandalong's tanks. Together you face Alia's Regency.",
                        "next": "b2_regency_transfer",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Passing judgment to Duncan seals his emancipation from every Tleilaxu wire; he casts Bijaz's cloak into the dark and steadies your elbow as the dawn call pulls you toward the open bled.",
                        "next": "b2_desert_threshold",
                        "slope": "contested",
                    },
                    {
                        "text": "Crushing the phial yourself frees Duncan from feeling like your executioner—leaving him clear-eyed and fiercely protective as the weight of imperial succession settles over Sietch Tabr.",
                        "next": "b2_regency_transfer",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Listen to one line of Bijaz's song before halting him—forcing yourself to feel the full agony of saying no.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": "Tears salt your charred cheeks as you imagine Chani laughing again—and then you nod once to Duncan. Saying no with open grief costs everything, leaving only the desert threshold ahead.",
                        "next": "b2_desert_threshold",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your quiet endurance humbles even Bijaz in his final breath; Duncan ends the dwarf's life gently and leads you into the stone assembly cavern to settle the realm before sunrise.",
                        "next": "b2_regency_transfer",
                        "slope": "contested",
                    },
                    {
                        "text": "Facing the lure without hiding behind prophecy proves that Paul Atreides—not Muad'Dib—made this final refusal. Dawn light already filters through the outer moisture seals of Sietch Tabr.",
                        "next": "b2_desert_threshold",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_regency_transfer",
        "title": "The Signet of the Regency",
        "prose": (
            "In Sietch Tabr's great vaulted assembly cavern, blue spice-lamps cast tall wavering shadows "
            "across the faces of the survivors. Blind and wearing a patched desert stillsuit beneath no "
            "crown, Paul draws the heavy Atreides hawk-signet from his thumb and sets it into Alia's "
            "palm, naming her Imperial Regent until Leto and Ghanima come of age. Stilgar stands iron-jawed "
            "as protector of the twins; awakened Duncan swears his blade to Alia's side; and Princess "
            "Irulan drops to her knees weeping, vowing to devote her remaining life to raising Chani's "
            "children far from the Sisterhood's reach."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_alia",
        "ally_npc": "char_irulan",
        "graph_x": 2340,
        "graph_y": 30,
        "options": [
            {
                "text": "Warn Alia privately against the ancestral voices and bind Duncan to guard her mind as fiercely as her throne.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Alia's fingers tighten gratefully around Duncan's forearm as she promises never to drown in the dark chorus. Your counsel plants a fragile lifeline before Stilgar escorts you to the outer rock threshold.",
                        "next": "b2_desert_threshold",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Even as Alia nods solemnly, a flicker of sharp resentment crosses her tone—she is Regent now, not a frightened sister. Leaving her with the signet, you step directly toward the roaring dune-gate.",
                        "next": "b2_desert_walk_gate",
                        "slope": "contested",
                    },
                    {
                        "text": "Duncan catches the unspoken dread behind your warning and swears quietly to summon Lady Jessica back from Caladan if the shadow ever wakes inside Alia. Dawn calls at the moisture seals.",
                        "next": "b2_desert_threshold",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Entrust the twins' daily safety equally to Stilgar's desert discipline and Princess Irulan's penitent devotion.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Irulan lifts her tear-stained face in quiet amazement, swearing to defy Wallach IX itself rather than harm Chani's babies. Stilgar grunts reluctant approval as you turn toward the sunlit cavern mouth.",
                        "next": "b2_desert_threshold",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Elevating Irulan beside Stilgar stings Alia's pride and sharpens future fractures inside the Regency—yet grants Leto and Ghanima two fiercely loyal shields as you walk toward the waiting desert gate.",
                        "next": "b2_desert_walk_gate",
                        "slope": "contested",
                    },
                    {
                        "text": "Redeeming the broken Princess strips the Bene Gesserit of their last tool inside Sietch Tabr. Behind your blind back, Irulan gently rocks newborn Ghanima while Stilgar opens the outer seal.",
                        "next": "b2_desert_threshold",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Charge Alia to curb the Qizarate priesthood and summon Lady Jessica home from Caladan before the Temple consumes her.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": "Alia stiffens at your mother's name, torn between yearning and old fury, yet Stilgar seals your written dispatch for Caladan immediately. One final threshold separates you from the open erg.",
                        "next": "b2_desert_threshold",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Telling the newly crowned Regent to bow to Jessica sparks a dangerous gleam in Alia's eye—one that echoes an older, heavier laugh. Without turning back, you follow the wind to the desert gate.",
                        "next": "b2_desert_walk_gate",
                        "slope": "contested",
                    },
                    {
                        "text": "Ordering the Qizarate dismantled before you depart earns a fierce salute from Duncan and bitter murmurs from Temple scribes—leaving the seeds of tomorrow's struggle already sprouting as you reach the gate.",
                        "next": "b2_desert_walk_gate",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Strip away every imperial title aloud—leaving Alia the statecraft while declaring Muad'Dib dead before the sand claims him.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": "Gasps echo through the vaulted rock as you break the golden myth with your own hands, leaving only a blind Fremen stepping out to pay his debt to Shai-Hulud. Stilgar walks beside you to the threshold.",
                        "next": "b2_desert_threshold",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Alia weeps fiercely, knowing you are trying to spare her the weight of a living god—even as Qizarate priests outside refuse to let their legend die. You walk straight to the desert's edge.",
                        "next": "b2_desert_walk_gate",
                        "slope": "contested",
                    },
                    {
                        "text": "Killing Muad'Dib in the cavern frees Paul Atreides for the first time in fifteen years; Duncan bows deeper than he ever bowed to an Emperor and guides you toward the blinding dawn.",
                        "next": "b2_desert_walk_gate",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_desert_threshold",
        "title": "The Law of the Blind",
        "prose": (
            "\"We came from the desert, and to the desert we return our water when our eyes fail.\" "
            "— Sietch Tabr Funeral Litany.\n\n"
            "At the heavy moisture-seal portal of Sietch Tabr, dawn light burns pale copper across "
            "an endless sea of singing dunes. Paul stands blind in a salt-stiff Fremen stillsuit, face "
            "turned into the dry pre-storm wind carrying cinnamon spice and clean heat. Naib Stilgar "
            "weeps openly—giving water to the living dead—while awakened Duncan Idaho holds back the "
            "heavy canvas curtain and Alia watches silently from the stone shadow. Every Fremen knows "
            "the ancient mercy of the bled: the blind belong to Shai-Hulud."
        ),
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_duncan",
        "graph_x": 2380,
        "graph_y": -30,
        "options": [
            {
                "text": "Embrace Stilgar as brother rather than Emperor, asking him to remember Usul when the priests rewrite your name.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Stilgar presses his rough cheek to yours and swears by his own water-rings that neither Qizarate gold nor greening canals will erase the desert friend he loved. Ahead, the sand waits one pace beyond the rock.",
                        "next": "b2_desert_walk_gate",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your farewell nearly breaks the iron Naib; he begs one last time to let you stay hidden in the deep vaults, before nodding in bitter obedience to desert law as you step toward the dune-gate.",
                        "next": "b2_desert_walk_gate",
                        "slope": "contested",
                    },
                    {
                        "text": "As Stilgar steps back, a whisper brushes your ear from the rocky outer overhang—a last hidden Tleilaxu messenger clinging to shadow, hoping blind grief will still bend you at the final step.",
                        "next": "b2_desert_walk_gate",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Clasp Duncan Idaho's hand and tell him to keep Alia human—even if it costs him his newly reclaimed life.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": "Duncan's metal eyes shine with Caladan steel as he swears the oath without flinching, standing tall between his fallen Duke and the weeping court. Freed of his watch, you face the open erg.",
                        "next": "b2_desert_walk_gate",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Hearing you place Alia's soul on his shoulders weighs heavily on Duncan's newly stitched memory—yet he bows in faithful acceptance and pulls the wind-curtain wide for your final crossing.",
                        "next": "b2_desert_walk_gate",
                        "slope": "contested",
                    },
                    {
                        "text": "Duncan's sharp Mentat eyes flick briefly toward an unfamiliar hooded traveler loitering beside the rock-arch, alerting you that one final bargain still lingers between the cavern and the sand.",
                        "next": "b2_desert_walk_gate",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Speak a quiet parting blessing toward the nursery where infant Leto and Ghanima sleep—surrendering tomorrow to them.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": "Far inside the basalt chambers, a faint, steady presence answers your farewell—not crying, merely watching the future unfold with calm blue eyes. Your shoulders lighten as you reach the final dune-lip.",
                        "next": "b2_desert_walk_gate",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Alia catches the strange tremor of silent communion between father and son and shivers slightly, feeling already overshadowed by the twins she must raise. You step out into the burning air.",
                        "next": "b2_desert_walk_gate",
                        "slope": "contested",
                    },
                    {
                        "text": "Yielding the future wholly to Leto strips away your last imperial vanity—leaving only one razor-thin decision at the rim of the deep erg before the storm erases your tracks.",
                        "next": "b2_desert_walk_gate",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Pause silently in the doorway, listening to the wind and acknowledging how fiercely your mortal heart still aches for Chani.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": "Neither Stilgar nor Duncan rushes your silence; both know the best half of Paul Atreides died on the birthing rugs inside. Stepping onto the gravel apron, you hear a hushed voice from the overhang.",
                        "next": "b2_desert_walk_gate",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Your hesitation ripples through the watchful Fedaykin honor guard—for one suspended moment nobody knows whether Muad'Dib will become legend on the sand or break under the weight of grief.",
                        "next": "b2_desert_walk_gate",
                        "slope": "contested",
                    },
                    {
                        "text": "Out beside the sun-baked rock pillar, a concealed Tleilaxu courier sees your shoulders bow and quietly lifts a sealed Guild transit seal for Tupile—offering one last exit from the sand.",
                        "next": "b2_desert_walk_gate",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_desert_walk_gate",
        "title": "Into the Deep Erg",
        "prose": (
            "\"Now I am free.\" — Attributed to Muad'Dib at the Edge of Sietch Tabr, Recorded by "
            "Princess Irulan.\n\n"
            "One pace past the basalt threshold, the deep erg hums beneath Paul's boots as morning "
            "heat lifts dry spice-dust into the sky. Behind him wait Alia's trembling Regency, the "
            "pre-born twins Leto and Ghanima, and—pressed inside the shadow of the outer rock-arch—a "
            "final clandestine Tleilaxu courier holding a Guild writ for Tupile and the forbidden "
            "promise of a resurrected Chani. Ahead stretches only the merciless sand, where a blind "
            "man may shed his godhood and vanish into wind."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_guild_tleilax",
        "graph_x": 2430,
        "graph_y": 0,
        "options": [
            {
                "text": "Walk blind and unaided into the singing dunes by Fremen law, severing Muad'Dib from empire forever.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Sand closes smoothly over your boots as you stride into the blinding glare without a backward glance. Behind you, Stilgar whispers *He was Fremen*—and nine years later your twins step onto the shifting dunes of Arrakis.",
                        "next": "b3_twins_sietch_tabr",
                        "slope": "ascendant",
                    },
                    {
                        "text": "You leave the Tleilaxu courier empty-handed in the rock shadow while hot wind strips away palace incense forever. Even as your figure dissolves in heat-haze, Alia's priests begin twisting your legend behind the stone.",
                        "next": "b3_twins_sietch_tabr",
                        "slope": "contested",
                    },
                    {
                        "text": "Walking sightless into Shai-Hulud's domain breaks the oracle's final clasp—though a nameless, scarred wanderer will not vanish easily from Dune's memory when your children grow tall in Sietch Tabr.",
                        "next": "b3_twins_sietch_tabr",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Leave Stilgar and Duncan coded desert warnings against Alia's priesthood, then disappear into the southern erg.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": "Your cryptic parting couplet lodges straight in Duncan's Mentat memory as dry wind swallows your cloak. Nine summers hence, in a greening Arrakis haunted by ghosts, Leto and Ghanima inherit your unfinished war.",
                        "next": "b3_twins_sietch_tabr",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Stilgar clutches your spoken cautions like sacred talismans while watching you vanish into copper dust. Yet words alone cannot hold back the green qanats or the whispers rising inside Alia's Temple.",
                        "next": "b3_twins_sietch_tabr",
                        "slope": "contested",
                    },
                    {
                        "text": "Planting doubts against your own church ensures the myth never wholly calcifies—and sets the stage for a blind desert Preacher to return when Sietch Tabr's twins reach their sharpest peril.",
                        "next": "b3_twins_sietch_tabr",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Take the hidden Tleilaxu courier's Guild writ for Tupile—trading CHOAM and throne for a resurrected Chani.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "LTE",
                "gate_threshold": 0.15,
                "reactions": [
                    {
                        "text": "Grief breaks every iron vow at the final step. Your blind fingers close around the Guild transit seal; abandoning desert law, Regency, and the unbearable Golden Path alike, you vanish off-world toward Tupile's gilded cage.",
                        "next": "page_end_b2_ghola_chani",
                        "slope": "ascendant",
                        "desirability": des_linear(
                            [
                                ("char_atreides", "Golden_Path", -1.1),
                                ("char_atreides", "Fremen_Empire", -0.6),
                                ("char_guild_tleilax", "p2Prescience_Humility", 0.5),
                            ],
                            bias=-0.05,
                        ),
                        "extra_effects": [
                            ("char_atreides", "Golden_Path", -0.10),
                            ("char_atreides", "Fremen_Empire", -0.10),
                        ],
                    },
                    {
                        "text": "Your fingers brush the cool metal writ—and recoil from the sterile stench of Bandalong's tanks. Crushing the token beneath your heel, you stagger blind onto the clean sand, leaving the twins to claim tomorrow.",
                        "next": "b3_twins_sietch_tabr",
                        "slope": "contested",
                    },
                    {
                        "text": "Before you can seal the bargain, awakened Duncan Idaho intercepts the Tleilaxu courier in the rock shadow and shatters the Guild writ with his pommel—forcing you onto the open erg as a free man.",
                        "next": "b3_twins_sietch_tabr",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Cast off every shred of prophecy and whisper silently to infant Leto II—entrusting the Golden Path to unblinded eyes.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "secret": True,
                "reactions": [
                    {
                        "text": "A warm, ancient assent brushes your mind from deep inside Sietch Tabr as you surrender the terrible vision you dared not complete. Stepping off the rock into singing sand, you leave the cosmos to your son.",
                        "next": "b3_twins_sietch_tabr",
                        "slope": "ascendant",
                    },
                    {
                        "text": "Free at last from the prison of omniscience, you walk sightless into the rising Coriolis haze while behind you nine years turn swiftly—bringing green canals, awakening ghosts, and the children of Dune.",
                        "next": "b3_twins_sietch_tabr",
                        "slope": "contested",
                    },
                    {
                        "text": "Surrendering the Golden Path to your children buys you mortal silence under the sun, yet binds Leto and Ghanima to a far harsher crucible when the desert begins to die beneath Alia's Regency.",
                        "next": "b3_twins_sietch_tabr",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
]
