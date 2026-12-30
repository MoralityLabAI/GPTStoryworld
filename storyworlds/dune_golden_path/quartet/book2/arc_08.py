#!/usr/bin/env python3
"""Dune Messiah · Book II of The Golden Path (10,205–10,207 AG) — Arc 08.

24 bespoke SweepWeave 0.1.9 encounters (b2_a08_e01 .. b2_a08_e24):
Chani's fierce return to Sietch Tabr's old desert air, discovering Irulan's
contraceptives and accepting the accelerated melange fertility diet, while Paul
recoils from his first glimpse of the 3,500-year Golden Path.
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    # ------------------------------------------------------------------
    # TIER 1 (e01..e08): Return to Sietch Tabr & Discovering Irulan's Poison
    # ------------------------------------------------------------------
    {
        "id": "b2_a08_e01",
        "title": "Moisture Seals of Sietch Tabr",
        "prose": (
            "\"In the palace we learned the silence of stone; in the sietch we remembered the breath of water.\" "
            "— Chani of Sietch Tabr, Oral Fragments. Heavy plasteel moisture seals hiss shut behind you, sealing out "
            "the white glare of the basin. Warm cavern air thick with recycled sweat, spiced coffee, and oil-lamps wraps "
            "around your shoulders. Chani strips away her gold-hemmed Arrakeen cloak, letting it fall on the dust, while "
            "Stilgar bows not to an Emperor, but to Usul come home."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Unfasten your imperial signet belt and ask Stilgar for two plain stillsuits from Tabr's common rack.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani catches your wrist with fierce affection as Stilgar produces weathered grey catchpocket "
                            "fabric smelling of desert sage. Around the entry passage, old Fedaykin murmur approval that "
                            "Usul remembers how dry air tastes."
                        ),
                        "next": "b2_a08_e09",
                    },
                    {
                        "text": (
                            "A young Qizarate aide trailing your escort protests that provincial delegates expect full "
                            "imperial regalia even inside the cavern. Stilgar silences him with one hard stare, though "
                            "the court's shadow clearly followed you underground."
                        ),
                        "next": "b2_a08_e10",
                    },
                    {
                        "text": (
                            "As the stillsuit seals click tight around your throat, you notice Chani's pale cheek beneath "
                            "the glowglobes: she did not come home for nostalgia alone, but to reclaim a body the palace "
                            "kept barren."
                        ),
                        "next": "b2_a08_e11",
                    },
                ],
            },
            {
                "text": "Keep your royal collar fastened so Tabr's Naibs remember that Arrakeen and sietch share one throne.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar drops cleanly to one knee on the worn rock threshold, his weathered brow lowered in "
                            "disciplined submission. Younger guards straighten their rifles, reassured that imperial "
                            "order reaches cleanly into the oldest desert holdfast."
                        ),
                        "next": "b2_a08_e10",
                    },
                    {
                        "text": (
                            "Chani turns on her heel without waiting for your arm, stepping over her discarded silk into "
                            "the dim corridor. Her sharp intake of breath tells you how deeply royal pageantry wounds "
                            "her beneath this roof."
                        ),
                        "next": "b2_a08_e11",
                    },
                    {
                        "text": (
                            "Behind Stilgar's obedient posture you sense a quiet mourning for the boy he once taught to "
                            "ride Shai-Hulud. Every crown you wear inside Tabr widens the silent ravine between myth "
                            "and living friendship."
                        ),
                        "next": "b2_a08_e09",
                    },
                ],
            },
            {
                "text": "Share one measured swallow from Stilgar's communal skin before speaking a single word of palace affairs.",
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
                            "The lukewarm water carries the faint metallic tang of rock cisterns and old leather. Chani "
                            "drinks after you, her tight shoulders easing as the familiar ritual pushes Arrakeen's "
                            "marble halls far beyond the seals."
                        ),
                        "next": "b2_a08_e11",
                    },
                    {
                        "text": (
                            "Stilgar accepts the skin back with grim tenderness, yet whispers that water-discipline alone "
                            "cannot cleanse the poisons imported from the Keep's kitchens. Something dark already waits "
                            "inside the inner chambers."
                        ),
                        "next": "b2_a08_e09",
                    },
                    {
                        "text": (
                            "Even as the shared gulp warms your dry palate, an uneasy prescient shiver brushes your "
                            "spine: you recognize the exact copper aftertaste on the lip of the skin from a much "
                            "darker evening yet to arrive."
                        ),
                        "next": "b2_a08_e10",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read Tabr's shifting draft currents to verify no palace listener hides beyond the inner baffle.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your cheek catches a faint unnatural chill slipping around the third ventilation louver. "
                            "Stilgar's scouts immediately flush a trembling Arrakeen eavesdropper wearing stolen desert "
                            "cloth, earning Chani's fierce, vindicated gleam."
                        ),
                        "next": "b2_a08_e09",
                    },
                    {
                        "text": (
                            "The cavern drafts prove clean of intruders, yet Stilgar bridles quietly at your suspicion "
                            "of Tabr's inner watch. Even a sandrider's keen instinct stings when turned against "
                            "comrades who bled beside you."
                        ),
                        "next": "b2_a08_e11",
                    },
                    {
                        "text": (
                            "No spy crouches in the rock duct, yet the warm kitchen draft brings an unmistakable "
                            "chemical sweetness mixed into the spice-bread steam—a Sisterhood scent that has no right "
                            "existing inside Sietch Tabr."
                        ),
                        "next": "b2_a08_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e02",
        "title": "The Taster's Bitter Residue",
        "prose": (
            "In Tabr's low-vaulted larder, the elder midwife Harah spreads a pale reagent strip beside dried spice-cakes "
            "packed from Arrakeen's imperial stores. Where crushed melange crumbs touch the treated linen, a faint violet "
            "halo blooms like bruised desert twilight. Chani leans over the stone slab, her knuckles pressed hard against "
            "rock while her face drains of warmth. Twelve childless years since infant Leto's murder collapse into one "
            "clinical stain—a Bene Gesserit contraceptive laced delicately into her daily bread."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Order every ration crate brought from the Keep burned outside the seals and audit the pantry staff.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani watches the tainted loaves vanish into the incinerator chute without blinking, her "
                            "chin lifting with cold desert resolve. Harah immediately fetches uncontaminated sietch "
                            "grain sealed since before the Lion Throne fell."
                        ),
                        "next": "b2_a08_e10",
                    },
                    {
                        "text": (
                            "Burning the crates destroys secondary trace samples that could have proved whether Princess "
                            "Irulan acted alone or used Wallach IX couriers. Stilgar grumbles that anger just erased "
                            "your sharpest legal knife."
                        ),
                        "next": "b2_a08_e11",
                    },
                    {
                        "text": (
                            "As acrid smoke curls away through the exhaust vents, Chani asks in a dangerously quiet "
                            "voice why the Emperor who sees across centuries needed a kitchen midwife to detect poison "
                            "in his own bedchamber's food."
                        ),
                        "next": "b2_a08_e12",
                    },
                ],
            },
            {
                "text": "Seal the violet reagent cloth inside a water-tight cylinder to confront Princess Irulan without public clamor.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Harah nods reluctantly as you lock the stained linen in waxed hide, keeping scandal from "
                            "igniting a bloody pogrom among Arrakeen's Fedaykin guards. Quiet leverage may force Irulan "
                            "to expose the wider conspiracy."
                        ),
                        "next": "b2_a08_e11",
                    },
                    {
                        "text": (
                            "Chani's hand clamps over the cylinder before you can pocket it, her blue eyes blazing with "
                            "fury at imperial discretion. To her, protecting a royal poisoner's dignity feels indistinguishable "
                            "from condoning the theft of her womb."
                        ),
                        "next": "b2_a08_e12",
                    },
                    {
                        "text": (
                            "Behind your measured calm, a colder truth gnaws at your chest: you do not fear civil "
                            "unrest in Arrakeen half so much as you fear what happens to Chani once the poison "
                            "finally leaves her blood."
                        ),
                        "next": "b2_a08_e10",
                    },
                ],
            },
            {
                "text": "Confess plainly to Chani that you suspected palace interference and failed to strip Irulan from the kitchens.",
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
                            "Silence stretches taut across the larder until Chani exhales slowly, gripping both your "
                            "hands against her cold brow. Bitter truth hurts cleanly like a desert blade, sparing your "
                            "bond the slow rot of palace evasion."
                        ),
                        "next": "b2_a08_e12",
                    },
                    {
                        "text": (
                            "Her eyes narrow with sudden terrible clarity: if you knew of the drug and waited, then "
                            "something worse waits behind her pregnancy. She pulls back from your grasp, demanding you "
                            "never shelter her like fragile glass."
                        ),
                        "next": "b2_a08_e10",
                    },
                    {
                        "text": (
                            "Harah quietly withdraws behind the hanging rug, leaving an unspoken rift humming between "
                            "lovers. By admitting hesitation without naming the death you foresaw, you told half a truth "
                            "more bruising than silence."
                        ),
                        "next": "b2_a08_e11",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Identify the exact Wallach IX hormone compound from ancestral Bene Gesserit pharmacopoeia.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Centuries of Sisterhood chemistry surface behind your eyes, naming the subtle estrogen "
                            "suppressant and its exact half-life. You hand Harah the cleansing ratio immediately, leaving "
                            "Chani startled by the ancient certainty in your voice."
                        ),
                        "next": "b2_a08_e10",
                    },
                    {
                        "text": (
                            "The ancestral voices crowd too eagerly around the formula, whispering cold breeding tables "
                            "that treat Chani's womb as a stray genetic branch. You slam the inner door shut, shaken "
                            "by how closely their calculus mirrors Irulan's."
                        ),
                        "next": "b2_a08_e12",
                    },
                    {
                        "text": (
                            "Recognizing the compound reveals an alarming wrinkle: this slow-acting blend was crafted "
                            "to avoid permanent sterility, proving Irulan sought to delay an heir rather than murder "
                            "Chani—a fragile mercy inside her treason."
                        ),
                        "next": "b2_a08_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e03",
        "title": "The Glass Phial in the Royal Linen",
        "prose": (
            "Stilgar lays a slender amber phial atop a flat desert-stone table inside Tabr's guardroom. His desert "
            "scouts intercepted it sewn inside the velvet lining of a laundry chest bound for Princess Irulan's "
            "guest alcove, disguised with a Caladan lavender stopper. The liquid inside shimmers pale gold beneath "
            "the harsh overhead glowglobe. Stilgar's scarred thumb rests lightly on his crysknife pommel as he speaks "
            "the old desert statute: whoever steals the tribe's unborn water forfeits their own to the deathstills."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Forbid Irulan's execution and warn Stilgar that killing Shaddam's daughter would ignite Landsraad revolt.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar's jaw works silently before he eases his thumb from the milky blade. He hates "
                            "imperial expediency, yet recognizes that another galactic uprising would bleed fresh "
                            "generations of Fremen across sterile off-world dirt."
                        ),
                        "next": "b2_a08_e11",
                    },
                    {
                        "text": (
                            "Disgust flickers across the Naib's weathered features as he sweeps the amber phial into "
                            "his palm. He mutters bitterly that in the old sietch no princess outranked a mother's "
                            "water-right, whatever fleets orbited above."
                        ),
                        "next": "b2_a08_e12",
                    },
                    {
                        "text": (
                            "Stilgar obeys your command to spare the Princess, yet quietly instructs his scouts to "
                            "record every messenger entering her wing. Without saying so, he assumes the Emperor's "
                            "mercy hides a deeper political snare."
                        ),
                        "next": "b2_a08_e13",
                    },
                ],
            },
            {
                "text": "Place Irulan under strict sietch house-arrest and strip her of every off-world courier privilege.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar approves with a clipped desert nod, posting veteran Tabr women outside the Princess's "
                            "hanging curtain. Cut off from Wallach IX channels, Irulan can neither dose another cup "
                            "nor whisper to Edric's coalition."
                        ),
                        "next": "b2_a08_e12",
                    },
                    {
                        "text": (
                            "Within hours, Irulan's attendants leak hushed rumors toward Arrakeen that Muad'Dib holds "
                            "the lawful Empress prisoner in savage caves. Your firm discipline calms Tabr while "
                            "sharpening CHOAM knives beyond the Shield Wall."
                        ),
                        "next": "b2_a08_e13",
                    },
                    {
                        "text": (
                            "Examining the confiscated cipher-slips later, you realize Irulan expected arrest the moment "
                            "Chani returned to Tabr; she left the phial poorly hidden as a desperate plea to be "
                            "stopped before darker plotters struck."
                        ),
                        "next": "b2_a08_e11",
                    },
                ],
            },
            {
                "text": "Replace the contraceptive liquid with harmless spiced oil and let the phial reach Irulan's dressing table.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar grins thinly at the desert guile, watching your chemist swap the amber drops "
                            "without breaking the wax collar. Every courier who visits Irulan's chamber now leads your "
                            "watchers straight toward Wallach IX's agents."
                        ),
                        "next": "b2_a08_e13",
                    },
                    {
                        "text": (
                            "Irulan's Bene Gesserit palate detects the missing astringent on the first drop she tests "
                            "against her wrist. Realizing the trap, she burns her cipher ledger before Stilgar's "
                            "scouts can seize a single name."
                        ),
                        "next": "b2_a08_e11",
                    },
                    {
                        "text": (
                            "When Chani discovers you left Irulan unpunished as bait in an intelligence game, her anger "
                            "cuts deeper than the poison itself: she will not have her fertility turned into a counter "
                            "on a Mentat board."
                        ),
                        "next": "b2_a08_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Trace the blown-glass striations and courier wax to expose the off-world laboratory supplying Irulan.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Micro-bubbles along the bottle's neck betray low-gravity Ixian glassblowing finished with "
                            "Tleilaxu wax resin. Stilgar whistles softly as your deduction proves Irulan's contraceptive "
                            "comes from an alliance wider than the Sisterhood alone."
                        ),
                        "next": "b2_a08_e11",
                    },
                    {
                        "text": (
                            "Your rapid forensic projection overwhelms the simple guardroom, leaving Stilgar uneasy at "
                            "how coldly you dissect treason like spice tonnage. He asks softly whether calculation has "
                            "replaced justice in Muad'Dib's heart."
                        ),
                        "next": "b2_a08_e13",
                    },
                    {
                        "text": (
                            "Tracing the wax seal exposes a disquieting paradox: the Tleilaxu supplied Irulan with "
                            "a weak, traceable contraceptive precisely so its failure would rush Chani onto a fatal "
                            "high-spice pregnancy diet."
                        ),
                        "next": "b2_a08_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e04",
        "title": "Chani's Silence in the Inner Cave",
        "prose": (
            "Behind heavy woven rugs in your private cavern quarters, the glowglobes burn low to amber desert dusk. "
            "Chani sits cross-legged upon a worn carpet, her unsheathed crysknife gleaming faintly across her knees—not "
            "raised against you, yet fixed like a witness to blood-truth. She watches your face without blinking until "
            "the silence rings louder than wind traps. When she finally speaks, her voice trembles with fierce grief: "
            "'You knew Irulan was feeding me sterility, Usul. Why did you let her steal my years?'"
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Tell her the naked prescient truth: giving birth to our heir ends your life in this very cavern.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Tears shimmer unshed along Chani's lashes as she sheaths the crysknife and draws your "
                            "trembling head against her shoulder. Even facing death, she chooses a short fierce life "
                            "with her eyes open over gilded captivity."
                        ),
                        "next": "b2_a08_e12",
                    },
                    {
                        "text": (
                            "Chani springs upright, furious that you traded her will for extra months of sorrow by "
                            "tolerating Irulan's drugs. She swears by Shai-Hulud that no oracle—not even her beloved—owns "
                            "her womb or her hour of dying."
                        ),
                        "next": "b2_a08_e13",
                    },
                    {
                        "text": (
                            "Speaking the vision aloud strips away the last illusion protecting your heart: once Chani "
                            "accepts her death to grant you an heir, every stolen kiss feels measured on an hourglass "
                            "running with golden spice."
                        ),
                        "next": "b2_a08_e14",
                    },
                ],
            },
            {
                "text": "Insist that prescience shows shifting fogs rather than certainties, urging her to wait until Arrakeen's plotters fall.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani softens for a heartbeat, willing to believe the Guild Navigator's veil clouds even "
                            "your bitterest fears. She agrees to let Tabr's midwives examine her before taking any "
                            "irreversible desert purge."
                        ),
                        "next": "b2_a08_e13",
                    },
                    {
                        "text": (
                            "She reads the tiny tremor beneath your lower lid—the one no Bene Gesserit training hides "
                            "from a lover of twelve years. Softly she accuses you of speaking like a court diplomat "
                            "inside Sietch Tabr's sacred dark."
                        ),
                        "next": "b2_a08_e14",
                    },
                    {
                        "text": (
                            "Your evasion buys a single quiet evening, yet leaves a cold blade buried between your "
                            "pilgrims' pillows: Chani decides then and there to begin the old Fremen fertility diet "
                            "without asking permission from the Emperor."
                        ),
                        "next": "b2_a08_e12",
                    },
                ],
            },
            {
                "text": "Offer to abdicate the Lion Throne tonight and vanish together into the deep southern erg as outcasts.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "A wild, luminous smile breaks across Chani's face as she remembers running barefoot over "
                            "cool night sand before the Jihad existed. For ten precious heartbeats, the desert feels "
                            "wide enough to hide two mortals."
                        ),
                        "next": "b2_a08_e14",
                    },
                    {
                        "text": (
                            "The hope fades swiftly from her blue-in-blue eyes as she shakes her head. Both of you "
                            "know the Qizarate priesthood and Korba's zealots would hunt the desert raw rather than "
                            "let their living god retire."
                        ),
                        "next": "b2_a08_e12",
                    },
                    {
                        "text": (
                            "In offering flight, you accidentally prove to Chani that your fear is real and immovable. "
                            "She touches your cheek gently, realizing that only an Atreides heir can release you from "
                            "the iron cage of this throne."
                        ),
                        "next": "b2_a08_e13",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Search the branching probability canyons for one narrow path where both Chani and her child survive.",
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
                            "You plunge through shimmering corridors of possible tomorrows until sweat beads your brow. "
                            "No clean survival exists; every alternative ends with Chani tortured in Tleilaxu cages, "
                            "leaving swift childbirth in Tabr the lone mercy left."
                        ),
                        "next": "b2_a08_e12",
                    },
                    {
                        "text": (
                            "A blinding seam of Navigator spice-gas cuts across your sight just beyond the birth-moon, "
                            "hurling you back into the dim cave gasping. Chani catches your shoulders, terrified by "
                            "the hollow blankness in your eyes."
                        ),
                        "next": "b2_a08_e14",
                    },
                    {
                        "text": (
                            "Deep beyond the bright corridor of Chani's labor, something vast and scaly uncoils across "
                            "three thousand years—a monstrous silhouette that does not belong to one child alone, "
                            "making your pulse stumble in sudden dread."
                        ),
                        "next": "b2_a08_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e05",
        "title": "The Princess Summoned Beyond the Seals",
        "prose": (
            "Escorted down the damp stone ramp of Sietch Tabr by two stern Fedaykin women, Princess Irulan stands "
            "framed against raw rock in pale ivory silk already smudged with cavern dust. Her golden hair gleams "
            "strangely bright beside Chani's severe desert kerchief. Irulan does not kneel, though her slender fingers "
            "clench tight around her satin hem. 'I am your wife before the Landsraad, Paul,' she says cleanly, 'and "
            "the Sisterhood will not permit a concubine's bloodline to shatter the Corrino compact unchallenged.'"
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Let Chani confront Irulan face to face while holding back every guard from intervening between them.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani steps within a hand's breadth of the Princess, promising in ice-cold Chakobsa that "
                            "Irulan will never bear an Atreides child. Irulan flinches beneath raw desert certainty "
                            "no palace training prepared her to meet."
                        ),
                        "next": "b2_a08_e13",
                    },
                    {
                        "text": (
                            "Stung by public humiliation in front of Fremen guards, Irulan retreats into glacial Corrino "
                            "arrogance. She reminds Chani sharply that histories are written by princesses, not "
                            "concubines—nearly provoking Chani's hand to her crysknife."
                        ),
                        "next": "b2_a08_e14",
                    },
                    {
                        "text": (
                            "Watching both women lock eyes beneath the rock ceiling, you see past their rival pride "
                            "to their shared captivity: two sharp minds trapped inside one Emperor's loveless dynasty, "
                            "fighting over a womb neither truly commands."
                        ),
                        "next": "b2_a08_e15",
                    },
                ],
            },
            {
                "text": "Tell Irulan plainly that she may take whatever lovers she wishes, provided she never conceives a royal claimant.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Color rushes into Irulan's pale cheeks before Bene Gesserit poise reclaims her mask. "
                            "Though the offer cuts her royal pride, she understands you are sparing her life in "
                            "exchange for immediate withdrawal from Chani's kitchen."
                        ),
                        "next": "b2_a08_e14",
                    },
                    {
                        "text": (
                            "Irulan laughs softly—a brittle, wounded sound echoing off stone—and warns you that "
                            "Reverend Mother Mohiam cares nothing for romantic comfort. Denied your seed, the "
                            "Sisterhood will simply seek sharper instruments than contraceptives."
                        ),
                        "next": "b2_a08_e15",
                    },
                    {
                        "text": (
                            "Chani watches Irulan's throat tighten at your cold dismissal and feels an unwelcome pang "
                            "of pity. A woman scorned so cleanly before witnesses does not grow tame; she grows "
                            "desperate enough to trust Tleilaxu whispers."
                        ),
                        "next": "b2_a08_e13",
                    },
                ],
            },
            {
                "text": "Offer Irulan one solemn pact: abandon the contraceptives and you will entrust our future child's chronicle to her.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Something human cracks behind Irulan's scholarly reserve at the mention of legacy rather "
                            "than blood-plots. She bows her golden head slowly, surrendering the last hidden phials "
                            "tucked beneath her sash."
                        ),
                        "next": "b2_a08_e15",
                    },
                    {
                        "text": (
                            "Chani snaps out a sharp protest, refusing to hand her unborn child's memory to the very "
                            "woman who poisoned her food. Irulan withdraws behind cool irony, noting how little "
                            "peace survives inside House Atreides."
                        ),
                        "next": "b2_a08_e13",
                    },
                    {
                        "text": (
                            "Even as Irulan accepts the chronicler's bargain, your prescient ear catches an eerie "
                            "echo years ahead: one day this proud Corrino princess will stand faithful guardian over "
                            "Chani's orphans when their parents are gone."
                        ),
                        "next": "b2_a08_e14",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch an unmistakable command beneath Irulan's heartbeat forcing her to name every co-conspirator in Arrakeen.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your low resonant cadence slices cleanly past her Sisterhood counter-conditioning. "
                            "Irulan gasps out the names of Edric's tank-chamber and a Face Dancer courier before "
                            "catching her breath in horrified silence."
                        ),
                        "next": "b2_a08_e13",
                    },
                    {
                        "text": (
                            "Trained on Wallach IX since childhood, Irulan locks her diaphragm against your pitch "
                            "and answers with a counter-inflection of fierce indignation. The brief sonic duel leaves "
                            "Chani staring coldly at Bene Gesserit sorcery."
                        ),
                        "next": "b2_a08_e15",
                    },
                    {
                        "text": (
                            "The Voice breaks her silence, yet tears spill unbidden down Irulan's face as she admits "
                            "she poisoned Chani partly to protect Paul himself from an heir's burden—a tangled grief "
                            "far harder to hate than simple treason."
                        ),
                        "next": "b2_a08_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e06",
        "title": "Echoes of the Firstborn Cradle",
        "prose": (
            "\"Grief is the sand that slips beneath every seal, yet from dry grief the desert draws its fiercest roots.\" "
            "— From the Sayings of Muad'Dib. Near Tabr's northern water-shrine hangs a tiny woven sling beside "
            "three silver water-rings—all that remains of your firstborn son Leto, slain in a Sardaukar raid twelve "
            "years ago. Chani touches the faded fringe with steady fingertips while ancestral memories of dead "
            "Atreides children press close behind your temples, demanding to know what price a second cradle will ask."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Stand beside Chani in wordless mourning and swear no Sardaukar or Sisterhood plot will touch a second child.",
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
                            "Chani leans her temple against your ribs, letting the quiet water-shrine hold twelve years "
                            "of unspoken sorrow. Her breath steadies into fierce resolve as grief transforms cleanly "
                            "into devotion to life."
                        ),
                        "next": "b2_a08_e14",
                    },
                    {
                        "text": (
                            "She pulls slightly away to search your face, reminding you softly that an Emperor's oath "
                            "already failed once when Sardaukar knives reached the southern sietches. Love alone never "
                            "outweighed history's cruelty."
                        ),
                        "next": "b2_a08_e15",
                    },
                    {
                        "text": (
                            "As your vow rings through the dark stone niche, an ancestral voice resembling Lady Jessica "
                            "whispers inside your skull that every sworn promise made to shield an Atreides heir only "
                            "forges a sharper destiny."
                        ),
                        "next": "b2_a08_e16",
                    },
                ],
            },
            {
                "text": "Remind Chani that the Jihad was born partly from our rage over this cradle and cannot bear fresh vengeance.",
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
                            "Chani lowers her fingers from the silver water-rings, acknowledging how bitter blood-debt "
                            "swallowed sixty-one billion strangers across distant stars. She vows this next child will "
                            "know desert stillness before imperial banners."
                        ),
                        "next": "b2_a08_e15",
                    },
                    {
                        "text": (
                            "Her eyes flash with sharp Fremen pride as she rejects your caution: wanting a living "
                            "child beside her hearth is not fanaticism, and she refuses to let galactic guilt sterilize "
                            "Sietch Tabr's hearth."
                        ),
                        "next": "b2_a08_e16",
                    },
                    {
                        "text": (
                            "Speaking of restraint beside your murdered son's rings reveals an ironic truth to both of "
                            "you: you preached mercy for billions off-world while secretly willing to burn empires if "
                            "anyone struck Chani."
                        ),
                        "next": "b2_a08_e14",
                    },
                ],
            },
            {
                "text": "Send a sealed courier to Caladan asking Lady Jessica for Bene Gesserit counsel on safeguarding a new pregnancy.",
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
                            "Chani nods grudgingly, remembering Jessica's fierce courage during the desert exile even "
                            "if Caladan feels an ocean away. A mother who survived the Water of Life knows perils "
                            "ordinary physicians miss."
                        ),
                        "next": "b2_a08_e16",
                    },
                    {
                        "text": (
                            "Chani shakes her head sharply, reminding you that Jessica chose Caladan's rain over "
                            "Arrakis and never healed Alia's pre-born solitude. Tabr's Sayyadinas, not distant ladies "
                            "of the Sisterhood, will guard her blood."
                        ),
                        "next": "b2_a08_e14",
                    },
                    {
                        "text": (
                            "Even as the courier seals the ridulian message tube, you realize Jessica's counsel will "
                            "arrive too late across Guild space—and worse, that the courier's passage alerts Wallach "
                            "IX that Irulan's drugs have failed."
                        ),
                        "next": "b2_a08_e15",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Quiet the clamoring ancestral dead to separate past grief from the unborn child's true horizon.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": (
                            "You breathe deeply through the roaring gallery of forebears until every grieving duke "
                            "and ancient mother falls silent. Clear-headed once more, you hold Chani without projecting "
                            "dead history onto living hope."
                        ),
                        "next": "b2_a08_e14",
                    },
                    {
                        "text": (
                            "Instead of retreating, a thousand ancestral voices surge forward in eerie fascination at "
                            "the high-spice conception ahead—recognizing the birth of another pre-born mind capable "
                            "of hearing their endless chorus."
                        ),
                        "next": "b2_a08_e16",
                    },
                    {
                        "text": (
                            "In the hushed pause between memories, a piercing intuition cuts through your chest: the "
                            "child conceived beneath this shrine will carry both your father's noble courage and a "
                            "ruthlessness no Atreides ever dared name."
                        ),
                        "next": "b2_a08_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e07",
        "title": "Stilgar's Judgment of the Poisoned Cup",
        "prose": (
            "Around the glowing charcoal brazier of Tabr's elders' hall, seven scarred Naibs sit cross-legged in "
            "heavy silence while spiced coffee thickens in brass pots. Rumors of Princess Irulan's contraceptive "
            "have already crept through the women's quarters like dry sand under a door. Stilgar sets down his tiny "
            "ceramic cup and meets your eyes squarely. 'My troop-leaders ask a plain desert question, Usul,' he says "
            "lowly. 'Does an Emperor forgive the hand that starves his sietch of children?'"
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Affirm Fremen water-law over court protocol and strip Irulan of every ceremonial honor inside Tabr.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Seven weathered palms strike the rock floor in fierce unison, restoring the old desert "
                            "kinship around the brazier. Stilgar exhales visibly relieved that imperial velvet has "
                            "not smothered Muad'Dib's honor."
                        ),
                        "next": "b2_a08_e15",
                    },
                    {
                        "text": (
                            "One younger Naib recently rich from Arrakeen spice contracts shifts uncomfortably, warning "
                            "that humiliating House Corrino's heir will rattle CHOAM shares before the next Guild "
                            "tribute ledger closes."
                        ),
                        "next": "b2_a08_e16",
                    },
                    {
                        "text": (
                            "Although the elders applaud your stern verdict, Stilgar lingers after the council disperses "
                            "to ask privately why the Princess still breathes—sensing a hidden calculation beneath "
                            "your sudden desert severity."
                        ),
                        "next": "b2_a08_e09",
                    },
                ],
            },
            {
                "text": "Command the Naibs to seal their tongues, explaining that an intact Corrino throne keeps ten thousand worlds pacified.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The elders bow with stiff obedience, respecting the strategic scale of an Imperium none "
                            "of them can fully map. Stilgar enforces strict silence across the cavern passages before "
                            "gossip reaches Arrakeen's plazas."
                        ),
                        "next": "b2_a08_e16",
                    },
                    {
                        "text": (
                            "Cold disappointment settles over the brazier like dead ash. Two veteran Fedaykin rise "
                            "without finishing their coffee, muttering that the desert taught them to kill poisoners "
                            "rather than negotiate over off-world ledgers."
                        ),
                        "next": "b2_a08_e09",
                    },
                    {
                        "text": (
                            "Stilgar obeys without argument, yet his lowered gaze reveals a painful realization: "
                            "every time you invoke ten thousand pacified worlds, you turn your oldest desert brothers "
                            "into quiet servants of bureaucracy."
                        ),
                        "next": "b2_a08_e15",
                    },
                ],
            },
            {
                "text": "Place Chani's household entirely under Tabr's women-guard and let Stilgar decree the penance owed by Irulan's retinue.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar's eyes brighten at the return of true Naib authority. He banishes Irulan's palace "
                            "servants back to Arrakeen and installs fiercely loyal Tabr elders over every hearth pot "
                            "and water-measure."
                        ),
                        "next": "b2_a08_e09",
                    },
                    {
                        "text": (
                            "A jealous rivalry flares almost immediately between Stilgar's stern desert stewards and "
                            "Alia's Qizarate attendants, proving how deeply temple bureaucracy has already wormed "
                            "its way into Tabr's corridors."
                        ),
                        "next": "b2_a08_e15",
                    },
                    {
                        "text": (
                            "By delegating judgment to Stilgar, you win the elders' gratitude while quietly freeing "
                            "Irulan from direct royal wrath—a subtle maneuver Stilgar sees through the instant the "
                            "door-curtain drops."
                        ),
                        "next": "b2_a08_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e08",
        "title": "The Midwives' Council of the Deep Erg",
        "prose": (
            "Three wrinkled Fremen Sayyadinas sit around Chani on woven reed mats inside Tabr's warm healing cave, "
            "pressing cool desert-calloused fingers along her pulse and throat. Crushed melange resin steams inside "
            "a hammered copper bowl between them, filling the stone vault with fierce cinnamon heat. The eldest "
            "midwife speaks bluntly: Sisterhood drugs still cling to Chani's blood. Only the ancient high-spice "
            "fertility regimen can scour them away swiftly—though its metabolic fire burns mothers down to the bone."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Honor Chani's right to choose the accelerated melange diet and place Tabr's purest desert stores at her command.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani lifts her chin with radiant, untamed courage, clasping the eldest Sayyadina's hand "
                            "to begin before sunset. Even Stilgar bows quietly before a desert daughter reclaiming "
                            "her blood from palace chemistry."
                        ),
                        "next": "b2_a08_e16",
                    },
                    {
                        "text": (
                            "The youngest midwife warns anxiously that Chani's long years in Arrakeen's humid palaces "
                            "have thinned her spice tolerance; rushing full desert dosage risks violent fever before "
                            "the first moon turns."
                        ),
                        "next": "b2_a08_e09",
                    },
                    {
                        "text": (
                            "Watching Chani accept the steaming bowl without hesitation, you feel the prescient cage "
                            "snap shut around your ribs: her own fierce desert freedom is now marching straight toward "
                            "the birth-chamber you dreaded."
                        ),
                        "next": "b2_a08_e10",
                    },
                ],
            },
            {
                "text": "Demand a gentler, paced detox supervised by Suk physicians so Chani's metabolism never approaches fatal saturation.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The Sayyadinas listen with reluctant patience as you argue for clean water balance and "
                            "measured tapering, buying precious weeks for Chani's body to flush Irulan's suppressants "
                            "without scorching her kidneys."
                        ),
                        "next": "b2_a08_e09",
                    },
                    {
                        "text": (
                            "Chani rejects off-world physicians with stinging scorn, reminding the whole cave what a "
                            "Suk doctor's diamond conditioning once cost your father on Arrakis. She will trust raw "
                            "melange over imperial needles."
                        ),
                        "next": "b2_a08_e10",
                    },
                    {
                        "text": (
                            "The elder midwife studies your taut face across the copper steam and whispers softly to "
                            "Stilgar that Muad'Dib fears the desert's fire far more than his desert mate does—a rumor "
                            "that soon travels Tabr."
                        ),
                        "next": "b2_a08_e16",
                    },
                ],
            },
            {
                "text": "Ask the Sayyadinas whether high-melange gestation awakens the unborn mind before birth as happened to Alia.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The three old women exchange solemn glances before confirming that heavy raw spice feeds "
                            "both body and waking spirit. Chani listens intently, refusing fear yet swearing to walk "
                            "carefully through every spice-dream."
                        ),
                        "next": "b2_a08_e10",
                    },
                    {
                        "text": (
                            "Chani bridles at the unspoken shadow of Alia's lonely childhood, insisting that ordinary "
                            "Fremen diet is no Water of Life overdose. Your warning sounds to her ears like another "
                            "delay dressed in mysticism."
                        ),
                        "next": "b2_a08_e16",
                    },
                    {
                        "text": (
                            "Even as the elder midwife dismisses the risk, a faint double heartbeat seems to echo "
                            "through the fragrant steam—warning you that the child born of this diet will wake far "
                            "older than any infant."
                        ),
                        "next": "b2_a08_e09",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Calibrate the raw spice blend by desert scent and moisture density to spare Chani's blood unnecessary shock.",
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
                            "You test the resin granules between thumb and finger, separating coarse pre-spice pockets "
                            "from pure golden bloom. The Sayyadinas murmur rare admiration as your desert craft "
                            "softens the regimen without slowing its purge."
                        ),
                        "next": "b2_a08_e16",
                    },
                    {
                        "text": (
                            "Chani catches your spice-dusted fingers with bittersweet humor, noting that even while "
                            "adjusting the recipe you keep shaving fractions off the dose. She quietly restores the "
                            "missing pinch before the bowl cools."
                        ),
                        "next": "b2_a08_e09",
                    },
                    {
                        "text": (
                            "Inhaling the purified melange vapor triggers a blinding micro-vision of an infant opening "
                            "indigo eyes already crowded with millennia—proving your careful spice craft still leads "
                            "into uncharted abysses."
                        ),
                        "next": "b2_a08_e10",
                    },
                ],
            },
        ],
    },
    # ------------------------------------------------------------------
    # TIER 2 (e09..e16): The Melange Fertility Diet & Sietch Reckoning
    # ------------------------------------------------------------------
    {
        "id": "b2_a08_e09",
        "title": "The Amber Paste of the Old Diet",
        "prose": (
            "\"The desert gives nothing softly; even life must be eaten hot with spice and endurance.\" "
            "— Manual of Sietch Midwifery, Tabr Edition. Steam rises thick with cinnamon and desert-hare fat from "
            "the wooden bowl resting in Chani's palms. Every ration from Arrakeen has been banished; here stands the "
            "fierce ancestral fertility diet of the deep erg, heavy with raw unrefined melange. Chani eats calmly while "
            "her indigo eyes brighten to luminous cobalt, daring you to look away from the fire returning to her veins."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Eat from the same spiced bowl beside Chani so neither body nor prescient dream walks alone tonight.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The fiery melange paste floods your throat with old desert vigor while Chani smiles with "
                            "wild tenderness across the lamp-lit rug. For one luminous night, you are simply Usul and "
                            "Sihaya sharing bread under rock."
                        ),
                        "next": "b2_a08_e17",
                    },
                    {
                        "text": (
                            "Raw unrefined spice strikes your hyper-sensitized nervous system far harder than Chani's, "
                            "hurling fractured time-splinters behind your eyelids before the bowl is half empty. She "
                            "catches your trembling cup in sudden alarm."
                        ),
                        "next": "b2_a08_e18",
                    },
                    {
                        "text": (
                            "Sharing her spice-saturated meal binds your dreams together until midnight—when you wake "
                            "chilled by the certainty that her accelerated metabolism is already racing twice as fast "
                            "as any ordinary mother's."
                        ),
                        "next": "b2_a08_e19",
                    },
                ],
            },
            {
                "text": "Keep a disciplined water-measure ready and chart Chani's pulse every watch like a battle-watch officer.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your steady vigilance catches a sharp nocturnal dehydration spike before it can weaken "
                            "her. Stilgar quietly praises your discipline, sending fresh cool cistern water wrapped "
                            "in damp woven cloth."
                        ),
                        "next": "b2_a08_e18",
                    },
                    {
                        "text": (
                            "Chani pushes your measuring stylus aside in brisk irritation, telling you she is a "
                            "Fremen woman reclaiming her desert blood, not an exotic palace specimen to be cataloged "
                            "by anxious courtiers."
                        ),
                        "next": "b2_a08_e19",
                    },
                    {
                        "text": (
                            "Every clinical number you ink onto your slate confirms the same cruel arithmetic: the "
                            "melange diet clears Irulan's suppressant in half the expected days, accelerating the "
                            "clock you longed to slow."
                        ),
                        "next": "b2_a08_e17",
                    },
                ],
            },
            {
                "text": "Ask Stilgar to summon desert singers so the sietch celebrates Chani's return to the old nourishment openly.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Low baliset chords and ancient desert chants roll through Tabr's central cavern, lifting "
                            "spirits dulled by imperial politics. Chani dances three fierce steps beside the hearth, "
                            "her laughter echoing like wind over dunes."
                        ),
                        "next": "b2_a08_e19",
                    },
                    {
                        "text": (
                            "Open celebration carries straight out past the moisture seals through Qizarate messengers "
                            "within a day. Soon Arrakeen's bazaars buzz with dangerous rumors that Muad'Dib's concubine "
                            "defies the Corrino throne."
                        ),
                        "next": "b2_a08_e17",
                    },
                    {
                        "text": (
                            "Amid the joyous ululations of Tabr's women, you catch Irulan watching silently from a "
                            "shadowed arch—realizing too late that public triumph deepens the Princess's humiliation "
                            "into quiet despair."
                        ),
                        "next": "b2_a08_e18",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Balance the raw spice heat with deep-erg salt-root herbs known only to grandfather worm-riders.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Crushing pale desert salt-root into the amber paste tames its bitter metabolic sting while "
                            "preserving its deep cleansing strength. Chani drinks cleanly to the bottom, her breathing "
                            "deep and unshaken through the night."
                        ),
                        "next": "b2_a08_e17",
                    },
                    {
                        "text": (
                            "Stilgar frowns slightly at the rare root, remarking that worm-riders chew it before "
                            "enduring forty-hour storms—not inside a bridal chamber. Even desert lore bends awkwardly "
                            "around an Emperor's desperate tenderness."
                        ),
                        "next": "b2_a08_e19",
                    },
                    {
                        "text": (
                            "The desert root steadies Chani's pulse, yet as you wash your hands afterward, the raw "
                            "scent of sandtrout water-lock rises from the mortar—a sudden eerie premonition of flesh "
                            "that drinks desert salt forever."
                        ),
                        "next": "b2_a08_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e10",
        "title": "Irulan's Ledger of Unborn Dynasties",
        "prose": (
            "Inside a bare stone chamber carved off Tabr's western gallery, Princess Irulan sits erect beside a single "
            "dim glowglobe, scratching tidy imperial shorthand onto translucent ridulian crystal sheets. Placed under "
            "Stilgar's quiet watch, she has turned back to her craft as historian—yet as you step past the hanging "
            "rug, she slides one loose leaf across the rock table. It charts the Sisterhood's ninety-generation genetic "
            "ledger, proving Wallach IX still covets an Atreides heir no matter who bears it."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Burn the breeding chart over the brazier and tell Irulan the Sisterhood's bloodline tyranny died at Arrakeen.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Blue flame curls swiftly across the crystal leaf while Irulan watches without flinching. "
                            "She acknowledges your defiance with a faint rueful nod, warning only that ashes do not "
                            "erase Reverend Mother Mohiam's memory."
                        ),
                        "next": "b2_a08_e18",
                    },
                    {
                        "text": (
                            "Irulan stiffens indignantly, reminding you that every Bene Gesserit breeding plan aimed "
                            "to stabilize humanity against wild chaos—the very storm your Jihad loosed across sixty-one "
                            "billion graves."
                        ),
                        "next": "b2_a08_e19",
                    },
                    {
                        "text": (
                            "As the parchment blackens, you catch a grim irony curling in the smoke: you curse the "
                            "Sisterhood's breeding tables while prescience whispers of a far longer genetic harvest "
                            "waiting three millennia ahead."
                        ),
                        "next": "b2_a08_e20",
                    },
                ],
            },
            {
                "text": "Study the genetic tables alongside Irulan to learn which Wallach IX proctors still hunt your bloodline.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Surprised by your measured interest, Irulan annotates three hidden Sisterhood factions "
                            "maneuvering around CHOAM and the Guild. For one rare hour, rival spouses speak like "
                            "sharp-eyed strategists sharing one cold map."
                        ),
                        "next": "b2_a08_e19",
                    },
                    {
                        "text": (
                            "Irulan slips subtly from briefing into pleading, arguing that mating a future Atreides "
                            "child with House Corrino would spare the Imperium civil collapse. Your jaw hardens at "
                            "how smoothly Sisterhood duty reshapes confession."
                        ),
                        "next": "b2_a08_e20",
                    },
                    {
                        "text": (
                            "Halfway down the ink margins, you spot an annotation in Lady Jessica's unmistakable cipher "
                            "style—reminding you painfully that your own mother once stood inside this same cold "
                            "architecture of planned wombs."
                        ),
                        "next": "b2_a08_e18",
                    },
                ],
            },
            {
                "text": "Ask Irulan gently whether she ever wanted a child of her own beyond Mohiam's dynastic orders.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Her stylus pauses mid-stroke, and for a fragile heartbeat the cool princess vanishes into "
                            "a lonely woman trapped in a loveless crown. Quietly she admits she dreaded growing old "
                            "as nothing more than a footnote."
                        ),
                        "next": "b2_a08_e20",
                    },
                    {
                        "text": (
                            "Irulan snaps the crystal folio shut, wounded by pity she never requested. She tells you "
                            "sharply that the man who refused her bed for twelve years holds no right to inspect "
                            "her private sorrows."
                        ),
                        "next": "b2_a08_e18",
                    },
                    {
                        "text": (
                            "Though she hides her face behind austere pride, the sudden tremor in her wrists confirms "
                            "her loyalty to the conspiracy is already fracturing—cracking open a narrow future where "
                            "she chooses conscience over Wallach IX."
                        ),
                        "next": "b2_a08_e19",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Compare Irulan's breeding chart against ancient Sisterhood memories to locate the hidden blind spot.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": (
                            "Ancestral Bene Gesserit archives unfold effortlessly behind your brow, exposing a wild "
                            "recessive thread the Sisterhood never bred for: blood that could one day vanish entirely "
                            "from every oracle's sight."
                        ),
                        "next": "b2_a08_e18",
                    },
                    {
                        "text": (
                            "Irulan recoils from the sudden uncanny cadence of Reverend Mothers echoing through your "
                            "male voice. She clutches her crystal ledger tightly, terrified by the Kwisatz Haderach's "
                            "reach into secrets meant for women alone."
                        ),
                        "next": "b2_a08_e20",
                    },
                    {
                        "text": (
                            "Inspecting the ninety-generation web reveals an unbearable twist: the Sisterhood bred "
                            "for a controllable prophet, yet what waits along your bloodline requires shattering "
                            "control altogether to save mankind from extinction."
                        ),
                        "next": "b2_a08_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e11",
        "title": "Alia's Shiver Across the Spice-Web",
        "prose": (
            "Alia steps out of an ornithopter escort tunnel into Sietch Tabr smelling faintly of Arrakeen temple "
            "incense and hot ozone. Sixteen years old yet carrying the watchful stillness of ancient Reverend "
            "Mothers, she clasps Chani's spice-warmed wrist in greeting—and abruptly freezes. Her pale pupils dilate "
            "wide beneath the dim cavern lamp. Pulling you aside past a woven water-curtain, Alia whispers through "
            "tight teeth: 'The raw melange diet is waking the blood already, Paul. Whatever she conceives will not "
            "sleep in the womb.'"
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_chani",
        "options": [
            {
                "text": "Hold Alia's trembling shoulders and promise that no child born in Tabr will face Other Memory alone as she did.",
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
                            "Alia leans briefly against your chest, shedding the bronze majesty of St. Alia of the "
                            "Knife to become a frightened younger sister. Warmth returns to her fingers as she agrees "
                            "to watch over Chani gently."
                        ),
                        "next": "b2_a08_e19",
                    },
                    {
                        "text": (
                            "A bitter laugh escapes her throat before she steps free of your embrace. She reminds you "
                            "softly that even two loving brothers cannot stand guard inside another mind when "
                            "billion-voiced ancestors hammer at the door."
                        ),
                        "next": "b2_a08_e20",
                    },
                    {
                        "text": (
                            "As you comfort her, an unsettling chill brushes your awareness: beneath Alia's genuine "
                            "fear for your unborn heir lurks a darker, greedy curiosity from one buried ancestral voice "
                            "already testing her walls."
                        ),
                        "next": "b2_a08_e21",
                    },
                ],
            },
            {
                "text": "Order Alia not to frighten Chani with Abomination warnings while the fertility diet runs its course.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia bows her head with disciplined grace, concealing her dread behind serene temple "
                            "poise. When she rejoins Chani beside the brazier, her blessing carries only calm desert "
                            "warmth and quiet strength."
                        ),
                        "next": "b2_a08_e20",
                    },
                    {
                        "text": (
                            "Resentment flashes sharp across Alia's eyes at being silenced like an inconvenient oracle "
                            "whenever her truth threatens your fragile peace. She warns you that hiding pre-born peril "
                            "never softened its bite."
                        ),
                        "next": "b2_a08_e21",
                    },
                    {
                        "text": (
                            "Chani reads the abrupt shift in Alia's posture from ten paces away and guesses immediately "
                            "that brother and sister are keeping secrets about her womb—deepening her fierce determination "
                            "to trust desert law alone."
                        ),
                        "next": "b2_a08_e19",
                    },
                ],
            },
            {
                "text": "Ask Alia to stay inside Sietch Tabr away from her Qizarate temple and anchor herself beside Chani's hearth.",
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
                            "Something hungry and weary softens in Alia's gaze at the thought of escaping incense-choked "
                            "crowds and kneeling priests. Tabr's dry air and plain water-discipline offer steadier "
                            "ground than marble altars."
                        ),
                        "next": "b2_a08_e21",
                    },
                    {
                        "text": (
                            "Alia shakes her head firmly, noting that leaving Arrakeen's Temple empty lets Korba and "
                            "radical Qizarate clerics preach unchecked. Someone must hold the roaring beast of empire "
                            "while you shelter in the caves."
                        ),
                        "next": "b2_a08_e19",
                    },
                    {
                        "text": (
                            "Even as Alia lingers one extra evening in Tabr, her eyes keep drifting back toward the "
                            "ornithopter docks—showing you she has grown half-addicted to the intoxicating roar of "
                            "her own worshipers."
                        ),
                        "next": "b2_a08_e20",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Reach gently into the shared ancestral threshold beside Alia to test what stirs in Chani's blood.",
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
                            "Joining awareness for three breathless heartbeats, you and Alia sense a luminous, unyielding "
                            "vitality gathering within the spice-warmed womb—pre-born indeed, yet forged with a fierce "
                            "desert harmony neither of you expected."
                        ),
                        "next": "b2_a08_e19",
                    },
                    {
                        "text": (
                            "The shared trance backfires violently as Baron Harkonnen's coarse phantom laughter brushes "
                            "past Alia's inner edge. Both of you wrench back gasping, haunted by how thin the glass "
                            "holding back Abomination remains."
                        ),
                        "next": "b2_a08_e21",
                    },
                    {
                        "text": (
                            "Through Alia's sharper spice resonance you feel a startling double ripple—not one single "
                            "pulse answering the melange fire, though your stubborn prescient mind still refuses to "
                            "name what that second shadow signifies."
                        ),
                        "next": "b2_a08_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e12",
        "title": "Water-Debt of the Greening Canals",
        "prose": (
            "Above Sietch Tabr's upper windtrap ledge, cool twilight pours over a horizon no longer purely ochre. "
            "Thin dark bands of irrigated grasses and young date-palms creep outward from Arrakeen's southern qanats, "
            "stealing dry mileage from the Great Erg year by year. Stilgar rests one gnarled palm on the rock parapet "
            "while Chani draws her desert hood tighter against the damp evening breeze. 'My father Liet dreamed of "
            "paradise,' Chani says softly, 'yet every new canal drives Shai-Hulud farther south.'"
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Order the southern qanat sluices slowed so a wild deep-erg sanctuary remains untouched for giant sandworms.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani breathes deeply with quiet gratitude while Stilgar nods toward the far amber dunes. "
                            "Preserving the deep desert keeps both Maker and Fremen spirit alive instead of drowning "
                            "them beneath lush suburban gardens."
                        ),
                        "next": "b2_a08_e20",
                    },
                    {
                        "text": (
                            "Stilgar warns reluctantly that younger sietches already depend on orchard yields and "
                            "canal-water stipends. Restricting irrigation now will look like Muad'Dib breaking Liet-Kynes's "
                            "sacred promise of a green Arrakis."
                        ),
                        "next": "b2_a08_e21",
                    },
                    {
                        "text": (
                            "As you decree a dry worm-preserve south of Tabr, a chilling glimpse flashes across your "
                            "mind: three thousand years hence, a single walled Sareer will hold the last sand left "
                            "on a green planet."
                        ),
                        "next": "b2_a08_e22",
                    },
                ],
            },
            {
                "text": "Keep Kynes's planetary greening moving forward, trusting desert ecology to adapt around our imperial canals.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar accepts your fidelity to Kynes's ancient covenant, pointing toward twinkling "
                            "settlement lanterns where Fremen children now swim in shaded basins without ever fearing "
                            "thirst's dry knife."
                        ),
                        "next": "b2_a08_e21",
                    },
                    {
                        "text": (
                            "Chani's jaw tightens as she stares at the encroaching palms. Water-fat settlers forget "
                            "the stillsuit, forget the desert's harsh clarity, and choke the very spice-cycle that "
                            "raised House Atreides to the stars."
                        ),
                        "next": "b2_a08_e22",
                    },
                    {
                        "text": (
                            "Even while defending paradise, your Mentat calculus tallies the grim endgame: kill the "
                            "sandworms with green rain and melange vanishes forever—handing every future empire "
                            "over to whoever hoards the last desert."
                        ),
                        "next": "b2_a08_e20",
                    },
                ],
            },
            {
                "text": "Tell Chani and Stilgar frankly that paradise carries a hidden poison no prophet can separate from water.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Silence settles gracefully across the windtrap ledge as both Fremen absorb the paradox "
                            "of achieved dreams. Stilgar murmurs an old desert proverb: the oasis always forgets the "
                            "value of the well."
                        ),
                        "next": "b2_a08_e22",
                    },
                    {
                        "text": (
                            "Stilgar frowns uneasily at your darkening tone, asking why Muad'Dib speaks of doom when "
                            "his banners fly unchallenged from Caladan to Kaitain. Despair sounds unnatural on a "
                            "messiah's tongue."
                        ),
                        "next": "b2_a08_e20",
                    },
                    {
                        "text": (
                            "Chani slips her warm palm inside yours along the cold stone parapet, realizing that "
                            "the greening dunes are merely the smallest shadow inside a far vaster horror gathering "
                            "behind your eyes."
                        ),
                        "next": "b2_a08_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e13",
        "title": "The Ghola's Quiet Observation",
        "prose": (
            "Hayt pauses beside a carved sandstone arch outside Chani's healing alcove, the faceted steel lenses of his "
            "Tleilaxu eyes clicking softly as they adjust to the low lamp-light. He smells the sharp raw cinnamon of "
            "the fertility diet drifting through the woven curtain and tilts his dark head with eerie Mentat-Zensunni "
            "stillness. 'A curious paradox, my Lord,' the ghola murmurs in Duncan Idaho's remembered cadence. 'You "
            "permitted an enemy's poison to delay a grief you foresaw—yet now complain that destiny wears your own chains.'"
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_duncan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Acknowledge Hayt's Zensunni barb and admit that clinging to prescient foresight made you complicit in Irulan's delay.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Something startlingly warm—almost the old swordmaster's fierce loyalty—flickers behind "
                            "Hayt's metallic eyes. He bows his head gravely, remarking that only a mind willing to "
                            "face its own snare can ever step outside it."
                        ),
                        "next": "b2_a08_e21",
                    },
                    {
                        "text": (
                            "Hayt presses his Mentat logic ruthlessly further, asking whether your sudden candor "
                            "actually changes what waits beyond Chani's pregnancy or merely dresses surrender in "
                            "humble philosophy."
                        ),
                        "next": "b2_a08_e22",
                    },
                    {
                        "text": (
                            "As Hayt withdraws silently down the arched corridor, you realize the Tleilaxu built this "
                            "ghola specifically to probe your guilt over Chani—turning Duncan's old voice into an "
                            "ethical scalpel aimed at your will."
                        ),
                        "next": "b2_a08_e23",
                    },
                ],
            },
            {
                "text": "Remind the ghola sharply that no creature grown in a Tleilaxu flesh-vat understands mortal love or sacrifice.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt absorbs the blow without flinching, his shoulders squaring with involuntary "
                            "Caladan swordmaster pride. Even his engineered detachment recoils quietly from being "
                            "dismissed as mere Bene Tleilax merchandise."
                        ),
                        "next": "b2_a08_e22",
                    },
                    {
                        "text": (
                            "Chani pushes aside the woven curtain behind you, frowning sharply at your cruelty toward "
                            "a man wearing Duncan's face. Harshness toward a ghola does not silence the truth inside "
                            "his unwelcome question."
                        ),
                        "next": "b2_a08_e23",
                    },
                    {
                        "text": (
                            "Before bowing away, Hayt asks softly why you flinch whenever anyone mentions flesh-vats—as "
                            "though a darker bargain offering to resurrect Chani already waits somewhere down your "
                            "foreseen corridor."
                        ),
                        "next": "b2_a08_e21",
                    },
                ],
            },
            {
                "text": "Ask Hayt to compute what happens to House Atreides if you refuse the throne's foreseen future altogether.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt's silver pupils glaze into Mentat projection for seven silent heartbeats before he "
                            "answers cleanly: without an Atreides heir, the Qizarate fractures into warring planetary "
                            "cults within a single generation."
                        ),
                        "next": "b2_a08_e23",
                    },
                    {
                        "text": (
                            "The ghola declines to run the projection, observing dryly that asking a Mentat to solve "
                            "a prophet's terror merely trades one deterministic prison for another made of numbers."
                        ),
                        "next": "b2_a08_e21",
                    },
                    {
                        "text": (
                            "In studying Hayt's unblinking steel gaze during the calculation, you catch a tiny spasm "
                            "around his left temple—proof that buried Tleilaxu conditioning stirs whenever your "
                            "vulnerability over Chani shows."
                        ),
                        "next": "b2_a08_e22",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the tangled nexus around Hayt to see whether his counsel serves Scytale or the buried Duncan.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Beneath the cloudy Tleilaxu web you glimpse an astonishing flash of steel and blood "
                            "inside a birth-chamber: the buried Duncan waking in agony to shatter his masters' "
                            "compulsion out of fierce loyalty."
                        ),
                        "next": "b2_a08_e21",
                    },
                    {
                        "text": (
                            "Navigator Edric's thick spice-fog slams down across the ghola's future lines, leaving "
                            "your head throbbing with blinding glare. Hayt catches your elbow gently, asking what "
                            "sharp shadow just crossed your brow."
                        ),
                        "next": "b2_a08_e23",
                    },
                    {
                        "text": (
                            "Searching Hayt's timeline reveals an eerie inversion: he is not one single thread in "
                            "your life, but the first link in a chain of countless Duncans stretching across three "
                            "thousand years of tyranny."
                        ),
                        "next": "b2_a08_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e14",
        "title": "The Night-Fever of Spice-Saturation",
        "prose": (
            "Three weeks into the high-melange regimen, Chani wakes drenched in sharp cinnamon-scented sweat inside "
            "your dim curtained alcove. Her bare wrist hammers against your palm at nearly twice mortal pulse while "
            "her blue-within-blue gaze tracks wild phantoms across the sandstone ceiling. Outside, Tabr sleeps behind "
            "humming moisture traps. Every shudder through her slender ribs proves the raw spice is burning away the "
            "last of Irulan's drugs—and pushing her desert body perilously close to metabolic collapse."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Weirding",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Cool her throat with damp cistern cloth and stay awake guiding her breath through every fevered spice-wave.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani grips your wrist fiercely until the trembling ebbs beneath steady water-cooled "
                            "breathing. Before dawn she sleeps deeply against your shoulder, her pulse settling into "
                            "a hot, stubborn desert rhythm."
                        ),
                        "next": "b2_a08_e22",
                    },
                    {
                        "text": (
                            "Hours pass without breaking the flush until Harah slips inside with bitter desert tea "
                            "and scolds you quietly for refusing to wake the Sayyadinas sooner. Love makes even an "
                            "Emperor jealous over a sickbed."
                        ),
                        "next": "b2_a08_e23",
                    },
                    {
                        "text": (
                            "In the fever's quiet crest, Chani whispers incoherently of bright twin lamps burning "
                            "behind closed lids—words she cannot recall at morning, yet ones that chill your marrow "
                            "all the same."
                        ),
                        "next": "b2_a08_e24",
                    },
                ],
            },
            {
                "text": "Summon Alia immediately to share her Bene Gesserit metabolic control and ease the spice-storm tearing Chani's nerves.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia glides in barefoot and presses calm, cool fingertips against Chani's temples, "
                            "whispering soothing prana rhythms learned before birth. Within minutes the harsh fever "
                            "breaks into peaceful, healing sleep."
                        ),
                        "next": "b2_a08_e23",
                    },
                    {
                        "text": (
                            "Chani flinches awake at Alia's touch, startled by the eerie adult stillness behind the "
                            "girl's young eyes. Though the fever subsides, Chani afterwards asks you quietly to keep "
                            "temple mysteries away from her bed."
                        ),
                        "next": "b2_a08_e24",
                    },
                    {
                        "text": (
                            "Leaving the alcove, Alia looks pale and shaken, confessing that Chani's fevered spice "
                            "blood sang out across the ancestral corridor like a brass bell—drawing hungry notice "
                            "from every voice inside her head."
                        ),
                        "next": "b2_a08_e22",
                    },
                ],
            },
            {
                "text": "Beg Chani to suspend the accelerated melange bowls for ten days so her heart can recover before trying further.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Exhausted by the shivering climb of her pulse, Chani nods once against your collar and "
                            "accepts diluted spice-broth until the next morning watch, letting her fierce body catch "
                            "one mercy of breath."
                        ),
                        "next": "b2_a08_e24",
                    },
                    {
                        "text": (
                            "Even soaked in fever sweat, Chani pushes herself upright on shaking elbows and refuses "
                            "flatly: pausing now wastes three hard weeks of desert purge and invites Irulan's shadows "
                            "back into her blood."
                        ),
                        "next": "b2_a08_e22",
                    },
                    {
                        "text": (
                            "When morning arrives and her skin cools cleanly on its own, Chani smiles gently at your "
                            "raw dread—seeing at last that the mighty Kwisatz Haderach is powerless against ordinary "
                            "human terror of losing his wife."
                        ),
                        "next": "b2_a08_e23",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Apply delicate prana-bindu nerve pacing along Chani's collar and wrists to slow her racing metabolism safely.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Matching your heartbeat deliberately to hers, your prana-bindu pressure points draw down "
                            "her raging pulse beat by measured beat. Chani sighs in deep relief as the wild spice-burn "
                            "turns steady and nourishing."
                        ),
                        "next": "b2_a08_e22",
                    },
                    {
                        "text": (
                            "Your weirding touch checks the trembling, yet Chani whispers through dry lips that she "
                            "feels like clay reshaped by Sisterhood hands—reminding you how fiercely Fremen guard "
                            "their bodies against Bene Gesserit mastery."
                        ),
                        "next": "b2_a08_e24",
                    },
                    {
                        "text": (
                            "Reading her cellular cadence through prana-bindu focus reveals a startling biological "
                            "fact: her accelerated system is already feeding rapid embryonic growth—far earlier and "
                            "heavier than any ordinary physician predicted."
                        ),
                        "next": "b2_a08_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e15",
        "title": "The Tleilaxu Whisper in the Bazaar Shadow",
        "prose": (
            "At Tabr's outer trade lock, Stilgar's guards seize a dusty spice-peddler bearing no weapon—only a thumb-sized "
            "porcelain tube sealed in colorless wax. Inside lies a single strip of plaz-paper carrying no signature, "
            "yet its crisp clinical prose smells unmistakably of Bene Tleilax arrogance: should an accelerated melange "
            "pregnancy claim a beloved desert consort, axolotl flesh-tanks can return her warm and breathing for a "
            "modest imperial concession. Stilgar's knuckles turn bone-white around his crysknife."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Crush the porcelain tube beneath your desert boot and warn Stilgar never to speak of Tleilaxu resurrection near Chani.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "White porcelain snaps cleanly into powder across the rock threshold while Stilgar spits "
                            "in fierce Fremen contempt for dirty flesh-merchants. Your swift rejection hardens Tabr's "
                            "outer perimeter against every off-world courier."
                        ),
                        "next": "b2_a08_e23",
                    },
                    {
                        "text": (
                            "Before the guards drag the peddler into the cistern cells, his face shifts subtly for "
                            "half a blink—revealing a Face Dancer mocking your anger with the certainty that grief "
                            "will make you bargain later."
                        ),
                        "next": "b2_a08_e24",
                    },
                    {
                        "text": (
                            "Even as powder clings to your boot sole, a shameful private pulse leaps inside your "
                            "chest: for half a horrifying second, you wondered whether a reborn Chani could ever "
                            "feel warm in your arms again."
                        ),
                        "next": "b2_a08_e17",
                    },
                ],
            },
            {
                "text": "Question the captured messenger quietly to learn how the Tleilaxu already knew of Chani's fertility regimen.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Careful interrogation exposes an Arrakeen spice-merchant bribing water-haulers near "
                            "Tabr's northern approach. Plugging the leak cuts off Scytale's eyes while confirming "
                            "how tightly the conspiracy circles your desert refuge."
                        ),
                        "next": "b2_a08_e24",
                    },
                    {
                        "text": (
                            "The messenger bites a hidden capsule behind his molar the instant you mention Scytale's "
                            "name, collapsing stiffly on the stone floor. Stilgar curses bitterly at losing both "
                            "informant and clean water."
                        ),
                        "next": "b2_a08_e17",
                    },
                    {
                        "text": (
                            "Stilgar watches your prolonged questioning with stony unease, wondering silently whether "
                            "the Emperor sought intelligence on leaks—or secretly wanted to know the exact price "
                            "Bene Tleilax demanded for a ghola wife."
                        ),
                        "next": "b2_a08_e23",
                    },
                ],
            },
            {
                "text": "Send back an empty porcelain tube packed with Tabr desert sand as Muad'Dib's sole reply to the Bene Tleilax.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar releases a short barking laugh at the stark Fremen threat, sealing the coarse "
                            "amber grit inside the cylinder himself. Every desert guard on the perimeter catches "
                            "the message and checks his crysknife."
                        ),
                        "next": "b2_a08_e17",
                    },
                    {
                        "text": (
                            "Taunting Tleilaxu masters only sharpens their patience; days later, scouts report Guild "
                            "shuttles landing twice as many veiled agents around Arrakeen's slums to prepare their "
                            "final move against your throne."
                        ),
                        "next": "b2_a08_e23",
                    },
                    {
                        "text": (
                            "Defiant desert theatrics satisfy Stilgar's honor, yet you know perfectly well that "
                            "Scytale reads your proud gesture as confirmation: Chani is indeed carrying your child, "
                            "and the countdown has begun."
                        ),
                        "next": "b2_a08_e24",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the Tleilaxu bargain's hidden timeline to witness what becomes of an Emperor who buys a ghola Chani.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": (
                            "You stare down that tempting branch until nausea turns your stomach: a hollow puppet "
                            "throne surrendering CHOAM and Arrakis to Bene Tleilax masters while a bewildered ghola "
                            "Chani weeps over memories she never lived."
                        ),
                        "next": "b2_a08_e23",
                    },
                    {
                        "text": (
                            "Even knowing the bargain is poison, the vision shows one brief sunlit terrace on "
                            "distant Tupile where her laugh rings clear again—wounding your resolve far worse than "
                            "any assassin's blade could."
                        ),
                        "next": "b2_a08_e17",
                    },
                    {
                        "text": (
                            "Rejecting the ghola lure clears the mist further down the century—exposing why the "
                            "Tleilaxu truly fear your bloodline: only an unbought Atreides heir can survive the "
                            "vast ecological storm coming."
                        ),
                        "next": "b2_a08_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e16",
        "title": "Blood-Test in the Quiet Cistern",
        "prose": (
            "Deep beneath Sietch Tabr's central rock ribs, the vast catchbasin gleams dark blue under soft floating "
            "glowglobes, every water-drop echoing like a slow bell. Beside the narrow stone pier, Harah washes a "
            "tiny crystal lancet clean and rises with solemn desert grace. Chani stands barefoot on the cool rim, "
            "her face glowing with fierce triumph as she presses your palm gently over her flat belly. 'The poison "
            "is dead, Usul,' she whispers cleanly. 'Our child lives inside me.'"
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Lift Chani off her feet beside the sacred water and proclaim this hour blessed above every imperial victory.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani laughs aloud—a clear silver ring bouncing across the dark cistern water—while "
                            "Harah wipes an unaccustomed tear from her dry cheek. For one bright heartbeat, mortal "
                            "joy outshines every gloomy prophecy."
                        ),
                        "next": "b2_a08_e24",
                    },
                    {
                        "text": (
                            "As your joyful shout fades across the water vault, Harah murmurs anxiously that the "
                            "fetal cadence already races faster than normal—demanding relentless spice-nutrients "
                            "that will tax Chani's strength mercilessly."
                        ),
                        "next": "b2_a08_e17",
                    },
                    {
                        "text": (
                            "Holding Chani tight above the dark pool, you see your own reflection split weirdly on "
                            "the ripples—reminding you that the very heartbeat you celebrate starts the final "
                            "countdown of her life."
                        ),
                        "next": "b2_a08_e18",
                    },
                ],
            },
            {
                "text": "Swear Stilgar and Harah to absolute secrecy so neither Arrakeen priests nor Wallach IX learn of the conception.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar touches water to his brow in unbreakable sietch oath, sealing Tabr's inner "
                            "tunnels against every courier and Qizarate spy. Chani gains months of quiet shelter "
                            "beneath solid stone."
                        ),
                        "next": "b2_a08_e17",
                    },
                    {
                        "text": (
                            "Chani stiffens slightly inside your arms, proud enough to resent hiding her rightful "
                            "heir like stolen contraband while Irulan walks the halls in silk. Still, she yields "
                            "for the unborn child's safety."
                        ),
                        "next": "b2_a08_e18",
                    },
                    {
                        "text": (
                            "Even as the cistern guards lock the bronze sluice doors, you sense how fragile secrecy "
                            "is when Guild Navigators read ripples in time itself: concealment hides the room, "
                            "never the destiny."
                        ),
                        "next": "b2_a08_e24",
                    },
                ],
            },
            {
                "text": "Kneel quietly beside the water-rim and ask Harah what unusual signs her desert lancet revealed in Chani's blood.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Harah speaks with sober honesty: raw melange has accelerated gestation to blazing speed "
                            "and awakened rare metabolic heat. Chani listens without flinching, proud that her child "
                            "drinks desert fire before birth."
                        ),
                        "next": "b2_a08_e18",
                    },
                    {
                        "text": (
                            "Stilgar shifts uneasily near the archway, murmuring that probing the Maker's gifts with "
                            "dark foreboding brings bad luck upon a birth-house. He urges you to celebrate instead "
                            "of searching for doom."
                        ),
                        "next": "b2_a08_e24",
                    },
                    {
                        "text": (
                            "Staring into the crimson drop dissolving through the cistern bowl, a sudden blinding "
                            "crack splits your prescient horizon—dragging your mind far beyond Chani's labor into "
                            "three thousand years of unimaginable terror."
                        ),
                        "next": "b2_a08_e17",
                    },
                ],
            },
        ],
    },
    # ------------------------------------------------------------------
    # TIER 3 (e17..e24): Paul's Recoil from the 3,500-Year Golden Path
    # ------------------------------------------------------------------
    {
        "id": "b2_a08_e17",
        "title": "The First Crack in Time's Horizon",
        "prose": (
            "\"To see the trap waiting three thousand years down the road is to learn why sane men pray for blindness.\" "
            "— Attributed to Muad'Dib, Apocrypha of Sietch Tabr. Alone in a high wind-carved cleft above Tabr at "
            "violet twilight, you inhale raw spice-essence searching desperately for one thread that keeps Chani alive. "
            "Instead, the horizon tears wide past the Jihad's smoking ashes into a terrifying vista spanning 3,500 years: "
            "a domesticated humanity rotting toward extinction unless one inhuman tyrant locks every star in iron Peace."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Wrench your consciousness back from the 3,500-year abyss and refuse any future demanding monstrous tyranny.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "You slam your palms flat against cold sandstone until real grit cuts your skin, clinging "
                            "fiercely to Chani's warm voice below. Humanity's survival cannot demand turning a man "
                            "into a cosmic predator."
                        ),
                        "next": "b2_a09_e01",
                    },
                    {
                        "text": (
                            "Even as you recoil gasping into the twilight wind, the terrible geometry refuses to fade "
                            "from your memory. Closing your eyes to extinction does not unmake the trap tightening "
                            "around a million stagnant worlds."
                        ),
                        "next": "b2_a09_e02",
                    },
                    {
                        "text": (
                            "In rejecting the three-millennia burden tonight, you hear an ice-cold whisper echo back "
                            "out of your own bloodline: every horror a father refuses to bear will fall twice as "
                            "heavy upon his child."
                        ),
                        "next": "b2_a05_e01",
                    },
                ],
            },
            {
                "text": "Hold the blinding prescient stare open long enough to map the exact price of the Secher Nbiw.",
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
                            "Tears salt your dry cheeks as centuries unspool like burning silk: spice scarcity, "
                            "enforced planetary stillness, a single immortal predator teaching mankind an unquenchable "
                            "hunger for wild exile beyond every empire."
                        ),
                        "next": "b2_a09_e02",
                    },
                    {
                        "text": (
                            "The sheer weight of thirty-five centuries crushes your breathing until your knees strike "
                            "the stone ledge. No mortal hero of Caladan was ever meant to stare into time stripped "
                            "naked of mercy."
                        ),
                        "next": "b2_a05_e01",
                    },
                    {
                        "text": (
                            "Mapping the Golden Path reveals one devastating blind flaw in your own heart: you see "
                            "clearly that the path is necessary, yet already know you love Chani too much to step "
                            "onto it yourself."
                        ),
                        "next": "b2_a09_e01",
                    },
                ],
            },
            {
                "text": "Search furiously for a middle path where imperial reform and Guild trade break stagnation without a tyrant.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "You test constitutional parliaments, broken spice monopolies, and gentle Landsraad "
                            "treaties across a hundred simulated centuries—finding a brief golden age of peace that "
                            "soothes your aching mind for one breath."
                        ),
                        "next": "b2_a05_e01",
                    },
                    {
                        "text": (
                            "Every gentle reform collapses inside five hundred years: centralized prescience and "
                            "predictable trade routes leave humanity clustered like sheep until silent death sweeps "
                            "every star clean of breath."
                        ),
                        "next": "b2_a09_e01",
                    },
                    {
                        "text": (
                            "Even Stilgar finding you trembling on the ridge cannot guess why his invincible Emperor "
                            "weeps at sunset—for you have just learned that kindness and survival can become mortal "
                            "enemies across deep time."
                        ),
                        "next": "b2_a09_e02",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Walk mentally across the far edge of the 3,500-year corridor to glimpse what breaks the oracle's cage.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Beyond millennia of oppressive peace, a sudden exhilarating blank explodes across your "
                            "sight—billions of humans scattering into uncharted galaxies where no oracle, Guild "
                            "Steersman, or machine can ever hunt them all."
                        ),
                        "next": "b2_a09_e01",
                    },
                    {
                        "text": (
                            "Reaching that distant Scattering tears away your own presence from the future; you see "
                            "your own legend reduced to a cautionary myth beside a far greater, more terrible "
                            "Atreides sovereign."
                        ),
                        "next": "b2_a05_e01",
                    },
                    {
                        "text": (
                            "At the center of that blinding void stands a young rebel woman carrying Atreides eyes "
                            "yet utterly invisible to prescience—proving salvation requires breeding an heir who "
                            "erases your own prophetic gift forever."
                        ),
                        "next": "b2_a09_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e18",
        "title": "Skin of Living Sandtrout",
        "prose": (
            "Still reeling inside the shadowed rock passage below the windtraps, Paul feels the lingering prescient "
            "vision cling to his forearms like wet desert silk. Phantom sandtrout cilia press against his pores, "
            "fusing living cellulose into translucent, water-hating armor—a metamorphosis that trades human skin, "
            "touch, and love for thirty-five centuries of colossal serpentine solitude. Nausea knots your stomach "
            "until you brace against the damp cavern wall while Stilgar steps out from the lamp-light in sudden alarm."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Swear silently in the dark that you will die a mortal man rather than sheath your flesh in sandtrout.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Steady human breath returns to your ribs as you wipe cold sweat from bare wrists still "
                            "warm with ordinary blood. Whatever else the universe demands, you will keep your human "
                            "hands for Chani."
                        ),
                        "next": "b2_a09_e02",
                    },
                    {
                        "text": (
                            "Stilgar steadies your trembling elbow, mistaking your revulsion for desert fever, while "
                            "an accusing whisper inside your own mind names your refusal plain cowardice dressed "
                            "up as noble humanity."
                        ),
                        "next": "b2_a09_e03",
                    },
                    {
                        "text": (
                            "Rejecting the living armor brings instant relief—until a dark flash reminds you that "
                            "the sandtrout wait patiently beneath dry dunes for another pair of small Atreides hands "
                            "brave enough to lift them."
                        ),
                        "next": "b2_a05_e02",
                    },
                ],
            },
            {
                "text": "Ask Stilgar what old Fremen tales say of men who merged their water directly with Shai-Hulud's little makers.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar touches his chest ward against djinn before recounting an ancient hearth-fable "
                            "of sandtrout glove-games children play around hidden basins—never imagining a grown "
                            "sovereign letting the creatures seal his skin."
                        ),
                        "next": "b2_a09_e03",
                    },
                    {
                        "text": (
                            "A rare flash of superstitious dread crosses the Naib's scarred brow; he warns you sharply "
                            "that no sane Fremen toys with the water-stealers' flesh, lest Shai-Hulud claim the "
                            "meddler body and soul."
                        ),
                        "next": "b2_a05_e02",
                    },
                    {
                        "text": (
                            "Listening to Stilgar describe children laughing with pale sandtrout slapped across "
                            "their palms chills your veins—for you suddenly know the exact desert ritual by which "
                            "an Atreides becomes a god."
                        ),
                        "next": "b2_a09_e02",
                    },
                ],
            },
            {
                "text": "Force your trembling fingers open and imagine enduring three millennia without ever touching another mortal cheek.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Understanding that crushing solitude strips away every illusion of imperial glory. "
                            "Even without choosing the path yet, you feel awe for the sheer spiritual granite such "
                            "a sacrifice would demand."
                        ),
                        "next": "b2_a05_e02",
                    },
                    {
                        "text": (
                            "Grief overwhelms you mid-breath at the thought of outliving Chani, Stilgar, and every "
                            "human face by thirty-five hundred years. You turn sharply away so Stilgar does not "
                            "witness his Mahdi breaking."
                        ),
                        "next": "b2_a09_e02",
                    },
                    {
                        "text": (
                            "In tasting that phantom loneliness for five seconds, you uncover a bitter secret: the "
                            "true barrier stopping you from the Golden Path is not the world's hatred, but losing "
                            "the right to die beside Chani."
                        ),
                        "next": "b2_a09_e03",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Ground your senses in real desert stone and water-discipline to sever the phantom metamorphosis cleanly.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": (
                            "You press rough sandstone grit between bare fingers, breathing the plain recycled air "
                            "of Sietch Tabr until the spectral scales dissolve. Stilgar relaxes visibly as Usul's "
                            "steady desert gaze returns."
                        ),
                        "next": "b2_a09_e02",
                    },
                    {
                        "text": (
                            "Grounding yourself in the living desert restores calm, yet amplifies an undeniable "
                            "ecological truth beneath your boots: the sandtrout cycle itself is already dying under "
                            "Arrakeen's spreading green canals."
                        ),
                        "next": "b2_a05_e02",
                    },
                    {
                        "text": (
                            "Even as the phantom cilia vanish, your sandrider instincts register a strange longing "
                            "underneath the terror—the desert's own deep symbiosis calling to Atreides spice-blood "
                            "across the dark stone."
                        ),
                        "next": "b2_a09_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e19",
        "title": "The Phantom of Kralizec",
        "prose": (
            "\"At the end of stillness waits the Typhoon Struggle, when the universe tests whether man still remembers "
            "how to run wild.\" — Zensunni Prophecies of Kralizec. In Tabr's shadowed map-alcove, Hayt and Alia watch "
            "in hushed bewilderment as you stare past glowing star-charts into an unseen night. Across the prescient "
            "gulf, silent hunter-seekers guided by cold prescient engines drift through empty cities where not one "
            "human heart beats—the absolute extinction waiting at the far end of comfortable imperial stasis."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Warn Hayt and Alia aloud that a single unified empire makes all humanity one fragile target for extinction.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt's metallic lenses widen fractionally as his Mentat logic grasps your geopolitical "
                            "horror instantly: centralize spice, transit, and prophecy under one crown, and one unseen "
                            "predator can extinguish every world at once."
                        ),
                        "next": "b2_a09_e03",
                    },
                    {
                        "text": (
                            "Alia rejects the bleak vision fiercely, insisting that her Temple and Atreides vigilance "
                            "can guard humanity forever. To a sixteen-year-old regent-in-waiting, surrendering empire "
                            "sounds indistinguishable from madness."
                        ),
                        "next": "b2_a09_e04",
                    },
                    {
                        "text": (
                            "As Hayt studies your stricken face beside the glowing star-map, he murmurs a piercing "
                            "Zensunni riddle: if an Emperor already sees the cage he built, why does he keep forging "
                            "stronger bars each morning?"
                        ),
                        "next": "b2_a05_e03",
                    },
                ],
            },
            {
                "text": "Order the star-projection extinguished and seal the Kralizec vision inside silence where it cannot infect your court.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Darkness returns swiftly to the carved alcove as the holographic stars wink out. Alia "
                            "exhales in visible relief, trusting her brother's iron self-command to shoulder burdens "
                            "too sharp for council talk."
                        ),
                        "next": "b2_a09_e04",
                    },
                    {
                        "text": (
                            "Hayt stands motionless in the gloom, reminding you softly that burying a catastrophic "
                            "projection never alters its probability curve—it merely ensures your heirs stumble into "
                            "darkness without a map."
                        ),
                        "next": "b2_a05_e03",
                    },
                    {
                        "text": (
                            "Alia obeys your silence outwardly, yet after you leave she re-lights the star-sphere "
                            "alone and inhales double spice—determined to pry open the very terror her brother refused "
                            "to share."
                        ),
                        "next": "b2_a09_e03",
                    },
                ],
            },
            {
                "text": "Ask Hayt whether free human restlessness can be awakened by education rather than three millennia of tyranny.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt considers the question with genuine Caladan warmth, proposing that breaking the "
                            "Guild's orbital monopoly and funding Ixian explorers might coax humanity outward without "
                            "whip or famine."
                        ),
                        "next": "b2_a05_e03",
                    },
                    {
                        "text": (
                            "Alia cuts harshly across the ghola's optimism, citing ten thousand years of ancestral "
                            "history inside her mind: comfortable empires never scatter voluntarily until hunger "
                            "or oppression makes staying unbearable."
                        ),
                        "next": "b2_a09_e03",
                    },
                    {
                        "text": (
                            "Even as Hayt speaks hopefully of free pioneers, your own prescient memory shows how "
                            "swiftly Ixian navigators build tracking machines that find every neat colony—unless "
                            "humanity hides in wild genetic darkness."
                        ),
                        "next": "b2_a09_e04",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Pinpoint the exact technological and genetic threat behind Kralizec across the silent dead worlds.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Cold silver shapes resolve through the darkness: self-guided Ixian hunter-seekers "
                            "linked to prescient navigation, sweeping predictable populations clean. Only humans "
                            "invisible to oracle sight can ever survive their gaze."
                        ),
                        "next": "b2_a09_e03",
                    },
                    {
                        "text": (
                            "The precision of the nightmare knocks breath from your lungs as Alia catches your "
                            "shuddering arm. Seeing the exact mechanism of extinction turns a distant myth into "
                            "an unbearable moral sentence."
                        ),
                        "next": "b2_a05_e03",
                    },
                    {
                        "text": (
                            "Tracing the hunter-seekers backward reveals an irony sharp enough to draw blood: the "
                            "very Jihad that made you Emperor unified the stars tightly enough to hand Kralizec "
                            "a single fragile neck."
                        ),
                        "next": "b2_a09_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e20",
        "title": "Ancestors Screaming in the Abyss",
        "prose": (
            "Seeking refuge from the 3,500-year abyss, you turn inward along the glowing corridor of Other Memory to "
            "ask ten thousand dead Atreides, Bene Gesserit mothers, and ancient kings whether any sovereign ever "
            "survived such a monstrous necessity. Instantly the ancestral hall erupts in revulsion—your father Leto "
            "weeps for mercy while ancient dukes shrink back in horror. Only one coarse, velvety baritone from your "
            "maternal bloodline laughs aloud in the dark, mocking your soft Caladan conscience."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Cling to Duke Leto's honorable memory and seal the Harkonnen laughter behind iron mental doors.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your father's quiet green-and-black dignity steadies the storm inside your skull until "
                            "the Baron's jeering fades into silence. You emerge into Tabr's lamplight certain that "
                            "decency still anchors your soul."
                        ),
                        "next": "b2_a09_e04",
                    },
                    {
                        "text": (
                            "Even while honoring Leto's nobility, Lady Jessica's remembered voice cautions you gently "
                            "from the corridor: gentle dukes lose planets to brutal barons unless someone learns to "
                            "carry steel beneath mercy."
                        ),
                        "next": "b2_a09_e05",
                    },
                    {
                        "text": (
                            "Slamming the inner gate keeps your own mind sovereign, yet you glimpse a chilling mirror "
                            "shadow across the cavern—where Alia stands with far thinner walls against that very "
                            "same laughing grandfather."
                        ),
                        "next": "b2_a05_e04",
                    },
                ],
            },
            {
                "text": "Listen coldly to the Harkonnen shadow's ruthless calculus to see what cruelty the Golden Path truly requires.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stripping away sentiment lays bare the brutal anatomy of survival: a tyrant who makes "
                            "himself hated across three millennia teaches humanity freedom far better than a beloved "
                            "saint who breeds dependence."
                        ),
                        "next": "b2_a09_e05",
                    },
                    {
                        "text": (
                            "The Baron's greasy satisfaction swells dangerously close inside your ribs the instant "
                            "you grant him audience. You snap awake drenched in sour sweat, swearing never to invite "
                            "that voice inward again."
                        ),
                        "next": "b2_a05_e04",
                    },
                    {
                        "text": (
                            "Hearing truth come wrapped in Baron Vladimir's laughter poisons the Golden Path in your "
                            "mouth forever—convincing you that walking it would crown your grandfather's monster "
                            "over House Atreides."
                        ),
                        "next": "b2_a09_e04",
                    },
                ],
            },
            {
                "text": "Call upon Lady Jessica's ancestral imprint to ask how Bene Gesserit mothers endure choices that break mortal hearts.",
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
                            "Your mother's steady prana-bindu cadence answers without illusion: she broke the "
                            "Sisterhood's oldest oath out of mortal love for one duke, proving love always shatters "
                            "grand breeding designs."
                        ),
                        "next": "b2_a05_e04",
                    },
                    {
                        "text": (
                            "Behind Jessica's tender echo, sterner Reverend Mothers hiss that her defiance birthed "
                            "the Kwisatz Haderach a generation too soon—dumping an unready universe squarely onto "
                            "your trembling shoulders."
                        ),
                        "next": "b2_a09_e04",
                    },
                    {
                        "text": (
                            "Consulting your mother's ghost exposes an aching symmetry: just as Jessica chose Duke "
                            "Leto over ninety generations of Sisterhood plans, you are choosing Chani over three "
                            "thousand years of destiny."
                        ),
                        "next": "b2_a09_e05",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Convene a disciplined inner council of ancient desert sages to weigh survival without yielding ego.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": (
                            "Ancient pharaohs, Zensunni wanderers, and forgotten lawgivers fall into orderly chorus "
                            "beneath your firm ego—showing that an inner treaty can harness ruthless wisdom without "
                            "surrendering to Abomination."
                        ),
                        "next": "b2_a09_e04",
                    },
                    {
                        "text": (
                            "Even the sternest ancient kings recoil when shown the thirty-five-century span of the "
                            "Golden Path; none of them ruled more than a brief heartbeat beside what Arrakis demands "
                            "of your line."
                        ),
                        "next": "b2_a05_e04",
                    },
                    {
                        "text": (
                            "As the council dissolves back into gold stillness, one ancient voice lingers with eerie "
                            "clarity—whispering that your unborn son will need this exact inner treaty to survive "
                            "his own waking mind."
                        ),
                        "next": "b2_a09_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e21",
        "title": "Irulan Before the Star-Map",
        "prose": (
            "Late past the second night watch, you find Princess Irulan awake in Tabr's quiet archive chamber, "
            "resting both palms near a dimmed crystal sphere showing the ten thousand worlds of the Imperium. "
            "Stripped of Arrakeen's jewels, she looks pale and strangely small beneath the desert rock. Before your "
            "caution catches your tongue, you speak aloud of the terrible trap closing over all those bright stars "
            "if spice and prophecy keep mankind chained to one throne. Irulan turns, breathless with sudden shock."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Explain plainly how the Sisterhood's breeding trap and your Jihad locked humanity inside a deadly box.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan sinks onto the stone bench as imperial ambition drains from her face. For the "
                            "first time in twelve bitter years, she sees Muad'Dib not as a usurper, but as a man "
                            "crushed under galaxies."
                        ),
                        "next": "b2_a09_e05",
                    },
                    {
                        "text": (
                            "Her Bene Gesserit intellect recoils sharply, accusing you of shifting blame for sixty-one "
                            "billion dead onto Wallach IX's plans. Even truth wounds fiercely when spoken across a "
                            "loveless marriage."
                        ),
                        "next": "b2_a09_e06",
                    },
                    {
                        "text": (
                            "Listening in breathless hush, Irulan realizes why you refused to execute her over the "
                            "contraceptives: compared to the three-millennia storm haunting your mind, her palace "
                            "treason looked almost tragically small."
                        ),
                        "next": "b2_a05_e05",
                    },
                ],
            },
            {
                "text": "Ask Irulan as an Imperial historian to preserve the raw unvarnished warnings instead of gilded Qizarate myths.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "A fierce scholarly light kindles in Irulan's blue-grey eyes as she reaches for her "
                            "ridulian stylus. Trusted with honest history rather than empty court titles, she vows "
                            "no priest will erase your real doubt."
                        ),
                        "next": "b2_a09_e06",
                    },
                    {
                        "text": (
                            "Irulan warns you candidly that honest chronicles are always burned first when prophets "
                            "die; Korba's panegyrists will drown her sober chapters under gilded miracles before "
                            "your body cools."
                        ),
                        "next": "b2_a05_e05",
                    },
                    {
                        "text": (
                            "Passing near the arch moments later, Chani glimpses you speaking softly beside Irulan's "
                            "star-sphere—stirring a brief sharp flare of hurt before she remembers how lonely both "
                            "royal burdens truly are."
                        ),
                        "next": "b2_a09_e05",
                    },
                ],
            },
            {
                "text": "Warn Irulan that if Edric's conspiracy strikes Chani now, nothing left in you will hold back the worst future.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan goes pale as alabaster beneath the star-glow and whispers that she never sought "
                            "Chani's death—only to spare House Corrino extinction. Terror finally breaks her last "
                            "bond to Scytale's cold bargain."
                        ),
                        "next": "b2_a05_e05",
                    },
                    {
                        "text": (
                            "She lifts her chin defensively, answering that threats will not stop Guild Navigators "
                            "or Face Dancers who already moved beyond her voice. The conspiracy you allowed to grow "
                            "no longer obeys Princess Irulan."
                        ),
                        "next": "b2_a09_e05",
                    },
                    {
                        "text": (
                            "Hearing the raw fury in your threat shakes even your own pulse: part of you realizes "
                            "that terrifying Irulan into repentance may be the single bridge that turns her into "
                            "your children's future protector."
                        ),
                        "next": "b2_a09_e06",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Show Irulan one unguarded fragment of the coming collapse so her loyalty snaps clean from Wallach IX.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "You name three secret Wallach IX dispatches she has not yet received and the exact fate "
                            "awaiting Reverend Mother Mohiam's plots. Tears brim over Irulan's lashes as she swears "
                            "never to serve the conspirators again."
                        ),
                        "next": "b2_a09_e05",
                    },
                    {
                        "text": (
                            "Overwhelmed by the sheer inhuman accuracy of your oracle sight, Irulan backs away until "
                            "her shoulders strike the stone wall. Knowing you read her unmailed letters convinces "
                            "her that mortals cannot live beside a god."
                        ),
                        "next": "b2_a05_e05",
                    },
                    {
                        "text": (
                            "In illuminating her future penitence, you also glimpse her quiet devotion years hence "
                            "teaching Chani's twins in Sietch Tabr—a strange grace blooming out of today's bitterest "
                            "poison."
                        ),
                        "next": "b2_a09_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e22",
        "title": "Chani's Hand on the Trembling Oracle",
        "prose": (
            "Returning to your curtained sleeping chamber soaked in cold twilight sweat, you find Chani still awake "
            "beside a low oil-lamp. One calloused desert hand rests gently over the faint new curve of her belly; "
            "with the other she draws you down onto the woven rug and presses her cheek against your shivering jaw. "
            "She has watched you stare through walls for days now. 'Name the monster hiding past the Jihad, Usul,' "
            "she whispers steadily. 'I am Fremen—I do not fear the dark.'"
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Confess that you saw a 3,500-year inhuman tyranny needed to save mankind—and cannot bear to become that monster.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani wraps both fierce arms around your ribs and holds you like a mortal husband "
                            "rather than an immortal Mahdi. She whispers that one man is allowed to love his wife "
                            "instead of devouring thirty-five centuries."
                        ),
                        "next": "b2_a09_e06",
                    },
                    {
                        "text": (
                            "Her fingers tighten thoughtfully over her womb as she absorbs your confession in sober "
                            "desert quiet. If mankind truly faces extinction without that terrible road, she asks "
                            "softly who will pay the debt you lay down."
                        ),
                        "next": "b2_a09_e07",
                    },
                    {
                        "text": (
                            "Unburdening your horror into her warm palm brings sweet relief—until you notice her "
                            "chin rise with fierce maternal resolve, already swearing silently that her child will "
                            "inherit desert courage enough for anything."
                        ),
                        "next": "b2_a05_e06",
                    },
                ],
            },
            {
                "text": "Shield Chani from the three-millennia horror and speak only of giving our child one bright desert season together.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani smiles softly through the dim oil-light, letting your gentler story settle over "
                            "the sleeping rug while she traces the calluses along your fingers. Tonight belongs "
                            "solely to love, desert stillness, and breathing."
                        ),
                        "next": "b2_a09_e07",
                    },
                    {
                        "text": (
                            "She kisses your forehead tenderly, yet tells you without reproach that you still hide "
                            "the deepest blade behind your back. Even an Emperor cannot deceive a woman who has "
                            "shared his breath for twelve years."
                        ),
                        "next": "b2_a05_e06",
                    },
                    {
                        "text": (
                            "Sparing her the name of the Golden Path protects tonight's warmth, yet deepens your own "
                            "unspoken exile: every smile she gives you now feels borrowed from a future already "
                            "knocking at Tabr's seals."
                        ),
                        "next": "b2_a09_e06",
                    },
                ],
            },
            {
                "text": "Ask Chani plainly whether she would rather watch you lose your humanity to save strangers or remain hers.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Without a heartbeat's hesitation, Chani presses her forehead squarely against yours: "
                            "she loved Usul of the desert, not an unfeeling bronze god, and she will never trade "
                            "his human soul for distant thrones."
                        ),
                        "next": "b2_a05_e06",
                    },
                    {
                        "text": (
                            "A fierce spark flashes in her indigo eyes as she challenges the false choice itself: "
                            "a true Fremen protects the tribe's survival without whining over lost comfort—even "
                            "when the desert demands harsh water."
                        ),
                        "next": "b2_a09_e06",
                    },
                    {
                        "text": (
                            "Putting the weight of three thousand years onto Chani's tender mercy makes you flinch "
                            "inside: you sought her blessing to refuse the Golden Path, knowing already that she "
                            "would forgive almost anything you asked."
                        ),
                        "next": "b2_a09_e07",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Anchor your trembling ego in Chani's living pulse to silence the roaring future and ancestral ghosts alike.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": (
                            "Focusing wholly on the warm beat under her ribs pushes ten thousand ancestral clamors "
                            "and thirty-five centuries of sand back beyond the dark curtain. You sleep dreamless "
                            "for the first time in a year."
                        ),
                        "next": "b2_a09_e06",
                    },
                    {
                        "text": (
                            "Even inside that quiet embrace, a faint lucid awareness answers back from inside Chani's "
                            "womb—ancient, watchful, and strangely compassionate toward the weary father clinging "
                            "to mortal breath."
                        ),
                        "next": "b2_a05_e06",
                    },
                    {
                        "text": (
                            "Holding fast to Chani's mortal heartbeat teaches you why you recoil from godhood: "
                            "one single living woman in a dark stone cave outweighs every abstract empire your "
                            "ancestors ever built."
                        ),
                        "next": "b2_a09_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e23",
        "title": "Stilgar's Vigil at the Dune Rim",
        "prose": (
            "Before sunrise chills the crests into pale copper, you climb Tabr's outer rock ridge beside Stilgar in "
            "sealed stillsuits. Half a league out across the untouched erg, a colossal grandfather sandworm breaches "
            "with a dry thunderous sigh, throwing a plumed wave of cinnamon dust against the fading stars. Stilgar "
            "whispers 'Bless the Maker and His water' with proud, innocent joy—blind to your dread that within "
            "generations green canals will drown every last wild worm unless an unthinkable guardian preserves their seed."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Stand beside Stilgar in quiet awe and let him keep his faith in the eternal desert a little longer.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "You lower your eyes beside your old teacher as the great segmented back slides cleanly "
                            "under amber sand. Stilgar clasps your shoulder warmly, glad to share one quiet dawn "
                            "without palace petitions."
                        ),
                        "next": "b2_a09_e07",
                    },
                    {
                        "text": (
                            "Silence feels merciful until Stilgar mentions enthusiastically how fast the northern "
                            "plantings are advancing—unaware he is celebrating the exact ecological tide that will "
                            "kill Shai-Hulud and break Fremen independence."
                        ),
                        "next": "b2_a09_e08",
                    },
                    {
                        "text": (
                            "Watching Stilgar's unshaken reverence cuts sharply through your pride: your oldest friend "
                            "still sees a triumphant paradise where your cursed oracle sight reads only an impending "
                            "desert graveyard."
                        ),
                        "next": "b2_a05_e07",
                    },
                ],
            },
            {
                "text": "Tell Stilgar bluntly that too much water will kill Shai-Hulud and leave Fremen descendants museum actors.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar stares across the sunlit dunes for a long stricken minute before nodding once. "
                            "Harsh desert wisdom recognizes truth faster than court flatterers: he vows Tabr will "
                            "guard the wild erg's southern border."
                        ),
                        "next": "b2_a09_e08",
                    },
                    {
                        "text": (
                            "Shock and hurt stiffen Stilgar's spine at hearing Muad'Dib mock Liet-Kynes's sacred "
                            "dream beside a rising Maker. He asks bitterly why Fremen bled across sixty worlds if "
                            "water itself is now heresy."
                        ),
                        "next": "b2_a05_e07",
                    },
                    {
                        "text": (
                            "Even as Stilgar grapples with your warning, your own word 'museum' rings eerily across "
                            "deep time—echoing a distant green Rakis where costumed actors mime stillsuit customs "
                            "they no longer understand."
                        ),
                        "next": "b2_a09_e07",
                    },
                ],
            },
            {
                "text": "Entrust Stilgar with a quiet oath: should darkness take both you and Chani, protect our unborn child in Tabr.",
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
                            "Stilgar draws his milky crysknife an inch from its sheath, touching the hilt to his "
                            "brow in unbreakable blood-bond. Whatever storms strike Arrakeen, Sietch Tabr will "
                            "shield Chani's child behind living rock."
                        ),
                        "next": "b2_a05_e07",
                    },
                    {
                        "text": (
                            "Alarm clouds the Naib's weathered eyes as he demands to know what assassin or disease "
                            "you foresee striking Sietch Tabr. Giving him an oath without a target only sharpens "
                            "his anxious watchfulness."
                        ),
                        "next": "b2_a09_e07",
                    },
                    {
                        "text": (
                            "As Stilgar swears guardianship beneath the fading morning stars, a heavy ache settles "
                            "inside your throat: you are quietly arranging your own absence while the sandworm's "
                            "wake already erases your footprints."
                        ),
                        "next": "b2_a09_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a08_e24",
        "title": "The Refusal at the Precipice",
        "prose": (
            "\"Here stands the narrow ridge where a prophet chooses whether to love one mortal heartbeat or save "
            "a trillion strangers who will curse his name.\" — Muad'Dib's Private Codex, Sietch Tabr. Amber dawn "
            "pours over Tabr's high stone sill while Chani sleeps peacefully behind the hanging carpets, carrying "
            "life ignited by desert melange. Before your inward sight splits the terrible fork: seize the 3,500-year "
            "Golden Path yourself in living sandtrout armor, or recoil into mortal love—leaving the Secher Nbiw "
            "waiting in dark silence for your unborn heir."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Recoil from the 3,500-year sandtrout horror and choose Chani's remaining mortal season over monstrous godhood.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "You turn back toward the warm dim alcove where Chani breathes evenly in desert dawn, "
                            "refusing to become the cold Worm-Tyrant. Mercy wins today's human hour—even though "
                            "history's unpaid invoice waits behind the curtain."
                        ),
                        "next": "b2_a09_e08",
                    },
                    {
                        "text": (
                            "Stepping away from the Golden Path lifts crushing granite from your chest, yet leaves "
                            "a bitter acid taste upon your tongue: you know an unborn Atreides will wake already "
                            "facing the cliff you refused."
                        ),
                        "next": "b2_a09_e01",
                    },
                    {
                        "text": (
                            "Even Irulan watching quietly from the outer gallery guesses the instant you choose "
                            "mortal devotion over cosmic ruthlessness—marking the turning point where Muad'Dib "
                            "becomes a tragic legend instead of an eternal god."
                        ),
                        "next": "b2_a05_e08",
                    },
                ],
            },
            {
                "text": "Steel your heart toward the Golden Path's necessity and begin preparing Arrakis for a long harsh reign.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Cold resolve hardens along your spine as you trace the first ecological curbs and "
                            "spice-reserve decrees needed to anchor humanity's survival. The desert wind feels "
                            "strangely familiar against your chilled cheek."
                        ),
                        "next": "b2_a09_e01",
                    },
                    {
                        "text": (
                            "The instant you step inside the sleeping cave carrying that iron chill, Chani stirs "
                            "uneasily in her dreams and pulls away from your cold fingers—reminding you how swiftly "
                            "tyranny freezes love."
                        ),
                        "next": "b2_a05_e08",
                    },
                    {
                        "text": (
                            "Committing in principle proves far easier than crossing the flesh threshold: even while "
                            "drafting ruthless statecraft, your prescient gaze keeps flinching away from the actual "
                            "hour of sandtrout metamorphosis."
                        ),
                        "next": "b2_a09_e08",
                    },
                ],
            },
            {
                "text": "Draft a sealed testament warning your unborn heir of both Kralizec and the cruelty hidden inside oracle power.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Ink flows steadily across desert parchment as you leave behind honest candor instead "
                            "of Qizarate lies—giving your child clear eyes to weigh the Golden Path without inheriting "
                            "your own silent blindness."
                        ),
                        "next": "b2_a05_e08",
                    },
                    {
                        "text": (
                            "Sealing the scroll with your ducal hawk brings hollow comfort when you remember how "
                            "pre-born memory works: your child will not merely read your ink, but relive every "
                            "heartbeat of your terror."
                        ),
                        "next": "b2_a09_e08",
                    },
                    {
                        "text": (
                            "Handing the unopened parchment toward Irulan's archive chest for safekeeping binds "
                            "your penitent wife unexpectedly into the Atreides future—sealing a quiet alliance "
                            "that Wallach IX never foresaw."
                        ),
                        "next": "b2_a09_e01",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Stare directly into the golden fork one last time to see whether one heir—or more—waits behind Chani's sleep.",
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
                            "A hairline fracture shoots through your iron prescient image of a lone daughter; behind "
                            "her bright silhouette flickers an unseen second heartbeat shrouded in desert fire—a "
                            "son whom even your oracle never fully counted."
                        ),
                        "next": "b2_a09_e08",
                    },
                    {
                        "text": (
                            "The blinding glare of Navigator fog slams shut across the final weeks of Chani's "
                            "gestation, dropping you to one knee beside the threshold while blood beads quietly "
                            "at the corner of your nostril."
                        ),
                        "next": "b2_a05_e08",
                    },
                    {
                        "text": (
                            "In that jagged crack between prophecies, an unexpected tremor of wild hope breaks "
                            "through your despair: if even Muad'Dib's iron vision can miss a hidden heir, then "
                            "destiny is not completely caged after all."
                        ),
                        "next": "b2_a09_e01",
                    },
                ],
            },
        ],
    },
]
