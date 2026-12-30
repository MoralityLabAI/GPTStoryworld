#!/usr/bin/env python3
"""Book I (Dune) · Arc 04: Cave of Ridges, Tahaddi al-Burhan & March to Sietch Tabr.

24 bespoke SweepWeave 0.1.9 encounters (b1_a04_e01 .. b1_a04_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b1_a04_e01",
        "title": "The Moisture Seal of the Cave of Ridges",
        "prose": (
            '"A desert man measures every guest by the hinge of his seal before he asks a name." '
            "--From the Manual of Muad'Dib by the Princess Irulan.\n\n"
            "Stilgar's scouts draw back the weighted plastone curtain guarding the Cave of Ridges, and "
            "the sour, living breath of a hidden Fremen hold washes over your stillsuit mask. "
            "Cinnamon melange, recycled sweat, oiled leather, and wet rock hang thick in the cool dark. "
            "Beside you, Lady Jessica adjusts her catchtube with deliberate stillness while Chani watches "
            "your boots for careless dust dragged across the sacred water-lock."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Brush every grain from your boots and seal the baffle behind you without waiting for Stilgar's order.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Your gloved thumb seats the ribbed gasket flush against the limestone frame. Stilgar grunts softly in approval, while Chani lowers her maula pistol a half-inch and lets her shoulders uncoil beside the inner doorway.",
                        "next": "b1_a04_e09",
                    },
                    {
                        "text": "The heavy plastone drags against your shoulder and lets a thin tongue of dry desert wind hiss inside. Two young fedaykin hiss behind their nose plugs, reminding you that clumsy haste steals communal breath.",
                        "next": "b1_a04_e10",
                    },
                    {
                        "text": "Stilgar praises your neatness aloud, yet you catch Jessica exchanging a cold glance with Chani: too flawless a desert habit on an off-world boy smells faintly of rehearsed Bene Gesserit theater.",
                        "next": "b1_a04_e11",
                    },
                ],
            },
            {
                "text": "Hold your ducal bearing at the rock threshold and ask Stilgar to announce his troop's hospitality law.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Stilgar answers with grave formality, naming the sanctuary laws of the ichwan bedwine. Your refusal to grovel earns a reluctant stillness from the older warriors lining the shadowy corridor ahead.",
                        "next": "b1_a04_e10",
                    },
                    {
                        "text": "A burly warrior near the lantern spits into his sleeve in disgust. Stilgar snaps at him to keep quiet, yet warns you sharply that Caladan titles weigh nothing inside a dry rock fissure.",
                        "next": "b1_a04_e11",
                    },
                    {
                        "text": "Chani translates your imperial phrasing into clipped Fremen courtesy before anyone can strike, quietly steering the troop to believe you spoke out of noble ignorance rather than deliberate aristocratic insult.",
                        "next": "b1_a04_e09",
                    },
                ],
            },
            {
                "text": "Let Jessica step through first and study the troop's unspoken hierarchy from the cooler rock ledge.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Stepping back reveals every hidden sentry alcove and water-catchment trough cut along the ceiling. Jessica draws the wary stares toward her Reverend Mother poise, granting you space to weigh every armed hand.",
                        "next": "b1_a04_e11",
                    },
                    {
                        "text": "Several warriors mutter that a boy who hides behind a mother's robe brings poor water to a fighting sietch. Stilgar frowns over his beard, already doubting whether you belong among combat adults.",
                        "next": "b1_a04_e09",
                    },
                    {
                        "text": "Chani notices your eyes tracking the guards' foot stances rather than the lamps. She tilts her chin toward a brooding fighter in the rear—Jamis—whose fingers already worry the hilt at his sash.",
                        "next": "b1_a04_e10",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Check the condensation louver by touch and latch the secondary trap before opening your faceplate.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Your fingertips find the hidden brass pin that seals the upper vapor bleed before a drop escapes. Stilgar blinks in genuine astonishment, murmuring that Kynes himself taught few off-worlders such craft.",
                        "next": "b1_a04_e09",
                    },
                    {
                        "text": "The louver catches cleanly under your palm, yet an elder water-warden bristles at an outsider laying hands on tribal fittings. Stilgar waves the elder down, though distrust lingers around the lamps.",
                        "next": "b1_a04_e11",
                    },
                    {
                        "text": "Your uncanny mastery of the seal wakes a hushed whisper of Lisan al-Gaib along the tunnel wall. Chani frowns through the gloom, recognizing how swiftly reverence turns into a cage for the living.",
                        "next": "b1_a04_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e02",
        "title": "Water Rings and Spice Coffee",
        "prose": (
            "Inside the main cavern, glowglobes bob against soot-darkened vaults while the troop unhooks "
            "its nose plugs in shared relief. A heavy bronze kettle hums over a shielded heat-coil, "
            "thickening the dim chamber with bitter, spiced coffee steam. Stilgar sits cross-legged on "
            "woven spice-fiber matting, fingering a cord of stamped brass water rings. Beside him, "
            "Chani pours the dark brew with steady wrists, watching whether your hands tremble when "
            "offered a cup worth a man's life out on the bled."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Accept the heated cup with both palms, sip sparingly, and return the dregs toward the kettle-keeper.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You drink without spilling a vapor-bead and incline your head in the spare desert fashion. Stilgar slides a thin copper measure closer to his knee, judging your restraint worthy of an apprentice.",
                        "next": "b1_a04_e10",
                    },
                    {
                        "text": "The raw melange scalds your palate and brings a sharp involuntary cough that sprays faint mist. Quiet murmurs ripple through the circle as hardened eyes count the lost droplets against your worth.",
                        "next": "b1_a04_e11",
                    },
                    {
                        "text": "Chani catches the brief indigo flash in your pupils as the spice hits your bloodstream. While Stilgar sees polite discipline, she realizes the coffee just unlocked something stranger behind your calm face.",
                        "next": "b1_a04_e12",
                    },
                ],
            },
            {
                "text": "Ask Stilgar directly what price the troop demands in exchange for shelter from Harkonnen patrols.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar respects bluntness over courtly flattery. He lays out the plain desert ledger: your mother teaches the Weirding Way to his fighters, and you earn your water through labor or steel.",
                        "next": "b1_a04_e11",
                    },
                    {
                        "text": "Jamis barks a harsh laugh from the shadowed bench, accusing you of bargaining like a Carthag water-seller. Stilgar silences him with a flat palm, yet your mercantile phrasing leaves bitter grit.",
                        "next": "b1_a04_e12",
                    },
                    {
                        "text": "Jessica answers before Stilgar finishes, threading subtle Missionaria phrases into the bargain. You realize she is trading away your neutrality to purchase immediate breathing room under the mountain roof.",
                        "next": "b1_a04_e10",
                    },
                ],
            },
            {
                "text": "Offer Stilgar your Atreides signet-knowledge of Harkonnen garrisons as tribute beside the coffee hearth.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You sketch Arrakeen's landing corridors and fuel depots in dust on the cavern stone. Stilgar leans forward with sudden hunger, recognizing tactical precision his desert raiders have lacked for years.",
                        "next": "b1_a04_e12",
                    },
                    {
                        "text": "Several elders dismiss city troop counts as stale news from a fallen house. Stilgar wipes your dust-map away with his boot heel, warning that dead dukes make unreliable strategists.",
                        "next": "b1_a04_e10",
                    },
                    {
                        "text": "As you trace the garrison lines, a terrifying vision of burning cities flashes behind the steam. Stilgar smiles at your martial sharpness, unaware you suddenly dread the war he craves.",
                        "next": "b1_a04_e11",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch your gratitude into the low cadence of hearth-kin so the tense cavern relaxes around Stilgar.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your baritone drops half a register into the soothing rhythm of desert elders. Hands drift off knife hilts across the cavern, and Stilgar pours a second measure with unaccustomed warmth.",
                        "next": "b1_a04_e10",
                    },
                    {
                        "text": "The harmonic register catches the younger guards cleanly, but Jamis flinches as though stung by a scorpion and snarls about witch-craft fouling the coffee smoke before Stilgar intervenes.",
                        "next": "b1_a04_e12",
                    },
                    {
                        "text": "Jessica lowers her eyes in silent warning: you bent the room to your cadence, yet Chani sensed the unnatural pull on her own heartbeat and now watches your mouth with sharp wariness.",
                        "next": "b1_a04_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e03",
        "title": "The Amtal Rule Whispered in Shadow",
        "prose": (
            "Far from the kettle's warmth, Jamis sits hunkered against a basalt rib, whetting nothing "
            "yet flexing his scarred knuckles in slow, deliberate cycles. Everyone in the cave remembers "
            "how Lady Jessica threw him onto the stone ledge above the basin before he could loose a blow. "
            "Chani murmurs the Fremen word amtal into the cool air—the rule of testing a thing to "
            "destruction to discover its true limits. Stilgar watches his warrior's pride festering "
            "like an uncleaned sand-wound."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Approach Jamis openly in the lamplight and honor his skill on the rock ledge before the troop.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your measured praise strips away the laughter of the younger scouts without sounding like pity. Jamis scowls at his boots, yet Stilgar nods once, grateful you tried to cool hot blood.",
                        "next": "b1_a04_e11",
                    },
                    {
                        "text": "Jamis springs half upright, spitting that a water-fat boy has no standing to excuse a seasoned Fremen fighter. Your courtesy only sharpens his certainty that you mock him.",
                        "next": "b1_a04_e12",
                    },
                    {
                        "text": "Stilgar lets the tense exchange run longer than necessary; you realize the Naib is using Jamis's anger as an amtal probe of his own, measuring whether your nerve cracks under insult.",
                        "next": "b1_a04_e13",
                    },
                ],
            },
            {
                "text": "Hold your ground across the cavern and meet Jamis's stare without blinking until he looks down.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold Atreides poise locks onto his dark, blue-within-blue gaze. Jamis does not yield, yet the scouts near the wall stop snickering and draw back from the line between you.",
                        "next": "b1_a04_e12",
                    },
                    {
                        "text": "Your unyielding glare confirms every suspicion in Jamis's chest. He slaps the cavern wall with an open palm and begins reciting the ancient grievances that justify a formal challenge.",
                        "next": "b1_a04_e13",
                    },
                    {
                        "text": "Chani steps subtly between your sightlines as if carrying water-skins, whispering that staring down a humiliated warrior leaves him only one doorway left to recover his name.",
                        "next": "b1_a04_e11",
                    },
                ],
            },
            {
                "text": "Ask Stilgar quietly whether sietch custom allows a non-lethal trial to settle the ledge dispute.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar speaks low against the rock wall, explaining the strict boundaries of the Tahaddi law so you will not stumble into an accidental blood-claim before you are ready.",
                        "next": "b1_a04_e13",
                    },
                    {
                        "text": "Stilgar's face hardens like dry shale. He reminds you that in the deep desert a mercy-duel wastes moisture and breeds feuds; only decisive blood or clear submission holds a troop together.",
                        "next": "b1_a04_e11",
                    },
                    {
                        "text": "Jessica hears your plea for restraint and hides a bitter flinch: she taught you Caladan honor, yet she knows a gentle heir rarely survives a Fremen cave intact.",
                        "next": "b1_a04_e12",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Map the micro-tremors in Jamis's shoulders and hips to read his favored lunge before he rises.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Prana-bindu focus slows the cave to crisp geometry: Jamis favors his left ankle when angry, cocking his shoulder a fraction early before a low sweep. You memorize every giveaway.",
                        "next": "b1_a04_e11",
                    },
                    {
                        "text": "Jamis senses your clinical scrutiny crawling across his joints like a hunting insect. He curses under his breath and shifts into deeper shadow, denying you any further view of his stance.",
                        "next": "b1_a04_e13",
                    },
                    {
                        "text": "Your body learns how to kill him before your conscience consents. Looking at his tired jaw and dusty sleeves, you feel the chilling detachment of Duncan's training warring against pity.",
                        "next": "b1_a04_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e04",
        "title": "Chani's Warning at the Rock Arch",
        "prose": (
            "Near the vaulted alcove where water-condenser pipes sweat into ceramic bowls, Chani catches "
            "your sleeve with surprising gentleness. Her elfin face looks older in the amber glowglobe "
            "light, framed by the dark scarf of a desert daughter who has watched many men enter the "
            "fighting circle and leave inside deathstill shrouds. She speaks scarcely above the drip "
            "of condensed vapor, warning you that Jamis is no braggart—he fights left-handed when "
            "cornered and strikes low when off-worlders expect a gentleman's high parry."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Thank Chani without bravado and ask why she risks tribal anger by warning an outsider.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Her dark blue eyes search yours without flinching. She admits she hates needless waste in the troop—and adds softly that your face looks strangely familiar, as if from a dry-season dream.",
                        "next": "b1_a04_e12",
                    },
                    {
                        "text": "Chani snaps her wrist free from the conversation, insisting she serves only Stilgar's judgment and the sietch's survival, not the soft feelings of a fallen off-world boy.",
                        "next": "b1_a04_e13",
                    },
                    {
                        "text": "You confess you dreamed of her on Caladan before ever seeing Arrakis; Chani goes rigidly still, torn between wonder and suspicion that your mother's legends are already manipulating her.",
                        "next": "b1_a04_e14",
                    },
                ],
            },
            {
                "text": "Memorize her tactical warning about Jamis's switch-hand and ask what footwork the cavern dust punishes.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Chani taps the slick limestone dust with her boot toe, showing how grit gathers near the south lantern. Practicality softens her reserve; she trusts fighters who listen instead of boasting.",
                        "next": "b1_a04_e13",
                    },
                    {
                        "text": "She warns you sharply not to treat a living warrior like a mechanical training dummy. If you fight only from calculation, Jamis's desperate fury will still tear through your ribs.",
                        "next": "b1_a04_e14",
                    },
                    {
                        "text": "Watching from across the arch, Jessica notes how quickly you lean into Chani's counsel rather than hers, feeling the first quiet wedge opening between Bene Gesserit design and desert devotion.",
                        "next": "b1_a04_e12",
                    },
                ],
            },
            {
                "text": "Tell Chani you will try to spare Jamis if the troop forces steel between you.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Chani's expression softens for a heartbeat before hardening back into desert realism. She promises to stand close to the circle, yet prays you abandon mercy before it gets you killed.",
                        "next": "b1_a04_e14",
                    },
                    {
                        "text": "She catches your forearm fiercely, hissing that Jamis will read hesitation as contempt and carve your throat open. Here, mercy in the Tahaddi ring is simply suicide dressed in pride.",
                        "next": "b1_a04_e12",
                    },
                    {
                        "text": "A sudden prescient flash shows you both standing over a deathstill while Jamis's children watch. Chani misreads your shudder as fear of the knife rather than terror of what victory costs.",
                        "next": "b1_a04_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e05",
        "title": "The Crysknife Unfixed from Bone",
        "prose": (
            "Stilgar lays a wrapped bundle across your lap while the troop sharpens its silence around "
            "the hearth. Inside the oiled chamois rests a milky-white crysknife ground from the tooth "
            "of Shai-Hulud—unfixed, warm from the proximity of living flesh, balanced far lighter than "
            "any Caladan kindjal. You recall Shadout Mapes's rasping warning in the sunlit hall of "
            "Arrakeen and Duncan Idaho's relentless drills against personal shields. Out here, no "
            "Holtzman field will slow a blade."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Test the crysknife's balance in tight figure-eights, purging Duncan's slow-blade shield cadence from your wrist.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "The gleaming tooth sings lightly through the still air, feather-quick at the turn. Stilgar watches your grip adjust without wasted motion and concedes you handle steel better than most youths.",
                        "next": "b1_a04_e13",
                    },
                    {
                        "text": "Twice your forearm checks itself near the apex of the arc, betrayed by years of training against buzzing practice shields. An old scout chuckles darkly, spotting the off-world habit immediately.",
                        "next": "b1_a04_e14",
                    },
                    {
                        "text": "Duncan's laughing voice echoes so sharply in your memory that grief nearly slips the hilt. Jessica observes your pale knuckles and realizes the knife carries dead men's ghosts already.",
                        "next": "b1_a04_e15",
                    },
                ],
            },
            {
                "text": "Keep the tooth half-wrapped and ask Stilgar the sacred oath governing an unfixed blade.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Stilgar recites the ancient law with grave pride: never sheathe a bared crysknife unblooded, and never let an unfixed tooth stray far from living skin lest it crack and die.",
                        "next": "b1_a04_e14",
                    },
                    {
                        "text": "Jamis jeers from the far ledge that asking a knife's theology will not sharpen a boy's elbow. Stilgar silences him, yet the taunt leaves the crowd restless for proof.",
                        "next": "b1_a04_e15",
                    },
                    {
                        "text": "Holding the worm-tooth wakes an eerie resonance with the spice in your veins; Chani glances away when she sees the milky edge catch the lamplight as if answering your pulse.",
                        "next": "b1_a04_e13",
                    },
                ],
            },
            {
                "text": "Compare the crysknife's reach quietly against the kindjal strapped beneath your torn ducal tunic.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Mentat geometry measures the two-centimeter difference in point recovery and guard weight. You set the metal blade aside cleanly, choosing to meet Fremen law with Fremen tooth alone.",
                        "next": "b1_a04_e15",
                    },
                    {
                        "text": "Exposing steel from off-world draws low growls along the wall. Stilgar snaps that no imperial iron may enter the circle; if you fight, you fight as sand meets sand.",
                        "next": "b1_a04_e13",
                    },
                    {
                        "text": "Jessica whispers that discarding your father's kindjal symbolizes more than weaponry: once you accept the Maker's tooth, your retreat back into Landsraad nobility begins to close forever.",
                        "next": "b1_a04_e14",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Run a rapid prana-bindu nerve reset down your arm to strip shield-speed reflexes completely.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Breath locks, fascia releases, and every motor path recalibrates to bare-flesh velocity. When you flick the tooth upward, even Stilgar cannot trace the middle arc of the white blur.",
                        "next": "b1_a04_e13",
                    },
                    {
                        "text": "The sudden inhuman snap of your wrist brings gasps of superstitious alarm from three scouts. Stilgar raises a calming hand, though his own eyes narrow at the speed you hid until now.",
                        "next": "b1_a04_e15",
                    },
                    {
                        "text": "Jessica feels a chill despite her pride: your prana-bindu rewrite outpaced what she herself taught you, hinting at terrifying control blooming beyond any Sisterhood syllabus.",
                        "next": "b1_a04_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e06",
        "title": "Jessica's Counsel on the Weirding Burden",
        "prose": (
            '"Beware the legend that opens a locked door for you; once inside, its hinges swing only one way." '
            "--From Collected Sayings of Muad'Dib by the Princess Irulan.\n\n"
            "While Stilgar settles an argument over water-bag seals, Lady Jessica draws you behind a "
            "curtain of hanging spice-cloth. Her cheekbones look gaunt in the filtered gloom, yet her "
            "Bene Gesserit composure remains razor-honed. She reminds you that the Missionaria Protectiva "
            "planted these prophecies centuries ago for survival—not so you would drown in them. "
            "Win cleanly, she urges, or the troop will either slay you as a fraud or crown you as a god."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Reject Missionaria theatrics and swear to face Jamis strictly as an ordinary man under desert law.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Jessica studies your stubborn jaw and slowly exhales, seeing Duke Leto's clean defiance in you. She nods once, consenting to keep her own Voice silent while you claim your own standing.",
                        "next": "b1_a04_e14",
                    },
                    {
                        "text": "Your mother grips your shoulder with sudden ferocity, whispering that ordinary men die in caves like this while Harkonnen troops still occupy Arrakeen and hunt your unborn sister.",
                        "next": "b1_a04_e15",
                    },
                    {
                        "text": "Behind the spice-cloth, Chani overhears your refusal to wear borrowed prophecy. She says nothing, yet the wary distance in her eyes thaws by one quiet, consequential degree.",
                        "next": "b1_a04_e16",
                    },
                ],
            },
            {
                "text": "Accept Jessica's Missionaria framing so the troop fears challenging either of you after tonight.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Jessica swiftly drills two archaic desert proverbs into your cadence, tightening the protective armor of myth around both of you before the circle can demand heavier blood.",
                        "next": "b1_a04_e15",
                    },
                    {
                        "text": "Even as you agree, your own stomach twists at the cynicism of bending faithful desert people to manufactured scripture. Jessica senses your revulsion and hardens her mask.",
                        "next": "b1_a04_e16",
                    },
                    {
                        "text": "A flash of prescient heat burns behind your eyes: using the planted legend saves your mother tonight, yet feeds the very fanaticism that will one day break free of your leash.",
                        "next": "b1_a04_e14",
                    },
                ],
            },
            {
                "text": "Confront Jessica about the Harkonnen bloodline you saw in the stilltent and its place in this room.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Jessica goes pale beneath the cavern dust, yet meets your gaze without evasion. Naming the Baron's taint openly strips its secret leverage and forces honesty back between mother and son.",
                        "next": "b1_a04_e16",
                    },
                    {
                        "text": "She hisses that this cave is no chamber for bitter confessions while blades wait ten paces away. Her hand trembles once against her belly before she restores iron composure.",
                        "next": "b1_a04_e14",
                    },
                    {
                        "text": "In the quiet after your accusation, you feel the faint, terrifying awareness of your unborn sister stirring inside Jessica—already listening, already learning fear and ruthlessness from your quarrel.",
                        "next": "b1_a04_e15",
                    },
                ],
            },
            {
                "text": "[VOICE] Answer Jessica in exact Bene Gesserit command cadence so she hears you are no longer her pupil.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Every harmonic edge lands where a Reverend Mother expects submission. Jessica freezes mid-breath, then inclines her head in stunned recognition: her son now wields the instrument as an equal.",
                        "next": "b1_a04_e14",
                    },
                    {
                        "text": "She shakes off your pitch within two heartbeats, eyes blazing with insulted discipline. Never turn the Sisterhood's weapon upon your own mother, she warns, though her throat stays dry.",
                        "next": "b1_a04_e16",
                    },
                    {
                        "text": "Stilgar parts the hanging cloth at that exact instant and sees a mother bowing before a fifteen-year-old boy; the misunderstanding deepens his awe far beyond anything Jessica intended.",
                        "next": "b1_a04_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e07",
        "title": "Jamis Invokes the Tahaddi al-Burhan",
        "prose": (
            "The quiet breaks with the crack of a water-gourd hurled against basalt. Jamis strides into "
            "the center of the cavern, eyes blazing cobalt in the glowglobe glare, and cries out the "
            "formal challenge: Tahaddi al-Burhan—the test to the death! Because Jessica claims the right "
            "of a Sayyadina, she may name a champion; Jamis points a trembling, calloused finger straight "
            "at your chest and demands the boy answer for the Weirding humiliation on the ridge. "
            "Stilgar's jaw locks like iron under tribal law."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Step smoothly into the open floor and accept the Tahaddi challenge in your own name.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your calm stride quiets the shouting scouts at once. Stilgar strikes his palm against his chest in somber acknowledgment, sealing the circle under ancient law without further insult.",
                        "next": "b1_a04_e15",
                    },
                    {
                        "text": "Jamis laughs harshly, mocking your slight shoulders as easy water for the tribe's deathstill. Jessica tries to intervene, only for Stilgar's stern look to hold her back at the wall.",
                        "next": "b1_a04_e16",
                    },
                    {
                        "text": "The troop cheers your courage, yet Chani stares at your quiet eyes with sudden grief: she realizes you stepped forward not for glory, but because no safer road exists.",
                        "next": "b1_a04_e09",
                    },
                ],
            },
            {
                "text": "Challenge Stilgar's interpretation of the rite, insisting a troop leader can still overrule blood-spite.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Stilgar pauses to answer every clause of sietch custom aloud, proving before the troop that he does not bend law for newcomers—and privately respecting your sharp grasp of precedent.",
                        "next": "b1_a04_e16",
                    },
                    {
                        "text": "Shouts of cowardice erupt from Jamis's faction. Stilgar's beard bristles as he warns that questioning a Naib's law in front of his fighters only drags you deeper into blood-debt.",
                        "next": "b1_a04_e09",
                    },
                    {
                        "text": "Stilgar's eyes betray a flicker of sorrow beneath his granite tone: he wishes he could forbid Jamis's folly, yet any Naib who breaks the amtal loses command before morning.",
                        "next": "b1_a04_e15",
                    },
                ],
            },
            {
                "text": "Offer Jamis public restitution in labor and water-service if he withdraws the death-claim now.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Several elders murmur approvingly at your sober willingness to serve rather than spill tribal moisture. Jamis refuses anyway, yet the moral burden of the killing now rests visibly on him.",
                        "next": "b1_a04_e09",
                    },
                    {
                        "text": "Jamis spits across the floor, declaring no slave-labor washes off a witch's bruise. The younger fighters bang their fists against rock, hungry for steel instead of humble compromise.",
                        "next": "b1_a04_e15",
                    },
                    {
                        "text": "Jessica watches Jamis reject your mercy and feels a cold certainty settle over her: the Fremen crowd just watched an Atreides duke offer peace before drawing a sacred tooth.",
                        "next": "b1_a04_e16",
                    },
                ],
            },
            {
                "text": "[VOICE] Command the brawling cavern to stillness so Stilgar can invoke formal Tahaddi rules cleanly.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "One razor-tuned syllable slices through the uproar like cold desert air. Every shouting mouth snaps shut simultaneously, leaving Stilgar free to name the duel's exact terms in unbroken silence.",
                        "next": "b1_a04_e15",
                    },
                    {
                        "text": "The command freezes Jamis's arm in mid-gesture, and fury doubles in his eyes when he realizes his own muscles obeyed your voice. He howls for steel twice as fiercely.",
                        "next": "b1_a04_e09",
                    },
                    {
                        "text": "Stilgar clears his throat unevenly, hiding the shock in his knees. You imposed order without bloodshed, yet half the cave now suspects a supernatural prophet stands among their lanterns.",
                        "next": "b1_a04_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e08",
        "title": "The Ring of Glowglobes",
        "prose": (
            "The troop pulls back into a tight stone amphitheater lit by six drifting glowglobes that "
            "throw long, restless shadows across the grit-strewn limestone. Stilgar commands both "
            "combatants to strip to their stillsuit loincloths—no shields, no concealed needles, no "
            "armor, only bare skin, desert dust, and two milky crysknives. Cool cavern drafts raise "
            "gooseflesh along your ribs as Chani hands you her own borrowed blade with steady fingers, "
            "while Jamis rolls his thick shoulders and smiles like a starved jackal."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Rub cavern dust into your bare palms and test the limestone's traction before saluting Stilgar.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dry grit seals your grip against sweat while your bare heels map every slick ridge inside the circle. Stilgar lowers his arm cleanly, acknowledging a fighter who respects the ground.",
                        "next": "b1_a04_e16",
                    },
                    {
                        "text": "Jamis taunts your careful preparation as the fussiness of a frightened water-boy and lunges early to steal the center lantern, forcing you to pivot sharply off-balance.",
                        "next": "b1_a04_e09",
                    },
                    {
                        "text": "Chani notices you kept her crysknife angled low rather than parading it before the lamps; she recognizes Gurney's quiet practicality hiding beneath a boy's lean frame.",
                        "next": "b1_a04_e10",
                    },
                ],
            },
            {
                "text": "Recite the Litany Against Fear beneath your breath and drop into absolute prana-bindu stillness.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fear passes through your chest like wind over stone, leaving only clear heartbeat and luminous focus. When Jamis feints, your torso glides aside with effortless economy.",
                        "next": "b1_a04_e09",
                    },
                    {
                        "text": "Your serene immobility rattles the surrounding scouts into restless muttering; Jamis roars to break the eerie hush and charges straight at your throat with reckless speed.",
                        "next": "b1_a04_e10",
                    },
                    {
                        "text": "Jessica recognizes the exact rhythmic drop of your ribs and feels a sharp pang of dread: the Litany frees you from panic, yet also numbs you to the tragedy about to unfold.",
                        "next": "b1_a04_e16",
                    },
                ],
            },
            {
                "text": "Salute Jamis with the formal Caladan blade-greeting and speak a wish that his blade chip and shatter.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hearing the sacred Fremen duel-blessing spoken cleanly in your voice startles Jamis into answering in kind. For one stark heartbeat, off-worlder and desert warrior stand as equals.",
                        "next": "b1_a04_e10",
                    },
                    {
                        "text": "Jamis snarls back the curse with venomous delight, slashing the air between you to show he cares nothing for courtly gestures before the blood begins to spill.",
                        "next": "b1_a04_e16",
                    },
                    {
                        "text": "Stilgar narrows his eyes as the traditional invocation leaves your lips; he wonders who taught you that phrase—Chani, your mother's hidden lore, or the desert itself.",
                        "next": "b1_a04_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e09",
        "title": "First Circle: The Shield-Trained Hesitation",
        "prose": (
            "Jamis comes in low and fast, bare feet whispering over limestone dust. You slip his first "
            "slash cleanly and drive your crysknife toward his exposed flank—yet at the last fraction "
            "of a breath, twelve years of Gurney Halleck's shield-room conditioning yank your arm "
            "slower as if pushing through a Holtzman barrier. Jamis grins through bared teeth and "
            "rakes a shallow burning line across your left bicep. Warm blood scents the dry air while "
            "the circle of Fremen fighters murmurs in fierce excitement."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Give ground in a wide lateral arc to bleed away Jamis's momentum and unlearn shield-timing.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your circling footwork forces Jamis to pivot across loose grit, stretching his breath while your wrist finally snaps at unshielded velocity. Stilgar leans forward as the contest suddenly evens.",
                        "next": "b1_a04_e17",
                    },
                    {
                        "text": "Retreating along the outer stones brings mocking whistles from Jamis's kinsmen, who cry that the off-worlder dances like a frightened jerboa while bleeding out precious water.",
                        "next": "b1_a04_e18",
                    },
                    {
                        "text": "Chani sees your eyes stop hunting an invisible shield sheen and lock straight onto Jamis's naked throat; she exhales sharply, realizing the boy is adapting faster than anyone expected.",
                        "next": "b1_a04_e19",
                    },
                ],
            },
            {
                "text": "Crowd inside Jamis's reach immediately to smother his slash with close-quarters grappling.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You jam your forearm against his wrist bone before he can turn the edge, flinging him backward onto one knee in a burst of flying dust that silences the jeering circle.",
                        "next": "b1_a04_e18",
                    },
                    {
                        "text": "Jamis's desert-hardened shoulders absorb the shock and drive an elbow into your solar plexus. You gasp against the grit, learning firsthand how much leverage lurks inside lean Fremen sinew.",
                        "next": "b1_a04_e19",
                    },
                    {
                        "text": "Jessica whispers fiercely to herself as you clinch: you had two clean openings to sever his hamstring and refused both, still clinging to Caladan's gentlemanly horror of maiming.",
                        "next": "b1_a04_e17",
                    },
                ],
            },
            {
                "text": "Hold the center glowglobe light behind your shoulder so glare blinds Jamis's next charge.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Amber light washes straight across Jamis's cobalt pupils as he lunges, spoiling his depth judgment by two fatal centimeters while your counter-cut slices clean through his belt sash.",
                        "next": "b1_a04_e19",
                    },
                    {
                        "text": "Jamis drops beneath the lantern beam into a viper crouch, refusing the bait and forcing you to watch his knees in shadow while your cut bicep stiffens with clotted dust.",
                        "next": "b1_a04_e17",
                    },
                    {
                        "text": "Stilgar mutters under his beard that you fight with cold tactical geometry rather than blood-rage—an eerie poise that reminds him more of an old commander than an untried youth.",
                        "next": "b1_a04_e18",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Override the shield-defense reflex mid-lunge with a blinding prana-bindu hip snap and slash.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your body seems to vanish from Jamis's centerline and reappear behind his elbow faster than sight can follow. A gasp rips around the cavern as your white point pricks his shoulder.",
                        "next": "b1_a04_e17",
                    },
                    {
                        "text": "The blistering acceleration opens a sudden seam, yet your own heel skids on loose rock and turns a killing thrust into a grazing rip that leaves Jamis roaring like a cornered lion.",
                        "next": "b1_a04_e19",
                    },
                    {
                        "text": "Even Stilgar takes half a step back as your blur settles back into stillness: the scouts who laughed moments ago now stare at you with the cold awe reserved for desert djinn.",
                        "next": "b1_a04_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e10",
        "title": "The Switch-Hand Feint",
        "prose": (
            '"The deadliest blow is never the one a fighter boasts of, but the habit he saves for desperation." '
            "--From A Child's History of Muad'Dib by the Princess Irulan.\n\n"
            "Sweat beads along Jamis's collarbone as his breathing deepens into a dry rasp. Suddenly "
            "he lunges high with his right hand, only to flip the glowing crysknife mid-air into his "
            "left palm for an upward belly-rip—the exact secret gambit Chani whispered beneath the "
            "condenser arch. Under the swaying yellow glowglobes, steel and bone converge across the "
            "space of a single heartbeat."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Pivot straight into Jamis's left side where Chani warned the flipped tooth must rise.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Trusting Chani's word saves your ribs by a hair's breadth. Your forearm slams down over Jamis's left wrist before his fingers finish closing, sending sparks of bone-grit across the floor.",
                        "next": "b1_a04_e18",
                    },
                    {
                        "text": "Jamis feels you anticipating his switch-hand and aborts halfway, whipping a bruising backhand across your cheek that sends salt and dust blooming inside your mouth.",
                        "next": "b1_a04_e19",
                    },
                    {
                        "text": "Jamis snarls toward the crowd as he stumbles back, realizing instantly that someone inside his own sietch betrayed his oldest fighting trick to the off-world interloper.",
                        "next": "b1_a04_e20",
                    },
                ],
            },
            {
                "text": "Beat the falling crysknife sideways in mid-air before Jamis's left fingers can catch the hilt.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "White tooth clashes against white tooth with a crisp dry crack, spinning Jamis's blade wide enough to spoil his lunge and force him scrambling backward across the dust.",
                        "next": "b1_a04_e19",
                    },
                    {
                        "text": "Your parry clips only the flat of the spinning hilt, letting Jamis snatch the blade off-balance and score a crimson stripe across your collarbone as you whirl clear.",
                        "next": "b1_a04_e20",
                    },
                    {
                        "text": "Stilgar frowns sharply at the ring of colliding worm-teeth: an unfixed crysknife can fracture under violent impact, and half the troop gasps at your reckless disregard for sacred bone.",
                        "next": "b1_a04_e18",
                    },
                ],
            },
            {
                "text": "Drop flat beneath the upward arc and sweep Jamis's trailing ankle out from under him.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "The blade whistles empty air above your shoulder while your heel hooks his calf cleanly. Jamis crashes hard onto his hip, skidding two paces across the worn cavern limestone.",
                        "next": "b1_a04_e20",
                    },
                    {
                        "text": "Jamis rolls effortlessly over his shoulder in desert combat cadence, coming up spitting dust and already cutting back at your ribs before you can regain full height.",
                        "next": "b1_a04_e18",
                    },
                    {
                        "text": "Jessica recognizes the sweeping low takedown she taught you on Caladan's parquet floor, now repurposed inside an Arrakis cave where survival wears the mask of brutality.",
                        "next": "b1_a04_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Read the forearm tendon-twitch early and intercept Jamis's transfer at dead-point velocity.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Before Jamis's right thumb even opens, your left palm pins his elbow while your right point hovers at his sternum. Every muscle in the cave freezes in hushed astonishment.",
                        "next": "b1_a04_e18",
                    },
                    {
                        "text": "You read the shift perfectly, yet Jamis drives his forehead viciously toward your bridge of nose to break the lock, tearing loose with a wild roar and renewed fury.",
                        "next": "b1_a04_e20",
                    },
                    {
                        "text": "Chani grips her knees in silent wonder: she gave you the warning, yet your body moved a full breath ahead of human reaction—something far deeper than mere training.",
                        "next": "b1_a04_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e11",
        "title": "The Question of Mercy in the Ring",
        "prose": (
            "Jamis stumbles against the base of a basalt pillar, panting heavily as dust clings to his "
            "sweat-streaked chest. You hold the clear superior angle, your crysknife balanced cleanly "
            "above his guard, and the Caladan training of a duke's son rises involuntarily to your lips. "
            "You ask him whether he yields. Instant outrage ripples across the cavern walls as Stilgar "
            "bellows that there is no yielding in Tahaddi al-Burhan—and Jamis's eyes flare with "
            "humiliated hatred."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Step back half a pace and tell Stilgar plainly that you did not come to desert law to butcher kin.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your refusal to gloat restores brief gravity to the chamber. Stilgar explains softly that mercy here is cruelty disguised—either Jamis lives shamed forever or one of you finishes the rite.",
                        "next": "b1_a04_e19",
                    },
                    {
                        "text": "Jamis leaps off the rock pillar while your eyes flick toward Stilgar, screaming that off-world princes toy with Fremen men like Harkonnen arena masters before the kill.",
                        "next": "b1_a04_e20",
                    },
                    {
                        "text": "Jessica shuts her eyes in sharp agony: the crowd misinterprets your civilized mercy as sadistic cat-and-mouse play, turning the cavern's sympathy brutally back toward Jamis.",
                        "next": "b1_a04_e21",
                    },
                ],
            },
            {
                "text": "Press the advantage immediately before Jamis catches his wind, honoring the duel's lethal honesty.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You swallow your hesitation and advance with solemn intensity. Stilgar nods grimly—to end a fallen warrior cleanly without mockery is the truest mercy desert law permits.",
                        "next": "b1_a04_e20",
                    },
                    {
                        "text": "Jamis meets your sudden rush with frantic ferocity, batting your blade aside and driving you toward the heat-coil bench where loose copper cups scatter loudly across the floor.",
                        "next": "b1_a04_e21",
                    },
                    {
                        "text": "A cold voice inside your mind murmurs that once you choose efficiency over compassion, the first brick of the Mahdi's merciless empire locks quietly into place.",
                        "next": "b1_a04_e19",
                    },
                ],
            },
            {
                "text": "Lower your point an inch to show Jamis an unblocked path to disengage if he throws down his tooth.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Jamis stares at the lowered tip with bewildered rage, recognizing for one clear instant that you truly never hated him—even as tribal honor forbids him from accepting life.",
                        "next": "b1_a04_e21",
                    },
                    {
                        "text": "Stilgar bellows at you to raise your guard before you throw away your mother's life along with your own. Jamis lunges straight across the opening you offered.",
                        "next": "b1_a04_e19",
                    },
                    {
                        "text": "Chani watches your lowered arm with aching tenderness; she sees the gentle Caladan boy fighting to survive inside a desert crucible that refuses to let gentleness live.",
                        "next": "b1_a04_e20",
                    },
                ],
            },
            {
                "text": "[VOICE] Drive a flat, sorrowful command into Jamis's chest to shatter his frantic rhythm before his final charge.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your low tone hits his diaphragm like cold stone, stealing half a breath from his scream and slowing his wild thrust into a clean, readable line you control completely.",
                        "next": "b1_a04_e19",
                    },
                    {
                        "text": "Two elders howl foul play as Jamis falters under the uncanny compulsion, crying out that no blade-duel permits a witch's tongue to bind a warrior's lungs.",
                        "next": "b1_a04_e21",
                    },
                    {
                        "text": "Jessica flinches at the subtle edge of power you chose: using the Voice inside a sacred knife ring wins you survival today while poisoning the purity of your victory tomorrow.",
                        "next": "b1_a04_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e12",
        "title": "The Fatal Thrust at the Stone Floor",
        "prose": (
            "Jamis gathers everything left in his desert-lean body for one desperate, howling charge "
            "from the shadows. You pivot on your heel, parry his downward stroke across the grain, "
            "and slide Chani's milky crysknife cleanly upward beneath his sternum. Time turns thick "
            "as spilled oil. Jamis's eyes widen against your shoulder in sudden, childlike surprise; "
            "his knees fold onto the dust, and the heavy hush of the Cave of Ridges closes around "
            "the first human being you have ever slain."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Ease Jamis down onto the limestone gently and close his staring cobalt eyes with steady fingers.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You hold his weight until the last breath leaves his throat and lay his crysknife neatly beside his palm. Several grim warriors bow their heads, honoring quiet decency toward a fallen brother.",
                        "next": "b1_a04_e20",
                    },
                    {
                        "text": "A kinsman of Jamis lunges forward to pull you off the body, snarling that a killer has no right to touch the dead before the water-masters claim him for the tribe.",
                        "next": "b1_a04_e21",
                    },
                    {
                        "text": "Jessica watches blood stain your knuckles and whispers inwardly that you must never grow numb to this weight—for the day killing feels clean is the day humanity dies.",
                        "next": "b1_a04_e22",
                    },
                ],
            },
            {
                "text": "Rise smoothly, clean the milky blade on Jamis's sleeve, and ask Stilgar if any other challenges stand.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cold steel steadiness quells every mutter in the cavern. Stilgar steps into the ring and proclaims the amtal complete—your water and your mother's water now belong to the troop.",
                        "next": "b1_a04_e21",
                    },
                    {
                        "text": "Your harsh challenge draws an icy silence from the women at the rear wall; Stilgar quietly warns you not to mistake a dead comrade's ring for an open war-pit.",
                        "next": "b1_a04_e22",
                    },
                    {
                        "text": "Chani stares at your rigid mask and sees the violent tremor hidden in your left hand behind your hip: you are already forging the hard armor that will hide your grief.",
                        "next": "b1_a04_e20",
                    },
                ],
            },
            {
                "text": "Turn away from the staring circle toward Jessica and confess softly how dreadful the ease felt.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica catches your trembling wrist out of sight of the scouts and answers with fierce honesty: never confuse the pride of a weapon with the duty of a living man.",
                        "next": "b1_a04_e22",
                    },
                    {
                        "text": "Stilgar frowns as you seek your mother's reassurance over a fresh corpse, wondering whether the desert will still break a boy who shudders after winning his own survival.",
                        "next": "b1_a04_e20",
                    },
                    {
                        "text": "As you speak, your mind brushes an uninvited prescient echo—a million men dying beneath your name while you feel nothing at all—and nausea turns your throat cold.",
                        "next": "b1_a04_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e13",
        "title": "The Deathstill and the Water-Measure",
        "prose": (
            "Before the cavern air cools, water-masters wrap Jamis's cooling body inside a sealed "
            "condensation bag so the desert claims nothing from the tribe. Hours later, behind a "
            "hum of glass coils and rubber tubing, Stilgar counts out the solemn yield: thirty-three "
            "liters and seven-and-three-thirty-seconds drams of clear life reclaimed from a fallen "
            "fighter. He extends a heavy loop of stamped brass water rings toward you—Jamis's wealth, "
            "now yours by iron Fremen law."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Accept the brass water rings with bowed head and dedicate half back to the communal cistern.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar weighs the rings in your open palm with deep approval. Giving half to the tribe's deep reservoir while honoring the law proves you grasp both Fremen necessity and humility.",
                        "next": "b1_a04_e21",
                    },
                    {
                        "text": "The water-master clicks his tongue skeptically, murmuring that off-world generosity comes easy to someone who never watched a child wither during a dry-season shortage.",
                        "next": "b1_a04_e22",
                    },
                    {
                        "text": "Chani notices you kept the smallest dram-ring clamped tight inside your fist, understanding you mean to carry Jamis's measure as a permanent reminder rather than mere currency.",
                        "next": "b1_a04_e23",
                    },
                ],
            },
            {
                "text": "Refuse to wear Jamis's water rings and bid Stilgar hold the entire count for Jamis's children.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet insistence stuns the deathstill chamber into soft murmurs. Stilgar eventually agrees to log the trust under your seal, earning genuine respect from the troop's mothers.",
                        "next": "b1_a04_e22",
                    },
                    {
                        "text": "Stilgar presses the brass loop firmly back against your knuckles, warning sharply that rejecting a man's legal water insults his shade as though his moisture were tainted poison.",
                        "next": "b1_a04_e23",
                    },
                    {
                        "text": "Jessica observes how swiftly your refusal spreads through the cave tunnels: even when you reject Fremen reward, the tribe translates your conscience into saintly legend.",
                        "next": "b1_a04_e21",
                    },
                ],
            },
            {
                "text": "Study the deathstill's condenser coils intently and ask how water accounting binds the sietches together.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar explains how every stamped ring tracks not merely survival, but Liet-Kynes's secret planetary dream of terraced lakes. Your Mentat mind maps an entire hidden economy in seconds.",
                        "next": "b1_a04_e23",
                    },
                    {
                        "text": "The water-master blocks your view of the ledger tallies, snapping that tribal water reserves remain secrets guarded by blood oath against every off-world spy.",
                        "next": "b1_a04_e21",
                    },
                    {
                        "text": "Chani catches the flicker of calculation behind your grief and feels a sudden chill: she wonders whether you mourn Jamis as a man or count his liters as future strategy.",
                        "next": "b1_a04_e22",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Recite the water-master's tally blessing cleanly and knot the brass cord into your stillsuit belt.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every archaic desert cadence rings true against the damp rock vaults. The water-masters touch forehead and lips in solemn salute, accepting you as one who truly understands Arrakis.",
                        "next": "b1_a04_e21",
                    },
                    {
                        "text": "Your flawless water-knot draws uneasy stares from Jamis's close cousins, who whisper that no boy straight off a water-rich world should tie a death-tally with such eerie ease.",
                        "next": "b1_a04_e23",
                    },
                    {
                        "text": "Stilgar smiles behind his beard while locking the tally ledger: at last, he believes, Arrakis has forged a voice who speaks desert truth without off-world flinching.",
                        "next": "b1_a04_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e14",
        "title": "Giving Moisture to the Dead",
        "prose": (
            '"He gives moisture to the dead—what richer blessing could fall upon dry stone?" '
            "--From Songs of Muad'Dib, collected by the Bene Gesserit Archive.\n\n"
            "The troop gathers in a tight hush around Jamis's folded robes and belongings. One by one, "
            "warriors step forward to speak a spare sentence beginning with 'I was a friend of Jamis.' "
            "When Stilgar calls your name to speak as the slayer, the dry tightness in your chest "
            "breaks completely. Unbidden salt tears spill down your dust-smudged cheeks—an unthinkable, "
            "sacred expenditure of body moisture before a hundred staring Fremen eyes."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Let the tears fall unhidden and speak softly that Jamis taught you what desert blood truly costs.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "An awestruck sigh sweeps the entire cavern—he gives moisture to the dead! Stilgar bows low, and even Jamis's bitterest cousins weep softly behind their cupped hands.",
                        "next": "b1_a04_e22",
                    },
                    {
                        "text": "A lone hardened elder mutters that weeping comes cheap to a boy raised beside Caladan oceans, yet the hushed reverence of the rest of the troop quickly drowns his skepticism.",
                        "next": "b1_a04_e23",
                    },
                    {
                        "text": "Jessica watches the ecstatic murmurs ignite across the cave and shivers: your most honest, uncalculated grief just bound these people to you tighter than any Missionaria lie ever could.",
                        "next": "b1_a04_e24",
                    },
                ],
            },
            {
                "text": "Wipe your cheeks quickly with prana-bindu control and honor Jamis as a fierce protector of the sietch.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mastering your salt tears without pretending indifference earns solemn nods from the veteran fighters. Stilgar clasps your forearm briefly, recognizing a warrior's sober respect for his foe.",
                        "next": "b1_a04_e23",
                    },
                    {
                        "text": "Checking your grief so abruptly strikes two elders as stiff off-world pride. Chani steps slightly closer to soften the chill before harsh whispers can gather.",
                        "next": "b1_a04_e24",
                    },
                    {
                        "text": "Chani catches the single unfallen tear glistening at your lash and realizes you hid your sorrow precisely so you would not turn Jamis's funeral into a messiah spectacle.",
                        "next": "b1_a04_e22",
                    },
                ],
            },
            {
                "text": "Lay your hand over Jamis's folded robe and swear aloud that his sons will never hunger under your watch.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A warm rustle of relief moves through the women's side of the cavern. Your concrete oath transforms a bloody triumph into a living covenant the entire tribe can witness.",
                        "next": "b1_a04_e24",
                    },
                    {
                        "text": "Jamis's widow Harah lifts her chin sharply from the gloom, reminding you coldly that desert law already sets her term—she asks no patronizing charity from her husband's killer.",
                        "next": "b1_a04_e22",
                    },
                    {
                        "text": "Stilgar weighs your vow with sudden gravity: by binding yourself to a dead Fremen's household, you have planted deeper roots in Sietch Tabr than any imperial proclamation.",
                        "next": "b1_a04_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e15",
        "title": "Harah and the Two Sons of Jamis",
        "prose": (
            "As the funeral incense fades, a tall, wind-burnished woman steps forward with two solemn "
            "boys clinging to the folds of her aba robe. This is Harah, wife of Jamis, with his sons "
            "Kaleff and Orlop. Under the unforgiving law of the sietch, a slayer inherits responsibility "
            "for the fallen man's household for one full year—whether as wife or servant. Harah meets "
            "your gaze without a shred of meekness, while Chani watches closely from the archway to see "
            "what kind of lord you truly are."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Accept Harah strictly as an honored servant of your household and swear to teach Kaleff and Orlop.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Harah exhales a sharp breath of proud relief, agreeing to keep your quarters and counsel you on sietch custom without surrendering her heart. Chani's shoulders visibly loosen by the arch.",
                        "next": "b1_a04_e23",
                    },
                    {
                        "text": "Harah bristles briefly at the word servant, questioning whether you consider a desert woman beneath a duke's bed, until Jessica smoothly clarifies your respectful intent.",
                        "next": "b1_a04_e24",
                    },
                    {
                        "text": "Orlop tugs his mother's sleeve and whispers a question about your crysknife; Chani smiles faintly, watching you win a dead man's sons more gently than any Fremen custom predicted.",
                        "next": "b1_a04_e17",
                    },
                ],
            },
            {
                "text": "Ask Harah openly what arrangement best preserves her own dignity and her sons' standing in Tabr.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Astonished to be consulted before a council of men, Harah chooses honored service alongside Lady Jessica and quietly promises to guard your back against whispered sietch gossip.",
                        "next": "b1_a04_e24",
                    },
                    {
                        "text": "Two old Naib retainers grumble that letting a conquered household dictate terms undermines a victor's standing; Stilgar silences them, though he eyes your softness thoughtfully.",
                        "next": "b1_a04_e17",
                    },
                    {
                        "text": "Jessica catches Chani's startled look of admiration: by refusing to treat Harah as spoils of combat, you quietly dismantled a wall Chani expected every noble off-worlder to build.",
                        "next": "b1_a04_e23",
                    },
                ],
            },
            {
                "text": "Place Harah and the two boys immediately under Jessica's protection as part of a combined household.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Jessica accepts the stewardship with seamless grace, turning a raw wound into an immediate domestic alliance that weaves your mother deep into the women's network of the troop.",
                        "next": "b1_a04_e17",
                    },
                    {
                        "text": "Harah frowns sharply, suspecting you are handing her over to a Weirding witch to avoid facing the consequences of your own blade. Her loyalty stays brittle and watchful.",
                        "next": "b1_a04_e23",
                    },
                    {
                        "text": "Chani notes how instinctively Jessica takes charge of the household bonds, quietly wondering whether Paul Atreides commands his own destiny or merely walks behind his mother's loom.",
                        "next": "b1_a04_e24",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch gentle, unhurried steadiness into your oath so Harah's grief yields to fierce trust.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Your cadence wraps around Harah's braced anger like warm desert wind at dusk. Her rigid posture softens; she touches her sons' crowns and vows loyal service for the year ahead.",
                        "next": "b1_a04_e23",
                    },
                    {
                        "text": "Harah complies cleanly, yet blinks half a beat later with an uneasy furrow between her brows—unable to name why her own anger suddenly fell silent before a teenager.",
                        "next": "b1_a04_e17",
                    },
                    {
                        "text": "Jessica whispers a quiet warning as Harah withdraws: even compassionate Voice leaves faint psychic bruises, and you must never dull the people you want to stand beside you freely.",
                        "next": "b1_a04_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e16",
        "title": "The Baliset and the Coffee Service of Jamis",
        "prose": (
            "On a woven rug near the cooling lamps lie the entire worldly possessions of a Fremen "
            "warrior: a tarnished bronze coffee service, two spare literjons, a stitched maker-hook "
            "satchel, and a scarred nine-string baliset wrapped in sand-trout leather. By custom, the "
            "friends of Jamis distribute these modest treasures among the troop so his hands remain "
            "present in daily life. Stilgar nudges the baliset toward your knees, noting how Jamis "
            "used to sing old desert songs before raids."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Accept only the worn coffee service for your hearth and return the baliset to Jamis's closest comrade.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The comrade clasps the instrument against his chest with shining eyes, thanking you in clipped desert dialect. Keeping only the coffee pot binds hospitality without stealing a friend's song.",
                        "next": "b1_a04_e24",
                    },
                    {
                        "text": "Stilgar frowns slightly, warning you not to refuse gifts offered in formal witness; a Naib's troop remembers slights as sharply as kindnesses when testing a newcomer.",
                        "next": "b1_a04_e17",
                    },
                    {
                        "text": "Jessica watches you pass the nine-stringed wood away and realizes it reminded you too sharply of Gurney Halleck—a grief you are not yet ready to pluck aloud.",
                        "next": "b1_a04_e18",
                    },
                ],
            },
            {
                "text": "Take up the baliset gently, tune one slack wire by ear, and play a quiet Caladan lament.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gurney's half-remembered chords drift softly through the damp vault, bridging lost Caladan rain and dry Arrakis stone. Even the harshest raiders fall utterly silent until the last overtone fades.",
                        "next": "b1_a04_e17",
                    },
                    {
                        "text": "An off-world melody sounds alien against the cave's spare echoes; one elder gently lays a hand across the vibrating strings, reminding you that Jamis's music belonged to the deep bled.",
                        "next": "b1_a04_e18",
                    },
                    {
                        "text": "Chani sits cross-legged beside the lamp watching your calloused fingers coax sorrow from a dead rival's strings, recognizing a strange poetic loneliness matching her own.",
                        "next": "b1_a04_e24",
                    },
                ],
            },
            {
                "text": "Ask Stilgar to explain the maker-hook satchel and let the elders decide every keepsake's rightful heir.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar opens the leather pouch to show curved plasteel hooks polished bright by sandworm scale, promising that once you reach Sietch Tabr you will learn what courage rides the Maker.",
                        "next": "b1_a04_e18",
                    },
                    {
                        "text": "A young sandrider snatches the hooks back sharply, muttering that a boy who only just survived a knife circle should not handle a rider's sacred gear prematurely.",
                        "next": "b1_a04_e24",
                    },
                    {
                        "text": "Deferring the distribution to the elders reveals every hidden faction inside Stilgar's troop; Jessica silently catalogs who honors Jamis's friends and who already aligns with you.",
                        "next": "b1_a04_e17",
                    },
                ],
            },
            {
                "text": "[MENTAT] Trace every gift's recipient to map the unseen kinship alliances and fault-lines inside Stilgar's troop.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Within minutes your Mentat calculus charts three blood-clans, two rival water-masters, and the exact elders Stilgar relies on to hold Tabr united. You step into the march forearmed.",
                        "next": "b1_a04_e24",
                    },
                    {
                        "text": "Your eyes flick too clinically from face to face across the mourning rug; Stilgar catches the calculating stillness and murmurs dryly that a guest should grieve first and count later.",
                        "next": "b1_a04_e18",
                    },
                    {
                        "text": "Seeing every Fremen friendship reduced to political geometry leaves a bitter taste behind your teeth—proof that Hawat's lessons can turn even a funeral into a chessboard.",
                        "next": "b1_a04_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e17",
        "title": "Sealing the Cave Before Dawn",
        "prose": (
            "Long before the white Arrakis sun bleeds over the eastern cliffs, Stilgar rouses the "
            "Cave of Ridges with clipped hand-signals. Deathstill tubes coil neatly into canvas packs; "
            "condenser traps click shut; woven spice-baskets rise onto lean shoulders. Outside the "
            "outer rock baffle, dry night wind whistles down the escarpment where Harkonnen scout "
            "ornithopters will sweep at first light. Stilgar taps your chest once—a warrior's silent "
            "order to leave not a scuff, thread, or wasted breath behind."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Shoulder a full water-pack alongside the rear guards and help sweep the limestone threshold clean.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sweeping sand smoothly across the stone apron earns quiet grunts from the hardened pack-bearers. Stilgar watches you carry equal weight without complaint and silently revises your place in the march order.",
                        "next": "b1_a05_e01",
                    },
                    {
                        "text": "The heavy literjon sling bites deep into your cut bicep from the knife ring, forcing a sharp wince that catches an elder's eye before you steady your stride again.",
                        "next": "b1_a05_e02",
                    },
                    {
                        "text": "While brushing the cave lip, your fingers strike a dropped Harkonnen beacon shard no scout spotted—proof someone on the escarpment has been hunting Stilgar's troop far closer than suspected.",
                        "next": "b1_a09_e01",
                    },
                ],
            },
            {
                "text": "Walk beside Jessica at the column's center to monitor her stamina and protect your unborn sister.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet vigilance lets Jessica preserve prana-bindu reserves for the long ridge crossing. She presses your forearm briefly in the predawn dark, grateful that desert law has not hardened you toward kin.",
                        "next": "b1_a05_e02",
                    },
                    {
                        "text": "Two forward scouts trade wry glances at a newly blooded warrior hovering near his mother's skirts, reminding you how relentlessly Fremen troops measure every gesture on the trail.",
                        "next": "b1_a09_e01",
                    },
                    {
                        "text": "Jessica whispers a half-heard Missionaria verse about the Sayyadina's arrival at Tabr, revealing she is already preparing the religious levers waiting inside Stilgar's home sietch.",
                        "next": "b1_a05_e01",
                    },
                ],
            },
            {
                "text": "Examine the troop's wind-screen discipline and question Stilgar on the southern escape trails.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar points across the star-lit ridge toward hidden cisterns and salt-pan crossings, warming to a student who treats the desert terrain as a living map rather than empty wasteland.",
                        "next": "b1_a09_e01",
                    },
                    {
                        "text": "He cuts your questions short with a flat palm across his mask, reminding you that too much talk drains throat moisture before the real climb across the open bled even begins.",
                        "next": "b1_a05_e01",
                    },
                    {
                        "text": "Stilgar deliberately skips over two southern canyon names you remember from Kynes's satellite charts; even after accepting your blade, the Naib keeps the deepest sietch secrets locked away.",
                        "next": "b1_a05_e02",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Rake cross-wind ripples across the cave apron so aerial scouts read only natural dune drift.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You read the predawn breeze off the basalt horn and fan sand in jagged natural crescents that erase forty boot tracks completely. Stilgar halts in hushed disbelief, then touches his brow.",
                        "next": "b1_a05_e01",
                    },
                    {
                        "text": "The camouflage works flawlessly, yet spending two extra minutes outside the seal forces you to sprint hard to catch the rear file as the horizon turns pale bruised silver.",
                        "next": "b1_a05_e02",
                    },
                    {
                        "text": "Chani watches your hand mimic the exact wind-brush pattern Liet-Kynes taught her as a child, wondering with sudden awe how an off-world duke already speaks the language of sand.",
                        "next": "b1_a09_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e18",
        "title": "Walk Without Rhythm on the Open Erg",
        "prose": (
            '"To walk in rhythm on open sand is to ring a dinner bell for Shai-Hulud." '
            "--From the Desert Botanical Testing Notes of Liet-Kynes.\n\n"
            "Dawn cracks open across an ocean of wind-sculpted dunes stretching between the ridges "
            "and Sietch Tabr's distant massif. Chani drops back beside your shoulder where bare "
            "rock dissolves into singing ochre powder. She demonstrates the Fremen sandwalk—step, "
            "drag, pause, stutter-step—breaking every human cadence into the random shift of desert "
            "gravel. Beneath your boots, a vast subterranean tremor hints that something immense listens."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Shadow Chani's exact broken stride across the slipface, letting her quiet hand signals correct your knees.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Slide, hesitate, drag, step—soon your boots whisper like blowing chaff. Chani glances back over her face-flap with bright blue amusement, murmuring that you learn faster than half the sietch youths.",
                        "next": "b1_a05_e02",
                    },
                    {
                        "text": "Halfway across a steep hollow your left ankle locks into regular marching cadence; Chani snatches your elbow sharply, dragging you still until the distant vibration fades beneath the crust.",
                        "next": "b1_a05_e03",
                    },
                    {
                        "text": "Following her silhouette against the brass sky feels uncannily like walking inside an old Caladan dream, stirring a tender longing that competes sharply with your ducal war-plans.",
                        "next": "b1_a09_e02",
                    },
                ],
            },
            {
                "text": "Count mathematical prime intervals mentally to keep your footsteps strictly non-periodic over the drum-sand.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Prime-number pauses turn your passage into pure white noise across the silica grains. Stilgar peers down from the next crest, puzzled by the stiff brilliance of your improvised desert stride.",
                        "next": "b1_a05_e03",
                    },
                    {
                        "text": "Overthinking every toe-fall drains your breathing rhythm in the rising heat; Chani gently taps your chest and tells you to trust the dune's slope instead of wrestling numbers.",
                        "next": "b1_a09_e02",
                    },
                    {
                        "text": "Mentat calculation keeps the worm asleep, yet Chani senses how differently your mind inhabits Arrakis—measuring a sacred beast as an acoustic system rather than a living god.",
                        "next": "b1_a05_e02",
                    },
                ],
            },
            {
                "text": "Pause near an exposed sandstone spur to study how wind-ripples betray hollow drum-sand pockets ahead.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Spotting the pale crust over a resonant hollow spares the rear pack-bearers from booming steps that would summon a maker within minutes. Chani nods with sudden respect for your sharp eyes.",
                        "next": "b1_a09_e02",
                    },
                    {
                        "text": "Halting the rear line draws an impatient whistle from Stilgar's point-man, who gestures harshly that hesitation under a climbing sun steals shade-hours from the entire column.",
                        "next": "b1_a05_e02",
                    },
                    {
                        "text": "Looking across the shimmering basin, you glimpse a ghost-image of yourself years ahead riding a mile-long grandfather worm straight through imperial shields—and shiver inside the heat.",
                        "next": "b1_a05_e03",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Listen through your stillsuit boots to the deep-sand tremor and weave a natural ghost-walk across the erg.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your soles feel the buried quartz shift as effortlessly as wind over grass. You glide across the open stretch so seamlessly that even Stilgar turns back to marvel at your trail.",
                        "next": "b1_a05_e02",
                    },
                    {
                        "text": "Matching the deep vibration pulls your balance slightly off Chani's flanking track, kicking up a small spill of scree that earns a brief stern frown from the troop's tail-guard.",
                        "next": "b1_a09_e02",
                    },
                    {
                        "text": "Chani whispers softly to Stilgar at the next rock shadow: no outsider learns the desert's heartbeat in a single dawn unless Arrakis itself has decided to claim him.",
                        "next": "b1_a05_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e19",
        "title": "Harkonnen Thopter Shadow Across the Basin",
        "prose": (
            "A thin metallic whine slices down out of the bleached sky. Two dark Harkonnen spotter "
            "ornithopters bank hard over the bleeding ridge, articulated wings flashing like predatory "
            "wasps as thermal scanners rake the basin floor. Stilgar flashes a razor-sharp flatten sign. "
            "In three seconds the entire troop vanishes beneath sand-hued stilltents and drifted dust. "
            "Beside you under a taut canvas fold, Jessica controls her pulse while the scanner sweep "
            "passes twenty meters overhead."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Bury your breathing tube in cool sand and stay utterly motionless until the engine whine dies east.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Dust settles over your hooded robes like natural wind-drift. The thopters bank twice over the empty basin and peel northward, leaving Stilgar grinning fiercely through the clearing grit.",
                        "next": "b1_a05_e03",
                    },
                    {
                        "text": "Hot silica filters past your nose-seal and sparks a violent sneeze you barely swallow into your collar. Nearby scouts glare daggers through the dim fabric until the engines fade.",
                        "next": "b1_a05_e04",
                    },
                    {
                        "text": "Listening to the Harkonnen wing-beats pass unchallenged wakes a venomous hunger for vengeance inside your ribs—proof that your father's murder still governs your pulse beneath Fremen discipline.",
                        "next": "b1_a09_e03",
                    },
                ],
            },
            {
                "text": "Signal Stilgar quietly that the lead thopter's flight pattern betrays a hidden spice-patrol relay nearby.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Tracing the wing-tilt and fuel trim lets you pinpoint Rabban's forward listening post on the eastern rim. Once clear, Stilgar marks the ridge for a future Fedaykin raid.",
                        "next": "b1_a09_e03",
                    },
                    {
                        "text": "Stilgar clamps a rough gloved hand over your wrist to stop your hand-talk while the sensor pod is still swinging overhead—intelligence means nothing if movement gets the troop burned.",
                        "next": "b1_a05_e03",
                    },
                    {
                        "text": "Your eager shift from hiding to counter-attacking unsettles Chani; she sees how quickly an Atreides duke turns every desert survival lesson into ammunition for total war.",
                        "next": "b1_a05_e04",
                    },
                ],
            },
            {
                "text": "Slip an extra fold of reflective sand-cloth over Harah's younger son to mask his rising fever heat.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Shielding the boy's flushed cheek hides the faint infrared bloom before the low sweep crosses your hollow. Harah clutches your fingers silently in the suffocating dark, her last resentment gone.",
                        "next": "b1_a05_e04",
                    },
                    {
                        "text": "Reaching across the sand-drift kicks a brief puff of ochre dust off your sleeve; the wingman banks back for one agonizing pass before deciding it was only a wind devil.",
                        "next": "b1_a09_e03",
                    },
                    {
                        "text": "Jessica watches you risk exposure for Jamis's frightened child and feels a fierce rush of pride—whatever Arrakis makes of you, Duke Leto's mercy still beats inside your chest.",
                        "next": "b1_a05_e03",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Drop heart rate and skin heat into prana-bindu stasis while steadying Jessica's breathing beside you.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Your pulse slows to twelve icy beats a minute as surface capillaries retract, turning both of you invisible to thermal sweeps. When the thopters depart, Stilgar shakes his head in quiet awe.",
                        "next": "b1_a05_e03",
                    },
                    {
                        "text": "Emerging from deep metabolic stasis leaves your legs momentarily numb as the troop springs upright, forcing Chani to steady your shoulder during the hurried scramble toward rock cover.",
                        "next": "b1_a05_e04",
                    },
                    {
                        "text": "Even Jessica looks briefly startled when your hand releases hers: your body cooled faster than an adept trained thirty years on Wallach IX, hinting at terrifying physiological mastery.",
                        "next": "b1_a09_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e20",
        "title": "The Spice Blow and the Prescient Tremor",
        "prose": (
            "Three kilometers beyond the salt pan, the desert floor heaves like a waking leviathan. "
            "A geyser of violet-brown melange erupts into the shimmering air, carrying a staggering "
            "wave of raw cinnamon straight across the marching column. The unfiltered spice floods "
            "your mask filter and rips open time itself: suddenly you stand amidst burning cities, "
            "green Atreides banners drenched in blood, and billions screaming Muad'Dib across a hundred "
            "star systems. Chani catches your arm before your knees hit the gravel."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Grip Chani's warm wrist and anchor yourself in the immediate smell of leather, sweat, and living rock.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Her rough palm grounds you back into the narrow present until the screaming galaxies dissolve into desert wind. Chani pulls your cloak tight without demanding explanations, guarding your secret from the troop.",
                        "next": "b1_a05_e04",
                    },
                    {
                        "text": "Clinging to her forearm makes two scouts pause and whisper that the off-worlder cannot handle raw melange wind; Stilgar snaps them forward, though he watches your pallor closely.",
                        "next": "b1_a05_e05",
                    },
                    {
                        "text": "Turning away from the vision spares your sanity for an hour, yet you sense a dark tide still rising silently behind the unseen horizon—waiting for the moment you blink.",
                        "next": "b1_a09_e04",
                    },
                ],
            },
            {
                "text": "Lean into the scorching cinnamon gale to trace which road ahead avoids the bloody Jihad.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Through blinding tears of spice-light you glimpse a razor-thin ridge between fanatic slaughter and House extinction—costly, lonely, yet real. You memorize its first turn before the plume drifts.",
                        "next": "b1_a05_e05",
                    },
                    {
                        "text": "Every branch you snatch splits into ten worse fires, hammering your temples until blood trickles inside your nose-plug. Jessica hastens back to press bitter water against your lips.",
                        "next": "b1_a09_e04",
                    },
                    {
                        "text": "When your eyes reopen, they gleam with an unnatural indigo stillness that makes Chani recoil half a step—for one instant you looked centuries older than the boy beside her.",
                        "next": "b1_a05_e04",
                    },
                ],
            },
            {
                "text": "Tell Jessica in clipped battle-language what the vision showed about Sardaukar ambushes in the southern sietches.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Framing oracle-sight as cold strategic warning steadies Jessica's nerve and equips her to advise Stilgar before Harkonnen killers can trace the southern qanats.",
                        "next": "b1_a09_e04",
                    },
                    {
                        "text": "Jessica warns you sharply not to speak of unseen armies where superstitious scouts might hear; prophecies that come true turn allies into fanatics far faster than blades.",
                        "next": "b1_a05_e04",
                    },
                    {
                        "text": "Even as you list troop movements, you omit the vision of Jessica herself weeping beside a glowing altar—realizing you are already rationing truth to protect the people you love.",
                        "next": "b1_a05_e05",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Hold the swirling melange nexus steady and carve away the fanatic futures while keeping the dunes clear.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Discipline holds the terrifying torrent inside narrow banks. You chart the exact wind-shift, the hidden patrol gap, and the slender mercy-channel toward Tabr without losing your footing on the scree.",
                        "next": "b1_a05_e04",
                    },
                    {
                        "text": "Bending the spice-trance against the Jihad's weight drains every drop of adrenaline from your limbs, leaving your stillsuit damp with sudden cold sweat while Chani supports your weight.",
                        "next": "b1_a09_e04",
                    },
                    {
                        "text": "As the nexus settles, you recognize an eerie blind void hovering somewhere ahead in the timeline—a quiet shadow neither melange nor Mentat math can penetrate.",
                        "next": "b1_a05_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e21",
        "title": "Jessica's Trial on the Night Ridge",
        "prose": (
            "When cold starlight drapes the high basalt saddle, the troop halts inside a wind-scoured "
            "chimney to share dry spice-rations and rest raw ankles. Down the ledge, two Fremen women "
            "whisper reverently about Sietch Tabr's aging Reverend Mother Ramallo, whose strength fails "
            "with every season. Lady Jessica sits apart against the freezing rock, pressing one palm "
            "lightly over her swelling waist. She murmurs to you that the Missionaria's net is closing "
            "around her faster than she planned."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Warn Jessica against taking Ramallo's Water of Life while carrying your unborn sister inside her.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica listens with grave tenderness, promising to search every safe alternative before touching raw worm-bile—even though both of you hear how thin safety grows inside a besieged desert.",
                        "next": "b1_a05_e05",
                    },
                    {
                        "text": "She answers softly that if she refuses the Sayyadina mantle at Tabr, Stilgar's council may cast both of you out to the Harkonnens before winter winds arrive.",
                        "next": "b1_a05_e06",
                    },
                    {
                        "text": "A strange, lucid echo answers your warning from inside Jessica's womb—a bright, terrified awareness already grasping words before birth, foreshadowing the pre-born price ahead.",
                        "next": "b1_a09_e05",
                    },
                ],
            },
            {
                "text": "Encourage Jessica to claim the Reverend Mother seat so House Atreides anchors permanent spiritual power in Tabr.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica straightens her aching spine beneath the stars, drawing iron purpose from your strategic clarity. If Sietch Tabr needs a vessel of ancient memory, a Bene Gesserit will endure it.",
                        "next": "b1_a05_e06",
                    },
                    {
                        "text": "A flash of wounded sorrow crosses her face before discipline hides it: she hears the cold calculus of Reverend Mother Mohiam echoing out of her own son's mouth.",
                        "next": "b1_a09_e05",
                    },
                    {
                        "text": "Down the ledge, Stilgar catches Jessica's regal posture against the moonlit ridge and whispers a prayer—already surrendering his practical skepticism to the coming of a holy mother.",
                        "next": "b1_a05_e05",
                    },
                ],
            },
            {
                "text": "Share your remaining water ration with Jessica and speak simply of Caladan's sea-gardens and your father.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For ten precious minutes neither Bene Gesserit schemes nor Fremen prophecy exist—only a grieving widow and her son remembering green waves and Duke Leto's quiet laugh.",
                        "next": "b1_a09_e05",
                    },
                    {
                        "text": "Jessica gently pushes your catchtube back against your chest, scolding softly that desert mothers never drink their children's reserve—even when their throats ache like salt flats.",
                        "next": "b1_a05_e05",
                    },
                    {
                        "text": "Harah watches the quiet tenderness from across the dark rocks and nods once to Chani, seeing human devotion where she feared cold off-world sorcery.",
                        "next": "b1_a05_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e22",
        "title": "Chani's Quiet Ledger of the Deep Desert",
        "prose": (
            '"She loved the man inside the myth, and mourned him long before the desert claimed his bones." '
            "--From Private Reflections on Muad'Dib by the Princess Irulan.\n\n"
            "Under the pale light of the second moon—whose craters trace the leaping desert mouse—Chani "
            "sits beside you overlooking a silvered dune sea. Speaking softly so the sentries cannot "
            "hear, she reveals that Liet-Kynes was her father, and describes his hidden southern "
            "catchments, windtraps, and grass-planted basins. Her cobalt eyes fix on yours with fierce "
            "candor: do you come to free Arrakis's dream, or merely to spend Fremen lives buying back a throne?"
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Swear to Chani that Kynes's green Arrakis will outlive every imperial vendetta you carry.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani touches her fingertips lightly to your gloved hand under the twin moons. Grief for her father softens into a fierce, quiet pact that neither prophecy nor empire can counterfeit.",
                        "next": "b1_a05_e06",
                    },
                    {
                        "text": "She pulls her chin up skeptically, reminding you that imperial heirs always promise gardens until the spice revenue calls them back to war. Only deeds inside Tabr will earn her belief.",
                        "next": "b1_a05_e07",
                    },
                    {
                        "text": "As you speak of blooming grass and open water, a stark ecological truth flashes through your Mentat mind: turning Arrakis green will eventually strangle Shai-Hulud and end melange itself.",
                        "next": "b1_a09_e06",
                    },
                ],
            },
            {
                "text": "Answer with brutal honesty: you want justice against the Harkonnens, yet you refuse to lie to earn her heart.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani lets out a surprised, warm breath and smiles properly for the first time since the Cave of Ridges. Plain truth under moonlight wins her trust deeper than saintly promises ever could.",
                        "next": "b1_a05_e07",
                    },
                    {
                        "text": "She warns you sharply that Fremen blood is not currency for a Great House feud; if vengeance blinds you to the desert's survival, even Stilgar's blade will not guard your sleep.",
                        "next": "b1_a09_e06",
                    },
                    {
                        "text": "Your honesty strips away the mythic mask between you, leaving Chani painfully aware that she is falling for a mortal boy already trapped inside a terrifying destiny.",
                        "next": "b1_a05_e06",
                    },
                ],
            },
            {
                "text": "Ask Chani about the hidden southern qanats and warn her that Sardaukar sweeps may soon probe south.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani traces three secret southern wind-catchments in the gravel before erasing them swiftly. Sharing Kynes's guarded geography draws you straight into the hidden nerve center of desert resistance.",
                        "next": "b1_a09_e06",
                    },
                    {
                        "text": "Her posture stiffens instantly at the mention of southern sietches; she snaps that even friends of Jamis do not ask where the tribe hides its children and deep reservoirs.",
                        "next": "b1_a05_e06",
                    },
                    {
                        "text": "Stilgar emerges quietly from the upper rocks just as she wipes the gravel clean—pleased to see Chani trusting you, yet reminded how dangerously fast you learn tribal secrets.",
                        "next": "b1_a05_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e23",
        "title": "Stilgar's Verdict on the Approach Cleft",
        "prose": (
            "On the third dusk, the marching file enters a razor-walled basalt cleft where cool shadows "
            "smell faintly of damp masonry and wild sage. Ahead lies the hidden approach to Sietch "
            "Tabr—the ancient mountain sanctuary few off-worlders have ever seen alive. Stilgar halts "
            "the column beneath a natural rock arch and turns his full, weathered gaze upon you. "
            "Before he unlocks the outer ward, the Naib demands to know under what banner you cross "
            "into his people's home: exiled duke, student of the desert, or prophet of blood."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Ask only for a desert student's place among Tabr's fighters until your hands earn a Fremen name.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Stilgar's stern mouth softens beneath his mustache. He clasps both your shoulders in desert fellowship, promising that Tabr will test your bones and give you a true sietch name in due time.",
                        "next": "b1_a05_e07",
                    },
                    {
                        "text": "Several younger raiders look disappointed at your modest claim, murmuring that they hoped the weirding youth who slew Jamis would lead them straight against Rabban's spice-harvesters.",
                        "next": "b1_a05_e08",
                    },
                    {
                        "text": "Stilgar honors your humility aloud, yet you see the quiet relief in his eyes: a modest apprentice poses no threat to a Naib's authority—at least for now.",
                        "next": "b1_a09_e07",
                    },
                ],
            },
            {
                "text": "Claim your rightful ducal alliance—House Atreides and Sietch Tabr joined as sovereign equals against the Baron.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Stilgar weighs your proud compact like balanced steel and nods once: Duke Leto treated Fremen with rare dignity, and an alliance of equals suits free desert men far better than vassalage.",
                        "next": "b1_a09_e07",
                    },
                    {
                        "text": "Stilgar laughs dryly, reminding you that a duke without ships, shields, or soldiers enters Sietch Tabr as a protected guest first and an ally only when blood proves the bargain.",
                        "next": "b1_a05_e07",
                    },
                    {
                        "text": "Jessica notes how cleanly your political stance splits the troop: Stilgar respects straight diplomacy, while the younger zealots whisper that no earthly title covers what they witnessed in the cave.",
                        "next": "b1_a05_e08",
                    },
                ],
            },
            {
                "text": "Declare that Arrakis itself forged your passage here, and promise to sharpen Stilgar's troop into an unstoppable force.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A fierce roar echoes off the narrow basalt walls as scouts raise their crysknives in salute. Stilgar eyes the blazing conviction around him and bows his head to rising destiny.",
                        "next": "b1_a05_e08",
                    },
                    {
                        "text": "Stilgar steps directly into your path, rumbling low that big war-speeches belong before a council of Naibs, not shouted into an echo-canyon where Harkonnen listening cones might catch the breeze.",
                        "next": "b1_a09_e07",
                    },
                    {
                        "text": "Chani watches the warriors' wild cheers and turns her face briefly toward the stone wall: she hears the first thunder of a holy storm that may swallow the boy she knows.",
                        "next": "b1_a05_e07",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Unseal your catchpocket to show untouched emergency reserves after three days' march across the deep erg.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Every veteran scout leans in to verify the full seal-gauge—proof of near-zero moisture waste across punishing dunes. Stilgar strikes his fist against his breast and declares you true water-kin.",
                        "next": "b1_a05_e07",
                    },
                    {
                        "text": "Your iron water-discipline silences every doubt among the older warriors, though Jessica frowns anxiously at your cracked lips, knowing how ruthlessly you pushed your own body to prove a point.",
                        "next": "b1_a05_e08",
                    },
                    {
                        "text": "Chani grins wickedly beneath her scarf as Stilgar's stern test dissolves into amazed respect—no speech could ever sway a Fremen Naib half as cleanly as conserved water.",
                        "next": "b1_a09_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a04_e24",
        "title": "The Moisture Seals of Sietch Tabr",
        "prose": (
            "At the far head of the shadowed canyon rise the immense camouflaged moisture seals of "
            "Sietch Tabr—layered plastone baffles set deep inside living sandstone, guarded by veiled "
            "sentries bearing maula rifles and unfixed teeth. As Stilgar chants the pass-rhythm, the "
            "outer locks swing open on silent bearings. Warm, rich air rolls out into the cold night: "
            "spice-coffee, human laughter, tanned leather, oil lamps, and the secret heartbeat of ten "
            "thousand free Fremen waiting beyond the dark threshold."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Step across the heavy moisture seal behind Stilgar and commit yourself wholly to Sietch Tabr's trials.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The heavy lock seals softly behind your back, shutting away the old imperial world. Lantern-lit passages open ahead as Chani falls cleanly into step at your side.",
                        "next": "b1_a05_e08",
                    },
                    {
                        "text": "Sentries eye your torn Atreides tunic with wary curiosity as you cross the threshold, forcing Stilgar to vouch loudly for your water-debt before the inner crowd parts.",
                        "next": "b1_a05_e01",
                    },
                    {
                        "text": "Breathing the thick, spice-saturated cavern warmth wakes an instant hush down the main gallery: word of the boy who wept for Jamis has already outrun your boots into Tabr.",
                        "next": "b1_a09_e08",
                    },
                ],
            },
            {
                "text": "Pause at the inner threshold to salute the water-guards and ask after Reverend Mother Ramallo's health.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The veiled sentries answer with hushed urgency, summoning the Sayyadina attendants straight toward Lady Jessica through the lamplight—opening Sietch Tabr's ancient sanctuary chambers without delay.",
                        "next": "b1_a05_e01",
                    },
                    {
                        "text": "An elderly guard snaps that an unblooded newcomer has no business naming the dying Reverend Mother at the outer gate; Stilgar intervenes swiftly to restore calm.",
                        "next": "b1_a09_e08",
                    },
                    {
                        "text": "Jessica squeezes your wrist once as the inner doors part: you have delivered her straight into the crucible where her Bene Gesserit training and Fremen destiny will collide.",
                        "next": "b1_a05_e08",
                    },
                ],
            },
            {
                "text": "Scan the upper gallery walls and moisture baffles quietly, charting every defense and hidden exit of Tabr.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your Mentat eye maps the windtrap shafts, fallback tunnels, and spice-hoard locks in twenty clean seconds—spotting vulnerabilities that could one day save Tabr from Sardaukar breach.",
                        "next": "b1_a09_e08",
                    },
                    {
                        "text": "A keen-eyed gate captain catches your gaze measuring the kill-slits overhead and steps firmly across your path until Stilgar laughs and vouches for your watchful mind.",
                        "next": "b1_a05_e08",
                    },
                    {
                        "text": "Entering your new refuge like a siege engineer reminds you how little boyhood remains: Caladan is dust behind you, and every sanctuary from tonight onward is also a fortress.",
                        "next": "b1_a05_e01",
                    },
                ],
            },
            {
                "text": "[VOICE] Greet the gathered threshold of Sietch Tabr in calm desert cadence as a water-sworn friend of Stilgar.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your steady, resonant greeting ripples down the vaulted gallery like cool water over stone. Suspicious faces brighten into welcome as the great doors of Sietch Tabr close around your new life.",
                        "next": "b1_a05_e08",
                    },
                    {
                        "text": "The subtle harmonic weight of your greeting stills every crying child in the corridor at once—drawing a sudden, awed murmur from old women who recognize a voice trained to command.",
                        "next": "b1_a09_e08",
                    },
                    {
                        "text": "Chani slips her fingers into yours inside the lantern shadow as the crowd parts, whispering that Sietch Tabr just heard its future speak—whether you want that crown or not.",
                        "next": "b1_a05_e01",
                    },
                ],
            },
        ],
    },
]
