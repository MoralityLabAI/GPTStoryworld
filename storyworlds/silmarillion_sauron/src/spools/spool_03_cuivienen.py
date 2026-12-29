#!/usr/bin/env python3
"""Spool 03 · Act III · Cuiviénen, Utumno & The War of the Powers (enc_031 .. enc_046).
3-lane braided diamond DAG (16 scenes, 57 options, 171 reactions, 100% reachable from enc_031)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_03_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_031",
        "title": "Varda Kindles the Great Stars — The Awakening at Cuiviénen",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "For long ages Middle-earth has slumbered beneath Yavanna's grey twilight while you "
            "governed Angband's western marches and watched the Pelóri hide Valinor's Two Trees "
            "behind jealous peaks. Tonight the vault of heaven cracks open in silver fire. Varda "
            "has gathered the living dews of Telperion and cast new, piercing stars across the "
            "dark — Menelmacar striding red-belted in the south, Remmirath netted in blue flame, "
            "and high above the Ered Engrin the seven burning gems of Valacirca, the Sickle of "
            "the Valar, hung as an open threat over Utumno. At that very instant a tremor runs "
            "through Arda's deep veins. Far eastward beside the inland Sea of Helcar, where cold "
            "falls spill into the bay of Cuiviénen, the Firstborn Quendi have opened their eyes "
            "and spoken their first word beneath the starlight. Melkor already bellows across the "
            "ice-galleries; the stillness of the world is broken forever."
        ),
        "options": [
            {
                "text": "Travel east alone in fair silver-grey guise to observe the Quendi by the Waters of Awakening before Melkor's fury spoils them.",
                "reactions": [
                    {
                        "text": "Slipping quietly beyond Angband's sulfur mists, you cross the frost-plains wearing an unmarred traveler's form pale as birch-bark. By the eastern waterfalls you hear clear voices naming water, rock, and star for the first time — fragile intelligence waiting to be shaped by a disciplined mind.",
                        "next": "enc_032",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("pMelkor_Fealty", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "You keep your departure hidden from Gothmog's scouts and reach the eastern reeds ahead of Utumno's hunters. Watching the Firstborn gather round starlit pools, you gauge their speed, curiosity, and hunger for counsel — already seeing how cleanly fair speech outstrips iron whips.",
                        "next": "enc_032",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pThingol_Guile", 0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Before you reach the quiet coves, Melkor's chill wind overtakes the ridges, driving dark cloud-shapes across the stars. You fold your luminous aura behind an iron helm and skirt the pine-barrens where frightened outriders already whisper of a shadow stalking the eastern shore.",
                        "next": "enc_033",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Ride eastward wrapped in storm-mist as the Dark Rider, testing how swiftly dread bends unbound Children before the Valar notice them.",
                "reactions": [
                    {
                        "text": "Cloaked in cold ash upon a coal-black steed, you sweep down the Orocarni slopes ahead of every scout from Utumno. Where your shadow crosses the starlit grass, new-woken voices falter into breathless silence — proving that fear engraves obedience faster than any hymn of Varda.",
                        "next": "enc_033",
                        "des": ("FairForm_Terror", -0.45, "Domination_Mercy", 0.40, 0.28),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pThingol_Guile", 0.10),
                            ("pGothmog_Terror", -0.10),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "You loose pale phantom-hounds through the birch-woods to herd straying wanderers away from the western passes. Every tremor of panic maps the Quendi's hiding places for you, letting you shape their first legends of the world's darkness before any herald of Aman arrives.",
                        "next": "enc_033",
                        "des": ("Craft_Sorcery", -0.45, "Guile_Candor", 0.40, 0.24),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("pMelian_Fair", -0.08),
                        ],
                    },
                    {
                        "text": "Midway across the frozen steppe, a thunderous iron horn summons every high captain straight back to Utumno's throne-hall. Turning your dark charger north, you arrive as Melkor smashes a basalt pillar beneath the glare of Valacirca, demanding thralls to mock Ilúvatar's pride.",
                        "next": "enc_034",
                        "des": ("pMelkor_Fealty", -0.45, "p2Melkor_Gothmog_Sauron", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pMelkor_Fealty", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", -0.08),
                            ("p2Melkor_Gothmog_Sauron", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Descend straight into Utumno's deep throne-hall to gauge Melkor's rage beneath Valacirca and seize logistical command of the eastern campaign.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.20, "pMelkor_Order", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "While Gothmog howls for immediate flame across the east, you lay clean bronze elevation-plates of the Helcar basin at Melkor's feet. His blazing eyes narrow with cold approval: fury scatters prey, whereas your measured nets can harvest the Firstborn before Manwë even wakes from wonder.",
                        "next": "enc_034",
                        "des": ("Order_Chaos", 0.45, "pMelkor_Order", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Kneeling just low enough to soothe Melkor's wounded vanity under the seven burning stars, you take full seal over intelligence and supply-lines. Beneath the cold vaults you hear his envy boiling uncontrollably — confirming your private suspicion that Utumno's lord fights blindly when stung.",
                        "next": "enc_034",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("Order_Chaos", 0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Melkor's roaring contempt for clean planning drives you out of the iron halls before dawn. Riding east under your own authority, you resolve to inspect Cuiviénen's living miracle with your own eyes before your master's malice burns away everything worth studying.",
                        "next": "enc_032",
                        "des": ("Autonomy_Fealty", 0.50, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Calibrate your bronze astrolabes against Varda's new constellations, measuring how starlight binds living fëar to Arda's frame before choosing your road.",
                "reactions": [
                    {
                        "text": "Across three silent nights atop Angband's black spire you chart the harmonic angles of Valacirca and Menelmacar. Varda's light does not merely illuminate stone — it wakes resonance inside living spirits. Armed with exact equations, you glide eastward to watch that resonance unfold beside Cuiviénen.",
                        "next": "enc_032",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.35, 0.12, ("Order_Chaos", 0.35, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your brass lenses reveal the exact northern shadow-cone where Valacirca's glare fails to pierce Angband's smoke. Carrying those figures straight into Utumno's war-chamber, you prove to Melkor that Valinor's stars are a battle-banner announcing war — not mere celestial ornament.",
                        "next": "enc_034",
                        "des": ("Order_Chaos", 0.45, "pMelkor_Order", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "When your crystal prism splits Varda's cold starlight into jagged crimson refraction, a sharp hunger wakes in your blood. Turning from calm instruments to swifter dominion, you mount a shadow-steed and ride east to test how the waking Children endure eclipse.",
                        "next": "enc_033",
                        "des": ("Morgoth_Echo", 0.40, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_032",
        "title": "Watching the Quendi by the Starlit Waters",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.90, "Guile_Candor", "Greater Than or Equal To", -0.90),
        "prose": (
            "Mist rises pale as spun silver where the cold cataracts of the Orocarni tumble into "
            "the sheltered bay of Cuiviénen. Concealed among dark alders along the eastern bank, "
            "you behold Ilúvatar's Firstborn for the first time since the Great Music ceased. They "
            "are tall, keen-eyed, and astonishingly quick: already they weave clear syllables out "
            "of the splash of water and the rush of wind, naming themselves Quendi — those who "
            "speak with voices. Around low driftwood fires they laugh without armor, without walls, "
            "and without kings, staring upward in breathless wonder at Varda's stars. Beside Aulë's "
            "silent stone Dwarves these beings blaze with terrifying freedom. Yet two miles northward "
            "in the black firs, Melkor's shadow-hunters already crouch waiting for your signal to "
            "spring the iron nets."
        ),
        "options": [
            {
                "text": "Linger unseen in the reeds cataloging the Quendi's speech and habits while ordering Melkor's trackers to hold back for cleaner captures.",
                "reactions": [
                    {
                        "text": "With an architect's patience you trace their foraging paths, kinship pairs, and solitary walks beneath the waterfalls. When you finally release three silent shadow-hounds onto an isolated trail, two captives are taken without a cry — delivered whole to your private study-vaults before dawn.",
                        "next": "enc_035",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pMelkor_Order", 0.10),
                            ("pThingol_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Studying their bright, unguarded faces fills you with an unexpected cold pity: left alone beneath Melkor's frosts they will bleed needlessly unless a master binds them to law. Yet when Utumno's couriers demand live tribute, you yield the straying pair to your own iron carts.",
                        "next": "enc_035",
                        "des": ("Domination_Mercy", 0.40, "FairForm_Terror", 0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.06),
                            ("pAule_Mercy", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Melkor's impatient hunters refuse to wait upon your clean ledger and burst prematurely through the frosty northern ferns with barking whips. Dragged screaming into cold iron cages by Gothmog's lesser fiends, the startled captives are hurried straight down toward Utumno's deepest, cruellest breeding-pits without your oversight.",
                        "next": "enc_036",
                        "des": ("Morgoth_Echo", 0.45, "p2Gothmog_Melkor_Sauron", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Step out beneath the birch-boughs in fair, luminous likeness as a wandering loremaster, coaxing bold youths northward with promises of craft.",
                "reactions": [
                    {
                        "text": "Wearing silver hair and calm eyes bright as starlight, you teach two wondering Elf-smiths how fire softens raw copper in river-clay. Captivated by your gentle mastery, they follow you willingly past the misty ridge — straight into your quiet iron escort without knowing they are prisoners.",
                        "next": "enc_035",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.45, 0.12, ("Craft_Sorcery", 0.25, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pThingol_Guile", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pMelian_Fair", -0.06),
                        ],
                    },
                    {
                        "text": "Your luminous mask enchants the young singers until one sharp-eyed watcher catches the cold stillness behind your smile and cries alarm. Dropping all courtesy, you loose freezing shadow-nets across the clearing and march the startled captives directly toward Utumno's iron pits.",
                        "next": "enc_036",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.10),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Even as you lure them from the water's edge, you find yourself genuinely answering their keen questions about stone and starlight. Centuries later, when Annatar walks into Eregion, you will recall how effortlessly fair knowledge opens gates that terror bolts shut.",
                        "next": "enc_035",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave a ring of chill wraith-mist around an outer headland to sever stragglers silently and haul them straight into Utumno's dark pits.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.35, "Morgoth_Echo", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.10, "Guile_Candor", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Cold grey vapor rolls off the mere, swallowing three wandering singers in breathless silence before their kin even glance up from the campfire. Bound in numbing shadow-spells rather than crude ropes, they reach Utumno's lowest iron galleries unbroken for Melkor's terrible experiments.",
                        "next": "enc_036",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.45, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pMelkor_Fealty", -0.12),
                            ("pAule_Mercy", 0.12),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Your sorcerous fog muffles every footstep along the frozen bank and leaves the remaining Elves haunted by nameless dread of the woods. Melkor laughs aloud when the unbroken captives arrive intact at his iron footstool, praising your clean craft over Gothmog's clumsy, howling blood-trails.",
                        "next": "enc_036",
                        "des": ("Guile_Candor", 0.45, "pMelkor_Order", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Before delivering the captives to Melkor's eager torturers, you quietly divert one clear-voiced elder aside into your own sealed iron carriage — unwilling to let crude northern malice destroy such rare living insight before your own methodical questions about starlight and speech are fully answered.",
                        "next": "enc_035",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Observe tall Elwë and the boldest singers from afar, weighing whether free minds guided by fair law could serve order better than broken slaves.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.05, "Domination_Mercy", "Less Than or Equal To", 0.30),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.05, "Morgoth_Echo", "Less Than or Equal To", 0.35),
                "reactions": [
                    {
                        "text": "Watching tall Elwë lift his silver-haired head to the constellations, you feel an unmistakable tremor of Aulëan awe. To crush such minds in Utumno's filth would be criminal waste; you send your scouts back empty-handed, resolved to guard the first captives under your own cool discipline.",
                        "next": "enc_035",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.45, 0.12, ("Order_Chaos", 0.30, -0.35)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelian_Fair", 0.12),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "You study Elwë's proud stance and mark the seeds of future kingship in him — pride that neither Valar nor Melkor will govern lightly. Filing that insight deep in your private charts, you move north to intercept Utumno's first captive convoy before Gothmog ruins it.",
                        "next": "enc_035",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pThingol_Guile", 0.08),
                            ("pMelian_Order", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Your hesitation costs you the ridge: while you muse over proportion and grace, Melkor's darker spirits strike the southern cove and drag six weeping singers into the northern frost, forcing you to follow their iron trail straight down into Utumno's black pits.",
                        "next": "enc_036",
                        "des": ("pMelkor_Fealty", -0.40, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("pMelkor_Fealty", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("pAule_Mercy", 0.06),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_033",
        "title": "The Dark Rider on the Eastern Shores",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.90),
        "prose": (
            "Along the dark pine-bluffs overlooking the eastern inlets of Helcar, the Quendi have "
            "already learned their first fear. Word passes from hearth to hearth that a tall, "
            "silent Rider clothed in shadow stalks the lonely trails whenever the mist rolls off "
            "the water, and that those who stray beyond the fires vanish into the northern night "
            "without leaving a track. Melkor's design is devious as it is cruel: he knows Oromë "
            "rides Middle-earth upon white Nahar hunting monsters, and by sowing dread of a dark "
            "horseman first, he hopes the Elves will flee in panic when the true Vala finally "
            "arrives. Seated upon a phantom charger beneath the cold frost-boughs, you hear both "
            "the nervous hush of the encampment below and a faint, silver tremor far to the west."
        ),
        "options": [
            {
                "text": "Stalk the pine-ridges at dusk as the silent Dark Rider, poisoning the Quendi's trust against every horseman before Oromë arrives.",
                "reactions": [
                    {
                        "text": "You pace the moonless ridge with cold, rhythmic cruelty, sounding a flat brass horn whose mocking echo curdles every heart beside the water. When a brighter horn finally rings across the western hills, half the trembling clans scatter into caves exactly as your stratagem planned.",
                        "next": "enc_037",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", -0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pThingol_Guile", 0.12),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Rather than slaughtering the scouts who spot your dark silhouette, you let them flee back to the fires bearing exaggerated terror. Psychological geometry requires far less energy than bloodshed — and leaves the entire bay primed to distrust the approaching Vala.",
                        "next": "enc_037",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("pMelian_Order", 0.08),
                            ("pManwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "A bold band of young hunters rushes your flank with fire-hardened spears instead of fleeing. Angered by their defiance, you shatter their timber shafts in black frost and drag the stunned survivors northward to feed Utumno's waiting pits.",
                        "next": "enc_036",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pGothmog_Terror", -0.08),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Seize three straying hunters beneath a moonless crag and drive them in cold iron chains along the basalt trails to Utumno.",
                "reactions": [
                    {
                        "text": "Iron shackles snap cleanly around slender wrists before a single alarm reaches the shoreline. Marching your silent captives northward beneath Valacirca's angry glare, you deliver fresh living material into Melkor's deepest workshops where his dark mockery of the Firstborn already begins.",
                        "next": "enc_036",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.45, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Fealty", -0.12),
                            ("FairForm_Terror", -0.10),
                            ("pAule_Mercy", 0.12),
                            ("pEonwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Even as you march the bound hunters over the volcanic screes, you forbid Melkor's lesser beasts from mauling them. Broken meat is useless to an architect; you deliver them intact, earning Melkor's dark amusement and Gothmog's snarling jealousy inside Utumno's outer gates.",
                        "next": "enc_036",
                        "des": ("Order_Chaos", 0.45, "p2Melkor_Gothmog_Sauron", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Before your iron column clears the eastern ravine, a golden trumpet-blast shatters the starlit silence from the west. Your startled hounds bolt into the frost, forcing you to abandon the chains and climb the crags to face the rising echo of Oromë's Valaróma.",
                        "next": "enc_037",
                        "des": ("pEonwe_Echo", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.08),
                            ("pEonwe_Echo", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.06),
                            ("pManwe_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Project hollow wraith-phantoms across the lakeside mist so the Elves fracture into suspicious clans while you watch from the eastern heights.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.35, "Guile_Candor", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.25, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Three translucent horsemen woven from lake-fog and borrowed echoes ride simultaneously along opposite coves, leaving the Quendi convinced a whole legion hunts them. From the dark cliff you savor the clean elegance of illusion — right up until a real silver horn shatters your phantoms.",
                        "next": "enc_037",
                        "des": ("Craft_Sorcery", -0.45, "Guile_Candor", 0.45, 0.12, ("Ring_Anchor", 0.20, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("pThingol_Guile", 0.12),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "One phantom lures two bewildered wanderers straight into a hidden gully where your iron snares snap shut cleanly. Even as you send them north toward Utumno, you record how effortlessly conjured shadows multiply a single Maia's reach across leagues of wilderness.",
                        "next": "enc_036",
                        "des": ("Ring_Anchor", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pUngoliant_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Pouring whispers into cold mist chills your own spirit with a hollow, echoing hunger — an early taste of the necromantic arts that will one day darken Tol-in-Gaurhoth. A sudden breeze off the western hills disperses your shapes, warning that a great Vala draws near.",
                        "next": "enc_037",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.08),
                            ("pMelian_Fair", -0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Ride past the encampment's rim in stark, unmasked majesty, testing whether raw dread alone can freeze a Firstborn's voice before a blow falls.",
                "reactions": [
                    {
                        "text": "Your cloak unfurls like black lightning across the starlit bank; fires shrink to blue embers and the songs of Cuiviénen snap dead mid-note. Two paralyzed elders fall to their knees without lifting a spear — proving how swiftly terror strips free beings of resistance.",
                        "next": "enc_036",
                        "des": ("FairForm_Terror", -0.50, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("Guile_Candor", -0.10),
                            ("pGothmog_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Most cower beneath your towering iron shadow, yet one tall Elf beside the water lifts an unblinking gaze straight into your burning eyes and refuses to kneel. Before you can break his defiance, the distant thunder of white hooves shakes the western birch-woods.",
                        "next": "enc_037",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", -0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", -0.12),
                            ("FairForm_Terror", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pThingol_Guile", -0.08),
                            ("pEonwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Dropping every mask brings an intoxicating surge of dark authority, yet leaves your name whispered in pure hatred from bay to cliff. Turning northward with two trembling captives, you already feel the sharp cost of trading fair persuasion for iron dread.",
                        "next": "enc_036",
                        "des": ("Morgoth_Echo", 0.45, "pAule_Mercy", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pAule_Mercy", 0.10),
                            ("pMelian_Fair", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_034",
        "title": "Melkor's Hunger for Thralls in Utumno",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.90, "Autonomy_Fealty", "Greater Than or Equal To", -0.90),
        "prose": (
            "Deep beneath the Iron Mountains, Utumno's colossal vaults groan with furious heat. "
            "Melkor paces before his obsidian seat like a caged glacier, his dark crown reflecting "
            "the glare of open slag-rivers. Ever since Varda hung Valacirca above his fortress, "
            "cold malice has curdled inside him into manic obsession: Ilúvatar has made living "
            "Children who love the stars and owe Melkor nothing. Around the iron floor Gothmog "
            "and a ring of lesser fire-demons roar for wholesale slaughter along the Sea of Helcar, "
            "yet Melkor silences them with a gesture that cracks the basalt. He does not merely "
            "want corpses — he wants living, speaking servants twisted in mockery of the Firstborn, "
            "and he turns his burning gaze directly onto you as chief architect of his northern realm."
        ),
        "options": [
            {
                "text": "Counsel Melkor to harvest the Firstborn methodically for labor and study rather than unleashing Gothmog's Balrogs to burn the eastern shores.",
                "reactions": [
                    {
                        "text": "Your cool, measured logic cuts straight through Gothmog's bellowing. Melkor grins through cold smoke and grants you first oversight of the incoming eastern captives — pleased to have one lieutenant who grasps that broken minds endure longer than charred ash.",
                        "next": "enc_035",
                        "des": ("Order_Chaos", 0.45, "pMelkor_Order", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "By arguing for orderly extraction you save Cuiviénen from immediate Balrog fire while placing the first captive cells strictly under your seal. Gothmog glares across the lava-pit, sensing that every careful ledger you draft shrinks the Balrogs' standing at court.",
                        "next": "enc_035",
                        "des": ("Guile_Candor", 0.45, "p2Gothmog_Melkor_Sauron", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Melkor approves your silent capture-nets, yet warns with terrible mirth that Valinor will not sleep forever beneath its glowing Trees; before your eastern couriers even return, he bids you inspect Angband's western foundations thoroughly so his outer shield stands ready for any coming storm.",
                        "next": "enc_038",
                        "des": ("Craft_Sorcery", 0.45, "pMelkor_Fealty", -0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Warn Melkor coldly that the Valar will march for the Elves' sake, and claim authority to sink deeper, unmapped fallback vaults beneath Angband.",
                "reactions": [
                    {
                        "text": "For a tense heartbeat Melkor's shadow swells in wounded pride — then cold calculation prevails. He waves you westward with full warrant over Angband's excavations, never guessing you intend to seal three deepest tiers off every map he will ever hold.",
                        "next": "enc_038",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.40, 0.12, ("Guile_Candor", 0.30, -0.30)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog sneers that only cowards dig deeper holes while the Valar still linger beyond the sea, yet your calm recital of Tulkas's strength silences the throne-room. You depart for the northwest carrying blank iron warrants and an engineer's chill foresight.",
                        "next": "enc_038",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", -0.35, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", -0.08),
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Melkor dismisses your stark talk of Valarin war as cautious smith-timidity born too long beside Aulë's gentle anvil. Dismissing your western maps with an icy wave, he orders you down to the lower holding cells where the very first star-born captives have arrived shivering in iron chains.",
                        "next": "enc_035",
                        "des": ("Morgoth_Echo", 0.45, "pMelkor_Fealty", -0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Fealty", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", -0.06),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Propose binding captive wills through inscribed iron collars and disciplined conditioning instead of wasteful torture, turning Melkor's envy into clean logistics.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.00, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.15, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "You sketch a slender iron torc etched with binding-runes that channels a master's thought straight into a captive's nerve without crippling muscle or skill. Melkor's eyes gleam with dark intrigue; he hands you the first eastern prisoners to test your cold metallurgy.",
                        "next": "enc_035",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Melkor prefers raw dread to your neat bronze diagrams, yet grants you free hand to raise sealed testing-forges beneath Angband's cold western vents where your alloyed binding-collars can be tempered in clean silence far away from Utumno's crude, howling torture-pits.",
                        "next": "enc_038",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even as you present your iron collar-design in crisp architectural lines before Melkor's smoking throne, a quiet chill crosses your mind: you are bending Aulë's noble craft to lock living wills inside cold metal — a dark threshold from which few spirits ever return unchanged.",
                        "next": "enc_035",
                        "des": ("Domination_Mercy", 0.45, "p2Aule_Manwe_Sauron", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pAule_Mercy", 0.12),
                            ("p2Aule_Manwe_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_035",
        "title": "The First Captives Brought to the Iron Pits",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Iron grates clang down behind five newly taken Quendi in the chilled antechamber "
            "between Utumno's outer ramparts and the roaring subterranean furnaces below. They "
            "huddle together beneath pale sulfur-lamps, their starlit eyes wide with quiet "
            "disbelief that a world so newly woken already holds hammered chains, sealed vaults, "
            "and windowless stone. Unlike Aulë's silent stone-shaped Dwarves or the howling "
            "beasts of the northern ice, these captives radiate living, incandescent fëar — "
            "fragile in flesh yet astonishingly fierce in memory, grief, and newborn language. "
            "High above the damp basalt ceiling, your outer scouts report golden trumpets "
            "echoing faint across the western marshes, warning that the Valar's vigilance has "
            "finally begun to stir. Before Melkor drags these prisoners down into his deepest "
            "ruin, they stand briefly in your sole keeping."
        ),
        "options": [
            {
                "text": "Interrogate the captives with icy courtesy in your private drafting chamber, probing how Ilúvatar's Flame binds fëa to flesh.",
                "reactions": [
                    {
                        "text": "Dismissing the whipping-thralls, you offer warm water and ask precise questions about Cuiviénen's geography, kinship, and songs. Startled by your calm, luminous voice, two elders speak freely — giving you exact intelligence on every eastern valley before Utumno's outer horns sound alarm.",
                        "next": "enc_040",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Your clinical gaze measures how tightly their bright spirits cling to their bodies even in terror, discovering why Melkor can warp living matter yet never create true life. Storing that secret away, you step onto the high bastion as the Sea of Helcar begins to quake.",
                        "next": "enc_040",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pAule_Craft", 0.06),
                        ],
                    },
                    {
                        "text": "Mid-question, one elder lifts her head and whispers that the Shining Hunter already rides toward the West to summon the Powers. Recognizing the mortal peril immediately, you seal your ledgers and ascend to the western watch-spires to meet the Valar's march.",
                        "next": "enc_039",
                        "des": ("Guile_Candor", 0.45, "pManwe_Echo", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pManwe_Echo", 0.08),
                            ("pEonwe_Echo", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Surrender the defiant prisoners to Melkor's chain-masters and ascend at once to the outer ice-towers to watch for Valarin banners.",
                "reactions": [
                    {
                        "text": "Leaving the shrieking iron doors behind without a backward glance, you climb to the windswept northern crest just as silver lightning splits the western sky. Far across the shattered plains, the host of Aman advances in blinding majesty — war for the sake of the Elves has begun.",
                        "next": "enc_039",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pEonwe_Echo", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Melkor takes your swift handoff as proof of brisk obedience, yet Gothmog's mocking laugh follows you up the stone stairs. On the outer glacis you watch Tulkas's bright vanguard smash the frontier cairns, already calculating which fortress walls will crumble first.",
                        "next": "enc_039",
                        "des": ("pMelkor_Fealty", -0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pMelkor_Fealty", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("p2Gothmog_Melkor_Sauron", -0.08),
                            ("pAule_Mercy", 0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Before you can even clear the snow-swept upper parapet, colossal earthquakes heave through the dark roots of the Iron Mountains as Ulmo's furious inland waters surge eastward — cutting off every outer road and trapping your field command right along Utumno's breaking siege-ring.",
                        "next": "enc_040",
                        "des": ("FairForm_Terror", -0.40, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pGothmog_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Test subtle sorcerous bindings on a lone captive's memory, measuring how cleanly fear fractures loyalty without scars or branding-irons.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.35, "Domination_Mercy", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.25, "Morgoth_Echo", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Laying two cold fingers against the Elf's temple, you weave a quiet chord of dread straight into his waking memory until the stars themselves seem treacherous to him. The precision thrills your dark intellect — though a sudden tremor through Utumno's floor heralds the coming siege.",
                        "next": "enc_040",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.45, 0.12, ("Domination_Mercy", 0.35, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pAule_Mercy", 0.12),
                            ("pMelian_Fair", -0.10),
                        ],
                    },
                    {
                        "text": "The broken prisoner whispers every secret footpath around Cuiviénen before collapsing into dull, compliant silence. Yet even as you record the triumph of cold sorcery, messengers rush in shouting that the Valar's bright armies have crossed the Great Sea.",
                        "next": "enc_039",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pThingol_Guile", 0.10),
                            ("pEonwe_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Binding another living spirit's memory leaves an acrid, freezing chill clinging stubbornly to your slender fingertips — stark proof that every invisible chain forged around a free will demands a lasting sliver of the jailer's own essence just to hold the tension taut.",
                        "next": "enc_040",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pUngoliant_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Quietly ease the iron fetters of one young minstrel in exchange for maps of Cuiviénen's approaches — sparing her torment while harvesting intelligence.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.30, "FairForm_Terror", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.25, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Unlocking her wrists in quiet silence, you hide her inside a dry stone store-vault away from Melkor's chain-masters after she traces the river-fords on wax. Neither wholly merciful nor wholly cruel, you step onto the western ridge to meet the coming Valarin storm.",
                        "next": "enc_039",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.40, 0.12, ("Guile_Candor", 0.15, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pAule_Mercy", -0.10),
                            ("pMelian_Fair", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Her grateful wonder at your fair, restrained bearing stirs a faint, stinging memory of Aulë's bright halls before Utumno was ever dug. Before you can weigh that echo further, the northern roof groans as the Valar's first siege-blows strike the ice.",
                        "next": "enc_040",
                        "des": ("pAule_Mercy", -0.45, "p2Aule_Manwe_Sauron", -0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pAule_Mercy", -0.12),
                            ("Domination_Mercy", -0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Aule_Manwe_Sauron", -0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Securing her quiet trust costs you nothing of value and buys an unguarded informant whose trembling charcoal sketches reveal every pass the Valar must cross to shelter the waking Elves. Cold strategic utility wears mercy's fair face effortlessly whenever it suits your ledger.",
                        "next": "enc_039",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pThingol_Guile", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_036",
        "title": "The Pits of Utumno and the Making of Orcs",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "Craft_Sorcery", "Greater Than or Equal To", -0.95),
        "prose": (
            "Down in the soot-blackened nadir of Utumno, where sulfur-vents hiss like wounded "
            "serpents and no starlight will ever reach, Melkor enacts the foulest deed of the "
            "Elder Days. Unable to kindle the Flame Imperishable, he takes the captured Firstborn "
            "and grinds them through slow ages of dark craft, terror, and torment until grace "
            "twists into snarl and speech curdles into bitter bark — breeding the wretched race "
            "of Orcs in venomous envy of the Elves. You stand upon the iron catwalk above the "
            "clamoring pens. Every aesthetic instinct born in Aulë's bright forge recoils from "
            "this hunched, squabbling squalor; they hate their maker almost as fiercely as they "
            "hate the light. Yet thousands already swarm the tunnels at a barked command, and "
            "high overhead the basalt roof shudders under distant Valarin thunder."
        ),
        "options": [
            {
                "text": "Turn away with fastidious revulsion from Melkor's flesh-warping, yet organize rations, iron gear, and drills to forge the squalid brood into a disciplined host.",
                "reactions": [
                    {
                        "text": "Melkor's spite creates only rabble; your cold geometry turns rabble into legions. You standardize curved blades, ration-stores, and drum-signals along the ramps until the shrieking pens move in silent blocks — ready to man Utumno's breached walls when the inland sea boils.",
                        "next": "enc_040",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pGothmog_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Refusing to soil your white robes inside the filthy breeding-cells earns Gothmog's sneering mockery along the iron stairs, yet when your armored Orc-regiments hold the outer galleries twice as long as his frenzied pack, Melkor's cold smile cleanly vindicates your disdain for chaos.",
                        "next": "enc_040",
                        "des": ("Autonomy_Fealty", 0.45, "p2Melkor_Gothmog_Sauron", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pGothmog_Order", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Even as your cold drill-sergeants hammer silent iron order into the hunched ranks below, a violent subterranean shockwave tears open the northern dome in blinding dust — summoning you inward toward the deep throne-hall where Tulkas himself crashes through Melkor's outer guard.",
                        "next": "enc_041",
                        "des": ("Morgoth_Echo", 0.40, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pMelkor_Fealty", -0.08),
                            ("pEonwe_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Descend beside Melkor into the smoke-choked vaults, lending your own cold sorcery to bind fear and spite permanently into the warped lineage.",
                "reactions": [
                    {
                        "text": "Stepping down into the bitter reek, you braid shadow-chants through Melkor's furnace-spells until the trembling creatures lock onto a master's will like iron filings to lodestone. Your power deepens starkly, though the last clean shimmer of Mairon dims beneath Utumno's soot.",
                        "next": "enc_041",
                        "des": ("Morgoth_Echo", 0.50, "Craft_Sorcery", -0.45, 0.12, ("Domination_Mercy", 0.45, -0.30)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("pMelkor_Fealty", -0.12),
                            ("pAule_Mercy", 0.14),
                        ],
                    },
                    {
                        "text": "Standing shoulder to shoulder with the Dark Lord in his darkest labor seals your dread reputation across every pit; even Gothmog falls silent when your cold will stills a thousand snarling beasts at once just as Tulkas batters the upper doors.",
                        "next": "enc_041",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pGothmog_Terror", -0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Morgoth_Echo", 0.12),
                        ],
                    },
                    {
                        "text": "Your cold sorcerous tethers hold the panicked, snarling swarm tightly together when the first titanic Valarin quake splits Utumno's eastern sluices wide open — letting you fling wave after disciplined wave of iron-shod Orcs straight into the smoking breach along the boiling shores of Helcar.",
                        "next": "enc_040",
                        "des": ("Ring_Anchor", 0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Order_Chaos", -0.06),
                            ("pEonwe_Mercy", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Challenge Melkor openly on the iron catwalk: warn him that malformed slaves bred from hatred will rot from within and fail clean command.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "Autonomy_Fealty", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Guile_Candor", "Less Than or Equal To", 0.30, "Craft_Sorcery", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Melkor rounds on you with fire dripping from his knuckles, furious that Aulë's ghost still speaks through your lips. You hold your ground without flinching — until the iron roof splits above both your heads and Tulkas's ringing laugh ends the argument.",
                        "next": "enc_041",
                        "des": ("Guile_Candor", -0.45, "p2Gothmog_Melkor_Sauron", 0.40, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", -0.12),
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your sharp architectural indictment grates rawly against Melkor's jealous malice, yet even he cannot deny that your orderly western vaults outlast his chaotic brawls. Scowling through sulfur-smoke, he banishes you coldly to hold the outer iron ramparts above the shaking Sea of Helcar.",
                        "next": "enc_040",
                        "des": ("Order_Chaos", 0.45, "pMelkor_Order", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("Guile_Candor", -0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Speaking with austere candor against hideous mockery cools a dark fever inside your own spirit — reminding you sharply as Tulkas's first roar rattles the basalt above that you joined the North for sovereign geometry, never for Melkor's spiteful mutilation of living craft.",
                        "next": "enc_041",
                        "des": ("Domination_Mercy", -0.40, "Craft_Sorcery", 0.45, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Craft", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Study the dark alchemy by which Melkor pours his own essence into his thralls — measuring how loosely scattered power weakens the master.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.15, "Craft_Sorcery", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Watching Melkor bleed immense spirit into thousands of squabbling thralls and barren iron walls reveals a staggering truth: he is spending himself into dust! If you ever bind your power into matter, it will be concentrated into one indestructible focal vessel — never spilled like water.",
                        "next": "enc_040",
                        "des": ("Ring_Anchor", 0.50, "Order_Chaos", 0.45, 0.12, ("Autonomy_Fealty", 0.35, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "You already see the tremor in Melkor's great frame — diminished from the giant who cracked the Two Lamps by his own sprawling malice. When Tulkas's footstep shakes the iron pillars above, you know with chilling certainty that your master will fall.",
                        "next": "enc_041",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Calculating the exact leakage of spirit between lord and thrall turns horror into pure physics for your analytical mind. Pocketed safely inside your iron ledger, that theorem will shape the Second Age long after Utumno lies drowned beneath the sea.",
                        "next": "enc_040",
                        "des": ("Craft_Sorcery", 0.45, "pAule_Craft", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_037",
        "title": "The Horn of Oromë Echoes Across the East",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "Across the dim pine-valleys west of Cuiviénen, a sound breaks that turns every "
            "shadow-beast to trembling froth: the great horn Valaróma, blown by Oromë the Hunter "
            "riding white Nahar with hooves flashing silver sparks across the frost. In a single "
            "heartbeat your Dark Rider ruse meets its true rival. Many terrified Quendi bolt into "
            "rock-clefts at the hoofbeats, remembering the shadows that haunted their woods — yet "
            "the boldest among them catch the unmistakable light of Aman in Oromë's eyes and step "
            "forward in sudden wonder. Farther west along a hushed stream of stars, another fainter "
            "music trembles through the twilight: nightingales gathering around Melian, who walked "
            "out of Lórien's gardens into the dim woods of Middle-earth. You stand unseen on the "
            "crag while the hinge of the Age swings open."
        ),
        "options": [
            {
                "text": "Withdraw swiftly behind the frosty ridge as Nahar's silver sparks flare, carrying urgent warning north that the Valar have found the Firstborn.",
                "reactions": [
                    {
                        "text": "Refusing to risk exposure beneath Oromë's piercing gaze, you melt into grey hillside mist and ride hard through the iron passes. Reaching the northern marches ahead of the storm, you prepare Utumno and Angband for the inevitable wrath of the united Pantheon.",
                        "next": "enc_039",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pManwe_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your swift northern courier-run outstrips even Melkor's black ravens across the frozen uplands, yet as you race westward over the dark steppes you already hear the distant, unmistakable thunder of Manwë's winds gathering behind Oromë's urgent return to Valinor.",
                        "next": "enc_039",
                        "des": ("Autonomy_Fealty", 0.45, "pMelkor_Order", 0.35, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pEonwe_Echo", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Melkor's raging iron-horn summons drags you straight down into Utumno's innermost subterranean gallery instead of Angband's outer western shelf — arriving just in time to feel the first titanic shock of Tulkas's bright vanguard smashing through the northern gates.",
                        "next": "enc_041",
                        "des": ("pMelkor_Fealty", -0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pMelkor_Fealty", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pGothmog_Order", 0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Stay cloaked in twilight along the far shore to study Oromë's parley with the Quendi, gauging how deeply your Dark Rider rumors took root.",
                "reactions": [
                    {
                        "text": "Crouched behind silver willow-roots, you watch half the clans linger distrustfully in the shadows even while bold ambassadors approach Nahar's bridle. Your harvest of suspicion will echo for millennia — dividing Avari from Eldar long after Oromë rides west.",
                        "next": "enc_039",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.12, ("pThingol_Guile", 0.25, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pThingol_Guile", 0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Oromë's golden lance gleams scarcely a bowshot from your damp stone hiding-place among the sedges, yet your immaculate composure keeps your Maia aura indistinguishable from cold river-granite. Learning the Valar's exact intentions toward Cuiviénen proves worth every perilous, breathless heartbeat.",
                        "next": "enc_039",
                        "des": ("FairForm_Terror", 0.40, "p2Eonwe_Aule_Sauron", 0.35, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pManwe_Echo", -0.08),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "When Oromë's hound Huan-kin scent black ash on the breeze and bay fiercely toward your crag, you vanish through a subterranean basalt vent and race straight back to Utumno's deepest redoubt before the Valar close the iron ring.",
                        "next": "enc_041",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pEonwe_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hurl a razor-sharp squall of black sleet across Oromë's flank to scatter the timid folk before retreating toward Melkor's deepest vault.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.10, "Domination_Mercy", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.35, "Craft_Sorcery", "Less Than or Equal To", 0.40),
                "reactions": [
                    {
                        "text": "Jagged frost-hail slashes across the shore, driving dozens of panicking Elves deeper into the eastern mountains even as Oromë wheels Nahar in blazing wrath. Outracing his golden arrow by a breath, you drop into Utumno's deepest halls trailing thunder behind you.",
                        "next": "enc_041",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.40, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pEonwe_Echo", 0.12),
                            ("pGothmog_Terror", -0.10),
                            ("pManwe_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Your bold storm-strike fractures the starlit parley without costing a single northern scout, yet Oromë's furious answering blast of Valaróma brands your dark signature openly across the sky — guaranteeing that Manwë's wrathful host marches straight for Utumno's iron throat.",
                        "next": "enc_041",
                        "des": ("FairForm_Terror", -0.45, "p2Aule_Manwe_Sauron", 0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Guile_Candor", -0.10),
                            ("pManwe_Echo", 0.12),
                            ("p2Aule_Manwe_Sauron", 0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Pulling cleanly back across the smoking eastern uplands while Oromë rallies the shaken, scattered Quendi beside the waterfalls, you buy three clear starlit days to climb the northwestern ridges and watch the great host of Aman assemble along Middle-earth's shores.",
                        "next": "enc_039",
                        "des": ("Order_Chaos", 0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pMelkor_Order", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Lay aside shadow and iron beside the starlit reeds, and answer the distant nightingale-song drifting out of Melian's twilight grove.",
                "secret": True,
                "vis": make_metric_gate("FairForm_Terror", 0.20, "Domination_Mercy", 0.00, 1.25, "pMelian_Fair", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.25, "Morgoth_Echo", "Less Than or Equal To", 0.65),
                "reactions": [
                    {
                        "text": "Unbuckling your cold iron clasp, you breathe a single hushed silver interval across the starlit water — the clear voice Mairon once sang beside Aulë's anvil. Far in the western dusk the nightingales answer in breathless recognition, opening a hidden twilight parley beyond war and chains.",
                        "next": "page_secret_03",
                        "des": ("FairForm_Terror", 0.45, "pMelian_Fair", 0.45, 0.14, ("Domination_Mercy", -0.15, -0.35)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pMelian_Fair", 0.14),
                            ("pMelian_Order", 0.10),
                            ("Domination_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("pAule_Mercy", -0.10),
                        ],
                    },
                    {
                        "text": "For one suspended hour Oromë's horn and Melkor's frost both fall away behind a curtain of silver star-mist. Drawn by a kinship older than Utumno, you step into the hushed glade where Melian awaits the sole fellow Maia who still remembers unmarred proportion.",
                        "next": "page_secret_03",
                        "des": ("Order_Chaos", 0.45, "pMelian_Order", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pMelian_Order", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Before your quiet silver note can bridge the misty dark stream to reach Melian's grove, a harsh blast of Valaróma tears across the pine-tops and Melkor's cold iron tether pulls fiercely at your ribs — dragging you grimly northward toward Utumno's doomed subterranean halls.",
                        "next": "enc_041",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", -0.35, -0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pMelian_Fair", 0.06),
                            ("Order_Chaos", 0.06),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_038",
        "title": "Sealing Angband's Unmapped Lower Vaults",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far west of Utumno, where the Iron Mountains stoop toward the cold northwestern sea, "
            "Angband was dug as Melkor's outer shield against sudden Valarin assault — and entrusted "
            "solely to your command. Yet while Melkor pours half his pride into Utumno's boastful "
            "spires, you have measured the bedrock with Aulëan precision. Beneath Angband's known "
            "armories and wolf-kennels lie three vast natural magma-galleries plunging miles into "
            "the cold mantle of Arda. Already the western sea swells unnaturally as the Powers "
            "prepare to cross Middle-earth in wrath. If Utumno cracks beneath Tulkas's fists, "
            "whatever remains visible above ground will be broken to dust — unless an architect "
            "prepares a vault so silent, so seamless, that even Aulë's footsteps pass blindly over it."
        ),
        "options": [
            {
                "text": "Conceal three subterranean tiers beneath false basalt bulkheads and erase their shafts from every ledger Melkor or Gothmog has ever seen.",
                "reactions": [
                    {
                        "text": "Working only with mute iron-thralls whom you afterward disperse to outer posts, you lock seamless volcanic slabs across the deep vertical chimneys and burn the original survey-plates. When the storm breaks, you alone hold the keys to an intact subterranean kingdom.",
                        "next": "enc_042",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.45, 0.12, ("Order_Chaos", 0.35, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pMelkor_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Every load-bearing rib matches the surrounding mountain's natural acoustic resonance so no Valarin hammer-blow rings hollow above it. As the final sluice-bar slides shut, Gothmog's scorched vanguard comes pounding down the volcanic vents seeking shelter from the upper sky.",
                        "next": "enc_042",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "With Angband's deepest unmapped sanctuary sealed behind dead rock and stocked with raw star-metal ingots and clean subterranean water-conduits, you march eastward at the head of a lean smith-column to observe Utumno's doomed defense before the Sea of Helcar boils over.",
                        "next": "enc_040",
                        "des": ("pMelkor_Order", 0.40, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pMelkor_Order", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", 0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Fortify Angband's outer iron doors to delay the Valar's vanguard while marching your finest artificers east to shore up Utumno's cracking walls.",
                "reactions": [
                    {
                        "text": "Your triple iron portcullises and stepped basalt glacis turn Angband's entrance into a punishing anvil that will bleed any hasty assault. Leaving trusted lieutenants behind, you reach Utumno just as Ulmo's tidal fury slams into the eastern bastion-walls.",
                        "next": "enc_040",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("pMelkor_Order", 0.12),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Melkor greets your swift eastern reinforcement with rare, grim gratitude while Utumno's outer towers sway like reeds in Manwë's tempest. Yet every minute spent bracing his crumbling ramparts teaches you how swiftly even mighty iron melts before united Valar.",
                        "next": "enc_040",
                        "des": ("pMelkor_Fealty", -0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pMelkor_Fealty", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "Before your marching smith-column even clears the frozen middle pass, blinding silver lightning cleaves the Iron Mountains in two and drives Gothmog's retreating Balrogs straight back into your western lava-tunnels — forcing you to pivot instantly to contain their roaring, fiery panic.",
                        "next": "enc_042",
                        "des": ("pGothmog_Order", 0.45, "p2Gothmog_Melkor_Sauron", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Anchor silent sorcerous wards along the magma-shafts so any Balrog or Vala peering downward senses only cold dead bedrock above your secret vaults.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.15, "Guile_Candor", "Greater Than or Equal To", -0.05),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "Craft_Sorcery", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "Pressing dark alloy sigils straight into the living basalt, you weave an acoustic and spiritual blankness over the deepest shafts. Not even Aulë's ear for stone or Gothmog's flame-sense pierces the hush — turning Angband's hidden roots into your private citadel.",
                        "next": "enc_042",
                        "des": ("Ring_Anchor", 0.50, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", -0.08),
                            ("Autonomy_Fealty", 0.12),
                            ("pAule_Craft", -0.06),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "The ward drinks a measured thread of your own Maia fire and settles cold as ice across the deep stone. Satisfied that your fallback will endure three Ages if needed, you turn east toward Utumno's shaking towers to witness the siege.",
                        "next": "enc_040",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "When Gothmog's charred vanguard erupts down the upper vents fleeing Tulkas's wrath, your silent wards deflect them cleanly away from your deepest archives — leaving the Lord of Balrogs standing bewildered on the upper basalt shelf awaiting your terms.",
                        "next": "enc_042",
                        "des": ("pGothmog_Order", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_039",
        "title": "The Valar March — War for the Sake of the Elves",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "The western horizon turns the color of white-hot silver as the Powers of Arda cross "
            "the Great Sea in full array for the first time since the breaking of the Two Lamps. "
            "From a razor-edged basalt spur above Angband's outer trench, you watch the storm of "
            "Aman break over the northwestern coasts. Manwë's gales scour Melkor's frost-clouds "
            "apart like torn silk; Ulmo's rising tides carve fresh gulfs and shatter ancient "
            "capes; and at the vanguard march Eönwë's bright banners, Aulë's great mountain-breaking "
            "hammer, and Tulkas laughing like rolling bronze thunder. Even Middle-earth itself "
            "trembles beneath their wrath, for they come not merely to punish rebellion but to "
            "shield the waking Quendi from Utumno's shadow. Angband's upper gates already groan "
            "beneath the first shockwave while Melkor summons every captain eastward."
        ),
        "options": [
            {
                "text": "Study the Valar's advancing banners from the northwestern crags, calculating Utumno's inevitable collapse before deciding where to stand.",
                "reactions": [
                    {
                        "text": "Measuring the sheer synchronized violence of Aulë, Ulmo, and Tulkas together leaves zero room for illusion: Melkor's sprawling northern fortress cannot endure this tempest. Moving swiftly along the shattered ridge, you arrive outside Utumno's smoking mouth in time to witness your master's chains.",
                        "next": "enc_043",
                        "des": ("Order_Chaos", 0.45, "p2Eonwe_Aule_Sauron", 0.35, 0.12, ("pEonwe_Echo", 0.15, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pEonwe_Echo", 0.08),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "For one piercing instant you spot Aulë striding through the lightning in bright mail, his brow heavy with grief at unmaking the very mountains he once taught you to build. Turning sharply from that painful sight, you track the Valar's eastern march straight to Utumno's fall.",
                        "next": "enc_043",
                        "des": ("pAule_Craft", 0.45, "Domination_Mercy", -0.35, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pAule_Craft", 0.08),
                            ("p2Aule_Manwe_Sauron", -0.08),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Seeing Eönwë's bright winged vanguard wheel straight past Angband's blasted upper iron gate without pausing even once to sound its deeper volcanic vents, you immediately reverse course and descend silently into the dark subterranean tunnels right beneath the marching Valar's boots.",
                        "next": "enc_044",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pManwe_Echo", -0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Abandon Angband's shattered upper ramparts immediately and slip down into its deepest hidden galleries before the Valar map the western vents.",
                "reactions": [
                    {
                        "text": "While your outer garrisons fall in blinding lightning above, you seal the hidden vertical chimneys behind you and drop three miles into dead, cold bedrock. Above the stone ceiling, the triumphant footsteps of Aman's vanguard thunder past without suspecting who breathes beneath them.",
                        "next": "enc_044",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("p2Manwe_Eonwe_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Choosing cool survival over Melkor's doomed, thunderous pride feels chillingly clean inside the mountain's heart. Surrounded by salvaged star-metal ingots, sealed ledgers, and silent water-cisterns in the cold dark below Angband, you listen calmly as the storm sweeps eastward over your untouched sanctuary.",
                        "next": "enc_044",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "A sudden collapsing seismic shelf seals the western return-stair completely behind your retreating scouts, forcing you out along a hidden northern lava-duct that surfaces amid drifting ash just west of Utumno's breached gates as Melkor is hauled forth in shining iron.",
                        "next": "enc_043",
                        "des": ("Morgoth_Echo", 0.45, "pMelkor_Fealty", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("pMelkor_Fealty", -0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pEonwe_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stage a sharp, disciplined rearguard ambush at Angband's broken outer gates to lure Manwë's heralds east toward Utumno and mask your deep vaults.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Domination_Mercy", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.10, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Your iron wolf-packs and false smoking decoys draw Eönwë's blazing spear-line cleanly away from the western shafts toward the eastern road. Satisfied that the Valar believe Angband wholly gutted, you melt backward through concealed vents into the untouched depths below.",
                        "next": "enc_044",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("pEonwe_Echo", 0.08),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Trading one fierce volley of cold lightning with Eönwë's heralds buys precious hours for your eastern artificers before you slip clear into the mountain mist — arriving on the grey heights above Utumno just as Aulë's great chain locks around Melkor's throat.",
                        "next": "enc_043",
                        "des": ("FairForm_Terror", -0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pEonwe_Echo", 0.12),
                            ("pEonwe_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Your calculated rearguard feint succeeds so completely that Aulë's hurried sappers collapse only the empty upper barbican and smoking guard-towers, sealing thousands of tons of clean fractured basalt right over your intact lower vaults like a natural stone lid.",
                        "next": "enc_044",
                        "des": ("Craft_Sorcery", 0.45, "p2Eonwe_Aule_Sauron", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_040",
        "title": "Siege of Utumno — The Sea of Helcar Shakes",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "The Battle of the Powers tears the northern continent apart in blinding thunder and "
            "scalding steam. Along the jagged shores of the Sea of Helcar, great bays widen in a "
            "single night while volcanic fire leaps from fractured ridges all across the Ered "
            "Engrin — so fierce is the shock that even the distant Quendi beside Cuiviénen hide "
            "their faces in awe beneath the shuddering stars. Around Utumno's mighty iron domes "
            "the siege grinds mercilessly downward: Aulë splits the outer basalt buttresses with "
            "ringing strokes, Oromë's golden shafts pierce the cloud-curtains, and Eönwë's bright "
            "heralds drive Melkor's snarling Orc-legions and Balrogs back gallery by smoking "
            "gallery. Standing atop an exploding obsidian parapet, you feel the entire fortress "
            "groaning toward collapse while your master retreats inward toward his deepest pit."
        ),
        "options": [
            {
                "text": "Direct Utumno's buckling parapets long enough to evacuate your star-metal ingots and cipher-plates before the final dome collapses.",
                "reactions": [
                    {
                        "text": "While Gothmog's lesser fiends shatter themselves blindly against Tulkas's shield-wall, you coolly load three sealed iron sledges with metallurgy charts, alloy bars, and eastern maps. Watching the last great spire topple into boiling brine, you reach the outer ridge as Melkor is led out in chains.",
                        "next": "enc_043",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Every relentless minute spent holding Utumno's crumbling iron curtain proves your icy nerve under Valarin lightning; even Melkor's shattered, fleeing captains remember long afterward that Sauron never panicked when the very sky split open above the Sea of Helcar.",
                        "next": "enc_043",
                        "des": ("Domination_Mercy", 0.45, "p2Melkor_Gothmog_Sauron", 0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Fealty", -0.10),
                            ("pGothmog_Order", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "A sudden volcanic fault-line splits straight beneath your eastern iron bastion, pitching half your outer guard into the scalding inland sea and flinging you back across cracked obsidian shelves into the stark, ash-strewn silence left behind after the Valar withdraw westward.",
                        "next": "enc_045",
                        "des": ("Morgoth_Echo", 0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Slip out through the steaming sulfur-drains as the outer domes buckle, cutting your tether to Utumno's doom before Tulkas seals the stair.",
                "reactions": [
                    {
                        "text": "Only fools perish for a broken wall. Dropping through a narrow obsidian culvert choked with ash-mist, you crawl clear of the Valar's bright encirclement and vanish into the grey ravines — emerging days later into the eerie, hollowed stillness of a shattered North.",
                        "next": "enc_045",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.45, 0.12, ("pMelkor_Fealty", 0.25, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("pMelkor_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Abandoning Melkor's doomed seat leaves no guilt upon your conscience — only cold clarity. As the last distant echoes of battle die over the smoking craters, you realize the entire northern wilderness now lacks every master save yourself.",
                        "next": "enc_045",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", -0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Your low sulfur drain-tunnel exits unexpectedly high upon a wind-scoured western crag directly above the Valar's bright triumphal road, forcing you to crouch motionless behind black scree in freezing mist while Melkor is dragged past below in gleaming chains.",
                        "next": "enc_043",
                        "des": ("FairForm_Terror", 0.35, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pManwe_Echo", -0.06),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Raise a choking wall of black sorcery and volcanic ash across the eastern causeway to blind Eönwë's vanguard and cover your smiths' escape.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.35, "Morgoth_Echo", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.15, "FairForm_Terror", "Less Than or Equal To", 0.35),
                "reactions": [
                    {
                        "text": "Swirling pitch-dark cloud-columns leap from your outstretched hands and swallow Eönwë's silver banners in stinging night. Though the Herald's radiant blade soon cleaves the curtain apart, sixty of your finest smiths slip away alive as Utumno's gates finally yield.",
                        "next": "enc_043",
                        "des": ("Craft_Sorcery", -0.45, "p2Manwe_Eonwe_Sauron", 0.35, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pEonwe_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("p2Manwe_Eonwe_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "The choking dark veil holds across the smoking causeway long enough for you to withdraw cleanly into the cracked northern barrens without leaving a trace of your spirit-signature. When the ash-clouds finally settle, Utumno lies roofless and quiet under cold starlight.",
                        "next": "enc_045",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", -0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Locking wills briefly against Eönwë's bright heraldry burns an indelible mark into both your memories — a silent promise that when the West marches again at the end of the First Age, Manwë's champion will remember your shadow.",
                        "next": "enc_043",
                        "des": ("pEonwe_Echo", 0.45, "FairForm_Terror", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pEonwe_Echo", 0.14),
                            ("pEonwe_Mercy", 0.10),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stand briefly in fair guise upon a crumbling archway watching Aulë's lightning cleave Melkor's spires — measuring the full reach of an undivided Pantheon.",
                "reactions": [
                    {
                        "text": "Seeing your former master shatter mountains with calm, terrible efficiency burns away any romantic illusion about defying Valinor by brute force alone. Slipping back into the cold northern silence afterward, you swear that future dominion will rely on subtlety, not loud stone towers.",
                        "next": "enc_045",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.45, 0.12, ("Morgoth_Echo", 0.05, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "For half a heartbeat Aulë's distant gaze sweeps across the falling arch and catches your tall, silver-cloaked silhouette amid the smoke — sorrow flickering across his face before a collapsing pinnacle hides you and carries you along the ridge toward Melkor's binding.",
                        "next": "enc_043",
                        "des": ("pAule_Mercy", -0.45, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pAule_Mercy", -0.10),
                            ("p2Aule_Manwe_Sauron", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Witnessing the sheer continental cataclysm required just to unseat Melkor leaves a grim, chilling calculation inside your ledger: the Valar will never march like this lightly again, for every time they strike in full fury they break the very world they love.",
                        "next": "enc_045",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pManwe_Echo", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_041",
        "title": "Tulkas Wrestles Melkor Beneath the Roofs of Iron",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "In Utumno's innermost vault, where thirty-foot pillars of forged iron groan beneath "
            "the weight of broken mountains, the oldest tyrant of Eä meets his match. The great "
            "doors explode inward in molten splinters, and Tulkas Astaldo strides through the "
            "smoke unarmed, golden hair blazing like a furnace, laughing aloud with terrible joy. "
            "Melkor towers to meet him wrapped in lightning and freezing black flame — yet his "
            "long scattering of power into fortresses, ice, and wretched Orcs has left him slower "
            "than before. Iron benches shatter into powder as the two Valar lock arms; then "
            "Tulkas drives Melkor face-down into the scorched basalt dust while Aulë steps "
            "forward behind him carrying a gleaming coil of unbreakable metal. From the jagged "
            "shadow of a cracked arcade, you watch the crown of the North roll across the floor."
        ),
        "options": [
            {
                "text": "Watch motionless from the fractured colonnade as Tulkas throws Melkor face-down in dust — engraving the folly of scattered power into your mind.",
                "reactions": [
                    {
                        "text": "You feel neither grief nor loyalty as Aulë's bright fetters bite your master's wrists — only icy clarity. Melkor fought with bloated pride and bled his essence across whole continents; slipping out after the Valar depart, you stand alone amid the hushed northern ruins.",
                        "next": "enc_045",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Seeing the mightiest of the Ainur humbled face-down on his own floor cools every reckless impulse in your spirit. You memorize the exact stance of Tulkas's grip and retreat quietly into the ash-drifted silence once the bright host climbs back toward the stars.",
                        "next": "enc_045",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "When Eönwë's searching star-bright lamp-beam sweeps dangerously near your shattered iron pillar, you fold your shadow tight against the cold basalt, duck instantly through a concealed western lava-chute, and race miles underground in breathless silence straight back beneath Angband's sealed vaults.",
                        "next": "enc_044",
                        "des": ("FairForm_Terror", 0.40, "Guile_Candor", 0.45, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pEonwe_Echo", -0.06),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Use the thunder of Tulkas's triumph to vanish through the western lava-conduits straight toward Angband's untouched lower vaults.",
                "reactions": [
                    {
                        "text": "While every Vala's gaze locks onto the bound Dark Lord, you slip silently down a narrow basalt spillway leading westward beneath the Iron Mountains. Reaching Angband hours before the victors' scouts sweep the outer gates, you seal yourself beneath miles of dead rock.",
                        "next": "enc_044",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pManwe_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your swift subterranean withdrawal preserves your core retinue of loyal smiths and silent record-keepers wholly untouched while Utumno's remaining Balrogs scatter blindly down the burning vents. Deep beneath Angband's basalt roots you listen calmly as the storm passes overhead.",
                        "next": "enc_044",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Halfway west through the smoking dark, a thunderous roof-collapse shears the magma conduit cleanly in two, forcing you to climb upward onto the broken northern glacier only after the Valar have already borne bound Melkor over the western sea.",
                        "next": "enc_045",
                        "des": ("Morgoth_Echo", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Cast a blinding lattice of iron-wards across the crumbling arcade to shield Melkor's surviving lieutenants from Eönwë's spear-light as you withdraw.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "Craft_Sorcery", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.20, "Domination_Mercy", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Your geometric iron-curtain snaps across the falling archway, deflecting Eönwë's piercing ray long enough for two score lesser Maia-servants and wolf-captains to dive down the western tunnel. They follow you beneath Angband owing their survival to Sauron — not fallen Melkor.",
                        "next": "enc_044",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.45, 0.12, ("Autonomy_Fealty", 0.35, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.14),
                            ("pGothmog_Order", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("pEonwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Holding the jagged iron ward taut against Eönwë's spear-light costs a blistering surge of your own Maia fire, yet wins fierce, unspoken fealty from the scattered northern captains who regroup silently around your cold standard once stillness falls over Utumno's crater.",
                        "next": "enc_045",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Aulë recognizes the clean, unmistakable Aulëan load-geometry locked inside your collapsing iron barrier and pauses one heavy step in bitter grief — unwittingly granting you the exact three breathless heartbeats you need to vanish cleanly beneath Angband's lower basalt doors.",
                        "next": "enc_044",
                        "des": ("pAule_Craft", 0.45, "p2Aule_Manwe_Sauron", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pAule_Craft", 0.10),
                            ("p2Aule_Manwe_Sauron", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Linger one perilous heartbeat to snatch a glowing splinter of Melkor's shattered iron scepter from the molten floor before fleeing the vault.",
                "reactions": [
                    {
                        "text": "Scorching your palm to black silver, the jagged shard still hums with Melkor's concentrated Void-resonance even after its owner is dragged away in chains. Bearing that cold relic into the silent aftermath, you possess a dark tuning-fork for every shadow left in Middle-earth.",
                        "next": "enc_045",
                        "des": ("Ring_Anchor", 0.50, "Morgoth_Echo", 0.45, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pUngoliant_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Sealing the humming black iron splinter inside a heavy lead-lined casing, you plunge down the steep western magma-shaft beneath Angband's silent roots — eager to dissect at leisure how Melkor fused pure Void-malice into dense metal without cracking its crystalline grain.",
                        "next": "enc_044",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "The dark relic's venomous chill bites deep into your scorched wrist as you climb out into the blasted northern snowfields under silent stars — a fierce, sobering warning that anyone who inherits Melkor's instruments risks inheriting his blinding madness too.",
                        "next": "enc_045",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_042",
        "title": "Gothmog's Retreat Through the Volcanic Vents",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "The volcanic fissures linking Utumno's shattered underside to the deep caverns of "
            "Angband roar like struck chimneys. Through blinding sulfurous soot stagger Gothmog "
            "and a remnant of scorched, bleeding Balrogs — their proud flame-manes dimmed to sullen "
            "crimson by Tulkas's wrath and Ulmo's steaming floods. Behind them Utumno's roofs have "
            "caved in; Melkor is taken. Yet even battered and hunted, the Lord of Balrogs radiates "
            "blistering arrogance, dragging his notched black axe toward your sealed western "
            "bulkheads and demanding refuge inside Angband's deepest vaults. Letting his roaring "
            "furnace-heat loose unbridled right beneath the Valar's boots could bring Aulë's "
            "hammer straight through your ceiling — yet turning Gothmog away creates a deadly "
            "enemy in the dark."
        ),
        "options": [
            {
                "text": "Unbar the narrow obsidian sluice-gate only after Gothmog swears to bank his Balrogs' fires beneath your command until the Valar depart.",
                "reactions": [
                    {
                        "text": "Flame hisses angrily across Gothmog's shoulders, yet he hears the Valar's thunder grinding overhead and knows no other bolt-hole remains. Banking their fires to cold smoke-glow, the Balrogs file through your narrow gate on your terms — acknowledging who truly governs Angband's deep sanctuary.",
                        "next": "enc_044",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.45, 0.12, ("pGothmog_Order", 0.30, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.14),
                            ("pGothmog_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "By confining Gothmog's battered, smoldering brood inside cold outer basalt chambers tightly baffled by your silent acoustic wards, you preserve Melkor's deadliest shock-troops for future ages without betraying a single tremor of heat to Aulë's searching steps overhead.",
                        "next": "enc_044",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pGothmog_Order", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Once the Valar's distant silver trumpets fade westward across the shattered coasts, Gothmog refuses to stay caged beneath your iron locks and leads half his sullen company out into the smoking craters — leaving you to meet him again across the ash-quiet North.",
                        "next": "enc_045",
                        "des": ("Morgoth_Echo", 0.45, "pGothmog_Terror", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pGothmog_Order", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Divert Gothmog's charred company into the deepest uncharted western fissures far below your own vaults so their loud heat never betrays you.",
                "reactions": [
                    {
                        "text": "Offering calm tactical logic, you guide the Balrogs down a steep magma-chasm miles beneath Angband's iron foundations — where their sullen embers vanish cleanly into Arda's volcanic roots. Free of their reckless temper, you emerge days later into the quiet rubble of the North.",
                        "next": "enc_045",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Gothmog suspects you are exiling him into the cold roots of the earth, yet his wounded demons are too spent to argue. Sealing the upper basalt chimney behind them gives you clean silence across the battered northern wastes.",
                        "next": "enc_045",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("pGothmog_Order", 0.12),
                        ],
                    },
                    {
                        "text": "With those noisy, undisciplined flame-spirits safely buried miles down in Arda's volcanic granite, your own upper basalt vaults stay silent and cold as ancient tombstones when Aulë and Eönwë walk directly across Angband's broken threshold overhead without glancing down.",
                        "next": "enc_044",
                        "des": ("Ring_Anchor", 0.40, "Guile_Candor", 0.45, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pManwe_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Assert stark iron dominance over the wounded Lord of Balrogs in the choking dark, proving that with Melkor chained, cold sovereignty outranks blind fire.",
                "vis": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.05, "Autonomy_Fealty", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.35, "Morgoth_Echo", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Your silhouette expands into blinding obsidian dread that presses Gothmog's scorched flame flat against the stone floor. For the first time since the Music, the Lord of Balrogs drops his axe-tip and yields the deep tunnel to Sauron while the Valar pass blindly above.",
                        "next": "enc_044",
                        "des": ("FairForm_Terror", -0.50, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("pGothmog_Terror", -0.14),
                            ("p2Melkor_Gothmog_Sauron", 0.14),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Chilling their wild furnace-flames with sheer iron authority forces every surviving Balrog into rigid, smoldering obedience inside the narrow shaft. Emerging afterward onto the blasted northern snowfields beneath cold stars, you command not merely broken ruins but a cowed host of ancient fire.",
                        "next": "enc_045",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pGothmog_Terror", -0.12),
                            ("pGothmog_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Gothmog obeys under icy duress while Tulkas's ringing steps still shake the fractured ceiling overhead, yet the cold, murderous venom burning inside his narrowed eyes warns you plainly that his grim truce will endure only until Melkor breaks free from Mandos.",
                        "next": "enc_044",
                        "des": ("pGothmog_Order", 0.45, "p2Gothmog_Melkor_Sauron", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_043",
        "title": "The Chain Angainor — Melkor Dragged to Mandos",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Across the smoking rubble of Utumno's breached causeway winds a procession that "
            "freezes every hidden watcher in the northern mountains. Surrounded by Eönwë's bright "
            "spears and Tulkas's watchful laughter, Melkor — once mightiest of the Ainur — walks "
            "blindfolded and bent beneath the gleaming weight of Angainor, the unbreakable chain "
            "forged by Aulë's own hands. His iron crown has been beaten into a collar around his "
            "neck, his ankles shackled tight as he is led westward toward the Great Sea and three "
            "ages of judgment in the Halls of Mandos. Hidden inside a frost-rimmed cleft high above "
            "the pass, you watch your master's humiliation in absolute stillness. No Vala looks "
            "back toward the shadowed peaks; their hearts are already racing eastward to summon the "
            "waiting Quendi to Valinor."
        ),
        "options": [
            {
                "text": "Watch in cold silence as Angainor drags Melkor westward — feeling equal parts stark relief and fierce resolve never to wear another's collar.",
                "reactions": [
                    {
                        "text": "As the bright column dwindles toward the western sea, a vast weight lifts from your shoulders. Melkor's blind spite is gone for three full Ages; stepping down into the broken quiet of the North, you breathe clean air as your own master at last.",
                        "next": "enc_045",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.45, 0.12, ("Morgoth_Echo", 0.00, -0.30)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("Morgoth_Echo", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Melkor's bound shadow still wakes an uneasy echo inside your chest — proof that even the greatest Vala breaks when he pits raw arrogance against united power. You descend quietly into the shattered plains resolved to build what he never could.",
                        "next": "enc_045",
                        "des": ("Morgoth_Echo", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pManwe_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Waste not a single heartbeat mourning a fallen, reckless tyrant: while the Valar's bright white sails are still gleaming along the western coast, you turn directly west toward Angband's broken threshold to claim the vacant northern regency before any lesser spirit dares stir.",
                        "next": "enc_046",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pGothmog_Order", 0.10),
                            ("pMelkor_Fealty", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Turn your back immediately on the westward triumph and march straight into Angband's smoking shell to seize the vacant seat of northern command.",
                "reactions": [
                    {
                        "text": "Why linger over yesterday's chained prisoner when tomorrow's iron fortress stands completely unguarded? Crossing the shattered mountain passes in swift, measured silence, you enter Angband's intact lower basalt halls ahead of every fleeing survivor and lay your bare hand upon the cold regent's stone.",
                        "next": "enc_046",
                        "des": ("Order_Chaos", 0.50, "p2Gothmog_Melkor_Sauron", 0.35, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "With Melkor bound fast in Mandos and the distant Valar consumed with shepherding the Elves across the Great Sea, vast Middle-earth has fallen quietly into an unguarded vacuum. Stepping cleanly across Angband's threshold, you already draft three unbroken Ages of silent northern dominion.",
                        "next": "enc_046",
                        "des": ("Domination_Mercy", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Along the grey, ash-strewn highland road westward, scattered packs of frightened Orc-stragglers and pale, hungry wolf-spirits creep out from frozen ravines at your scent — halting your march just long enough to impose icy, terrified silence across the shattered North.",
                        "next": "enc_045",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pGothmog_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Study the exact interlocking alloy of Angainor from afar with a smith's hunger — marveling at how Aulë forged a bond capable of holding a Vala.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.05, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Even from half a league away, your smith's eye catches the pale golden harmonic pulsing through Angainor's links: Aulë tempered living will straight into seamless metal! Turning back into the quiet ruins, you already see how a smaller circle of gold could bind far subtler kings.",
                        "next": "enc_045",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.45, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "That single glimpse of Aulë's supreme binding-chain lights a cold, brilliant fire in your brain. Striding directly westward toward Angband's hidden forges, you carry the first geometric seed of a mastery no hammer in Valinor will easily unmake.",
                        "next": "enc_046",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Seeing your old master's finest Valarin craftsmanship twisted into chains to fetter your new master stings with cold, bitter irony — reminding you out in the quiet northern snow that every subtle link forged to bind another can one day bind its own maker too.",
                        "next": "enc_045",
                        "des": ("pAule_Mercy", -0.40, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("pAule_Mercy", -0.08),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_044",
        "title": "The Valar Pass Over the Deepest Pits of Angband",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "Craft_Sorcery", "Greater Than or Equal To", -0.95),
        "prose": (
            "Ten fathoms above your vaulted basalt ceiling, the earth rings like a struck bell "
            "beneath the footsteps of the victors. Having broken Angband's iron gates and hurled "
            "down its upper towers, Aulë, Tulkas, and Eönwë stand right atop the collapsed rubble "
            "sorting smoking ironwork while Manwë's heralds call urgently from the south: the "
            "Valar are eager to reach Cuiviénen, summon the Firstborn Elves across the sea, and "
            "leave the scarred North behind. Fine granite dust sifts slowly down onto your folded "
            "black cloak in the pitch-dark chamber below. Not a single torch burns in your hidden "
            "tier; every smith and servant holds rigid silence beside the cold water-cisterns. "
            "One careless flicker of Maia spirit would bring Aulë's great hammer crashing through "
            "the bedrock — yet one hour of spotless stillness buys you three full Ages."
        ),
        "options": [
            {
                "text": "Damp your Maia aura to the dead chill of unworked granite while the footsteps of Aulë and Eönwë echo ten fathoms overhead.",
                "reactions": [
                    {
                        "text": "Folding every spark of bright forge-fire and dark malice inward until your spirit reads cold as primordial shale, you endure three timeless hours without a tremor. At last the ringing steps recede southward — leaving Angband's untouched roots entirely in your hands.",
                        "next": "enc_046",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.45, 0.12, ("FairForm_Terror", 0.10, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pManwe_Echo", -0.08),
                            ("p2Eonwe_Aule_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "For one breathless moment Aulë's great boot pauses directly above your keystone as though sensing an old pupil's geometry in the rock — then Eönwë's horn calls him toward Cuiviénen, and the greatest peril of the First Age passes clean over your head.",
                        "next": "enc_046",
                        "des": ("pAule_Craft", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("p2Aule_Manwe_Sauron", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Crouching motionless like a hunted rat beneath the ringing iron boots of your former peers burns cold, unforgiving pride straight into your marrow. Rising in the sudden empty silence afterward, you swear silently that no Vala will ever walk unchecked above your roof again.",
                        "next": "enc_046",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave a whisper-thin harmonic veil mimicking natural sulfur-echoes so Aulë's mountain-sense glides straight past the hollow iron vaults below.",
                "reactions": [
                    {
                        "text": "Matching the exact bass hum of cooling basalt veins, your delicate counter-chord turns cavernous empty halls into convincing solid rock beneath Aulë's probing heel. Outwitting the Smith of the Valar at his own craft fills you with intoxicating, ice-cold triumph.",
                        "next": "enc_046",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Your subtle illusion holds without a ripple as Tulkas kicks one shattered iron door into the snow and laughs that the pit is empty. When their golden voices vanish southward, you unlock the inner cisterns as undisputed master of Angband.",
                        "next": "enc_046",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", -0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pEonwe_Echo", -0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "Holding that delicate harmonic screen taut against Aulë's immense mountain-sense drains cold sweat across your pale brow until the last vibration fades, teaching you never to underestimate the Valar's quiet craft even when their urgent haste grants you three Ages of unexpected mercy.",
                        "next": "enc_046",
                        "des": ("Order_Chaos", 0.45, "p2Aule_Manwe_Sauron", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Listen through the cracking limestone as the Valar turn southward in urgent haste to summon the Quendi — smiling darkly at how mercy leaves doors unlocked.",
                "reactions": [
                    {
                        "text": "Their own pity for the waking Elves undoes their victory! Rather than scouring every deep tunnel of the Iron Mountains, Manwë's host hurries off to shepherd fragile singers across the sea — leaving Angband's hidden master free to rebuild in peace.",
                        "next": "enc_046",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pManwe_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "As Eönwë's voice fades talking of white ships and Valinor's peace, you reflect with biting clarity that the Powers abandon Middle-earth every single time they win a war — leaving the continent forever open to whoever endures in the dark.",
                        "next": "enc_046",
                        "des": ("Autonomy_Fealty", 0.50, "p2Manwe_Eonwe_Sauron", 0.35, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("p2Manwe_Eonwe_Sauron", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Yet deep inside the pitch-black basalt vault, overhearing Aulë's quiet, unguarded tenderness for the startled Firstborn pricks one stubborn nerve of old memory in your chest before you rise calmly and walk through the cold silence toward Angband's empty regent-seat.",
                        "next": "enc_046",
                        "des": ("Domination_Mercy", -0.40, "FairForm_Terror", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("pAule_Mercy", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_045",
        "title": "Silence in the Shattered North",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "When the Valar's bright banners vanish southward beyond the broken hills, an immense, "
            "ringing silence settles across the roof of Middle-earth. Where Utumno's proud spires "
            "once pierced the black frost, only jagged ribs of fused basalt and steaming craters "
            "remain, mirroring the seven cold stars of Valacirca in still pools of meltwater. "
            "Far to the south, the Quendi are already being called upon their Great Journey toward "
            "Aman; far to the west, Melkor lies sealed behind Mandos's doors for three long Ages "
            "of the Stars. Across hundreds of frozen leagues no Vala watches, no rival speaks, "
            "and scattered remnants of iron-thralls, wolf-spirits, and huddled Orcs creep timidly "
            "from clefts in the dark mountains awaiting a voice strong enough to order the ruin."
        ),
        "options": [
            {
                "text": "Walk alone across Utumno's smoking craters under cold starlight, auditing what survived the Valar's wrath and what can serve a cleaner design.",
                "reactions": [
                    {
                        "text": "Stepping calmly over melted iron beams and drowned vaults, you catalog intact ore-seams, unbroken water-channels, and salvageable alloys with crisp precision. Melkor built in sprawling rage; in Angband's western halls you will raise something lean, silent, and infinitely harder to break.",
                        "next": "enc_046",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "The empty northern quiet reveals how thoroughly Melkor's blind malice poisoned even his proudest stone fortresses. Gathering your sealed bronze survey-charts tightly beneath your grey cloak, you turn west toward Angband resolved to rule the coming three-age interregnum by quiet measure rather than noise.",
                        "next": "enc_046",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Looking up at Valacirca's seven burning gems reflected unbroken in a still black crater-pool, you feel a cold aesthetic respect for Varda's austere geometry — and a fierce, quiet ambition to match her celestial brilliance with an ordered realm upon Middle-earth.",
                        "next": "enc_046",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelian_Order", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Rally the scattered surviving servants — wolf-spirits, terrified Orc-stragglers, and pale smith-thralls — under an iron truce of silence and march them west to Angband.",
                "reactions": [
                    {
                        "text": "One crisp silver horn-note blown across the dead frost brings hundreds of cowering northern creatures crawling out from broken basalt fissures. You forbid every howl, crush every petty brawl with icy discipline, and lead a ghost-quiet column westward straight into Angband's hidden vaults.",
                        "next": "enc_046",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.45, 0.12, ("Morgoth_Echo", 0.25, -0.30)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pGothmog_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Among the ash-streaked survivors creep gaunt, enormous lupine spirits whose fierce amber eyes answer your cold whistle instantly out of the frost-mist — the earliest dark seed of the dread werewolves who will one day hold Tol-in-Gaurhoth in absolute terror.",
                        "next": "enc_046",
                        "des": ("Craft_Sorcery", -0.45, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pGothmog_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Binding these broken northern remnants directly to your living voice rather than Melkor's distant ghost turns ruin into silent consolidation; by the time Angband's black western cliffs rise ahead through the sleet, every trembling survivor knows only one master rules here.",
                        "next": "enc_046",
                        "des": ("Autonomy_Fealty", 0.45, "p2Gothmog_Melkor_Sauron", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pMelkor_Fealty", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Pause beside a still black tarn reflecting Valacirca's seven stars, weighing whether three Ages without Melkor might finally let Mairon govern without ruin.",
                "reactions": [
                    {
                        "text": "With Melkor locked beyond the sea and the Valar retreating behind the Pelóri, an extraordinary possibility glimmers in the cold starlight: an Age of silent order shaped purely by Mairon's compass, unmarred by senseless cruelty. You turn west toward Angband carrying that austere dream.",
                        "next": "enc_046",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("pMelian_Fair", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Even as you imagine clean roads, disciplined workshops, and peaceful tribute across Middle-earth, a cold iron question cuts across the reflection: what will you do to those who decline your perfection? Leaving the tarn behind, you march west to take Angband's seat.",
                        "next": "enc_046",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.06),
                            ("pAule_Mercy", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "A stray north wind ripples the seven reflected stars into jagged white teeth, reminding you that peace lasts only as long as the iron roof sheltering it. Rising smoothly, you stride toward Angband to claim the northern regency.",
                        "next": "enc_046",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_046",
        "title": "Assuming the Regency of Angband",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Deep beneath the broken northern crags where the Valar passed blindly overhead, "
            "Angband's unmapped vaults wake once more to quiet, measured flame. Three full Ages "
            "of the Chaining of Melkor stretch ahead like an uncut sheet of black iron — a long "
            "starlit interregnum in which the Valar dwell content behind Valinor's walls, the "
            "Eldar march across Beleriand toward the western sea, and the entire hidden machinery "
            "of the North answers to one spirit alone. Below your basalt dais wait the muffled "
            "vents where Gothmog's Balrogs brood in banked embers, the silent smithies salvaged "
            "from Utumno's ruin, and the narrow eastern trails leading out toward the waking "
            "lands of Middle-earth. Standing tall beneath the cold vaults, you set your hand upon "
            "the regent's compass and decide what sovereign age begins tonight."
        ),
        "options": [
            {
                "text": "Ascend the cold basalt dais as undisputed Regent, drafting a three-age blueprint of silent mines, armories, and orderly dominion.",
                "reactions": [
                    {
                        "text": "No loud boasts, no wasted lava-plumes — only crisp iron schedules, deeper subterranean galleries, and patient stockpiles of star-metal and disciplined legions. As the long Chaining of Melkor begins, Angband hums like a precision clock beneath your sole sovereign seal.",
                        "next": "enc_047",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_04_angband_regency"],
                        "deactivate_spools": ["spool_03_cuivienen"],
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pGothmog_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Every gallery you map serves two quiet masters: readiness should Melkor ever return from Mandos, and unchallenged independence should he never break his chains. Entering the Regency of Angband, you hold every lever of the North cleanly inside your own hand.",
                        "next": "enc_047",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_04_angband_regency"],
                        "deactivate_spools": ["spool_03_cuivienen"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Even as your cold iron decrees organize the surviving thralls into silent subterranean work-gangs, you enforce strict Aulëan restraint against needless cruelty and wasteful bloodletting — proving clearly to yourself that Sauron's measured order far outstrips Melkor's squalid, screaming chaos.",
                        "next": "enc_047",
                        "des": ("Domination_Mercy", -0.35, "Craft_Sorcery", 0.45, 0.04),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_04_angband_regency"],
                        "deactivate_spools": ["spool_03_cuivienen"],
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Craft", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Summon Gothmog and the hidden Balrogs from the deep magma-roots, binding them to cold silence under your regency while the fortress rebuilds.",
                "reactions": [
                    {
                        "text": "Gothmog stalks upward through the sulfurous vents with hooded flame and burning suspicion, yet accepts your iron timetable without lifting his axe. For three long Ages of the Stars, Balrog fire and Sauron's geometry will wait coiled together beneath the frozen North.",
                        "next": "enc_047",
                        "des": ("Morgoth_Echo", 0.50, "p2Melkor_Gothmog_Sauron", 0.40, 0.12),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_04_angband_regency"],
                        "deactivate_spools": ["spool_03_cuivienen"],
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pGothmog_Terror", -0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "You assign the Balrogs to guard the deepest volcanic approaches while keeping every forge, cipher, and spy-road strictly under your own household — maintaining an armed peace in the dark that neither Gothmog nor Melkor's memory can easily undo.",
                        "next": "enc_047",
                        "des": ("pGothmog_Order", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_04_angband_regency"],
                        "deactivate_spools": ["spool_03_cuivienen"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Standing tall while surrounded by bowed spirits of ancient fire inside the unlit basalt vault seals your unmistakable ascent from northern lieutenant to Dark Regent — though the heavy soot of their fiery covenant cools your bright mantle by another indelible shade.",
                        "next": "enc_047",
                        "des": ("FairForm_Terror", -0.45, "pMelkor_Fealty", -0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "activate_spools": ["spool_04_angband_regency"],
                        "deactivate_spools": ["spool_03_cuivienen"],
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Rekindle the deepest concealed forges with salvaged Aulëan alloys and dark resonance-runes alike, experimenting quietly with vessels that anchor sovereign will.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.15, "Craft_Sorcery", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Deep below the frost where no smoke escapes to betray your chimneys, pale gold and black iron sing together upon your private anvil. Centuries before Eregion or Mount Doom, the Regent of Angband begins studying how one focused band of metal might outlast armies.",
                        "next": "enc_047",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.45, 0.12, ("Order_Chaos", 0.35, -0.30)),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_04_angband_regency"],
                        "deactivate_spools": ["spool_03_cuivienen"],
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Fusing crisp Aulëan precision with the dark resonance salvaged from Utumno's shattered vents yields cold silver wards that answer your slightest thought across whole mountain leagues — giving your quiet northern Regency unseen eyes and iron sinews throughout the dark.",
                        "next": "enc_047",
                        "des": ("Ring_Anchor", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_04_angband_regency"],
                        "deactivate_spools": ["spool_03_cuivienen"],
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("Domination_Mercy", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Every seamless alloyed band you temper down in subterranean solitude sharpens your icy certainty that Melkor's brute sprawl was primitive, wasteful craft. When the next long Age turns across Middle-earth, kings and fortresses alike will answer to a subtler smith.",
                        "next": "enc_047",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_04_angband_regency"],
                        "deactivate_spools": ["spool_03_cuivienen"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch fair-seeming emissaries southward along the starlit rivers to watch the Elves' Great Journey — governing through hidden insight as much as iron.",
                "reactions": [
                    {
                        "text": "While your deep smithies stay utterly silent, smooth-tongued scouts in grey traveler's cloaks drift south toward Beleriand and the eastern woods — tracking Thingol's wandering kin, Melian's rising girdle, and the waking Dwarves so every future move of Middle-earth unfolds under your eye.",
                        "next": "enc_047",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.50, 0.12),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_04_angband_regency"],
                        "deactivate_spools": ["spool_03_cuivienen"],
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.14),
                            ("pThingol_Guile", 0.10),
                            ("pMelian_Order", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Choosing measured patience and soft, luminous speech over roaring iron smoke leaves the waking southern realms blissfully convinced that the northern fortresses sleep forever dead. Your Regency of Angband opens not with a war-horn, but with a thousand quiet eyes beneath the stars.",
                        "next": "enc_047",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_04_angband_regency"],
                        "deactivate_spools": ["spool_03_cuivienen"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pManwe_Echo", -0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Hearing early reports of Elwë's enchantment beside Melian in Nan Elmoth stirs an intrigued, measuring smile beneath your hood — reminding you that two Maiar still walk Middle-earth, and the true contest of the Elder Days has only just begun.",
                        "next": "enc_047",
                        "des": ("pMelian_Fair", 0.45, "FairForm_Terror", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_04_angband_regency"],
                        "deactivate_spools": ["spool_03_cuivienen"],
                        "effects": [
                            ("pMelian_Fair", 0.10),
                            ("pMelian_Order", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_03_encounters(start_index: int = 30) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_03_cuivienen",
        specs=SPOOL_03_SPECS,
        start_creation_index=start_index,
        act_num=3,
    )

