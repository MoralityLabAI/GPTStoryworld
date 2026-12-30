#!/usr/bin/env python3
"""Book I (Dune) · Arc 03: Coriolis Storm, Stilltent Awakening, Kynes's Death & Stilgar's Troop."""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b1_a03_e01",
        "title": "Breath of the Coriolis",
        "prose": (
            '"A storm in the deep bled asks no man his lineage; it strips stone to dust and leaves only '
            'what knows how to bend." —From "Manual of Muad\'Dib" by the Princess Irulan. Behind the '
            'botanical testing station, Duncan Idaho\'s last stand still echoes through plasteel corridors '
            'as you wrench Kynes\'s borrowed ornithopter off the apron. Ahead rises an amber wall of '
            'wind-borne silica towering three thousand meters into the bruised sky. Harkonnen troop '
            'carriers close from the north while Jessica grips the crash harness beside you.'
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Dive straight into the storm's outer dust curtain where Harkonnen gunners cannot hold optical lock.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Yellow silt swallows the canopy as you trim the wings into the updraft. Behind you, Harkonnen lasgun sweeps slice harmlessly across empty shale while Jessica steadies her breath against the roar.",
                        "next": "b1_a03_e09",
                    },
                    {
                        "text": "Crosswinds slam the fuselage sideways and scorch the starboard actuator, forcing you to fight every control horn while Jessica braces the Fremkit straps against violent buffeting in the dark.",
                        "next": "b1_a03_e10",
                    },
                    {
                        "text": "The storm blinds your pursuers yet swallows Kynes's rear passage too, leaving a bitter certainty that the Imperial Planetologist stayed behind knowing no Harkonnen patrol would spare him.",
                        "next": "b1_a03_e11",
                    },
                ],
            },
            {
                "text": "Skim low across the basalt clefts using Caladan naval instrument discipline to stay below pursuit radar.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "You thread the canyon teeth by dial and altitude counter, slipping clear of the Sardaukar cutters before the leading squall drops a curtain of red grit across your wake.",
                        "next": "b1_a03_e10",
                    },
                    {
                        "text": "Static discharges scramble the compass needle and blister the wing-tips, proving how swiftly off-world instrumentation surrenders when Arrakis decides to scour iron down to bare bone.",
                        "next": "b1_a03_e11",
                    },
                    {
                        "text": "Jessica catches the ghost of Duke Leto's calm in your hands on the yoke, yet wonders silently whether Ducal method can outlast a planet built to erase Imperial law.",
                        "next": "b1_a03_e09",
                    },
                ],
            },
            {
                "text": "Climb briefly above the ridge to read the storm front and search for Kynes's promised escape signal.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "From the high crest you glimpse the shifting trough of cleaner air spiraling southward, giving you a clean bearing into the erg before pursuit thopters can climb.",
                        "next": "b1_a03_e11",
                    },
                    {
                        "text": "Searchlights rake across your belly struts and draw a burst of concussion fire, forcing a brutal wing-fold dive that rattles every literjon lashed behind the pilot's seat.",
                        "next": "b1_a03_e09",
                    },
                    {
                        "text": "No signal flare answers from the station roof; only Sardaukar silhouettes crowd the tunnel mouth, confirming Duncan bought your minutes with the last water of his body.",
                        "next": "b1_a03_e10",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the dune-wave pressure lines and ride the storm's leading thermal like a desert hawk.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Feathering the wings to match the sand-curtain's pulse, you let Arrakis itself lift the battered craft clean over the Shield Wall while your pursuers stall in blind turbulence.",
                        "next": "b1_a03_e09",
                    },
                    {
                        "text": "A sudden shear-pocket snaps one strut loose even as you ride the crest, reminding you that the desert grants passage only to those willing to shed every excess ounce.",
                        "next": "b1_a03_e10",
                    },
                    {
                        "text": "Jessica studies your relaxed shoulders with sudden unease, recognizing that your instincts have already begun to think in dune-lines rather than the ordered gardens of Caladan.",
                        "next": "b1_a03_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e02",
        "title": "Wings in the Sand-Tide",
        "prose": (
            "Inside the Coriolis tempest, day collapses into bruised copper twilight. Silica grains hammer "
            "the canopy like fine shot, etching frost across plasteel until sight shrinks to a pale glow. "
            "Static lightning snakes along the flexing wing-ribs, smelling of ozone and scorched melange. "
            "The gyroscopes spin uselessly in their gimbals while wind shear twists the tail assembly. "
            "Jessica holds her Bene Gesserit stillness beside you, refusing to let fear quicken her pulse "
            "as the altimeter drops toward unseen desert ridges."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Shut off the screaming instruments and steer purely by the rhythm of buffeting air against the wings.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Darkness quiets the cabin save for the howling grit; through your palms on the stick you feel the lifting thermal and bank clean away from a jagged ridge.",
                        "next": "b1_a03_e10",
                    },
                    {
                        "text": "Flying blind costs you precious altitude when a downdraft punches the tail, scraping the belly skids across a wind-scoured rock spine before the wings catch air again.",
                        "next": "b1_a03_e11",
                    },
                    {
                        "text": "Jessica whispers the Litany Against Fear beneath her breath, yet you notice she watches your hands rather than the glass—testing whether her son is still merely human.",
                        "next": "b1_a03_e12",
                    },
                ],
            },
            {
                "text": "Call out vector corrections in clipped Atreides flight-protocol and have Jessica balance trim manually.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shared discipline steadies the cabin; Jessica shifts the manual ballast levers on your count, pulling the ornithopter nose-up out of a blinding spiral with surgical precision.",
                        "next": "b1_a03_e11",
                    },
                    {
                        "text": "Wind shrieks louder than human speech inside the shuddering hull, drowning half your commands until Jessica must anticipate your banking angle by reading your shoulder muscles alone.",
                        "next": "b1_a03_e12",
                    },
                    {
                        "text": "Even as you fly as Duke's heir and Bene Gesserit adept, the storm peels away every illusion of command—reducing House Atreides to two fugitives inside howling dust.",
                        "next": "b1_a03_e10",
                    },
                ],
            },
            {
                "text": "Tuck the wings tight into a controlled storm-glide and sacrifice distance for structural survival.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Folded vanes take the gale along their strongest spars; the hull shudders but holds intact, letting the outer wall carry you beyond every Harkonnen search perimeter.",
                        "next": "b1_a03_e12",
                    },
                    {
                        "text": "You surrender altitude faster than planned and drop hard into a choking dust bowl, bruising ribs against the crash webbing while sand packs rapidly around the intake vents.",
                        "next": "b1_a03_e10",
                    },
                    {
                        "text": "In the sudden lull between gusts, you catch the scent of deep melange drifting through the seals—a quiet promise that survival here already rewires the blood.",
                        "next": "b1_a03_e11",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Let your vision slip half a heartbeat ahead to steer through the storm's unseen calm pockets.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Time splits into faint luminous echoes showing every shear-wave before it strikes; you bank two seconds early and thread an impossibly calm corridor straight into the deep erg.",
                        "next": "b1_a03_e10",
                    },
                    {
                        "text": "The prescient flash brings a knife-edge migraine and a momentary vision of burning fleets, jarring your grip just enough for a sand-wall to rip away the port wing-tip.",
                        "next": "b1_a03_e11",
                    },
                    {
                        "text": "You land with breath intact, yet a chill settles between your ribs: if the storm's chaos can be mapped before it arrives, what remains of free choice anywhere?",
                        "next": "b1_a03_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e03",
        "title": "The Stalled Drop into the Erg",
        "prose": (
            "Above the far edge of the Shield Wall, the starboard wing-motor coughs oily smoke and locks "
            "solid. Sand-blasted glass glows dull orange as you flare the remaining vanes over a ragged "
            "basin of crescent dunes and broken shale. Every kilogram you carry from this wreck will buy "
            "hours of life once the storm seals the sky, yet every wasted second risks having seven-hundred-kilometer "
            "gusts peel the stillsuit right off your flesh. Jessica unbuckles the Fremkit as the skids kiss rock."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Abandon the ornithopter immediately with only the sealed Fremkit, literjons, and crysknife before sand buries the hatch.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "You dive clear into the lee of a stone shelf seconds before the gale tumbles the fuselage down-slope, preserving every drop of water and every stillsuit seal intact.",
                        "next": "b1_a03_e11",
                    },
                    {
                        "text": "Sprinting bent double through stinging grit tears the hem of your cloak and nearly separates you from Jessica until her grip finds your wrist in the amber dark.",
                        "next": "b1_a03_e12",
                    },
                    {
                        "text": "Left behind in the shifting hull, the Atreides distress transponder dies unsignaled—severing your last mechanical tie to the Imperium and consigning your names to rumor.",
                        "next": "b1_a03_e13",
                    },
                ],
            },
            {
                "text": "Smash the ornithopter's Imperial homing beacon and strip its emergency water condenser before retreating to shelter.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Two swift blows shatter the transponder crystal while Jessica coils the spare tubing; no Harkonnen hunter-cruiser will trace this wreck once the storm exhausts itself.",
                        "next": "b1_a03_e12",
                    },
                    {
                        "text": "The extra minute lets scouring grit jam the hatch hinge, forcing you to kick the canopy frame free while sand needles draw thin crimson lines across your cheekbones.",
                        "next": "b1_a03_e13",
                    },
                    {
                        "text": "Erasing the beacon ensures the Baron assumes you perished in the dunes—yet it also blinds any loyal Atreides survivors still searching the southern basins for their Duke's heir.",
                        "next": "b1_a03_e11",
                    },
                ],
            },
            {
                "text": "Leave the thopter's faint locator ticking on low power as a false trail, then move downwind into rock cover.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "You rig the weak pulse to die in three hours and vanish across bare stone where footsteps leave no mold, drawing enemy patrols toward an empty sand-filled hull.",
                        "next": "b1_a03_e13",
                    },
                    {
                        "text": "Jessica frowns at the gamble as wind rips at your packs; if Sardaukar spotters reach the ridge before the dunes shift, the decoy brings hounds far too close.",
                        "next": "b1_a03_e11",
                    },
                    {
                        "text": "Even the desert seems to approve of the feint: within minutes a crescent drift swallows the cabin whole, turning your mechanical snare into an unmarked grave.",
                        "next": "b1_a03_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e04",
        "title": "Under the Sand-Shroud",
        "prose": (
            "The black stilltent inflates in a hollow beneath an overhanging shelf of sandstone, its "
            "micro-sandwich walls humming softly as moisture-recovery folds seal shut. Outside, the "
            "Coriolis roar turns muffled and heavy as tons of wind-driven sand pack over the fabric "
            "dome, burying you in cool breathless night. By the dim glow of a glowglobe turned low, "
            "Jessica empties the Fremkit's inner pouch and freezes—resting beside paracompass and "
            "thumper lies Duke Leto's black-hawk signet ring, tucked there by Doctor Yueh's trembling hand."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_DesertWay",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Slide your father's ducal signet onto your thumb in silence and accept the weight of a ruined House.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold metal settles against your knuckle; Jessica bows her head a fraction of an inch, honoring the new Duke Atreides even beneath six feet of suffocating desert sand.",
                        "next": "b1_a03_e12",
                    },
                    {
                        "text": "The ring feels loose on your thin youth's hand, and Jessica's sharp intake of breath betrays how fiercely grief still claws beneath her Bene Gesserit control.",
                        "next": "b1_a03_e13",
                    },
                    {
                        "text": "Wearing Yueh's final token binds you to a traitor's bitter bargain—proof that the Suk doctor betrayed your father's flesh while secretly preserving your father's vengeance.",
                        "next": "b1_a03_e14",
                    },
                ],
            },
            {
                "text": "Conceal the signet deep inside the Fremkit and inspect every stillsuit tube, paracompass, and water literjon first.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Titles evaporate faster than sweat in the erg; checking seals, catchpockets, and reclamation filters turns grief into cold desert craft that will keep both of you alive.",
                        "next": "b1_a03_e13",
                    },
                    {
                        "text": "Jessica's fingers linger on the hawk crest before you close the pouch, stung by how quickly you can shelve your father's memory beside sand-compactors and spare noseplugs.",
                        "next": "b1_a03_e14",
                    },
                    {
                        "text": "As you check the literjons, you realize the kit was packed not by an Imperial clerk but by someone who expected you to vanish permanently among the Fremen.",
                        "next": "b1_a03_e12",
                    },
                ],
            },
            {
                "text": "Press the ring into Jessica's palm and ask her to mourn Leto openly before the desert hardens you both.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A single quiet tear traces Jessica's cheek before her stillsuit catches its moisture; for one fragile minute in the buried dark, you remain mother and son rather than weapons.",
                        "next": "b1_a03_e14",
                    },
                    {
                        "text": "Jessica recoils from the softness, snapping her spine straight as she reminds you that weeping wastes water and weakens the vigilance that separates survival from Harkonnen knives.",
                        "next": "b1_a03_e12",
                    },
                    {
                        "text": "Her sorrow arrives on cue yet feels curiously measured—reminding you that even when a Bene Gesserit grieves, part of her mind watches the boy's reaction from behind glass.",
                        "next": "b1_a03_e13",
                    },
                ],
            },
            {
                "text": "[VOICE] Command Jessica's trembling hands to stillness so neither grief nor Bene Gesserit habit clouds your assessment.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your pitch strikes the precise resonant core beneath her training; Jessica's breath levels instantly, her eyes widening with awe as she recognizes mastery surpassing her own lessons.",
                        "next": "b1_a03_e12",
                    },
                    {
                        "text": "She obeys for half a heartbeat before fierce maternal anger flares in her gaze, warning you never again to turn the Sisterhood's compulsion casually upon your own mother.",
                        "next": "b1_a03_e13",
                    },
                    {
                        "text": "The ease with which her nerves answer your throat frightens you both; in the cramped dark, the balance of authority between teacher and child breaks beyond repair.",
                        "next": "b1_a03_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e05",
        "title": "The Stilltent Awakening",
        "prose": (
            '"To know the future absolutely is to be trapped inside that future as surely as stone traps '
            'the fossil." —From "Collected Sayings of Muad\'Dib" by the Princess Irulan. Recycled air '
            'inside the buried stilltent grows thick with spice from your skin and rations. Suddenly '
            'your Mentat awareness snaps wide—not merely calculating, but seeing. You know with '
            'bloodless certainty that Duke Leto is dead, yet no tears come. Time stretches before your '
            'unblinking eyes like jagged dunes hiding valleys of terrible purpose. Jessica recoils from '
            'the cold stranger staring back at her.'
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Speak your father's death flatly and trace the branching futures aloud to test every timeline against Mentat logic.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your voice drops into stark prophetic cadence as dates, troop routes, and desert faces snap into crystalline alignment; Jessica listens trembling, witnessing the birth of something far beyond Mentat.",
                        "next": "b1_a03_e13",
                    },
                    {
                        "text": "Jessica begs you to stop as your cold detachment slashes deeper than grief, accusing the spice of turning her son into a calculating freak without a human heart.",
                        "next": "b1_a03_e14",
                    },
                    {
                        "text": "Every probability you voice feels simultaneously remembered and invented—forcing a chilling question whether your sight discovers the road ahead or carves the trench everyone must walk.",
                        "next": "b1_a03_e15",
                    },
                ],
            },
            {
                "text": "Anchor yourself in physical breath and refuse to accept the visions as fixed fate while living choices remain.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You press your palms against the cool stilltent fabric until pulse and breathing reclaim the present moment, holding the terrible deluge at arm's length without losing clarity.",
                        "next": "b1_a03_e14",
                    },
                    {
                        "text": "Even as you shut out the glare, jagged fragments bleed behind your eyelids—blue eyes, a curved blade, a desert cave—mocking your insistence that tomorrow stays unshaped.",
                        "next": "b1_a03_e15",
                    },
                    {
                        "text": "Jessica mistakes your restraint for shock and reaches to comfort you, unaware that you are bracing against an avalanche of centuries waiting behind a single thin door.",
                        "next": "b1_a03_e13",
                    },
                ],
            },
            {
                "text": "Demand Jessica explain what the Bene Gesserit tried to breed inside your nerves before you surrender to the trance.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cornered in the dim glow, Jessica confesses the centuries-old Kwisatz Haderach program and her own defiant choice to bear Leto a son out of love instead of obedience.",
                        "next": "b1_a03_e15",
                    },
                    {
                        "text": "She insists you are premature and unready, warning that half-trained prescience destroys minds—yet her trembling hands confirm she fears what you already know.",
                        "next": "b1_a03_e13",
                    },
                    {
                        "text": "Her confession omits more than it answers; watching the flicker beneath her lashes, you realize the Sisterhood's breeding chart holds one far darker secret she still guards.",
                        "next": "b1_a03_e14",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the spice-tide down into the hidden valleys of time where even the Guild Navigators go blind.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Beyond the bright ridges of immediate survival, you glimpse both the deep trough of Sietch Tabr and a distant golden horizon demanding sacrifices no mortal Duke would choose.",
                        "next": "b1_a03_e13",
                    },
                    {
                        "text": "The plunge rips breath from your lungs and drops you onto one knee, cinnamon burning your throat as competing futures collide like storm fronts inside your skull.",
                        "next": "b1_a03_e14",
                    },
                    {
                        "text": "Amid the chaos stands one dark blind spot where your vision slides off like water off oiled glass—a silent warning that other powers move unseen across Arrakis.",
                        "next": "b1_a03_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e06",
        "title": "Banners of the Green Jihad",
        "prose": (
            "The spice-trance deepens inside the smothered stilltent until the black walls dissolve into "
            "starlight and smoke. You see green-and-black Atreides banners whipping across scorched "
            "temples on worlds you have never visited. Fanatic Fremen legions pour out of Heighliners, "
            "baying a desert name—Muad'Dib—as oceans boil and whole houses turn to ash in your honor. "
            "Every branch of survival seems to widen into holy war. Sweat beads beneath your catchpocket "
            "as you search the roaring torrent for a single path without blood."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Swear inside the trance to resist the fanatic flame even if restraint costs you the Lion Throne itself.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You claw backward from the roaring legions, fixing your will on mercy and containment until a faint, narrow trail appears between the dunes and the burning stars.",
                        "next": "b1_a03_e14",
                    },
                    {
                        "text": "Every time you bend a future away from conquest, the vision snaps back harder—showing the Jihad erupting even over your corpse if martyrdom seals the myth.",
                        "next": "b1_a03_e15",
                    },
                    {
                        "text": "Jessica hears you whisper of billions dead and assumes you speak of Atreides vengeance, never guessing you are already fighting the worship of men you have not yet met.",
                        "next": "b1_a03_e16",
                    },
                ],
            },
            {
                "text": "Accept the desert storm as the only blade sharp enough to break Shaddam Corrino and House Harkonnen.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Cold resolve settles over the trembling tent; if the Imperium chose treachery on Arrakis, then Arrakis will answer with a tempest no Sardaukar legion can contain.",
                        "next": "b1_a03_e15",
                    },
                    {
                        "text": "Your mother catches the sudden hardness around your mouth and chills, seeing how swiftly survival turns a grieving boy into a prophet willing to spend nations.",
                        "next": "b1_a03_e16",
                    },
                    {
                        "text": "The banners blaze brighter at your assent, yet beneath the triumph you glimpse Stilgar's proud face slowly hollowed out into a priest repeating litanies by rote.",
                        "next": "b1_a03_e14",
                    },
                ],
            },
            {
                "text": "Study the mechanics of the holy war coldly like a Mentat to isolate which triggers ignite Fremen zeal.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Treating prophecy as hydraulics rather than destiny lets you map the pressure valves—water scarcity, Missionaria legends, and the choked rage of an oppressed desert race.",
                        "next": "b1_a03_e16",
                    },
                    {
                        "text": "Logic strips away melodrama only to reveal a grimmer equation: humanity's long genetic stagnation craves violent mingling, and your name merely supplies the spark.",
                        "next": "b1_a03_e14",
                    },
                    {
                        "text": "Jessica listens to your clinical dissection of fanaticism and realizes with quiet dread that Thufir Hawat's Mentat schooling has fused with something far colder inside you.",
                        "next": "b1_a03_e15",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace every branching ridge to locate the exact moment when the Jihad becomes irreversible.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Across a labyrinth of shimmering dunes you pinpoint the nexus: a hidden rock cave, a knife duel in torchlight, and the choice between fleeing to Guild exile or claiming the tribe.",
                        "next": "b1_a03_e14",
                    },
                    {
                        "text": "The nexus burns like noon glare across salt; forcing your eyes open against it leaves blood at your nostril while the roaring chant of Muad'Dib rings in your ears.",
                        "next": "b1_a03_e15",
                    },
                    {
                        "text": "You find the turning point—only to realize that turning aside into exile would surrender Arrakis forever to Harkonnen slaughter and leave your unborn sister prey to the Sisterhood.",
                        "next": "b1_a03_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e07",
        "title": "Blood of the Baron",
        "prose": (
            '"The breeding ledger knows neither vendetta nor shame; it pairs wolf with hawk whenever the '
            'harvest demands sharper talons." —From the Azhar Book, Secret Genealogies of the Sisterhood. '
            "In the stilltent's stifling dusk, your Mentat computation locks onto a suppressed pattern in "
            "Jessica's posture, her bone structure, and the Reverend Mother's cryptic words on Caladan. "
            "The truth drops like a cold blade between you: Lady Jessica is the secret daughter of Baron "
            "Vladimir Harkonnen. You carry the blood of your father's murderer inside every cell."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Confront Jessica directly with the Baron's name and force the Sisterhood's buried ledger into the open.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Jessica goes pale as gypsum, unable to deny a truth she herself had never been permitted to confirm; facing it together strips the Bene Gesserit of their hidden leash.",
                        "next": "b1_a03_e15",
                    },
                    {
                        "text": "Her denial snaps out sharp and wounded before cracking under your unflinching gaze, leaving bitter silence humming louder than the buried wind outside the tent.",
                        "next": "b1_a03_e16",
                    },
                    {
                        "text": "You speak the Baron's name to wound the Sisterhood, yet feel a flicker of ancient, predatory hunger answer from deep inside your own bloodline—far too familiar for comfort.",
                        "next": "b1_a03_e09",
                    },
                ],
            },
            {
                "text": "Acknowledge the Harkonnen lineage without hatred and vow that your choices, not blood, define House Atreides.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Jessica exhales slowly as horror yields to fierce admiration; refusing blood-fatalism steadies you both against the dark inheritance waiting inside the breeding line.",
                        "next": "b1_a03_e16",
                    },
                    {
                        "text": "Your composure sounds noble in the dim tent, yet Jessica warns gently that Harkonnen cruelty is no idle myth—it lurks wherever pride imagines itself immune to corruption.",
                        "next": "b1_a03_e09",
                    },
                    {
                        "text": "Even while renouncing the Baron's spirit, you catch yourself calculating leverage over the Landsraad with a coldness Duke Leto would scarcely have recognized in his son.",
                        "next": "b1_a03_e15",
                    },
                ],
            },
            {
                "text": "Keep the deduction sealed behind your teeth for now, weighing how that hidden kinship might trap the Baron later.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You fold the revelation away like a concealed crysknife; Jessica remains unshaken for the trek ahead while you store the Baron's own blood-tie as future leverage.",
                        "next": "b1_a03_e09",
                    },
                    {
                        "text": "Jessica's trained eyes catch the sudden frost behind your smile and sense a secret withheld, sowing quiet wariness between mother and son at the worst hour.",
                        "next": "b1_a03_e15",
                    },
                    {
                        "text": "Keeping secrets from a Bene Gesserit teaches you their craft too well—for the first time you feel how easily hidden knowledge isolates a ruler from everyone he loves.",
                        "next": "b1_a03_e16",
                    },
                ],
            },
            {
                "text": "[MENTAT] Reconstruct the entire Bene Gesserit breeding matrix aloud to expose every trap laid around your bloodline.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Linking Mohiam's test, Jessica's rebellion, and Feyd-Rautha's bloodline into one clean deduction shatters the Sisterhood's mystery and equips you to outmaneuver Wallach IX.",
                        "next": "b1_a03_e15",
                    },
                    {
                        "text": "The clinical precision of your breakdown leaves Jessica shaking; hearing her love for Leto reduced to genetic deviations and missing daughters cuts deeper than any accusation.",
                        "next": "b1_a03_e16",
                    },
                    {
                        "text": "Your diagram closes every gap except one: if the Sisterhood bred Harkonnen cunning into Atreides nobility, then surviving Arrakis may awaken both halves at once.",
                        "next": "b1_a03_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e08",
        "title": "Pulse of the Unborn Sister",
        "prose": (
            "Quiet returns to the buried tent after the storm's peak passes overhead, leaving only the "
            "soft hiss of sand settling around the dome. Listening with hyper-acute spice-sharpened senses, "
            "you hear a second, feather-light pulse fluttering inside Jessica's womb—the daughter Duke Leto "
            "never lived to hold, already breathing melange-heavy silence. At the same instant a cold "
            "prescient jolt strikes across your temples: somewhere out on the scouring salt flats, "
            "Liet-Kynes lies abandoned by Harkonnen captors without water or stillsuit."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Speak softly of the child Jessica carries and swear to guard your unborn sister from the Sisterhood's designs.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica presses both hands over her belly in startled wonder, drawing renewed fierceness from your oath; whatever the desert demands, your sister will not belong to Wallach IX.",
                        "next": "b1_a03_e16",
                    },
                    {
                        "text": "Fear flickers behind Jessica's poise as she murmurs that spice saturation already alters a fetus in the womb—a warning neither of you yet knows how to measure.",
                        "next": "b1_a03_e09",
                    },
                    {
                        "text": "Even through fetal stillness, you sense an eerie wakefulness listening back from inside your mother's body—a pre-born shadow waiting for water far deadlier than rain.",
                        "next": "b1_a03_e10",
                    },
                ],
            },
            {
                "text": "Focus on the prescient jolt from the open erg and map where Kynes's loss leaves the Fremen tribes exposed.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You trace the political vacuum Kynes's death opens across the sietches, realizing that whoever inherits the Planetologist's ecological dream will hold the loyalty of every Naib.",
                        "next": "b1_a03_e10",
                    },
                    {
                        "text": "Jessica frowns at your sudden distance, reminding you that mourning a desert ally from afar cannot dig you out of six feet of packed silica at dawn.",
                        "next": "b1_a03_e16",
                    },
                    {
                        "text": "The vision offers no rescue for Kynes—only the harsh lesson that Arrakis recycles even its greatest prophets back into dust the moment their protection fails.",
                        "next": "b1_a03_e09",
                    },
                ],
            },
            {
                "text": "Urge Jessica to regulate her metabolism through prana-bindu so the spice-heavy air does not overwhelm the child.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica sinks into deep cellular discipline, slowing pulse and toxin uptake while expressing silent gratitude that your foresight still remembers tenderness for the unborn.",
                        "next": "b1_a03_e09",
                    },
                    {
                        "text": "She tries to filter the melange trace, yet whispers grimly that Arrakis lives in every breath and drop of reclaimed water—no prana-bindu wall can keep the desert wholly out.",
                        "next": "b1_a03_e10",
                    },
                    {
                        "text": "In moderating the child's chemistry, Jessica realizes how little she understands what desert trials lie ahead—or what terrible awakening a single cup of blue venom will trigger.",
                        "next": "b1_a03_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e09",
        "title": "False Dawn Over the Drift",
        "prose": (
            "False dawn bleeds cold silver across a reshaped basin when you force the sand-compactor "
            "shaft upward and break through the buried crust. Scouring winds have erased every ridge you "
            "mapped at dusk, leaving fresh razor-edged dunes stretching toward the distant black line "
            "of the Tuono escarpment. Your stillsuit catchpockets carry just enough water for one hard "
            "crossing if discipline holds. Far to the north, a lone Harkonnen patrol thopter beats "
            "high against the lightening sky."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Recover every pin, cloth-fold, and drop of condensed moisture from the stilltent before leaving a trace-free hollow.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "You fold the stilltent slick as a desert native and brush your sand-mound flat with your cloak, leaving nothing for either aerial spotters or sharp-eyed Fremen trackers to condemn.",
                        "next": "b1_a03_e17",
                    },
                    {
                        "text": "Lingering to reclaim the last drops from the moisture folds keeps you exposed as the sun crests the dunes, forcing a punishing sprint into the first shadow shelf.",
                        "next": "b1_a03_e18",
                    },
                    {
                        "text": "Jessica observes how instinctively you refuse to waste a thimble of moisture, sensing that the boy who left Castle Caladan has already begun to die in the sand.",
                        "next": "b1_a03_e19",
                    },
                ],
            },
            {
                "text": "Chart a straight forced march across the open flats toward the escarpment before midday heat peaks.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Driving hard in the cool hour eats half the distance to the dark basalt crags before solar glare forces every living creature on Arrakis into rock shadow.",
                        "next": "b1_a03_e18",
                    },
                    {
                        "text": "Speed betrays cadence; your boots strike too evenly on the crusted basin, forcing Jessica to pull you down behind a boulder until distant sand vibrations subside.",
                        "next": "b1_a03_e19",
                    },
                    {
                        "text": "Moving fast in plain sight spares you the heat, yet you feel unseen watchers along the high rim measuring every clumsy off-world stride through desert lenses.",
                        "next": "b1_a03_e17",
                    },
                ],
            },
            {
                "text": "Freeze under camouflaged sand-cloaks until the Harkonnen patrol turns back toward Arrakeen, then travel rock-to-rock.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Patience defeats altitude; the patrol sweeps blindly past your motionless gray-cloaked ridge and veers north, leaving the southern rock-chain clear for a cautious approach.",
                        "next": "b1_a03_e19",
                    },
                    {
                        "text": "Lying pinned beneath climbing sun bakes your shoulders through the stillsuit weave, costing precious water-salts even as the patrol drones away over the horizon.",
                        "next": "b1_a03_e17",
                    },
                    {
                        "text": "When the patrol fades, you spot tiny boot-scuffs on a nearby ledge that no wind erased—someone else watched that thopter pass from ten meters above your heads.",
                        "next": "b1_a03_e18",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the wind-scour patterns and buried plant roots to trace the hidden Fremen approach into Tuono Basin.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Following faint dry-lichen trails and sheltered rock-shelves, you bypass open drum-sand altogether and reach the escarpment shadow with your catchpockets still cool and full.",
                        "next": "b1_a03_e17",
                    },
                    {
                        "text": "The trail leads straight into a narrow box canyon where wind dies utterly—an ideal water-conserving route, and an even better killing box for Fremen sentries.",
                        "next": "b1_a03_e18",
                    },
                    {
                        "text": "Your effortless reading of desert clues convinces Jessica you are leaning on prescience rather than craft, though even you can no longer tell where sight ends and instinct begins.",
                        "next": "b1_a03_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e10",
        "title": "The Planetologist on the Pan",
        "prose": (
            '"No more terrible disaster could befall your people than for them to fall into the hands '
            'of a Hero." —Pardot Kynes, First Planetologist of Arrakis. Across the blinding salt pan '
            'miles south of your ridge—seen in raw spice-vision and confirmed by Fremen signal-echoes—'
            "Liet-Kynes crawls without stillsuit or water where Sardaukar and Harkonnen guards left him "
            "to the sun. Heat hallucinations summon his dead father's voice lecturing on planetary "
            "ecology, grass-binding roots, and the peril of messiahs while the desert floor trembles "
            "beneath his blistered palms."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Take Pardot Kynes's warning into your bones and swear never to become the blind Hero who ruins Arrakis.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The old Planetologist's caution steadies your ambition like cold iron; honoring Kynes means serving the living planet rather than bending its tribes into a suicidal crusade.",
                        "next": "b1_a03_e18",
                    },
                    {
                        "text": "Yet even as you embrace humility, Fremen lore rings back through the vision—whispering that a people starved for green water will forge a Hero whether you consent or refuse.",
                        "next": "b1_a03_e19",
                    },
                    {
                        "text": "Stilgar will one day honor Kynes's dream with fierce devotion, never realizing that the very prophecy binding him to you is the disaster old Pardot feared most.",
                        "next": "b1_a03_e20",
                    },
                ],
            },
            {
                "text": "Claim Kynes's greening dream as Atreides statecraft—promising water and ecological transformation to rally every sietch.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You grasp the deep ecology Kynes died protecting: qanats, dew-collectors, and patience measured in centuries—a covenant worth far more to Fremen Naibs than Imperial gold.",
                        "next": "b1_a03_e19",
                    },
                    {
                        "text": "Turning an ecological dream into a political banner risks accelerating change too swiftly; Jessica warns softly that greening the dunes also threatens the worms that make spice.",
                        "next": "b1_a03_e20",
                    },
                    {
                        "text": "Beneath Kynes's dying certainty lies a cruel paradox: the Baron believes he silenced a meddling bureaucrat, unaware he just handed the tribes an unbeatable martyr.",
                        "next": "b1_a03_e18",
                    },
                ],
            },
            {
                "text": "Study how Harkonnen arrogance murders its own Judge of the Change and turn that crime into Landsraad leverage.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your Mentat mind logs every detail of the Sardaukar complicity; exposing Shaddam's hand in Kynes's desert murder can crack the Imperium's legal shield when the hour arrives.",
                        "next": "b1_a03_e20",
                    },
                    {
                        "text": "Out here in the burning erg, Landsraad petitions sound hollow as dry gourds—only living water and sharp crysknives enforce law beyond the Shield Wall.",
                        "next": "b1_a03_e18",
                    },
                    {
                        "text": "Even Kynes's ghost seems to smile bleakly at your Imperial calculus; the Baron leaves no witnesses on the salt pan unless the desert itself keeps the ledger.",
                        "next": "b1_a03_e19",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Walk beside Kynes's fading mind for one heartbeat to inherit the secret link between sandtrout, water, and melange.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "In the blinding instant before the pan ruptures, Kynes's lifetime of desert science flashes whole into your sight—locking water, sandtrout, and Shai-Hulud into one unbreakable equation.",
                        "next": "b1_a03_e18",
                    },
                    {
                        "text": "Sunstroke and blistered thirst wash back through the vision until your own throat cracks dry, staggering you against the ridge while Jessica catches your elbow.",
                        "next": "b1_a03_e19",
                    },
                    {
                        "text": "With the ecological secret comes a devastating truth: whoever controls the sandtrout cycle can hold the entire Spacing Guild hostage—or starve the universe of spice forever.",
                        "next": "b1_a03_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e11",
        "title": "The Pre-Spice Blow",
        "prose": (
            "Far across the southern horizon, the blinding floor of the erg swells like a blister and "
            "bursts skyward in a silent column of ochre grit and violet-black vapor. Minutes later, a "
            "low subterranean thunder rolls through the soles of your boots, followed by a wind heavy "
            "with raw, intoxicating cinnamon. A pre-spice mass has blown—swallowing whatever lived above "
            "it, turning Liet-Kynes back into the desert's water cycle, and summoning every sandworm and "
            "harvest scanner within fifty leagues."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Bow your head in desert silence for Liet-Kynes and move upwind before the spice-plume draws Harkonnen spotters.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You mark the wind shift and pull Jessica into the lee of clean shale before airborne spice dust stains your cloaks or pulls scavenging patrols onto your track.",
                        "next": "b1_a03_e19",
                    },
                    {
                        "text": "The raw cinnamon gust hits your lungs anyway, setting your pulse hammering and making every shadow along the canyon rim blur with double-edged prescient mirage.",
                        "next": "b1_a03_e20",
                    },
                    {
                        "text": "Unknown to you, Chani and Stilgar's scouts watch the same distant plume with fierce grief—knowing the man who was father to Chani and Liet to the tribes has returned to Shai-Hulud.",
                        "next": "b1_a03_e21",
                    },
                ],
            },
            {
                "text": "Use the roaring spice blow as acoustic cover to cross an exposed gravel neck while every Maker turns south.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "While subterranean vibrations mask your footsteps and draw worms toward the erupted pan, you and Jessica cover three treacherous kilometers in unbroken shadow.",
                        "next": "b1_a03_e20",
                    },
                    {
                        "text": "Loose scree clatters louder than expected once the rumble fades, forcing both of you flat against sun-baked slate while distant ripples veer toward the escarpment.",
                        "next": "b1_a03_e21",
                    },
                    {
                        "text": "Jessica marvels at the tactical timing, yet murmurs that turning a friend's death-plume into transit cover proves how mercilessly Arrakis reshapes Atreides honor.",
                        "next": "b1_a03_e19",
                    },
                ],
            },
            {
                "text": "Breathe the drifting melange cloud deliberately to sharpen your sight and locate the nearest Fremen water-seal.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Unrefined spice burns cold behind your eyes, revealing the faint moisture shimmer and sentinel ledges carved high into the Tuono rock wall ahead.",
                        "next": "b1_a03_e21",
                    },
                    {
                        "text": "Raw melange overwhelms your stillsuit filter and sends nausea through your knees; Jessica catches your pack and forces water from the tube until your vision clears.",
                        "next": "b1_a03_e19",
                    },
                    {
                        "text": "Your eyes darken by a shade toward the ibad blue of the deep desert—a quiet mark that will make Fremen eyes pause before striking, and mark you forever.",
                        "next": "b1_a03_e20",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the blow's barometric shock and worm-migration wake to pick the one silent rock corridor into the ridge.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Reading how pressure waves deflect off buried bedrock, you thread the exact dry draw where neither sandworms nor Harkonnen carryalls dare follow, conserving half your water ration.",
                        "next": "b1_a03_e19",
                    },
                    {
                        "text": "The corridor climbs steeply across knife-edged shale that shreds your boot-soles, proving that even the desert's cleanest paths exact a toll in sweat and blood.",
                        "next": "b1_a03_e20",
                    },
                    {
                        "text": "At the top of the draw you spy faint wind-trap vents camouflaged in sandstone—proof that Kynes's people already hold these heights and have been tracking your every turn.",
                        "next": "b1_a03_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e12",
        "title": "Covenant of the Missionaria",
        "prose": (
            "Midday heat pins you inside a narrow overhang of fractured basalt where shadow smells of "
            "ancient dust and dry iron. Jessica checks the seal of her hood and speaks quietly of the "
            "Missionaria Protectiva—the Bene Gesserit corps that seeded prophecies across harsh worlds "
            "centuries ago so stranded sisters might survive. Among the Fremen, the legend waits ready "
            "to ignite: a Reverend Mother and her off-world son, the Lisan al-Gaib. Wearing that myth "
            "could save both your lives—or chain you to a fanatic avalanche."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Agree to wield the Missionaria Protectiva scriptures with Jessica until you secure water and sanctuary among the tribes.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Jessica drills you in the resonant Chakobsa phrases and liturgical cadences planted generations ago; by the time shadows lengthen, you carry an invisible shield sharper than steel.",
                        "next": "b1_a03_e20",
                    },
                    {
                        "text": "Repeating counterfeit scripture grates against Atreides honor, and Jessica warns that a single false cadence before a desert Sayyadina will expose the fraud instantly.",
                        "next": "b1_a03_e21",
                    },
                    {
                        "text": "You plan to use the prophecy as a temporary shelter—yet a darker voice inside your prescience whispers that once Stilgar kneels to the Lisan al-Gaib, he will never rise a free man.",
                        "next": "b1_a03_e22",
                    },
                ],
            },
            {
                "text": "Reject Bene Gesserit religious theater and insist on earning Fremen respect strictly through combat craft and desert discipline.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Jessica respects your fierce honesty and shifts instead to combat signals and prana-bindu contingencies—ready to bargain with Fremen Naibs as equals rather than pretended gods.",
                        "next": "b1_a03_e21",
                    },
                    {
                        "text": "She reminds you coolly that naked pride makes poor armor when twelve desert raiders want your body's water for their tribe's cisterns before sunset.",
                        "next": "b1_a03_e22",
                    },
                    {
                        "text": "Refusing the planted myth keeps your conscience cleaner, yet even your natural calm and stillsuit fit already echo the prophecies waiting in Fremen ears.",
                        "next": "b1_a03_e20",
                    },
                ],
            },
            {
                "text": "Adapt the prophecy to honor Kynes's ecological vision rather than messianic conquest, bending the legend toward water and life.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Linking Bene Gesserit litany to the living desert bridges two worlds; Jessica acknowledges that tying survival to Arrakis's ecology will bind the Naibs far deeper than fear.",
                        "next": "b1_a03_e22",
                    },
                    {
                        "text": "Jessica cautions that tampering with a Missionaria keystone mid-crisis invites unpredictable zeal—myth behaves like wildfire once you feed it fresh desert longing.",
                        "next": "b1_a03_e20",
                    },
                    {
                        "text": "You hope to tame fanaticism with green gardens, never quite escaping the irony that a paradise myth can send men into galactic war faster than vengeance ever could.",
                        "next": "b1_a03_e21",
                    },
                ],
            },
            {
                "text": "[VOICE] Rehearse the exact tonal register that disarms suspicion without triggering blind religious frenzy in hardened warriors.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Tuning overtones between humility and command, you find a register that makes Jessica's own breathing fall in step—authority strong enough to halt blades without begging worship.",
                        "next": "b1_a03_e20",
                    },
                    {
                        "text": "Holding back the full coercive edge of the Voice strains your parched throat in the dry shade, reminding you how easily exhaustion blunts vocal precision.",
                        "next": "b1_a03_e21",
                    },
                    {
                        "text": "Jessica nods in quiet awe, yet notes the subtle trap: whether you command men through Voice or through prophecy, the habit of shaping human wills grows intoxicating.",
                        "next": "b1_a03_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e13",
        "title": "Walking Without Rhythm",
        "prose": (
            "Three kilometers of unbroken golden sand separate your sun-baked sandstone island from the "
            "black serrated walls of the Tuono escarpment. Out here every regular footfall rings through "
            "the dunes like a dinner gong for Shai-Hulud. You study the erratic slip-faces of wind-blown "
            "crests and teach your muscles to abandon Imperial stride—step, drag, pause, stumble, slide—imitating "
            "the random slither of shifting desert grit. Beside you, Jessica watches your heels intently, "
            "unlearning decades of Bene Gesserit symmetry step by broken step."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Take the lead across the open dunes, breaking each stride into irregular pauses Jessica can mirror in your wake.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Your staggered footprints dissolve into the natural whispers of shifting silica; halfway across the basin the sand stays dead silent beneath your boots while the dark cliffs draw near.",
                        "next": "b1_a03_e21",
                    },
                    {
                        "text": "Exhaustion creeps into your calves as broken cadence burns twice the breath of normal walking, forcing a tense pause on a narrow wind-scoured crest while Jessica steadies her balance.",
                        "next": "b1_a03_e22",
                    },
                    {
                        "text": "High along the black escarpment, sharp eyes watching through oil-lens binoculars lower their rifles a fraction—puzzled by an off-world boy who walks like a child of the deep bled.",
                        "next": "b1_a03_e23",
                    },
                ],
            },
            {
                "text": "Let Jessica set the erratic sandwalk pace using prana-bindu muscle isolation while you scan the horizon for wormsign.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Jessica's total command of tendon and weight turns her gait into uncanny randomness, freeing your gaze to catch every wind-eddy and heat shimmer along the eastern dunes.",
                        "next": "b1_a03_e22",
                    },
                    {
                        "text": "Even Bene Gesserit mastery falters when loose scree gives way under her boot, sending a brief sliding cascade down the lee slope that makes both of you freeze breathless.",
                        "next": "b1_a03_e23",
                    },
                    {
                        "text": "Following behind your mother's precise artificial stumbles reminds you how differently she survives: where you listen to the desert, she conquers her own flesh to mimic it.",
                        "next": "b1_a03_e21",
                    },
                ],
            },
            {
                "text": "Skirt the longer chain of half-buried rock outcrops to minimize open sand crossings even at the price of water.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Stone stays mute beneath your soles; threading the jagged basalt bridge costs another hour of blistering thirst yet keeps both of you completely off the deep erg's acoustic skin.",
                        "next": "b1_a03_e23",
                    },
                    {
                        "text": "The detour drains your catchpockets down to bitter salt dregs and forces you to ration every sip through the nose-tube while heat haze blurs the canyon walls ahead.",
                        "next": "b1_a03_e21",
                    },
                    {
                        "text": "Avoiding the open sand keeps you safe from Shai-Hulud, yet herds you directly onto the narrow rocky bottleneck where desert raiders always set their watch.",
                        "next": "b1_a03_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e14",
        "title": "Drum-Sand Beneath the Heel",
        "prose": (
            "Without warning, the crusted yellow floor beneath Jessica's heel answers with a hollow, "
            "booming thrum—drum-sand, silica packed tight over a resonance pocket that broadcasts a "
            "footstep for kilometers. You freeze mid-stride as the vibration dies into breathless noon "
            "heat. Four leagues out in the flat erg, a silver-brown rooster-tail of dust lifts above "
            "the dunes and curves cleanly toward your position, plowing the desert like a dreadnought "
            "under full drive. Three hundred meters of bare sand still lie between you and rock."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Drop stealth entirely and sprint full-tilt with Jessica toward the jagged granite shelf before the worm closes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The race is pure lungs and tendon; you vault onto solid basalt with burning calves just as the sand boils twenty paces behind you in a blinding cyclone of cinnamon fume.",
                        "next": "b1_a03_e22",
                    },
                    {
                        "text": "Jessica's boot catches on buried shale ten meters short of safety, forcing you to pivot back and haul her upward as static ozone prickles every hair on your neck.",
                        "next": "b1_a03_e23",
                    },
                    {
                        "text": "Escaping by sheer speed leaves your stillsuit seals soaked in sweat and draws laughing murmurs from unseen ridge-watchers who expected outworlders to perish on the flat.",
                        "next": "b1_a03_e24",
                    },
                ],
            },
            {
                "text": "Throw your spare pack weight uphill off the drum-sand and pivot laterally onto softer windward slip-faces.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Soft powder muffles your retreating steps while the tumbling metal canister keeps the drum-sand singing long enough to bend the Maker's track forty degrees clear of your ridge.",
                        "next": "b1_a03_e23",
                    },
                    {
                        "text": "Sacrificing spare rations buys survival at steep cost; by the time you collapse into basalt shade, both literjons rattle half-empty against your hip.",
                        "next": "b1_a03_e24",
                    },
                    {
                        "text": "The giant worm slices cleanly through the decoy's pocket and surfaces briefly—a cathedral of crystal teeth whose majesty shakes Jessica far deeper than Harkonnen artillery ever did.",
                        "next": "b1_a03_e22",
                    },
                ],
            },
            {
                "text": "Hold absolute still-stone discipline for ten heartbeats to judge whether the Maker truly locked onto your vector.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nerves held like tempered steel pay off: without a second thrum, the monstrous plume veers half a kilometer west toward deeper spice-rich flats, leaving your path to stone open.",
                        "next": "b1_a03_e24",
                    },
                    {
                        "text": "Silence fails to fool the beast once drum-sand has spoken; precious seconds evaporate before you break into a desperate climb up crumbling talus with static lightning snapping behind your heels.",
                        "next": "b1_a03_e22",
                    },
                    {
                        "text": "Standing calm while a four-hundred-meter god of the erg charges straight at you breaks something fragile inside Jessica—she sees her boy no longer fears death the way humans should.",
                        "next": "b1_a03_e23",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the dune's grain color to spot the drum-sand seam and cut diagonally along its silent bedrock skirt.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Spotting the paler salt-crust boundary instantly, you pull Jessica three paces left onto dead gravel and glide cleanly into the basalt cleft before the Maker even shifts heading.",
                        "next": "b1_a03_e22",
                    },
                    {
                        "text": "The narrow bedrock skirt ends in a two-meter drop that bruises your shoulder on landing, yet keeps every grain silent while the massive sand-wave surges harmlessly past below.",
                        "next": "b1_a03_e23",
                    },
                    {
                        "text": "Stilgar's scouts crouched in the rocks above exchange stunned hand-signals; no water-fat off-worlder should know the color of drum-sand without twenty winters in the bled.",
                        "next": "b1_a03_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e15",
        "title": "The Thumper and the Grandfather",
        "prose": (
            '"Bless the Maker and His water. Bless the coming and going of Him. May His passage cleanse '
            'the world." —Fremen Litany of the Deep Bled. Pinned beneath an exposed chalk lip with a '
            "prowling sandworm circling the flats below, you pull the coiled spring-loaded thumper from "
            "Kynes's Fremkit. Driven into a neighboring dune crest, its mechanical plunger will hammer "
            "steady heartbeats into the sand—summoning the four-hundred-meter Grandfather Maker away "
            "from your ledge so you can make the final climb to the Tuono rim."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Plant the thumper on the windward dune shoulder, release its catch, and climb immediately while the rhythm builds.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Thump—thump—thump: the mechanical cadence summons a towering avalanche of sand and glittering crystal teeth across the far dune, clearing the scree slope for your rapid ascent.",
                        "next": "b1_a03_e23",
                    },
                    {
                        "text": "The thumper's stake tilts in loose grit and stutters after four strokes, barely holding the giant worm's attention while you and Jessica scramble hand over bruised hand up the cliff.",
                        "next": "b1_a03_e24",
                    },
                    {
                        "text": "Up on the shadowed ledge, Chani lowers her maula pistol an inch as she watches the Maker crest—recognizing Kynes's own hand-carved thumper stamp in your unfamiliar hands.",
                        "next": "b1_a03_e17",
                    },
                ],
            },
            {
                "text": "Wait until the Grandfather rises near the ledge so you can study the ring-segments and maker-hook geometry up close.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "As the vast segmented flank surges past twenty paces away, you see how an open ring-scale exposes tender flesh to abrasive sand—the exact mechanical secret behind sandworm riding.",
                        "next": "b1_a03_e24",
                    },
                    {
                        "text": "A blast of superheated cinnamon air slams you back against the chalk wall, scorching your eyes and forcing Jessica to yank you into a narrow fissure before the tail-wake hits.",
                        "next": "b1_a03_e17",
                    },
                    {
                        "text": "Staring straight into Shai-Hulud's furnace mouth awakens an inexplicable thrill rather than terror—as though some future version of your blood already knows how worm-hide feels.",
                        "next": "b1_a03_e23",
                    },
                ],
            },
            {
                "text": "Save the thumper for a deadlier crossing and instead roll heavy shale boulders down the distant gully to divert the worm.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Two bounding slabs crash into the southern trough and draw the circling ripple away from your base, leaving Kynes's precious Fremkit gear intact inside your pack.",
                        "next": "b1_a03_e17",
                    },
                    {
                        "text": "The brief rockslide holds the Maker's curiosity for mere seconds before it doubles back toward the chalk cliff, leaving you drenched in adrenaline as you haul onto higher stone.",
                        "next": "b1_a03_e23",
                    },
                    {
                        "text": "Rolling loose shale announces your exact ledge to every sentinel above—you escape the worm's mouth only to step directly into the sights of Stilgar's waiting rifles.",
                        "next": "b1_a03_e24",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Time the thumper strike to the exact second a hidden cavern ridge opens behind the worm's turn.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "You release the plunger on a silent count of three; the Grandfather pivots with uncanny precision, unveiling a wind-swept notch that carries you straight up toward Stilgar's hidden path.",
                        "next": "b1_a03_e23",
                    },
                    {
                        "text": "The prescient overlay flickers between this worm and a thousand worms charging across a shattered Shield Wall—nearly blinding you with future dust while real grit lashes your visor.",
                        "next": "b1_a03_e24",
                    },
                    {
                        "text": "Using oracle sight to shepherd a living desert god feels magnificent and monstrous at once; behind you, Jessica whispers a Bene Gesserit prayer she has not spoken in twenty years.",
                        "next": "b1_a03_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e16",
        "title": "Chimney of the Tuono Rim",
        "prose": (
            "Dusk stains the eastern dunes indigo as you haul bruised knuckles up a narrow sandstone "
            "chimney carved into the face of the Tuono escarpment. Below, the open erg cools rapidly "
            "and breathes out wisps of cinnamon haze. Halfway up the fissure, your spice-sharpened nose "
            "catches three impossible scents drifting down from the dark ledge overhead: bitter spice-coffee, "
            "oiled leather, and the tight, dry musk of sealed stillsuits. You are no longer alone on "
            "this cliff."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Signal Jessica with silent Atreides battle-hand and climb straight onto the open ledge with palms visible and empty.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Honest poise disarms the first trigger finger; you crest the lip unhurried with hands wide, earning a low grunt of wary curiosity from the shadowed cloaks ringing the rim.",
                        "next": "b1_a03_e24",
                    },
                    {
                        "text": "Stepping openly onto high ground strips away every tactical cover; four maula pistols click to full cock in the dusk before your second boot even touches level rock.",
                        "next": "b1_a03_e17",
                    },
                    {
                        "text": "Your open palms honor Duke Leto's code of parley, yet you catch Jessica subtly shifting her weight onto her front foot—ready to kill if desert custom scorns courtesy.",
                        "next": "b1_a03_e18",
                    },
                ],
            },
            {
                "text": "Pause beneath the overhang and call upward in clear Chakobsa greeting, announcing that Liet-Kynes sent you southward.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Liet's name halts a whispered ambush in mid-breath; stones shift softly above as a deep, gravelly voice bids the outworlders show their faces under the rising first moon.",
                        "next": "b1_a03_e17",
                    },
                    {
                        "text": "An angry snarl answers from the high shadows—someone accuses you of stealing a dead friend's name to beg water, demanding you drop your packs before ascending another inch.",
                        "next": "b1_a03_e18",
                    },
                    {
                        "text": "Speaking Chakobsa in this canyon unlocks an older door than you intended; hushed murmurs ripple from rock to rock, testing whether your accent matches prophecies of the off-worlder.",
                        "next": "b1_a03_e24",
                    },
                ],
            },
            {
                "text": "Split quietly along a parallel shale crevice to flank the upper overhang before making contact with the hidden troop.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your flanking climb puts you level with their rear sentry in near silence, proving before a single word is spoken that Harkonnen hunters did not train your feet.",
                        "next": "b1_a03_e18",
                    },
                    {
                        "text": "Fremen never leave a back door unguarded; a slender figure drops silently onto the shale behind you with a maula barrel pressed firmly below your right ear.",
                        "next": "b1_a03_e24",
                    },
                    {
                        "text": "Moving like a predator earns grudging tactical respect from Stilgar's veterans, even as one furious young warrior swears you tried to creep upon the troop like a Harkonnen spy.",
                        "next": "b1_a03_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e17",
        "title": "Eyes in the Gray Stone",
        "prose": (
            "The twilight boulders around the Tuono ledge unfold into armed men. Twelve Fremen rise out "
            "of mottled rock-cloth robes without scraping a pebble, maula pistols steady and crysknives "
            "half-drawn at their waists. Beneath every hood gleam eyes of solid, depthless blue-within-blue—"
            "the Eyes of Ibad. Their leader steps forward, lean as whipcord and scarred along the cheek: "
            "Stilgar, Naib of Sietch Tabr. His dark gaze sweeps past Jessica and locks onto the clean, "
            "desert-fitted seals of your stillsuit."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Meet Stilgar's eyes calmly and name yourself Paul Atreides, asking sanctuary under the ancient law of the desert.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Stilgar studies your unblinking stance and recalls Duke Leto's respect for Fremen water-custom at Arrakeen; he motions his raiders to hold fire while he hears your claim.",
                        "next": "b1_a04_e01",
                    },
                    {
                        "text": "A sharp hiss rises from the rear ranks as warriors sneer at fallen Great House titles—reminding you that out here a Duke's son holds no rank beyond the water in his flesh.",
                        "next": "b1_a04_e02",
                    },
                    {
                        "text": "Naming House Atreides loud enough for the canyon winds to carry sets Stilgar calculating more than mercy: if the Baron thinks Paul dead, holding you alive shifts the secret balance of Arrakis.",
                        "next": "b1_a08_e01",
                    },
                ],
            },
            {
                "text": "Point out that you wore your stillsuit slip-fashion without instruction and speak of the Harkonnen ambush at Arrakeen.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Stilgar's brow furrows as he inspects your boot-pumps and shoulder seals; hearing exact details of Sardaukar collusion convinces him your mind carries intelligence priceless to every sietch.",
                        "next": "b1_a04_e02",
                    },
                    {
                        "text": "Suspicion sharpens among his troop—some whisper that only a trained Imperial spy or witch-born trickster could survive a Coriolis storm and read stillsuit rigging overnight.",
                        "next": "b1_a08_e01",
                    },
                    {
                        "text": "Mentioning how your suit fits awakens an uneasy murmur of Missionaria prophecy behind Stilgar's back—'He shall know your ways as though born to them'—making the Naib's grip tighten.",
                        "next": "b1_a04_e01",
                    },
                ],
            },
            {
                "text": "Step half a pace in front of Jessica so Stilgar's troop reads your defiance before anyone reaches for her.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Fierce loyalty wins instant grudging nods from desert men who prize courage above birthright; Stilgar lowers his pistol an inch, curious to test this young desert hawk.",
                        "next": "b1_a04_e01",
                    },
                    {
                        "text": "Your protective stance provokes a burly warrior named Jamis to step forward grinning with his hand on his knife, eager to test how quickly a soft boy bleeds on stone.",
                        "next": "b1_a04_e02",
                    },
                    {
                        "text": "Behind you, Jessica softly shifts her breathing; she appreciates your courage yet knows Stilgar now pegs her as helpless cargo unless she proves her own lethality within minutes.",
                        "next": "b1_a08_e01",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop a single resonant syllable into Stilgar's chest so his trigger finger pauses long enough for reason to enter.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Stilgar's thumb freezes over the maula safety before his conscious mind registers why; startled awe flashes across his blue eyes as he lowers the barrel and demands to know your art.",
                        "next": "b1_a04_e01",
                    },
                    {
                        "text": "Fremen suspicion of off-world witchcraft flares instantly when Stilgar realizes his hand moved against his will—six more knives rasp clear of sheaths before you finish speaking.",
                        "next": "b1_a04_e02",
                    },
                    {
                        "text": "Chani watches from the upper rim and catches the exact instant Stilgar's knuckles locked—realizing these fugitives wield an invisible weapon that neither Baron nor Emperor has ever mastered.",
                        "next": "b1_a08_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e18",
        "title": "The Water-Price of Mercy",
        "prose": (
            "Stilgar circles you slowly along the sandstone shelf, weighing flesh and shadow with the "
            "unsentimental math of a dry planet. 'The lad has promise,' he tells his men in gravelly "
            "Galach. 'He wears his suit desert-fashion and moves lightly on rock. We can teach him the "
            "sietch.' Then his blue-within-blue gaze turns cold as basalt toward Jessica. 'The woman "
            "is past youth—she would drain our rations and slow our march. Her water belongs to the "
            "tribe.' Blades shift across the twilight rim."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Warn Stilgar calmly that Lady Jessica carries combat skills worth a hundred desert fighters and stands under your oath.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You speak in the crisp ledger of survival rather than sentimental pleading; Stilgar tilts his head, intrigued enough by the promise of new warfare arts to stay his warriors' blades.",
                        "next": "b1_a04_e02",
                    },
                    {
                        "text": "A mocking laugh breaks from the troop—no off-world concubine could outfight a desert Fedaykin, they jeer, daring Jessica to back her son's boast with naked hands.",
                        "next": "b1_a04_e03",
                    },
                    {
                        "text": "Even as you defend your mother's worth in tactical terms, you recognize how swiftly Arrakis turns human devotion into a bargain weighed in liters and lethal utility.",
                        "next": "b1_a08_e02",
                    },
                ],
            },
            {
                "text": "Invoke the sacred desert memory of Liet-Kynes and promise to share the ecological future Kynes died protecting.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "At the mention of Liet's secret dream of open water and green dunes, stillness drops over the rim; Stilgar lowers his blade, recognizing words no Harkonnen spy could counterfeit.",
                        "next": "b1_a04_e03",
                    },
                    {
                        "text": "Stilgar's eyes narrow in fierce warning: the dream of Liet belongs to the Fremen alone, and speaking it lightly on a canyon ledge invites swift judgment unless you prove your blood.",
                        "next": "b1_a08_e02",
                    },
                    {
                        "text": "Invoking Kynes's green paradise buys Jessica's life on the spot, yet binds your own fate to a planetary promise whose hidden price neither Stilgar nor the Guild yet comprehends.",
                        "next": "b1_a04_e02",
                    },
                ],
            },
            {
                "text": "Stand aside half a step and give Jessica the subtle finger-sign to show Stilgar's troop exactly who they threaten.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Trusting your mother's deadly prana-bindu training lets her claim respect in her own name; before Stilgar finishes his sentence, Jessica is already coiling like a sand-viper.",
                        "next": "b1_a04_e02",
                    },
                    {
                        "text": "Stepping clear looks like cowardice to the hotter-blooded raiders—drawing sharp, scornful shouts from Jamis across the darkening rim even as Stilgar notices Jessica's unsettling predatory calm.",
                        "next": "b1_a04_e03",
                    },
                    {
                        "text": "Stepping back reveals a stark political truth: if Jessica wins her own sanctuary through Bene Gesserit violence, the tribe will fear her as a Sayyadina witch long before they trust you.",
                        "next": "b1_a08_e02",
                    },
                ],
            },
            {
                "text": "[VOICE] Anchor the harsh pitch of desert command and order Stilgar to sheath his steel before he commits a fatal mistake.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Stilgar's wrist snaps downward and slides his crysknife home before he catches his breath; stunned silence ripples across the cliff as a proud Naib realizes a boy just commanded his arm.",
                        "next": "b1_a04_e02",
                    },
                    {
                        "text": "Rage floods Stilgar's weathered face the instant compulsion lifts—no one uses voice-sorcery on a Naib of Tabr without answering for it before the troop.",
                        "next": "b1_a04_e03",
                    },
                    {
                        "text": "Compelling Stilgar saves Jessica's water today, yet plants a quiet hairline fracture between reverence and dread that will shadow every council you hold with him afterward.",
                        "next": "b1_a08_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e19",
        "title": "Pitch Against the Crysknife",
        "prose": (
            "Night wind rises through the Tuono cleft, whistling dryly past twelve drawn weapons as "
            "Stilgar's raiders tighten their semicircle around you and Jessica. Behind her veil, your "
            "mother taps two rapid strokes against her wrist—Bene Gesserit silent code warning that "
            "Stilgar's discipline is razor-tight and raw compulsion will trigger immediate violence unless "
            "calibrated to the precise tremor of his pride. One misplaced syllable will spill Atreides "
            "blood across the rock before the second moon clears the ridge."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Answer Jessica's code and blend quiet deference with factual precision, speaking of Rabban's coming purge across the sietches.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "No sorcery touches your tone—only stark intelligence on Harkonnen troop deployments and Sardaukar disguises; Stilgar's jaw tightens as he recognizes an ally who understands imperial war.",
                        "next": "b1_a04_e03",
                    },
                    {
                        "text": "Several raiders scoff that Harkonnen thugs have hunted the erg for eighty years without finding Tabr, questioning why a fugitive lordling thinks his warnings buy tribal water.",
                        "next": "b1_a04_e04",
                    },
                    {
                        "text": "Speaking of Baron Harkonnen's brutality reminds Stilgar of the secret spice bribes keeping Guild satellites blind—a fragile roof over the southern deserts that Rabban's fury now threatens.",
                        "next": "b1_a08_e03",
                    },
                ],
            },
            {
                "text": "Let Jessica deploy the Missionaria liturgical phrasing first while you read the micro-shifts across every warrior's stance.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Jessica's honeyed contralto drops three ancient Chakobsa words into the cold air; half the troop drops their eyes instinctively while Stilgar whispers 'Sayyadina' under his breath.",
                        "next": "b1_a04_e04",
                    },
                    {
                        "text": "Stilgar resists the liturgical pull by sheer grit, barking at his men not to let off-world silver tongues turn their heads before the strangers prove their value in flesh.",
                        "next": "b1_a04_e03",
                    },
                    {
                        "text": "Watching hardened desert fighters flinch at a Bene Gesserit seed planted ten centuries ago confirms your darkest fear: these men are primed for a Messiah like dry tinder for a spark.",
                        "next": "b1_a08_e03",
                    },
                ],
            },
            {
                "text": "Refuse all vocal manipulation and step into open knife-stance, offering to meet Stilgar's best fighter unarmed.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Clean Atreides courage without hidden tricks wins Stilgar's rare smile; he waves back three eager youths, preferring to test a poised swordsman inside the Cave of Ridges.",
                        "next": "b1_a04_e03",
                    },
                    {
                        "text": "Jamis lunges half a pace forward with eyes blazing, swearing the arrogant boy has already invoked desert challenge law and must answer with steel before sunrise.",
                        "next": "b1_a04_e04",
                    },
                    {
                        "text": "Jessica hides her dismay behind Bene Gesserit calm; refusing her subtle levers means you must win these tribes the hard way—through muscle, blood, and unforgiving desert law.",
                        "next": "b1_a08_e03",
                    },
                ],
            },
            {
                "text": "[VOICE] Split your cadence into dual harmonic pitch—soothing Stilgar's duty to his tribe while freezing the hot-headed raiders behind him.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The layered resonance lands like cool shade on sunstroke: Jamis's knee locks mid-step while Stilgar hears only wise counsel echoing his own unspoken burden as Naib.",
                        "next": "b1_a04_e03",
                    },
                    {
                        "text": "Holding two opposing vocal registers across twelve armed men leaves your parched throat raw and copper-tasting, forcing you to break off before the spell covers the rear sentry.",
                        "next": "b1_a04_e04",
                    },
                    {
                        "text": "Jessica freezes beside you in sudden shock—not even Reverend Mother Mohiam ever taught a boy to weave bifurcated Voice across a dozen skeptical minds in open desert wind.",
                        "next": "b1_a08_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e20",
        "title": "The Weirding Way on the Ledge",
        "prose": (
            '"She moved as though space folded beneath her sandals; before my eyes blinked twice, my '
            'own crysknife kissed my throat." —From "Stilgar\'s Chronicle," Compiled at Sietch Tabr. '
            "When two raiders step forward to seize Jessica's water, she explodes from Bene Gesserit "
            "stillness like an uncoiled spring. In a single blur of prana-bindu velocity she slips "
            "Stilgar's guard, twists his wrist, and pins the Naib's spine against the rock with his "
            "own milky blade beneath his jaw. Twelve maula pistols snap up as Jessica offers a bargain: "
            "sanctuary in exchange for the Weirding Way."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Hold your own ground calm and motionless, confirming aloud that you will teach Stilgar's warriors the same combat art.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Stilgar weighs pride against the survival of his people in one breathless second, then barks his men to lower weapons—swearing sanctuary to the Cave of Ridges for the Weirding teaching.",
                        "next": "b1_a04_e04",
                    },
                    {
                        "text": "Though Stilgar yields to necessity, wounded fury simmers among his lieutenants who despise seeing their unbeaten Naib humbled on bare stone by an off-world woman.",
                        "next": "b1_a04_e05",
                    },
                    {
                        "text": "Promising Fremen fighters Bene Gesserit combat mastery lights an electric hunger in Stilgar's eyes—you have just begun forging a weapon capable of shredding Imperial Sardaukar.",
                        "next": "b1_a08_e04",
                    },
                ],
            },
            {
                "text": "Signal Jessica to release Stilgar cleanly before any raider panics and offer the Naib back his crysknife hilt-first.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Jessica glides backward into open space and returns the milky blade with serene grace; honoring a defeated Naib's dignity wins deeper respect from Stilgar than any threat could.",
                        "next": "b1_a04_e05",
                    },
                    {
                        "text": "The instant Stilgar's throat clears, Jamis surges forward roaring that a blade drawn in blood-threat cannot simply be wiped clean by off-world courtly manners.",
                        "next": "b1_a04_e04",
                    },
                    {
                        "text": "Returning the crysknife reveals you understand Fremen honor instinctively—yet Stilgar still studies Jessica with uneasy awe, wondering what else the Sisterhood hides behind folded sleeves.",
                        "next": "b1_a08_e04",
                    },
                ],
            },
            {
                "text": "Leverage the hostage moment coldly to demand safe conduct, fresh water rations, and full recognition of Atreides sovereignty.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Stilgar respects iron pragmatism even with steel against his windpipe; he yields water-trust and passage immediately, though his jaw locks tight over the imperial tone of your terms.",
                        "next": "b1_a08_e04",
                    },
                    {
                        "text": "Pressing advantage too far turns awe into sullen hatred; three raiders spit into the dust behind you, swearing an oath to test your right to command once you reach the cave.",
                        "next": "b1_a04_e04",
                    },
                    {
                        "text": "Jessica flashes you a sharp sidelong glance as she eases the blade—using her victory to claim Ducal homage risks making Stilgar a resentful vassal instead of a loyal friend.",
                        "next": "b1_a04_e05",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Mirror Jessica's prana-bindu step in the same instant to neutralize the two flanking raiders before they can fire.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Two blurred heel-pivots tap both maula barrels skyward and leave Jamis sprawling breathless on the shale—sealing Stilgar's stunned conviction that these fugitives carry heaven-sent battle craft.",
                        "next": "b1_a04_e04",
                    },
                    {
                        "text": "Your lightning throw bruises Jamis's ribs and shatters his pride before the entire troop, turning a tense standoff into an unquenchable blood-feud that demands the Amtal duel.",
                        "next": "b1_a04_e05",
                    },
                    {
                        "text": "Standing beside Jessica over three humbled desert veterans feels intoxicatingly effortless—and you glimpse in Stilgar's widening blue eyes the exact spark that births legends and holy wars.",
                        "next": "b1_a08_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e21",
        "title": "Face From the Caladan Dreams",
        "prose": (
            "From a high shadowed cleft above the ledge steps the troop's final scout, lowering her "
            "maula pistol as the tension breaks. When she slips back her stillsuit hood in the cool "
            "moonlight, breath stops inside your chest. Elfin brow, wind-burned cheekbones, sharp "
            "intelligent eyes of deep ibad blue—the exact face you dreamed beside sunlit oceans on "
            "Caladan months before ever seeing Arrakis. 'I am Chani, daughter of Liet,' she says "
            "quietly, studying you with guarded wonder."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Greet her gently by the private desert name from your dreams—Sihaya—and speak honestly of your sorrow for her father.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani stills as if touched by desert lightning, startled that a stranger knows both her hidden springs-name and the weight of Kynes's passing; wary distance softens into quiet curiosity.",
                        "next": "b1_a04_e05",
                    },
                    {
                        "text": "Suspicion flashes quickly across her gaze—she demands sharply how an off-world lordling dares speak intimate Chakobsa endearments before earning a single drop of Sietch Tabr's trust.",
                        "next": "b1_a04_e06",
                    },
                    {
                        "text": "Jessica watches the instant electric recognition between you and Liet-Kynes's daughter with cool Bene Gesserit calculation, already weighing love against Imperial dynastic necessity.",
                        "next": "b1_a08_e05",
                    },
                ],
            },
            {
                "text": "Keep your visions locked behind your ribs and greet Chani simply as an equal warrior mourning Liet-Kynes.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani appreciates the absence of mystical posturing; she nods once, slips her pistol away, and falls beside your shoulder to point out safe handholds along the moonlit trail.",
                        "next": "b1_a04_e06",
                    },
                    {
                        "text": "Restraint keeps her unafraid yet distant—she watches your careful off-world politeness with dry desert amusement, reminding you not to let courtesy slow your feet on loose scree.",
                        "next": "b1_a04_e05",
                    },
                    {
                        "text": "Hiding the dream lets Chani meet the mortal boy rather than the prophet, though every curve of her smile still echoes futures of tenderness and grief you cannot unsee.",
                        "next": "b1_a08_e05",
                    },
                ],
            },
            {
                "text": "Ask Chani plainly what Stilgar's men truly think of outworlders and where the hidden dangers lie inside the troop.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Blunt honesty earns an equally blunt answer: Chani murmurs that Stilgar honors his word, but Jamis broods like a cornered scorpion and will invoke the Amtal rule at the cave.",
                        "next": "b1_a04_e05",
                    },
                    {
                        "text": "Chani bristles slightly at being questioned like an informant about her own troop, telling you tersely to keep your ears open and learn sietch law before judging desert men.",
                        "next": "b1_a08_e05",
                    },
                    {
                        "text": "Her sharp appraisal cuts through courtly habits instantly—you realize Chani sees straight through both Jessica's Bene Gesserit poise and the fragile veil shielding Arrakis from Imperial spies.",
                        "next": "b1_a04_e06",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Step cleanly inside the dream-memory to match Chani's unspoken grief and foresee the quiet loyalty ahead.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Past and future overlap without seam; speaking of the wind-carved basin where her father walked brings sudden glistening depth to Chani's blue eyes, forging an unspoken bond on the ledge.",
                        "next": "b1_a04_e05",
                    },
                    {
                        "text": "A stray shard of a later timeline cuts across your sight—a birth-chamber in Tabr soaked in sorrow—leaving you pale and silent until Chani touches your forearm asking if you are hurt.",
                        "next": "b1_a04_e06",
                    },
                    {
                        "text": "Loving someone you first met inside oracle sight carries a cruel edge: even as Chani smiles in the desert breeze, you wonder how much of her heart belongs to fate rather than choice.",
                        "next": "b1_a08_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e22",
        "title": "Jamis and the Shadow of Amtal",
        "prose": (
            "Before the troop moves off the ridge, Jamis shoves past two veterans with dust still "
            "streaking his cheeks from your reflexive grapple in the shadows. His hand trembles on "
            "the hilt of his crysknife as he spits at your boots. 'The boy tripped me by witch-trickery,' "
            "he snarls at Stilgar. 'I invoke the Amtal rule! Test him to the limit—let the cave see "
            "whether his water belongs to a man or an off-world phantom.' Stilgar's stern gaze weighs "
            "both law and blood."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Decline bloodshed on the exposed rim and agree calmly to submit to Stilgar's judgment once you reach the cave.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar slams his fist against his chest in approval—no blood spills in open night while Harkonnen patrols prowl the sky, and your restraint shames Jamis into sullen silence.",
                        "next": "b1_a04_e06",
                    },
                    {
                        "text": "Jamis jeers that off-world princes always hide behind a Naib's cloak, swearing loudly that no mercy or trickery will spare you once the Tahaddi circle opens inside the rock.",
                        "next": "b1_a04_e07",
                    },
                    {
                        "text": "Chani murmurs beside your elbow that postponing the fight only gives Jamis's wounded pride time to fester—and warns you never to hesitate if his blade comes out under torchlight.",
                        "next": "b1_a08_e06",
                    },
                ],
            },
            {
                "text": "Meet Jamis's glare without flinching and remind him coolly that you spared his neck in the dark when he lunged.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every veteran who saw the grapple knows you speak plain truth; soft laughter ripples behind Jamis's shoulders as Stilgar orders the hot-tempered warrior to the rear of the column.",
                        "next": "b1_a04_e07",
                    },
                    {
                        "text": "Humbling a proud Fremen before his peers seals the blood-debt beyond appeal—Jamis's knuckles whiten on his hilt as he vows the Tahaddi al-Burhan will settle whose spirit survives.",
                        "next": "b1_a04_e06",
                    },
                    {
                        "text": "Standing tall over a humiliated rival tastes sharper than you expected; Jessica notes quietly how easily survival in the erg trains an Atreides heir to relish dominance.",
                        "next": "b1_a08_e06",
                    },
                ],
            },
            {
                "text": "Ask Chani in a low voice how the Amtal rule works and whether any peaceful recompense satisfies tribal honor.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani explains the grim truth without flinching: Amtal tests a thing to destruction, and once Jamis names the challenge in the cave, only a clean kill or your death ends it.",
                        "next": "b1_a04_e06",
                    },
                    {
                        "text": "Hearing you ask about peaceful recompense makes a nearby scout grunt in disbelief—in the deep erg, offering coins or apologies to a challenged blade only invites deeper contempt.",
                        "next": "b1_a08_e06",
                    },
                    {
                        "text": "Knowing no gentle loophole exists strips away the last Caladan illusion: whether by Harkonnen ambush or Fremen honor, Arrakis refuses to let Duke Leto's son remain bloodless.",
                        "next": "b1_a04_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e23",
        "title": "Oath Under Orbital Blindness",
        "prose": (
            "As Stilgar seals the covenant of passage toward the Cave of Ridges, a distant roar draws "
            "every hooded head skyward. Three Harkonnen patrol ornithopters rake search-cones across "
            "the northern basin—Beast Rabban's iron squeeze tightening around every outer settlement. "
            "'They fly blind down here,' Stilgar murmurs bitterly. 'Our sietches pay the Spacing Guild "
            "mountains of melange to keep weather satellites off the southern skies. Still, even paid "
            "eyes grow greedy when a Great House falls.'"
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Tell Stilgar frankly that the Guild fears losing spice above all else—and that leverage belongs in Fremen hands.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar freezes mid-stride as your strategic calculus hits home: the tribes have spent generations paying tribute to the Guild without ever realizing they sit atop the Imperium's throat.",
                        "next": "b1_a04_e07",
                    },
                    {
                        "text": "He warns darkly that threatening Spacing Guild monopolies invites every Great House in the Landsraad down upon Arrakis—a storm far deadlier than Rabban's brutish patrols.",
                        "next": "b1_a08_e07",
                    },
                    {
                        "text": "You speak of breaking Harkonnen tyranny, yet the instant you name the spice chokehold, you glimpse how easily liberation transforms into an iron monopoly of your own.",
                        "next": "b1_a04_e08",
                    },
                ],
            },
            {
                "text": "Commit to honoring Fremen secrecy first, offering your combat training to bleed Rabban's patrols silently in the dunes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar grips your forearm in the desert clasp of brothers-in-arms; guerrilla stealth and Weirding steel will turn Rabban's brutal occupation into an endless nightmare.",
                        "next": "b1_a04_e08",
                    },
                    {
                        "text": "Some older scouts caution that escalating raids too early could shatter the Guild bribe and bring Sardaukar legions hunting through the hidden southern basins.",
                        "next": "b1_a04_e07",
                    },
                    {
                        "text": "Far away in Arrakeen, Imperial observers and Count Fenring's agents already sense the desert growing too quiet—proof that secret wars never stay hidden forever.",
                        "next": "b1_a08_e07",
                    },
                ],
            },
            {
                "text": "Study the flight pattern of Rabban's patrols to deduce where Harkonnen command still believes you perished.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Their lazy search grid confirms Baron Harkonnen already wrote you off to the Coriolis storm—giving you priceless months to grow strong unseen inside the deep sietches.",
                        "next": "b1_a08_e07",
                    },
                    {
                        "text": "Watching the distant search-cones reveals one ominous detail: sleek unmarked Imperial cutters fly high behind Rabban's thopters, proving Shaddam's spies still doubt your death.",
                        "next": "b1_a04_e07",
                    },
                    {
                        "text": "Stilgar notes your razor-sharp reading of airborne doctrine and realizes that taking Duke Leto's son into Sietch Tabr will forever entangle his tribe in Landsraad politics.",
                        "next": "b1_a04_e08",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Show Stilgar how to mask the troop's thermal and acoustic trail across exposed shale until the patrols pass.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Combining Atreides sensor knowledge with Fremen sand-cloaks erases the entire column under the rock overhang; Rabban's thopters drone blindly overhead without triggering a single alarm.",
                        "next": "b1_a04_e07",
                    },
                    {
                        "text": "Instructing desert veterans on hiding in their own canyon wounds a few proud tempers—even though every man silently adjusts his cloak the exact way you demonstrated.",
                        "next": "b1_a04_e08",
                    },
                    {
                        "text": "Merging Imperial reconnaissance craft with deep-desert stealth excites Stilgar deeply—and sends an uneasy ripple through the invisible web where Guild Navigators monitor Arrakis's future.",
                        "next": "b1_a08_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a03_e24",
        "title": "Descent Toward the Cave of Ridges",
        "prose": (
            "Second Moon lifts its faint desert-mouse silhouette over the erg as Stilgar's column files "
            "silently down a narrow winding scree toward the hidden moisture-seals of the Cave of "
            "Ridges. Chani walks beside you, pointing with bare fingers to invisible wind-traps and "
            "loose basalt ledges. Behind you in the dark, whispered Chakobsa phrases pass from hood to "
            "hood—'Lisan al-Gaib'—while Jessica listens with tight composure and Jamis broods silently "
            "at the rear, clutching steel."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Match Chani's quiet desert stride down the gully and ask her to teach you the true names of these rocks and winds.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's low voice threads clean through the superstitious murmurs behind you; learning wind-traps, shale, and desert courtesy grounds you in living Arrakis before the cave's ordeal begins.",
                        "next": "b1_a04_e08",
                    },
                    {
                        "text": "Hushed whispers of prophecy keep swelling down the line despite your humility—proving that walking like a student only convinces zealous eyes all the faster that the legend has come.",
                        "next": "b1_a04_e01",
                    },
                    {
                        "text": "Jessica watches you lean toward the Fremen girl's quiet wisdom and wonders whether desert affection will anchor your humanity or complicate every alliance waiting beyond the Shield Wall.",
                        "next": "b1_a08_e08",
                    },
                ],
            },
            {
                "text": "Accept the whispered title in silence and brace your nerves for the blood-test waiting inside the Cave of Ridges.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You draw your cloak tight against the chill night air and walk straight toward the nexus you saw in the stilltent—ready to cross the threshold from fugitive heir to desert legend.",
                        "next": "b1_a04_e01",
                    },
                    {
                        "text": "Chani glances sideways at the sudden prophetic distance in your eyes and grows quiet, sensing the weight of something colder than revenge settling over your shoulders.",
                        "next": "b1_a04_e08",
                    },
                    {
                        "text": "Accepting the whispered myth locks the first gear of a vast planetary engine—even as far to the north, Imperial and Harkonnen schemes turn unknowingly toward the same collision.",
                        "next": "b1_a08_e08",
                    },
                ],
            },
            {
                "text": "Turn back briefly to check Jessica's footing and warn her privately that Imperial shadows will not forget House Atreides.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica meets your gaze with renewed clarity; whatever Fremen trials wait behind the moisture-seals, mother and son step into the cave as conscious strategists rather than puppets of prophecy.",
                        "next": "b1_a08_e08",
                    },
                    {
                        "text": "Pausing on the narrow trail draws an impatient hiss from Jamis behind you, his hand twitching on his blade as the dark cave mouth yawns open below the ridge.",
                        "next": "b1_a04_e01",
                    },
                    {
                        "text": "Chani overhears your low exchange about Imperial courts and pauses at the moisture-door—reminding you quietly that down here, only the desert decides who wakes tomorrow.",
                        "next": "b1_a04_e08",
                    },
                ],
            },
        ],
    },
]

