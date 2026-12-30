#!/usr/bin/env python3
"""Dune · Book I of The Golden Path (10,191-10,193 AG) — Arc 06.

24 bespoke SweepWeave 0.1.9 encounters (b1_a06_e01 .. b1_a06_e24):
Fedaykin guerrilla raids on Harkonnen harvesters, Gurney Halleck's return and
suspicion of Jessica, the birth of firstborn Leto, and Paul drinking the raw
Water of Life.
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    # ------------------------------------------------------------------
    # TIER 1 (e01..e08): Fedaykin Guerrilla War & Birth of Firstborn Leto
    # ------------------------------------------------------------------
    {
        "id": "b1_a06_e01",
        "title": "The Fedaykin Blood-Oath in Sietch Tabr",
        "prose": (
            "\"Muad'Dib could indeed see the Future, but you must understand the limits of this power. "
            "Think of sight. You have eyes, yet cannot see without light.\" — Princess Irulan, Manual of Muad'Dib. "
            "Inside Tabr's limestone drill-gallery, forty Fedaykin death-commandos kneel in stillsuit dust, crysknives "
            "inverted against their breasts. Spice-lamp oil smoke coils through the recycled air while Chani watches "
            "from the archway, recognizing how tactical drills are hardening into worship before your eyes."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Bind the Fedaykin to strict desert water-law rather than personal devotion to Muad'Dib.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar strikes his thigh in solemn approval, and the death-commandos repeat the old water-vow "
                            "in hushed cadence. Chani's shoulders ease as she sees Usul tempering the prophet's flame with "
                            "plain sietch discipline."
                        ),
                        "next": "b1_a06_e09",
                    },
                    {
                        "text": (
                            "Younger raiders murmur behind their face-flaps, hungry for a living Messiah rather than dry "
                            "customs. Stilgar silences them with a glance, yet their blue-within-blue stares burn past "
                            "your restraint toward bloodier skies."
                        ),
                        "next": "b1_a06_e10",
                    },
                    {
                        "text": (
                            "Chani later whispers that stripping away titles only deepened their awe. In Sietch Tabr, "
                            "humility worn by a knife-master reads like proof of heaven's seal, tightening the very "
                            "legend you tried to loosen."
                        ),
                        "next": "b1_a06_e11",
                    },
                ],
            },
            {
                "text": "Accept their blood-oath openly and direct their fury exclusively at Harkonnen spice infrastructure.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Forty blades hiss upward in unison, echoing off moisture-sealed stone. Stilgar maps three "
                            "northern harvester basins in the sand, delighted that the Fedaykin have found a sharpened "
                            "edge worthy of their desert wrath."
                        ),
                        "next": "b1_a06_e10",
                    },
                    {
                        "text": (
                            "Chani steps into the lamp-glow, her dark gaze warning that once fanatics swear themselves "
                            "to a single voice, no target list survives their hunger. Even Stilgar hesitates before "
                            "echoing the chant."
                        ),
                        "next": "b1_a06_e11",
                    },
                    {
                        "text": (
                            "As the raiders chant your desert name, you catch Korba scribbling your tactical phrasing "
                            "onto a strip of spice-paper. Your operational briefing is already being edited into future "
                            "scripture behind your back."
                        ),
                        "next": "b1_a06_e09",
                    },
                ],
            },
            {
                "text": "Break the assembly into silent five-man cells answering only to sietch naibs on raid nights.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The veteran scouts grasp the wisdom of fractured command immediately. Distributed cells "
                            "leave no throat for Harkonnen spies to cut, and Chani nods at the quiet return of old "
                            "desert prudence."
                        ),
                        "next": "b1_a06_e11",
                    },
                    {
                        "text": (
                            "Stilgar frowns over the chalk grid, warning that scattered cells invite rival naibs to "
                            "claim glory without coordination. Several hot-blooded novices protest being separated "
                            "from Muad'Dib's direct standard in battle."
                        ),
                        "next": "b1_a06_e09",
                    },
                    {
                        "text": (
                            "Dividing the men slows imperial spies, yet each autonomous cell begins inventing its own "
                            "mythic rituals in the dark. By morning, three conflicting prayers bear your name across "
                            "Tabr's lower galleries."
                        ),
                        "next": "b1_a06_e10",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Demonstrate a three-beat prana-bindu disarm so fast their reverence shifts to sober craft.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "You blur past two swinging crysknives without raising dust, tapping each wrist before a "
                            "breath completes. Stunned silence replaces ecstatic chanting as the Fedaykin hunger to "
                            "learn nerve-control instead of martyrdom."
                        ),
                        "next": "b1_a06_e09",
                    },
                    {
                        "text": (
                            "The senior challenger nurses a bruised forearm, eyes narrowing at the uncanny off-world "
                            "footwork. Stilgar admires the lethality, yet warns that witches' tricks unsettle proud "
                            "men raised on honest desert steel."
                        ),
                        "next": "b1_a06_e11",
                    },
                    {
                        "text": (
                            "Chani watches the apprentices mimic your sudden stop-motion cadence and realizes a darker "
                            "truth: teaching Fremen the Weirding Way will make them invincible even against imperial "
                            "Sardaukar, erasing every brake on conquest."
                        ),
                        "next": "b1_a06_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e02",
        "title": "Thumper Bait on the Habbanya Erg",
        "prose": (
            "Midnight starlight glints along the rusted flank of a Harkonnen spice-crawler stalled beside a crimson "
            "melange blow on the Habbanya Erg. Spotter ornithopters wheel blindly above dust-swirled flares while "
            "your Fedaykin crouch in shallow sand-trenches downwind. Stilgar lifts a hardwood thumper, waiting for "
            "your palm signal; three kilometers south, a colossal sandworm already turns its ring-segments toward "
            "the rhythmic vibration of harvesting gears."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Plant twin thumpers behind the crawler to draw Shai-Hulud through the Harkonnen carryall zone.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The desert erupts in a cinnamon-scented geyser as the grandfather worm swallows the crawler "
                            "whole. Spotter thopters scatter into the black wind while your raiders vanish beneath "
                            "camouflaged sand-cloaks without losing a single drop."
                        ),
                        "next": "b1_a06_e10",
                    },
                    {
                        "text": (
                            "A Harkonnen lasgun sweeps blindly across the dune crest before the worm surfaces, scorching "
                            "two packs and forcing Chani's flank into a desperate sprint over collapsing slip-faces to "
                            "escape the backwash."
                        ),
                        "next": "b1_a06_e11",
                    },
                    {
                        "text": (
                            "Stilgar celebrates the Maker's clean harvest, unaware that Beast Rabban's surviving pilot "
                            "logged your exact thumper spacing. Someone in Carthag is finally beginning to map the "
                            "deliberate geometry of Fremen worm-craft."
                        ),
                        "next": "b1_a06_e12",
                    },
                ],
            },
            {
                "text": "Disable the carryall wing-joints with maula rifles so the spice-cargo falls intact to Fremen packs.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Crisp darts shear the carryall's hydraulic tendons before it clears the sand. Fedaykin "
                            "siphon three hundred liters of high-grade melange into stilltent bladders and slip away "
                            "before the worm arrives."
                        ),
                        "next": "b1_a06_e11",
                    },
                    {
                        "text": (
                            "The crippled carryall tilts hard onto its escort troopers, triggering emergency magnesium "
                            "flares that turn the erg noon-bright. Chani drags a wounded spotter clear while Stilgar "
                            "curses the greedy delay."
                        ),
                        "next": "b1_a06_e12",
                    },
                    {
                        "text": (
                            "Counting the captured sacks later, Chani discovers imperial CHOAM seals stamped underneath "
                            "the Harkonnen crests. You did not merely rob Baron Vladimir; you just bled a quiet bribe "
                            "destined for the Spacing Guild."
                        ),
                        "next": "b1_a06_e10",
                    },
                ],
            },
            {
                "text": "Strike only the communications mast and let the crew evacuate so fear carries word to Arrakeen.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Terrified spice-workers scramble aboard the escaping carryall, shouting Muad'Dib's name "
                            "into open air. By dawn, rumors of ghost armies paralyze two neighboring mining camps "
                            "without a single needless grave."
                        ),
                        "next": "b1_a06_e12",
                    },
                    {
                        "text": (
                            "Stilgar spits onto the dry ridge in disgust at spared Harkonnen water. Several Fedaykin "
                            "question whether off-world mercy still softens your hand when the desert demands ruthless "
                            "collection of enemy moisture."
                        ),
                        "next": "b1_a06_e10",
                    },
                    {
                        "text": (
                            "The spared foreman proves to be a planted Harkonnen informer who memorizes your squad's "
                            "distinct weirding whistle. Mercy bought panic among miners, yet quietly gifted Arrakeen "
                            "a fresh intelligence thread."
                        ),
                        "next": "b1_a06_e11",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the dune harmonics, hook the approaching Maker's crest, and steer it cleanly past the crew.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your twin maker hooks bite deep behind an armored ring-segment, prying tender flesh to "
                            "air until the leviathan veers sharply across the crawler's treads. The raiders watch in "
                            "hushed wonder at effortless mastery."
                        ),
                        "next": "b1_a06_e10",
                    },
                    {
                        "text": (
                            "Static discharge crackles off the giant worm's scales as it fights your pull, scouring "
                            "your cloak with blinding grit. You barely wrench the beast past the spice-silos before "
                            "Stilgar's flank clears."
                        ),
                        "next": "b1_a06_e12",
                    },
                    {
                        "text": (
                            "Riding high above the fleeing thopters, you realize the Guild satellites are truly dark "
                            "overhead—yet a tiny glint on the horizon hints that someone on the ground just timed "
                            "your turn."
                        ),
                        "next": "b1_a06_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e03",
        "title": "The Burning Crawler at Tsimpo Gap",
        "prose": (
            "Before sunrise, black oil smoke twists from a ruptured harvester wedged inside the basalt mouth of "
            "Tsimpo Gap. Six captured Harkonnen conscripts shiver without stillsuits beside the melted treads, "
            "their lips already cracking in the dry morning thermals. Stilgar unslings a deathstill carrying-sack "
            "with pragmatic calm, reminding you that Tabr's cisterns never refuse thirty liters of careless water, "
            "while Chani eyes a trembling boy barely old enough to shave."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Uphold desert law and take their water swiftly, sparing no off-world soldier who serves the Baron.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The Fedaykin work in grim silence, sealing every liter inside insulated litter-bags. "
                            "Stilgar salutes your iron adherence to the tribe's survival code, though the acrid scent "
                            "of cinnamon cannot mask the copper air."
                        ),
                        "next": "b1_a06_e11",
                    },
                    {
                        "text": (
                            "Chani turns her back on the basin, refusing to meet your eyes until the march resumes. "
                            "When Jessica hears the ledger tally in Tabr, her quiet disapproval weighs heavier than "
                            "any naib's praise."
                        ),
                        "next": "b1_a06_e12",
                    },
                    {
                        "text": (
                            "Inside the dead sergeant's boot-liner, your water-masters find a coded smuggling pass "
                            "signed in Caladan musical notation—an urgent clue you can no longer question a living "
                            "prisoner to unpack."
                        ),
                        "next": "b1_a06_e13",
                    },
                ],
            },
            {
                "text": "Bind the prisoners in spare cloaks and march them blindfolded to interrogation before deciding their fate.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Though Stilgar grumbles over the wasted catchpocket water, the frightened conscripts "
                            "spill Carthag's patrol schedules and smelter shortages before noon, handing your raiders "
                            "an entire week of safe corridors."
                        ),
                        "next": "b1_a06_e12",
                    },
                    {
                        "text": (
                            "Hauling clumsy water-fat captives across jagged scree slows the column dangerously. Two "
                            "scouts nearly break an ankle dodging an afternoon patrol sweep, feeding quiet resentment "
                            "among Tabr's older hunters."
                        ),
                        "next": "b1_a06_e13",
                    },
                    {
                        "text": (
                            "Jessica inspects the youngest captive's steady pulse and whispers that his tremor is "
                            "trained theater. One of these shivering miners carries Sardaukar calluses beneath freshly "
                            "rubbed harvester grease."
                        ),
                        "next": "b1_a06_e11",
                    },
                ],
            },
            {
                "text": "Strip their weapons, leave them two liters of water, and send them walking toward Carthag's ridge.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The desert itself renders judgment cleanly: four reach Carthag half-mad with tales of "
                            "Muad'Dib's terrifying restraint, stirring mutiny among Rabban's conscript levies without "
                            "staining your crysknife with helpless blood."
                        ),
                        "next": "b1_a06_e13",
                    },
                    {
                        "text": (
                            "Stilgar grips your forearm hard enough to bruise, insisting that gifting water to enemies "
                            "mocks every Fremen child who died of thirst. Only your rank prevents an open challenge "
                            "on the gravel."
                        ),
                        "next": "b1_a06_e11",
                    },
                    {
                        "text": (
                            "Before the survivors stagger two leagues north, an unmarked smuggler ornithopter swoops "
                            "low to lift them aboard—revealing a hidden desert network watching your raids far more "
                            "closely than Rabban suspects."
                        ),
                        "next": "b1_a06_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e04",
        "title": "Firstborn Leto's Cry Beneath the Moisture Seals",
        "prose": (
            "\"Deep in the human unconscious is a pervasive need for a logical universe that makes sense. "
            "But the real universe is always one step beyond logic.\" — Princess Irulan, Sayings of Muad'Dib. "
            "A thin, furious wail pierces the hanging carpets of Chani's inner chamber in Sietch Tabr. Your firstborn "
            "son Leto clenches tiny fists against the cinnamon-scented air while Chani smiles through sweat-dampened "
            "hair. Outside the curtains, elders already whisper of a dynastic heir to shake the Imperium."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Hold your son privately beside Chani and forbid the elders from naming him imperial heir.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani draws the woven blanket closer, resting her forehead against yours as Leto quiets "
                            "at the scent of spice-coffee. For one precious hour, you are merely Usul holding his "
                            "desert child."
                        ),
                        "next": "b1_a06_e12",
                    },
                    {
                        "text": (
                            "Outside the hangings, Harah warns that hiding the boy's birth will spark rumors of "
                            "ill-omen among the southern tribes. Even Jessica urges you not to waste the political "
                            "gravity of a son."
                        ),
                        "next": "b1_a06_e13",
                    },
                    {
                        "text": (
                            "Though you bar the heralds, Jessica quietly presses a warm drop of water onto the "
                            "infant's brow using an ancient Bene Gesserit gesture—measuring his genetic vigor with "
                            "unmistakable Sisterhood calculation."
                        ),
                        "next": "b1_a06_e14",
                    },
                ],
            },
            {
                "text": "Present young Leto to the sietch water-masters as the living bond uniting Atreides and Fremen.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The gallery swells with low ululations as gnarled hands touch your cloak hem. Rival "
                            "naibs from three distant sietches pledge fresh water-rings to the child who shares both "
                            "duke's blood and desert bone."
                        ),
                        "next": "b1_a06_e13",
                    },
                    {
                        "text": (
                            "Chani's fierce eyes flash resentment as strangers crowd her birth-chamber too soon. She "
                            "snatches the infant back into her shawl, reminding you sharply that a baby is not a "
                            "war-banner."
                        ),
                        "next": "b1_a06_e14",
                    },
                    {
                        "text": (
                            "As the crowd chants your father's name over the newborn, two-year-old Alia watches from "
                            "a shadowed alcove with ancient pity—knowing every dynasty displayed in torchlight paints "
                            "a target for imperial blades."
                        ),
                        "next": "b1_a06_e12",
                    },
                ],
            },
            {
                "text": "Ask Jessica to move Chani and the infant deeper into the hidden southern sietch nurseries immediately.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Jessica reads the sudden tightening around your eyes without asking questions. Before "
                            "dusk, trusted water-bearers prepare shrouded palanquins to spirit mother and infant far "
                            "beyond Harkonnen ornithopter range."
                        ),
                        "next": "b1_a06_e14",
                    },
                    {
                        "text": (
                            "Chani protests being exiled from your side just as the raids peak, accusing you of "
                            "treating her like a sheltered noblewoman from Caladan rather than a Fremen sayyadina "
                            "who knows the knife."
                        ),
                        "next": "b1_a06_e12",
                    },
                    {
                        "text": (
                            "You believe the southern erg lies beyond Imperial reach, yet your precaution splits the "
                            "family across two hemispheres at the exact season Sardaukar raiders begin probing the "
                            "deep palms."
                        ),
                        "next": "b1_a06_e13",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Probe the spice-lit time-threads around your son's cry to find where mortal danger gathers.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Golden filaments part like blowing sand, revealing a black ridge of unseen peril months "
                            "ahead. Forewarned of the blind nexus, you tighten guard rotations around the southern "
                            "water-locks before rumor can travel."
                        ),
                        "next": "b1_a06_e12",
                    },
                    {
                        "text": (
                            "The vision shears off against a jagged wall of silence, leaving copper blood on your "
                            "tongue and a cold sweat across your neck. Chani grips your shaking wrists, terrified "
                            "by your sudden pallor."
                        ),
                        "next": "b1_a06_e14",
                    },
                    {
                        "text": (
                            "In the splintered glare of future echoes, you realize a crushing paradox: your own "
                            "prescient gaze creates the very turbulence hiding your son's cradle from sight, locking "
                            "grief into the dunes."
                        ),
                        "next": "b1_a06_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e05",
        "title": "Alia of the Two-Year Tongue",
        "prose": (
            "Near Tabr's central spice-vats, two Fremen mothers yank their toddlers away as two-year-old Alia "
            "delivers a crisp philosophical rebuke in the cadence of an eighty-year-old Reverend Mother. Her tiny "
            "hands clasp behind her back with unnerving poise while Jessica watches from the shadows, torn between "
            "maternal dread and Bene Gesserit awe. Harah mutters of demons born awake in the womb, and the whispering "
            "already spreads through the rock warrens."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Kneel to Alia's eye level and converse with her openly as an honored council-voice of the tribe.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia's ancient eyes soften with rare childlike gratitude as you treat her loneliness "
                            "with dignity. Watching Muad'Dib bow to his sister, the fearful mothers lower their "
                            "averted hands in uneasy respect."
                        ),
                        "next": "b1_a06_e13",
                    },
                    {
                        "text": (
                            "Jessica stiffens at the breach of Sisterhood caution, warning quietly that validating "
                            "the pre-born crowd inside Alia encourages the dead ancestors to elbow aside the frail "
                            "child's own will."
                        ),
                        "next": "b1_a06_e14",
                    },
                    {
                        "text": (
                            "Alia answers you with an uncanny chuckle that belongs to none of Jessica's female "
                            "forebears—a fleeting, jovial resonance that makes your neck hairs lift before she "
                            "skips calmly away."
                        ),
                        "next": "b1_a06_e15",
                    },
                ],
            },
            {
                "text": "Instruct Jessica to keep Alia cloistered inside the Reverend Mother's quarters away from superstitious eyes.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Jessica swiftly establishes quiet schooling behind triple hangings, teaching Alia strict "
                            "prana-bindu screens. Within days the whispers in the commons cool, though Alia's solitude "
                            "deepens behind the stone doors."
                        ),
                        "next": "b1_a06_e14",
                    },
                    {
                        "text": (
                            "Alia stamps a tiny slipper and informs you in cutting archaic Chakobsa that walls cannot "
                            "cage a thousand lifetimes. Jessica struggles to hide how deeply her own daughter's scorn "
                            "wounds her."
                        ),
                        "next": "b1_a06_e15",
                    },
                    {
                        "text": (
                            "Hiding the child only feeds darker rumors among the water-bearers. By the next spice-orgy, "
                            "sietch tongues dub her Saint Alia of the Knife—turning a frightened toddler into an "
                            "object of dread."
                        ),
                        "next": "b1_a06_e13",
                    },
                ],
            },
            {
                "text": "Place Alia beside Chani's infant son so ordinary tenderness anchors her among the living.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Cradling her tiny nephew with fierce concentration, Alia drops her stately cadence and "
                            "hums a simple Fremen water-lullaby. Chani watches tenderly, sensing the howling chorus "
                            "inside the girl momentarily hush."
                        ),
                        "next": "b1_a06_e15",
                    },
                    {
                        "text": (
                            "Harah objects sharply to letting the pre-born child breathe over the newborn's face, "
                            "forcing Chani to draw a warning line across the threshold before sietch gossip turns "
                            "into open defiance."
                        ),
                        "next": "b1_a06_e13",
                    },
                    {
                        "text": (
                            "While rocking little Leto, Alia murmurs a quiet prophecy about blades in the southern "
                            "palms—revealing she already shares fragments of your time-sight without any shield "
                            "to soften its weight."
                        ),
                        "next": "b1_a06_e14",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Reach across the shared spice-resonance to quiet the ancestral roar crowding Alia's mind.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your mind brushes hers across the spice-charged air like a cool hand on fevered stone. "
                            "Alia gasps, her shoulders dropping as the clamoring ghosts recede into orderly silence "
                            "behind her fragile ego."
                        ),
                        "next": "b1_a06_e13",
                    },
                    {
                        "text": (
                            "The torrent of female memories surges back against your uninitiated mind, knocking you "
                            "to one knee with a blinding migraine. Jessica catches you before the watching Fremen "
                            "witness Muad'Dib falter."
                        ),
                        "next": "b1_a06_e15",
                    },
                    {
                        "text": (
                            "Touching Alia's inner gallery exposes a stark asymmetry: she walks easily among the "
                            "ancient mothers, while a sealed black door waits in your own blood that only raw "
                            "Water of Life can force."
                        ),
                        "next": "b1_a06_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e06",
        "title": "Smuggler Tracks on the Minor Erg",
        "prose": (
            "Heat-shimmer ripples over the Minor Erg where your forward spotters uncover fresh caterpillar tracks "
            "and discarded off-world stillsuit seals. Unlike Rabban's lumbering factory crawlers, this compact "
            "smuggler rig carries lean escort craft and moves on silent repulsors along uncharted gravel ridges. "
            "Stilgar signals the Fedaykin to prepare sand-ambush nets, noting that smugglers pay bribes to the "
            "Guild yet still bleed Arrakis dry without tribal permission."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Order a non-lethal encirclement to seize their spice-ledgers and identify their off-world patrons.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your scouts fan wide across the upwind slip-face, sealing every escape corridor cleanly. "
                            "Stilgar concedes that knowing who pays the Spacing Guild for desert intelligence is "
                            "worth more than quick slaughter."
                        ),
                        "next": "b1_a06_e14",
                    },
                    {
                        "text": (
                            "The smuggler flank spots your wider perimeter and drops concussion smoke, forcing a "
                            "chaotic close-quarters scramble through stinging grit where crysknives clash blindly "
                            "against short off-world kindjals."
                        ),
                        "next": "b1_a06_e15",
                    },
                    {
                        "text": (
                            "A captured manifest reveals not mere spice thieves, but a disciplined mercenary captain "
                            "running quiet supply drops—and hidden beneath his crew roster sit six unrecorded names "
                            "paid in imperial solari."
                        ),
                        "next": "b1_a06_e16",
                    },
                ],
            },
            {
                "text": "Loose the full Fedaykin storm-rush immediately before their ornithopters can lift off the ridge.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Sand erupts around the smuggling crawler as cloaked figures materialize from empty dunes "
                            "like djinn. Three wing-struts snap under maula bolts before the startled escort pilots "
                            "can prime their turbines."
                        ),
                        "next": "b1_a06_e15",
                    },
                    {
                        "text": (
                            "Unexpectedly disciplined defensive fire answers your charge—tight overlapping arcs "
                            "reminiscent of House Atreides infantry drills. Two Fedaykin fall wounded before Stilgar "
                            "forces the perimeter to break."
                        ),
                        "next": "b1_a06_e16",
                    },
                    {
                        "text": (
                            "In the choking melee, you realize with a cold jolt that these smugglers fight without "
                            "shields in textbook Atreides wedge formation—only one living swordmaster still drills "
                            "ruffians like royal guardsmen."
                        ),
                        "next": "b1_a06_e14",
                    },
                ],
            },
            {
                "text": "Shadow the smuggler convoy from upwind until nightfall to map their hidden canyon cache.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hours of motionless sand-discipline pay off when the convoy dips into a shadowed rock "
                            "chimney. You chart their Guild drop-beacon and water stores without revealing a single "
                            "Fremen footprint."
                        ),
                        "next": "b1_a06_e16",
                    },
                    {
                        "text": (
                            "A sudden thermal shift carries spice-scent off your waiting line; the smuggler spotters "
                            "abort their harvest early and scatter across hardpan where no worm can follow, wasting "
                            "a full night's march."
                        ),
                        "next": "b1_a06_e14",
                    },
                    {
                        "text": (
                            "Through battered field-glasses at twilight, you watch two uniformed men in smuggler "
                            "cloaks slip out of the rock chimney to transmit a high-band signal straight toward "
                            "imperial orbital traffic."
                        ),
                        "next": "b1_a06_e15",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the subtle weight of their tread-marks to separate desert smugglers from hidden off-world troops.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Crouching beside the wind-scoured boot-prints, you pinpoint six rigid heel-strikes that "
                            "never learned sand-walk rhythm. Stilgar inhales sharply: Sardaukar infiltrators are "
                            "riding inside an unwitting smuggler crew."
                        ),
                        "next": "b1_a06_e14",
                    },
                    {
                        "text": (
                            "Gusting afternoon silt blurs the finer heel-ridges before you finish the tally, leaving "
                            "only the uneasy certainty that two distinct fighting doctrines walk together inside the "
                            "approaching dust plume."
                        ),
                        "next": "b1_a06_e16",
                    },
                    {
                        "text": (
                            "Beside the rigid Sardaukar boot-marks runs a lone, limping stride—heavy on the left "
                            "sole, light on the right, exactly matching a scar-faced warrior you last saw beneath "
                            "Caladan rain."
                        ),
                        "next": "b1_a06_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e07",
        "title": "Harah's Water-Tally and the Tribute of Blood",
        "prose": (
            "In the lamp-lit weaving alcove of Sietch Tabr, brass water-rings clink across wool cushions as "
            "Harah and the elders balance the season's ledger. Harkonnen spice output has dropped by half under "
            "your guerrilla campaign, yet every raid brings fresh young zealots clamoring at the moisture seals. "
            "Chani wipes sand-oil from your crysknife sheath, quietly asking how many more burning harvesters "
            "will pass before the desert forgets how to stop killing."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Redirect captured melange into Liet-Kynes's southern ecological catchbasins instead of buying more munitions.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani's fierce eyes brighten as Kynes's dream lives again beneath your seal. Water-masters "
                            "pack dew-collectors and dune-grass seeds alongside spice tribute, reminding the sietch "
                            "why they fight beyond mere vengeance."
                        ),
                        "next": "b1_a06_e15",
                    },
                    {
                        "text": (
                            "Stilgar objects that green palms will not turn aside Harkonnen artillery or Guild "
                            "mercenaries. Several Fedaykin captains mutter that planting grass while Rabban still "
                            "breathes invites imperial reinforcements."
                        ),
                        "next": "b1_a06_e16",
                    },
                    {
                        "text": (
                            "As the water-rings shift toward the greening reservoirs, a cold prescient flash stabs "
                            "your temples: turning Arrakis wet will eventually strangle the sandworms unless a "
                            "far harder balance is forged."
                        ),
                        "next": "b1_a06_e09",
                    },
                ],
            },
            {
                "text": "Use the captured spice to pay the Spacing Guild's orbital silence tax while escalating northern raids.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Bribed with desert-pure melange, the Guild keeps Arrakis's skies blind to imperial "
                            "weather satellites. Your northern raiders strike unopposed while Carthag's rulers "
                            "grope inside a black fog of rumor."
                        ),
                        "next": "b1_a06_e16",
                    },
                    {
                        "text": (
                            "Chani despises feeding spice to off-world parasites who hauled Harkonnen armies to "
                            "Dune in the first place. Stilgar obeys, yet insists that dealing with Guild agents "
                            "sullies clean desert hands."
                        ),
                        "next": "b1_a06_e09",
                    },
                    {
                        "text": (
                            "Accepting your massive spice-bribe alerts a Guild Navigator that an organized intelligence "
                            "now sits inside the deep desert—quietly tightening the orbital noose before the "
                            "Emperor even knows your name."
                        ),
                        "next": "b1_a06_e15",
                    },
                ],
            },
            {
                "text": "Freeze guerrilla escalations for one moon so exhausted sietches can audit their water and mourn the fallen.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Quiet settles across the rock warrens as families mend stillsuits and sing water-dirges "
                            "for dead raiders. Chani sleeps deeply beside infant Leto without the constant tremor "
                            "of departing thopters."
                        ),
                        "next": "b1_a06_e09",
                    },
                    {
                        "text": (
                            "Restless Fedaykin from distant sietches ignore the pause and launch unauthorized strikes "
                            "against smuggler rigs anyway, proving how little your personal restraint can brake a "
                            "people already drunk on victory."
                        ),
                        "next": "b1_a06_e15",
                    },
                    {
                        "text": (
                            "During the quiet moon, Jessica warns that Baron Harkonnen is not the true threat—the "
                            "pause gave Rabban's replacement time to summon Sardaukar scouts under smuggling cover "
                            "across the Minor Erg."
                        ),
                        "next": "b1_a06_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e08",
        "title": "The Unseen Shadow in the Spice-Cloud",
        "prose": (
            "Wind-driven ochre dust swallows the horizon as your Fedaykin close on a heavily guarded harvesting "
            "platform at the edge of the Great Flat. Lasgun scorches hiss against rock outcrops while an escort "
            "ornithopter banks hard through the haze. Amid the swirling cinnamon cloud, a stocky defender whirls "
            "with a battered long-blade in an unmistakably Caladan high-guard parry—and Stilgar's raised crysknife "
            "dives straight toward his unguarded throat."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Tackle Stilgar's knife-arm aside and shout the Atreides hawk-watch code across the dust.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your shoulder jars Stilgar's thrust wide by a hair's breadth as the old Caladan cipher "
                            "cuts through the static. The scarred smuggler freezes mid-lunge, staring through blown "
                            "grit at a ghost."
                        ),
                        "next": "b1_a06_e09",
                    },
                    {
                        "text": (
                            "Stilgar rolls upright in burning fury, his blade poised at both you and the stranger "
                            "until your raised palm holds the circle back. Half the Fedaykin bristle at saving an "
                            "armed off-worlder."
                        ),
                        "next": "b1_a06_e10",
                    },
                    {
                        "text": (
                            "Recognizing the Atreides battle-call, two silent men standing behind the smuggler captain "
                            "exchange a sharp military glance and subtly shift their hidden wrists toward poisoned "
                            "needle-sleeves."
                        ),
                        "next": "b1_a06_e16",
                    },
                ],
            },
            {
                "text": "Command a total ceasefire circle and demand the scarred captain step forward unarmed to answer Muad'Dib.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Crysknives lock in a gleaming ring as the wind clears around the smuggler rig. The "
                            "ink-vine scarred warrior lowers his blade slowly, squinting past your stillsuit nose-plugs "
                            "with dawning, tear-bright disbelief."
                        ),
                        "next": "b1_a06_e10",
                    },
                    {
                        "text": (
                            "A nervous smuggler fires a wild maula dart before the circle settles, nicking a Fedaykin "
                            "shoulder and nearly triggering a massacre before the scarred captain knocks his own "
                            "trooper flat."
                        ),
                        "next": "b1_a06_e16",
                    },
                    {
                        "text": (
                            "Holding the ring allows one camouflaged escort ornithopter to slip low behind the dune "
                            "line—carrying away an imperial observer who just heard your unmistakable ducal voice "
                            "beneath a Fremen hood."
                        ),
                        "next": "b1_a06_e09",
                    },
                ],
            },
            {
                "text": "Let the Fedaykin finish disabling the escort wing first, risking the defender to secure total tactical control.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your raiders ground every thopter in forty heartbeats without a single leak into the "
                            "sky, yet you reach the central sand-pit just in time to deflect a killing stroke off "
                            "a bleeding friend's ribs."
                        ),
                        "next": "b1_a06_e16",
                    },
                    {
                        "text": (
                            "Blood darkens the smuggler captain's torn shoulder-cloth as he batters aside two young "
                            "Fedaykin with terrifying old-school skill, nearly slaying one of Stilgar's nephews "
                            "before he finally recognizes your eyes."
                        ),
                        "next": "b1_a06_e09",
                    },
                    {
                        "text": (
                            "Even as he clasps your wrist in stunned relief, the wounded warrior watches how coldly "
                            "your desert killers move—wondering silently how much of young Paul survived the "
                            "Arrakeen fire."
                        ),
                        "next": "b1_a06_e10",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the sudden bright knot in time that reveals which breath saves both friend and ambush.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Time slows to honeyed crystal: you step left of a stray dart, catch Stilgar's wrist, "
                            "and name Gurney Halleck before his guard drops. Both lines freeze in absolute, breathless "
                            "obedience."
                        ),
                        "next": "b1_a06_e09",
                    },
                    {
                        "text": (
                            "The vision fractures around Gurney's fierce loyalty, flashing an impossible image of "
                            "that same blade pressed against your mother's throat. You stagger upright, shaken by "
                            "a future you cannot yet explain."
                        ),
                        "next": "b1_a06_e16",
                    },
                    {
                        "text": (
                            "Seeing three moves ahead saves Gurney cleanly, yet reveals an eerie dark stain trailing "
                            "behind him—not betrayal from Halleck himself, but an unhealed suspicion planted by "
                            "Thufir Hawat years ago."
                        ),
                        "next": "b1_a06_e10",
                    },
                ],
            },
        ],
    },
    # ------------------------------------------------------------------
    # TIER 2 (e09..e16): Gurney Halleck's Return, Jessica's Trial & Crisis
    # ------------------------------------------------------------------
    {
        "id": "b1_a06_e09",
        "title": "Ink-Vine Scar Across the Dunes",
        "prose": (
            "\"There is no escape—we pay for the violence of our ancestors.\" — Princess Irulan, Collected Sayings "
            "of Muad'Dib. Wind rattles the torn canvas of the grounded smuggler rig while Gurney Halleck drops to "
            "one knee in the cinnamon grit, the livid ink-vine scar along his jaw twitching with raw grief and joy. "
            "Stilgar watches narrowly as your old weapons-master clasps your stillsuit cloak, swearing his battered "
            "company of seventy-four loyal survivors to the living Duke of House Atreides."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Raise Gurney as an honored brother and fold his smugglers under Fremen water-discipline in Tabr.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Gurney's weathered grin breaks wide as he submits cheerfully to stillsuit inspection. "
                            "Stilgar accepts the scarred off-worlder's water-vow with grudging admiration, noting "
                            "the quiet iron in a man who survived Harkonnen whips."
                        ),
                        "next": "b1_a06_e17",
                    },
                    {
                        "text": (
                            "Several proud Fedaykin grumble at sharing sacred sietch passages with spiced-out "
                            "smugglers. Stilgar insists Gurney's men march blindfolded through the outer seals, "
                            "bruising the pride of loyal Atreides veterans."
                        ),
                        "next": "b1_a06_e18",
                    },
                    {
                        "text": (
                            "While embracing you warmly, Gurney's eyes narrow at the distant mention of Lady Jessica "
                            "waiting alive inside Tabr. A sudden, cold stillness replaces his joy—a silence Stilgar "
                            "misses entirely."
                        ),
                        "next": "b1_a06_e19",
                    },
                ],
            },
            {
                "text": "Receive Gurney's oath as Duke Paul Atreides, restoring formal House rank alongside desert titles.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Tears cut clean channels through the dust on Gurney's cheeks as he kisses your father's "
                            "signet ring. His veterans straighten instantly, rediscovering the disciplined pride of "
                            "Caladan under the blazing Arrakeen sky."
                        ),
                        "next": "b1_a06_e18",
                    },
                    {
                        "text": (
                            "Stilgar steps back a full pace, his blue-within-blue gaze cooling as ducal pomp blooms "
                            "on open sand. To a proud Fremen naib, courtly titles smell uncomfortably of the very "
                            "Imperium they bleed to overthrow."
                        ),
                        "next": "b1_a06_e19",
                    },
                    {
                        "text": (
                            "Calling yourself Duke in front of captured smugglers confirms a fatal rumor for three "
                            "quiet men standing at the rear of Gurney's column—imperial agents whose eyes instantly "
                            "lock onto your face."
                        ),
                        "next": "b1_a06_e17",
                    },
                ],
            },
            {
                "text": "Keep Gurney's men operating outside the sietch as a deniable raiding flank against Harkonnen logistics.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Gurney appreciates the clean tactical partition immediately, keeping his smugglers "
                            "useful along the shield-wall smuggling routes while riding alone beside you toward "
                            "Tabr's hidden cavern doors."
                        ),
                        "next": "b1_a06_e19",
                    },
                    {
                        "text": (
                            "Leaving his battered comrades behind on the gravel wounds Gurney's fiercely protective "
                            "heart. He obeys your order, yet his hand lingers longer than usual on his battered "
                            "baliset case."
                        ),
                        "next": "b1_a06_e17",
                    },
                    {
                        "text": (
                            "Stilgar praises your caution in keeping off-worlders away from Tabr's cisterns—unaware "
                            "that separating Gurney from his trusted lieutenants isolates him alone with his dark "
                            "thoughts about your mother."
                        ),
                        "next": "b1_a06_e18",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Share a single drop from your catchpocket and teach Gurney the desert greeting before words divide you.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Gurney accepts the water with grave reverence, bowing his scarred head to Stilgar in "
                            "perfect Fremen courtesy. The brittle tension between Caladan exile and desert tribe "
                            "melts in a single shared breath."
                        ),
                        "next": "b1_a06_e17",
                    },
                    {
                        "text": (
                            "Unaccustomed to dry desert etiquette, Gurney coughs harshly on the spiced tube-water, "
                            "drawing suppressed chuckles from the younger Fedaykin until your stern gaze restores "
                            "quiet respect around the dune."
                        ),
                        "next": "b1_a06_e19",
                    },
                    {
                        "text": (
                            "As your gloved knuckles touch Gurney's palm, you feel the faint tremor of a deeply "
                            "rehearsed vow—he still carries Hawat's parting curse in his bones, waiting for a "
                            "quiet room with Jessica."
                        ),
                        "next": "b1_a06_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e10",
        "title": "The Nine-String Baliset in Sietch Tabr",
        "prose": (
            "Inside Tabr's warm coffee-hall, Gurney Halleck tunes his nine-string baliset beside a low glowglobe, "
            "drawing out an aching ballad of Caladan surf that makes Fremen eyes widen in baffled stillness. "
            "Chani leans close to your shoulder, watching the old minstrel-warrior study every gesture you make—as "
            "if weighing whether Duke Leto's son still breathes beneath the Fremen hood, or whether the desert has "
            "carved you into a merciless stranger."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Speak openly with Gurney of Duke Leto's honor and the quiet boy who once trained on Caladan.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Gurney's fingers glide into a gentler chord as laughter finally softens the harsh lines "
                            "around his mouth. Chani listens intently, glimpsing the sea-wind boyhood that shaped "
                            "the man she loves."
                        ),
                        "next": "b1_a06_e18",
                    },
                    {
                        "text": (
                            "Stilgar shifts restlessly against the stone wall, uneasy whenever your voice drifts "
                            "back toward wet off-world castles. To the desert naibs, nostalgia for Caladan sounds "
                            "dangerously close to leaving Arrakis behind."
                        ),
                        "next": "b1_a06_e19",
                    },
                    {
                        "text": (
                            "As you reminisce about Castle Caladan, Gurney casually slips a barbed couplet about "
                            "betrayal inside the bedroom—probing your face for any flinch whenever your mother's "
                            "name crosses the tune."
                        ),
                        "next": "b1_a06_e20",
                    },
                ],
            },
            {
                "text": "Remind Gurney firmly that survival on Dune demanded shedding soft Caladan illusions for desert iron.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Gurney dampens the strings with one calloused palm and nods with soldierly sobriety. "
                            "He knows better than any courtier that dead dukes keep no promises, and his jaw "
                            "hardens toward the war ahead."
                        ),
                        "next": "b1_a06_e19",
                    },
                    {
                        "text": (
                            "A shadow crosses Chani's face as she hears the chill in your cadence. Gurney glances "
                            "between you and the silent Fedaykin guards, grieving quietly for the merciful boy "
                            "the sands consumed."
                        ),
                        "next": "b1_a06_e20",
                    },
                    {
                        "text": (
                            "Your blunt pragmatism persuades Gurney that you are now strong enough to endure bitter "
                            "truths—strengthening his secret resolve to purge what he still believes is a witch's "
                            "treason at your elbow."
                        ),
                        "next": "b1_a06_e18",
                    },
                ],
            },
            {
                "text": "Invite Chani to sing a Fremen sand-chant beside Gurney's baliset, weaving both worlds into one hall.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani's clear desert alto locks seamlessly onto Gurney's minor chords, drawing breathless "
                            "hums from weathered Fedaykin and scarred smugglers alike. For one evening, two broken "
                            "peoples share a single heartbeat."
                        ),
                        "next": "b1_a06_e20",
                    },
                    {
                        "text": (
                            "Two elder sayyadinas bristle at mixing sacred Fremen mourning cadence with off-world "
                            "lute strings, quietly filing out of the coffee-hall before the second verse fades into "
                            "the stone vault."
                        ),
                        "next": "b1_a06_e18",
                    },
                    {
                        "text": (
                            "Listening from the corridor, Jessica smiles sadly at the harmony—knowing that Gurney's "
                            "song deliberately skips every stanza honoring a Duke's concubine, confirming an old "
                            "venom still festers in his chest."
                        ),
                        "next": "b1_a06_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e11",
        "title": "Sardaukar Spies Among the Smugglers",
        "prose": (
            "Bound inside a bare granite interrogation cell beneath Tabr, four men plucked from Gurney's captured "
            "smuggler band refuse water with suspiciously stony discipline. Their skin bears the pale scar-sheen "
            "of Salusa Secundus radiation beneath hastily rubbed desert dye, and their eyes dart with cold "
            "military assessment toward every Fedaykin doorway. Stilgar taps his crysknife hilt while Jessica "
            "whispers that Emperor Shaddam himself is finally peering beneath the Arrakeen horizon."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Extract their orbital dispatch codes swiftly, then send one scarred survivor back to Emperor Shaddam as a warning.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stripped of arrogance by Jessica's relentless questioning, the broken captain yields "
                            "the Emperor's staging orbit. Releasing his shaken corporal sends ice straight up the "
                            "steps of the Golden Lion Throne."
                        ),
                        "next": "b1_a06_e19",
                    },
                    {
                        "text": (
                            "Stilgar protests freeing even a single Sardaukar soldier alive, arguing that imperial "
                            "killers never heed warnings—they only bring heavier legions and burning spice-fields "
                            "down upon hidden desert children."
                        ),
                        "next": "b1_a06_e20",
                    },
                    {
                        "text": (
                            "Before leaving Tabr's outer ridge, the released Sardaukar counts your Fedaykin sentry "
                            "rotations by heartbeat—carrying home not terror, but the exact target coordinates of "
                            "your southern nurseries."
                        ),
                        "next": "b1_a06_e21",
                    },
                ],
            },
            {
                "text": "Execute all four infiltrators quietly for Tabr's cisterns so Shaddam receives nothing but dead static.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Silence swallows the imperial probes without a ripple reaching Arrakeen. Stilgar praises "
                            "your ruthless economy, and the smugglers' surviving loyalists swear renewed fealty "
                            "after learning snakes hid in their ranks."
                        ),
                        "next": "b1_a06_e20",
                    },
                    {
                        "text": (
                            "Jessica warns sharply that dead spies tell no lies about what else their masters already "
                            "learned. Killing them before draining every scrap of Salusa protocol blinds you to "
                            "the Emperor's timing."
                        ),
                        "next": "b1_a06_e21",
                    },
                    {
                        "text": (
                            "Unknown to your water-masters, the lead spy swallowed a tiny timed micro-beacon before "
                            "capture; its sudden cessation of pulse confirms to an orbiting Guild courier that "
                            "Muad'Dib truly commands the erg."
                        ),
                        "next": "b1_a06_e19",
                    },
                ],
            },
            {
                "text": "Feed the captives carefully planted misinformation about a weak northern gathering before letting them escape.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Staged guard chatter convinces the escaping spies that Fremen numbers are thin and "
                            "starved of water. Their frantic report lures Imperial planners into fatal overconfidence "
                            "along the Arrakeen plain."
                        ),
                        "next": "b1_a06_e21",
                    },
                    {
                        "text": (
                            "The senior Sardaukar spots the rehearsed clumsiness of your staged escape and leaves "
                            "with half the truth anyway—costing you a slain sentry who did not know the break "
                            "was meant to succeed."
                        ),
                        "next": "b1_a06_e19",
                    },
                    {
                        "text": (
                            "Jessica admires the Bene Gesserit subtlety of your feint, yet notes bitterly that "
                            "playing imperial shadow-games inside Tabr makes Gurney trust courtly intrigue even "
                            "less than before."
                        ),
                        "next": "b1_a06_e20",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-index their Salusa ration-marks, voice ticks, and smuggler pay-tallies to map Shaddam's full deployment.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Cold computation strips every layer of disguise: five Sardaukar legions already await "
                            "Heighliner transit, paid with Harkonnen ruin. Jessica stares in quiet awe as your "
                            "projection outstrips Thufir Hawat's finest briefs."
                        ),
                        "next": "b1_a06_e19",
                    },
                    {
                        "text": (
                            "The probability tree branches into twelve contradictory imperial dates because Baron "
                            "Harkonnen's own Mentat is skewing the grain shipments. Your temples throb against a "
                            "calculated fog of counter-deception."
                        ),
                        "next": "b1_a06_e21",
                    },
                    {
                        "text": (
                            "Buried inside the pay-ledgers sits an explosive line item: Harkonnen agents actively "
                            "fed Hawat's poisoned suspicions about Lady Jessica into smuggler taverns to turn "
                            "surviving Atreides men against each other."
                        ),
                        "next": "b1_a06_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e12",
        "title": "Gurney's Blade at Jessica's Throat",
        "prose": (
            "You step through the curtained alcove of the spice-liquor vault to freeze at an unbearable tableau. "
            "Gurney Halleck holds a gleaming kindjal tight beneath Lady Jessica's pale chin, his scarred face "
            "contorted by years of pent-up vengeance and Thufir Hawat's tragic lie. Jessica stands motionless in "
            "Reverend Mother stillness, refusing to strike down a loyal Atreides retainer even to save her breath, "
            "while tears glitter along Gurney's trembling blade-wrist."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Step slowly between them unarmed and swear on Duke Leto's grave that Doctor Yueh was the traitor.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your quiet truth shatters years of bitter certainty. Gurney's knife clatters across the "
                            "stone floor as he collapses to his knees in wrenching sobs, begging Jessica's pardon "
                            "for the madness Hawat planted."
                        ),
                        "next": "b1_a06_e20",
                    },
                    {
                        "text": (
                            "Gurney's lip curls in tormented disbelief—insisting a Suk doctor's conditioning can "
                            "never break, while a Bene Gesserit witch plays every side. Only your icy refusal to "
                            "draw steel keeps him from thrusting."
                        ),
                        "next": "b1_a06_e21",
                    },
                    {
                        "text": (
                            "Jessica exhales softly as the knife drops, yet her haunted gaze meets yours over "
                            "Gurney's bowed head: you cleared her of Yueh's treason, while carefully hiding whose "
                            "Harkonnen blood still runs in her veins."
                        ),
                        "next": "b1_a06_e22",
                    },
                ],
            },
            {
                "text": "Draw your crysknife and warn Gurney coldly that touching Tabr's Reverend Mother means instant death.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Milk-white sandworm tooth gleams inches from Gurney's ribs. He drops the kindjal at "
                            "once, bowing his scarred neck to your command, though a cold chasm opens between old "
                            "master and stern lord."
                        ),
                        "next": "b1_a06_e21",
                    },
                    {
                        "text": (
                            "Instead of retreating, Gurney welcomes your blade with tragic defiance, daring you to "
                            "slay your father's faithful dog for a witch's sake. Jessica's sharp hand stops your "
                            "arm before blood spills."
                        ),
                        "next": "b1_a06_e22",
                    },
                    {
                        "text": (
                            "Chani watches from the doorway as Gurney yields to threat rather than conviction. "
                            "She warns you later that silencing a friend with steel cures the hand while leaving "
                            "the poison untouched."
                        ),
                        "next": "b1_a06_e20",
                    },
                ],
            },
            {
                "text": "Signal Jessica to remain silent and tell Gurney to test his own heart against every year she loved Leto.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Memory floods Gurney's fierce eyes—Jessica weeping over Caladan sea-sprays, refusing "
                            "the Sisterhood's command to bear a daughter. Shuddering, he sheathes his blade and "
                            "strikes his own chest in bitter shame."
                        ),
                        "next": "b1_a06_e22",
                    },
                    {
                        "text": (
                            "For five agonizing heartbeats the blade stays glued to Jessica's throat while Gurney "
                            "wrestles two incompatible loves. A single bead of crimson wells beneath the steel before "
                            "he tears himself away."
                        ),
                        "next": "b1_a06_e20",
                    },
                    {
                        "text": (
                            "Jessica accepts Gurney's trembling apology with stately grace, yet privately reproaches "
                            "you for gambling her life on a grieving warrior's memories when your prescience went "
                            "completely blind to this ambush."
                        ),
                        "next": "b1_a06_e21",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch an unmistakable Atreides command straight into Gurney's bone-marrow: drop the steel now.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Every overtone resonates along Gurney's combat-wired nerves. His fingers spring open "
                            "involuntarily, sending the kindjal ringing across flagstones before his shocked mind "
                            "can catch up with his trembling body."
                        ),
                        "next": "b1_a06_e20",
                    },
                    {
                        "text": (
                            "Gurney's knuckles whiten as he fights the compulsion for a jarring second, horror "
                            "dawning across his face as he recognizes the dreaded Bene Gesserit Voice speaking "
                            "from his young Duke's mouth."
                        ),
                        "next": "b1_a06_e22",
                    },
                    {
                        "text": (
                            "Saving Jessica with Voice proves your mastery beyond question, yet Gurney backs away "
                            "like a whipped hound—quietly confirming his darkest terror that the witches truly "
                            "remade Duke Leto's son."
                        ),
                        "next": "b1_a06_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e13",
        "title": "The Poisoned Truth of Yueh's Treachery",
        "prose": (
            "\"How often it is that the angry man rages denial of what his inner self is telling him.\" "
            "— Princess Irulan, Collected Sayings of Muad'Dib. Still trembling beside the spice-vats, Gurney "
            "listens as you lay bare how Baron Harkonnen tortured Wanna to break Doctor Wellington Yueh's "
            "Imperial conditioning. Jessica stands apart in silver-blue silence, watching to see whether "
            "you will stop at Yueh's guilt or shatter Gurney's world further by confessing her own secret lineage."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Stop at Yueh's betrayal and restore Gurney's command so grief turns back toward Baron Harkonnen.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Gurney bows deeply to Jessica, swearing to spend every remaining breath hunting down "
                            "the Harkonnen beasts who broke poor Yueh. Jessica releases an almost imperceptible "
                            "sigh of grateful relief."
                        ),
                        "next": "b1_a06_e21",
                    },
                    {
                        "text": (
                            "A bitter edge lingers in Jessica's quiet voice after Gurney departs—she knows you "
                            "spared him only because an unshaken weapons-master is indispensable before the "
                            "final storm over Arrakeen."
                        ),
                        "next": "b1_a06_e22",
                    },
                    {
                        "text": (
                            "Alia tugs your sleeve from the shadowed doorway and whispers that half-truths rot "
                            "like sealed cisterns: if Gurney ever hears Baron Vladimir laugh inside her lineage, "
                            "this mercy will taste like poison."
                        ),
                        "next": "b1_a06_e23",
                    },
                ],
            },
            {
                "text": "Confess plainly that Baron Vladimir Harkonnen fathered Jessica, refusing to build your reign on hidden blood.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Color drains beneath Gurney's ink-vine scar as the enormity strikes him—yet seeing "
                            "your ruthless honesty beside Jessica's steady pain, he drops to both knees and vows "
                            "fealty to the whole truth."
                        ),
                        "next": "b1_a06_e22",
                    },
                    {
                        "text": (
                            "Jessica turns away with frozen dignity, outraged that you exposed her most private "
                            "shame to an old retainer. Gurney stumbles into the corridor, needing hours alone to "
                            "digest Harkonnen blood."
                        ),
                        "next": "b1_a06_e23",
                    },
                    {
                        "text": (
                            "Speaking the Baron's name aloud inside the rock vault carries farther than you knew; "
                            "a Fedaykin sentry beyond the hangings stiffens, learning a secret that could ignite "
                            "kanly whispers across Tabr."
                        ),
                        "next": "b1_a06_e21",
                    },
                ],
            },
            {
                "text": "Demand Jessica offer Gurney the Bene Gesserit Truthsense oath directly so neither relies on your word.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Jessica meets Gurney's gaze without armor and speaks of Leto's last night on Arrakis "
                            "with unadorned sorrow. Every warrior instinct in Halleck recognizes pure truth, and "
                            "their ancient bond mends."
                        ),
                        "next": "b1_a06_e23",
                    },
                    {
                        "text": (
                            "Jessica obeys publicly, yet her emerald glare warns you later that forcing a Reverend "
                            "Mother to plead innocence before a servant weakens her sacred authority over every "
                            "Fremen sayyadina in Tabr."
                        ),
                        "next": "b1_a06_e21",
                    },
                    {
                        "text": (
                            "Gurney accepts her vow, yet marvels aloud at how effortlessly you stood back like a "
                            "judge weighing his own mother—confirming his chilling dread of the cold strategist "
                            "rising inside Muad'Dib."
                        ),
                        "next": "b1_a06_e22",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Reach into the unspoken resonance of Duke Leto's final hour and speak his exact farewell words.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Your cadence echoes Duke Leto's private Caladan inflection so faithfully that both "
                            "Jessica and Gurney gasp in stunned silence. Grief washes clean through the chamber, "
                            "dissolving Hawat's bitter ghost forever."
                        ),
                        "next": "b1_a06_e21",
                    },
                    {
                        "text": (
                            "The paternal echo rings half-formed inside your skull, snagging on the sealed male "
                            "precipice no uninitiated mind can cross. You break off gasping, reminded how incomplete "
                            "your awakening still remains."
                        ),
                        "next": "b1_a06_e23",
                    },
                    {
                        "text": (
                            "Jessica stares at you with sudden terror rather than comfort—realizing you just brushed "
                            "the male ancestral memory corridor that destroys every Sister who dares glance into "
                            "its roaring dark."
                        ),
                        "next": "b1_a06_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e14",
        "title": "Stilgar's Turning from Friend to Creature",
        "prose": (
            "In Tabr's great assembly cavern, two dozen tribal naibs lean forward as Stilgar rises to endorse "
            "your pardon of Gurney Halleck and your battle-plan against Arrakeen. Yet where Stilgar once "
            "met your gaze as an equal desert chieftain ready to argue water-law, he now drops his chin with "
            "reverent awe, calling you Lisan al-Gaib before the elders. Beside you, Chani catches the sudden "
            "grief tightening your jaw: a friend has just become a worshipper."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Interrupt Stilgar publicly, gripping his shoulders to insist he challenge your orders like a true Naib.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Surprise flashes across Stilgar's weathered face before a stubborn spark returns to "
                            "his blue eyes. He straightens, bluntly questioning your southern water reserves while "
                            "Chani exhales in quiet relief."
                        ),
                        "next": "b1_a06_e22",
                    },
                    {
                        "text": (
                            "The watching naibs gasp at your humility and immediately praise Muad'Dib's boundless "
                            "grace—only making Stilgar bow lower in embarrassed devotion as the crowd turns your "
                            "rebuke into another miracle."
                        ),
                        "next": "b1_a06_e23",
                    },
                    {
                        "text": (
                            "Privately after council, Stilgar confesses he cannot unsee what he watched on the erg: "
                            "once a desert chieftain believes prophecy walks beside him, honest dissent feels "
                            "indistinguishable from sacrilege."
                        ),
                        "next": "b1_a06_e24",
                    },
                ],
            },
            {
                "text": "Accept Stilgar's formal submission in silence, knowing unified war demands one unquestioned desert commander.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Every rival naib follows Stilgar's bowed knee without a breath of tribal friction. "
                            "Within a single hour, ten thousand desert fighters move like fingers on one iron "
                            "gauntlet aimed at Arrakeen."
                        ),
                        "next": "b1_a06_e23",
                    },
                    {
                        "text": (
                            "Chani pulls her hand quietly from yours behind the rock pillar, reminding you in "
                            "low Chakobsa that rulers surrounded by kneeling creatures soon hear nothing except "
                            "the echo of their own voice."
                        ),
                        "next": "b1_a06_e24",
                    },
                    {
                        "text": (
                            "Seeing proud Stilgar kneel sends a chill down Gurney Halleck's spine at the cavern "
                            "edge; your old swordmaster finally comprehends how absolute—and terrifying—the desert "
                            "messiah's grip has grown."
                        ),
                        "next": "b1_a06_e22",
                    },
                ],
            },
            {
                "text": "Refuse the traditional challenge-by-knife right of leadership and share the council cushion beside Stilgar.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "By refusing to kill Stilgar for the naibship, you shatter an ancient wasteful custom "
                            "and preserve Tabr's wisest veteran. The elders murmur in awe at a new desert law "
                            "born without blood."
                        ),
                        "next": "b1_a06_e24",
                    },
                    {
                        "text": (
                            "Two traditionalist Fedaykin challengers hiss that breaking Tahaddi law weakens tribal "
                            "backbone, forcing Stilgar himself to silence them with fierce loyalty to the very "
                            "change that humbles him."
                        ),
                        "next": "b1_a06_e22",
                    },
                    {
                        "text": (
                            "Spare Stilgar's life and you spare his council, yet a subtle prescient pang reveals "
                            "the price: sparing the man who expected to die binds him to your myth more tightly "
                            "than death ever could."
                        ),
                        "next": "b1_a06_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e15",
        "title": "The Blind Spot Over the Southern Sietches",
        "prose": (
            "Sweat chills beneath your stillsuit collar as you wake from spice-trance inside Tabr's quiet alcove. "
            "Every time-thread leading toward the Emperor's coming armada stops abruptly against a churning "
            "obsidian storm-wall—and beyond that blind cliff lie the southern sietches sheltering Chani, infant "
            "Leto, and Jessica. Two-year-old Alia sits cross-legged beside your lamp, her ancient eyes fixing "
            "yours as she whispers that partial sight will get everyone you love killed."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Trust mortal scouts and Mentat deduction rather than drinking lethal poison to break the dark wall.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "You dispatch fast worm-couriers southward and pore over captured Sardaukar maps with "
                            "Gurney until dawn. Refusing oracle-addiction keeps your mind grounded, even as "
                            "unseen shadows creep closer."
                        ),
                        "next": "b1_a06_e23",
                    },
                    {
                        "text": (
                            "Alia shakes her small head with crushing pity, warning that Guild Navigators already "
                            "veil the sky with rival prescience; blind couriers riding sandworms cannot outrun "
                            "an unseen storm-front."
                        ),
                        "next": "b1_a06_e24",
                    },
                    {
                        "text": (
                            "Three days later, a breathless messenger reports an unmapped Sardaukar dropship "
                            "brushing the southern palm fringe—proving your mortal caution still missed the exact "
                            "vector concealed inside the blind spot."
                        ),
                        "next": "b1_a06_e17",
                    },
                ],
            },
            {
                "text": "Demand Jessica reveal every hidden detail of the Bene Gesserit Water of Life transmutation right now.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Pale with maternal horror, Jessica yields every molecular warning she survived during "
                            "her own agony—begging you even as she speaks never to touch the unmutated bile that "
                            "slays all men."
                        ),
                        "next": "b1_a06_e24",
                    },
                    {
                        "text": (
                            "Jessica bars the archway and commands you with desperate Reverend Mother authority to "
                            "turn back. Her refusal only sharpens your certainty that the Sisterhood fears what "
                            "waits beyond the veil."
                        ),
                        "next": "b1_a06_e17",
                    },
                    {
                        "text": (
                            "While Jessica argues against suicide, Alia softly murmurs the exact metabolic hinge "
                            "her mother forgot to mention—reminding you that the pre-born child remembers the "
                            "poison from inside the womb."
                        ),
                        "next": "b1_a06_e23",
                    },
                ],
            },
            {
                "text": "Confide the blind cliff to Chani before deciding, letting her desert pragmatism weigh the gamble.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani grips both your hands against her cheek, reminding you that Fremen survive the "
                            "desert by striking before thirst dries the marrow. If a blind wall hides Leto's "
                            "cradle, she bids you smash it."
                        ),
                        "next": "b1_a06_e17",
                    },
                    {
                        "text": (
                            "Seeing terror behind your prophet's mask chills Chani deeply; she pleads with you "
                            "not to throw away the living father of her son chasing visions no mortal eye was "
                            "built to bear."
                        ),
                        "next": "b1_a06_e23",
                    },
                    {
                        "text": (
                            "Even as Chani steadies your breathing, she notices Jessica eavesdropping behind the "
                            "woven curtain—realizing your mother already suspects you mean to steal the raw "
                            "Maker's bile tonight."
                        ),
                        "next": "b1_a06_e24",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Drive your spice-trance straight into the obsidian nexus to read the shape of whatever blinds you.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "You glimpse the shimmering outlines of Guild Steersmen swimming inside orange gas, "
                            "plus an unblinking imperial cousin whose very blood deflects time-sight. Only full "
                            "Kwisatz Haderach awakening can pierce their combined fog."
                        ),
                        "next": "b1_a06_e17",
                    },
                    {
                        "text": (
                            "A violent backlash slams you against the limestone wall as competing oracles tear "
                            "your vision to white sparks. Blood beads beneath your nostrils while Alia wipes your "
                            "forehead in grim silence."
                        ),
                        "next": "b1_a06_e24",
                    },
                    {
                        "text": (
                            "Through a razor-thin crack in the black wall, you behold green banners burning across "
                            "ten thousand worlds—horrified to learn that cracking the blind spot may unleash the "
                            "very Jihad you swore to stop."
                        ),
                        "next": "b1_a06_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e16",
        "title": "The Call of the Drowned Maker",
        "prose": (
            "Deep beneath the southern sietch ridge, cold air smells of ozone and concentrated cinnamon around "
            "the stone drowning-cistern. Four water-masters tether a stunted, nine-meter sandworm above the "
            "brimming well as its rings thrash violently against the dampness that destroys its kind. When the "
            "creature's throat exhales its final blue-tinted torrent of lethal bile, Reverend Mother Jessica "
            "locks eyes with you across the steaming basin, silently forbidding what she reads in your face."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Order the water-masters to seal one unmutated crystal vial separately under your personal Muad'Dib mark.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The senior sayyadina hesitates only a heartbeat before bowing to Lisan al-Gaib, "
                            "handing you the cool glass flask of untransmuted poison while Stilgar watches with "
                            "solemn, unquestioning reverence."
                        ),
                        "next": "b1_a06_e17",
                    },
                    {
                        "text": (
                            "Jessica steps sharply across the wet flagstones and seizes the sayyadina's wrist, "
                            "declaring before the chamber that no man has ever tasted raw Maker's bile without "
                            "dying in screaming convulsions."
                        ),
                        "next": "b1_a06_e18",
                    },
                    {
                        "text": (
                            "Taking the crystal vial satisfies your desperate resolve, yet you catch Stilgar "
                            "quietly preparing a deathstill shroud behind the cistern—the faithful Naib half-expects "
                            "you not to survive the night."
                        ),
                        "next": "b1_a06_e24",
                    },
                ],
            },
            {
                "text": "Yield the entire harvest to Jessica for safe transmutation into standard sietch orgy-water.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Jessica drinks a cautious drop, her body stiffening into Bene Gesserit stillness "
                            "until the blue venom clears into luminous ceremonial essence. Relief settles across "
                            "the cistern, though the blind wall remains."
                        ),
                        "next": "b1_a06_e24",
                    },
                    {
                        "text": (
                            "Later that night, the half-muted orgy-water leaves your prescient dreams muddy and "
                            "fractured, taunting you with distant screams from the southern palms that you remain "
                            "too weak to decipher."
                        ),
                        "next": "b1_a06_e17",
                    },
                    {
                        "text": (
                            "Even as Jessica converts the cistern safely, a silent apprentice slips a single "
                            "unconverted thimble beneath your pillow—whispering that Alia sent her because the "
                            "tribe needs a true Kwisatz Haderach."
                        ),
                        "next": "b1_a06_e18",
                    },
                ],
            },
            {
                "text": "Halt the ritual briefly to study how drowning transforms sandtrout chemistry into lethal prescient catalyst.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Watching the drowned worm dissolve into foaming spice-precursor, a chilling ecological "
                            "truth locks into place: water destroys Shai-Hulud, which means whoever holds the "
                            "Water of Life can murder Arrakis's spice forever."
                        ),
                        "next": "b1_a06_e18",
                    },
                    {
                        "text": (
                            "The water-masters bristle at your clinical detachment during a sacred rite, murmuring "
                            "that analyzing Shai-Hulud's death like an off-world planetary ecologist borders on "
                            "blasphemy before the Maker."
                        ),
                        "next": "b1_a06_e24",
                    },
                    {
                        "text": (
                            "Your sudden realization of the Chain Reaction weapon echoes straight across the "
                            "cistern into Jessica's sharp eyes—she recoils a half-step, sensing the appalling "
                            "lever you just forged against the Spacing Guild."
                        ),
                        "next": "b1_a06_e17",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Quiet the dying little Maker with desert-way pressure along its crest before harvesting its essence.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Your steady hands soothe the thrashing rings with ancient sandrider rhythm so the "
                            "drowned Maker yields its clearest, purest blue essence without a drop wasted on the "
                            "stone floor."
                        ),
                        "next": "b1_a06_e17",
                    },
                    {
                        "text": (
                            "A violent tail-whip splashes corrosive spice-foam across your glove and forearm, "
                            "searing straight through the stillsuit weave and sending a fiery premonition of the "
                            "poison racing toward your heart."
                        ),
                        "next": "b1_a06_e18",
                    },
                    {
                        "text": (
                            "As the creature's final tremor fades under your palms, Stilgar drops to one knee "
                            "whispering an old Zensunni verse—convinced Shai-Hulud itself just blessed you to "
                            "drink where other men perished."
                        ),
                        "next": "b1_a06_e24",
                    },
                ],
            },
        ],
    },
    # ------------------------------------------------------------------
    # TIER 3 (e17..e24): Drinking the Raw Water of Life & Awakening
    # ------------------------------------------------------------------
    {
        "id": "b1_a06_e17",
        "title": "The Forbidden Vial of Blue Bile",
        "prose": (
            "\"To know a thing well, know its limits. Only when pushed beyond its tolerances will true nature "
            "be seen.\" — Princess Irulan, Arrakis Awakening. Alone beneath flickering spice-oil lamps while "
            "Chani rides far to the south, you lift the narrow crystal flask of raw Water of Life. One drop "
            "holds the unmutated death of Shai-Hulud—the exact poison that slew every male candidate the "
            "Bene Gesserit ever bred across ten thousand years. Your heartbeat drums steady against the stone."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Uncork the vial alone without waking Jessica, taking a single measured drop onto your tongue.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Blue fire explodes down your throat like liquid lightning, collapsing your lungs "
                            "into crystalline stillness. Before darkness swallows the stone vault, your prana-bindu "
                            "focus locks onto the spinning poison molecule."
                        ),
                        "next": "b1_a11_e01",
                    },
                    {
                        "text": (
                            "Your knees strike the rug hard enough to overturn the lamp-stand, bringing Jessica "
                            "bursting through the hangings in white-faced terror as your pulse drops toward the "
                            "edge of clinical death."
                        ),
                        "next": "b1_a11_e02",
                    },
                    {
                        "text": (
                            "As your vision dissolves into roaring stars, you realize you acted in secret not "
                            "to spare your mother pain, but to prove at last that the Bene Gesserit do not "
                            "own your destiny."
                        ),
                        "next": "b1_a11_e03",
                    },
                ],
            },
            {
                "text": "Summon Jessica to stand witness before you drink so her Reverend Mother discipline guards your body.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Tears cut silent tracks down Jessica's composed cheeks as she catches your stiffening "
                            "shoulders, anchoring your outer breath with disciplined Sisterhood resonance while "
                            "the raw venom storms through your marrow."
                        ),
                        "next": "b1_a11_e02",
                    },
                    {
                        "text": (
                            "Jessica tries to strike the crystal flask from your fingers, spilling stinging "
                            "droplets across both wrists before your iron grip completes the swallow—forcing her "
                            "to fight panic as you fall."
                        ),
                        "next": "b1_a11_e03",
                    },
                    {
                        "text": (
                            "Watching you drink anyway breaks the last illusion between mother and son: Jessica "
                            "realizes she did not birth an obedient Sisterhood pawn, but an unbound storm beyond "
                            "Wallach IX's wildest nightmares."
                        ),
                        "next": "b1_a11_e01",
                    },
                ],
            },
            {
                "text": "Leave a sealed message summoning Chani from the south before placing the raw drop upon your lips.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "A swift rider speeds southward with your water-ring seal before the first tremor "
                            "seizes your spine. Knowing Chani's fierce hand will find the chamber steadies your "
                            "soul as time cracks open."
                        ),
                        "next": "b1_a11_e03",
                    },
                    {
                        "text": (
                            "Delaying for the courier allows three anxious Fedaykin elders to crowd the threshold "
                            "in hushed superstition, turning a private crucible into a perilous test of faith "
                            "across the whole sietch."
                        ),
                        "next": "b1_a11_e01",
                    },
                    {
                        "text": (
                            "Summoning Chani north draws her away from the southern sanctuary at the exact hour "
                            "imperial raid-ships drop from orbit—an agonizing price hidden just beyond your dying "
                            "breath's reach."
                        ),
                        "next": "b1_a11_e02",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Align your heartbeat with the narrow golden thread where one male mind survives the venom.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Out of a million black futures ending in foaming collapse, one razor-thin filament "
                            "gleams white-gold. You swallow at the exact systolic trough, plunging willingly into "
                            "the incandescent heart of the Kwisatz Haderach."
                        ),
                        "next": "b1_a11_e01",
                    },
                    {
                        "text": (
                            "The golden filament whips sideways like a desert viper the instant venom hits your "
                            "blood, shredding your precognitive map and hurling you blind into three weeks of "
                            "breathless twilight."
                        ),
                        "next": "b1_a11_e03",
                    },
                    {
                        "text": (
                            "Even as you thread the lethal needle, a terrible clarity settles inside your bones: "
                            "surviving this drop binds you forever to the machinery of empire and the blood-red "
                            "horizon waiting past Arrakeen."
                        ),
                        "next": "b1_a11_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e18",
        "title": "Three Weeks in the Spice-Coma",
        "prose": (
            "For twenty-one silent days your body lies rigid as carved basalt upon a woven pallet while your "
            "heart beats once every long minute. Outside the curtained death-chamber, restless Fremen sayyadinas "
            "murmur that a false messiah's water belongs to the tribal cisterns, and Stilgar's knuckles whiten "
            "around his crysknife holding them back. Inside the dark, only a thin thread of consciousness hears "
            "Jessica guarding your breath against both poison and tribe."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Sink deeper into metabolic suspension, surrendering outer time so every cell focuses on transmuting the venom.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your flesh grows cool and impervious as stone while molecular awareness expands across "
                            "every capillary. Jessica recognizes the deep Bene Gesserit trance and holds the fearful "
                            "elders back by sheer steel will."
                        ),
                        "next": "b1_a11_e02",
                    },
                    {
                        "text": (
                            "So faint becomes your pulse that two elder water-masters declare you already dead "
                            "and march toward the pallet with deathstill needles, forcing Stilgar to bare blade "
                            "across the threshold."
                        ),
                        "next": "b1_a11_e03",
                    },
                    {
                        "text": (
                            "While your spirit drifts three weeks outside time, the Imperium does not pause: "
                            "Heighliners mass silently above Arrakis, compressing the entire war into one looming "
                            "corridor before you even stir."
                        ),
                        "next": "b1_a11_e04",
                    },
                ],
            },
            {
                "text": "Anchor your awareness to Jessica's steady breathing beside the pallet to resist dissolving into ancestral fog.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Mother and son share a silent lifeline across the humming darkness. Jessica's disciplined "
                            "cadence keeps your ego intact as ancient hurricanes howl past the doorway of your "
                            "sleeping mind."
                        ),
                        "next": "b1_a11_e03",
                    },
                    {
                        "text": (
                            "Leaning on Jessica's tether exposes your raw inner torment to her Reverend Mother "
                            "senses; she reels backward weeping as she glimpses the sheer cosmic horror pressing "
                            "down upon her son."
                        ),
                        "next": "b1_a11_e04",
                    },
                    {
                        "text": (
                            "Through Jessica's watchful pulse you feel an unsettling truth—her fierce grief is "
                            "laced with lingering Bene Gesserit awe, realizing the breeding program's impossible "
                            "prize finally breathes inside her child."
                        ),
                        "next": "b1_a11_e02",
                    },
                ],
            },
            {
                "text": "Force a single microscopic twitch along your eyelids to signal Stilgar and buy days for Chani's arrival.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar catches the tiny tremor beneath your blue-shadowed lid and roars the water-masters "
                            "out of the hall, swearing Tabr's honor that Muad'Dib walks with Shai-Hulud and will "
                            "return whole."
                        ),
                        "next": "b1_a11_e04",
                    },
                    {
                        "text": (
                            "Diverting precious energy to move a mortal muscle lets the burning toxin claw back "
                            "across your optic nerves, plunging you into a searing white vertigo that nearly "
                            "snaps your heartbeat."
                        ),
                        "next": "b1_a11_e02",
                    },
                    {
                        "text": (
                            "Word that Muad'Dib stirred in a death-trance flies through every sietch faster than "
                            "wind, swelling Fedaykin fanaticism to a fever pitch that no rational council will "
                            "ever fully cool."
                        ),
                        "next": "b1_a11_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e19",
        "title": "The Place Where Reverend Mothers Dare Not Look",
        "prose": (
            "Inside the bottomless spice-coma, stone walls vanish into a roaring vortex of genetic memory. "
            "To one side gleams the orderly river of female ancestors every Reverend Mother walks; to the "
            "other yawns a jagged black hurricane of masculine giving-force that tears female minds to shreds. "
            "Countless dead kings, desert prophets, and a laughing Baron press against the membrane of your "
            "identity, demanding to wear your waking flesh."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Stand motionless at the eye of both currents, letting giving-force and taking-force cancel without seizing your ego.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Like a desert reed bending between opposing wind-walls, your core self holds unbroken "
                            "at the quiet fulcrum. Both ancestral oceans bow into silent counsel beneath the "
                            "sovereign name Paul Muad'Dib."
                        ),
                        "next": "b1_a11_e03",
                    },
                    {
                        "text": (
                            "A violent eddy of ancient conquerors slams against your ribcage, nearly drowning "
                            "your own childhood memories under centuries of bronze-age fury before iron Atreides "
                            "discipline reasserts its borders."
                        ),
                        "next": "b1_a11_e04",
                    },
                    {
                        "text": (
                            "Balancing both sides opens your inner eye completely—yet far across the bright chasm "
                            "you hear tiny Alia crying out alone, lacking the fortress of lived years that just "
                            "saved your soul."
                        ),
                        "next": "b1_a11_e05",
                    },
                ],
            },
            {
                "text": "Embrace the roaring masculine current head-on to claim the ruthless strategic clarity of every Atreides warlord.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Centuries of battle-instinct, siegecraft, and cold imperial command fuse seamlessly "
                            "with your Mentat training. Every future battlefield across Arrakis unrolls beneath "
                            "you like a simple chalk diagram."
                        ),
                        "next": "b1_a11_e04",
                    },
                    {
                        "text": (
                            "With the warlords surges a greasy, unmistakable Harkonnen chuckle echoing from your "
                            "maternal line, forcing you to burn bitter willpower slamming steel shutters against "
                            "an ancestor's vile appetite."
                        ),
                        "next": "b1_a11_e05",
                    },
                    {
                        "text": (
                            "You rise from the masculine torrent armed with terrifying brilliance, yet something "
                            "tender inside your chest has crystallized to glass—already calculating human lives "
                            "in cold planetary columns."
                        ),
                        "next": "b1_a11_e03",
                    },
                ],
            },
            {
                "text": "Recoil from the roaring male abyss and anchor yourself exclusively in lived mortal memories of Chani and Leto.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The scent of Chani's hair and the warmth of your infant son pull you safely away from "
                            "Abomination's brink. You wake still recognizably human, refusing to become a mere "
                            "vessel for ghosts."
                        ),
                        "next": "b1_a11_e05",
                    },
                    {
                        "text": (
                            "Pulling back leaves the darker edge of the oracle half-shuttered, letting unseen "
                            "eddies keep swirling around the Emperor's landing zone as your pulse fights to climb "
                            "out of the frost."
                        ),
                        "next": "b1_a11_e03",
                    },
                    {
                        "text": (
                            "Clinging to mortal love preserves your soul today, yet whispers an unbearable dread "
                            "out of the deep dark: the very tenderness you protect will one day make you flinch "
                            "from eternity's price."
                        ),
                        "next": "b1_a11_e04",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Convene Duke Leto's quiet voice beside the ancient mothers to forge an unbroken inner treaty.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Your father's steady gray eyes meet the ancient Reverend Mothers across the dark gulf, "
                            "sealing masculine and feminine lineage into luminous harmony. The Abomination swarm "
                            "breaks like surf against Caladan cliffs."
                        ),
                        "next": "b1_a11_e03",
                    },
                    {
                        "text": (
                            "Summoning Duke Leto so vividly wrenches a sob out of your paralyzed lungs, letting "
                            "a predatory ancestral whisper probe the crack before your combined will slams the "
                            "inner gate shut."
                        ),
                        "next": "b1_a11_e05",
                    },
                    {
                        "text": (
                            "In that rare parliament of the dead, your father's echo looks past Arrakeen with "
                            "sorrowful eyes—reminding you that winning the Lion Throne is merely the prologue "
                            "to a three-thousand-year burden."
                        ),
                        "next": "b1_a11_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e20",
        "title": "Transmuting the Molecule of Death",
        "prose": (
            "Suspended inside a crystal stillness finer than a hair's breadth, your inner sight shrinks down "
            "to the jagged molecular lattice of the drowned Maker's bile. Every bond vibrates with lethal "
            "asymmetry, shredding red cells and scorching neural sheaths like desert alkali. You feel the "
            "exact enzyme-hinge where Bene Gesserit biology turns venom into luminous catalyst—yet flipping "
            "that single chemical mirror across male physiology demands absolute prana-bindu mastery."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_atreides",
        "options": [
            {
                "text": "Apply slow, surgical Bene Gesserit prana-bindu inversion one chemical chain at a time until the blood clears.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Link by patient link, the jagged poison folds into bright blue resonance. Warmth "
                            "rushes back into your frozen fingertips as your blood becomes a living superconductor "
                            "for prescient sight."
                        ),
                        "next": "b1_a11_e04",
                    },
                    {
                        "text": (
                            "Exhaustion claws at your neural pathways halfway through the inversion, leaving a "
                            "searing metallic scar along your ribs before the final lethal radical snaps safely "
                            "into harmless equilibrium."
                        ),
                        "next": "b1_a11_e05",
                    },
                    {
                        "text": (
                            "Mastering Jessica's exact cellular art confirms an ironic truth: even while shattering "
                            "the Sisterhood's breeding schedule, your body owes its survival to every grueling "
                            "hour of Bene Gesserit discipline."
                        ),
                        "next": "b1_a11_e06",
                    },
                ],
            },
            {
                "text": "Flood your bloodstream with raw spice-catalyst to force an explosive, instantaneous metamorphosis across every nerve.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Blue fire arcs through every synapse in one dazzling flash, burning away mortal "
                            "limits overnight. Your newly forged awareness pierces straight through the stone "
                            "vault to count Heighliners in high orbit."
                        ),
                        "next": "b1_a11_e05",
                    },
                    {
                        "text": (
                            "Your arched spine slams back against the pallet hard enough to crack wooden supports, "
                            "spilling nosebleed crimson across the wool while Jessica fights desperately to keep "
                            "your airway clear."
                        ),
                        "next": "b1_a11_e06",
                    },
                    {
                        "text": (
                            "The violent ignition opens total time-sight instantly, yet saturates your tissues "
                            "so deeply with melange chemistry that you can never again survive a single season "
                            "far from Dune's spice."
                        ),
                        "next": "b1_a11_e04",
                    },
                ],
            },
            {
                "text": "Neutralize only the lethal edge while preserving the raw desert bitter-note to keep your senses grounded.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "You temper the Maker's bile the way Fremen temper water-discipline—taking enough "
                            "illumination to shatter the blind wall without surrendering your mortal instincts "
                            "to cold godhood."
                        ),
                        "next": "b1_a11_e06",
                    },
                    {
                        "text": (
                            "Residual bitterness lingers like sand in your joints for days, leaving sharp "
                            "aftershocks whenever you push your oracle sight across distant star systems or "
                            "tangled political futures."
                        ),
                        "next": "b1_a11_e04",
                    },
                    {
                        "text": (
                            "Even tempered, the converted chemistry quietly alters your scent in the sietch; "
                            "water-masters entering the hall bow automatically, recognizing the unmistakable "
                            "cinnamon-ozone perfume of a living Reverend Mother's equal."
                        ),
                        "next": "b1_a11_e05",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Flip the molecular chirality in one seamless nerve-pulse while mapping the Chain Reaction of spice.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Effortless prana-bindu precision flips the toxin into pure luminous essence in three "
                            "heartbeats—and in that same flash you see how one drop of Water of Death poured into "
                            "a pre-spice mass can annihilate melange forever."
                        ),
                        "next": "b1_a11_e04",
                    },
                    {
                        "text": (
                            "Holding both cellular mastery and ecological apocalypse inside one trance wrenches a "
                            "hoarse cry from your chest, startling the Fedaykin sentries guarding the outer "
                            "moisture-lock."
                        ),
                        "next": "b1_a11_e06",
                    },
                    {
                        "text": (
                            "As your pulse stabilizes in triumph, a chilling irony dawns: mastering the biology "
                            "of Shai-Hulud has handed you a weapon so absolute that even the Spacing Guild "
                            "will kneel—and hate you forever."
                        ),
                        "next": "b1_a11_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e21",
        "title": "Chani's Summons from the Deep South",
        "prose": (
            "Wind-scoured from a relentless worm-ride across the deep erg, Chani bursts through the moisture "
            "seals of Tabr's chamber, her dark eyes blazing accusation straight at Lady Jessica. She kneels "
            "beside your motionless pallet, feeling the faint, terrifying slowness of your pulse beneath cold "
            "skin. Reading your secret need by desert instinct alone, Chani dips a finger into newly converted "
            "Water of Life and touches the luminous drop straight to your parched lips."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Follow the bright warmth of Chani's touch back through the dark and speak her private desert name first.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Sihaya—desert spring—breaks hoarsely off your cracked lips. Chani catches your rising "
                            "shoulders against her stillsuit chest, weeping unashamed water as color floods back "
                            "into your cheeks."
                        ),
                        "next": "b1_a11_e05",
                    },
                    {
                        "text": (
                            "Even as Chani holds you fiercely, she shoots Jessica a look sharp as crysknife glass, "
                            "refusing to forgive the Reverend Mother who watched her beloved hover on death's "
                            "lip for three weeks."
                        ),
                        "next": "b1_a11_e06",
                    },
                    {
                        "text": (
                            "Waking in Chani's arms feels like coming home, yet your newly opened prescient eye "
                            "already glimpses the imperial bride awaiting you at Arrakeen—a loveless bargain "
                            "Chani does not yet suspect."
                        ),
                        "next": "b1_a11_e07",
                    },
                ],
            },
            {
                "text": "Draw breath sharply and ask Jessica immediately for the Spacing Guild's orbital dispositions above Dune.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Jessica snaps into razor-sharp strategist poise, feeding you every intercepted courier "
                            "report while your newly awakened mind locks every Heighliner coordinate into lethal "
                            "alignment."
                        ),
                        "next": "b1_a11_e06",
                    },
                    {
                        "text": (
                            "Chani stiffens and pulls her hand back from your brow, stung to the marrow that your "
                            "very first waking breath belongs to imperial fleets rather than the woman who dragged "
                            "you from death."
                        ),
                        "next": "b1_a11_e07",
                    },
                    {
                        "text": (
                            "Watching you wake cold and omniscient confirms Jessica's deepest tremor—the warm boy "
                            "she smuggled out of Arrakeen died in that coma, replaced by a sovereign instrument "
                            "of terrible purpose."
                        ),
                        "next": "b1_a11_e05",
                    },
                ],
            },
            {
                "text": "Clasp both Chani's hand and Jessica's wrist together, healing the bitter rift before the war erupts.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your calm cadence dissolves weeks of coiled suspicion between desert concubine and "
                            "Reverend Mother. Jessica inclines her head in rare humility, thanking Chani aloud "
                            "for the instinct that broke your trance."
                        ),
                        "next": "b1_a11_e07",
                    },
                    {
                        "text": (
                            "Both women tolerate the truce for your sake, yet neither softens her posture—knowing "
                            "that once the Emperor lands on Arrakis, imperial politics will test their fragile "
                            "peace to breaking."
                        ),
                        "next": "b1_a11_e05",
                    },
                    {
                        "text": (
                            "Uniting the two women you love fills the chamber with brief grace, yet Jessica catches "
                            "the haunting sorrow in your eyes—realizing you just saw how fiercely history will "
                            "wound them both."
                        ),
                        "next": "b1_a11_e06",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Taste the subtle spice-signature in Chani's water-drop to track the dust-storm riding behind her.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Your awakened senses read barometric pressure straight off Chani's stillsuit dust: "
                            "a monster Coriolis tempest forms across the southern erg—the exact natural shield "
                            "needed to bury the Emperor's field defenses."
                        ),
                        "next": "b1_a11_e05",
                    },
                    {
                        "text": (
                            "Sensory overload slams your newly tuned nerves as cinnamon, sweat, and ozone roar "
                            "too loud inside the close cavern, forcing Chani to shade the glowglobe until your "
                            "breathing steadies."
                        ),
                        "next": "b1_a11_e07",
                    },
                    {
                        "text": (
                            "Mixed with the southern storm-grit on Chani's cloak clings a faint whiff of off-world "
                            "lasgun ozone—proving imperial raiders already probed the edge of the palm-sietches "
                            "hours after she departed."
                        ),
                        "next": "b1_a11_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e22",
        "title": "Eyes Open on the Nexus of Time",
        "prose": (
            "\"He who can destroy a thing controls a thing.\" — Princess Irulan, Manual of Muad'Dib. "
            "You rise to your feet in the spice-scented twilight with eyes bluer than the midnight erg. "
            "The obsidian blind wall is gone. Above Arrakis, you behold the Spacing Guild's vast Heighliners "
            "packed with Emperor Shaddam's Sardaukar legions and Great House banners hovering like vultures "
            "over spice—and beneath them, the fragile pre-spice masses trembling under your outstretched hand."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Prepare the Water of Death threat to hold the Guild's melange supply hostage and force bloodless surrender.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Jessica gasps in awe as you sketch the irreversible chain reaction across the sand "
                            "table. Guild Navigators cannot blink against extinction—their own limited prescience "
                            "will verify your ruthless truth immediately."
                        ),
                        "next": "b1_a11_e06",
                    },
                    {
                        "text": (
                            "Stilgar recoils from the very notion of poisoning Shai-Hulud's sacred sand to coerce "
                            "off-worlders, insisting that true Fremen win freedom with crysknives rather than "
                            "threatening the Maker's life."
                        ),
                        "next": "b1_a11_e07",
                    },
                    {
                        "text": (
                            "Even as you forge the cleanest lever in galactic history, you glimpse its terrible "
                            "corrosive wake: turning spice into a loaded blade teaches every future House that "
                            "Arrakis must be chained forever."
                        ),
                        "next": "b1_a11_e08",
                    },
                ],
            },
            {
                "text": "Chart a surgical strike at the Shield Wall to seize Shaddam's pavilion before the Great Houses land.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "With Family Atomics shattering the basalt wall ahead of a Coriolis storm, sandworms "
                            "will pour straight into the Arrakeen basin while imperial shields fry uselessly in "
                            "the roaring static."
                        ),
                        "next": "b1_a11_e07",
                    },
                    {
                        "text": (
                            "Gurney warns sharply that using Family Atomics risks triggering the Great Convention's "
                            "nuclear retaliation clause from every House Major orbiting above unless you split "
                            "stone rather than flesh."
                        ),
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": (
                            "Seeing every Sardaukar perimeter fall in advance fills the war-room with electric "
                            "certainty—yet Chani notices your gaze keeps darting past victory toward burning "
                            "cities across distant stars."
                        ),
                        "next": "b1_a11_e06",
                    },
                ],
            },
            {
                "text": "Search the newly cleared time-stream for any surviving path that spares the galaxy from Fremen Jihad.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "You trace ten thousand fragile branches through the storm, noting every bottleneck "
                            "where tribal mercy and imperial constitutional compact might still channel Fremen "
                            "rage away from galactic slaughter."
                        ),
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": (
                            "Branch after branch collapses back into green Atreides banners drenched in fire—even "
                            "your own death now would merely turn Muad'Dib into an unstoppable martyr whose "
                            "followers burn the cosmos anyway."
                        ),
                        "next": "b1_a11_e06",
                    },
                    {
                        "text": (
                            "Jessica reads the hollow despair on your face without needing a word: absolute "
                            "prescience did not hand you omnipotence—it revealed the walls of the cage closing "
                            "around all humanity."
                        ),
                        "next": "b1_a11_e07",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Lock onto the Guild Navigators' fear in orbit and see straight through their spice-gas veil.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "The Steersmen recoil in shared psychic shock as your gaze meets theirs across empty "
                            "vacuum—discovering too late that they are no longer the blind rulers of the only "
                            "safe path through time."
                        ),
                        "next": "b1_a11_e06",
                    },
                    {
                        "text": (
                            "A cold blind-spot still dances like static right beside Emperor Shaddam's shoulder—a "
                            "genetic near-Kwisatz Haderach named Fenring whose lethal silence even full awakening "
                            "cannot map."
                        ),
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": (
                            "Staring into the Guild's terrified minds exposes why they cling to safe corridors: "
                            "their timidity stagnated humanity into a single fragile pond waiting for an extinction "
                            "only a harder path can shatter."
                        ),
                        "next": "b1_a11_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e23",
        "title": "The Word That Splits the Sietch",
        "prose": (
            "Before the dust has settled from your awakening, a bleeding Fedaykin runner stumbles through "
            "Tabr's moisture seals gasping desperate tidings from the deep south: Sardaukar strike-craft "
            "raided the hidden palm-sietch, slaughtering the nursery guards and seizing little Alia as "
            "imperial hostage—while your infant son Leto lies dead beneath the burning hangings. Across "
            "the desert miles, Alia's calm child-voice rings clearly inside your mind: do not weep yet, brother."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Hold Chani fiercely in silent water-grief before letting a single word of vengeance leave your mouth.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "No tears fall in the desert way, yet Chani buries her face in your shoulder while "
                            "your heartbeat refuses to turn to ice. Shared mourning keeps Usul alive beside the "
                            "terrible prophet."
                        ),
                        "next": "b1_a11_e07",
                    },
                    {
                        "text": (
                            "Stilgar and Gurney wait rigidly by the rock archway, blades half-drawn and hunger "
                            "burning in their eyes—impatient to answer the murdered child with ten thousand "
                            "Sardaukar corpses before dusk."
                        ),
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": (
                            "Even while holding Chani close, your awakened mind hears Alia quietly studying "
                            "Baron Harkonnen's face aboard the imperial dropship—already measuring where to "
                            "drive a needle home."
                        ),
                        "next": "b1_a11_e01",
                    },
                ],
            },
            {
                "text": "Seal away grief behind cold Mentat iron and turn the atrocity into total battle-fury across every sietch.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your flat, terrifying calm chills even seasoned Fedaykin killers into absolute readiness. "
                            "Within an hour, worm-riders carry the blood-call across the entire southern erg toward "
                            "the Shield Wall."
                        ),
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": (
                            "Chani stares at your tearless profile in sudden dread, whispering that grief locked "
                            "behind steel does not vanish—it poisons every victory until nothing gentle remains "
                            "for the living."
                        ),
                        "next": "b1_a11_e01",
                    },
                    {
                        "text": (
                            "Jessica watches you compartmentalize your own son's murder with flawless Bene Gesserit "
                            "detachment and shudders—recognizing the exact moment vengeance fuses irreversibly "
                            "with messianic crusade."
                        ),
                        "next": "b1_a11_e07",
                    },
                ],
            },
            {
                "text": "Answer Alia's telepathic thread across the dunes, synchronizing her capture with your assault on Shaddam's hutment.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Across hundreds of kilometers of open sand, Alia's uncanny calm answers yours like "
                            "a struck tuning-fork: she has allowed herself to be taken straight into Emperor "
                            "Shaddam's chamber as your hidden blade."
                        ),
                        "next": "b1_a11_e01",
                    },
                    {
                        "text": (
                            "Jessica catches the eerie stillness between brother and sister and cries out in "
                            "maternal panic, begging you not to treat a four-year-old child as an expendable "
                            "assassin inside the Emperor's tent."
                        ),
                        "next": "b1_a11_e07",
                    },
                    {
                        "text": (
                            "Touching Alia's fearless courage reveals a chilling stain at its rim—she relishes "
                            "the coming slaughter in the Baron's face with an ancient glee far older than "
                            "an Atreides child."
                        ),
                        "next": "b1_a11_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a06_e24",
        "title": "The Black-and-Green Banner Unfurled",
        "prose": (
            "Above the wind-scoured ledge outside Sietch Tabr, the sun bleeds copper through gathering "
            "Coriolis haze. Before you stand Stilgar with Tabr's assembled naibs, Gurney Halleck with "
            "his reunited Atreides veterans, Chani holding her drawn crysknife, and Reverend Mother "
            "Jessica wrapped in black aba. Beneath the rock, Family Atomics crates wait on sand-sleds. "
            "The guerrilla war is over; the storm that breaks the Imperium waits on your word."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Raise the Atreides hawk banner beside the Fremen makers' hooks and summon the Council of the Naibs.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "A thunderous roar rolls off the limestone cliffs as ten thousand desert throats "
                            "hail Muad'Dib. Stilgar lifts his maker hooks skyward while Gurney salutes the "
                            "green-and-black cloth unfurling into storm wind."
                        ),
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": (
                            "Two southern elders exchange worried glances at the off-world hawk flying above "
                            "sacred sietch stone, wondering quietly whether desert freedom is marching to rescue "
                            "Arrakis or conquer a duke's throne."
                        ),
                        "next": "b1_a11_e01",
                    },
                    {
                        "text": (
                            "As the banner snaps taut in the rising gale, Jessica turns her hood toward the "
                            "horizon—knowing the Bene Gesserit Missionaria Protectiva just handed the galaxy "
                            "a master it cannot recall."
                        ),
                        "next": "b1_a11_e02",
                    },
                ],
            },
            {
                "text": "Bind every Naib by solemn water-oath to stop at Arrakeen's freedom and forbid off-world crusades.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani steps squarely to your shoulder, adding her sayyadina seal to the oath of "
                            "restraint. Stilgar swears solemnly by Tabr's cisterns to fight for Dune's liberty "
                            "rather than galactic plunder."
                        ),
                        "next": "b1_a11_e01",
                    },
                    {
                        "text": (
                            "Young Fedaykin zealots lower their eyes in silent defiance rather than echoing the "
                            "limit; their faces already glow with the conviction that Muad'Dib's light must "
                            "cleanse every unwashed star."
                        ),
                        "next": "b1_a11_e02",
                    },
                    {
                        "text": (
                            "Even as the naibs swear your limiting vow, a chill runs through your prescient bones: "
                            "oaths spoken before victory crumble swiftly when victorious warriors taste the wealth "
                            "of an entire Imperium."
                        ),
                        "next": "b1_a11_e08",
                    },
                ],
            },
            {
                "text": "Issue crisp Mentat timetables for breaking the Shield Wall so discipline governs the storm from the first blast.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Gurney Halleck breaks into a fierce warrior's grin as clean logistics replace raw "
                            "ecstasy. Sappers, sandriders, and decoy flanks lock into clockwork precision beneath "
                            "the darkening sky."
                        ),
                        "next": "b1_a11_e02",
                    },
                    {
                        "text": (
                            "Several ecstatic Fedaykin leaders chafe under strict imperial-style timetables, "
                            "complaining that rigid countdowns disrespect the unpredictable grace of Shai-Hulud "
                            "and the living wind."
                        ),
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": (
                            "Your exact timing turns desert tribesmen into the deadliest army in known space—a "
                            "precision instrument so effective that Emperor Shaddam's vaunted Sardaukar will break "
                            "before sunrise."
                        ),
                        "next": "b1_a11_e01",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Speak with the unified gravity of ten thousand ancestors so every faction bends to one terrible purpose.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Your voice carries the weight of drowned seas and ancient deserts alike. Stilgar, "
                            "Gurney, Chani, and Jessica all fall hushed as history itself seems to step forward "
                            "onto the Shield Wall ridge."
                        ),
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": (
                            "For one dizzying second, too many dead kings crowd behind your tongue, sharpening "
                            "your cadence into an imperial decree that makes Chani catch her breath in sudden "
                            "fear for Usul."
                        ),
                        "next": "b1_a11_e02",
                    },
                    {
                        "text": (
                            "Every rival tribe bows as one body before your awakening—and deep within the chorus "
                            "of memory you sense a distant unborn child's shadow waiting to inherit whatever "
                            "mercy you cannot summon."
                        ),
                        "next": "b1_a11_e01",
                    },
                ],
            },
        ],
    },
]

