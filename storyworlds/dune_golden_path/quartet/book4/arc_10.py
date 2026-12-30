"""Book IV (God Emperor of Dune) · Arc 10: Crucible of the Tyrant.

Three-millennia Voice reverberations, navigating Siona's exhilarating prescient
blind spot, ancestral communion with Paul, Chani, and Stilgar inside Other
Memory, and testing Fish Speaker discipline.

24 bespoke SweepWeave 0.1.9 encounters (b4_a10_e01 .. b4_a10_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b4_a10_e01",
        "title": "The Resonant Rotunda of Onn",
        "prose": (
            "\"Power that relies upon shouting has already begun to rot; true command enters the marrow like dry wind through cracked stone.\" "
            "—The Stolen Journals. "
            "Beneath the Citadel's ribbed granite rotunda, morning mist curls around twenty kneeling Fish Speaker choristers while your colossal Ixian cart hums into stillness. "
            "Majordomo Moneo stands at your left flank, reading the micro-ripples along your pearlescent hide, while Hwi Noree watches from an alcove where bronze acoustics magnify every breath you release."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Drop your timbre into a low ancestral rumble to test Moneo's composure before the choir.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo plants his heels against the vibrating marble, absorbing the sonic weight without flinching while the choristers align their breathing to your ancient cadence.",
                        "next": "b4_a10_e09",
                    },
                    {
                        "text": "A fine tremor seizes Moneo's jaw as the granite echoes off his ribs; he stiffens against the compulsion and clips his reply to a dry protocol report.",
                        "next": "b4_a10_e10",
                    },
                    {
                        "text": "Though Moneo bows in flawless obedience, his gaze darts twice toward Hwi's alcove, revealing he fears how your acoustic display scars the Ixian ambassador.",
                        "next": "b4_a10_e11",
                    },
                ],
            },
            {
                "text": "Speak in an unguarded mortal register and ask the choristers what they fear most.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The gentle human pitch unlocks stunned honesty in the young Fish Speakers, who confess their dread of stagnation while Moneo records each brave answer.",
                        "next": "b4_a10_e10",
                    },
                    {
                        "text": "Deprived of thunderous majesty, the veteran choir captain frowns in confusion, mistaking your softness for a subtle trap meant to expose heretical doubt.",
                        "next": "b4_a10_e11",
                    },
                    {
                        "text": "Your unadorned tone draws a quiet smile from Hwi Noree, unsettling Moneo far more than anger because he senses her growing leverage over your mercy.",
                        "next": "b4_a10_e09",
                    },
                ],
            },
            {
                "text": "Order Moneo to dismiss half the escort and audit which officers linger near the pillars.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo executes the staggered dismissal with surgical precision, isolating two ambitious captains whose slow departures betray secret correspondence with Festival City merchants.",
                        "next": "b4_a10_e11",
                    },
                    {
                        "text": "The sudden culling bristles the remaining Fish Speakers; their hands drift toward ceremonial blades as Moneo scrambles to restore calm across the echoing floor.",
                        "next": "b4_a10_e09",
                    },
                    {
                        "text": "Clearing the columns exposes an acoustic dead zone engineered by Ixian masons, hinting that someone built a listening pocket beneath your own floor.",
                        "next": "b4_a10_e10",
                    },
                ],
            },
            {
                "text": "[VOICE] Layer three millennia of harmonic overtones into a single quiet command that stills the rotunda.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every pulse inside the dome synchronizes to your sub-audible chord; Moneo weeps involuntary tears of awe while the choir grasps the terrible discipline behind your peace.",
                        "next": "b4_a10_e09",
                    },
                    {
                        "text": "The multi-century resonance rattles bone and mortar alike, driving two novices to their knees in breathless panic as Moneo begs you to ease the harmonic pressure.",
                        "next": "b4_a10_e11",
                    },
                    {
                        "text": "Even as thirty guards freeze mid-breath, Hwi Noree remains oddly untouched in her alcove, proving her Ixian conditioning was sculpted to withstand the Voice itself.",
                        "next": "b4_a10_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e02",
        "title": "The Exhilarating Blank in the Spice-Mist",
        "prose": (
            "Blue spice incense curls beneath the Observatory's smoked crystal roof as twilight settles over the wet orchards north of the Sareer. "
            "You cast your oracular gaze along familiar silver filaments—grain barges, Guild tariffs, Bene Gesserit couriers—until your awareness strikes a crisp, singing void beside the mulberry hedgerow. "
            "Siona Atreides stands down there among the damp stones, utterly erased from every future stream, while Moneo studies your sudden tremor of exhilaration."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Savor the blank space openly and let Siona approach the terrace without warning patrols.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona climbs the mossy stair expecting an ambush and finds only your unguarded stillness, sensing for one electrifying second that her invisibility delights rather than enrages you.",
                        "next": "b4_a10_e10",
                    },
                    {
                        "text": "Suspicion hardens Siona's jaw as she spots the unguarded path; she halts behind a stone balustrade, convinced your apparent blindness is merely another cruel theater.",
                        "next": "b4_a10_e11",
                    },
                    {
                        "text": "Moneo misreads your exultant stillness as looming Worm-fury, quietly signaling a hidden Fish Speaker squad to seal the orchard gate behind his own daughter.",
                        "next": "b4_a10_e12",
                    },
                ],
            },
            {
                "text": "Map the ripples Siona leaves in surrounding guards instead of trying to see her directly.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "By reading the tilted spears and shifted lantern arcs around her void, you reconstruct Siona's exact stride and verify that her genetic shield holds true.",
                        "next": "b4_a10_e11",
                    },
                    {
                        "text": "Siona notices your hooded head tracking the guards around her and deliberately doubles back through the wet orchard, denying you even indirect geometric certainty.",
                        "next": "b4_a10_e12",
                    },
                    {
                        "text": "The surrounding ripples reveal a second, fainter gap three terraces west, warning you that Siona's rebels already carry an Ixian prototype beneath their cloaks.",
                        "next": "b4_a10_e10",
                    },
                ],
            },
            {
                "text": "Question Moneo sharply about how his daughter learned the orchard blind angles.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo swallows his paternal dread and recites the drainage tunnels from his own youth, acknowledging that rebellious blood runs straight down the Atreides spine.",
                        "next": "b4_a10_e12",
                    },
                    {
                        "text": "Siona overhears her father's strained voice from the lower coping and spits a defiant curse into the mist, refusing to let him absorb blame for her choices.",
                        "next": "b4_a10_e10",
                    },
                    {
                        "text": "Pressing Moneo exposes an old margin note in his personal map book, showing he quietly left one rusted orchard grate unlatched weeks ago.",
                        "next": "b4_a10_e11",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Plunge into the spice-trance edge surrounding Siona's void to measure how far her shield spreads.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Time parts cleanly around Siona's dark silhouette like river water parting around black basalt, confirming that humanity can at last escape every hunter-seeker oracle.",
                        "next": "b4_a10_e10",
                    },
                    {
                        "text": "Pressing against the blind spot snaps your spice-trance backward in a violent rush of vertigo, forcing your webbed hands to grip the cart rails until brass groans.",
                        "next": "b4_a10_e12",
                    },
                    {
                        "text": "Where Siona's dark shadow touches Moneo's future thread, his lifeline blurs unexpectedly early, hinting that her invisibility already bends the hour of your final road.",
                        "next": "b4_a10_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e03",
        "title": "Chani's Hands in the Cinnamon Dark",
        "prose": (
            "\"Never mistake the dryness of the desert for cruelty; we saved our tears only so they might weigh something when poured.\" "
            "—Oral History of Sietch Tabr. "
            "Inside the Crypt of the Cart, cinnamon-heavy melange smoke dims the glowglobes until the granite walls vanish into ancestral dusk. "
            "You part the inner veil and invite Chani's fierce, tender presence forward inside Other Memory, while Duncan Idaho stands motionless near the doorway watching tears of pure spice essence bead along your cowl."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Let Chani's desert clarity judge whether your damp green empire still honors water-discipline.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's memory steadies your inner council with crisp sietch pragmatism, reminding you that discipline lives in human choices rather than in dry sand alone.",
                        "next": "b4_a10_e11",
                    },
                    {
                        "text": "Her remembered voice slices sharply through your imperial excuses, grieving the vanished ergs and warning that soft rain has bred softer souls outside the Sareer.",
                        "next": "b4_a10_e12",
                    },
                    {
                        "text": "Hearing Chani's archaic Fremen cadence slip involuntarily from your lips shakes Duncan to his marrow, awakening an older ghola grief you never scheduled to surface.",
                        "next": "b4_a10_e13",
                    },
                ],
            },
            {
                "text": "Hold Chani at careful boundary distance so grief cannot blur your sovereign will.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your inner boundary holds like tempered plasteel; Chani nods in proud recognition of a son who honors the dead without surrendering his throne to ghosts.",
                        "next": "b4_a10_e12",
                    },
                    {
                        "text": "Chani recoils from the cold clinical distance behind your eyes, leaving an ache in your chest that even four tons of sandtrout hide cannot numb.",
                        "next": "b4_a10_e13",
                    },
                    {
                        "text": "Maintaining rigid silence inside the crypt convinces Duncan that you are mocking his vanished age, deepening the cold resolve already hardening behind his dark eyes.",
                        "next": "b4_a10_e11",
                    },
                ],
            },
            {
                "text": "Invite Duncan closer to hear Chani's remembered song of Sietch Tabr's night wind.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan lowers his chin as the forgotten desert lullaby fills the vault, momentarily bridging thirty-five centuries between the swordmaster and the monstrous boy before him.",
                        "next": "b4_a10_e13",
                    },
                    {
                        "text": "Duncan snaps his fingers to his belt and accuses you of puppeteering a dead woman's love to manipulate a lonely ghola into fresh servility.",
                        "next": "b4_a10_e11",
                    },
                    {
                        "text": "While Duncan listens transfixed to the sietch verse, he quietly memorizes the hidden counterweight latches anchoring your armored cart to the crypt's lift rails.",
                        "next": "b4_a10_e12",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Open Harum's inner hearth and walk beside Chani through Tabr's twilight without surrendering selfhood.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's warm palm presses against your remembered brow inside the inner hall, cleansing three centuries of imperial fatigue while leaving your sovereign mind crystal clear.",
                        "next": "b4_a10_e11",
                    },
                    {
                        "text": "Unsealing that deep alcove lets a chorus of lesser Fremen ghosts surge against Harum's gate, forcing a bruising mental battle before order returns to your thoughts.",
                        "next": "b4_a10_e13",
                    },
                    {
                        "text": "Deep beneath Chani's tenderness, you catch Paul's unspoken shadow waiting behind her shoulder, warning that your father has not finished judging your Golden Path.",
                        "next": "b4_a10_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e04",
        "title": "The Fish Speaker Spear-Line at Dawn",
        "prose": (
            "Silver drizzle slicks the black basalt parade deck beneath the Citadel as two hundred Fish Speakers lock into an interlocking crescent around your hovering cart. "
            "Their blue-and-gold cloaks snap in the wet river breeze while Duncan Idaho stands beside the rampart wall, jaw tight at the sight of an all-female army bred to replace the old male legions. "
            "Moneo signals for inspection, waiting to see whether you praise their zeal or shatter their complacency."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Command the vanguard to execute a sudden broken-ground drill without ceremonial chants.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stripped of liturgy, the Fish Speakers pivot across slick stone with silent lethal grace, earning a grudging half-nod from Duncan's trained swordmaster eye.",
                        "next": "b4_a10_e12",
                    },
                    {
                        "text": "Several pious squad leaders stumble without their customary Siaynoq cadence, provoking Duncan's dry bark of laughter over how easily ritual masquerades as readiness.",
                        "next": "b4_a10_e13",
                    },
                    {
                        "text": "As the line reforms, Moneo notices three junior officers exchanging hand-signs copied from Siona's rebel couriers rather than standard Fish Speaker field code.",
                        "next": "b4_a10_e14",
                    },
                ],
            },
            {
                "text": "Invite Duncan onto the wet basalt to spar barehanded against the cohort's senior champion.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan yields only after a breathless lightning exchange, forcing the Fish Speakers to respect antique Atreides craft while reminding Duncan why your guard cannot be dismissed.",
                        "next": "b4_a10_e13",
                    },
                    {
                        "text": "Duncan's fury erupts into brutal efficiency; he pins the champion to the wet flagstones and glares up at your cowl, accusing you of turning soldiers into worshipers.",
                        "next": "b4_a10_e14",
                    },
                    {
                        "text": "Mid-grapple, the Fish Speaker champion whispers a clipped phrase into Duncan's ear that freezes his expression, proving quiet dissent already circulates inside your own guard.",
                        "next": "b4_a10_e12",
                    },
                ],
            },
            {
                "text": "Lecture the ranks on how predatory armies decay whenever soldiers fall in love with their own banners.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The parade deck falls dead silent as your severe catechism strips away vanity; Moneo watches hardened veterans lower their standards in sober, unsentimental duty.",
                        "next": "b4_a10_e14",
                    },
                    {
                        "text": "Duncan interrupts from the rampart, snapping that a Tyrant who preaches against banners while demanding worship at Siaynoq speaks with a forked tongue.",
                        "next": "b4_a10_e12",
                    },
                    {
                        "text": "Your warning against fanaticism thrills the most zealous Fish Speakers instead of humbling them, since they interpret your harshness as proof of divine inscrutability.",
                        "next": "b4_a10_e13",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Whip your armored cart sideways and arrest a flying practice spear inches from Moneo's chest.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your webbed fingers snap shut around the varnished shaft faster than rain falls; Duncan exhales in chilled admiration while the cohort drops instantly to battle readiness.",
                        "next": "b4_a10_e12",
                    },
                    {
                        "text": "The violent burst of prana-bindu speed cracks the wet flagstones beneath your cart treads, terrifying the younger recruits and hardening Duncan's dread of your inhuman power.",
                        "next": "b4_a10_e14",
                    },
                    {
                        "text": "Examining the captured spear tip reveals microscopic Tleilaxu contact resin—someone inside the armory tried to turn a morning drill into Moneo's quiet murder.",
                        "next": "b4_a10_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e05",
        "title": "Moneo's Ledger of Silent Plots",
        "prose": (
            "Amber oil lamps cast warm polygons across the archive table where Moneo has spread three encrypted dossiers: Ixian shipping manifests, Tleilaxu Face Dancer sightings along the Idaho canal, and Siona's latest rebel broadsheets. "
            "Water ticks steadily inside the copper dehumidifiers keeping the ridulian crystals dry. "
            "Moneo's slender fingers hover over the seals, awaiting your Mentat dissection of which thread carries genuine danger and which serves the Golden Path."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Trace the spice-bribe flow between Guild factors and Ixian technicians before touching Siona's file.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cross-checking tonnage losses exposes an illicit Guild-Ixian barter in shielding alloys; Moneo seals the audit order with quiet pride in your cold clarity.",
                        "next": "b4_a10_e13",
                    },
                    {
                        "text": "Moneo objects that sparing Siona's dossier while punishing off-world smugglers encourages domestic boldness, warning that Festival City rumors already mock Citadel restraint.",
                        "next": "b4_a10_e14",
                    },
                    {
                        "text": "The customs tallies match an unlisted melange reserve earmarked for Ixian navigation labs—proof the Guild has quietly begun building machines to escape your spice leash.",
                        "next": "b4_a10_e15",
                    },
                ],
            },
            {
                "text": "Leave the Tleilaxu Face Dancer trail untouched so their infiltrators reveal their hidden handler.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo grasps the long bait immediately, instructing Fish Speaker observers to shadow the mimics without tipping the snare until their Bene Tleilax master surfaces.",
                        "next": "b4_a10_e14",
                    },
                    {
                        "text": "Moneo's shoulders knot with fatigue; he argues that letting Face Dancers loose near Onn endangers Hwi Noree and every clerk who tends your kitchens.",
                        "next": "b4_a10_e15",
                    },
                    {
                        "text": "Leaving the trail open accidentally intercepts a courier carrying Bene Gesserit seal wax, showing Wallach IX has been trading secrets with Tleilaxu brokers.",
                        "next": "b4_a10_e13",
                    },
                ],
            },
            {
                "text": "Burn Siona's rebel broadsheets over the lamp flame and praise their sharpness to Moneo.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Relief washes briefly across Moneo's lined face as ash curls upward; he understands that a predator shapes its heir by sharpening her teeth, not breaking them.",
                        "next": "b4_a10_e15",
                    },
                    {
                        "text": "Moneo stiffens at the smell of burning parchment, reminding you tightly that rebellion taught lightly today becomes regicide tomorrow along an unguarded road.",
                        "next": "b4_a10_e13",
                    },
                    {
                        "text": "As the flame chars the bottom margin, invisible acid ink blooms briefly into a Guild cipher—someone outside Rakis has been financing Siona's printshop.",
                        "next": "b4_a10_e14",
                    },
                ],
            },
            {
                "text": "[MENTAT] Correlate all three dossiers simultaneously to isolate the silent fourth faction steering the timing.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A clean convergence snaps into focus: Ix supplies the blind rooms, the Guild shifts the schedule, and your own Fish Speaker clerks quietly leak the route.",
                        "next": "b4_a10_e13",
                    },
                    {
                        "text": "The recursive probability web branches into an irreducible blank wherever Siona touches the timeline, leaving Moneo shaken by the first computation even you cannot close.",
                        "next": "b4_a10_e15",
                    },
                    {
                        "text": "Buried in the shipping timestamps sits a tiny Ixian discrepancy pointing straight toward Hwi Noree's arrival window, confirming her creation was timed to your mortal ache.",
                        "next": "b4_a10_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e06",
        "title": "Salt-Rime on the Perimeter Wall",
        "prose": (
            "Where the southern irrigation aqueduct skirts the granite dike of the walled Sareer, pale salt-rime crusts the mortar while green moss creeps from the damp canal below. "
            "Siona Atreides walks ten paces ahead of your armored cart under guard, glaring at the orbital weather-mirror glinting overhead like a silver coin. "
            "Inside your awareness, old Naib Stilgar's desert instincts stir against the cloying humidity clinging to every exposed ridge of your pre-worm skin."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Order the aqueduct sluice throttled so Siona sees how fragile Rakis's green skin remains.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Water drops with a hollow sigh in the limestone trough; Siona watches dust reclaim the wet coping in seconds and feels the old desert waiting beneath her boots.",
                        "next": "b4_a10_e14",
                    },
                    {
                        "text": "Siona kicks dry grit over the sluice wheel and snarls that hoarding water behind orbital mirrors is not desert honor but a jailer's trick.",
                        "next": "b4_a10_e15",
                    },
                    {
                        "text": "Lowering the canal exposes a smuggler's ceramic breather-pipe mortared into the dike wall—proof that rebels have been caching stolen water inside the forbidden Sareer.",
                        "next": "b4_a10_e16",
                    },
                ],
            },
            {
                "text": "Ask Siona to smell the wind crossing the Sareer and name what still survives out there.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Despite her anger, Siona narrows her eyes against the hot alkali gust and names creosote, silica, and ghost-cinnamon—answering like a true daughter of Sietch Tabr.",
                        "next": "b4_a10_e15",
                    },
                    {
                        "text": "Siona refuses to indulge your nostalgia, turning her back to the dry erg and declaring that your museum desert holds nothing left alive except your own loneliness.",
                        "next": "b4_a10_e16",
                    },
                    {
                        "text": "As Siona turns her face toward the dunes, Stilgar's memory flares inside your mind, noticing she instinctively shields her nostrils against dust with a forgotten Fedaykin gesture.",
                        "next": "b4_a10_e14",
                    },
                ],
            },
            {
                "text": "Let the damp canal spray brush your outer flanks to endure the sandtrout sting openly.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Thin wisps of pale vapor hiss along your lower segments without breaking your poise; Siona stares in stunned silence at the unmistakable vulnerability you just revealed.",
                        "next": "b4_a10_e16",
                    },
                    {
                        "text": "The blistering moisture triggers an involuntary lash of your tail across the stone parapet, sending Siona diving sideways with fresh fury blazing in her eyes.",
                        "next": "b4_a10_e14",
                    },
                    {
                        "text": "Watching the blue smoke curl from a single splash of canal water plants a lethal tactical insight behind Siona's dark gaze—one she will carry toward the river.",
                        "next": "b4_a10_e15",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the dry thermal currents off the Sareer and summon a whispering dust-devil along the dike.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Guided by your cart's heat wake and ancient erg lore, the sand-spiral dances past Siona's knees without stinging her eyes, awakening reluctant awe for Shai-Hulud's heir.",
                        "next": "b4_a10_e14",
                    },
                    {
                        "text": "The abrasive whirl blinds two Fish Speaker guards and lashes Siona's cheek; she wipes blood away and vows never to mistake desert tricks for rightful rule.",
                        "next": "b4_a10_e16",
                    },
                    {
                        "text": "The scouring gust uncovers fresh boot prints pressed beside a buried thumper bracket—someone outside your court has been testing whether any wild sandworm still slumbers below.",
                        "next": "b4_a10_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e07",
        "title": "Hwi Noree and the Unarmored Pitch",
        "prose": (
            "Afternoon light filters through frosted plaz over the Citadel conservatory, warming damp moss and dwarf Caladan ferns that perfume the air with rain. "
            "Hwi Noree sits upon a low limestone bench with her hands folded calmly in her lap, offering no flattery and no fear. "
            "Moneo hovers just inside the archway, tense as a drawn bowstring, while you feel thirty-five centuries of imperial Voice hesitate before a kindness engineered to pierce your armor."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Strip every Bene Gesserit cadence from your voice and tell Hwi what the sandtrout cost you.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi leans forward with tears shimmering quietly in her dark eyes, answering the human boy trapped inside the colossal shell without once flinching from your monstrous form.",
                        "next": "b4_a10_e15",
                    },
                    {
                        "text": "Your confession wounds Hwi more deeply than anger ever could; she covers her mouth in helpless sorrow, making the burden of your survival feel momentarily unbearable.",
                        "next": "b4_a10_e16",
                    },
                    {
                        "text": "Listening from the archway, Moneo turns pale at hearing his God Emperor speak like a lonely mortal, quietly resolving to fortify the Ixian embassy's surveillance.",
                        "next": "b4_a10_e09",
                    },
                ],
            },
            {
                "text": "Name the Ixian no-room where Hwi was bred and ask whether compassion can ever be an innocent weapon.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi accepts your blunt indictment with startling grace, admitting her uncle Malky shaped her soul as a snare yet insisting her pity for you remains genuinely her own.",
                        "next": "b4_a10_e16",
                    },
                    {
                        "text": "A sharp flash of hurt crosses Hwi's gentle brow; she rises from the bench and asks whether three thousand years of vigilance have left you unable to receive truth.",
                        "next": "b4_a10_e09",
                    },
                    {
                        "text": "Naming the no-room causes Hwi's wrist pulse to flicker once—not with guilt toward you, but with sudden memory of a quiet conversation shared with Duncan Idaho.",
                        "next": "b4_a10_e15",
                    },
                ],
            },
            {
                "text": "Signal Moneo to step forward and conduct dry ambassadorial protocol over Ixian tribute.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo steps smoothly between you and the ambassador, restoring cold statecraft over the ferns while Hwi matches his courtesy with diplomatic precision.",
                        "next": "b4_a10_e09",
                    },
                    {
                        "text": "Hwi's shoulders sink beneath the bureaucratic wall you raise; she answers Moneo's figures softly while her steady gaze quietly mourns the retreat of your human heart.",
                        "next": "b4_a10_e15",
                    },
                    {
                        "text": "Retreating into protocol makes Moneo overly confident, blinding him as Hwi slips a tiny unsealed blossom onto the rim of your cart without his notice.",
                        "next": "b4_a10_e16",
                    },
                ],
            },
            {
                "text": "[VOICE] Sound a tender, precision-tuned chord designed to test whether Ixian conditioning shields Hwi's soul.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Hwi shivers delicately under the ancient resonance yet holds her seat unbowed, replying that even the Voice of ages cannot make her lie about loving your tragic courage.",
                        "next": "b4_a10_e15",
                    },
                    {
                        "text": "The compulsion strikes Hwi like an unkind blow; she clasps her chest and whispers that using the Voice on one who already yields willingly demeans you both.",
                        "next": "b4_a10_e09",
                    },
                    {
                        "text": "Your acoustic probe detects no hypnotic trigger inside Hwi at all—the Ixians forged a far deadlier trap by leaving her tenderness completely real.",
                        "next": "b4_a10_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e08",
        "title": "The Ghola's Reflex Before the Worm",
        "prose": (
            "Sweat and ozone hang inside the sunken sparring nave beneath the Citadel where antique Atreides training blades glint beside Fish Speaker stun-staffs. "
            "Duncan Idaho circles a bronze floor ring with the effortless balance of old Caladan, his eyes dark with resentment over how many copies of his own flesh have died serving your throne. "
            "Siona watches from the upper gallery rail, measuring every breath Duncan takes against the silent coil of your four-ton shadow."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Toss a dull practice blade across the bronze ring and demand Duncan show his sharpest Atreides cut.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan catches the hilt cleanly and flows through a blistering Ginaz sequence, his anger momentarily transmuted into crisp martial clarity as Siona watches intently from above.",
                        "next": "b4_a10_e16",
                    },
                    {
                        "text": "Duncan lets the steel clatter untouched across the bronze floor, folding his arms as he refuses to perform circus swordplay for an immortal Tyrant.",
                        "next": "b4_a10_e09",
                    },
                    {
                        "text": "When Duncan strikes the iron post instead of air, Siona notes the exact recovery pause in his shoulder—memorizing how fast a ghola can clear a cliff ledge.",
                        "next": "b4_a10_e10",
                    },
                ],
            },
            {
                "text": "Remind Duncan of the ancient Caladan sea-cliffs you both remember through blood and cell.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Memory of salt spray and kelp softens Duncan's taut stance; he exhales slowly and acknowledges that some ember of Duke Leto's house still breathes inside your vault.",
                        "next": "b4_a10_e09",
                    },
                    {
                        "text": "Invoking Duke Leto's honor ignites Duncan's hottest fury; he steps within arm's reach of your cart and swears the first Duke would have driven a crysknife through this tyranny.",
                        "next": "b4_a10_e10",
                    },
                    {
                        "text": "Up in the shadows of the gallery, Siona listens to Duncan's grief and realizes the ghola's loyalty to dead Atreides can be aimed straight at the living Worm.",
                        "next": "b4_a10_e16",
                    },
                ],
            },
            {
                "text": "Question Duncan coldly on how many gholas before him chose treason over obedience.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan meets your clinical ledger without blinking, recognizing that you keep him alive precisely to anchor your court to an older human moral gauge.",
                        "next": "b4_a10_e10",
                    },
                    {
                        "text": "Your casual tally of his dead predecessors drives the blood from Duncan's face; he turns sharply toward the stair, swearing he will not become another disposable hound.",
                        "next": "b4_a10_e16",
                    },
                    {
                        "text": "The cruel tally cements an unspoken alliance across the room: Duncan glances once toward Siona's balcony, and she answers with the faintest tilt of her chin.",
                        "next": "b4_a10_e09",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Shift your colossal mass in a blinding prana-bindu feint that anticipates Duncan's lunge before his muscles fire.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your impossible burst of speed checks Duncan mid-step with a whisper of displaced air, teaching him that sheer bladework alone can never topple the Golden Path.",
                        "next": "b4_a10_e16",
                    },
                    {
                        "text": "Duncan pivots instinctively on his heel and draws real steel before catching himself, chest heaving as the sheer alien swiftness of your frame revolts his soldier's instincts.",
                        "next": "b4_a10_e10",
                    },
                    {
                        "text": "From the gallery rail, Siona watches how your cart suspensors lag a quarter-second behind your biological strike—filing away a crucial mechanical flaw for darker nights.",
                        "next": "b4_a10_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e09",
        "title": "Paul Muad'Dib's Refusal in the Inner Hall",
        "prose": (
            "\"My father looked upon the Golden Path and turned back toward human love; I walked into the fire so humanity might survive his mercy.\" "
            "—The Stolen Journals. "
            "Night seals the Citadel dome while heavy melange vapors unlock the deepest amphitheater of Other Memory. "
            "There stands Paul Muad'Dib, eyes burning blue-within-blue beside Lady Jessica's stern remembered silhouette, indicting your three-thousand-year cage while Hwi Noree keeps silent vigil beside your sleeping cart."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Answer Paul's condemnation directly, showing him the hunter-seeker extinction his refusal left behind.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paul's remembered jaw tightens as the dead cosmos unfolds between you; Lady Jessica bows her head in silent acknowledgment that someone had to bear the monster's crown.",
                        "next": "b4_a10_e17",
                    },
                    {
                        "text": "Paul rejects your deterministic arithmetic with scorching bitterness, arguing that a savior who turns himself into a cage breeds only subtler slaves.",
                        "next": "b4_a10_e18",
                    },
                    {
                        "text": "Outside the trance, Hwi Noree hears your murmured debate with dead parents and softly covers your cold webbed hand with her own silk sleeve.",
                        "next": "b4_a10_e19",
                    },
                ],
            },
            {
                "text": "Ask Lady Jessica's memory whether Bene Gesserit discipline ever imagined so lonely an end.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica replies with crisp Sisterhood steel, praising your control over the inner multitude while quietly reminding you that even a Kwisatz Haderach requires a successor.",
                        "next": "b4_a10_e18",
                    },
                    {
                        "text": "Jessica's memory recoils from your ribbed grey form, whispering that the Sisterhood sought a bridge for humankind rather than an immortal predator ruling over damp ruins.",
                        "next": "b4_a10_e19",
                    },
                    {
                        "text": "Consulting Jessica inside Other Memory briefly lets Sisterhood speech habits color your waking cadence, alerting Hwi to the ancient matriarchs still arguing inside your skull.",
                        "next": "b4_a10_e17",
                    },
                ],
            },
            {
                "text": "Acknowledge Paul's grief and confess that Hwi's gentleness tempts you toward mortal surrender.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paul's fierce expression softens into fatherly tenderness; he reaches across thirty-five centuries to remind you that longing for love proves your human core survives.",
                        "next": "b4_a10_e19",
                    },
                    {
                        "text": "Jessica cuts cleanly across your yearning, warning that a Tyrant who indulges mortal tenderness before Siona's lesson finishes risks unraveling every sacrifice made since Sietch Tabr.",
                        "next": "b4_a10_e17",
                    },
                    {
                        "text": "Your whispered confession leaks into the waking chamber; Hwi realizes the Ixians underestimated your awareness yet overestimated your immunity to simple human warmth.",
                        "next": "b4_a10_e18",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Convene Paul, Jessica, and Harum in strict harmony to seal the inner treaty before dawn.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The ancient Pharaoh Harum anchors the council while Paul and Jessica set aside old wounds, forging a unified clarity that steadies your nerves for the final road.",
                        "next": "b4_a10_e17",
                    },
                    {
                        "text": "Forcing such fierce ancestors into one circle sparks a tempest of rival memories; your cowl shudders violently until Hwi's steady voice calls you back to the present room.",
                        "next": "b4_a10_e19",
                    },
                    {
                        "text": "In the quiet after the council disperses, Paul leaves behind one sharp tactical warning: the hand that destroys you will belong to someone who loves your lesson most.",
                        "next": "b4_a10_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e10",
        "title": "Stilgar's Crysknife in the Rain",
        "prose": (
            "Warm autumn rain drums steadily against the bronze casements of the lower gallery, sending sweet cedar mist across flagstones that once knew only razor sand. "
            "Inside your Other Memory, Naib Stilgar steps forward with his unfixed crysknife gleaming milk-white, staring in disgust at a festival delegation of Museum Fremen parading below in loose ornamental stillsuits. "
            "Moneo pours filtered cistern water into a blue glaze basin, watching your darkened eyes."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Defend the Museum Fremen to Stilgar as living amber preserving the memory of harsher worlds.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar grunts reluctantly, conceding that even pale echoes keep desert names alive until the sand returns to reclaim Rakis after your death.",
                        "next": "b4_a10_e18",
                    },
                    {
                        "text": "Stilgar spits in dry contempt inside your memory, declaring that actors who waste water in leaky suits dishonor every Fedaykin who died for Muad'Dib.",
                        "next": "b4_a10_e19",
                    },
                    {
                        "text": "Moneo overhears you defending the folk pageant and quietly expands their festival stipend, unaware that Siona's couriers use those exact processions to smuggle lasguns.",
                        "next": "b4_a10_e20",
                    },
                ],
            },
            {
                "text": "Channel Stilgar's stern Naib rebuke and strip the Museum elders of ceremonial crysknives.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's pride swells in fierce approval as Moneo enforces the decree; the chastened elders return to strict dry-camp customs rather than court pageantry.",
                        "next": "b4_a10_e19",
                    },
                    {
                        "text": "Humiliated in the courtyard rain, the Museum elders murmur bitter oaths against your fickleness, warning Moneo that even tame tribes remember how to hide knives.",
                        "next": "b4_a10_e20",
                    },
                    {
                        "text": "Confiscating their blades turns up one genuine, milk-white sandworm tooth among painted resin fakes—proof an illicit cache from Tabr's old sietch still survives.",
                        "next": "b4_a10_e18",
                    },
                ],
            },
            {
                "text": "Tell Moneo how Stilgar once chose his oath to the desert over every imperial comfort.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo sets the water pitcher down gently, absorbing the old Naib's quiet dignity and recognizing how fiercely you still prize honest service over trembling flattery.",
                        "next": "b4_a10_e20",
                    },
                    {
                        "text": "Stilgar mutters inside your skull that Moneo has become too much the imperial servant, lacking the feral freedom that once let a Naib challenge his own Duke.",
                        "next": "b4_a10_e18",
                    },
                    {
                        "text": "Listening to your quiet praise of Stilgar's honest disobedience plants a sudden luminous insight in Moneo's mind about why you still tolerate Siona's fierce defiance.",
                        "next": "b4_a10_e19",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Align your breathing with Stilgar's ancient sand-walk rhythm until rain feels distant as myth.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The arrhythmic desert cadence settles every restless sandtrout beneath your skin; Stilgar salutes you in ancient Fremen brotherhood while Moneo marvels at your sudden stillness.",
                        "next": "b4_a10_e18",
                    },
                    {
                        "text": "Steeping so deeply in dry-erg discipline sharpens your visceral revulsion at the rain outside, triggering a dangerous surge of Worm-anger that sends Moneo backing toward the pillar.",
                        "next": "b4_a10_e20",
                    },
                    {
                        "text": "Through Stilgar's sharpened desert ear, you detect an unnatural metallic rhythm beneath the rain gutters—a hidden Ixian acoustic recorder taped beneath the bronze sill.",
                        "next": "b4_a10_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e11",
        "title": "Shadow Without Horizon: Tracking Siona",
        "prose": (
            "Lantern smoke drifts over the stepped spice-markets of Festival City as dusk stains the river bridges copper. "
            "From your high balcony pavilion, you watch Fish Speaker patrols weave among pilgrims and grain carts while Siona Atreides slips through the crowd below like a cut thread in woven gold. "
            "Every future around her gleams with crystalline clarity, yet where Siona stands there blooms only a thrilling, impenetrable night while Duncan watches your profile from the shadowed arch."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Refuse to send scouts after Siona and celebrate the first human step you cannot foresee.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A genuine laugh rumbles from your cowl as Siona vanishes around a linen awning; Duncan stares in bewildered recognition that you actually prize your enemy's freedom.",
                        "next": "b4_a10_e19",
                    },
                    {
                        "text": "Duncan accuses you of grotesque self-indulgence, insisting that a god playing hide-and-seek with desperate rebels still holds every lethal card over their throats.",
                        "next": "b4_a10_e20",
                    },
                    {
                        "text": "Leaving the bazaar unsearched allows Siona to pass a sealed wax tube into a waiting Fish Speaker's sleeve—recruiting inside your own sacred sisterhood.",
                        "next": "b4_a10_e21",
                    },
                ],
            },
            {
                "text": "Ask Duncan where he would hide an ambush if he walked in Siona's boots tonight.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Old Ginaz tactical instinct overrides Duncan's bitter resentment; he points toward the high aqueduct arches and maps three hidden escape alleys with crisp precision.",
                        "next": "b4_a10_e20",
                    },
                    {
                        "text": "Duncan clamps his teeth shut and turns away from the balustrade, refusing to lend a swordmaster's craft to help an immortal Tyrant hunt his own kin.",
                        "next": "b4_a10_e21",
                    },
                    {
                        "text": "By asking Duncan to trace Siona's blind alleys, you inadvertently reveal how severely her invisibility restricts your sight—a secret he locks fiercely behind his eyes.",
                        "next": "b4_a10_e19",
                    },
                ],
            },
            {
                "text": "Tighten the lantern patrols along the bridgeheads so Siona must improvise under real pressure.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona vaults a spice dray and vanishes across the wet tiles faster than the cordon closes, proving her reflexes match the invisibility bred into her blood.",
                        "next": "b4_a10_e21",
                    },
                    {
                        "text": "The sudden sweep panics harmless Festival City merchants and sparks a bitter brawl at the tollgate, convincing Duncan that your peace relies entirely on terror.",
                        "next": "b4_a10_e19",
                    },
                    {
                        "text": "Forced off her planned stone bridge, Siona ducks straight into an unguarded Ixian instrument workshop, accelerating a dangerous covert alliance you expected weeks later.",
                        "next": "b4_a10_e20",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the luminous boundary of Siona's blind spot across a hundred futures to gauge the coming Scattering.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Around Siona's black void, billions of future stars flare unmapped beyond the old Imperium; your heart swells with fierce gratitude that humanity will outlive every oracle.",
                        "next": "b4_a10_e19",
                    },
                    {
                        "text": "Staring straight into the expanding dark shears your spice-trance apart in blinding white glare, leaving you momentarily breathless against the cold balcony stone.",
                        "next": "b4_a10_e21",
                    },
                    {
                        "text": "Just before the vision closes, you glimpse Duncan's silhouette stepping cleanly inside Siona's shadow—showing that whoever binds his fate to hers vanishes from your eyes too.",
                        "next": "b4_a10_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e12",
        "title": "The Choir of Ten Thousand Mothers",
        "prose": (
            "Tall obsidian tapers burn along the Audience Hall as a Bene Gesserit envoy kneels beside twelve Fish Speaker brigade commanders awaiting melange allocations. "
            "Inside your awareness, Lady Jessica's pristine training meshes with ten thousand pre-Guild vocal harmonics, giving every syllable the weight of tectonic stone. "
            "Moneo keeps one hand near the ivory chime while the Sisterhood emissary listens with predatory intensity, hunting for any crack in your ancient vocal mastery."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Answer the Bene Gesserit envoy in archaic Mother Superior syntax to assert total lineage dominance.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Sisterhood envoy blanches at hearing forgotten Wallach IX liturgies spoken flawlessly from your cowl, while Jessica's memory nods in quiet, wry satisfaction.",
                        "next": "b4_a10_e20",
                    },
                    {
                        "text": "The envoy stiffens against your ancestral flaunting and counters with crisp Truthsayer poise, reminding the hall that bloodlines endure longer than single tyrants.",
                        "next": "b4_a10_e21",
                    },
                    {
                        "text": "Hearing Sisterhood secrets echoed across the hall fascinates two Fish Speaker brigadiers, who privately compare notes afterward on why your priests mimic witches.",
                        "next": "b4_a10_e22",
                    },
                ],
            },
            {
                "text": "Withhold half the Sisterhood's spice ration until they reveal their secret breeding ledgers.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo seals the reduced melange ration voucher smoothly; faced with slow geriatric withdrawal across Wallach IX, the envoy yields encrypted bloodline scrolls before sunset.",
                        "next": "b4_a10_e21",
                    },
                    {
                        "text": "Jessica's memory warns sharply that cornering desperate Sisters breeds silent venom; the envoy rises with icy courtesy and promises Wallach IX will remember this squeeze.",
                        "next": "b4_a10_e22",
                    },
                    {
                        "text": "The ration squeeze drives the envoy straight into secret talks with Guild navigators before leaving Onn, uniting two rivals you preferred to keep jealous.",
                        "next": "b4_a10_e20",
                    },
                ],
            },
            {
                "text": "Grant the melange generously while challenging the Sisters to learn humility from the Fish Speakers.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Disarmed by unexpected imperial generosity, the Bene Gesserit envoy bows genuinely and exchanges quiet tactical notes with the senior Fish Speaker commanders before departing.",
                        "next": "b4_a10_e22",
                    },
                    {
                        "text": "Moneo frowns subtly at your open hand while the Sisterhood envoy smiles with cool condescension, convinced your age has finally softened your iron grip.",
                        "next": "b4_a10_e20",
                    },
                    {
                        "text": "Beneath her grateful bow, the envoy slips a microscopic Truthsayer dust sample off the carpet—confirming your sandtrout chemistry is changing faster than Wallach IX guessed.",
                        "next": "b4_a10_e21",
                    },
                ],
            },
            {
                "text": "[VOICE] Weave Lady Jessica's pristine pitch into a dual-octave command that binds envoy and commanders alike.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Even the trained Reverend Mother drops a full inch on her knees before catching herself, acknowledging a vocal mastery three millennia beyond Wallach IX's finest schools.",
                        "next": "b4_a10_e20",
                    },
                    {
                        "text": "The twin-octave compulsion rings harshly through Moneo's temples, prompting Jessica's inner voice to chide you for wielding Sisterhood art like a war hammer.",
                        "next": "b4_a10_e22",
                    },
                    {
                        "text": "In the involuntary blink forced by your Voice, the envoy's eyes dart toward a silent Fish Speaker scribe—exposing a hidden Sisterhood mole inside your own secretariat.",
                        "next": "b4_a10_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e13",
        "title": "Calculus of the Thousandth Duncan",
        "prose": (
            "\"To repeat a man is to test the stability of history; when his conscience finally cracks your throne, the lesson is complete.\" "
            "—Dictum of the Royal Mentat. "
            "Inside the brass-lined chart room, Moneo unrolls three millennia of Duncan Idaho death-scrolls while the living ghola leans motionless against the dry-stone hearth. "
            "Every entry records loyalty, revulsion, and eventual blade drawn in righteous fury, inviting you to compute the exact hairline where antique Atreides honor turns lethal."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Read aloud three forgotten Duncan betrayals so the ghola confronts his own recurring pattern.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan listens with stony stillness as each historical failure echoes his own simmering rage, grudgingly acknowledging that repetition without wisdom traps even a rebel.",
                        "next": "b4_a10_e21",
                    },
                    {
                        "text": "Rage floods Duncan's cheeks at being catalogued like a laboratory specimen; he slams his palm against the stone mantel and swears this iteration will finish what the others began.",
                        "next": "b4_a10_e22",
                    },
                    {
                        "text": "As Moneo rolls the scrolls closed, Duncan silently memorizes which past gholas got closest to your throat—distilling centuries of failure into a sharpened tactical manual.",
                        "next": "b4_a10_e23",
                    },
                ],
            },
            {
                "text": "Roll the death-scrolls away and ask Duncan what honor demands when an empire forbids change.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Taken aback by honest inquiry, Duncan answers that true fealty guards living souls rather than marble laws, stirring a brief ember of warmth behind your hooded eyes.",
                        "next": "b4_a10_e22",
                    },
                    {
                        "text": "Duncan rejects the philosophical truce out of hand, snapping that a creature who breeds generations like livestock has forfeited every right to pronounce the word honor.",
                        "next": "b4_a10_e23",
                    },
                    {
                        "text": "Your earnest question troubles Moneo far deeper than Duncan's defiance, convincing the majordomo that you are quietly grooming this ghola to become your executioner.",
                        "next": "b4_a10_e21",
                    },
                ],
            },
            {
                "text": "Direct Moneo to double Fish Speaker guards whenever Duncan rides beyond the Citadel gates.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo drafts the expanded escort rotation smoothly, calming administrative jitters across the upper Citadel while keeping Duncan neatly pinned inside clean Fish Speaker observation corridors.",
                        "next": "b4_a10_e23",
                    },
                    {
                        "text": "Duncan laughs bitterly at the leash tightening around his boots, promising Moneo that guards who worship their master make notoriously slow witnesses when steel finally flashes.",
                        "next": "b4_a10_e21",
                    },
                    {
                        "text": "Expanding the guard detail assigns three ambitious Fish Speaker recruits who secretly admire Duncan's old-world fire, unintentionally placing willing couriers at his elbow.",
                        "next": "b4_a10_e22",
                    },
                ],
            },
            {
                "text": "[MENTAT] Project three millennia of ghola fracture curves to isolate the exact catalyst that breaks this Duncan.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The Mentat projection converges on a stark human truth: neither tyranny nor jealousy breaks this Duncan alone, only seeing Hwi Noree bound to your dying sacrifice.",
                        "next": "b4_a10_e21",
                    },
                    {
                        "text": "Every analytical branch terminates in an uncomputable shadow the instant Siona intersects Duncan's orbit, sending a cold thrill down Moneo's rigid spine.",
                        "next": "b4_a10_e23",
                    },
                    {
                        "text": "Hidden inside the archival death dates sits a subtle Tleilaxu genetic drift—subtle proof that the axolotl masters tuned this ghola's reflexes a fraction sharper than prior stock.",
                        "next": "b4_a10_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e14",
        "title": "The Whispering Ghost of St. Alia",
        "prose": (
            "Midnight quiet closes around the spice-dark meditation chamber while your pre-worm heart slows to four resonant beats per minute. "
            "Far below the ordered councils of Other Memory, a cracked marble stairwell opens where St. Alia's bitter brilliance still collides with Baron Vladimir Harkonnen's oily laughter. "
            "Old Abomination memories surge upward like poisoned groundwater, demanding that you reassert sovereign balance before ancient appetites bleed into your waking decrees."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Meet Alia's remembered sorrow with stern compassion while locking the Baron behind Harum's iron seal.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's tortured echo ceases its clawing and withdraws into dignified silence, honoring the nephew who survived the ancestral storm that shattered her youth.",
                        "next": "b4_a10_e22",
                    },
                    {
                        "text": "Alia sneers at your solemn mercy, accusing you of hiding inside a worm's armored shell because you lacked the nerve to face human madness bare-skinned.",
                        "next": "b4_a10_e23",
                    },
                    {
                        "text": "While your compassion calms Alia, the Baron's sly chuckle slips sideways through a lesser memory vein, momentarily coloring your waking hunger for absolute spectacle.",
                        "next": "b4_a10_e24",
                    },
                ],
            },
            {
                "text": "Interrogate the Baron's ruthless statecraft memory to dissect how conspirators justify poison and betrayal.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Holding the Baron on an iron mental tether yields razor-sharp insight into Guild avarice and Tleilaxu vanity without letting his cruelty stain your purpose.",
                        "next": "b4_a10_e23",
                    },
                    {
                        "text": "Inviting the old predator forward fills your throat with his greasy triumph; Alia screams warning from the dark until you slam the inner gate shut in cold sweat.",
                        "next": "b4_a10_e24",
                    },
                    {
                        "text": "The Baron's cynical eye spots a seam Atreides pride overlooked: an ancient Harkonnen smuggling charter whose secret tariff loopholes still echo in modern Ixian shipping clauses.",
                        "next": "b4_a10_e22",
                    },
                ],
            },
            {
                "text": "Sever the trance abruptly and ground yourself in the dry stone chill of the waking crypt.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Prana-bindu breath control drains the spice surge cleanly from your arteries, restoring crisp sovereign stillness before either ghost can twist a single nerve.",
                        "next": "b4_a10_e24",
                    },
                    {
                        "text": "Snapping out too violently leaves Alia's unfinished accusation ringing behind your eyes like struck bronze, souring your temperament through the gray hours before dawn.",
                        "next": "b4_a10_e22",
                    },
                    {
                        "text": "Waking ahead of schedule catches a silent night attendant listening outside your bronze door—an eavesdropper startled pale by your sudden blue-black gaze.",
                        "next": "b4_a10_e23",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Invoke Harum's ancient treaty of sovereignty to bind Alia's grief and silence Harkonnen venom alike.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The inner parliament locks into luminous equilibrium; Alia bows in quiet release while the Baron sinks mute beneath thirty-five centuries of Atreides discipline.",
                        "next": "b4_a10_e22",
                    },
                    {
                        "text": "Reasserting the Pharaoh's law costs a blistering pulse of mental heat that chars the spice smoke around your cowl and leaves your voice hoarse until sunrise.",
                        "next": "b4_a10_e24",
                    },
                    {
                        "text": "Sealed cleanly behind Harum's ward, Alia leaves one last prophetic whisper in the dust: the sisterhood that worships your name will one day break your bridge.",
                        "next": "b4_a10_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e15",
        "title": "The Quartermaster's Discipline Test",
        "prose": (
            "Fog rises off the slow brown current of the Idaho canal where a Fish Speaker supply garrison guards vaulted grain bins and sealed melange drums. "
            "On your secret order, Moneo has staged an emergency ration shortfall while hungry village petitioners crowd the quay and Siona watches disguised among the barge hands. "
            "You roll silently onto the wet cobbles to test whether your female army responds with disciplined justice or brittle zealotry."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Let the garrison captain resolve the shortage unaided while you audit her choices in silence.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The captain opens her own troops' dry rations first and organizes calm grain tallies, proving Fish Speaker governance can endure without your constant shadow.",
                        "next": "b4_a10_e23",
                    },
                    {
                        "text": "Panicked by your silent presence, the captain orders stun-pikes leveled at weeping elders, forcing Moneo to intervene before a staged audit turns into real bloodshed.",
                        "next": "b4_a10_e24",
                    },
                    {
                        "text": "Among the milling barge hands, Siona studies how swiftly the crowd obeys uniform gold—quietly realizing that breaking your rule requires breaking this faith first.",
                        "next": "b4_a10_e17",
                    },
                ],
            },
            {
                "text": "Rebuke the warehouse clerks publicly for hoarding reserve flour behind forged inventory seals.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your stern public accounting strips away petty corruption in three sentences; the villagers bow in sober gratitude while Moneo marks the honest officers for promotion.",
                        "next": "b4_a10_e24",
                    },
                    {
                        "text": "Humiliated before the wharf crowd, the senior quartermaster mutters that even faithful service gets crushed whenever the God Emperor craves a theatrical parable.",
                        "next": "b4_a10_e17",
                    },
                    {
                        "text": "Opening the seized grain ledger uncovers a genuinely missing shipment unrelated to your test—fifty sacks diverted weeks ago to feed Siona's hill camps.",
                        "next": "b4_a10_e23",
                    },
                ],
            },
            {
                "text": "Order Moneo to summon the hooded barge hand watching from the mooring post.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona steps forward with fierce pride rather than fleeing, arguing cleanly for the villagers' dignity while Moneo struggles to hide his horrified recognition.",
                        "next": "b4_a10_e17",
                    },
                    {
                        "text": "Before Moneo's escort reaches the timber pilings, Siona vaults onto a drifting grain skiff and slips clean into the river fog, leaving guards shouting uselessly.",
                        "next": "b4_a10_e23",
                    },
                    {
                        "text": "Singling out Siona amid a hundred hooded dockers convinces Moneo you can still track her by prescience, preserving a strategic illusion you never contradicted.",
                        "next": "b4_a10_e24",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-audit crowd pulse, ledger ink, and officer eye-lines to separate true loyalty from hollow theater.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Within ten heartbeats you sort every face along the quay: two incorruptible lieutenants, three frightened sycophants, and one rebel daughter sharpening her quiet mercy.",
                        "next": "b4_a10_e23",
                    },
                    {
                        "text": "The cold analytical sweep strips every shred of comforting myth from the wharf, leaving Moneo pale at how few troops serve the Golden Path out of genuine understanding.",
                        "next": "b4_a10_e17",
                    },
                    {
                        "text": "Your Mentat scan spots a Fish Speaker sergeant quietly slipping a dry loaf to Siona's decoy—evidence that sympathy for rebellion already softens the river garrison.",
                        "next": "b4_a10_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e16",
        "title": "Prana-Bindu Through Four Tons of Worm",
        "prose": (
            "Torchlight flickers along the high limestone viaduct as your midnight procession crosses above the misted cedar ravine. "
            "Without warning, a whisper-silent Ixian needle-dart streaks from a dark watchtower window straight toward Duncan Idaho's unarmored throat while Tleilaxu smoke-shells hiss along the parapet. "
            "Inside your colossal pre-worm flesh, three thousand years of Bene Gesserit prana-bindu coil like compressed thunder waiting for a single heartbeat's command."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Tilt your armored cowl forward to intercept the poisoned dart against your own impervious hide.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The needle snaps harmlessly against your sandtrout ridge while your enzymes neutralize its toxin instantly; Duncan stares in stunned debt at the monster who just saved his throat.",
                        "next": "b4_a10_e24",
                    },
                    {
                        "text": "Duncan resents being shielded like a fragile pet; he draws steel and charges into the bitter smoke anyway, cursing you for stealing his right to meet steel cleanly.",
                        "next": "b4_a10_e17",
                    },
                    {
                        "text": "Checking the crushed needle shaft reveals no true Tleilaxu venom at all—only an Ixian tracking beacon meant to tag Duncan's bloodstream for later extraction.",
                        "next": "b4_a10_e18",
                    },
                ],
            },
            {
                "text": "Shout a sharp combat cue so Duncan deflects the dart himself and tests his ghola reflexes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan pivots on pure Ginaz swordmaster muscle memory, batting the spinning dart sparks-bright off his steel wrist-guard before vaulting cleanly toward the shadowed sniper embrasure.",
                        "next": "b4_a10_e17",
                    },
                    {
                        "text": "The needle grazes Duncan's collarbone before he rolls clear; staggering upright with blood streaking his tunic, he glares up at you for turning murder into another classroom test.",
                        "next": "b4_a10_e18",
                    },
                    {
                        "text": "Hearing your battlefield bark triggers a flash of old Arrakeen siege memory inside Duncan's brain—briefly reminding him why he once died defending House Atreides.",
                        "next": "b4_a10_e24",
                    },
                ],
            },
            {
                "text": "Seal the viaduct arches with Fish Speaker shield-walls and demand the hidden Face Dancers alive.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your Fish Speakers snap both bridgeheads shut like steel jaws, dragging two shifting Tleilaxu mimics out of the cedar fog before they can swallow suicide capsules.",
                        "next": "b4_a10_e18",
                    },
                    {
                        "text": "Cornered on the slick viaduct coping, the assassins detonate blinding magnesium charges that scatter the escort and drop both mimics dead into the black ravine.",
                        "next": "b4_a10_e24",
                    },
                    {
                        "text": "The captured Face Dancer wears the face of an Onn Plaza lantern-maker—warning you that Tleilaxu infiltrators have already replaced artisans along your festival route.",
                        "next": "b4_a10_e17",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Unleash full prana-bindu acceleration through your colossal frame to crush the watchtower parapet in one surge.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your ribbed body blurs forward like an avalanche of living bronze, shattering the sniper nest before a second shot leaves the breech while Duncan freezes in primal awe.",
                        "next": "b4_a10_e24",
                    },
                    {
                        "text": "The terrifying surge shakes loose masonry into the gorge and awakens the ancient Worm-rage under your skin, forcing long trembling breaths before human speech returns.",
                        "next": "b4_a10_e18",
                    },
                    {
                        "text": "Amid the splintered watchtower beams lies an unspent lasgun battery stamped with Guild freight ciphers—far deadlier hardware than Tleilaxu mimics usually carry.",
                        "next": "b4_a10_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e17",
        "title": "The Unseen Daughter at the Map Table",
        "prose": (
            "\"At last a human face stands before me unscripted by my dreams; how sweet the dark tastes after three thousand years of glare.\" "
            "—The Stolen Journals. "
            "Brass lanterns warm the relief map of Rakis inside the strategy gallery where Siona Atreides traces the long ribbon of the Royal Road toward Tuono. "
            "Every future thread surrounding her glows bright as molten gold, yet Siona herself remains a cool exhilarating void while Moneo watches her proud profile in helpless dread."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Tell Siona plainly that her invisibility to your prescience is the exact triumph you bred her for.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona's hand stills over the Tuono canyon ridge as the immense scale of your design lands upon her; hatred remains, yet shallow rebellion deepens into terrible responsibility.",
                        "next": "b4_a05_e01",
                    },
                    {
                        "text": "Siona sweeps brass bridge-markers clattering across the stone floor, refusing to be congratulated like a prized hound merely because her genes escaped your cage.",
                        "next": "b4_a09_e01",
                    },
                    {
                        "text": "Hearing you praise his daughter's blind spot confirms Moneo's darkest prayer—he realizes his own lifelong duty ends the day Siona steps into the open road.",
                        "next": "b4_a06_e01",
                    },
                ],
            },
            {
                "text": "Invite Siona to critique the Royal Road defenses as though she were your chief field marshal.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pride compels Siona to accept the dare; she taps the high Idaho River span and notes how rain turns stone approaches slick for armored treads.",
                        "next": "b4_a09_e01",
                    },
                    {
                        "text": "Siona folds her arms tight across her stillsuit vest and mocks the exercise, refusing to hand her enemy a free blueprint of his own vulnerabilities.",
                        "next": "b4_a06_e01",
                    },
                    {
                        "text": "Her eyes linger half a heartbeat too long on the southern suspension pylon above the river gorge—confirming where her unseen courage is already gathering.",
                        "next": "b4_a05_e01",
                    },
                ],
            },
            {
                "text": "Leave Moneo alone beside the map table with his daughter for ten unguarded minutes.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "When your cart glides back across the threshold, father and daughter stand with dry eyes and steady hands, having reached an unspoken Atreides truce beyond words.",
                        "next": "b4_a06_e01",
                    },
                    {
                        "text": "Voices rise sharply behind the bronze doors before you return; Moneo emerges grey-faced while Siona refuses to look at either the Tyrant or his faithful majordomo.",
                        "next": "b4_a05_e01",
                    },
                    {
                        "text": "During those ten unguarded minutes, Moneo slips an antique Citadel pass-key into Siona's boot cuff without daring to admit even to himself why he did it.",
                        "next": "b4_a09_e01",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Release your grip on every glowing thread around Siona and step deliberately into unseeing trust.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Folding away the spice-web lets you see Siona purely as living flesh in lantern light; for the first time in centuries, surprise feels like cool water in dry air.",
                        "next": "b4_a05_e01",
                    },
                    {
                        "text": "Surrendering prescient guard leaves a momentary vacuum that makes your sandtrout hide prickle with ancient Worm panic, prompting Moneo to steady the cart rails.",
                        "next": "b4_a06_e01",
                    },
                    {
                        "text": "Even blind to Siona's future, you sense the quiet relief softening her shoulders as she realizes you genuinely intend to let humanity decide its own morning.",
                        "next": "b4_a09_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e18",
        "title": "Three Millennia of Voice in a Single Syllable",
        "prose": (
            "Inside the pillared Tribunal of Fish Speakers above Onn Plaza, twelve veteran officers stand accused of accepting hidden Tleilaxu spice-credits to slow coastal border inspections. "
            "Gold banners hang motionless in the heavy air while Moneo reads the sealed indictments beside a bound Tleilaxu factor. "
            "Three thousand years of vocal harmonics hum softly inside your throat, ready to break their defiance with terror or forge enduring discipline from their shame."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Pardon the junior officers who confess openly while stripping the bribed captains of gold insignia.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Measured justice breaks the conspiracy without feeding bitter martyrdom; the pardoned lieutenants swear clean, clear-eyed oaths while Moneo seals the tribunal ledger.",
                        "next": "b4_a05_e02",
                    },
                    {
                        "text": "Hardline Fish Speaker purists whisper behind their spears that mercy toward traitors corrodes Siaynoq, leaving Moneo worried about quiet zealotry spreading through the barracks.",
                        "next": "b4_a09_e02",
                    },
                    {
                        "text": "The bound Tleilaxu factor smirks faintly at your leniency, having already used the noisy tribunal to divert patrol eyes away from a second landing craft near Tuono.",
                        "next": "b4_a06_e02",
                    },
                ],
            },
            {
                "text": "Force the Tleilaxu broker to name every off-world master funding corruption inside your garrisons.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pinned by relentless cross-examination, the factor blurts out three Ixian shell accounts and a Guild freight code before his handlers can trigger silence.",
                        "next": "b4_a09_e02",
                    },
                    {
                        "text": "The Tleilaxu agent bites a hidden molar ampoule and collapses dead across the marble tiles, leaving the tribunal shaken and your questions hanging unanswered.",
                        "next": "b4_a06_e02",
                    },
                    {
                        "text": "Before collapsing under your scrutiny, the factor whispers a phrase linking the bribe chain to a Face Dancer cell already positioned inside Onn Plaza.",
                        "next": "b4_a05_e02",
                    },
                ],
            },
            {
                "text": "Order the accused officers transferred straight to dry Sareer perimeter duty under harsh desert discipline.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Exile to the burning sand dike strips away city softness far better than the gallows; Moneo approves the transfer as worthy of old desert law.",
                        "next": "b4_a06_e02",
                    },
                    {
                        "text": "Two proud captains denounce the sand-wall exile as cruel mockery and shatter their own ceremonial pikes across the tribunal steps before guards haul them clear.",
                        "next": "b4_a05_e02",
                    },
                    {
                        "text": "Sending disgraced veterans to the Sareer dike inadvertently stations skilled weapons instructors right along the smuggling ridge Siona's rebels traverse at night.",
                        "next": "b4_a09_e02",
                    },
                ],
            },
            {
                "text": "[VOICE] Release fifty ancestral commanders in one blazing chord that strips every lie from the tribunal floor.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Fifty forgotten voices strike like lightning through bronze; every guilty officer confesses in one breathless rush while Moneo witnesses vocal sovereignty unmatched in human history.",
                        "next": "b4_a05_e02",
                    },
                    {
                        "text": "The shattering resonance cracks a tall crystal sconce overhead and leaves the Fish Speaker ranks trembling with terror rather than freely chosen devotion.",
                        "next": "b4_a06_e02",
                    },
                    {
                        "text": "Caught inside that irresistible chord, the Tleilaxu factor involuntarily reverts half a millimeter into grey Face Dancer features—proving the prisoner was never human at all.",
                        "next": "b4_a09_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e19",
        "title": "The Council of Paul, Chani, and Stilgar",
        "prose": (
            "Before the royal procession departs the Citadel, you extinguish every glowglobe in the high vault and sink into the deepest quiet of Other Memory. "
            "There around a phantom desert fire sit Paul Muad'Dib, Chani of Sietch Tabr, and old Naib Stilgar, their faces lit by remembered spice-glow and desert stars. "
            "No empire surrounds them here—only the fierce human loves and water-oaths that birthed your three-millennia vigil and now weigh what endures inside the Tyrant."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Sit quietly beside Chani and Paul without arguing destiny, honoring the parents you never grew old beside.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani rests her cheek against your remembered shoulder while Paul lays down his bitter crown; Stilgar pours invisible coffee and guards the silence like sacred water.",
                        "next": "b4_a05_e03",
                    },
                    {
                        "text": "The sweetness of that vanished hearth pierces deeper than any blade, leaving you weeping bitter spice-tears alone in the waking dark long after the fire fades.",
                        "next": "b4_a09_e03",
                    },
                    {
                        "text": "Steeping in mortal tenderness softens your outer shields just enough that Paul's remembered sorrow lingers in your eyes when you next greet Hwi Noree.",
                        "next": "b4_a06_e03",
                    },
                ],
            },
            {
                "text": "Ask Stilgar and Chani whether Siona carries enough true desert iron to survive what follows your fall.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar weighs Siona's pride and nods slowly, judging her stubborn enough to hold a tribe together when the green peace shatters across ten thousand stars.",
                        "next": "b4_a09_e03",
                    },
                    {
                        "text": "Chani frowns across the phantom embers, warning that a rebel taught only to hate a Tyrant may struggle to build mercy once the Tyrant finally lies dead.",
                        "next": "b4_a06_e03",
                    },
                    {
                        "text": "Stilgar notices a subtle resemblance between Siona's stride and your twin Ghanima's fierce youth—reminding you whose unconquered blood actually drives the rebellion.",
                        "next": "b4_a05_e03",
                    },
                ],
            },
            {
                "text": "Debate Paul one final time over whether the Golden Path demanded losing your human body forever.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paul meets your eyes with quiet, devastating honesty and admits he could never have endured your solitude, bowing at last to the terrible fidelity of your sacrifice.",
                        "next": "b4_a06_e03",
                    },
                    {
                        "text": "Paul turns away into the desert dark, insisting that trading a human heartbeat for three thousand years of obedience leaves scars no Scattering can wholly wash clean.",
                        "next": "b4_a05_e03",
                    },
                    {
                        "text": "Listening to father and son clash, Chani murmurs that both of you still underestimate how swiftly living people rewrite every prophecy once the prophet closes his eyes.",
                        "next": "b4_a09_e03",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Unify Paul's foresight, Chani's love, and Stilgar's desert code into one sovereign parting benediction.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "All three beloved shadows rise together and press their palms against your inner brow; centuries of divided grief fuse into calm readiness for whatever awaits on the Royal Road.",
                        "next": "b4_a05_e03",
                    },
                    {
                        "text": "Holding three roaring wills in simultaneous resonance strains your mortal core to its limit, wrenching a low sandworm groan through the dark vault before stillness returns.",
                        "next": "b4_a06_e03",
                    },
                    {
                        "text": "As the desert fire dims, Stilgar leaves a cryptic parting truth in your ear: the sandtrout sleeping within your flesh remember Arrakis far more faithfully than any court historian.",
                        "next": "b4_a09_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e20",
        "title": "Dry Sand Beneath the Green Canopy",
        "prose": (
            "At the carved granite weir where the Citadel orchard meets the dry apron of the Sareer, warm silica spills like pale gold beside damp fern fronds. "
            "Hwi Noree extends both slender palms toward your cart without hesitation while Siona watches from the cedar line ten paces back, eyes burning with fierce skepticism. "
            "Beneath your ribbed grey hide, millions of dormant sandtrout stir faintly toward the dry heat, waiting for the single catastrophe that will return the desert to Rakis."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_hwi",
        "ally": "char_siona",
        "options": [
            {
                "text": "Pour dry Sareer sand into Hwi's open palms and tell her why green Rakis must someday wither.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi lets the warm grains trickle slowly between her fingers, weeping softly not from fear but from reverence for the vast ecological cycle sealed inside your body.",
                        "next": "b4_a05_e04",
                    },
                    {
                        "text": "Hwi closes her fingers tightly over the burning grit and pleads with you to spare the orchards, mourning every living fern condemned to serve an ancient worm's return.",
                        "next": "b4_a09_e04",
                    },
                    {
                        "text": "Overhearing your ecological confession from the cedars, Siona grasps for the first time that killing you will not free green Rakis—it will resurrect Shai-Hulud.",
                        "next": "b4_a06_e04",
                    },
                ],
            },
            {
                "text": "Ask Hwi to describe the gardens of Ix so your human memory tastes a world untouched by spice.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi's quiet portrait of subterranean glass terraces and humming silver waterworks soothes the restless Worm inside your chest, granting a rare hour of unburdened peace.",
                        "next": "b4_a09_e04",
                    },
                    {
                        "text": "Siona steps out of the trees with a scornful laugh, mocking how the great Tyrant listens to bedtime tales of off-world gardens while starving planets for melange.",
                        "next": "b4_a06_e04",
                    },
                    {
                        "text": "Listening closely to Hwi's cadence reveals a tiny pause whenever she describes Ixian glass domes—the faint seam where her memory of the no-room was carefully pruned.",
                        "next": "b4_a05_e04",
                    },
                ],
            },
            {
                "text": "Challenge Siona to step off the damp moss onto the hot Sareer stone beside your cart.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona strides cleanly onto the scorching apron without flinching, meeting your blue-within-blue gaze with raw desert stamina that makes Hwi catch her breath in quiet admiration.",
                        "next": "b4_a06_e04",
                    },
                    {
                        "text": "Siona plants her boots firmly in the wet ferns and refuses the command, snarling that she will choose her own ground and her own hour to meet the Worm.",
                        "next": "b4_a05_e04",
                    },
                    {
                        "text": "Standing side by side at the green-and-gold border, Hwi and Siona exchange a single startled glance—two women engineered by opposite forces to break your solitude.",
                        "next": "b4_a09_e04",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Attune your dormant sandtrout swarm to the dry apron until the dune crust hums beneath Hwi's sandals.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A soft sub-sonic purr vibrates up through the limestone weir; Hwi smiles through bright tears at feeling the slumbering desert dream peacefully inside your living flesh.",
                        "next": "b4_a05_e04",
                    },
                    {
                        "text": "The resonant hum rattles pebbles loose along the sluice and startles Siona backward into a defensive crouch, her hand flying instinctively to her concealed knife.",
                        "next": "b4_a06_e04",
                    },
                    {
                        "text": "Your dermal cilia taste faint chemical runoff seeping beneath the weir from the Idaho canal—evidence that the river's autumn flood is rising faster than your engineers reported.",
                        "next": "b4_a09_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e21",
        "title": "The Ixian No-Room Paradox",
        "prose": (
            "Inside the upper cipher vault, silver blueprints stolen from Ixian embassies lie spread beside Princess Irulan's crisp three-millennia-old histories of House Atreides. "
            "An Ixian envoy waits beneath tall brass lamps while your Mentat faculties dissect a staggering convergence: mechanical chambers opaque to prescience paired with Siona's unseen genes. "
            "Together, those twin shadows promise to shatter every future empire's claim to omniscience—including your own."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Quietly license Ixian shielding research so mechanical blind spots multiply across the known universe.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Ixian envoy hides stunned triumph behind diplomatic poise, unaware that by accelerating no-room craft they are delivering the exact keystone your Golden Path demanded.",
                        "next": "b4_a05_e05",
                    },
                    {
                        "text": "Irulan's archived historical warnings echo sharply inside Other Memory, cautioning that gifting unconstrained shielding machines to ambitious off-world technologists invites a second bitter Butlerian catastrophe.",
                        "next": "b4_a09_e05",
                    },
                    {
                        "text": "Approving the charter reveals a hidden clause buried in Guild shipping annexes—proof Steersmen already use Ixian prototypes to smuggle secret ships beyond your spice census.",
                        "next": "b4_a06_e05",
                    },
                ],
            },
            {
                "text": "Threaten total spice embargo unless Ix hands over every working no-globe core on Rakis.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Faced with instant collapse of Guild transport, the envoy yields three working field coils by dusk, keeping technological proliferation firmly paced to your timetable.",
                        "next": "b4_a09_e05",
                    },
                    {
                        "text": "The Ixian representative bows with chilly steel and reminds you that cornered engineers invent twice as fast in hidden caverns beneath the crust of Ix.",
                        "next": "b4_a06_e05",
                    },
                    {
                        "text": "Confiscating the local cores forces the Ixian embassy to accelerate its human contingency instead—deepening their gamble on Hwi Noree's emotional hold over you.",
                        "next": "b4_a05_e05",
                    },
                ],
            },
            {
                "text": "Compare the Ixian schematics against Irulan's ancient chronicles to trace how every monopoly decays.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's lucid historian's voice aligns cleanly with your ledger, showing how breaking the Guild's spice chokehold frees humanity from single-point extinction forever.",
                        "next": "b4_a06_e05",
                    },
                    {
                        "text": "The Ixian envoy grows visibly restless during your historical reflection, suspecting you are staging a scholarly delay while Fish Speakers raid their orbital freighter.",
                        "next": "b4_a05_e05",
                    },
                    {
                        "text": "Buried in Irulan's margin annotations sits an overlooked Bene Gesserit cipher proving the Sisterhood suspected Ixian no-field theory two centuries before your spies did.",
                        "next": "b4_a09_e05",
                    },
                ],
            },
            {
                "text": "[MENTAT] Synthesize no-room field geometry with Siona's genetic shield to prove universal human unseeability.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "The proof locks into gleaming mathematical certainty: once Siona's descendants board Ixian no-ships, neither God Emperor nor thinking machine can ever trap humanity in one net again.",
                        "next": "b4_a05_e05",
                    },
                    {
                        "text": "Confronting the permanent obsolescence of your own oracular empire drains the warmth from the vault, leaving even the triumphant Ixian envoy silenced by your desolate grandeur.",
                        "next": "b4_a06_e05",
                    },
                    {
                        "text": "Your geometric equations reveal one immediate personal flaw: a portable Ixian no-field placed along the Idaho cliff could hide a lasgun crew right beside your wedding convoy.",
                        "next": "b4_a09_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e22",
        "title": "Nayla's Unblinking Blade",
        "prose": (
            "Wind scours the narrow limestone promontory overlooking the winding canyon of the Idaho River where Fish Speaker zealot Nayla kneels with a honed lasgun-carbine and crysknife across her palms. "
            "Her devotion shines with terrifying purity—an unblinking readiness to burn heaven or earth on a single syllable from your cowl. "
            "Duncan Idaho stands grimly behind the parapet stones, watching with cold disgust while Siona's dark eyes weigh how absolute obedience might yet be turned against its maker."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Drill Nayla in lethal trigger-restraint so devotion answers discipline rather than blind frenzy.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nayla holds a hairline lasgun bead across gale-tossed cedar boughs without flinching, forcing Duncan to admit grudgingly that her body obeys iron control.",
                        "next": "b4_a05_e06",
                    },
                    {
                        "text": "Duncan spits over the canyon edge, arguing that polishing a fanatic's aim only makes her deadlier the moment someone misuses her sacred obedience.",
                        "next": "b4_a09_e06",
                    },
                    {
                        "text": "Watching Nayla's unblinking stare, Siona understands that such absolute devotion has no middle gear—if ordered to obey Siona, Nayla would fire even at her own god.",
                        "next": "b4_a06_e06",
                    },
                ],
            },
            {
                "text": "Bind Nayla publicly by sacred oath to follow Siona's field commands without hesitation.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nayla presses her forehead to the limestone and accepts the terrifying paradox in ecstatic silence, while Siona stiffens under the sudden weight of a loaded weapon.",
                        "next": "b4_a09_e06",
                    },
                    {
                        "text": "Duncan steps sharply between you and Siona, furious at a perverse command that twists a loyal soldier's faith into bait for an assassination trap.",
                        "next": "b4_a06_e06",
                    },
                    {
                        "text": "Sealing that oath triggers an electric look between Duncan and Siona—both now realize the Citadel's deadliest sharpshooter has just been placed inside their own hands.",
                        "next": "b4_a05_e06",
                    },
                ],
            },
            {
                "text": "Dismiss Nayla from the cliff ledge and confront Duncan directly over his hatred of your Fish Speakers.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alone against the canyon gale, Duncan speaks with raw, unguarded grief about old male camaraderie and human proportion, letting honest sorrow cut through empty hostility.",
                        "next": "b4_a06_e06",
                    },
                    {
                        "text": "Duncan refuses every explanation of your social engineering, declaring that an army raised to worship a worm will always betray ordinary human decency.",
                        "next": "b4_a05_e06",
                    },
                    {
                        "text": "Walking down the cliff stair, Nayla glances back once at Siona with fierce jealousy—a simmering friction that may yet turn lethal in the rain.",
                        "next": "b4_a09_e06",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Disarm Nayla's lasgun mid-draw in a single blur of motion to prove how swiftly conviction can be broken.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "The carbine vanishes into your webbed grip faster than the eye tracks; Nayla weeps in reverent awe while Duncan measures the frightening reach of your pre-worm strike.",
                        "next": "b4_a05_e06",
                    },
                    {
                        "text": "The abrupt flash of inhuman velocity drives Siona back against the limestone wall, hardening her conviction that no mortal weapon can match you in fair combat.",
                        "next": "b4_a06_e06",
                    },
                    {
                        "text": "Inspecting Nayla's carbine casing in your palm reveals freshly honed bridge-cutting focal lenses—proof her armory kit is already tuned to shear steel cables.",
                        "next": "b4_a09_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e23",
        "title": "Scent of the Coming Storm on the Sareer",
        "prose": (
            "Dry static snaps across the parapet rail above the walled Sareer while bruised slate clouds pile heavily above the distant Idaho River gorge. "
            "Two winds collide across your exposed cowl: hot silica dust off the last dry erg and cold wet ozone rushing down from the cedar hills. "
            "Moneo adjusts the heavy dry-cloak around his shoulders while Hwi Noree watches your segmented flanks ripple with unmistakable sandtrout restlessness."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Turn your cowl into the hot Sareer wind and recite the old Fremen litany for dry weather.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Familiar desert cadences soothe the restless cilia along your hide; Moneo bows respectfully to the ancient Arrakeen heritage while Hwi listens in hushed wonder.",
                        "next": "b4_a05_e07",
                    },
                    {
                        "text": "The cold wet gust from the gorge drowns out your chant in fat raindrops, forcing Moneo to yank the bronze weather-canopy forward as your hide hisses sharply.",
                        "next": "b4_a09_e07",
                    },
                    {
                        "text": "Watching your visceral recoil from the first stray drop of mist alerts Hwi to how utterly water governs the timing of your final vulnerability.",
                        "next": "b4_a06_e07",
                    },
                ],
            },
            {
                "text": "Order Moneo to advance the wedding caravan schedule despite the rising storm clouds over Tuono.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo recognizes the irreversible weight behind your command and dispatches the road couriers at once, accepting his place beside your cart whatever rain awaits.",
                        "next": "b4_a09_e07",
                    },
                    {
                        "text": "Moneo begs you almost frantically to delay crossing the suspension gorge until clear skies return, terrified by the calm fatality ringing beneath your orders.",
                        "next": "b4_a06_e07",
                    },
                    {
                        "text": "Pushing departure forward forces hidden conspirators along the Royal Road to scramble early—compressing months of cautious plotting into one decisive river crossing.",
                        "next": "b4_a05_e07",
                    },
                ],
            },
            {
                "text": "Shelter Hwi Noree beneath the cart's dry awning and speak gently of a future beyond worms.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi rests her palm gently against the brass rail beside you, promising that whatever storm breaks over the river, she will walk into Tuono with no regret.",
                        "next": "b4_a06_e07",
                    },
                    {
                        "text": "Moneo turns his face stiffly into the wind, aching with loyal dismay as he sees Hwi's gentle presence draw the Tyrant ever closer to mortal surrender.",
                        "next": "b4_a05_e07",
                    },
                    {
                        "text": "Beneath the sheltered awning, Hwi quietly observes the tiny crystal canisters of Stolen Journals strapped beneath your cart floor—realizing your testament is already sealed.",
                        "next": "b4_a09_e07",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Taste the barometric split between dry erg and wet canyon to feel the dormant pearls stirring within you.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Every dormant sandtrout beneath your armor sings in quiet readiness for release; you feel the coming resurrection of Shai-Hulud waiting just beyond one boiling river.",
                        "next": "b4_a05_e07",
                    },
                    {
                        "text": "Opening your senses so wide to the approaching rain cloud sparks a sharp spasm along your ribbed spine that makes Hwi gasp and Moneo reach instinctively for emergency dampers.",
                        "next": "b4_a06_e07",
                    },
                    {
                        "text": "Carried on the dry wind off the Sareer comes the faint tang of seared ozone—proof that someone tested a high-output lasgun beam along the distant canyon rim.",
                        "next": "b4_a09_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a10_e24",
        "title": "The Crucible's Final Horizon",
        "prose": (
            "\"A god who leaves no blind horizon behind him dies as a jailer; I go gladly into the dark my children have earned.\" "
            "—The Stolen Journals. "
            "Tall bronze doors groan open onto the damp gravel apron of the Royal Road as torchlight gathers Moneo, Siona, Duncan, and Hwi inside one trembling circle. "
            "All six disciplines you honed across thirty-five centuries settle into luminous stillness while the future narrows into an exhilarating darkness where even a God Emperor must leap unseeing."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_hwi",
        "ally": "char_siona",
        "options": [
            {
                "text": "Roll forward onto the Royal Road without looking back, trusting Siona's blind spot to carry humanity free.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your armored cart clears the bronze threshold into cool evening air; Hwi walks peacefully beside your wheel while Siona watches with stunned clarity as history finally slips its leash.",
                        "next": "b4_a05_e08",
                    },
                    {
                        "text": "Moneo hurries beside the cart murmuring final security protocols while Duncan's dark eyes lock on Siona across the gravel, already counting every bridge mile toward Tuono.",
                        "next": "b4_a09_e08",
                    },
                    {
                        "text": "Crossing the threshold leaves the Citadel archive vaults sealed tight behind you—ensuring the Stolen Journals survive long after both Tyrant and conspirators pass into myth.",
                        "next": "b4_a06_e08",
                    },
                ],
            },
            {
                "text": "Pause before the four watchers and speak one plain mortal blessing over Hwi and your rebellious kin.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Free of imperial thunder, your parting blessing draws bright tears from Hwi and leaves even stubborn Siona momentarily speechless before the naked humanity inside the Worm.",
                        "next": "b4_a09_e08",
                    },
                    {
                        "text": "Duncan turns his face harshly toward the torches, refusing to accept gentle words from a sovereign whose peace still sits heavy across ten thousand silent worlds.",
                        "next": "b4_a06_e08",
                    },
                    {
                        "text": "Hearing your unadorned farewell convinces Moneo beyond all doubt that this wedding journey is your chosen ending—yet he lifts his chin and steps faithfully beside you anyway.",
                        "next": "b4_a05_e08",
                    },
                ],
            },
            {
                "text": "Remind the escort sharply that Fish Speaker discipline will face its greatest test once the Citadel fades behind.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The flanking Fish Speaker column snaps into razor formation along the gravel road, carrying three millennia of austere peace outward into the gathering autumn night.",
                        "next": "b4_a06_e08",
                    },
                    {
                        "text": "Siona mutters under her breath that even at the gate of his own wedding, the Tyrant still drills his zealots like bronze gears awaiting a storm.",
                        "next": "b4_a05_e08",
                    },
                    {
                        "text": "Your stern reminder prompts Nayla to step two paces closer to Siona's flank rather than yours, honoring the terrifying double loyalty now binding the escort.",
                        "next": "b4_a09_e08",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Extinguish the last oracular lantern deliberately and embrace the unmapped dark beyond the bronze gate.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Three thousand five hundred years of blazing foresight fold shut like silver wings; exhaling in exhilarating blindness, you greet Hwi's warm smile and Siona's fierce future as an equal.",
                        "next": "b4_a05_e08",
                    },
                    {
                        "text": "Letting go of the spice-web sends one final dizzying rush of ancestral voices crashing through your mind before quiet courage anchors you firmly in the cooling rain.",
                        "next": "b4_a06_e08",
                    },
                    {
                        "text": "In the last microsecond before your oracle goes dark, you glimpse ten thousand shining pearls of awareness scattering toward dry sand—proof that the Golden Path lives forever.",
                        "next": "b4_a09_e08",
                    },
                ],
            },
        ],
    },
]
