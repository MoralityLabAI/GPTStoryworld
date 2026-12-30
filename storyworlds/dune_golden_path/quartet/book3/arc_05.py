"""Book III (Children of Dune) · Arc 05: Smashing Alia's Qanats, The Blind Preacher in the Erg, and Gurney's Awe.

24 bespoke SweepWeave 0.1.9 encounters (b3_a05_e01 .. b3_a05_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b3_a05_e01",
        "title": "The Skin of Living Cilia",
        "prose": (
            "\"To step beyond the human shell is to trade the mercy of fatigue for a hunger measured in millennia.\" "
            "—from The Dune Chronicles by Harq al-Ada. "
            "First light spills over the basalt rim of Fondak as you launch yourself off the sheer ledge, no longer a fragile nine-year-old boy. "
            "Living sandtrout interlock across your limbs in a pearl-gray sheath, sealing every pore and turning your muscles into coiled desert springs. "
            "Far below across the bleached flats glints the pale silver ribbon of Alia's northernmost catchment qanat, drinking the dry wind."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Drop straight down the cliff face and test the sandtrout membrane against blistering descent velocity.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cilia flex across your shins as you hit the scree at fifty kilometers an hour without bruising, rising in an effortless stride while distant Fremen scouts freeze in disbelief.",
                        "next": "b3_a05_e09",
                    },
                    {
                        "text": "Your reckless plunge loosens a torrent of shale that betrays your vector to ridge lookouts, forcing you to burn precious momentum dodging an erratic stun-dart from above.",
                        "next": "b3_a05_e10",
                    },
                    {
                        "text": "Mid-leap you realize the sandtrout skin anticipates impact milliseconds before your conscious brain decides, proving your body now obeys desert chemistry as much as Atreides will.",
                        "next": "b3_a05_e11",
                    },
                ],
            },
            {
                "text": "Pause on the rimrock to mourn the mortal boy who entered Jacurutu before beginning the raid.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Harum and your father's quiet echo grant you one clean breath of human grief, anchoring your ego so the pearl-gray armor serves a sovereign mind rather than swallowing it.",
                        "next": "b3_a05_e10",
                    },
                    {
                        "text": "Lingering on the skyline draws an angry burst of dust from Jacurutu pursuers scrambling across the pass, mocking your sentimentality while the canal pumps keep humming below.",
                        "next": "b3_a05_e11",
                    },
                    {
                        "text": "As you grieve your lost boyhood, you notice no tears escape the sealed corners of your eyes, confirming the membrane has already claimed even the water of sorrow.",
                        "next": "b3_a05_e09",
                    },
                ],
            },
            {
                "text": "Trace the water-lines across the basin first to identify the ecological throat of Alia's greening.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your gaze locks onto three feeder conduits starving the southern sandworm nurseries, mapping a single devastating sprint that will desiccate fifty square kilometers before noon.",
                        "next": "b3_a05_e11",
                    },
                    {
                        "text": "Cold hydraulic calculus slows your descent just long enough for Regency signal mirrors to flash along the escarpment, warning the sluice guards that an intruder crosses the red erg.",
                        "next": "b3_a05_e09",
                    },
                    {
                        "text": "Mapping the ditches reveals Liet-Kynes's old blueprints distorted into aristocratic pleasure-gardens, showing Alia's stewards hoard water for prestige while calling it Fremen destiny.",
                        "next": "b3_a05_e10",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Harmonize your pulse with the interlocking sandtrout and glide down the slipface like a living dune-wave.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sand parts beneath your soles in a hushed silver wake as you surge toward the qanat unseen, every cell singing with the ancient symbiosis of Shai-Hulud's larval children.",
                        "next": "b3_a05_e09",
                    },
                    {
                        "text": "The intoxicating rush of sandtrout speed nearly drags your thoughts into purely instinctual hunger for moisture, forcing you to wrench your gaze back from the tempting gleam of open water.",
                        "next": "b3_a05_e11",
                    },
                    {
                        "text": "Gliding in silent unity with the membrane wakes a faint sympathetic thrum from deep beneath the salt pan, telling you an ancient Maker senses the new skin you wear.",
                        "next": "b3_a05_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e02",
        "title": "Breach at the First Qanat Sluice",
        "prose": (
            "You strike the valley floor like a heat-mirage given weight, skimming beside concrete irrigation banks bordered with pale tamarisk saplings and damp clover. "
            "Alia's bronze sluicegate hums under high pressure, feeding moisture straight out of ancient sietch cisterns into new suburban date groves. "
            "Two Regency water-guards lounge beneath a canvas awning with las-carbines slung loosely across their knees, blinking blindly into the dust plume racing toward their valves."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Shatter the bronze master-wheel bare-handed and vent the pressurized channel straight into the burning flats.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cast bronze snaps under your armored fingers like brittle salt-crust, loosing a roaring white fountain that vaporizes into thirsty air before the stunned guards can unclip their carbines.",
                        "next": "b3_a05_e10",
                    },
                    {
                        "text": "The bursting main hurls cold spray across your chest, sending the sandtrout membrane into a brief stinging convulsion that lets one panicked guard fire a wild las-beam past your shoulder.",
                        "next": "b3_a05_e11",
                    },
                    {
                        "text": "As the shattered sluice drains the canal dry, you notice Imperial CHOAM seal-stamps cast inside the bronze casing, exposing off-world water speculators profiting behind Alia's green paradise.",
                        "next": "b3_a05_e12",
                    },
                ],
            },
            {
                "text": "Disarm the lounging guards first without shedding their water, then force them to watch the ditch die.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Both carbines clatter bent into the grit before either sentry completes a heartbeat, leaving them trembling on their knees to carry word back to Arrakeen that a living ghost broke the locks.",
                        "next": "b3_a05_e11",
                    },
                    {
                        "text": "Sparing the wardens allows the elder officer to kick a hidden alarm-chime beneath his stool, alerting the next aqueduct station downrange while you pry open the concrete spillway.",
                        "next": "b3_a05_e12",
                    },
                    {
                        "text": "Staring into the older guard's terrified blue eyes, you recognize a former Sietch Tabr Fedaykin reduced to babysitting turnip ditches, his humiliation speaking louder than any sermon against Alia.",
                        "next": "b3_a05_e10",
                    },
                ],
            },
            {
                "text": "Sabotage the buried distribution junction so the collapse spreads silently across three neighboring canals.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "One surgical blow cracks the subterranean pressure baffle, triggering a chain of hydraulic back-surges that ruptures three miles of Regency piping without wasting a drop on your skin.",
                        "next": "b3_a05_e12",
                    },
                    {
                        "text": "The delayed collapse leaves the surface canal intact for ten critical minutes, letting Alia's local clerk assume mechanical failure rather than recognizing a deliberate war against her greening.",
                        "next": "b3_a05_e10",
                    },
                    {
                        "text": "Digging beside the buried pipe uncovers smuggled Ixian moisture-sensors wired directly to Alia's Temple office, confirming her priests track every missing liter with paranoid precision.",
                        "next": "b3_a05_e11",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Blink between the guards at superhuman velocity, shearing both locks and vanishing before dust settles.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "You move inside the blind gap of human perception, collapsing masonry and wrenching steel valves apart so swiftly the terrified sentries swear the desert wind itself tore the sluice to splinters.",
                        "next": "b3_a05_e10",
                    },
                    {
                        "text": "Pushing prana-bindu velocity atop sandtrout strength heats your blood to a feverish hum, forcing you to slow behind a dune crest before overheating your own human marrow.",
                        "next": "b3_a05_e12",
                    },
                    {
                        "text": "Frozen mid-motion beside the younger guard, you spot a hidden Bene Gesserit cipher pinned beneath his collar—proof Lady Jessica's eyes already watch Alia's northern waterworks.",
                        "next": "b3_a05_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e03",
        "title": "The Drowning of the Tamarisk Terraces",
        "prose": (
            "Broken stone spills silver water over sun-cracked gypsum terraces, hissing into shimmering vapor before it can soak the roots of Alia's imported orchard rows. "
            "On the mud-brick watchtower above the settlement, panicked water-stewards hammer bronze alarm gongs while children point at your blurred silhouette vaulting six meters across the dry gully. "
            "These villagers traded stillsuits for damp cotton robes and now scream that the desert itself has returned to collect an unpaid debt."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Climb the village cistern wall and crack the ornamental fountain feeding the headman's shaded courtyard.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Plaster and tile burst outward under one palm strike, sending stolen luxury water evaporating across bare bedrock while watching elders bow their heads in grim Fremen shame.",
                        "next": "b3_a05_e11",
                    },
                    {
                        "text": "Enraged townsfolk hurl stones and boiling kettle-water from the rooftops, forcing you to bound away across the ridge as their terror hardens into bitter hatred of all wild desert tribes.",
                        "next": "b3_a05_e12",
                    },
                    {
                        "text": "Cracking the fountain exposes a secret cistern of distilled water rings hoarded beneath the headman's tiles, sparking an immediate village riot against Alia's corrupt tax collector.",
                        "next": "b3_a05_e13",
                    },
                ],
            },
            {
                "text": "Leave the drinking wells untouched and ruin only the broad open evaporation channels choking the dunes.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You shear open the irrigation flumes while sparing every covered household seal, teaching the settlement that the Golden Path hunts ecological folly rather than starving innocent children.",
                        "next": "b3_a05_e12",
                    },
                    {
                        "text": "The headman mistakes your restraint for weakness, shouting for Regency militia to pursue you into the canyon while crews rush to patch the narrower earthen berms with clay.",
                        "next": "b3_a05_e13",
                    },
                    {
                        "text": "Even as you spare the drinking cistern, an old blind grandmother whispers 'Muad'Dib's son' from a doorway, recognizing Atreides mercy inside a demon's silhouette.",
                        "next": "b3_a05_e11",
                    },
                ],
            },
            {
                "text": "Pause atop the gong-tower long enough to hurl an old Fremen curse against soft water-wasters.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your ringing child-voice carries the resonance of ancient Naibs across the roofs, freezing the bell-ringers mid-stroke and seeding legend that the dunes have awakened a furious judge.",
                        "next": "b3_a05_e13",
                    },
                    {
                        "text": "Exposing your bare face in bright sun lets sharp-eyed Temple scribes sketch the unmistakable Atreides aquiline nose, handing Alia dangerous evidence that her nephew still breathes.",
                        "next": "b3_a05_e11",
                    },
                    {
                        "text": "Half the villagers drop to their knees praising Shai-Hulud while the other half bolt inside their doors, showing how swiftly fear turns ecological ruin into a fresh religious mania.",
                        "next": "b3_a05_e12",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Collapse the wind-facing retention dike so encroaching erg sand buries the terrace roots before dusk.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Reading the afternoon thermal drift like a master of the bled, you notch the windward wall so golden dunes pour smoothly over damp loam, reclaiming the basin for future Makers.",
                        "next": "b3_a05_e11",
                    },
                    {
                        "text": "The sudden dune-slide buries a caravan cart half-loaded with spice-cloth, drawing fierce curses from independent desert traders who blame you for their ruined livelihood.",
                        "next": "b3_a05_e13",
                    },
                    {
                        "text": "Beneath the crumbling dike you uncover desiccated sandtrout shells poisoned by damp alkaline runoff, grim proof of how near Arrakis stood to losing its living spice cycle forever.",
                        "next": "b3_a05_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e04",
        "title": "Wind-Traps of the Broken Sietch",
        "prose": (
            "Along the knife-back of a red sandstone ridge, twenty tall ceramic wind-traps thrum like hollow organ pipes, milking humid morning air for Alia's tax-collectors. "
            "Beneath the shaded collector vents, bitter Fremen calligraphy scratched with crysknife tips curses the museum-fremen who forget the stillsuit oath. "
            "You balance lightly on the central condenser spire while a Regency reconnaissance ornithopter circles three kilometers away, its polished canopy flashing against rising heat haze."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Vault from spire to spire shearing the intake baffles so the entire ridge array falls silent.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ceramic blades snap cleanly in a cascading musical clatter down the ridge, silencing the hum before the patrolling thopter turns back to investigate the sudden hush.",
                        "next": "b3_a05_e12",
                    },
                    {
                        "text": "Flying shards glint brightly in high sun, drawing the ornithopter pilot straight toward your ridge and forcing you into a punishing sprint through razor-edged lava boulders.",
                        "next": "b3_a05_e13",
                    },
                    {
                        "text": "Inside the shattered main baffle you find a dead-drop micro-scroll signed with Duncan Idaho's private mark, proving your old swordmaster is already plotting sedition along these heights.",
                        "next": "b3_a05_e14",
                    },
                ],
            },
            {
                "text": "Reverse the subterranean valves to divert the ridge's collected water back into forgotten rebel sietch caches.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Rusted brass gates groan open as stolen moisture pours back into deep rock reservoirs, quietly arming Stilgar's loyal desert tribes without feeding a single green Regency pasture.",
                        "next": "b3_a05_e13",
                    },
                    {
                        "text": "Wrestling the corroded underground manifold costs crucial minutes, leaving crisp footprints in damp dust that Regency trackers will soon measure and whisper about in terror.",
                        "next": "b3_a05_e14",
                    },
                    {
                        "text": "Opening the ancient sietch pipe stirs a stale whiff of incense from a sealed burial alcove, reminding you how many dead Fremen bought this water before Alia squandered it on lawns.",
                        "next": "b3_a05_e12",
                    },
                ],
            },
            {
                "text": "Wait motionless beside the scratched graffiti until the circling thopter passes, studying Alia's patrol timings.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pressing your gray-sheathed body flat against sandstone, you map the exact fourteen-minute blind gap between sweeps and slip away unseen with a complete Regency watch schedule.",
                        "next": "b3_a05_e14",
                    },
                    {
                        "text": "Your patience preserves the ridge traps intact for another day, letting Alia's pumps draw thousands more liters out of the southern sky while you conserve your strike.",
                        "next": "b3_a05_e12",
                    },
                    {
                        "text": "Reading the patrol pattern reveals the pilots fly wider arcs around Shuloch than orders permit, whispering that even Alia's own airmen fear the blind Preacher's southern sanctuary.",
                        "next": "b3_a05_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e05",
        "title": "The Qizarate Aqueduct Garrison",
        "prose": (
            "\"When priests guard the water-valves, every drought becomes a sermon and every broken lock becomes heresy.\" "
            "—from The Stolen Journals of Leto II. "
            "Where three broad qanats join to feed Arrakeen's estate belt, Qizarate guards in green-and-gold robes man concrete pillboxes mounted with heavy lasgun tripods. "
            "Banner silk bearing St. Alia's silver blade snaps above the pumping heart while priests log water-tithes on ivory slates. "
            "Inside your skull, ancient ancestors hiss at the smug laughter echoing from the garrison veranda—a cadence too close to Baron Harkonnen's."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Rush the pumping nexus head-on before the lasgunners can calibrate their tripods on a moving blur.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You weave beneath sweeping red beams and smash the central turbine housing into jagged scrap, leaving Qizarate gunners clutching empty tripods in a cloud of scalding steam.",
                        "next": "b3_a05_e13",
                    },
                    {
                        "text": "A grazing lasgun pulse scorches the outer sandtrout layer across your ribs, stinging fiercely as you roll behind a concrete pier and retreat through blinding steam.",
                        "next": "b3_a05_e14",
                    },
                    {
                        "text": "Cracking the turbine vault spills hidden crates of Giedi Prime spice-liquor meant for Alia's favored priests, confirming how deeply Harkonnen decadence rots the Regency's marrow.",
                        "next": "b3_a05_e15",
                    },
                ],
            },
            {
                "text": "Trigger a sand-avalanche from the overhanging escarpment to choke all three intake conduits simultaneously.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three deliberate kicks shear a balanced sandstone shelf, sending ten thousand tons of dry grit roaring into the junction without spilling a single drop of Qizarate blood.",
                        "next": "b3_a05_e14",
                    },
                    {
                        "text": "The dust cloud blinds the garrison only briefly before heavy blowers roar online, letting surviving priests radio Arrakeen that an unknown saboteur struck with superhuman leverage.",
                        "next": "b3_a05_e15",
                    },
                    {
                        "text": "Watching the priests flee their flooded prayer-hall before grabbing their sacred scrolls exposes their hollow piety, leaving the Fremen laborers laughing quietly in the settling dust.",
                        "next": "b3_a05_e13",
                    },
                ],
            },
            {
                "text": "Slip into the shadowed clerk's gallery and forge emergency purge commands across the priests' telemetry slates.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Using Alia's own administrative ciphers lifted from childhood memory, you order every downstream valve dumped wide, turning the Regency's bureaucracy into the executioner of its own canals.",
                        "next": "b3_a05_e15",
                    },
                    {
                        "text": "A keen-eyed priest catches the faint shimmer of sandtrout scales at your cuff, shrieking 'Abomination!' as bells clang and armored doors slam down across the sluice gallery.",
                        "next": "b3_a05_e13",
                    },
                    {
                        "text": "Scrolling through the telemetry reveals Javid's private signature diverting thirty percent of the station's water toward secret temple pleasure-baths, sharpening your dossier against Alia's court.",
                        "next": "b3_a05_e14",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Step along the exact thread where every tripod jams and shatter the junction in three uncontested blows.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Following a crystalline half-second glimpse, you time your sprint to a power-capacitor drop, felling all three sluice gates cleanly while bewildered gunners pull dead triggers.",
                        "next": "b3_a05_e13",
                    },
                    {
                        "text": "Leaning hard into prescience makes the next ten minutes feel suffocatingly scripted, reminding you with a cold shudder how easily oracle-sight turns its master into a prisoner.",
                        "next": "b3_a05_e15",
                    },
                    {
                        "text": "Inside the vision's periphery flashes an unsettling smudge of blankness far south in the deep erg—telling you the blind Preacher's own prescience now tangles against yours.",
                        "next": "b3_a05_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e06",
        "title": "Outrunning the Ornithopter Wing",
        "prose": (
            "Three sleek Regency strike-thopters drop out of the midday sun with feathered metallic wings thrumming like enraged hornets. "
            "They sweep low across the blinding gypsum salt pan, trying to box you between scorching alkali crust and a wall of converging stun-nets. "
            "Every muscle encased in living sandtrout sings with outrageous torque; your bare strides eat four meters of scorched salt at a bound while hot turbine wash whips dust into golden cyclones behind your heels."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Sprint straight into the open salt flat and break the pilots' morale by simply outrunning their machines.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "At eighty kilometers an hour your tiny hooded frame pulls steadily ahead of full-throttle pursuit craft, leaving shaken pilots muttering prayers into open comm channels all the way to Arrakeen.",
                        "next": "b3_a05_e14",
                    },
                    {
                        "text": "Maintaining flat-out speed across open glare lets the highest spotter log clear high-magnification optics of your gait, giving Lady Jessica's analysts terrifying telemetry on your transformation.",
                        "next": "b3_a05_e15",
                    },
                    {
                        "text": "Even as you leave the thopters trailing in salt-dust, a hollow ache settles behind your ribs—no human friend will ever run beside you at this pace again.",
                        "next": "b3_a05_e16",
                    },
                ],
            },
            {
                "text": "Lure the lead thopter down into a blinding alkali dust-devil and vanish inside the storm's shadow.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alkali grit chokes the lead craft's wing-joints while your sealed sandtrout nostrils breathe clean recycled air, letting you slip southward without leaving a single clear image.",
                        "next": "b3_a05_e15",
                    },
                    {
                        "text": "The sudden vortex flips the flanker hard enough to shear a tail-vane, risking the pilot's life and staining your silent raid with wreckage Alia's priests will brand demonic murder.",
                        "next": "b3_a05_e16",
                    },
                    {
                        "text": "Listening on the wind as the coughing pilots pull upward, you catch one swearing the runner used Duncan Idaho's old knife-feint rhythm to break target lock.",
                        "next": "b3_a05_e14",
                    },
                ],
            },
            {
                "text": "Bound vertically up a vertical basalt chimney where fixed wings cannot follow and drop stones on their sensors.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three spring-loaded kicks carry you fifty meters up sheer volcanic rock, where a single well-aimed shale shard shatters the lead scanner pod and sends the wing banking home.",
                        "next": "b3_a05_e16",
                    },
                    {
                        "text": "The wing commander retaliates by firing blinding flare-canisters into the chimney, smoking you out toward the western dunes and delaying your march toward the deep erg.",
                        "next": "b3_a05_e14",
                    },
                    {
                        "text": "Crouched high in the rock cleft, you notice the third thopter intentionally holds its fire—its pilot flashes an ancient Atreides hawk salute with his wingtips before peeling away.",
                        "next": "b3_a05_e15",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Vault directly onto the lead thopter's dorsal carapace, rip free its recorder crystal, and leap clear.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "You soar ten meters off a salt hummock, land silently atop beating metal wings, pluck the spy-crystal bare-handed, and rebound before the screaming copilot can even unholster a maula pistol.",
                        "next": "b3_a05_e14",
                    },
                    {
                        "text": "The violent leap twists a tendon beneath the sandtrout film, reminding you that while your exterior is invincible, the nine-year-old bone underneath still pays a price for hubris.",
                        "next": "b3_a05_e16",
                    },
                    {
                        "text": "Inspecting the stolen crystal later reveals the thopter was not tasked by Alia at all, but chartered by Gurney Halleck's smuggler scouts hunting your trail.",
                        "next": "b3_a05_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e07",
        "title": "Rumors of the Demon of the Dunes",
        "prose": (
            "Purple twilight cools a collapsed masonry cistern where wet mud already crusts back into pale salt. "
            "Crouched motionless behind a broken archway, you overhear two scarred Fedaykin veterans inspecting the sheared bronze locks by lantern glow. "
            "They speak in hushed Chakobsa of a Demon of the Dunes who leaps canyon walls and tears steel apart bare-handed, arguing fiercely over whether Shai-Hulud has sent an avenger—or whether Alia's court lies about Leto Atreides's death."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Stay completely invisible in shadow and listen to learn how far Stilgar's doubts have spread.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The veterans reveal Stilgar still shelters Ghanima and Princess Irulan in Sietch Tabr's deep galleries, torn raw between his water-oath to Alia and his love for Muad'Dib's children.",
                        "next": "b3_a05_e15",
                    },
                    {
                        "text": "Shifting your boot scrapes a single pebble across dried mortar, sending both veterans spinning with drawn crysknives and forcing you to melt backward before they finish their report.",
                        "next": "b3_a05_e16",
                    },
                    {
                        "text": "Their quiet reverence for Irulan's fierce protection of Ghanima surprises your ancestral memories, proving the Corrino princess has become an unexpected pillar of House Atreides.",
                        "next": "b3_a05_e09",
                    },
                ],
            },
            {
                "text": "Toss a bent bronze valve-pin at their feet and whisper Stilgar's old sietch password from the dark.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Both scarred warriors drop to one knee without turning their lantern toward your face, swearing to carry word directly to Naib Stilgar that the desert still keeps an Atreides heir.",
                        "next": "b3_a05_e16",
                    },
                    {
                        "text": "The younger Fedaykin panics at the disembodied child-voice and cries out that an evil djinn mocks the dead twin, souring the rumor before his companion can hush him.",
                        "next": "b3_a05_e09",
                    },
                    {
                        "text": "As they pocket the twisted bronze token, the elder murmurs that the blind Preacher spoke of this very night in Arrakeen's market three days ago, tightening the net between you and your father.",
                        "next": "b3_a05_e15",
                    },
                ],
            },
            {
                "text": "Step briefly into the lantern's edge so they witness the living sandtrout sheath and spread terror among Alia's priests.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The lantern catches pearl-gray cilia rippling across your forearms like liquid dunes; the veterans stagger backward in awe, ready to ignite desert rebellion across ten sietches by sunrise.",
                        "next": "b3_a05_e09",
                    },
                    {
                        "text": "Horror eclipses devotion in their wide eyes—seeing a boy clad in worm-flesh makes them recoil from you as an uncanny monster rather than Muad'Dib's legitimate son.",
                        "next": "b3_a05_e15",
                    },
                    {
                        "text": "Watching fear replace simple loyalty in a veteran Fedaykin's gaze gives you your first cold taste of the three-thousand-year isolation awaiting the Tyrant of the Golden Path.",
                        "next": "b3_a05_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e08",
        "title": "The Dying Ring of the Last Worms",
        "prose": (
            "South of the final broken qanat, damp earth surrenders at last to pure quartz sand glowing violet under the first moon. "
            "Kneeling alone, you press a sandtrout-sheathed palm into the cool crest and listen through twenty meters of shifting grain. "
            "Far below moves the sluggish, arrhythmic tremor of an ancient Shai-Hulud retreating ever deeper into the dry southern bled, driven back by Alia's creeping humidity while wild spice blows grow rarer every season."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Commit fully to starving Alia's ecological dream until the wild dunes reclaim the northern basins.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The old worm's distant rumble answers your palm like a solemn oath; you accept that Liet-Kynes's green dream must pause for three millennia if spice and humanity are to survive.",
                        "next": "b3_a05_e16",
                    },
                    {
                        "text": "Inside Other Memory, Chani's fierce grief protests the death of every tender tree your mother's generation planted, scraping guilt against your iron ecological resolve.",
                        "next": "b3_a05_e09",
                    },
                    {
                        "text": "Even as you swear to preserve the desert, your deeper vision reveals a harder irony: one day your own body will shrink the great erg down to a single walled Sareer.",
                        "next": "b3_a05_e10",
                    },
                ],
            },
            {
                "text": "Seek a narrow ecological truce that preserves both shaded southern oases and a wild sandworm sanctuary.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You calculate wind-barrier corridors that spare Fremen family gardens while sealing the deep erg against creeping humidity, tempering hard necessity with a measure of mercy.",
                        "next": "b3_a05_e09",
                    },
                    {
                        "text": "Every hydraulic model collapses within two centuries: half-measures let moisture leach through the bedrock anyway, condemning the remaining Makers to slow chemical suffocation.",
                        "next": "b3_a05_e10",
                    },
                    {
                        "text": "Studying the retreating moisture line reminds you that the Spacing Guild secretly fears this exact extinction yet lacks the courage to challenge Alia's priests openly.",
                        "next": "b3_a05_e16",
                    },
                ],
            },
            {
                "text": "Follow the retreating worm's compass bearing straight into the deep erg where the blind Preacher walks.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Where Shai-Hulud still endures, old Fremen truth survives; you rise into an easy sand-gliding lope aimed directly toward the southern ridges beyond Shuloch.",
                        "next": "b3_a05_e10",
                    },
                    {
                        "text": "A sudden prescient migraine blurs the horizon as your trail approaches another oracle's shadow, forcing you to navigate by cold starlight and raw desert craft.",
                        "next": "b3_a05_e16",
                    },
                    {
                        "text": "Tracking the ancient Maker teaches you that the Preacher chooses the exact same dying perimeter—your father still clings to the last unspoiled horizon of his lost desert.",
                        "next": "b3_a05_e09",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your sight forward across three millennia to see the last living worm holding Arrakis's memory.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "A blinding flash reveals green plains surrounding one walled desert and a colossal worm-king carrying humanity's pearls of awareness—confirming every broken qanat tonight is necessary prologue.",
                        "next": "b3_a05_e16",
                    },
                    {
                        "text": "The staggering weight of thirty-five centuries presses down on your boyish spine until your knees buckle in the sand, nearly fracturing Harum's fragile inner peace.",
                        "next": "b3_a05_e10",
                    },
                    {
                        "text": "Within that far horizon shines a dazzling blind spot where a future Atreides daughter vanishes completely from oracle sight, filling your cold chest with sudden unexpected joy.",
                        "next": "b3_a05_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e09",
        "title": "Footprints Beyond the Shuloch Rim",
        "prose": (
            "\"Do not hunt a blind man in the deep dunes unless you are ready to look upon the wreckage of your own prophecies.\" "
            "—from Collected Sermons of the Preacher. "
            "Far south of the last damp basin, where wind-combed barchans roll untouched toward the polar sink, you catch the solitary rhythm of two walkers crossing a moonlit crest. "
            "A lean, fierce Fremen boy guides an older man clad in sun-bleached rags whose unhurried stride reads every shifting ridge without eyes—Assan Tariq leading the blind Preacher out of Shuloch."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Match their broken desert rhythm silently from the leeward slipface until the blind man senses your cadence.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three strides later the Preacher freezes and raises a scarred palm to hush Assan Tariq, murmuring in unmistakable Atreides cadence that only one living footstep moves with such terrible lightness.",
                        "next": "b3_a05_e17",
                    },
                    {
                        "text": "Assan Tariq spots your hooded outline first and whips out a bone-white crysknife, hissing fiercely that Jacurutu's assassins will bleed into the erg before touching his master.",
                        "next": "b3_a05_e18",
                    },
                    {
                        "text": "Studying the blind man's faint limp reveals he no longer rides prescient memory to guide every step—he walks genuinely blind now, trusting a boy's arm over shattered visions.",
                        "next": "b3_a05_e19",
                    },
                ],
            },
            {
                "text": "Call out across the wind in ancient Sietch Tabr greeting, naming yourself without hiding your face.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The desert greeting hits the Preacher like a desert gale; his bowed shoulders straighten with long-buried imperial grace as he turns his hollow face squarely toward his son.",
                        "next": "b3_a05_e18",
                    },
                    {
                        "text": "Your clear voice rattles Assan Tariq so badly he drags the Preacher behind a sandstone spur, suspecting an Imperial Face Dancer sent by Alia to mimic dead voices.",
                        "next": "b3_a05_e19",
                    },
                    {
                        "text": "Even from forty paces you catch the Preacher's lips silently framing Chani's secret pet name for you, betraying the fierce human longing hidden beneath his bitter prophetic rags.",
                        "next": "b3_a05_e17",
                    },
                ],
            },
            {
                "text": "Circle downwind first to verify whether Shuloch's renegade guards trail the Preacher through the dunes.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sweep clears every crest within two kilometers, confirming the blind man slipped his Jacurutu keepers cleanly and waits here specifically to force an unguarded reckoning.",
                        "next": "b3_a05_e19",
                    },
                    {
                        "text": "Circling wide lets wind erase half their tracks, costing you precious cool twilight while the Preacher reaches deeper sandstone shelter where his young guide holds higher ground.",
                        "next": "b3_a05_e17",
                    },
                    {
                        "text": "Downwind of their camp you catch the faint medicinal scent of raw spice-tea laced with sedative herbs—proof the Jacurutu elders have been keeping your father half-drugged between sermons.",
                        "next": "b3_a05_e18",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Glide across the crest without disturbing a grain and kneel directly in the Preacher's path.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "You materialize out of unbroken wind-ripples like Shai-Hulud's own emissary; Assan Tariq drops his blade in hushed awe while the Preacher exhales a broken sigh of recognition.",
                        "next": "b3_a05_e17",
                    },
                    {
                        "text": "Appearing silently beneath his nose triggers Paul's old Weirding reflex, swinging a knotted desert staff hard enough to crack stone before your armored forearm catches it motionless.",
                        "next": "b3_a05_e19",
                    },
                    {
                        "text": "Feeling the weightless balance of your kneeling frame, the blind man whispers that the desert has finally bred a child whom even the dunes cannot distinguish from their own skin.",
                        "next": "b3_a05_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e10",
        "title": "The Hollow Eyes of Muad'Dib",
        "prose": (
            "Beneath a wind-scooped arch of ochre sandstone, the blind Preacher lowers his hood and turns seared, eyeless sockets directly toward your heat and breath. "
            "Sun-scoured skin stretches tight over unmistakable Atreides cheekbones, weathered thin by nine years of desert exile, while Assan Tariq grips his crysknife half a pace behind. "
            "Inside your ancestral choir, the living memory of Paul Muad'Dib falls utterly silent, refusing to speak while the flesh-and-blood father stands breathing three paces away."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Speak to him simply as a nine-year-old son who remembers his father only through ghosts and Chani's love.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paul's chin trembles as he lowers his staff, letting nine years of prophetic armor slip for one fragile instant while he asks whether Ghanima still carries her mother's laugh.",
                        "next": "b3_a05_e18",
                    },
                    {
                        "text": "The Preacher hardens his jaw against tenderness, snapping that a boy who carries billions of dead minds inside his skull has no right to counterfeit simple childhood innocence.",
                        "next": "b3_a05_e19",
                    },
                    {
                        "text": "Invoking Chani's name makes Assan Tariq lower his knife in sudden stunned comprehension, realizing the ragged blind heretic he guides is truly the vanished Emperor of the Universe.",
                        "next": "b3_a05_e20",
                    },
                ],
            },
            {
                "text": "Extend your shimmering sandtrout-clad forearm so his blind fingers can read the choice you have already made.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paul's fingertips brush the cool, pulsing cilia and recoil as though burned by cold flame, grasping instantly that you stepped across the threshold he could never bring himself to cross.",
                        "next": "b3_a05_e19",
                    },
                    {
                        "text": "Tearing his hand back, the Preacher cries out that you have surrendered your soul to a monster's carcass, swearing he would rather see you dead in Sietch Tabr than wearing living worm-hide.",
                        "next": "b3_a05_e20",
                    },
                    {
                        "text": "At the touch of his scarred skin, the sandtrout membrane shivers in fierce instinctive recognition—for Paul's blood still carries the latent spice saturation that births the Golden Path.",
                        "next": "b3_a05_e18",
                    },
                ],
            },
            {
                "text": "Demand why Muad'Dib let Alia rot into Abomination while hiding behind desert riddles in Shuloch.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your indictment strikes home without mercy; Paul bows his scarred brow, confessing that stepping into the desert left his sister stranded inside a prison of voices he dared not confront.",
                        "next": "b3_a05_e20",
                    },
                    {
                        "text": "Anger flashes across the Preacher's gaunt face as he reminds you that he walked blind into Shai-Hulud expecting clean death, only to be dragged back alive by Jacurutu's greedy exiles.",
                        "next": "b3_a05_e18",
                    },
                    {
                        "text": "Pressing him on Alia draws out a sharp confession: Paul already knows Baron Vladimir Harkonnen holds her helm, and he means to strip the mask off before all Arrakeen.",
                        "next": "b3_a05_e19",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Quiet the ancestral swarm and let Chani's clearest memory speak a single tender phrase through your lips.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hearing Sihaya's private dusk-blessing held in disciplined harmony rather than Abomination's frenzy brings Paul to his knees, proving your inner council governs rather than consumes you.",
                        "next": "b3_a05_e18",
                    },
                    {
                        "text": "The raw ache of Chani's voice nearly shatters Paul's composure into bitter rage, making him thrust you back and swear never to forgive the oracle that stole her breath.",
                        "next": "b3_a05_e20",
                    },
                    {
                        "text": "Even as Paul weeps without eyes, you feel Harum gently steady the inner doorway—warning you never to invite the dead too close to the front of your skull again.",
                        "next": "b3_a05_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e11",
        "title": "Son of the Unseen Vision",
        "prose": (
            "\"You smell of raw spice-essence and living sandtrout,\" the Preacher breathes, his scarred hand hovering an inch above your chest as though measuring a fever. "
            "In the quiet hollow, wind rasps across dry quartz while Paul Muad'Dib confronts the exact metamorphosis that once drove him screaming out of his own trance. "
            "He demands to know whether any shred of Leto Atreides remains beneath the pearl-gray membrane, or whether the desert has already swallowed his only son."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Explain how Harum's ancient council forged a treaty inside you, keeping Abomination locked out forever.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paul listens intently to the balanced stillness in your breathing, slowly nodding as he realizes you solved the pre-born terror that broke both Alia and the Sisterhood's breeding plans.",
                        "next": "b3_a05_e19",
                    },
                    {
                        "text": "The Preacher scoffs bitterly at talk of inner treaties, warning that every tyrant begins by believing his own mind is a well-ordered parliament until absolute power rots the chairs.",
                        "next": "b3_a05_e20",
                    },
                    {
                        "text": "Mentioning Harum wakes a startled twitch along Paul's temple—for your father never dared open the male ancestral corridors far enough to hear the ancient Pharaoh who now guards your spine.",
                        "next": "b3_a05_e21",
                    },
                ],
            },
            {
                "text": "Admit frankly that the human boy is already dying so a three-thousand-year shepherd can be born.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your ruthless honesty silences Paul's easy consolations; he bows his head before the chilling magnitude of a nine-year-old who accepts eternal monstrosity with dry eyes.",
                        "next": "b3_a05_e20",
                    },
                    {
                        "text": "Paul seizes your shoulders in a fierce, desperate grip, begging you to tear the sandtrout off while the bond is still young and live a single ordinary human life.",
                        "next": "b3_a05_e21",
                    },
                    {
                        "text": "Watching your father recoil from the truth confirms Jessica's deepest suspicion too—neither grandmother nor father can bear looking directly at the price required to save mankind.",
                        "next": "b3_a05_e19",
                    },
                ],
            },
            {
                "text": "Ask Paul what vision stayed his hand twelve years ago when he first stood before this same crossroads.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "In a hollow whisper, Paul confesses he saw his own flesh hardening into a worm while Chani turned away in horror, choosing a short mortal love over endless lonely dominion.",
                        "next": "b3_a05_e21",
                    },
                    {
                        "text": "Paul refuses to excavate that old wound before Assan Tariq, snapping that a son who shares his blood already knows every cowardice buried in the dead Emperor's heart.",
                        "next": "b3_a05_e19",
                    },
                    {
                        "text": "His guarded answer exposes a crucial blind spot: Paul saw only the monster's shame, never looking past the three-millennia horizon to glimpse the joyful Scattering beyond his tyranny.",
                        "next": "b3_a05_e20",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Interlock your spice-trance briefly with Paul's shattered oracle so both minds view the narrowing funnel together.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "For three heartbeats father and son share one terrible silence across the sand, seeing every branch without the Golden Path pinch down into ash and cold silence.",
                        "next": "b3_a05_e19",
                    },
                    {
                        "text": "Two prescient fields colliding triggers blinding static that drops Assan Tariq to his knees clutching his temples while Paul staggers backward gasping for dry desert air.",
                        "next": "b3_a05_e21",
                    },
                    {
                        "text": "Inside the shared lock you discover Paul still hides a sliver of intact sight—not enough to steer the Imperium, but just enough to find his own chosen death on Alia's steps.",
                        "next": "b3_a05_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e12",
        "title": "The Indictment of Flinching",
        "prose": (
            "Afternoon heat shimmers along the sandstone hollow as debate sharpens into open Atreides war. "
            "The Preacher lifts his scarred hands and cites the sixty-one billion slain under his Jihad banners, swearing no oracle has the moral authority to cage humanity inside an immortal tyrant's fist. "
            "Wind tugs at his ragged cloak while you stand barefoot on blistering rock, knowing that if Paul wins this argument, the human species drifts smoothly toward quiet extinction."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Name his Jihad half-finished and argue that flinching now makes those sixty-one billion deaths utterly meaningless.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paul flinches as though struck by a crysknife; he cannot deny that leaving humanity trapped inside one spice-dependent empire merely postponed the final collapse his Jihad tried to break.",
                        "next": "b3_a05_e20",
                    },
                    {
                        "text": "Your father's voice rises in fierce scorn, condemning the ancient math of tyrants who justify fresh rivers of blood by swearing the last river was not yet deep enough.",
                        "next": "b3_a05_e21",
                    },
                    {
                        "text": "Listening silently in the rock shadow, Assan Tariq shudders—realizing this debate is not about Arrakis at all, but whether all human worlds will be forced to hate one god forever.",
                        "next": "b3_a05_e22",
                    },
                ],
            },
            {
                "text": "Acknowledge the horror of your coming tyranny and swear you accept humanity's eternal hatred without excuse.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Refusing to wrap cruelty in holy slogans disarms the Preacher's finest sermons; Paul grows hushed, recognizing a cold, lucid sacrifice entirely unlike Alia's feverish lust for worship.",
                        "next": "b3_a05_e21",
                    },
                    {
                        "text": "Paul warns that even a tyrant who welcomes hatred soon forgets the taste of mercy, predicting that Duncan Idaho and Stilgar will both break their hearts trying to love what you become.",
                        "next": "b3_a05_e22",
                    },
                    {
                        "text": "Speaking the coming hatred aloud forces a stray pang of Atreides pride to surface—you know Duncan will strike at your shadow across generations, and part of you already thanks him for it.",
                        "next": "b3_a05_e20",
                    },
                ],
            },
            {
                "text": "Challenge Paul to offer any alternative path that breaks single-point prescience without a living predator.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Long wind-filled silence stretches across the hollow; Paul searches every Mentat deduction and ancestral memory he owns and at last lowers his chin, offering no second doorway.",
                        "next": "b3_a05_e22",
                    },
                    {
                        "text": "Paul counters stubbornly that human beings deserve the dignity of choosing their own blind survival—even if that choice leads to ruin—rather than being bred like livestock in a cage.",
                        "next": "b3_a05_e20",
                    },
                    {
                        "text": "Pressing him for alternatives reveals Paul still pins desperate hope on Lady Jessica's Bene Gesserit bargain with Prince Farad'n—a fragile constitutional truce doomed to crumble within two centuries.",
                        "next": "b3_a05_e21",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop your pitch into the resonant harmonic of Duke Leto's command and compel Paul to stop hiding behind guilt.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The pitch slips cleanly past Paul's Bene Gesserit defenses, halting his pacing mid-step and forcing the old Emperor to face the Golden Path without rhetorical armor.",
                        "next": "b3_a05_e20",
                    },
                    {
                        "text": "Instinctive counter-training snaps Paul's jaw shut against compulsion, igniting sudden cold anger that his own son dares wield the Sisterhood's weapon against him in the deep erg.",
                        "next": "b3_a05_e22",
                    },
                    {
                        "text": "Even as the Voice holds him still, Paul's dry whisper cuts back: using compulsion to win a father's blessing proves how swiftly the Tyrant's tools replace human persuasion.",
                        "next": "b3_a05_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e13",
        "title": "Visions of Kralizec in the Dry Sand",
        "prose": (
            "\"Kralizec is not a single battle upon one desert world; it is the long silent twilight when mankind forgets how to surprise its hunters.\" "
            "—from Oral History of Leto II. "
            "Kneeling beside the blind Preacher, you drag one pearl-sheathed finger through warm dust to map the narrowing bottleneck of human time. "
            "Paul knows the shape of the Typhoon Struggle as intimately as his own scars: Ixian thinking-machines and rival oracles hunting a docile, predictable Imperium down to its final star unless you teach humanity to flee."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Describe the Ixian hunter-seekers of Kralizec until Paul confronts the cold extinction waiting beyond mercy.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paul's fingers curl slowly into the warm grains as every suppressed fragment of his own prescience aligns with your sketch, shattering his last comforting illusion that inaction is benign.",
                        "next": "b3_a05_e21",
                    },
                    {
                        "text": "The blind man sweeps his flat palm across your sand diagram, snapping that Ixian nightmares can be smashed by fleets and treaties without enslaving three thousand years of unborn children.",
                        "next": "b3_a05_e22",
                    },
                    {
                        "text": "Even as Paul rejects the diagram, his whispered question about Spacing Guild dependence betrays how clearly he sees the single-planet spice choke already tightening around human necks.",
                        "next": "b3_a05_e23",
                    },
                ],
            },
            {
                "text": "Promise to breed an Atreides line completely invisible to every oracle so no second Muad'Dib can cage mankind.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A strange, fragile wonder softens Paul's wind-scored cheeks; the thought of future descendants free from the curse of prescient sight moves the broken Emperor more than any empire.",
                        "next": "b3_a05_e22",
                    },
                    {
                        "text": "Paul laughs bitterly at the irony of his own son hijacking the Bene Gesserit breeding studbooks, warning that Lady Jessica and Wallach IX will fight that theft with poison and knives.",
                        "next": "b3_a05_e23",
                    },
                    {
                        "text": "Speaking aloud of a future shielded bloodline sets a faint chime ringing across your ancestral corridor—Ghanima's blood, not yours, must carry the seed while you stand barren guard.",
                        "next": "b3_a05_e21",
                    },
                ],
            },
            {
                "text": "Ask why the Guild Navigators and Tleilaxu masters never glimpse Kralizec inside their clouded spice tanks.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paul answers with dry Mentat precision: Guild Steersmen always steer toward safe, narrow corridors, never realizing that choosing eternal safety guarantees one fatal predator eventually traps the herd.",
                        "next": "b3_a05_e23",
                    },
                    {
                        "text": "The Preacher dismisses Guild cowardice impatiently, turning the barb straight back at you by asking how an immortal worm hoarding all melange differs from a bigger Steersman in a bigger tank.",
                        "next": "b3_a05_e21",
                    },
                    {
                        "text": "Naming the Guild's addiction reveals your hidden lever: once you starve the spice trade to a trickle, necessity itself will drive Ix and the Steersmen to build no-ships and scatter.",
                        "next": "b3_a05_e22",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the exact branching year where stagnation kills every un-scattered world unless you become the predator.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You name the silent century where spice fails, Guild lanes freeze, and isolated worlds starve under mechanical hunters; Paul drops his forehead against his knees, utterly outmatched by the arithmetic.",
                        "next": "b3_a05_e21",
                    },
                    {
                        "text": "Staring straight into the extinction abyss drains warmth from your fingers until the sandtrout hide locks rigid, forcing you to break trance before despair chills your resolve.",
                        "next": "b3_a05_e23",
                    },
                    {
                        "text": "At the bright edge of the vision, you notice Paul subtly shields one small memory from your scan—an unspied private hope that Ghanima might still escape your terrible monument.",
                        "next": "b3_a05_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e14",
        "title": "The Cost of Three Thousand Years",
        "prose": (
            "Late sun stains the canyon walls deep copper while the blind Preacher tallies the personal sentence awaiting his nine-year-old son. "
            "No human touch without risking mortal ruin, no wife beside your hearth, centuries of slow metamorphosis into a seven-meter colossus hated by every world you protect. "
            "Assan Tariq sits cross-legged near the shaded mouth of the hollow, clutching his water-tube while realizing two figures of impossible age are bargaining over whether love itself must be sacrificed."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Confess that Sabiha's quiet warmth in your spice dream showed you exactly what you are surrendering.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hearing a mortal girl's name on your lips cracks Paul's last wall of distance; he rests a gentle hand on your crown, honoring a grief that only a father who lost Chani can fathom.",
                        "next": "b3_a05_e22",
                    },
                    {
                        "text": "Paul seizes on Sabiha's memory desperately, urging you to flee into the deep south with her and leave Alia, the Landsraad, and every crooked prophecy to burn without you.",
                        "next": "b3_a05_e23",
                    },
                    {
                        "text": "Even as you speak of Sabiha, you sense how swiftly that single human ache will shrink beneath centuries of ancestral memory—making this sunset the last evening your heart feels wholly young.",
                        "next": "b3_a05_e24",
                    },
                ],
            },
            {
                "text": "Declare that Ghanima will live the full mortal joy you forfeit, carrying the human half of the twin oath.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A quiet smile crosses the Preacher's face as he grasps the twins' silent bargain—one sibling holds the monstrous bridge while the other keeps warm human laughter alive inside the bloodline.",
                        "next": "b3_a05_e23",
                    },
                    {
                        "text": "Paul bristles at the thought of Ghanima chained to a political marriage with House Corrino's heir, doubting Irulan or Jessica can keep his daughter safe from Imperial court poison.",
                        "next": "b3_a05_e24",
                    },
                    {
                        "text": "Naming your sister reminds you how fiercely Ghanima holds her self-hypnosis right now in Sietch Tabr—mourning you as genuinely dead so Alia's probes cannot read your survival.",
                        "next": "b3_a05_e22",
                    },
                ],
            },
            {
                "text": "Steel your voice and tell Paul that mourning human comfort is an indulgence neither Atreides can afford.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your flint-hard composure silences every paternal plea; Paul slowly lowers his hands, acknowledging that the boy standing before him has already outgrown the need for a father's shelter.",
                        "next": "b3_a05_e24",
                    },
                    {
                        "text": "Cold tears seep from the corners of Paul's seared sockets as he murmurs that hardening yourself at nine years old is the cruelest victory the Bene Gesserit ever won over Atreides blood.",
                        "next": "b3_a05_e22",
                    },
                    {
                        "text": "Behind your stoic words, Princess Irulan's future chronicle voice echoes faintly in your foreknowledge—recording how the Emperor who refused pity still wept inwardly for every dying generation.",
                        "next": "b3_a05_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e15",
        "title": "The Heresy of the Broken Church",
        "prose": (
            "Desert night drops sharp frost over the dune crest while the Preacher warms his gnarled hands over a smokeless dung-ember. "
            "Paul refuses to don the sandtrout skin or bless your tyranny, yet his voice burns with fierce Purpose as he speaks of Alia's Qizarate priesthood in Arrakeen. "
            "If he cannot stomach the Golden Path, he vows to stride back onto his sister's Temple steps, shatter the idol of Muad'Dib, and expose Baron Harkonnen's Abomination before the Great Square."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Coordinate his public sermon in the Great Square with your own strike on Alia's bronze Temple doors.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paul nods once with crisp battlefield focus: his heresy will strip Alia's priests of moral shelter in daylight, opening the exact fracture through which you will shatter her Regency.",
                        "next": "b3_a05_e23",
                    },
                    {
                        "text": "The blind man refuses to become merely a tactical pawn in your coronation, warning that he will denounce your coming godhood on those same steps just as fiercely as Alia's church.",
                        "next": "b3_a05_e24",
                    },
                    {
                        "text": "Synchronizing the Temple reckoning exposes Paul's true hidden intent—he welcomes the assassin's blade waiting in Alia's crowd because unmasking Abomination is the last clean death left to him.",
                        "next": "b3_a05_e17",
                    },
                ],
            },
            {
                "text": "Warn Paul that Baron Harkonnen inside Alia's mind will murder him on sight the moment he mounts the steps.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet warning carries genuine filial care; Paul smiles wryly into the frost, answering that dying by his grandfather's spite in Arrakeen beats rotting slowly as Jacurutu's tame oracle.",
                        "next": "b3_a05_e24",
                    },
                    {
                        "text": "Paul dismisses your concern with sharp pride, reminding you that he walked blind into Shai-Hulud nine years ago and counts every breath since then as borrowed dust.",
                        "next": "b3_a05_e17",
                    },
                    {
                        "text": "Mentioning the Baron causes Assan Tariq's hand to spasm near his knife—the youth realizes Alia's Temple priests are not mere corrupt bureaucrats, but puppets of an ancient Harkonnen ghost.",
                        "next": "b3_a05_e23",
                    },
                ],
            },
            {
                "text": "Urge him to speak openly to the rebel Naibs instead, lending Muad'Dib's living authority to Stilgar's desert tribes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paul weighs the old Fedaykin faces in memory and agrees to send secret warnings through desert caravans so loyal Naibs pull clear before Alia's blood-purge begins.",
                        "next": "b3_a05_e17",
                    },
                    {
                        "text": "The Preacher shakes his head fiercely, swearing that rallying Stilgar under Muad'Dib's banner would only ignite a second senseless Jihad between sietch brothers.",
                        "next": "b3_a05_e23",
                    },
                    {
                        "text": "Even while declining open rebellion, Paul lets slip that Duncan Idaho already visited Shuloch's rumors weeks ago—linking your swordmaster's plot to Lady Jessica's arrival from Caladan.",
                        "next": "b3_a05_e24",
                    },
                ],
            },
            {
                "text": "[MENTAT] Dissect Javid's priestly factions and show Paul the exact heresy that snaps Alia's hold over the crowd.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "You map every fracture between veteran Fremen wardens and Javid's pampered acolytes, handing Paul the exact litany of water-crimes that will turn Alia's plaza against her in ninety seconds.",
                        "next": "b3_a05_e23",
                    },
                    {
                        "text": "Paul listens coldly to your ruthless crowd-engineering, remarking that you sound chillingly like Thufir Hawat dissecting a bazaar riot rather than a nephew trying to save a tormented aunt.",
                        "next": "b3_a05_e17",
                    },
                    {
                        "text": "Running the Mentat tree exposes a hidden variable: Alia's priest-assassins already carry drugged blades honed specifically for the Preacher, proving Javid fears Paul's voice more than any army.",
                        "next": "b3_a05_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e16",
        "title": "Parting on the Windward Dune",
        "prose": (
            "False dawn brushes the eastern dunes in silver and ash while the chill wind begins rising off the southern erg. "
            "Standing atop the windward crest, the blind Preacher lifts two scarred hands and frames your still-boyish cheeks, feeling the seamless, living coolness tightening beneath your hood. "
            "Both of you know this desert truce ends at the bronze doors of Arrakeen's Temple—where father and son will meet once more across a blood-stained plaza before the Golden Path claims the sky."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Press your forehead briefly to Paul's scarred palms and take his silent burden onto your own shoulders.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paul exhales nine years of crushing imperial guilt against your brow, blessing your terrible courage even while weeping silently for the boy he must now leave behind in the sand.",
                        "next": "b3_a05_e24",
                    },
                    {
                        "text": "As your skin touches his wrists, Paul pulls back with a sudden gasp—the dry salt-hunger of the sandtrout membrane feels unmistakably alien, widening the chasm between mortal father and future god.",
                        "next": "b3_a05_e17",
                    },
                    {
                        "text": "In that split second of contact you realize Paul is not passing a crown—he is entrusting you with mercy toward Lady Jessica when her Bene Gesserit plans collide with yours.",
                        "next": "b3_a05_e18",
                    },
                ],
            },
            {
                "text": "Give Assan Tariq a hidden desert route north so the Preacher reaches Arrakeen unharmed by Alia's scouts.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The fierce desert boy memorizes your ridge-line water caches with crisp discipline, saluting you as a true Sandrider while guiding his blind master toward the dawn horizon.",
                        "next": "b3_a05_e17",
                    },
                    {
                        "text": "Paul wryly reminds you that controlling the road he walks is already an emperor's habit, insisting he will choose his own crooked trails through the erg without your escort.",
                        "next": "b3_a05_e18",
                    },
                    {
                        "text": "Handing Assan Tariq the cache markers secretly positions Stilgar's watching outriders along the exact same ridge, ensuring old Sietch Tabr hears every word the Preacher utters on his march.",
                        "next": "b3_a05_e24",
                    },
                ],
            },
            {
                "text": "Step backward without touch or farewell so neither oracle blurs the other's final act in Arrakeen.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Clean separation clears the prescient static like dry wind scouring haze; you turn northward alone while the blind Preacher lifts his staff once in solitary acknowledgment.",
                        "next": "b3_a05_e18",
                    },
                    {
                        "text": "Your abrupt withdrawal leaves Paul standing alone against the rising glare, calling your childhood name once into the wind that carries only dry sand back against his face.",
                        "next": "b3_a05_e24",
                    },
                    {
                        "text": "Walking away dry-eyed reveals how thoroughly the sandtrout armor already edits your heartbeat—protecting your mission from grief while quietly stealing the last warmth of being Paul's son.",
                        "next": "b3_a05_e17",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Leave Paul one unclouded glimpse of humanity's distant Scattering so he walks to Arrakeen without despair.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Across the brightening dawn you open a brief golden window onto trillions of free human ships bursting past every known star; Paul straightens with sudden radiant peace before turning north.",
                        "next": "b3_a05_e24",
                    },
                    {
                        "text": "Projecting so distant a horizon scorches your own optic nerves with spice-fire, forcing you to crouch blind for ten heartbeats while Paul's footsteps fade down the slipface.",
                        "next": "b3_a05_e18",
                    },
                    {
                        "text": "Sharing that bright horizon reveals one startling truth to you both: even inside the unbound Scattering, fragments of Muad'Dib's desert songs will still echo across uncharted galaxies.",
                        "next": "b3_a05_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e17",
        "title": "Ink-Vine Scar in the Rimrock",
        "prose": (
            "\"If the boy carries the Baron's laugh or the swarm's madness, strike cleanly before he reaches Arrakeen; mercy to Abomination is murder to House Atreides.\" "
            "—from Lady Jessica's Coded Dispatch to Gurney Halleck. "
            "Two days north along a shattered qanat ravine, you halt inside a narrow granite chimney where heavy boots crunch deliberately over loose shale. "
            "Gurney Halleck steps from the shadow with his purple ink-vine scar stark against sun-baked skin, a drawn kindjal steady in one fist and a silent shock-pistol aimed squarely at your heart."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Stand motionless with both hands open at your sides and greet Gurney in calm Atreides stillness.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your fearless poise rattles Gurney's grim preparation; his thumb freezes off the trigger stud while old Caladan eyes measure a boy who refuses to flinch from his grandfather's warmest sword.",
                        "next": "b3_a06_e01",
                    },
                    {
                        "text": "Gurney snarls that calm arrogance is the first mask of a clever Abomination, advancing two clipped paces with his blade raised to test whether your composure survives cold steel.",
                        "next": "b3_a06_e02",
                    },
                    {
                        "text": "Studying Gurney's trembling grip on the kindjal hilt reveals he already suspects Namri's reports from Jacurutu were poisoned—and prays desperately to find a reason not to pull the trigger.",
                        "next": "b3_a11_e01",
                    },
                ],
            },
            {
                "text": "Quote the obscure Caladan baliset verse Gurney sang to Duke Leto on the night before Arrakis.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The forgotten tune hits Gurney like cold sea-spray; his chest heaves once as he hears genuine affection rather than a mocking ghost reciting stolen Atreides secrets.",
                        "next": "b3_a06_e02",
                    },
                    {
                        "text": "Instant Bene Gesserit paranoia flares behind Gurney's scowl—knowing dead men's private songs sounds dangerously like Alia's madness, making his shock-pistol muzzle snap tighter onto your brow.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Even as he bristles at the uncanny verse, Gurney drops his guard by half a breath, letting slip that Duncan Idaho is already racing to pull Lady Jessica out of Alia's reach.",
                        "next": "b3_a06_e01",
                    },
                ],
            },
            {
                "text": "Challenge Lady Jessica's right to pass execution orders from Caladan after abandoning Alia to the voices.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sharp political strike hits an ache Gurney has carried for months; he cannot wholly defend Jessica's long exile while watching her try to clean up the ruin by dagger.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Loyalty to his Lady flares fiercely across Gurney's scarred face, drawing a harsh bark warning you never to slander Jessica Atreides while his kindjal stands between you and Arrakeen.",
                        "next": "b3_a06_e01",
                    },
                    {
                        "text": "Goading him about Jessica draws out a critical admission: your grandmother already sails toward Salusa Secundus to reshape House Corrino's heir, leaving Gurney alone to judge you in the desert.",
                        "next": "b3_a06_e02",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Sidestep his firing arc faster than his optic nerve can register and tap the back of his gun wrist.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Before Gurney can complete a single blink you stand behind his elbow, gently pushing his muzzle skyward—demonstrating effortlessly that if you meant him harm, he would already be dead.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Your inhuman speed triggers pure veteran survival instinct; Gurney spins with a brutal backhand slash that grazes your hood before his jaw drops at your unblemished speed.",
                        "next": "b3_a06_e02",
                    },
                    {
                        "text": "Standing inside his blind arc lets you read the coded spice-paper tucked inside his belt pouch—proving Jessica ordered him to report your death before Duncan's Salusa gambit concludes.",
                        "next": "b3_a06_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e18",
        "title": "The Test for Abomination",
        "prose": (
            "Dry granite echoes with Gurney's gravel-rough accusation as he speaks of Namri's failure at Jacurutu and Jessica's cold Bene Gesserit verdict on the pre-born. "
            "His thumb rests heavy on the shock-pistol stud while he searches your deep blue-within-blue eyes for the greasy leer of Baron Vladimir Harkonnen—the beast who scarred his own face on Giedi Prime. "
            "One wrong inflection, one tremor of ancestral chaos, and Duke Leto's most faithful soldier will fire to save the Atreides name."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Invite Gurney to question you like a Truthsayer on every memory of Harkonnen cruelty and Atreides honor.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through five rapid-fire questions about Caladan, Giedi Prime, and Sietch Tabr, your clear answers never waver or splinter, slowly draining the dread from Gurney's weathered brow.",
                        "next": "b3_a06_e02",
                    },
                    {
                        "text": "Gurney mutters that Baron Harkonnen was always silver-tongued when cornered, keeping his pistol leveled while demanding physical proof of what crawls beneath your strange gray sleeves.",
                        "next": "b3_a06_e03",
                    },
                    {
                        "text": "Answering his rapid cross-examination reveals the secret agony behind his ink-vine scar—Gurney is terrified not merely of you, but of realizing Alia has already fallen to his oldest tormentor.",
                        "next": "b3_a11_e02",
                    },
                ],
            },
            {
                "text": "Expose Baron Harkonnen's true throne inside Alia's skull so Gurney aims his righteous fury at Arrakeen.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Recounting Alia's private mannerisms and Javid's decadent court turns Gurney pale beneath his desert tan; every puzzle piece clicks together, proving the real Abomination sits on the Regency dais.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "Gurney snaps back that accusing one's rival of possession is the oldest trick in the Landsraad, refusing to lower his blade until he sees your own spirit stand naked.",
                        "next": "b3_a06_e03",
                    },
                    {
                        "text": "Naming the Baron inside Alia makes Gurney whisper Lady Jessica's name in horrified prayer—realizing his Lady fled Arrakeen barely ahead of her own father's resurrected spite.",
                        "next": "b3_a06_e02",
                    },
                ],
            },
            {
                "text": "Tell Gurney bluntly that Jessica's Sisterhood test cannot measure a creature that has already left mankind behind.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your chilling candor halts Gurney's rehearsed Bene Gesserit checklist dead in its tracks, forcing him to confront a destiny vastly larger than any Sisterhood manual ever catalogued.",
                        "next": "b3_a06_e03",
                    },
                    {
                        "text": "Hearing a nine-year-old boast of leaving humanity behind convinces Gurney's soldierly heart that madness holds you tight, driving him straight into a lethal disarming lunge.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "Even as your honesty alarms him, Gurney notes zero trace of Harkonnen sadism in your voice—only a vast, aching solitude that reminds him painfully of Paul on the eve of the Jihad.",
                        "next": "b3_a06_e02",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Open your stance and reveal Harum's calm ancestral covenant holding every ghost in disciplined rank.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You speak with the serene, unified resonance of ten thousand ordered lives answering one sovereign center; Gurney's pistol drops three inches in stunned reverence before an uncorrupted mind.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "The sheer alien weight of antiquity pouring out of a child's lungs sends shivers down Gurney's spine, making him step backward against the canyon stone crossing himself in old Caladan dread.",
                        "next": "b3_a06_e02",
                    },
                    {
                        "text": "Holding the inner doorway open for Gurney's witness proves even to yourself that Harum's pact holds rock-solid under mortal threat—never once does the Baron's whisper stir the silence.",
                        "next": "b3_a06_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e19",
        "title": "Steel Against the Sandtrout Hide",
        "prose": (
            "Unwilling to trust words alone when House Atreides hangs by a thread, Gurney Halleck whips his kindjal forward in a master warmaster's feint calibrated to test a boy's reflexes or strip his guard. "
            "Steel whistles across the narrow sandstone chimney at killing speed—a stroke that has ended Sardaukar captains from Arrakeen to Salusa Secundus. "
            "Time dilates beneath your sandtrout hide as every nerve calculates the exact arc of the whistling blade."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Catch the flat of Gurney's racing kindjal bare-handed between pearl-sheathed palms without retreating a centimeter.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Metal rings dead between your small palms without drawing a single scarlet drop; Gurney stares wide-eyed at the shimmering sandtrout film locking his strongest wrist motionless in midair.",
                        "next": "b3_a06_e03",
                    },
                    {
                        "text": "Gurney twists the hilt fiercely with veteran leverage, scraping sparks off your armored sleeve and wrenching himself free to circle back with wary respect burning in his eyes.",
                        "next": "b3_a06_e04",
                    },
                    {
                        "text": "Holding his steel motionless reveals the shock-pistol in his left hand was never even charged—Gurney came hunting proof of innocence even while carrying Lady Jessica's kill order.",
                        "next": "b3_a11_e03",
                    },
                ],
            },
            {
                "text": "Slip inside his blade using Paul's old shield-fighting footwork and gently deflect his arm aside.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Recognizing the exact defensive pivot he once drilled into young Paul on Caladan brings Gurney stumbling to a halt, awe softening his battle-scowl into speechless grief and wonder.",
                        "next": "b3_a06_e04",
                    },
                    {
                        "text": "Moving at ordinary human cadence lets the tip of Gurney's feint slit your outer desert cloak cleanly, reminding him how fragile a nine-year-old frame looks beneath its myth.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "Mirroring his own training room cadence makes Gurney whisper Duncan Idaho's name under his breath—confirming how deeply the two old swordmasters still share every reflex of House Atreides.",
                        "next": "b3_a06_e03",
                    },
                ],
            },
            {
                "text": "Leap straight over Gurney's lunge to perch atop the granite overhang four meters above his upturned gaze.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "One effortless bound carries you sheer up the sunlit wall like a desert hawk; Gurney's jaw goes slack as he realizes no human assassin or Bene Gesserit could match what you have become.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "Vaunting above him like an untouchable spirit deepens Gurney's dread of monstrous hubris, keeping his kindjal raised while he shouts for you to come down and answer like a man.",
                        "next": "b3_a06_e03",
                    },
                    {
                        "text": "From the high ledge you spot two concealed smuggler outriders watching the canyon mouth—proof Gurney brought quiet desert witnesses rather than Alia's priests to verify your fate.",
                        "next": "b3_a06_e04",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Flow around his feint in a blur, pluck his kindjal clean, and present the hilt back with an Atreides bow.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "The disarm finishes before Gurney's boot touches shale; gazing at his own weapon offered back hilt-first with ducal grace shatters his last doubt about whose honor governs your terrible strength.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "Being stripped like an untried squire wounds the old warmaster's pride sharply, flushing his scar dark purple even as he forces himself to accept the blade without striking again.",
                        "next": "b3_a06_e04",
                    },
                    {
                        "text": "Returning the steel reveals a tiny scratched Fremen crescent on the pommel—showing Gurney still keeps old smuggler ties to Stilgar's desert wing despite Jessica's off-world politics.",
                        "next": "b3_a06_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e20",
        "title": "The Old Duke's Cadence",
        "prose": (
            "Backed against sun-warmed granite, Gurney Halleck stares at the translucent living membrane rippling smoothly across your wrists and forearms like pearlescent armor. "
            "No wild shriek of Abomination echoes from your throat; instead, when you answer his breathless silence, the quiet, steady baritone of Duke Leto the First resonates underneath your boyish pitch—not a ghost seizing a helpless child, but an ancestral court speaking only at its sovereign's permission."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Let Duke Leto's calm voice reassure Gurney that the hawk of Caladan still rules over every memory within.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moisture glistens along Gurney's scarred lashes—a fierce desert breach of water-discipline—as he recognizes his dead Duke's steady dignity living in complete harmony inside the grandson.",
                        "next": "b3_a06_e04",
                    },
                    {
                        "text": "Gurney shakes his head furiously to clear the uncanny spell, pleading with you to speak in your own nine-year-old voice rather than summoning ghosts from Caladan's long-cold graves.",
                        "next": "b3_a06_e05",
                    },
                    {
                        "text": "Channeling your grandfather's cadence reveals a subtle danger too: Gurney's devotion to the old Duke makes him eager to serve blindly, when the Golden Path will need men who still dare question you.",
                        "next": "b3_a11_e04",
                    },
                ],
            },
            {
                "text": "Strip back your sleeve to show the living sandtrout seam and explain why Arrakis demands this sacrifice.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Seeing living little makers fused seamlessly into your flesh silences Gurney's suspicion forever; he whispers in stunned awe that you have married yourself to Shai-Hulud to save the desert.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "Revulsion momentarily twists Gurney's honest face at the sight of pale cilia breathing over boyish bone, reminding you how terrifying your covenant appears to ordinary mortal eyes.",
                        "next": "b3_a06_e05",
                    },
                    {
                        "text": "Inspecting the living membrane makes Gurney realize why every northern qanat has collapsed overnight—the Demon of the Dunes whispered about in smuggler taverns stands right before him.",
                        "next": "b3_a06_e04",
                    },
                ],
            },
            {
                "text": "Speak solely in your own dry, unborrowed voice and lay bare how Jessica's fear blinded her to the Golden Path.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear, unembellished argument convinces Gurney where theatrical awe might have failed; he nods gravely, seeing an independent Atreides ruler free of both Bene Gesserit leashes and ancestral ghosts.",
                        "next": "b3_a06_e05",
                    },
                    {
                        "text": "Gurney defends Jessica with stubborn warmth, insisting she acted out of terror after witnessing Alia's ruin and deserves your forgiveness rather than cold imperial judgment.",
                        "next": "b3_a06_e04",
                    },
                    {
                        "text": "Your calm refusal to mimic dead ancestors quietly earns Gurney's deepest trust—proving to his scarred heart that you need no borrowed majesty to command the desert.",
                        "next": "b3_a11_e04",
                    },
                ],
            },
            {
                "text": "[VOICE] Weave Duke Leto's timbre and Fremen water-law into a single harmonic that breaks Jessica's command over Gurney.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The gentle, irresistible resonance releases Gurney from the crushing trap of conflicting oaths; his shoulders drop as relief floods his eyes and he kneels cleanly onto the hot grit.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "Having lived beside Lady Jessica for decades, Gurney senses the faint edge of Bene Gesserit compulsion and grimaces—obeying your authority yet mourning that you felt forced to bind him.",
                        "next": "b3_a06_e05",
                    },
                    {
                        "text": "As the Voice settles Gurney's trembling fist, you catch a whisper of Jessica's own pride inside Other Memory—even your grandmother's echo marvels at how cleanly you surpassed Wallach IX's art.",
                        "next": "b3_a06_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e21",
        "title": "Gurney Breaks His Orders",
        "prose": (
            "Slowly, the scarred troubadour who swore lifelong obedience to Lady Jessica slides his kindjal home into its worn sheath and lays his shock-pistol flat upon the dry rock between you. "
            "Awe, grief, and fierce Atreides devotion battle across his weathered brow as Gurney Halleck accepts that he is committing open treason against his Lady's command. "
            "He cannot slay the uncanny shepherd standing before him—not when humanity's fragile future burns inside those calm blue-within-blue eyes."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Absolve Gurney of treason and command him to carry a living truth back to Lady Jessica once the storm breaks.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your mercy lifts an unbearable weight from the old soldier's shoulders; Gurney bows low, swearing to heal the rift between grandmother and grandson once Salusa Secundus yields its bargain.",
                        "next": "b3_a06_e05",
                    },
                    {
                        "text": "Gurney warns candidly that Jessica will not forgive broken orders lightly, predicting she will test you twice as fiercely when she returns from tutoring House Corrino's young prince.",
                        "next": "b3_a06_e06",
                    },
                    {
                        "text": "Forgiving Gurney secretly strengthens your hand in Arrakeen too—knowing Jessica will eventually hear from her most trusted blade that Alia, not Leto, wears the Baron's grin.",
                        "next": "b3_a11_e05",
                    },
                ],
            },
            {
                "text": "Require Gurney to leave Jessica thinking you died at Jacurutu so her Salusa Secundus maneuver unfolds undisturbed.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gurney grasps the brutal strategic beauty immediately: keeping Jessica convinced of your death ensures she trains Prince Farad'n with total earnestness, forging the exact scribe your reign requires.",
                        "next": "b3_a06_e06",
                    },
                    {
                        "text": "The lie tastes sour on Gurney's loyal tongue; he protests that letting Jessica grieve a second Atreides boy needlessly is a cold cruelty worthy of a Bene Gesserit schemer.",
                        "next": "b3_a11_e05",
                    },
                    {
                        "text": "Sealing Jessica's ignorance also protects Duncan Idaho's desperate abduction plan—allowing your old swordmaster to steer the Corrino chess match without Alia smelling your living presence.",
                        "next": "b3_a06_e05",
                    },
                ],
            },
            {
                "text": "Bind Gurney directly to the desert revolt, placing him beside Stilgar and the rebel Naibs instead of Caladan.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A fierce grin splits Gurney's ink-vine scar as the old smuggler captain wakes inside him; trading court intrigue for desert war beside Stilgar suits his bone-deep Atreides loyalty.",
                        "next": "b3_a11_e05",
                    },
                    {
                        "text": "Gurney hesitates, reminding you that Fremen Naibs still view off-world water-fat captains with icy suspicion unless Stilgar himself speaks for their bond at the sietch council.",
                        "next": "b3_a06_e05",
                    },
                    {
                        "text": "Reassigning Gurney to the desert rim removes Jessica's last independent dagger from the board, leaving Arrakeen's coming explosion entirely under your timing and the Preacher's fire.",
                        "next": "b3_a06_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e22",
        "title": "The Baliset in the Dry Basin",
        "prose": (
            "\"We sang of green oceans on Caladan until the sand taught us that survival wears a harsher melody.\" "
            "—from Songs of the Smuggler Camps, attributed to Gurney Halleck. "
            "Squatting beside a snapped Regency water-pipe whose mud has already turned back into blowing dust, Gurney asks quietly what looms beyond the horizon for Jessica, Duncan, and young Ghanima. "
            "You lay out the twin storm fronts converging across the Imperium: Duncan's perilous flight with Jessica toward Salusa Secundus, and Alia's ripening madness behind Arrakeen's bronze Temple doors."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_duncan",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Reveal Duncan Idaho's agonizing plan to provoke Stilgar into desert rebellion by sacrificing his own life.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gurney's knuckles whiten over his knee as grief hits hard; he swears an oath under dry stars to stand beside Stilgar so Duncan's terrible sacrifice breaks Alia rather than the Naib's heart.",
                        "next": "b3_a06_e06",
                    },
                    {
                        "text": "Outrage surges across Gurney's face—demanding why a prescient boy who moves faster than an ornithopter will not sprint straight to Sietch Tabr tonight and save his oldest friend.",
                        "next": "b3_a06_e07",
                    },
                    {
                        "text": "Watching Gurney recoil from Duncan's foretold death confirms a chilling truth: every mortal ally wants to rescue individual friends, while the Golden Path demands you guard the entire species.",
                        "next": "b3_a11_e06",
                    },
                ],
            },
            {
                "text": "Detail how Princess Irulan and Ghanima hold Sietch Tabr's hidden sanctuary while waiting for your signal word.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hearing that Ghanima remains safe inside her locked trance under Irulan's fierce vigilance brings genuine relief to Gurney, steadying his resolve for the treacherous weeks ahead.",
                        "next": "b3_a06_e07",
                    },
                    {
                        "text": "Gurney grunts skeptically at trusting Shaddam Corrino's daughter with an Atreides twin, muttering that old Landsraad wolves rarely change their coats merely from regret.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "Explaining Ghanima's hypnosis makes you guard the trigger phrase 'Secher Nbiw' in silence—for not even faithful Gurney may hold the key that wakes your sister's buried memory.",
                        "next": "b3_a06_e06",
                    },
                ],
            },
            {
                "text": "Focus Gurney strictly on Salusa Secundus, explaining why Prince Farad'n must be shaped into an ally rather than crushed.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gurney studies the broken water-pipe and nods slowly—binding House Corrino's last scholar-prince to Atreides legitimacy denies Alia and the Landsraad any rallying banner for civil war.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "Bitterness over Wensicia's Laza tigers makes Gurney spit into the dust, warning that handing Sardaukar heirs any seat near the Lion Throne invites knives in the dark.",
                        "next": "b3_a06_e06",
                    },
                    {
                        "text": "Discussing Farad'n clarifies the subtle division of labor already underway: Jessica molds the prince's mind on Salusa while you break the desert's chains back on Arrakis.",
                        "next": "b3_a06_e07",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Pinpoint the exact conjunction when Salusa's shuttle lands and the Preacher climbs Arrakeen's Temple steps.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You name the day, the wind-shift, and the bronze doors cracking under one bare hand; Gurney commits every marker to memory with disciplined soldier's precision before rising to march.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "Speaking the exact hour of the Temple reckoning chills the basin air, reminding Gurney painfully of the iron trap Paul Muad'Dib built whenever he trusted locked visions too far.",
                        "next": "b3_a06_e07",
                    },
                    {
                        "text": "Locking down that future date reveals one unexpected mercy hiding inside the convergence: Gurney Halleck himself will survive the upheaval to see Caladan's sea-mist once more.",
                        "next": "b3_a06_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e23",
        "title": "Dispatch to the Rebel Sietches",
        "prose": (
            "Before twilight swallows the canyon mouth, you press three carved sand-iron cache rings into Gurney's calloused palm—ancient desert tokens only Sietch Tabr's true Naibs recognize. "
            "Gurney must ride north posing as a disillusioned smuggler fleeing Alia's purges, stitching together restless Fremen tribes who still honor water-discipline over gilded Temple robes. "
            "Across the distant northern horizon, faint heat-lightning flickers over Arrakeen's humid cloudbank, announcing the unnatural storm Alia's greening has brewed."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Instruct Gurney to warn Stilgar that Alia's priests plan a night raid against every neutral sietch.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gurney pockets the sand-iron tokens and swings into his concealed thopter-blind, carrying actionable desert intelligence that will save hundreds of Fremen families before Javid's raiders strike.",
                        "next": "b3_a06_e07",
                    },
                    {
                        "text": "Gurney cautions that Stilgar's pride makes him slow to believe warnings carried by an off-world minstrel, meaning blood may still spill before the old Naib breaks his oath to Alia.",
                        "next": "b3_a06_e08",
                    },
                    {
                        "text": "Sending warning through Gurney ensures Stilgar enters rebellion knowing the true Atreides heir still lives—turning blind grief over Duncan into a focused spear aimed at the Keep.",
                        "next": "b3_a11_e07",
                    },
                ],
            },
            {
                "text": "Order Gurney to sabotage Alia's southern weather-control relays on his ride north, hastening the dry return.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Grinning fiercely at a classic smuggler raid, Gurney memorizes the relay coordinates—ready to blind Alia's rainmakers while you finish dismantling the deep southern qanats.",
                        "next": "b3_a06_e08",
                    },
                    {
                        "text": "Targeting Regency communications draws heavy Qizarate patrols down onto Gurney's northern route, risking his capture before he can pass your tokens into Stilgar's hand.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "Watching Gurney enthusiastically embrace tearing down Liet-Kynes's humid cloud-traps shows how thoroughly one hour beside your living skin has converted even Caladan's bard to the desert.",
                        "next": "b3_a06_e07",
                    },
                ],
            },
            {
                "text": "Send Gurney straight to the smugglers' orbital link so Lady Jessica receives a single cryptic line of hope.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You dictate seven Caladan words only Jessica will decode, softening her grief on Salusa Secundus while keeping the Guild and Alia completely blind to your survival.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "Gurney worries that sending any coded beam through Guild space risks Tleilaxu interception, urging you to trust silence until you hold the bronze doors in your own hands.",
                        "next": "b3_a06_e07",
                    },
                    {
                        "text": "Even while shielding Jessica from despair, the seven coded words quietly remind her that House Atreides now answers to a ruler no Sisterhood leash will ever pull again.",
                        "next": "b3_a06_e08",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Mark Gurney's trail with dormant thumper bearings so rebel sandriders escort him unseen past Alia's patrols.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Reading the deep sand rhythms like a living compass, you chart a wild Maker lane no Regency thopter dares fly low over, guaranteeing Gurney reaches Stilgar's caves untouched.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "Guiding an off-worlder along active worm runs tests Gurney's nerve to the edge, forcing him to abandon half his gear to move light enough over the shifting slipfaces.",
                        "next": "b3_a06_e08",
                    },
                    {
                        "text": "The desert scouts who meet Gurney at the worm-line recognize your childhood signature in the marker stones, sending a silent wildfire of hope through the free sietches before midnight.",
                        "next": "b3_a06_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a05_e24",
        "title": "Bound Toward the Bronze Doors",
        "prose": (
            "Gurney Halleck's dusty cloak vanishes into a northern ravine as night stars sharpen to icy needles above the deep bled. "
            "Alone once more, you climb the highest wind-carved dune crest and turn toward the pale smudge of humidity hanging over distant Arrakeen. "
            "Behind you walks the blind Preacher carrying his final heresy; across the stars Jessica begins bending Prince Farad'n toward Atreides law; ahead wait Ghanima's locked trance, Alia's high balcony, and three thousand years of the Golden Path."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Launch northward across the open erg at full sandtrout speed, racing the gathering storm toward Arrakeen's bronze doors.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your strides stretch across silver moonlit troughs faster than desert wind, every broken qanat behind you sealing Arrakis's return while Alia's doomed Regency trembles unaware.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "Sprinting straight toward the capital before Salusa's compact matures leaves Jessica and Farad'n scrambling to match your pace, sharpening friction for the constitutional reckoning ahead.",
                        "next": "b3_a06_e08",
                    },
                    {
                        "text": "Running alone beneath the twin moons, you hear the quiet whisper of Secher Nbiw rise inside your ribs—knowing the next time you slow down, your mortal boyhood will be history.",
                        "next": "b3_a06_e01",
                    },
                ],
            },
            {
                "text": "Hold the desert ridge one quiet watch longer, letting Jessica's Salusa Secundus intrigue unfold before you strike.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Patience grants Duncan and Jessica the exact breathing space needed to spirit away from Alia's assassins and awaken Farad'n's discipline beneath Salusa Secundus's harsh suns.",
                        "next": "b3_a06_e01",
                    },
                    {
                        "text": "Delaying your arrival in Arrakeen grants Javid and the Baron inside Alia's mind extra nights to tighten their purge, pushing loyal Fremen Naibs closer to desperate bloodshed.",
                        "next": "b3_a06_e08",
                    },
                    {
                        "text": "Waiting in silence lets you listen to the dry wind singing over shattered canals—realizing how much easier it is to smash stone than to govern the living souls who wait beyond it.",
                        "next": "b3_a11_e08",
                    },
                ],
            },
            {
                "text": "Turn aside first to smash the final eastern pumping station so not one drop steals Arrakeen's dry reckoning.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "With surgical fury you collapse the last eastern turbine before dawn, sending dry desert air rushing back toward the Shield Wall as a living herald of your return.",
                        "next": "b3_a06_e08",
                    },
                    {
                        "text": "Detouring to finish the eastern canal exhausts the cool night hours, forcing your approach to Arrakeen under blazing noon glare where Qizarate spotters crowd every high parapet.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "Watching the last spilled irrigation basin hiss dry into pure quartz leaves a solemn pride inside Stilgar's watching scouts—the true desert remembers its own before the throne falls.",
                        "next": "b3_a06_e01",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Summon an ancient grandfather Maker with a bare-handed sand-pulse and ride the living storm toward Arrakeen.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A colossal ring-segmented titan erupts from the moonlit erg without hooks or fear, recognizing its own living membrane across your limbs and bearing the coming Worm-King northward in thunder.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "Even an ancient Maker shudders at the uncanny hybrid straddling its crest rings, bucking violently through three high dunes before surrendering to your inexorable desert rhythm.",
                        "next": "b3_a06_e08",
                    },
                    {
                        "text": "Standing tall atop the racing worm with spice-wind scouring your hood, you feel the exact pulse of Arrakis align with your heartbeat—the boy who rode Shai-Hulud is already becoming Shai-Hulud.",
                        "next": "b3_a06_e01",
                    },
                ],
            },
        ],
    },
]

