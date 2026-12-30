"""Book I (Dune) · Arc 09: Missionaria Protectiva, Southern Qanats, Sardaukar Raid & CHOAM Ultimatum.

24 bespoke SweepWeave 0.1.9 encounters (b1_a09_e01 .. b1_a09_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b1_a09_e01",
        "title": "The Panoplia Propheticus Vault",
        "prose": (
            "\"Where the Missionaria Protectiva sows legends among dry stones, a Sister harvests shelter—yet woe to the heir who forgets that harvested faith bears iron thorns.\" "
            "—from Bene Gesserit Protective Codices. "
            "In a recessed chamber of Sietch Tabr lit by sputtering glowglobes, Lady Jessica spreads three faded spice-fiber scrolls across a basalt chest. "
            "Beneath the Fremen liturgy of the Lisan al-Gaib run the unmistakable syntactic cadences of Wallach IX: engineered prophecies planted centuries ago to protect stranded Sisters. "
            "Every chant calling you Mahdi is simultaneously your sharpest shield and the Sisterhood's oldest leash."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Expose the Missionaria ciphers privately to Stilgar so your authority rests on earned desert truth.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica studies your steady jaw in silence before folding the scrolls, admitting that honesty might cost quick fanaticism yet could save the Fremen soul from becoming a hollow weapon.",
                        "next": "b1_a09_e09",
                    },
                    {
                        "text": "Jessica snaps the basalt lid shut and warns that stripping myth from desperate men mid-war invites splintered tribes, insisting a commander uses every lever survival hands him.",
                        "next": "b1_a09_e10",
                    },
                    {
                        "text": "As you trace the Chakobsa annotations, you realize Jessica already edited two prophetic verses herself—proving she reshaped the Sisterhood's seed into an Atreides banner long before tonight.",
                        "next": "b1_a09_e11",
                    },
                ],
            },
            {
                "text": "Preserve the protective myths intact and weaponize every prophetic verse to bind the southern tribes.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica nods with chilling pragmatic grace, dictating the exact liturgical phrases that lock rebellious Naibs into sworn obedience whenever the desert winds turn cold against Atreides war plans.",
                        "next": "b1_a09_e10",
                    },
                    {
                        "text": "From the shadowed archway, young Alia laughs with an old woman's harsh timbre, warning that riders who spur a sacred beast too fiercely lose all say over where it tramples.",
                        "next": "b1_a09_e11",
                    },
                    {
                        "text": "Your cold calculation mirrors Reverend Mother Mohiam's own handbook so precisely that Jessica shudders, recognizing how effortlessly the Sisterhood's cynicism migrates into the blood of a messiah.",
                        "next": "b1_a09_e09",
                    },
                ],
            },
            {
                "text": "Burn the marginal keys from Wallach IX while keeping the Fremen ecological hymns untouched.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cinnamon-scented ash curls inside the brass brazier as the Sisterhood's cipher keys vanish, leaving only the wind-trap prayers and water-discipline chants that truly belong to Arrakis.",
                        "next": "b1_a09_e11",
                    },
                    {
                        "text": "Jessica catches your wrist above the flame and argues that destroying historical intelligence blinds you against future Bene Gesserit emissaries who still carry the full matching keys.",
                        "next": "b1_a09_e09",
                    },
                    {
                        "text": "Even as the parchment blackens, Alia recites every burned line verbatim from ancestral memory, revealing that no fire in Sietch Tabr can erase what lives inside Reverend Mother blood.",
                        "next": "b1_a09_e10",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Trace the archaic Missionaria roots backward through maternal memory to expose their earliest fracture.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Across centuries of inherited voices you pinpoint the forgotten Sister who first corrupted Zensunni wanderer songs, gaining mastery over the prophecy's hinge without bowing to Wallach IX.",
                        "next": "b1_a09_e09",
                    },
                    {
                        "text": "A chorus of furious Reverend Mothers surges against your consciousness, demanding obeisance to the breeding plan until your breath rattles sharp in the dry cave air.",
                        "next": "b1_a09_e11",
                    },
                    {
                        "text": "Beneath the Missionaria template you uncover an older pre-Sisterhood ecological covenant—confirming that the deep desert reshaped the Bene Gesserit agents far more than they reshaped the Fremen.",
                        "next": "b1_a09_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e02",
        "title": "Alia's Pre-Born Catechism",
        "prose": (
            "In the low-ceilinged council alcove, four-year-old Alia sits cross-legged on a woven spice rug, dangling her small stillsuit boots above the floor while lecturing three white-bearded Sayyadinas on the grammar of the Shari-a. "
            "Her voice carries the serene iron of Reverend Mother Ramallo layered over ten thousand dead women. "
            "Outside the hangings, sietch mothers make the warding sign against evil and whisper the forbidden word Abomination. "
            "Jessica watches from the doorway, her knuckles pale around a brass water-counter, afraid of what her own Water of Life ordeal birthed."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Anchor Alia in present sensory details and remind her she is your sister before any ancestor.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's fierce antique posture softens as she grips your desert-calloused fingers, letting the clamoring voices recede long enough for a lonely child's genuine smile to surface.",
                        "next": "b1_a09_e10",
                    },
                    {
                        "text": "Alia pulls her hand back sharply and tells you with Ramallo's dry irony that affection cannot silence a parliament of dead geniuses clamoring inside an infant skull.",
                        "next": "b1_a09_e11",
                    },
                    {
                        "text": "Your gentle grounding steadies Alia, yet Jessica's narrowed gaze reveals a troubling flaw: she now realizes Alia trusts your brotherly voice far more than her own mother's discipline.",
                        "next": "b1_a09_e12",
                    },
                ],
            },
            {
                "text": "Let Alia silence the skeptical elders so the tribe learns to obey her prophetic authority.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "With one chillingly pitched verse Alia reduces the senior Sayyadinas to hushed reverence, securing instant religious awe for House Atreides throughout the southern warrens.",
                        "next": "b1_a09_e11",
                    },
                    {
                        "text": "Two elders retreat behind the curtains muttering that no human child speaks with such merciless precision, hardening an underground faction that views Alia as a desert demon.",
                        "next": "b1_a09_e12",
                    },
                    {
                        "text": "As the elders bow, a sly masculine chuckle briefly flashes across Alia's eyes—an echo too coarse to belong to any Bene Gesserit Sister, gone before Jessica can name it.",
                        "next": "b1_a09_e10",
                    },
                ],
            },
            {
                "text": "Order the Sayyadinas out and instruct Jessica to shield Alia from public theological court.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Clearing the alcove lowers the superstitious fever immediately; Jessica exhales in rare gratitude and begins drilling Alia in silent breathing discipline away from prying tribal eyes.",
                        "next": "b1_a09_e12",
                    },
                    {
                        "text": "Alia bristles at being hidden like a shameful mutation and warns that rumors grow twice as venomous behind closed curtains as they do in plain torchlight.",
                        "next": "b1_a09_e10",
                    },
                    {
                        "text": "Though the elders obey your command, you catch one passing a coded spice-ink chit toward a southern runner, proving word of the pre-born child has already crossed the erg.",
                        "next": "b1_a09_e11",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Enter harmonic stillness beside Alia and build a shared mental wall against the ancestral swarm.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your mind touches hers like cool stone against fevered glass, teaching her how to sort ancestral counsel behind closed doors without letting the dead seize her tongue.",
                        "next": "b1_a09_e10",
                    },
                    {
                        "text": "The shared resonance whips backward across your own nerves, flooding your vision with Ramallo's dying grief until both of you gasp against the rough sandstone wall.",
                        "next": "b1_a09_e12",
                    },
                    {
                        "text": "Inside the inner vault of Alia's awareness you glimpse a locked iron gate humming with Harkonnen cruelty—a dormant threat neither Jessica nor the Sisterhood has yet suspected.",
                        "next": "b1_a09_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e03",
        "title": "The Sayyadina's Forbidden Gloss",
        "prose": (
            "Before the evening water-measure, Harah and two desert-scarred Sayyadinas unroll an oilskin bundle salvaged from a cave older than Arrakeen itself. "
            "Between prayers to Shai-Hulud lie marginal glosses written in obsolete Galach script: unmistakable Missionaria Protectiva fallback phrases meant to turn local messiahs into obedient Imperial stewards. "
            "Stilgar stands rigid beside the moisture seal, his hand resting on his crysknife pommel as he senses Jessica's sudden intake of breath. "
            "One misplaced inflection will fracture the fragile covenant binding Fremen blood to Bene Gesserit craft."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Translate the obsolete Galach honestly for Stilgar and frame it as an ancient warning against off-world masters.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's tight brow relaxes as he reads the warning as confirmation of Fremen self-reliance, swearing that no distant witch-school will ever own the water of Tabr.",
                        "next": "b1_a09_e11",
                    },
                    {
                        "text": "Jessica flashes a razor-thin frown across the oilskin, arguing afterward that teaching Stilgar to distrust Bene Gesserit craft erodes the very reverence that keeps her alive here.",
                        "next": "b1_a09_e12",
                    },
                    {
                        "text": "Stilgar nods gravely at your translation, yet later privately asks Harah whether your mother still answers secret messages from the stars—planting a quiet vigilance inside his loyalty.",
                        "next": "b1_a09_e13",
                    },
                ],
            },
            {
                "text": "Defer smoothly to Jessica's ceremonial authority so she can harmonize the gloss into orthodox Fremen chant.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica weaves the foreign syllables effortlessly into the Sayyadina liturgy, leaving Harah dazzled by the Reverend Mother's erudition and Stilgar satisfied that tribal honor stays intact.",
                        "next": "b1_a09_e12",
                    },
                    {
                        "text": "Stilgar interrupts the polished chant to demand why a sacred worm-hymn shares ink with Imperial court script, forcing Jessica to retreat behind stony diplomatic silence.",
                        "next": "b1_a09_e13",
                    },
                    {
                        "text": "Watching Jessica salvage the scroll, you recognize the exact phrasing she substitutes—quietly inserting a clause that subordinates the Fremen priesthood to the House Atreides heir.",
                        "next": "b1_a09_e11",
                    },
                ],
            },
            {
                "text": "Confiscate the oilskin bundle for Mentat cross-indexing against intercepted Harkonnen propaganda dispatches.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Comparing the archaic ink to Baron Harkonnen's clumsy counter-rumors equips your scouts to spot every planted agent attempting to mimic Fremen messianic speech in the caravanserais.",
                        "next": "b1_a09_e13",
                    },
                    {
                        "text": "The older Sayyadinas protest loudly that relics of the desert ancestors are not tactical maps to be locked inside a duke's chest, costing you goodwill among the cavern weavers.",
                        "next": "b1_a09_e11",
                    },
                    {
                        "text": "Deep in the margin you spot a recent pencil mark in Spacing Guild tally notation, revealing that smugglers have been photographing Sietch Tabr's sacred archives for off-world buyers.",
                        "next": "b1_a09_e12",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch a resonant low-register reassurance into Stilgar's chest while commanding the Sayyadinas to seal the gloss.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your calibrated cadence dissolves suspicion before it can crystallize; Stilgar releases his crysknife hilt and the Sayyadinas bow, sealing the dangerous scroll into your personal keeping.",
                        "next": "b1_a09_e11",
                    },
                    {
                        "text": "Stilgar blinks hard as the compulsion fades, his warrior instincts recognizing an unseen pressure on his will and leaving a cold wariness behind his deferential bow.",
                        "next": "b1_a09_e13",
                    },
                    {
                        "text": "The Voice works effortlessly on the desert elders, yet Jessica's pale stillness warns you that using Sisterhood compulsion on friends turns comrades into obedient instruments.",
                        "next": "b1_a09_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e04",
        "title": "Liet-Kynes's Hydrological Brass Charts",
        "prose": (
            "\"The highest function of ecology is the understanding of consequences; men who hoard water without measuring the wind merely build taller graves.\" "
            "—from Ecological Notes of Pardot Kynes. "
            "Far south of the Shield Wall, Stilgar lifts a sand-fused hatch revealing a hidden Imperial testing station converted by Liet-Kynes into a Fremen sanctuary. "
            "Tarnished brass anemometers, glass dew-collectors, and hand-inked maps of buried aquifers line the cool rock walls. "
            "Every green contour line represents generations of secret desert sacrifice—and a terrifying strategic prize if Emperor Shaddam ever learns what lies beneath the southern latitudes."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Swear to accelerate Kynes's three-hundred-year terraforming timetable once the Harkonnens are broken.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar touches his forehead to the brass relief map in solemn joy, while Chani whispers that her father's ghost finally rests knowing his dream endures in Atreides hands.",
                        "next": "b1_a09_e12",
                    },
                    {
                        "text": "Chani frowns at the chalked projections and asks gently whether an emperor fighting galactic houses will truly keep water flowing to grass instead of garrisons.",
                        "next": "b1_a09_e13",
                    },
                    {
                        "text": "As you trace the expanding green rings, a cold prescient chill strikes: transforming Arrakis into an oasis will gradually choke the sandtrout and starve the spice cycle itself.",
                        "next": "b1_a09_e14",
                    },
                ],
            },
            {
                "text": "Audit the aquifer coordinates strictly for military supply routes and Fedaykin staging caches.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cold tactical overlays turn Kynes's peaceful hydrology into an unmatched logistics grid capable of sustaining forty thousand riders unseen beneath the Imperial satellites.",
                        "next": "b1_a09_e13",
                    },
                    {
                        "text": "Stilgar's jaw clenches as grease-pencil battle arrows mar his late friend's immaculate charts, reminding you harshly that Fremen did not bleed for generations merely to serve another throne.",
                        "next": "b1_a09_e14",
                    },
                    {
                        "text": "Checking Kynes's older meteorological margins exposes an anomaly: three southern weather beacons stopped transmitting two weeks ago, suggesting off-world sensors already sweep this quadrant.",
                        "next": "b1_a09_e12",
                    },
                ],
            },
            {
                "text": "Question Chani on how her father balanced open water reservoirs against the survival of Shai-Hulud.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani lifts a yellowed notebook showing Kynes's strict desert-preserve boundary, proving the planetologist always intended a wild erg sanctuary so the Makers would never perish.",
                        "next": "b1_a09_e14",
                    },
                    {
                        "text": "Stilgar grows impatient with ecological hair-splitting while Sardaukar transports prowl Arrakeen, urging you to worry about green fields only after your enemies stop breathing.",
                        "next": "b1_a09_e12",
                    },
                    {
                        "text": "Hidden inside Kynes's equations lies a stark warning: water kills sandworms cleanly and rapidly—the very weapon you might one day wield to hold the Spacing Guild hostage.",
                        "next": "b1_a09_e13",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the wind-erosion gauges and sandtrout drift logs to map invisible underground worm-barriers.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "By pairing sandrider instinct with Kynes's barometric needles, you chart exact moisture corridors where great Makers turn aside—revealing safe southern refuges and lethal ambush flanks.",
                        "next": "b1_a09_e12",
                    },
                    {
                        "text": "Your sandrider deductions contradict two decades of sietch oral lore, drawing stiff skepticism from Stilgar's veteran scouts until field dust confirms your calculations.",
                        "next": "b1_a09_e14",
                    },
                    {
                        "text": "The drift logs reveal unnatural chemical traces blown south from the Shield Wall—evidence that Imperial weather-probes have quietly seeded dust-markers to track hidden sietch exhaust.",
                        "next": "b1_a09_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e05",
        "title": "The Sunken Qanat of Habbanya",
        "prose": (
            "Forty meters beneath the Habbanya Erg, a vaulted stone qanat carries an uncanny sound across Dune: the whisper of cold, moving water. "
            "Liet-Kynes's engineers spent sixty winters carving these sealed conduits to siphon night condensation from wind-traps toward the southern palmaries. "
            "Lantern light ripples across black pools guarded by armed water-masters wearing deathstill gauges at their throats. "
            "Stilgar stands beside Jessica on the slick basalt catwalk, waiting for your decree: divert these hoarded millions of decaliters to sustain the coming campaign, or leave the sacred reserve sealed for the children's future."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Seal the qanat floodgates and forbid war requisitions from touching the children's ecological reserve.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The grizzled water-masters salute with fists against their stillsuit seals, praising a Duke who honors desert thrift even when Imperial legions gather beyond the northern mountains.",
                        "next": "b1_a09_e13",
                    },
                    {
                        "text": "Jessica quietly warns that starving your forward raiders of water risks losing the southern garrisons before a single palm grove ever reaches maturity.",
                        "next": "b1_a09_e14",
                    },
                    {
                        "text": "Inspecting the iron sluice bolts reveals fresh tool marks on a side bypass—someone inside the water-guard has already been tapping droplets for an unauthorized northern runner.",
                        "next": "b1_a09_e15",
                    },
                ],
            },
            {
                "text": "Tap ten percent of the qanat flow to supply mobile Fedaykin columns moving toward the Shield Wall.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar weighs your precise liter-for-liter budget and concedes the arithmetic: a modest tithe today buys the survival of every catchment basin from Habbanya to the pole.",
                        "next": "b1_a09_e14",
                    },
                    {
                        "text": "An elder water-master spits dry dust onto the catwalk, declaring that once rulers drink from the future's cistern they never stop until the rock runs bone-dry.",
                        "next": "b1_a09_e15",
                    },
                    {
                        "text": "As the brass valve groans open, Jessica notices Stilgar's eyes shine not with thrift but with fierce imperial zeal—eager to spend water if it buys vengeance on Arrakeen.",
                        "next": "b1_a09_e13",
                    },
                ],
            },
            {
                "text": "Rig concealed blasting charges along the upper siphon so Sardaukar invaders can never capture the water alive.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your ruthless contingency hardens the garrison's discipline; every sentry understands that Arrakis yields neither spice nor moisture to an enemy who dares breach the southern dark.",
                        "next": "b1_a09_e15",
                    },
                    {
                        "text": "Stilgar recoils as though you proposed murdering a child, roaring that spilling sacred water into thirsty sand violates the deepest law of the Fremen people.",
                        "next": "b1_a09_e13",
                    },
                    {
                        "text": "Jessica studies the detonator wires with chilling detachment, seeing the exact moment your father's noble restraint gave way to the merciless logic of total ecological deterrence.",
                        "next": "b1_a09_e14",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Listen to the sub-surface acoustic hum along the basalt floor to detect hollow bypasses and seismic listeners.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Pressing your ear to the cool stone, you detect an unnatural rhythmic ping sixty paces north—locating and crushing a buried Imperial hydrophone before it maps the whole qanat.",
                        "next": "b1_a09_e13",
                    },
                    {
                        "text": "The acoustic search halts work for three tense hours and yields only shifting limestone fractures, leaving impatient raiders muttering that Muad'Dib hunts phantoms in the dark.",
                        "next": "b1_a09_e15",
                    },
                    {
                        "text": "Tracing the subtle vibration uncovers a deep dry gallery packed with dormant sandtrout clustering toward the damp mortar—warning that the desert's own biology resists this trapped water.",
                        "next": "b1_a09_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e06",
        "title": "Dew-Collectors of the Southern Palmaries",
        "prose": (
            "Behind a horseshoe ridge of wind-scoured granite, fragile rows of poverty grass, creosote bush, and infant date palms grip the leeward dunes beneath woven shade-cloth. "
            "At twilight, Chani walks beside you along the terraced ridges while Fremen youths scrape silver condensation from dark-glass dew precipitators into sealed catchpockets. "
            "The air smells miraculously of crushed sage and wet loam rather than burnt cinnamon. "
            "Yet high above the indigo horizon, a thin pale contrail scratches the stratosphere where no Guild-bribed sky should ever bear an Imperial wing."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Order the dew-harvesters to drop camouflage netting and evacuate the youths into the deep rock fissures.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Within minutes the palmary vanishes beneath sand-colored plastene while the youths slip silently underground, saving dozens of lives before high-altitude thermal scanners sweep the basin.",
                        "next": "b1_a09_e14",
                    },
                    {
                        "text": "An abrupt retreat bruises three fragile saplings and spills half a liter of collected dew, drawing bitter curses from an old gardener who believes the contrail was mere wind-ice.",
                        "next": "b1_a09_e15",
                    },
                    {
                        "text": "As Chani guides the last child beneath the granite lip, she spots a tiny metallic glint drifting downward on silk—confirming the overflight dropped a live telemetry beacon.",
                        "next": "b1_a09_e16",
                    },
                ],
            },
            {
                "text": "Stay exposed on the ridge with Chani to track the aircraft's glide vector and estimate its launch base.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cold triangulation locks onto an orbital drop-trajectory rather than an Arrakeen flight path, proving Emperor Shaddam's own Sardaukar fleet has entered high planetary space.",
                        "next": "b1_a09_e15",
                    },
                    {
                        "text": "Chani drags you flat behind a basalt spire as the wing banks sharply overhead, scolding you for risking the Mahdi's life to count rivets on an enemy scout.",
                        "next": "b1_a09_e16",
                    },
                    {
                        "text": "Watching the contrail vanish northward, you notice the Guild weather-satellites stayed conveniently dark—meaning the Spacing Guild is now taking bribes from both sides of the war.",
                        "next": "b1_a09_e14",
                    },
                ],
            },
            {
                "text": "Ignite decoy heat-flares five kilometers west across the open erg to lure enemy scanners away from the palms.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your fast-moving runners spark false hearth-signatures among barren dunes, drawing the orbital spotter off course while the precious southern greenery sleeps undisturbed in darkness.",
                        "next": "b1_a09_e16",
                    },
                    {
                        "text": "The decoy bloom attracts a roaming grandfather worm straight across your runners' retreat lane, forcing a desperate dash across razor-backed shale to avoid the Maker's jaws.",
                        "next": "b1_a09_e14",
                    },
                    {
                        "text": "Though the diversion saves this palmary, Stilgar's courier arrives breathless to report that the decoy merely redirected Imperial search grids onto a neighboring unprotected nursery sietch.",
                        "next": "b1_a09_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e07",
        "title": "Whispering Ancestors at the Water-Cistern",
        "prose": (
            "Beside the vaulted cistern where blue-tinged water rings clink on copper rods, young Alia stares into her inverted reflection while torch smoke smells sharply of melange oil and damp limestone. "
            "Without turning, she murmurs that three hundred Reverend Mothers inside her skull are quarreling over your coming strike against Shaddam IV: half warn that an unbound Kwisatz Haderach will drown the galaxy in fanatical blood, while the rest relish breaking Imperial stagnation. "
            "Jessica watches from the stone stairs, unable to silence either the living child or the dead multitude."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Question the ancestral chorus directly about whether any path avoids galactic jihad after victory.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's eyes narrow into terrible clarity as she answers that only refusing the Lion Throne or slaying yourself tonight could halt the Fremen tide—and perhaps not even death.",
                        "next": "b1_a09_e15",
                    },
                    {
                        "text": "Jessica steps sharply between you and Alia, rebuking you for encouraging the child to open her mind to the clamoring dead when every session weakens her fragile ego.",
                        "next": "b1_a09_e16",
                    },
                    {
                        "text": "In the quiet after Alia speaks, you realize the dead Sisters are not warning you out of mercy—they simply dread losing control of the imperial breeding ledger.",
                        "next": "b1_a09_e09",
                    },
                ],
            },
            {
                "text": "Command Alia to drown the quarreling voices in silent Bene Gesserit litany and attend to living duty.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The stern rhythm of the Litany Against Fear steadies Alia's breathing; ripples settle across the dark cistern as she reclaims her solitary childish posture beside the copper rack.",
                        "next": "b1_a09_e16",
                    },
                    {
                        "text": "Alia answers your order with a brittle sneer far older than her four summers, mocking you for commanding peace while your own mind churns with visions of burning worlds.",
                        "next": "b1_a09_e09",
                    },
                    {
                        "text": "Obeying on the surface, Alia softly hums an archaic Harkonnen drinking air under her breath—revealing that suppressing the loud Reverend Mothers leaves subtler predators room to stir.",
                        "next": "b1_a09_e15",
                    },
                ],
            },
            {
                "text": "Ask Jessica to teach Alia how Reverend Mothers bargain with ancestral memories rather than fighting them.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica descends the stairs and places steady palms over Alia's shoulders, sharing the hard-won Sisterhood technique of granting each ancestor one bounded audience before closing the gate.",
                        "next": "b1_a09_e09",
                    },
                    {
                        "text": "Jessica admits bitterly that Sisterhood methods assume a fully formed adult ego; what steadies an initiate of twenty years can crack a child awakened inside the womb.",
                        "next": "b1_a09_e15",
                    },
                    {
                        "text": "While mother and daughter align their breath, you witness Jessica flinch away from a particular memory thread—she still hides the full horror of her own Harkonnen parentage from Alia.",
                        "next": "b1_a09_e16",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Reach across the cistern's quiet echo and silence the hostile Sisters with the authority of a male nexus.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Opening the dark place they dare not look, you scatter the panicking maternal chorus like gulls before a sandstorm, granting Alia an island of cool, uncontested silence.",
                        "next": "b1_a09_e15",
                    },
                    {
                        "text": "The sheer weight of male and female bloodlines colliding nearly drops you to one knee, leaving blood metallic on your lip as Jessica rushes forward to catch your elbow.",
                        "next": "b1_a09_e09",
                    },
                    {
                        "text": "Alia gazes up at you in sudden awe and terror—realizing that whatever sleeps behind your eyes holds power to save humanity or lock it in an eternal cage.",
                        "next": "b1_a09_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e08",
        "title": "The Smuggler's Weather-Satellite Leak",
        "prose": (
            "Before dawn a hooded courier from Staban Tuek's smuggler syndicate kneels in the outer reception cave, presenting a micro-film cylinder sealed in Guild wax. "
            "Inside lies a stolen orbital traffic ledger showing that the Spacing Guild's famous price for keeping Arrakis's southern skies blind has suddenly tripled—and someone in high orbit paid anyway. "
            "Three unmarked troop Heighliners entered silent geostationary lock above the southern erg six hours ago. "
            "Stilgar's fingers whiten around his maula pistol while the smuggler's envoy waits to learn whether House Atreides pays in melange or steel."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Pay the smuggler double in concentrated spice to buy immediate orbital flight telemetry and drop-ship counts.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Greed sharpens the courier's memory instantly; he hands over secondary transponder frequencies revealing five Imperial Sardaukar battalions preparing a silent glide-drop toward the southern nurseries.",
                        "next": "b1_a09_e16",
                    },
                    {
                        "text": "Stilgar protests violently against pouring sacred desert melange into parasitic off-world hands, warning that men who sell Guild secrets today will sell Atreides cave locations tomorrow.",
                        "next": "b1_a09_e09",
                    },
                    {
                        "text": "Examining the Guild wax seal under lamplight, you spot a micro-etched Ixian cipher—meaning the Spacing Guild itself intentionally leaked this warning to test your nerve.",
                        "next": "b1_a09_e10",
                    },
                ],
            },
            {
                "text": "Detain the courier under Fremen water-guard and dispatch worm-riders south without waiting for confirmation.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar approves with fierce alacrity; within twenty minutes thumpers pound the outer erg and fast Fedaykin couriers race south to warn every exposed family cavern.",
                        "next": "b1_a09_e09",
                    },
                    {
                        "text": "The terrified smuggler swears that arresting Tuek's envoy severs your only channel to orbital news, leaving the sietches deaf while Imperial frigates maneuver overhead.",
                        "next": "b1_a09_e10",
                    },
                    {
                        "text": "Searching the detainee's boots uncovers a crushed poison capsule and a Harkonnen banking chit—confirming he was dispatched to confirm whether Muad'Dib had already marched north.",
                        "next": "b1_a09_e16",
                    },
                ],
            },
            {
                "text": "Send the envoy back with a forged spice-production ledger inflating Fremen reserves to rattle Guild navigators.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your calculated bluff lands squarely on Guild anxiety; orbital traffic shifts erratically within hours as cautious Steersmen argue over whether Arrakis's spice supply is slipping beyond Imperial reach.",
                        "next": "b1_a09_e10",
                    },
                    {
                        "text": "The smuggler's veteran negotiator sees through the hastily doctored harvest columns and departs smiling thinly, leaving you uncertain whether your deception convinced anyone above the clouds.",
                        "next": "b1_a09_e16",
                    },
                    {
                        "text": "The counter-intelligence gambit works too well: convinced the southern sietches hold vast spice vaults, the Sardaukar high command accelerates its raid to seize the territory before nightfall.",
                        "next": "b1_a09_e09",
                    },
                ],
            },
            {
                "text": "[MENTAT] Correlate Heighliner fuel surcharges, southern barometric drops, and Harkonnen troop gaps to predict the exact raid window.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Numbers snap into crystalline alignment: the Sardaukar must drop before the southern Coriolis wall builds at sunrise, giving your sietch commanders a vital four-hour margin.",
                        "next": "b1_a09_e09",
                    },
                    {
                        "text": "Your probability tree hits a sudden blind nexus where Guild prescience clouds the equation, forcing you to commit riders before every orbital variable settles into certainty.",
                        "next": "b1_a09_e16",
                    },
                    {
                        "text": "The Mentat synthesis exposes a chilling motive: Emperor Shaddam is not hunting fighting men in the south—he aims to seize royal hostages from the nursery caverns to break your will.",
                        "next": "b1_a09_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e09",
        "title": "Thunder Over the Southern Erg",
        "prose": (
            "\"They thought the southern erg held only wind and dry bone, forgetting that even the mothers and graybeards of Dune sharpen blades on sand.\" "
            "—from Songs of Muad'Dib by the Princess Irulan. "
            "At false dawn the pale sky rips open as wingless Imperial drop-craft fall silently on suspensors through the high dust haze. "
            "Below them lies the southern nursery sietch, lightly garrisoned while your Fedaykin columns muster north near the Shield Wall. "
            "Stilgar's spotter mirror flashes frantic crimson pulses across the dune crest as slate-gray Sardaukar squads fan out toward the hidden moisture locks."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Sound the deep thumpers at the ridge base to summon wild Shai-Hulud straight through the Sardaukar landing zone.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Rhythmic drumbeats travel through the erg; within minutes a billowing sand-ridge erupts beneath two Imperial landers, swallowing heavy armor whole in roaring cinnamon dust.",
                        "next": "b1_a09_e17",
                    },
                    {
                        "text": "Sardaukar lasgun teams swiftly shear the rocky approach and scatter your thumper crew, buying barely enough disruption for the inner cavern doors to groan shut.",
                        "next": "b1_a09_e18",
                    },
                    {
                        "text": "As the great Maker breaks surface, Chani grabs your arm in sudden alarm—the landing craft hovered high on suspensors specifically designed to lure worms and map Fremen defenses.",
                        "next": "b1_a09_e19",
                    },
                ],
            },
            {
                "text": "Lead a rapid Fedaykin counter-charge down the leeward slip-face to cut the Imperial spearhead off from the tunnel.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your desert-cloaked riders erupt from buried sand-tents like windblown knives, shattering the lead Sardaukar platoon before its officer can deploy shield-wall formation.",
                        "next": "b1_a09_e18",
                    },
                    {
                        "text": "Veteran Imperial troopers lock back-to-back in disciplined steel ranks, trading brutal blade strokes that pin your small vanguard down while a second drop-ship flanks the upper vent.",
                        "next": "b1_a09_e19",
                    },
                    {
                        "text": "Pressing through the smoke, Stilgar realizes the assaulting platoon wears stripped Harkonnen shoulder badges beneath Sardaukar slate—evidence of Baron Vladimir's private hand inside the Emperor's raid.",
                        "next": "b1_a09_e17",
                    },
                ],
            },
            {
                "text": "Order the southern garrison to collapse the main entrance and retreat through Kynes's dry qanat tunnels.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tonnage of fractured sandstone seals the main gallery cleanly, guiding two hundred women and infants safely into the cool underground bypass while baffled raiders dig through rubble.",
                        "next": "b1_a09_e19",
                    },
                    {
                        "text": "The premature collapse traps an outer watch-party of old men outside the seal, forcing them to sell their lives dearly against Sardaukar stunners on the sunlit scree.",
                        "next": "b1_a09_e17",
                    },
                    {
                        "text": "Though the tunnels save most of the tribe, a frantic runner reaches you from the rear gallery: young Alia vanished backward through the smoke before the blast sealed the rock.",
                        "next": "b1_a09_e18",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Ride the rising dawn thermals along the dune crest to drop directly atop the lead Sardaukar command craft.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Guiding a colossal sandworm through a blind dust-curtain, you leap across the slip-face and cripple the command ornithopter's intake blades before its signal beam locks on.",
                        "next": "b1_a09_e17",
                    },
                    {
                        "text": "Violent turbine downdrafts tear your cloak loose and drive the Maker aside, leaving you rolling bruised down hot quartz while Imperial searchlights rake the basin.",
                        "next": "b1_a09_e19",
                    },
                    {
                        "text": "From the shattered cockpit you snatch an Imperial cipher slate bearing CHOAM financial seals—proving this military raid was underwritten by terrified spice shareholders in orbit.",
                        "next": "b1_a09_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e10",
        "title": "Breach at the Moisture-Seal Lock",
        "prose": (
            "Blue-white plasma cutters hiss through the plaster-camouflaged stone door of the southern sietch, filling the entrance vestibule with ozone and scorched spice-rug smoke. "
            "Imperial Sardaukar in matte-gray armor surge inward behind stun-shields, trained on Salusa Secundus to expect soft planetary levies. "
            "Instead they collide with Fremen women defending their nursery corridors with milky crysknives and Weirding speed taught by Lady Jessica. "
            "Chani crouches beside an overturned water-jar at the archway, eyes blazing solid cobalt as the first burseg captain lifts his visor."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Slip inside the burseg captain's slow defensive swing and cut his throat before his squad forms ranks.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "One fluid strike drops the Salusan veteran across the shattered threshold, throwing his followers into stunned disarray as Chani's women drive them back into the blinding dust.",
                        "next": "b1_a09_e18",
                    },
                    {
                        "text": "The Sardaukar's reflexes match his terrible legend; his gauntlet deflects your crysknife sideways into sparks, forcing a brutal close-quarters clinch across the splintered moisture seal.",
                        "next": "b1_a09_e19",
                    },
                    {
                        "text": "As the dying officer collapses, you see his wrist-corder still transmitting live biometric scans—proving the raid's true objective was confirming Atreides blood-signatures inside the cavern.",
                        "next": "b1_a09_e20",
                    },
                ],
            },
            {
                "text": "Shatter the overhead glowglobes and force the armored troopers to fight blind in familiar cavern blackness.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Plunged into velvet darkness where every Fremen knows each turn by heel and scent, the heavy Sardaukar stumble blindly into silent blades along the crooked stone passage.",
                        "next": "b1_a09_e19",
                    },
                    {
                        "text": "Imperial helmets flip instantly to crimson night-optics, illuminating the panicked families huddled behind the spice looms while Chani shouts for smoke pots to blind their lenses.",
                        "next": "b1_a09_e20",
                    },
                    {
                        "text": "In the pitch black you hear a child's calm voice speaking flawless Imperial Galach near the outer lock—realizing too late that Alia stepped deliberately toward the troopers' lanterns.",
                        "next": "b1_a09_e18",
                    },
                ],
            },
            {
                "text": "Hold the narrow arch with Chani while calling for non-lethal capture of one Imperial officer for interrogation.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani hooks a stunned lieutenant's ankles and binds his wrists in stillsuit cordage, yielding priceless intelligence on Shaddam IV's landing timetable on the Arrakeen plain.",
                        "next": "b1_a09_e20",
                    },
                    {
                        "text": "Trying to spare an enemy amid fierce corridor combat nearly costs a young weaver her life as the wounded Sardaukar triggers a concealed sleeve-needle before falling.",
                        "next": "b1_a09_e18",
                    },
                    {
                        "text": "The bound officer laughs through split lips and bites down on a hidden tooth-ampoule—whispering with his last breath that Emperor Shaddam already holds a far rarer prisoner.",
                        "next": "b1_a09_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Shift across three heartbeats of prana-bindu acceleration to sever the squad's shield batteries before they lock.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moving faster than Salusan nerves can track, you flicker past four armored flanks and shear their power packs clean, leaving Emperor Shaddam's finest gaping at a phantom.",
                        "next": "b1_a09_e18",
                    },
                    {
                        "text": "The blinding burst drains your lungs in the thin dust-choked air; a lucky stun-bolt grazes your shoulder as Chani steps forward to cover your recovery.",
                        "next": "b1_a09_e20",
                    },
                    {
                        "text": "Survivors fall back shouting 'Witch-fighters!' into their helmet comms—confirming for Emperor Shaddam that someone trained these desert nomads in forbidden Bene Gesserit combat arts.",
                        "next": "b1_a09_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e11",
        "title": "The Old Men's Last Stand in the Gallery",
        "prose": (
            "Where the outer hallway twists past the water-counting chamber, twelve silver-bearded Fremen elders—too worn for long worm-rides yet too proud to abandon the children—plant their backs against the rough sandstone. "
            "Two Sardaukar shock platoons advance behind roaring concussion shields, stepping carefully over three of their own dead. "
            "Stilgar curses through clenched teeth beside you, knowing every veteran elder in that breach taught him how to seal a stillsuit and walk without rhythm. "
            "Behind them, the evacuation shafts echo with weeping toddlers and Jessica's crisp rallying cadence."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Honor the elders' desert right to hold the chokepoint while pulling every younger fighter back to guard the nurseries.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The old warriors grin with fierce toothless pride and chant the desert death-hymn, buying seven golden minutes while Jessica guides the remaining families safely up the cliff vent.",
                        "next": "b1_a09_e19",
                    },
                    {
                        "text": "Stilgar obeys with hot tears streaking his dust-caked cheeks, whispering bitterly that even noble victories smell like ashes when an entire generation of teachers dies on the stone.",
                        "next": "b1_a09_e20",
                    },
                    {
                        "text": "Before the gallery falls silent, the eldest water-master presses a stamped copper ring into your palm—secretly marking you sole witness to Kynes's unmapped deep-polar reservoirs.",
                        "next": "b1_a09_e21",
                    },
                ],
            },
            {
                "text": "Order Stilgar to break desert custom and drag the old men bodily backward behind a collapsing smoke barricade.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Thick spice-oil smoke blinds the advancing platoons while your fighters haul eight battered elders alive through the rear lock, preserving tribal memory alongside human life.",
                        "next": "b1_a09_e20",
                    },
                    {
                        "text": "Two proud graybeards shove Stilgar away in outrage, roaring that an off-world Duke has no authority to rob a Fremen of a clean warrior's water-offering.",
                        "next": "b1_a09_e21",
                    },
                    {
                        "text": "The chaotic pullout leaves the narrow flank briefly unguarded—allowing a fast Sardaukar snatch-team to slip sideways toward the quiet chamber where Alia waited alone.",
                        "next": "b1_a09_e19",
                    },
                ],
            },
            {
                "text": "Roll unsealed melange barrels down the gallery steps and ignite the dust cloud with a flint spark.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Suspended spice-dust flashes in a roaring cinnamon fireball that hurls the Sardaukar shock line back across the vestibule, turning Imperial greed into their own furnace.",
                        "next": "b1_a09_e21",
                    },
                    {
                        "text": "The overpressure shockwave knocks half the elders off their feet and coats the entire cavern in choking blue haze, nearly suffocating the evacuees in the upper tunnel.",
                        "next": "b1_a09_e19",
                    },
                    {
                        "text": "Jessica coughs through the blazing spice fumes and stares at you in sharp dismay—recognizing how casually you burned wealth worth a planetary ransom to win one corridor.",
                        "next": "b1_a09_e20",
                    },
                ],
            },
            {
                "text": "[VOICE] Project an overwhelming Imperial parade-command across the gallery to freeze the lead Sardaukar platoon mid-stride.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Matching the exact tonal harshness of a Salusa Secundus drill-colonel, your shout locks twelve trained killers into reflexive stillness long enough for the elders to cut them down.",
                        "next": "b1_a09_e19",
                    },
                    {
                        "text": "Their battle-hardened bashar breaks the vocal snare within a heartbeat and screams for ear-dampers, driving his men forward with doubled fury against your stunned line.",
                        "next": "b1_a09_e21",
                    },
                    {
                        "text": "Stilgar stares at the frozen Imperials with breathless superstition—another stone laid on the terrifying plinth turning Paul Atreides from a desert naib into a living god.",
                        "next": "b1_a09_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e12",
        "title": "The Nursery Cavern and the Bloodied Hearth",
        "prose": (
            "Acrid stun-gas curls beneath the woven wool hangings of the inner nursery cavern where mothers shield infants behind stacked water-skins. "
            "Cradled against Chani's chest, your firstborn son Leto whimpers softly before his eyes widen at the distant thump of collapsing rock. "
            "Across the overturned spice-brazier, a dying Fremen scout rasps that a separate Imperial detachment dropped straight onto the upper wind-vent, hunting specifically for Atreides blood. "
            "Jessica grips your sleeve, her Bene Gesserit composure cracking for a single blinding second as she scans the shadowed alcoves and realizes Alia is nowhere among the children."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Entrust Leto to Chani's fastest escape corridor while you double back toward the smoking vents to search for Alia.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani kisses your brow fiercely and melts into the rear qanat shadow with your son, while your dash back finds Alia's discarded cloak lying neatly folded beside Sardaukar bootprints.",
                        "next": "b1_a09_e20",
                    },
                    {
                        "text": "Splitting your small escort nearly turns fatal when a flanking Sardaukar fire-team pins you behind a water rack, leaving you bruised and empty-handed as their engines lift.",
                        "next": "b1_a09_e21",
                    },
                    {
                        "text": "Finding the folded cloak with zero struggle marks freezes your chest: Alia was never dragged away kicking—she stepped smoothly into the Imperial snare on her own terrible errand.",
                        "next": "b1_a09_e22",
                    },
                ],
            },
            {
                "text": "Escort Chani, infant Leto, and the mothers all the way to the deep erg canyon before attempting any counter-raid.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Disciplined retreat brings Chani, Leto, and sixty surviving children safely beneath the canyon overhang, refusing Emperor Shaddam the massacre he hoped would shatter Fremen morale.",
                        "next": "b1_a09_e21",
                    },
                    {
                        "text": "Jessica turns on you at the canyon mouth with blazing green eyes, demanding how you could walk out of the cavern while your four-year-old sister remained in enemy hands.",
                        "next": "b1_a09_e22",
                    },
                    {
                        "text": "Even as you secure your son's safety, a jagged prescient flash warns that mercy toward one branch of your house has left another strand bound for Emperor Shaddam's tent.",
                        "next": "b1_a09_e20",
                    },
                ],
            },
            {
                "text": "Open your mind to the raw spice-fumes in the room to map every possible branch of the next ten minutes.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Time fans into luminous silver threads: you steer Chani away from a mined fissure and glimpse Alia standing unharmed inside an Imperial pavilion beside Baron Vladimir Harkonnen.",
                        "next": "b1_a09_e22",
                    },
                    {
                        "text": "The swirling presence of Guild Navigators overhead blurs your sight into painful static, blinding you for three precious breaths while stun-smoke rolls across the nursery floor.",
                        "next": "b1_a09_e20",
                    },
                    {
                        "text": "Worst of all is the vision you cannot erase: in every branch where you reach Arrakeen victorious, the crimson price of today's raid fuels a fanaticism no throne can cool.",
                        "next": "b1_a09_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e13",
        "title": "St. Alia Among the Bursegs",
        "prose": (
            "\"They marched into the southern rocks expecting weeping orphans and brought back a knife wearing a child's face.\" "
            "—from St. Alia of the Knife, Chronicles of the Regency. "
            "On the smoking ledge outside the breached wind-trap, four-year-old Alia steps barefoot over fallen Sardaukar without trembling, her blue eyes alight with ancient contempt. "
            "As the Imperial Bashar raises a stun-wand, she offers both small wrists calmly, declaring in crisp court Galach that her brother sends her straight to Emperor Shaddam's pavilion—and to Baron Harkonnen's throat."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Send a desperate battle-language whistle from the ridge ordering Alia to dive into the dry cleft instead.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia hears your coded call, pauses just long enough to flash the Atreides battle-sign for 'Trust the trap,' and forces the startled Bashar to lower his lethal rifle before lifting her aboard.",
                        "next": "b1_a09_e21",
                    },
                    {
                        "text": "Your signal alerts two sharp-eyed Sardaukar flankers on the rim; lasgun bursts carve molten scars along the scree, pinning your rescue sprint flat as the carryall seals its ramp.",
                        "next": "b1_a09_e22",
                    },
                    {
                        "text": "Watching Alia ignore your retreat whistle with serene amusement reveals an unsettling truth: your four-year-old sister already considers herself an equal general in the Atreides blood-feud.",
                        "next": "b1_a09_e23",
                    },
                ],
            },
            {
                "text": "Accept Alia's terrifying gambit and signal your hidden archers to hold fire so the troopers take her unharmed.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your lowered hand silences twenty poised maula pistols; Alia walks unscathed up the metallic gangplank like a tiny ambassador delivering a veiled death-sentence directly to House Corrino.",
                        "next": "b1_a09_e22",
                    },
                    {
                        "text": "A weeping sietch mother beside you shrieks that Muad'Dib feeds his own blood sister to the Emperor's wolves, forcing Stilgar to muffle her cry before enemy spotters sweep the ridge.",
                        "next": "b1_a09_e23",
                    },
                    {
                        "text": "As the Imperial hull climbs northward, a chill prickles along your spine: you realize you just calculated your sister's captivity with the same detached coldness Baron Harkonnen uses on pawns.",
                        "next": "b1_a09_e21",
                    },
                ],
            },
            {
                "text": "Slip a concealed poison-needle sling toward the landing struts to cripple the transport before liftoff.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your hurled dart jams the starboard intake vane, forcing the damaged craft to dump two crates of captured Fremen deathstills and leave an unmistakable chemical smoke trail north.",
                        "next": "b1_a09_e23",
                    },
                    {
                        "text": "Deflected by the boarding ramp's armor plate, the volley provokes a merciless strafing run across the cliff shelf that wounds three Fedaykin scouts without slowing the departing ship.",
                        "next": "b1_a09_e21",
                    },
                    {
                        "text": "Inspecting the jettisoned cargo confirms a shocking detail: the Sardaukar carried custom child-sized restraint rings stamped with Bene Gesserit cipher seals—Reverend Mother Mohiam expected Alia.",
                        "next": "b1_a09_e22",
                    },
                ],
            },
            {
                "text": "[VOICE] Project a single low harmonic through the canyon dust to plant superstitious terror in the Bashar's mind.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your echoing command resonates off the cliff face straight into the officer's marrow, convincing him the child carries a desert curse so he forbids any trooper from laying rough hands on her.",
                        "next": "b1_a09_e21",
                    },
                    {
                        "text": "Crosswinds shear the higher overtones before the spell seals, startling the officer into slamming the heavy hatch shut while Alia still turns to mouth a final warning.",
                        "next": "b1_a09_e23",
                    },
                    {
                        "text": "Alia catches the exact pitch of your Voice and answers back in perfect octave resonance, reminding both you and the shaken Sardaukar that two Bene Gesserit weapons now hunt the throne.",
                        "next": "b1_a09_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e14",
        "title": "Sardaukar Interrogation in the Drop-Ship",
        "prose": (
            "Through the vibrating hull of the climbing Imperial carryall, sandstorm static hisses against armored ports as Alia sits strapped to a trooper's jump-seat far too large for her heels. "
            "Two bloodied Sardaukar watch her in uneasy silence while their Bashar leans forward, demanding how many legions Muad'Dib hides beyond the Shield Wall. "
            "Across the psychic thread forged in Other Memory, you feel your sister's cool pulse steadying—weighing whether to play a frightened desert waif or unleash the merciless tongue of ten thousand Reverend Mothers."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Guide Alia through shared memory-discipline to speak only calculated half-truths that panic Emperor Shaddam.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia recites inflated Fremen battle rosters laced with unsettlingly accurate descriptions of the Emperor's private chamber, reducing the hardened Bashar to sweating silence before they sight Arrakeen.",
                        "next": "b1_a09_e22",
                    },
                    {
                        "text": "An ambitious intelligence officer catches a subtle mismatch in her water-ration figures and seals her inside an acoustic hood, cutting off her chance to unsettle the escort.",
                        "next": "b1_a09_e23",
                    },
                    {
                        "text": "Listening through the distant ancestral echo, Jessica whispers in shock that Alia did not need your coaching—her phrasing already mirrors the cold diplomatic cruelty of ancient emperors.",
                        "next": "b1_a09_e24",
                    },
                ],
            },
            {
                "text": "Urge Alia to maintain childlike silence so Reverend Mother Mohiam underestimates her pre-born maturity.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hiding ten millennia behind wide, quiet eyes, Alia lulls the Sardaukar guards into relaxing their watch around her sleeve where a slender gom jabbar needle waits concealed.",
                        "next": "b1_a09_e23",
                    },
                    {
                        "text": "Refusing to answer provokes a frustrated corporal into striking her stillsuit collar, sparking a flash of terrifying ancestral rage that nearly breaks her silent mask prematurely.",
                        "next": "b1_a09_e24",
                    },
                    {
                        "text": "Silence shields her from rough soldiers, yet you know Mohiam's Truthsayer senses will pierce any childlike act the instant Alia steps inside Emperor Shaddam's metallic hutment.",
                        "next": "b1_a09_e22",
                    },
                ],
            },
            {
                "text": "Let Alia speak Baron Harkonnen's private blood-secrets aloud to drive a wedge between Corrino and Harkonnen officers.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "When Alia mocks the Baron's hidden spice-hoards on Giedi Prime, the Imperial Bashar quietly pockets the recording crystal, feeding Emperor Shaddam fresh poison against his Harkonnen vassal.",
                        "next": "b1_a09_e24",
                    },
                    {
                        "text": "A Harkonnen liaison riding in the jump-bay lunges forward to gag her before she names Giedi Prime's vaults, sparking an ugly scuffle across the swaying cargo deck.",
                        "next": "b1_a09_e22",
                    },
                    {
                        "text": "Even as the political wedge lands home, Alia lingers too fondly on the Baron's grotesque appetites—an eerie fascination with her grandfather's cruelty that chills Jessica to the bone.",
                        "next": "b1_a09_e23",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Anchor a quiet resonant thread across the desert air so Alia feels neither fear nor ancestral possession.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Across hundreds of kilometers of sunlit erg your calm presence steadies her heartbeat, letting her separate her own Atreides will from the clamoring Reverend Mothers inside the roaring cabin.",
                        "next": "b1_a09_e22",
                    },
                    {
                        "text": "The sustained mental reach stretches thin through the carryall's heavy steel shielding, leaving you dizzy with blinding spice migraines while the ship banks over the Shield Wall.",
                        "next": "b1_a09_e24",
                    },
                    {
                        "text": "Through that fragile bridge you glimpse the Arrakeen plain already swarming with Imperial flags—and realize the spacing of Shaddam's landing ships leaves a fatal blind alley on the stormward side.",
                        "next": "b1_a09_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e15",
        "title": "Water-Debt Across the Smoking Sietch",
        "prose": (
            "By mid-morning your sandworms shudder to a halt outside the scarred cliffs of the raided southern sietch. "
            "Shattered moisture seals hiss warm vapor into the greedy air while weeping Fremen carry their dead elders to the deathstills so the tribe's precious water will not be lost. "
            "Stilgar kneels beside the scorched lintel where Alia scratched three crisp battle-language glyphs with a flint shard before boarding the Imperial lander. "
            "Chani wipes soot from her cheek, her eyes hard as desert quartz as surviving naibs clamor for immediate, unsparing blood-vengeance."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Weep openly over the fallen elders' shrouds and reclaim their water-rings in ancient Fremen ceremony.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A hushed awe falls across the grieving cavern as Muad'Dib gives precious moisture to the dead; Stilgar bows deeply, binding every shaken southern clan to your disciplined command.",
                        "next": "b1_a09_e23",
                    },
                    {
                        "text": "Younger Fedaykin grow restless during the slow funerary chants, muttering that water rituals will not snatch Alia back from Emperor Shaddam's executioners on the northern plain.",
                        "next": "b1_a09_e24",
                    },
                    {
                        "text": "While gathering the elders' bronze water-rings, Chani discovers a tiny Sardaukar micro-tracker wedged into a cloak hem—left behind so orbital eyes could pinpoint your mourning rally.",
                        "next": "b1_a09_e17",
                    },
                ],
            },
            {
                "text": "Declare immediate tahaddi blood-debt against House Corrino and rally every southern tribe for the northern storm.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A thunderous roar of 'Ya Hya Chouhada!' shakes loose dust from the cracked ceiling as grief transmutes overnight into an unstoppable desert tide marching toward Arrakeen.",
                        "next": "b1_a09_e24",
                    },
                    {
                        "text": "Chani catches your sleeve in the tumult and warns softly that whipping exhausted families into frenzy will turn disciplined water-soldiers into blind fanatics who burn everything they conquer.",
                        "next": "b1_a09_e17",
                    },
                    {
                        "text": "Watching Stilgar's fierce ecstasy at your war-cry, you feel the last thin dyke holding back the galactic jihad crack straight down the center beneath your boots.",
                        "next": "b1_a09_e23",
                    },
                ],
            },
            {
                "text": "Prioritize repairing the cracked moisture seals and evacuating Kynes's hydrological records before moving north.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Orderly triage saves forty thousand liters of stored catchment water and preserves Kynes's irreplaceable soil-chemistry books, proving Atreides leadership protects life even amid ruin.",
                        "next": "b1_a09_e17",
                    },
                    {
                        "text": "Three fiery naibs accuse you of acting like an off-world quartermaster counting flasks while the Emperor's thugs parade your little sister through Arrakeen in irons.",
                        "next": "b1_a09_e23",
                    },
                    {
                        "text": "Rescuing the ecological ledgers uncovers a charred Sardaukar raid order: Imperial troops were explicitly instructed to smash wind-traps, proving Shaddam now knows Fremen seek to green Dune.",
                        "next": "b1_a09_e24",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Decode the wind-scoured boot impressions and Alia's flint glyphs to trace the exact carryall heading.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Reading sand-grain displacement alongside Alia's terse cipher reveals the Imperials lifted directly toward the flat plain below the Shield Wall—straight into the corridor of the gathering Coriolis tempest.",
                        "next": "b1_a09_e23",
                    },
                    {
                        "text": "Rising afternoon gusts blur the landing blast marks before your scouts can verify craft weight, forcing Stilgar to rely on slower ridge-runners to confirm enemy strength.",
                        "next": "b1_a09_e17",
                    },
                    {
                        "text": "Alia's third glyph is not a plea for rescue at all, but the ancient Caladan house-mark for 'Hold the spice hostage'—telling you she expects you to break the Guild first.",
                        "next": "b1_a09_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e16",
        "title": "Jessica's Cold Reckoning",
        "prose": (
            "Inside the shattered wind-trap alcove, dust motes drift through a jagged beam of pale southern light while Lady Jessica inspects the unbroken lock of Alia's sleeping chamber. "
            "No forced latch, no torn weave—only a single pale stillsuit ribbon knotted in the Bene Gesserit sign for deliberate departure. "
            "Jessica's face goes austere as carved marble, torn between maternal dread and the unforgiving knowledge that Reverend Mother Gaius Helen Mohiam sits in Emperor Shaddam's train, sworn by Sisterhood law to destroy any pre-born Abomination on sight."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Promise Jessica you will break through the Shield Wall yourself before Mohiam can lay a hand on Alia.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For a rare heartbeat Jessica drops the Reverend Mother's mask and grips your forearms fiercely, lending you every secret tactical vulnerability of Shaddam's personal guard.",
                        "next": "b1_a09_e24",
                    },
                    {
                        "text": "Jessica pulls away sharply and warns that charging blind out of filial rage is exactly the trap Count Fenring and Baron Harkonnen would build around a hostage child.",
                        "next": "b1_a09_e17",
                    },
                    {
                        "text": "Even as you swear the oath, you notice Jessica quietly slipping her own crysknife into her sash—prepared to confront her old teacher Mohiam herself if your storm fails.",
                        "next": "b1_a09_e18",
                    },
                ],
            },
            {
                "text": "Confront Jessica over whether her Bene Gesserit guilt makes her secretly fear what Alia has become.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unflinching candor strips away years of evasive polish; Jessica admits she dreads the ancestral swarm in Alia, yet vows she will never surrender her daughter to Wallach IX.",
                        "next": "b1_a09_e17",
                    },
                    {
                        "text": "Stung to the marrow, Jessica responds in razor-cold Truthsayer cadence, reminding you that drinking the Water of Life kept both you and the Fremen alive when Harkonnens hunted you.",
                        "next": "b1_a09_e18",
                    },
                    {
                        "text": "Beneath her sharp defense, you detect the tremor of an older terror: Jessica realizes she failed to prepare Alia for the male side of their bloodline—the Harkonnen shadow.",
                        "next": "b1_a09_e24",
                    },
                ],
            },
            {
                "text": "Ask Jessica to decode Mohiam's likely psychological play so you can use Alia's presence to unsettle the Emperor.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Channeling grief into surgical analysis, Jessica maps Mohiam's blind spots: revulsion at a pre-born child will rattle the Truthsayer's judgment right when Shaddam needs cool counsel most.",
                        "next": "b1_a09_e18",
                    },
                    {
                        "text": "Jessica's mouth twists with bitter irony as she asks when her gentle boy from Caladan learned to treat his four-year-old sister as an instrument of psychological warfare.",
                        "next": "b1_a09_e24",
                    },
                    {
                        "text": "As she sketches the Emperor's court, Jessica pauses suddenly—realizing Princess Irulan will also stand beside the throne, a trained Sister whose divided loyalties may offer a bloodless hinge.",
                        "next": "b1_a09_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e17",
        "title": "The Guild Heighliner Blockade in Orbit",
        "prose": (
            "\"Power over spice is power over every starship, every throne, and every banker's ledger; yet the beast who hoards spice without understanding Arrakis builds a palace upon quicksand.\" "
            "—from Collected Sayings of Muad'Dib by the Princess Irulan. "
            "Through captured smuggler macro-optics atop the southern escarpment, you count the pale silver crescents hanging in twilight orbit: thirty Great House troopships packed inside Spacing Guild Heighliners. "
            "CHOAM dividends have plunged into freefall after your Fedaykin halted northern spice harvests, and the entire Landsraad waits overhead like vultures circling a dying worm."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Broadcast an open desert frequency showing CHOAM observers that Fremen control every southern spice blow.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear broadcast rattles the orbiting Landsraad lords immediately; several minor Houses refuse to deploy drop-pods onto dunes where a single desert rider can bankrupt their spice quotas.",
                        "next": "b1_a06_e01",
                    },
                    {
                        "text": "Guild signal-jammers drown your transmission inside shrieking static within seconds, while Emperor Shaddam cites your defiance to demand unanimous Landsraad backing for an orbital quarantine.",
                        "next": "b1_a11_e01",
                    },
                    {
                        "text": "Though official channels mute you, a quiet reply bounces back along an encrypted Corrino historian's band—Princess Irulan is recording every word of your challenge for posterity.",
                        "next": "b1_a11_e02",
                    },
                ],
            },
            {
                "text": "Maintain absolute radio silence so the orbiting fleet marches blind into the coming Coriolis storm.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nothing unnerves spice-blind off-world commanders like an empty horizon; starved of targets, Emperor Shaddam's legions crowd tighter onto the Arrakeen plain beneath your gathering sandstorm.",
                        "next": "b1_a11_e01",
                    },
                    {
                        "text": "Stilgar worries that silence hands the initiative to Imperial propagandists who are already telling nervous sietch waverers that Muad'Dib died during the southern raid.",
                        "next": "b1_a11_e02",
                    },
                    {
                        "text": "Your silence forces the Guild Steersmen to lean harder on prescience—only to discover their future-sight hits a blinding wall wherever your name intersects the Arrakeen basin.",
                        "next": "b1_a06_e01",
                    },
                ],
            },
            {
                "text": "Offer secret smuggler brokerage chits promising safe spice shipments to neutral Great Houses who stay in orbit.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mercantile self-interest fractures Shaddam's coalition overnight; six wealthy CHOAM directors quietly instruct their captains to hold orbital station until the winner on Arrakis proves clear.",
                        "next": "b1_a11_e02",
                    },
                    {
                        "text": "Hardline Fremen captains bristle at bargaining with soft off-world merchants, muttering that a true Mahdi takes tribute at crysknife point rather than signing banker's chits.",
                        "next": "b1_a06_e01",
                    },
                    {
                        "text": "One brokered message returns signed not by a Duke but by an Ixian factor—revealing that the technocrats already suspect the Guild's monopoly over space travel is mortally fragile.",
                        "next": "b1_a11_e01",
                    },
                ],
            },
            {
                "text": "[MENTAT] Calculate Heighliner transport fees, Great House troop ratios, and Guild spice-burn rates to pinpoint their breaking threshold.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your cold ledger exposes the Imperium's soft underbelly: the Spacing Guild waived transport fees to assemble this fleet solely because they are terrified you will destroy Arrakis's spice permanently.",
                        "next": "b1_a11_e01",
                    },
                    {
                        "text": "Hidden Tleilaxu and Bene Gesserit shadow-accounts distort your economic model, leaving a narrow margin of uncertainty over how long Shaddam can finance a protracted siege.",
                        "next": "b1_a06_e01",
                    },
                    {
                        "text": "The arithmetic reveals the ultimate paradox of Empire: the Guild holds all thirty Great Houses captive inside its Heighliners—meaning whoever breaks the Guild instantly captures the whole Landsraad.",
                        "next": "b1_a11_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e18",
        "title": "The Imperial Ultimatum Seal",
        "prose": (
            "A gleaming brass courier-pod settles by suspensor onto the leeward flat outside the cavern, etched with the golden Lion of House Corrino and the triple diamond of CHOAM. "
            "Inside lies a formal Imperial writ bearing Emperor Shaddam IV's personal signature alongside an appended marginal note in Princess Irulan's crisp Bene Gesserit hand: surrender Muad'Dib in chains within twenty-four hours to guarantee safe spice resumption, or watch your captured four-year-old sister executed and every southern catchment basin salted from orbit. "
            "Baron Harkonnen's triumph drips from every legalistic syllable."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Shatter the Lion Seal underfoot and send back a single crysknife sheath empty of its blade.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every naib watching the ridge erupts in fierce approval; when the courier pod lifts back to orbit bearing only an unsheathed blade's promise, Baron Harkonnen loses his smug composure.",
                        "next": "b1_a11_e02",
                    },
                    {
                        "text": "Jessica warns sharply that raw theatrical defiance hands Emperor Shaddam political cover to order immediate orbital bombardment before your northern sandworms reach the Shield Wall.",
                        "next": "b1_a06_e02",
                    },
                    {
                        "text": "Tearing the parchment strips away a waxed backing sheet revealing a micro-scratched line from Irulan herself—quietly confirming that Shaddam's daughter refuses to endorse the murder of a child.",
                        "next": "b1_a11_e03",
                    },
                ],
            },
            {
                "text": "Reply formally as Duke Paul Atreides, invoking the Great Convention and demanding Kanly trial before the Landsraad.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Citing Great House law stalls the Emperor's orbital strike order instantly; Landsraad legalists in the Heighliners force Shaddam to prove he did not collude illegally with House Harkonnen.",
                        "next": "b1_a11_e03",
                    },
                    {
                        "text": "Fremen veterans mutter bitterly beneath their breath plugs, angered that their Mahdi still speaks the dead courtly grammar of off-world nobles who slaughtered Duke Leto.",
                        "next": "b1_a06_e02",
                    },
                    {
                        "text": "Your legal dispatch exposes an unintended truth to Princess Irulan: the rebel Muad'Dib is not an untamed desert fanatic, but the living ducal heir who can legally claim her hand and throne.",
                        "next": "b1_a11_e02",
                    },
                ],
            },
            {
                "text": "Answer only Princess Irulan's marginal note, warning that any blood spilled in the hutment ends House Corrino forever.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your targeted warning pierces straight through court protocol; Irulan quietly intervenes with her father's guards to keep Alia unharmed inside the royal audience chamber until the storm breaks.",
                        "next": "b1_a06_e02",
                    },
                    {
                        "text": "Baron Harkonnen intercepts the diplomatic strip first and roars with delighted malice, claiming the desert boy begs a princess for mercy because his Fedaykin lack steel.",
                        "next": "b1_a11_e02",
                    },
                    {
                        "text": "Speaking directly to Irulan initiates a silent chess match that will outlast Arrakeen—turning the Emperor's eldest daughter into the reluctant bridge between dead Corrino majesty and Atreides dominion.",
                        "next": "b1_a11_e03",
                    },
                ],
            },
            {
                "text": "[VOICE] Record a resonant audio seal onto the return cylinder pitched to unnerve Emperor Shaddam's Truthsayer and courtiers.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "When the gilded cylinder replays inside the Arrakeen hutment, your calibrated bass harmonics chill the Imperial aides and make Reverend Mother Mohiam realize a male Voice now rivals her order.",
                        "next": "b1_a11_e02",
                    },
                    {
                        "text": "Audio compression strips away half the delicate overtones in transit, leaving Shaddam suspicious rather than subdued and prompting him to double his personal Sardaukar ring.",
                        "next": "b1_a11_e03",
                    },
                    {
                        "text": "Irulan alone replays your vocal seal three times in private—recognizing Jessica's exact Wallach IX inflections fused with something colder and infinitely more dangerous to the throne.",
                        "next": "b1_a06_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e19",
        "title": "The CHOAM Directorship Ledger",
        "prose": (
            "By blue glowglobe light inside the command recess, Jessica spreads smuggled CHOAM proxy manifests beside captured Harkonnen harvest tallies. "
            "Every column tells a starker story than any battlefield map: galactic trade collapses within ninety days if Arrakis stops exporting melange, and Spacing Guild Navigators die in agony without continuous spice saturation. "
            "A Guild factor's silent diplomatic buoy already blinks offshore on the open erg, begging for private terms behind Emperor Shaddam's back. "
            "Jessica watches your reflection in the slate, waiting to see whether you strike the crown or its treasury."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Demand fifty-one percent of CHOAM voting shares and Imperial marriage legitimacy as the price of restoring spice.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica smiles with cool aristocratic pride; by framing your desert uprising inside CHOAM corporate law, you make toppling Emperor Shaddam profitable for every calculating lord in the Landsraad.",
                        "next": "b1_a11_e03",
                    },
                    {
                        "text": "Chani watches the numbers over your shoulder in quiet grief, seeing how swiftly the desert boy Usul is being replaced by an emperor counting shares in other people's blood.",
                        "next": "b1_a06_e03",
                    },
                    {
                        "text": "The Guild factor's coded return confirms your sharpest suspicion: the Navigators care nothing for Shaddam's dynasty, only for whether your new regime keeps the orange gas flowing.",
                        "next": "b1_a11_e04",
                    },
                ],
            },
            {
                "text": "Reject CHOAM patronage outright and vow to leave Arrakis an independent Fremen sanctuary closed to off-world greed.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Word of your refusal spreads like dry wildfire among the Fedaykin guards; they grip their crysknives fiercely, thrilled that Muad'Dib will never sell Dune's dunes to off-world merchants.",
                        "next": "b1_a06_e03",
                    },
                    {
                        "text": "Jessica warns bluntly that cutting off the Imperium without seizing the throne guarantees every Great House will unite to scorch Arrakis down to bedrock within a season.",
                        "next": "b1_a11_e04",
                    },
                    {
                        "text": "Even as you spurn the ledger, your prescient gaze reveals the bitter trap: refusing the throne does not stop the Fremen jihad—it merely unchains it without a helmsman.",
                        "next": "b1_a11_e03",
                    },
                ],
            },
            {
                "text": "Turn the Guild factor's secret inquiry into leverage by leaking his treachery to Emperor Shaddam's intelligence ring.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paranoia detonates between the Imperial pavilion and the orbiting Heighliners; furious Corrino ministers accuse the Guild of treason, paralyzing enemy air support on the eve of battle.",
                        "next": "b1_a11_e04",
                    },
                    {
                        "text": "Stung by the exposure, the furious Guild council slams every neutral back-channel shut and briefly accelerates troop drops onto the Arrakeen plain in cold retaliation.",
                        "next": "b1_a11_e03",
                    },
                    {
                        "text": "Jessica studies the fractured alliance with somber insight, noting that shattering trust between Throne and Guild leaves only one ultimate arbiter standing above humanity—the master of the spice.",
                        "next": "b1_a06_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e20",
        "title": "The Water of Death Formula",
        "prose": (
            "\"He who can destroy a thing has the real control of it.\" "
            "—from The Arrakis Awakening by the Princess Irulan. "
            "On a stone table stands a thick crystal vessel holding raw, unconverted Water of Life—the drowned bile of a stunted maker—beside pearlescent sandtrout gathered from Kynes's southern boundary. "
            "Jessica stares at the lethal pairing in breathless dread as you explain the chain reaction: poured into one pre-spice mass, this poison will sweep across the deep desert and extinguish melange forever."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Prepare twelve sealed delivery flasks and station Fedaykin teams atop the major southern pre-spice blows.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your ruthless preparation makes the threat utterly real—and because Guild Navigators see futures rather than bluffs, they instantly perceive the black void yawning over their spice supply.",
                        "next": "b1_a11_e04",
                    },
                    {
                        "text": "Stilgar steps backward with horror etched into every weathered line, begging you not to place Shai-Hulud's death-seed into mortal hands where one panicked slip could murder the world.",
                        "next": "b1_a06_e04",
                    },
                    {
                        "text": "Jessica touches the icy glass with trembling fingertips, realizing you have forged a weapon more terrible than Family Atomics—one that turns all of humanity into hostages of Dune.",
                        "next": "b1_a11_e05",
                    },
                ],
            },
            {
                "text": "Keep the chain reaction purely as a secret Mentat proof and refuse to arm any live poison canisters.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar exhales deeply in profound reverence, swearing that no true Fremen would ever poison the Maker's womb even to win a thousand Imperial thrones.",
                        "next": "b1_a06_e04",
                    },
                    {
                        "text": "Jessica warns quietly that Guild prescience will see straight through an unarmed bluff, leaving you forced to bleed ten times as many Fremen warriors on the Arrakeen plain.",
                        "next": "b1_a11_e05",
                    },
                    {
                        "text": "Even as you seal the flask away, a sobering truth settles in: merely discovering that spice can be sterilized forever strips the Spacing Guild of its ancient illusion of invulnerability.",
                        "next": "b1_a11_e04",
                    },
                ],
            },
            {
                "text": "Bind the deployment strictly to a three-key oath shared equally among yourself, Jessica, and Naib Stilgar.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sharing the terrible veto restrains imperial hubris while preserving lethal deterrence; both Jessica and Stilgar accept their bronze seals knowing no single obsession can doom Arrakis.",
                        "next": "b1_a11_e05",
                    },
                    {
                        "text": "Stilgar complains that a council of three hesitates when Sardaukar orbital batteries strike in seconds, questioning whether divided keys weaken the fear needed to break the Guild.",
                        "next": "b1_a11_e04",
                    },
                    {
                        "text": "As Jessica takes her key, she looks straight through your composure and recognizes that you bound yourself deliberately—already afraid of the tyrant future victories might carve out of you.",
                        "next": "b1_a06_e04",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Calibrate the exact sub-surface moisture threshold so a localized blow-kill proves the threat without harming deep erg worms.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Drawing on Liet-Kynes's aquifer boundaries and desert instinct, you design a surgical containment ring—capable of demonstrating total spice death to Guild Navigators without slaying the deep desert.",
                        "next": "b1_a11_e04",
                    },
                    {
                        "text": "Desert ecology refuses neat imperial fences; shifting subterranean sandtrout currents threaten to carry even a bounded spill farther than Kynes's charts predict, unsettling Stilgar's water-masters.",
                        "next": "b1_a06_e04",
                    },
                    {
                        "text": "In the precise balance between sandtrout and water you glimpse a distant, horrifying marvel: one day human flesh and sandtrout skin might merge to preserve Arrakis across millennia.",
                        "next": "b1_a11_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e21",
        "title": "Stilgar's Oath Before the Water-Rings",
        "prose": (
            "In the echoing main hall of the southern rallying cavern, Naib Stilgar stands motionless beneath the hanging bronze water-rings of fallen comrades. "
            "News of your spice-hostage strategy has rippled through the council of naibs like dry lightning. "
            "To Fremen bred on reverence for Shai-Hulud, threatening the Maker's life feels dangerously close to blasphemy—yet every warrior knows Emperor Shaddam's legions hold Alia captive and encircle the Shield Wall. "
            "Stilgar rests his palm over his crysknife and gazes straight into your eyes, seeking the man Usul inside the towering silhouette of Muad'Dib."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Speak as Usul, brother of Sietch Tabr, and ask Stilgar's counsel rather than commanding his obedience.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A fierce warmth lights Stilgar's weathered face as he clasps your forearm as an equal friend, pledging his tribe's spears not to a distant god but to a desert brother.",
                        "next": "b1_a06_e05",
                    },
                    {
                        "text": "Two ambitious young Fedaykin frown at seeing their Mahdi seek permission from an older naib, whispering that mercy and council belong to peaceful times now long dead.",
                        "next": "b1_a11_e05",
                    },
                    {
                        "text": "Chani watches the rare moment of brotherhood with wistful tenderness—knowing how swiftly imperial court etiquette will one day turn Stilgar from candid friend into bowing minister.",
                        "next": "b1_a11_e06",
                    },
                ],
            },
            {
                "text": "Remind the council that Shai-Hulud tests strength without pity, and claim full command as Lisan al-Gaib.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar drops cleanly to one knee and lays his drawn crysknife across your desert boots, unifying forty fractious naibs into a single razor-edged imperial army without another word of dissent.",
                        "next": "b1_a11_e05",
                    },
                    {
                        "text": "An elder from the deep Habbanya sietches refuses to kneel, barking that no off-world duke can claim ownership over the Maker's judgment before blood settles at Arrakeen.",
                        "next": "b1_a11_e06",
                    },
                    {
                        "text": "As Stilgar bows his proud gray head, a sharp sorrow pierces your victory: you have just watched a free desert naib die so an obedient imperial creature could be born.",
                        "next": "b1_a06_e05",
                    },
                ],
            },
            {
                "text": "Swear publicly on Chani's father's memory that no flask will be broken unless orbital fire strikes the desert.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invoking Liet-Kynes's sacred name quiets the hall instantly; Stilgar raises his fist to his chest and vows that Fremen will bleed willingly to spare the desert that final curse.",
                        "next": "b1_a11_e06",
                    },
                    {
                        "text": "Hard-eyed raiders object that swearing limits aloud weakens your bargaining hand against treacherous CHOAM agents who only respect men willing to burn everything without blinking.",
                        "next": "b1_a06_e05",
                    },
                    {
                        "text": "Chani squeezes your hand in quiet relief, yet notices your eyes lingering on the water-rings—already calculating how to honor Kynes's ecology while bending the entire galaxy to your will.",
                        "next": "b1_a11_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e22",
        "title": "Voice Across the Guild Relay",
        "prose": (
            "Inside a rock cleft shielded from direct orbital fire, a captured smuggler comm-array hums with blue static, locked onto the encrypted navigation band of the Spacing Guild flagship overhead. "
            "Through the speaker floats the damp, echoing hiss of a spice-gas tank and a Steersman's eerie, liquid voice demanding why a planetary rebel dares tamper with galactic commerce. "
            "Jessica stands beside the frequency dial, listening intently for subtle vocal tremors betraying how deeply the Navigators' own limited prescience has already terrified them."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_jessica",
        "options": [
            {
                "text": "State calmly that Water of Death teams stand positioned, and order the Guild to hold all Great House ships aloft.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A long, bubbling silence fills the speaker before the terrified Steersman gasps confirmation—their oracles have already stared into the abyss you built and dare not land another frigate.",
                        "next": "b1_a11_e06",
                    },
                    {
                        "text": "The Guild envoy snaps back that empty desert threats will not break ten thousand years of spacing law, slamming the carrier wave shut while high-orbit drives flare bright.",
                        "next": "b1_a06_e06",
                    },
                    {
                        "text": "Before the link dies, Jessica catches a hushed background whisper from a second Navigator—proving the Guild's own high council is already fracturing over whether to abandon Shaddam IV.",
                        "next": "b1_a11_e07",
                    },
                ],
            },
            {
                "text": "Propose a quiet Guild monopoly guarantee under Atreides rule in exchange for blind skies over the Shield Wall.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pragmatism triumphs over Imperial loyalty; the Steersman quietly agrees to blind orbital weather-scouts across the northern ridge, handing your storm-riders total tactical surprise.",
                        "next": "b1_a11_e07",
                    },
                    {
                        "text": "The suspicious Navigator demands immediate melange tribute upfront as proof of good faith, suspecting an Atreides trick designed to strand their Heighliners dry above Arrakis.",
                        "next": "b1_a06_e06",
                    },
                    {
                        "text": "Striking a secret pact with the Guild secures today's battle, yet Jessica warns grimly that every parasite you spare now will weave quiet conspiracies inside your future court.",
                        "next": "b1_a11_e06",
                    },
                ],
            },
            {
                "text": "Mock the Navigators as blind parasites trapped in amber tanks who failed to foresee the Kwisatz Haderach.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your ruthless diagnosis shatters their ancient mystique; humbled by a sight deeper than their own, the Guild envoy stammers an offer to mediate immediate truce terms with the Emperor.",
                        "next": "b1_a06_e06",
                    },
                    {
                        "text": "Wounded pride turns Guild caution into desperate venom; the Steersman vows to summon Tleilaxu and Ixian minds to end your prescient reign before another decade passes.",
                        "next": "b1_a11_e07",
                    },
                    {
                        "text": "Even as you humiliate the mutated Steersman, an eerie sympathy stirs in your chest—recognizing that prescience cages both Navigator and Kwisatz Haderach inside the same suffocating glass.",
                        "next": "b1_a11_e06",
                    },
                ],
            },
            {
                "text": "[VOICE] Tune your vocal resonance across the static carrier to strike directly at the Navigator's chemical craving for melange.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Pitching your syllables to the rhythm of spice-withdrawal panic, you reduce the mighty Guild Steersman to ragged obedience—extracting an iron oath that no orbital lance will fire on Arrakis.",
                        "next": "b1_a11_e06",
                    },
                    {
                        "text": "The alien aquatic physiology of the mutated tank-dweller resists human tonal hooks, forcing you to abandon compulsion mid-sentence before feedback burns out the smuggler transceiver.",
                        "next": "b1_a11_e07",
                    },
                    {
                        "text": "Jessica stares at the glowing transmitter in chilled awe: never in ten millennia had a Bene Gesserit dared bend a Guild Navigator's mind across raw orbital static.",
                        "next": "b1_a06_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e23",
        "title": "Alia's Message from the Emperor's Hutment",
        "prose": (
            "As sunset bruises the northern horizon purple, your signal scouts intercept an unencrypted Imperial weather-burst hijacked for twelve startling seconds. "
            "Over the roar of rising Coriolis wind rings Alia's unmistakable child-soprano, cool and gleefully unafraid from inside Emperor Shaddam's plated hutment on the Arrakeen plain. "
            "She names Baron Harkonnen standing fat beside the throne, mocks Reverend Mother Mohiam's trembling hands, and delivers your brotherly summons in crystalline battle-language: the Emperor's shields stand thin toward the Shield Wall gap, and the great storm is already awake."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Transmit a brief battle-cipher pulse confirming that your atomics and sandworms march into the storm tonight.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three crisp Atreides pulse-tones cut through the static; inside the metallic hutment Alia smiles so darkly that Baron Harkonnen steps backward behind his floating suspensors.",
                        "next": "b1_a11_e07",
                    },
                    {
                        "text": "Imperial directional arrays triangulate your transmission burst within heartbeats, sending two fast reconnaissance ornithopter wings roaring south across the darkening dune crests toward your ridge.",
                        "next": "b1_a06_e07",
                    },
                    {
                        "text": "Listening closely to the fading echo before Imperial officers kill the mic, you hear Princess Irulan softly shielding Alia from a guard's baton—confirming an unexpected ally inside the lion's den.",
                        "next": "b1_a11_e08",
                    },
                ],
            },
            {
                "text": "Command Alia in stern ancestral cadence to hide behind Irulan and avoid provoking Baron Harkonnen directly.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your protective tone reaches past the clamoring Reverend Mothers; Alia bows with deceptive docility beside Princess Irulan's gown, waiting patiently until your sandworms shatter the wall.",
                        "next": "b1_a06_e07",
                    },
                    {
                        "text": "Before the link cuts, Alia laughs bright and merciless into the microphone, promising that the Baron's blood belongs to the Atreides knife long before any formal duel begins.",
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": "Jessica whispers beside you that Alia cannot resist taunting Vladimir Harkonnen—not solely for vengeance, but because some dark echo inside her blood already recognizes his familiar cruelty.",
                        "next": "b1_a11_e07",
                    },
                ],
            },
            {
                "text": "Replay the hijacked weather-burst across every Fremen rallying camp to ignite unstoppable desert morale.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hearing a four-year-old girl laugh in the Padishah Emperor's face sweeps all lingering dread from the southern camps; ten thousand Fedaykin sharpen their crysknives chanting 'St. Alia of the Knife!'",
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": "Superstitious elders tremble rather than cheer at the uncanny adult malice in the toddler's voice, reviving dark sietch whispers about pre-born demons walking among mortal men.",
                        "next": "b1_a06_e07",
                    },
                    {
                        "text": "In turning your little sister's captivity into a holy war-hymn, you feel the myth of St. Alia crystallize—a temple cult that will one day grow far darker than your living sister.",
                        "next": "b1_a11_e07",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Reach through the static's lingering echo to map the hutment's interior layout through Alia's living eyes.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "For three blinding heartbeats you see through Alia's gaze: the unshielded blast doors, the exact placement of Shaddam's dais, and the thin steel bulkhead vulnerable to storm-blown sand.",
                        "next": "b1_a11_e07",
                    },
                    {
                        "text": "Reverend Mother Mohiam's furious mental presence slams across the channel like an iron shutter, throwing you back against the cave wall with ringing ears and crimson-streaked vision.",
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": "Across that shared sight you catch a staggering omission: standing quietly beside the Emperor's elbow is a small, ferret-faced man invisible to prescience—Count Hasimir Fenring, an assassin your oracle cannot read.",
                        "next": "b1_a06_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a09_e24",
        "title": "The Ultimatum Returned in Sand",
        "prose": (
            "Night descends cold across the southern basin as Fedaykin columns strap maker-hooks, thumpers, and Family Atomics onto waiting worm rigs. "
            "In your gauntleted hand rests your final reply to CHOAM, the Spacing Guild, and Emperor Shaddam IV: no ransom and no chains, only southern spice-sand sealed with the Atreides hawk and a single line naming the storm. "
            "Stilgar stands beside the lead thumper beneath the amber Coriolis horizon as one last choice sets the temper of the march that will shatter the Shield Wall."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Seal the hawk-ring over the sand and march north determined to topple Shaddam while restraining Fremen slaughter.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar salutes your iron discipline and passes strict battle-orders down the line: spare surrendering levies, strike the Sardaukar heart cleanly, and keep Arrakeen standing beneath the storm.",
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": "Blood-hungry raiders fresh from burying southern elders snarl at talk of restraint, warning that enemies spared beneath the Shield Wall will only plant knives in Atreides backs tomorrow.",
                        "next": "b1_a06_e08",
                    },
                    {
                        "text": "As the first giant sandworm crests the dune in roaring silver dust, you feel the crushing irony of your mercy—even the cleanest victory tonight unleashes sixty-one billion ghosts waiting beyond the stars.",
                        "next": "b1_a11_e01",
                    },
                ],
            },
            {
                "text": "Unleash the full fury of the Mahdi's prophecy so CHOAM, the Guild, and the Throne break in one terrifying night.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Thousands of blue-eyed warriors chant 'Muad'Dib!' into the rising gale as you leap onto the colossal Maker's rings, riding an irresistible wave of desert wrath straight toward Imperial history.",
                        "next": "b1_a11_e01",
                    },
                    {
                        "text": "Jessica pulls her hood close against the stinging grit and meets your gaze in sorrow, mourning the gentle Caladan boy swallowed forever inside the storm-god's banner.",
                        "next": "b1_a06_e08",
                    },
                    {
                        "text": "Overhead, Guild Navigators watching the timeline collapse into flame begin drafting frantic treaties—realizing too late that their own greed crowned a desert conqueror far harsher than House Corrino.",
                        "next": "b1_a11_e08",
                    },
                ],
            },
            {
                "text": "Hold the main strike column one hour longer to verify every qanat water-cache and ecological refuge stays hidden.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your methodical last check seals Kynes's southern vaults beneath fresh wind-blown dunes, guaranteeing that whether you live or die at Arrakeen, the green dream of Dune survives intact.",
                        "next": "b1_a06_e08",
                    },
                    {
                        "text": "Stilgar checks the rising barometer anxiously and urges haste, warning that delaying another hour risks missing the precise eye-wall timing needed to blind Imperial air cover.",
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": "During the brief delay a final Guild courier drops a blank surrender charter at your boots—proving that patient silence rattled the orbiting consortium more deeply than any threat.",
                        "next": "b1_a11_e01",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Walk the razor-thin golden thread between Alia's salvation, the Guild's submission, and the storm's exact breach.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Every shifting gust, worm-turn, and Imperial guard shift locks into luminous geometry; you set the exact detonation minute that breaks the Shield Wall and brings Alia safely back into your reach.",
                        "next": "b1_a11_e01",
                    },
                    {
                        "text": "A blinding blind-spot flares right inside the Emperor's pavilion where an unseen duelist waits beyond oracle sight, reminding you that even the Kwisatz Haderach must bleed in the dark.",
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": "Looking beyond tomorrow's triumph across three thousand years, you recoil for a fleeting breath from an impossible horizon—a vast sandtrout-sheathed tyrant walking a terrible Golden Path you are not yet ready to name.",
                        "next": "b1_a06_e08",
                    },
                ],
            },
        ],
    },
]
