#!/usr/bin/env python3
"""Book III (Children of Dune) · Arc 04: Jacurutu, Harum's Council & The Sandtrout Skin.

24 bespoke SweepWeave 0.1.9 encounters (b3_a04_e01 .. b3_a04_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b3_a04_e01",
        "title": "The Smell of Cinnamon in the Stone Pit",
        "prose": (
            '"To test a pre-born child with spice is to fling kerosene onto an ember and pray the house stands." '
            "--The Stolen Journals, Dar-es-Balat.\n\n"
            "Bound to a damp sandstone bench inside hidden Jacurutu, you inhale the scalding cinnamon fume rising from Namri's copper bowl. "
            "Behind the gaunt water-stealer, Gurney Halleck leans against the rock arch, inkvine scar livid under the amber glowglobe. "
            "Your grandmother Jessica sent them both to prove whether Abomination nests behind your nine-year-old eyes—or whether Paul's son must die tonight."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Meet Gurney's eyes without flinching and invite Namri to pour the spice bowl on your own terms.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your boyish chin lifts with sovereign calm that stops Namri's ladle midair for one stunned heartbeat. Gurney's knuckles whiten on his hilt, recognizing Duke Leto's iron courage inside an unformed frame.",
                        "next": "b3_a04_e09",
                    },
                    {
                        "text": "Namri sneers that Abominations always mimic proud dead dukes before their masks crack. He jerks your jaw open roughly while Gurney watches in grim silence, refusing to soften Jessica's hard warrant.",
                        "next": "b3_a04_e10",
                    },
                    {
                        "text": "You swallow the burning broth calmly, yet catch Namri's furtive glance toward a hidden alcove—proof that someone beyond Caladan has already paid to see this diagnostic test end in a corpse.",
                        "next": "b3_a04_e11",
                    },
                ],
            },
            {
                "text": "Question Gurney about Lady Jessica's orders, forcing him to weigh Bene Gesserit fear against Atreides loyalty.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A shadow of old Caladan grief crosses Gurney's weathered brow as your words strike home. He orders Namri to measure the dose strictly by the drop, restoring discipline inside the cellar.",
                        "next": "b3_a04_e10",
                    },
                    {
                        "text": "Gurney growls that loyalty to Paul means sparing Arrakis a second Alia, even if it breaks his own heart. Namri smiles faintly and tilts the steaming copper rim straight against your teeth.",
                        "next": "b3_a04_e11",
                    },
                    {
                        "text": "Gurney cites Jessica's exact phrasing from memory, yet Namri's tight posture betrays surprise—revealing that the water-stealer never meant to honor the Sisterhood's narrow dosage limits once Gurney turned away.",
                        "next": "b3_a04_e09",
                    },
                ],
            },
            {
                "text": "Feign the trembling panic of a lost nine-year-old boy so your captors underestimate your prana-bindu control.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your breath hitches on cue while your inner pulse stays glacial and measured. Namri relaxes his grip by two crucial inches, letting you pocket the scent of every hidden passage nearby.",
                        "next": "b3_a04_e11",
                    },
                    {
                        "text": "Gurney has fought beside Atreides strategists too long to swallow theatrical weeping easily. He grunts with dry suspicion and signals Namri to tighten the rawhide thongs binding your small wrists.",
                        "next": "b3_a04_e09",
                    },
                    {
                        "text": "Your fragile performance deceives the guards at the door, yet inside your skull the Baron's phantom chuckles with approval—reminding you how swiftly play-acting can invite a darker mask to stay.",
                        "next": "b3_a04_e10",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Anchor your breath in ancestral stillness before the ladle touches lip, walling off the Harkonnen shadow.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silent corridors of genetic memory lock behind translucent mental bulkheads before the first bitter drop strikes your tongue. Even Gurney pauses, startled by the lucid stillness shining from your eyes.",
                        "next": "b3_a04_e09",
                    },
                    {
                        "text": "Constructing the inner barricade under raw melange shock draws a thin bead of blood beneath your nostril. Namri mistakes the stain for weakness and doubles the pace of the pouring bowl.",
                        "next": "b3_a04_e11",
                    },
                    {
                        "text": "The Harkonnen voice slams harmlessly against your sealed gate, yet through that ringing barrier you recognize Alia's exact psychic bruise—proof that the Regent is already lost inside her own skull.",
                        "next": "b3_a04_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e02",
        "title": "Gurney's Inkvine Scar and Jessica's Seal",
        "prose": (
            "Before the second infusion, Gurney Halleck sits cross-legged beside Fondak's carved water-gate with an unstrung baliset resting over his knees. "
            "Between calloused fingers he turns the silver signet Lady Jessica brought back from Caladan. "
            "Every crease beside his mouth carries forty years of war, exile, and grief for Paul. "
            "He studies your face as though searching a beloved song for the single sour chord that proves the Baron has climbed inside another Atreides child."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Speak a verse from Gurney's old Caladan ballads in your father's exact cadence to test his broken heart.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The familiar melody trembles off your young tongue and wrenches an involuntary gasp from the old troubadour. For one fragile second Gurney lowers his eyes, remembering Paul's laughter beside ocean cliffs.",
                        "next": "b3_a04_e10",
                    },
                    {
                        "text": "Gurney slams the baliset neck against the stone floor, eyes blazing with dread. Hearing a dead friend's exact inflection from a nine-year-old boy convinces him that ghosts are devouring you alive.",
                        "next": "b3_a04_e11",
                    },
                    {
                        "text": "Your cadence disarms Gurney's anger, yet you feel Paul's ancestral echo lingering dangerously close to your vocal cords—teaching you why mimicry of the dead is the doorway to Alia's ruin.",
                        "next": "b3_a04_e12",
                    },
                ],
            },
            {
                "text": "Tell Gurney plainly that you are neither Paul nor Alia, and demand he judge you by living deeds.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gurney's scarred jaw settles into reluctant respect as he pockets Jessica's signet ring. He agrees to remain beside your pallet throughout the spice ordeal so no hidden hand alters the measure.",
                        "next": "b3_a04_e11",
                    },
                    {
                        "text": "He shakes his grizzled head and mutters that words cost nothing to a mind stocked with ten thousand liars. Only raw melange overload can strip away a clever child's rehearsed disguise.",
                        "next": "b3_a04_e12",
                    },
                    {
                        "text": "Your steady honesty wins Gurney's grudging watchfulness, yet you notice his gaze flick repeatedly toward Namri's silent shadow—signaling that the veteran already smells treason inside Jacurutu's own walls.",
                        "next": "b3_a04_e10",
                    },
                ],
            },
            {
                "text": "Warn Gurney that Jessica's return has placed Duncan Idaho and Sietch Tabr directly beneath Alia's paranoid knife.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "At Duncan's name Gurney's fingers freeze over the unstrung sounding board. He leans nearer, absorbing your swift tactical map of Arrakeen's rotten priesthood and Alia's gathering purges against old comrades.",
                        "next": "b3_a04_e12",
                    },
                    {
                        "text": "Gurney snaps that you are trying to fracture his bond with Lady Jessica through clever half-truths. He rises stiffly and summons Namri back into the chamber to resume the spice regimen.",
                        "next": "b3_a04_e10",
                    },
                    {
                        "text": "Gurney denies doubting Jessica aloud, yet his sudden pale stillness exposes a deeper secret: he and Duncan already exchanged coded warnings before Jessica ever stepped down the lighter ramp at Arrakeen.",
                        "next": "b3_a04_e11",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch one low harmonic chord beneath your greeting to strip away Gurney's defensive rage without breaking his will.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The gentle, calibrated timbre slips beneath Gurney's battle armor without triggering Bene Gesserit counter-conditioning. His shoulders unknot, and he whispers a promise to kill Namri first if foul play emerges.",
                        "next": "b3_a04_e10",
                    },
                    {
                        "text": "Years beside Lady Jessica have taught Gurney to recognize vocal compulsion within a syllable. He recoils onto one knee, hand flashing to his blade, furious that a child dared tune his nerves.",
                        "next": "b3_a04_e12",
                    },
                    {
                        "text": "The subtle pitch calms Gurney's pulse, yet reveals an eerie tremor inside his ribs—not fear of you, but terror that Jessica herself might no longer trust the Sisterhood whose orders she obeys.",
                        "next": "b3_a04_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e03",
        "title": "Namri's Double Ledger in the Water Vaults",
        "prose": (
            "Below the living chambers of Jacurutu, subterranean catchbasins hold stolen moisture cold enough to frost the limestone steps. "
            "Namri dips a brass dipper into the dark water to cut your next spice mash, speaking carelessly of his son Javid who serves inside Alia's Temple. "
            "Between the hiss of condensing seals and the sharp tang of raw melange, you read two contradictory contracts written across Namri's narrowed eyes: "
            "Jessica's clinical ordeal, and the Regent's quiet sentence of death."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Name Javid's secret liaison inside Alia's bedchamber aloud to shatter Namri's calm certainty in his own secrecy.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The brass dipper slips an inch in Namri's dry grip, spilling precious drops across his boot. Realizing a nine-year-old captive knows his son's darkest leverage forces him to delay the lethal overdose.",
                        "next": "b3_a04_e11",
                    },
                    {
                        "text": "Namri's eyes narrow into desert flint as he recovers without blinking. Rather than intimidating him, your sharp tongue convinces him that you are far too dangerous to survive past sunrise.",
                        "next": "b3_a04_e12",
                    },
                    {
                        "text": "He mocks your accusation with a tight laugh, yet his pulse leaps at the name of Alia's bedchamber—confirming that Javid is not serving Alia the woman, but feeding Baron Harkonnen's appetites.",
                        "next": "b3_a04_e13",
                    },
                ],
            },
            {
                "text": "Invoke the ancient desert law of water-hospitality to shame Namri before the younger Cast Out guards listening nearby.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Two young sentries beside the moisture curtain shift uneasily as the old Fremen litany echoes across the cistern. Forced to keep face, Namri dilutes the burning spice-paste with cool basin water.",
                        "next": "b3_a04_e12",
                    },
                    {
                        "text": "Namri spits neatly into the stone trough and reminds his men that Muad'Dib's tribes cast Jacurutu into exile first. No water-oath protects an Atreides heir inside the vaults of the Cast Out.",
                        "next": "b3_a04_e13",
                    },
                    {
                        "text": "The invocation stirs guilty silence among the younger guards, revealing a quiet rift inside Fondak—Sabiha and her peers despise the water-thief trade Namri clings to for Alia's gold.",
                        "next": "b3_a04_e11",
                    },
                ],
            },
            {
                "text": "Stay utterly mute while counting Namri's footsteps, mapping the exact distance from the cistern grate to the upper vent.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your silence lulls Namri into muttering his own schedules aloud while sealing the jars. By the time he turns back, every lockbolt, air-shaft, and guard rotation is etched cleanly inside your memory.",
                        "next": "b3_a04_e13",
                    },
                    {
                        "text": "Namri reads your watchful quiet as the cold calculation of an Abomination waiting to strike. He binds a weighted leather hood across your ears before leading you back to the spice pit.",
                        "next": "b3_a04_e11",
                    },
                    {
                        "text": "Listening through the limestone vibration, you catch a second rhythmic tread above the vault ceiling—not a guard patrol, but Gurney Halleck quietly pacing over Namri's secret correspondence alcove.",
                        "next": "b3_a04_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Deduce Namri's full chain of couriers from his wax seals and sand-caked boots to expose Alia's hidden timetable.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Red gypsum dust on Namri's soles and Temple-grade melange oil on his thumb complete the equation in three heartbeats. You trace Alia's courier schedule aloud, leaving Namri pale and off-balance.",
                        "next": "b3_a04_e11",
                    },
                    {
                        "text": "Pushing Mentat projection while raw spice already simmers in your veins overheats your optic nerves. You nail the courier's route, yet stagger violently as the vault walls double into glowing ghosts.",
                        "next": "b3_a04_e13",
                    },
                    {
                        "text": "Your rapid deduction proves Namri is running two contradictory orders at once—and uncovers a third hidden thread: the Spacing Guild itself has been paying Fondak smugglers to keep your capture quiet.",
                        "next": "b3_a04_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e04",
        "title": "The First Ladle of Raw Melange Essence",
        "prose": (
            "Two Cast Out wrestlers pin your narrow shoulders against the cold rock slab while Namri forces the heated horn ladle past your lips. "
            "Raw spice essence—thick as desert pitch, scorching with bitter cinnamon and violet fire—slides straight down your throat. "
            "Your pre-born metabolism ignites like dry brush in a Coriolis wind. "
            "Behind your eyes, the fragile iron bulkhead holding back ten thousand ancestral voices groans inward under sudden, deafening pressure."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Ride the burning flood without resisting its heat, letting prana-bindu chemistry convert the lethal shock smoothly.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your diaphragm drops into disciplined Bene Gesserit cadence as every cell neutralizes the caustic spike. Namri watches your dilated indigo pupils steady, unsettled that a nine-year-old endures a Reverend Mother's draught.",
                        "next": "b3_a04_e12",
                    },
                    {
                        "text": "Your small chest spasms violently as the raw essence outruns your cellular transmutation. Bile burns your lips while the cellar spins into blinding copper spirals and clamoring ancestral curses.",
                        "next": "b3_a04_e13",
                    },
                    {
                        "text": "As your blood tames the poison, a stray pulse of genetic recall flashes clearly—showing you the exact moment your aunt Alia panicked under this same fire and let the Baron hold her hand.",
                        "next": "b3_a04_e14",
                    },
                ],
            },
            {
                "text": "Bite down hard on the horn ladle and spit half the scorching dose directly across Namri's weathered sleeve.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Scalding brown essence splashes across Namri's wrist, buying you ten precious seconds to clear your airways and study the guards' balance points before they wrench your head back down.",
                        "next": "b3_a04_e13",
                    },
                    {
                        "text": "Namri wipes the spice from his forearm without anger and strikes your cheek with knuckles hardened by desert stone. He pours a second, heavier measure while the wrestlers clamp your nose shut.",
                        "next": "b3_a04_e14",
                    },
                    {
                        "text": "Even half a ladle proves enough to crack open the prescient veil, and through the stinging mist you glimpse Namri's terror—not of you, but of the punishment awaiting him if he returns empty-handed.",
                        "next": "b3_a04_e12",
                    },
                ],
            },
            {
                "text": "Fix your awareness exclusively on your twin sister Ghanima's steady laugh to hold a single human anchor.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The memory of Ghanima balancing stones on Sietch Tabr's terrace cuts cleanly through the shrieking ancestral surf. Your heartbeat slows to match hers, keeping your boyish identity intact beneath the wave.",
                        "next": "b3_a04_e14",
                    },
                    {
                        "text": "Clinging to Ghanima's warm memory makes the sudden emptiness of her hypnosis hurt like an open wound. A hungry chorus of dead mothers rushes straight into that tender gap in your mind.",
                        "next": "b3_a04_e12",
                    },
                    {
                        "text": "Calling Ghanima's face to mind exposes a chilling realization inside the spice glare: she can remain human forever only if you walk onward alone into something no human twin can share.",
                        "next": "b3_a04_e13",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Open a narrow sluice to your father's desert discipline while sealing the darker bloodlines behind silence.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Controlled filaments of Fremen spice-trance technique stream from Paul's memory without letting his ego step forward. You absorb the whole ladle cleanly, turning Namri's poison into clear prescient fuel.",
                        "next": "b3_a04_e12",
                    },
                    {
                        "text": "Opening even a hair-thin conduit lets Paul's grief over Chani flood your chest with choking salt. You fight for air on the stone bench while the older voices surge at the breach.",
                        "next": "b3_a04_e14",
                    },
                    {
                        "text": "Paul's remembered discipline steadies your nerves, yet you taste his secret dread at the edge of the trance—discovering that he fled the Golden Path not from ignorance, but from sheer mortal horror.",
                        "next": "b3_a04_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e05",
        "title": "The Litany Against the Swarm",
        "prose": (
            '"Beware the child born awake in the womb; the dead crowd every unguarded room until the tenant forgets his own name." '
            "--The Azhar Book, Commentary on Abomination.\n\n"
            "Fever slicks your forehead as the second saturation tears open the inner dark. "
            "Warlords, concubines, desert zealots, and scheming dukes press screaming against the thin glass of your ego. "
            "Loudest of all rises the oiled, wheezing chuckle of Baron Vladimir Harkonnen—hungry to claim a fresher Atreides skull before Alia's ruins collapse."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Recite the Bene Gesserit Litany Against Fear inside your skull, letting every ancestral scream pass straight through.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Each measured syllable carves a quiet island amid the howling ancestral gale. The Baron's laughter thins into distant static as your breathing anchors back inside the damp Jacurutu stone.",
                        "next": "b3_a04_e13",
                    },
                    {
                        "text": "A hundred mocking Reverend Mothers inside your bloodline chant the Litany alongside you in dissonant chorus, twisting the sacred words into a dizzying echo chamber that rattles your teeth.",
                        "next": "b3_a04_e14",
                    },
                    {
                        "text": "The Litany shields your core, yet reveals why Jessica fears you most: the Sisterhood's ancient tools were forged for adult women with formed identities, never for an awake nine-year-old boy.",
                        "next": "b3_a04_e15",
                    },
                ],
            },
            {
                "text": "Turn directly toward the Baron's phantom bulk and challenge him to step forward into the merciless white glare.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Confronted head-on without fear or bargaining, the Baron's bloated phantom recoils from your ferocious clarity. The lesser voices hush in sudden awe, realizing this child will never rent out his soul.",
                        "next": "b3_a04_e14",
                    },
                    {
                        "text": "The Baron delights in direct duels of malice, lunging into your optic nerve with images of Giedi Prime's slave pits. Your physical body convulses violently against the rawhide straps.",
                        "next": "b3_a04_e15",
                    },
                    {
                        "text": "Facing the Baron's glare strips away his grand theater, exposing a pathetic, terror-stricken old man clinging to stolen breath—and revealing the exact weakness through which Alia can still be reached.",
                        "next": "b3_a04_e13",
                    },
                ],
            },
            {
                "text": "Retreat outward into sheer bodily sensation—the rough hemp on your wrists, the grit under your heels, the cold draft.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Anchoring your mind to cold limestone and salt sweat pulls the ancestral mob back behind a crisp sensory wall. You regain speech cleanly enough to track every guard shadow beyond the curtain.",
                        "next": "b3_a04_e15",
                    },
                    {
                        "text": "The spice dose bends even physical touch into liquid fire, turning the rough hemp ropes into hissing sandworms across your wrists until Gurney's gruff shout drags you back from shock.",
                        "next": "b3_a04_e13",
                    },
                    {
                        "text": "Focusing purely on physical texture buys momentary calm, yet leaves the ancestral crowd whispering restlessly in the wings—proving that mere avoidance can only postpone the reckoning, never settle it.",
                        "next": "b3_a04_e14",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Call out across the genetic storm for ancient, disciplined rulers willing to police the mob beside you.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Through the screaming rabble steps a tall, sun-bronze figure wrapped in archaic desert linen—Harum, serene and implacable, raising one steady hand that freezes the Baron's greedy lunge in midair.",
                        "next": "b3_a04_e13",
                    },
                    {
                        "text": "Summoning ancient kings invites rival emperors from ten dead dynasties to clash over the gavel. Your nose bleeds hot crimson across your chin before a single austere voice commands order.",
                        "next": "b3_a04_e15",
                    },
                    {
                        "text": "Harum answers your summons with grave dignity, yet whispers a stark condition across the silence: an inner council preserves your sanity only if you accept the loneliness of ruling eternity.",
                        "next": "b3_a04_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e06",
        "title": "Echoes of Ghanima Across the Erg",
        "prose": (
            "As the spice fever crests between dosages, the absence of your twin aches like an amputated hand. "
            "Far to the north inside Sietch Tabr, Ghanima sleeps beneath the heavy hypnotic lock you both forged after the Laza tigers sprang—believing you dead so Alia's suspicious mind-probing will find only honest grief. "
            "Alone in Jacurutu's windowless dark, you feel the exact weight of the bargain you struck in the dunes: one twin stays human, while the other crosses the fire."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Accept the bitter separation fully, sealing your grief behind bronze resolve so Ghanima's mortal future stays unstained.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A cold, luminous peace settles over your racing heart as you release the childhood you shared in Tabr's halls. Even through spice haze, the narrowing Golden Path locks cleanly into focus.",
                        "next": "b3_a04_e14",
                    },
                    {
                        "text": "Hardening yourself against your sister's grief makes your inner chamber dangerously brittle. Ancestral ghosts seize the sudden frost, whispering that any boy who abandons his twin is already half monster.",
                        "next": "b3_a04_e15",
                    },
                    {
                        "text": "Your vow shields Ghanima from the sandtrout fate, yet a sharp prescient flash shows her weeping beside Stilgar's hearth—forcing you to confront how cruelly your love resembles abandonment.",
                        "next": "b3_a04_e16",
                    },
                ],
            },
            {
                "text": "Cast your prescient awareness north toward Sietch Tabr to check whether Stilgar still guards Ghanima from Alia's priests.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through amber distance you catch Stilgar's grizzled hand resting on his crysknife outside Tabr's hidden inner chamber. Knowing your twin breathes safely under old desert honor steadies your burning nerves.",
                        "next": "b3_a04_e15",
                    },
                    {
                        "text": "Stretching oracle sight across hundreds of kilometers while drenched in raw melange fractures your focus into jagged double visions. You choke on dry spice dust as Alia's laughing phantom intercepts the thread.",
                        "next": "b3_a04_e16",
                    },
                    {
                        "text": "You glimpse Stilgar standing loyal guard, yet beside him hovers Duncan Idaho's taut shadow—revealing that Duncan is already preparing an unthinkable provocation to break Stilgar's paralyzing oath of neutrality.",
                        "next": "b3_a04_e14",
                    },
                ],
            },
            {
                "text": "Cherish the brief memory of playing Paul and Chani with Ghanima, swearing to carry human tenderness into whatever comes.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Warm laughter from Tabr's shaded corridors softens the caustic burn behind your eyes. Remembering why humanity is worth saving keeps the coming metamorphosis from degenerating into empty imperial cruelty.",
                        "next": "b3_a04_e16",
                    },
                    {
                        "text": "Dwelling on lost childhood games leaves your voice cracking aloud in the dark cell. Namri hears your whispered sister's name through the hanging rug and smiles, convinced the drug is shattering you.",
                        "next": "b3_a04_e14",
                    },
                    {
                        "text": "The tender memory anchors your compassion, yet in its wake rises an aching question from your father's echo: can tenderness survive three millennia inside skin that can never again feel human touch?",
                        "next": "b3_a04_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e07",
        "title": "The Water-Stealers' Whispered Heresy",
        "prose": (
            "Beyond the double moisture-seals of your cell drift the guarded voices of Jacurutu's elders—outcasts whose ancestors survived Fremen retribution by trapping runoff in hidden basalt vaults and harvesting solitary wayfarers for their body moisture. "
            "Now, with green canals creeping across the northern dunes and wild worms retreating southward, they argue furiously over you in Old Chakobsa. "
            "To some you are Muad'Dib's cursed seed; to others, the final bargaining chip before Arrakis forgets its own desert soul."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Answer them through the hanging rug in flawless ancient Chakobsa, naming the hidden dry-wells their grandfathers mapped.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The debate beyond the curtain snaps into stunned, reverent silence at the vanished dialect flowing from a nine-year-old throat. Two elders lower their knives, whispering that Shai-Hulud himself sent a witness.",
                        "next": "b3_a04_e15",
                    },
                    {
                        "text": "Your archaic fluency terrifies the superstitious water-stealers instead of calming them. Namri shouts that a demon speaks through the boy's mouth and orders double guards posted outside the seal.",
                        "next": "b3_a04_e16",
                    },
                    {
                        "text": "The elders hush in awe, yet one sharp voice murmurs that even Muad'Dib spoke true desert tongues before his canals drowned the erg—reminding you that nostalgia alone will never save Arrakis.",
                        "next": "b3_a04_e09",
                    },
                ],
            },
            {
                "text": "Warn the elders that Alia's greening project will kill every wild sandworm and turn Jacurutu into a worthless mud-pit.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your stark ecological ledger hits the Cast Out where it hurts most—their spice smuggling and secret survival depend on the living sand. Several voices immediately turn angrily against Namri's Temple contract.",
                        "next": "b3_a04_e16",
                    },
                    {
                        "text": "An elder laughs harshly through the fabric, scoffing that a royal cub raised in Tabr's cisterns dares lecture exiles about drought. They dismiss your warning as a desperate prisoner's bargaining ploy.",
                        "next": "b3_a04_e09",
                    },
                    {
                        "text": "Your prophecy rattles the elders, yet also leaks something unintended—Namri realizes you understand the exact qanat network feeding Arrakeen's rainclouds, making your escape an existential threat to Alia.",
                        "next": "b3_a04_e15",
                    },
                ],
            },
            {
                "text": "Listen silently without speaking, cataloging which Jacurutu elders fear Namri and which quietly shelter Sabiha's dissent.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "By matching footsteps, coughing cadences, and hesitant silences, you map the entire factional fracture inside Fondak. You know to the exact hour when sympathetic hands will guard the airlock corridor.",
                        "next": "b3_a04_e09",
                    },
                    {
                        "text": "Remaining silent lets Namri dominate the elders' council unopposed, swinging the undecided water-stealers toward executing you quietly once Gurney rides out to check the perimeter dunes.",
                        "next": "b3_a04_e15",
                    },
                    {
                        "text": "Your eavesdropping uncovers an astonishing rumor buried inside their Chakobsa murmurs: a tattered blind Preacher has been sighted barely thirty leagues south, walking without stillsuit toward Shuloch.",
                        "next": "b3_a04_e16",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the dry wind-whistle in the rock vents to predict an incoming dust squall that will blind their sentries.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Barometric drop and static tang on the limestone reveal a fierce midnight blow three hours before the elders' instruments notice. You align your inner stamina to strike the moment sand seals the outer sills.",
                        "next": "b3_a04_e15",
                    },
                    {
                        "text": "Tracing desert air currents through fever-clogged sinuses triggers a sudden bout of dry coughing that draws Namri's guard back inside the cell, forcing you to mask your alertness.",
                        "next": "b3_a04_e09",
                    },
                    {
                        "text": "The rising dust squall confirms more than an escape window—its damp southern scent proves how rapidly rainclouds from Alia's northern reservoirs are already strangling the deep sandtrout breeding flats.",
                        "next": "b3_a04_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e08",
        "title": "Sabiha's Cool Cloth at the Threshold of Trance",
        "prose": (
            "When Namri departs to brief Gurney Halleck, the hanging weave parts softly for a lean Fremen girl with deep melange-indigo eyes and dust-brown braids. "
            "Sabiha kneels beside your sweat-drenched pallet without fear, pressing a cool, damp linen strip against your cracked lips. "
            "Her fingers carry the clean scent of sage-ash and honest desert water rather than Temple incense. "
            "As the third spice tide swells behind your ribs, her quiet mortal pulse anchors the room like shade beneath a rock overhang."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Accept the cool water gratefully and tell Sabiha her gentle name before she has ever spoken it aloud.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sabiha's breath catches as her own name leaves your fevered lips, yet wonder swiftly outruns terror in her dark eyes. She squeezes three cool drops across your tongue and vows to watch your sleep.",
                        "next": "b3_a04_e16",
                    },
                    {
                        "text": "Hearing a captive child pronounce her name unbidden makes Sabiha jerk backward as though stung by a sand-viper. She drops the linen bowl and hurries toward the curtain, murmuring wards against witches.",
                        "next": "b3_a04_e09",
                    },
                    {
                        "text": "Wonder melts Sabiha's caution, yet as her warm palm brushes your brow a blinding vision strikes you both—a phantom lifetime of shared sunrises that you already know you must sacrifice.",
                        "next": "b3_a04_e10",
                    },
                ],
            },
            {
                "text": "Warn Sabiha gently to step back before Namri catches her aiding an Atreides prisoner against Temple orders.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your concern for her safety amid your own agony pierces every rumor Namri spread about pre-born monsters. Sabiha hides a spare waterskin beneath your straw mat before slipping quietly past the seal.",
                        "next": "b3_a04_e09",
                    },
                    {
                        "text": "Sabiha stiffens proudly and insists no Cast Out daughter needs protection from a nine-year-old captive. Yet the haste in her departing footsteps tells you Namri's temper rules these vaults with iron.",
                        "next": "b3_a04_e10",
                    },
                    {
                        "text": "Protecting Sabiha wins her silent loyalty, yet you catch the sudden tremor in her whisper—she confesses Namri is not her true master either, only a frightened father bargaining for Javid's survival.",
                        "next": "b3_a04_e16",
                    },
                ],
            },
            {
                "text": "Ask Sabiha straight out what Gurney Halleck truly believes about your mother's line and Jessica's test.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sabiha leans closer and whispers that Gurney refuses to let Namri touch the spice chest unattended, praying desperately that Chani's son passes the trial alive so he can defy Jessica's knife.",
                        "next": "b3_a04_e10",
                    },
                    {
                        "text": "Your sharp, adult interrogation chills the tenderness in Sabiha's eyes. She murmurs that she knows nothing of off-world politics, wrings the cloth dry, and retreats before the guards return.",
                        "next": "b3_a04_e16",
                    },
                    {
                        "text": "Sabiha reports Gurney's quiet anguish, then adds one devastating detail: Namri slipped a sealed cylinder out to a smugglers' thopter at dusk—proof that Alia already knows Jacurutu holds you.",
                        "next": "b3_a04_e09",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Share a single unguarded heartbeat of the spice vision with Sabiha so she sees you as human, not Abomination.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For one luminous second Sabiha sees through your eyes the fragile mortal warmth you still carry beside the coming storm. Tears spill down her bronzed cheeks, binding her conscience forever to your survival.",
                        "next": "b3_a04_e16",
                    },
                    {
                        "text": "Pulling an untrained mind toward the edge of spice-trance sight overwhelms Sabiha with dizzying vertigo. She gasps and stumbles backward into the water jugs, nearly alerting Namri's corridor sentry.",
                        "next": "b3_a04_e10",
                    },
                    {
                        "text": "The brief vision convinces Sabiha you are no Abomination—yet its gentle afterimage lodges like a splinter inside your own chest, showing you the exact mortal tenderness the Golden Path demands you forfeit.",
                        "next": "b3_a04_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e09",
        "title": "The Parliament of Dead Kings",
        "prose": (
            '"Alia built a prison inside her skull and handed the keys to a single pirate; Leto built an empire of the dead and stood above its throne." '
            "--Private Glosses of Harq al-Ada.\n\n"
            "The third saturation dissolves Jacurutu's stone into an endless roaring sea of amber fire. "
            "Millions of ancestral lives surge against your thin, nine-year-old ego, each screaming for living lungs, sunlight, and flesh. "
            "No solitary child can hold back this ocean alone. "
            "If you do not forge a constitutional covenant among the dead tonight, you will drown just as Alia drowned."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Proclaim an open council inside your bloodline, offering every ancestor voice and witness if none seizes the helm.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The chaotic howl fractures into attentive murmurs as ancient statesmen, philosophers, and desert naibs hear a bargain none dared offer Alia. Order crystallizes around your unbroken center of gravity.",
                        "next": "b3_a04_e17",
                    },
                    {
                        "text": "Predatory warlords scoff at constitutional vows spoken by a boy and slam together against your frontal barrier. Blood trickles down your chin in the waking cell before your nerve holds.",
                        "next": "b3_a04_e18",
                    },
                    {
                        "text": "The council forms around your sovereign voice, yet in accepting their collective counsel you realize a chilling truth: you will never again experience the simple privacy of a single human mind.",
                        "next": "b3_a04_e19",
                    },
                ],
            },
            {
                "text": "Seal yourself inside rigid Bene Gesserit isolation, attempting to lock every ancestor behind iron silence forever.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sheer willpower slams heavy dark shutters across the clamoring horizon for a breathless moment. You seize clear air in your waking chest, though the hinges behind your brow groan under titanic weight.",
                        "next": "b3_a04_e18",
                    },
                    {
                        "text": "No solitary dam can hold back millennia of human hunger once melange opens the floodgates. The iron wall buckles inward, letting a freezing wave of ancestral panic nearly stop your heart.",
                        "next": "b3_a04_e19",
                    },
                    {
                        "text": "Trying to wall the dead out reveals the exact flaw in Jessica's Sisterhood doctrine: suppression starves the voices into frenzy, making the first cunning predator who offers relief seem like a savior.",
                        "next": "b3_a04_e17",
                    },
                ],
            },
            {
                "text": "Invite Paul's and Chani's living memories forward first as a protective shield against the older, hungrier bloodlines.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The fierce desert clarity of Chani and Paul's weathered restraint close ranks beside your trembling ego. Together they push the roaring mob back far enough for you to draw steady breath.",
                        "next": "b3_a04_e19",
                    },
                    {
                        "text": "Your parents' memories burn with fresh unfinished sorrow that nearly swallows your own smaller self. You recoil just in time, realizing even beloved ghosts can become a gentler form of Abomination.",
                        "next": "b3_a04_e17",
                    },
                    {
                        "text": "Chani's phantom holds the swarm back, yet whispers urgently that parents cannot rule your inner council—only an ancient, impartial arbiter untouched by Atreides grief can keep the coalition honest.",
                        "next": "b3_a04_e18",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Forge a living treaty with the benevolent archetypes, binding them into an unbreakable parliamentary shield.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Bronze stillness cascades across the amber ocean as sages, healers, and sun-kings lock shields behind your chosen chair. You emerge neither solitary child nor possessed vessel, but a sovereign inner republic.",
                        "next": "b3_a04_e17",
                    },
                    {
                        "text": "Binding ten thousand fiercely proud lineages into one treaty strains your nine-year-old nervous system to white-hot agony. Your back arches off the sandstone bench as Namri gasps at the blazing stillness in your eyes.",
                        "next": "b3_a04_e19",
                    },
                    {
                        "text": "The inner parliament holds firm against Abomination, yet its first unified verdict chills your marrow: every single ancestor agrees that Alia cannot be redeemed without shattering her body first.",
                        "next": "b3_a04_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e10",
        "title": "Harum of the Sun-Baked River",
        "prose": (
            "From the blazing dust of pre-Imperial memory walks an austere, bronze-skinned sovereign clad in pleated desert linen—Harum, a forgotten pharaoh who ruled scorching river-sands millennia before spaceflight. "
            "Where the other ghosts shriek for flesh, Harum stands calm as carved basalt. "
            "He studies your fragile nine-year-old frame with ancient, unsentimental compassion, offering to chair the inner council and enforce its laws against every predatory ancestor—if you dare bear the burden of absolute stewardship."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Accept Harum as arbiter of your inner council, swearing that every voice will serve survival rather than indulgence.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Harum inclines his shaved head once, and a cool sandstone temple rises inside the spice storm to house the roaring dead. Your pulse steadies, unassailable even under Namri's lethal dose.",
                        "next": "b3_a04_e18",
                    },
                    {
                        "text": "Harum's iron order snaps shut so swiftly that your boyish spontaneity feels crushed beneath pharaonic granite. You fight to preserve a sliver of nine-year-old laughter beside his ancient gravity.",
                        "next": "b3_a04_e19",
                    },
                    {
                        "text": "Harum assumes the gavel seamlessly, yet his first dry observation stings like desert salt: a Bene Gesserit grandmother like Jessica will mistake pharaonic serenity for the very coldness she dreads.",
                        "next": "b3_a04_e20",
                    },
                ],
            },
            {
                "text": "Demand that Harum prove he is not merely a subtler tyrant wearing linen instead of Baron Harkonnen's silk.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Harum smiles faintly—neither offended nor flattering—and lays bare his own ancient failures beside the Nile. His unflinching honesty convinces you that his stewardship seeks balance, never stolen youth.",
                        "next": "b3_a04_e19",
                    },
                    {
                        "text": "Your sharp challenge delays the covenant while howling shadows surge closer around the sunlit pavilion. Harum waits motionless until you master your own fear enough to extend your hand.",
                        "next": "b3_a04_e20",
                    },
                    {
                        "text": "Testing Harum reveals an unsettling truth: he is indeed a tyrant of iron habit, yet only a disciplined ancient despot knows how to build a cage harsh enough to force humanity into freedom.",
                        "next": "b3_a04_e18",
                    },
                ],
            },
            {
                "text": "Insist that Fremen water-discipline, not archaic river-kingship, remain the supreme charter guiding your inner parliament.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Harum nods with deep desert recognition, blending his ancient civic architecture with the sparse rigor of Sietch Tabr. Both sand and stone lock together into a resilient inner constitution.",
                        "next": "b3_a04_e20",
                    },
                    {
                        "text": "Ancient imperial memories clamor loudly against bowing to tribal desert codes, shaking the fragile inner truce until Harum's resonant command beats the quarrelsome dynasties back into silence.",
                        "next": "b3_a04_e18",
                    },
                    {
                        "text": "Anchoring the charter in water-discipline clarifies the great irony ahead: to teach the universe how precious desert scarcity truly is, you must become the supreme predator hoarding its last drop.",
                        "next": "b3_a04_e19",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Bind Harum, your Atreides forebears, and your mother's Fremen line into a tripartite pact centered on your living name.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Three pillars—pharaonic law, Atreides honor, and Fremen endurance—interlock around the unyielding core of Leto II. The inner mob bows at once, transforming deadly spice agony into luminous mastery.",
                        "next": "b3_a04_e18",
                    },
                    {
                        "text": "Balancing three proud traditions inside a child's fevered skull wrenches your waking spine into rigid spasm. Yet when the tremor passes, no rogue voice dares whisper without your direct leave.",
                        "next": "b3_a04_e20",
                    },
                    {
                        "text": "The tripartite pact secures your mind forever, yet Harum warns softly as the walls seal: this very coalition will carry your loneliness across thirty-five centuries long after every living friend turns to dust.",
                        "next": "b3_a04_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e11",
        "title": "The Baron's Velvet Proposition",
        "prose": (
            "Through a bruised seam in the golden spice mist drifts a familiar, perfumed heaviness—Baron Vladimir Harkonnen, encoded inside your own maternal bloodline just as he sits coiled inside Alia's mind. "
            "His oiled baritone purrs with deceptive grandfatherly concern. "
            "He calls Harum a withered mummy and Jessica a cold schemer, offering to crush Namri, outmaneuver the Landsraad, and hand you the whole Imperium on a silver platter if you merely open one quiet door inside your skull."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Reject the Baron's bargain outright and summon Harum's council to seal his voice inside the deepest vault.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Iron doors slam cleanly across the perfumed darkness as your united ancestors drag the Baron back from the threshold. His parting shriek fades into impotent static beneath your quiet resolve.",
                        "next": "b3_a04_e19",
                    },
                    {
                        "text": "The Baron claws fiercely at the closing seam, flooding your tongue with the rancid taste of Giedi Prime's arena grease. You gag on the sandstone bench before his shadow finally gives way.",
                        "next": "b3_a04_e20",
                    },
                    {
                        "text": "Locking the Baron away proves your mastery over Alia's curse, yet his last mocking whisper lingers: even sealed in the basement, his ruthless blood still flows inside your own Atreides veins.",
                        "next": "b3_a04_e21",
                    },
                ],
            },
            {
                "text": "Interrogate the Baron's phantom coldly to learn how he first broke Alia's guard and what traps Javid is laying.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Flattered by your sharp questions, the Baron boasts of seducing lonely, neglected Alia through fear of the mob. His vanity hands you the exact psychological key to unmask him before Arrakeen.",
                        "next": "b3_a04_e20",
                    },
                    {
                        "text": "Every second you converse lets his greased cadence twist closer around your ribs. You wrench away just before his laughter borrows your waking mouth to curse Lady Jessica aloud.",
                        "next": "b3_a04_e21",
                    },
                    {
                        "text": "His smug confession exposes more than Alia's tragedy—it reveals that his phantom inside you is only a memory-copy, terrified that the real Baron ruling Alia will soon destroy the House entirely.",
                        "next": "b3_a04_e19",
                    },
                ],
            },
            {
                "text": "Mock the Baron's petty greed, reminding him that a nine-year-old boy already sees across millennia he cannot fathom.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "One glimpse of your vast temporal horizon withers the Baron's small feudal plots into dust. He shrinks back into the dark mist, whining that you are an unnatural monster beyond his taste.",
                        "next": "b3_a04_e21",
                    },
                    {
                        "text": "Wounded vanity turns the Baron vicious; he hurls every brutal memory of Duke Leto's death straight into your chest, testing whether rage will crack your boyish calm before Gurney's eyes.",
                        "next": "b3_a04_e19",
                    },
                    {
                        "text": "Seeing the Baron flinch from the sheer scale of the Golden Path chills even your triumph—if a Harkonnen tyrant calls your future road monstrous, what will honest men think of it?",
                        "next": "b3_a04_e20",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Strip the Baron of secrecy inside the council court, forcing his malice to serve as a cautionary mirror.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Pinned under the cool collective gaze of Harum's assembly, the Baron loses every shred of seductive power. You harness his political cunning as dead reference data without surrendering a single heartbeat of will.",
                        "next": "b3_a04_e19",
                    },
                    {
                        "text": "Exposing the Baron to the whole inner parliament ignites furious shouting among your murdered Atreides ancestors. You spend bitter strength restoring order while your waking body shivers on the stone.",
                        "next": "b3_a04_e21",
                    },
                    {
                        "text": "Studying the Baron stripped of theatrics delivers a terrible epiphany: Alia surrendered not because she was wicked, but because no one left alive loved her enough to hold the lantern beside her.",
                        "next": "b3_a04_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e12",
        "title": "Muad'Dib's Warning Inside the Golden Mist",
        "prose": (
            "As Harum's council steadies the raging inner sea, the amber mist parts around a single lean figure with fierce blue-in-blue eyes—the genetic memory of your father Paul as he stood at your conception. "
            "He wears neither crown nor blindfold, only the haunted sorrow of a man who stared down the Secher Nbiw and flinched. "
            "His voice trembles through the spice glow, begging you to turn back while your skin is still soft, human, and capable of dying."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Tell your father's echo gently that you forgive his refusal, and that you will shoulder the weight he could not bear.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "An unbearable sorrow eases across Paul's phantom brow as he sees neither bitterness nor arrogance in his son. He steps back into the golden tide, leaving you his desert clarity without his paralysis.",
                        "next": "b3_a04_e20",
                    },
                    {
                        "text": "Paul's echo seizes your shoulders inside the vision, crying that no nine-year-old knows the true price of three thousand lonely winters. His grief nearly breaks your disciplined breath on the stone.",
                        "next": "b3_a04_e21",
                    },
                    {
                        "text": "Forgiving your father's memory reveals a startling fracture in the trance—somewhere out in the waking dunes, the real Paul still breathes beneath a Preacher's rags, waiting to argue this verdict flesh to flesh.",
                        "next": "b3_a04_e22",
                    },
                ],
            },
            {
                "text": "Confront Paul's shadow harshly for unleashing a sixty-one-billion Jihad only to shrink from completing its cure.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unflinching indictment cuts away every lingering myth of Muad'Dib's perfection. Paul's phantom lowers his head in silent acknowledgment, freeing your mind from living beneath your father's monumental shadow.",
                        "next": "b3_a04_e21",
                    },
                    {
                        "text": "Harshness toward Paul wakes fierce anger in Chani's ancestral echo beside him. The domestic storm inside your own bloodline rattles your ribs until Harum steps between parent and child.",
                        "next": "b3_a04_e22",
                    },
                    {
                        "text": "Your sharp rebuke silences Paul's ghost, yet tastes faintly of cold imperial pride—warning you that despising your father's humanity is the first step toward forgetting why humanity matters at all.",
                        "next": "b3_a04_e20",
                    },
                ],
            },
            {
                "text": "Listen closely to Paul's warning and search the vision for any narrower, kinder road that avoids losing your human form.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You sweep a thousand branching futures side by side with Paul's eager shadow, testing diplomacy, reform, and exile. Even when every mortal path narrows toward ash, your conscience stays fiercely awake.",
                        "next": "b3_a04_e22",
                    },
                    {
                        "text": "Every kinder road you trace collapses into hunter-seeker silence within five centuries. Searching for mercy only sharpens the knife edge of necessity until your eyes burn behind closed lids.",
                        "next": "b3_a04_e20",
                    },
                    {
                        "text": "Testing every mortal alternative confirms Paul's terror yet reveals one faint, unmapped blankness far down the millennia—a hidden human shield that prescience itself will never be able to see.",
                        "next": "b3_a04_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e13",
        "title": "Sabiha in the Unlived Sun",
        "prose": (
            '"The hardest sacrifice of the Secher Nbiw was never blood; it was the quiet afternoon beside a beloved face that never came to pass." '
            "--Songs of the Deep Erg, Shuloch Fragment.\n\n"
            "Inside the gentlest fold of the spice dream, time opens into an unlived decade where you stand grown beside Sabiha beneath a violet desert twilight. "
            "She laughs as clear basin water splashes over her slender wrists, her fingers warm against your bare shoulder, offering a mortal hearth untouched by worms, tyrants, or endless solitude."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Linger beside Sabiha's unlived hearth long enough to memorize her laugh before releasing the vision with dry eyes.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You drink in the warmth of her palm, the smell of crushed desert mint, and the bright mercy of ordinary love. Carrying that crystal memory intact ensures your coming armor never hardens into hatred.",
                        "next": "b3_a04_e21",
                    },
                    {
                        "text": "Staying even one heartbeat too long makes the phantom courtyard ache with unbearable reality. As the vision dissolves back into stone darkness, a rare tear cuts straight down your dusty cheek.",
                        "next": "b3_a04_e22",
                    },
                    {
                        "text": "Memorizing Sabiha's laughter leaves a strange afterglow inside your bloodline—Chani's ancestral echo recognizes the exact ache Paul once felt, warning that love remembered across millennia becomes its own sharpest grief.",
                        "next": "b3_a04_e23",
                    },
                ],
            },
            {
                "text": "Shatter the tender spice dream immediately so mortal longing cannot soften your nerve before the sandtrout trial.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The twilight courtyard snaps into cold blown sand at a single command of Harum's austere discipline. You wake dry-eyed and iron-willed, immune to every domestic snare waiting beyond Jacurutu's threshold.",
                        "next": "b3_a04_e22",
                    },
                    {
                        "text": "Violently breaking the dream rebounds across your exhausted nerves like a slapped drumhead. In the dim cell you wake trembling while Sabiha's real hand pulls back in hurt confusion from your brow.",
                        "next": "b3_a04_e23",
                    },
                    {
                        "text": "Smashing the gentle vision hardens your stride, yet Harum murmurs a warning inside your quiet skull: a ruler who amputates his own tenderness too early loses the compass that justifies his tyranny.",
                        "next": "b3_a04_e21",
                    },
                ],
            },
            {
                "text": "Reach for Sabiha's fingers inside the dream and ask whether a mortal Atreides might still outlive the Jihad's shadow.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Her warm hand closes solidly around yours, grounding your spirit in the timeless grace of simple Fremen kinship. Even knowing the dream must end, its honesty restores the boy inside the prophet.",
                        "next": "b3_a04_e23",
                    },
                    {
                        "text": "The instant you grasp her fingers, the dream twilight curdles into dry ash blowing over empty cities. Sabiha's phantom eyes widen in silent horror as the unlived world crumbles from neglect.",
                        "next": "b3_a04_e21",
                    },
                    {
                        "text": "Holding Sabiha's hand inside the trance binds an unexpected thread into the waking room—she wakes beside your pallet whispering the very desert proverb you spoke together inside the dream.",
                        "next": "b3_a04_e22",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the real future waiting for Sabiha beyond this cave and steer her safely clear of Namri's ruin.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Parting the shimmering probabilities, you locate the exact twilight hour and safe southern caravan that will carry Sabiha away from Alia's wrath into a free, quiet desert life of her own.",
                        "next": "b3_a04_e21",
                    },
                    {
                        "text": "Bending oracle focus onto a single beloved mortal drains precious focus from the wider horizon. Your temples throb with blinding heat while Sabiha's distant fate still flickers dangerously near Jacurutu's blades.",
                        "next": "b3_a04_e23",
                    },
                    {
                        "text": "Charting Sabiha's safe survival grants you quiet mercy, yet exposes a bittersweet irony across the centuries: her descendants will one day preserve the very wild desert songs your reign forces underground.",
                        "next": "b3_a04_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e14",
        "title": "Kralizec: The Typhoon Beyond the Horizon",
        "prose": (
            "Tearing your gaze from Sabiha's twilight courtyard, you wrench the prescient lens forward five centuries, then fifteen, then past the edge of all human charts. "
            "The golden mist blackens into Kralizec—the Typhoon Struggle at the universe's rim. "
            "You see autonomous hunter-seekers guided by perfected oracle machines scouring every stagnant human world down to sterile bedrock. "
            "Every single line of mortal comfort ends in absolute silence unless an unthinkable predator teaches humanity to scatter beyond any single eye."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Stare unflinchingly into the black extinction tide and accept the necessity of becoming humanity's unforgettable predator.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold, volcanic resolve seals inside your nine-year-old chest as the horror clarifies into surgical purpose. You see the exact three-millennia pressure required to inoculate every human cell against stagnation.",
                        "next": "b3_a04_e22",
                    },
                    {
                        "text": "Staring straight into the lifeless ashes of ten thousand human planets sends a shudder straight down your spine. Your waking hands claw the stone slab until Namri rushes in thinking you are dying.",
                        "next": "b3_a04_e23",
                    },
                    {
                        "text": "Accepting the predator's mantle reveals a devastating twist hidden inside the vision: the Spacing Guild and Ixian artificers you must break will eventually invent the very no-ships that fulfill your hidden hope.",
                        "next": "b3_a04_e24",
                    },
                ],
            },
            {
                "text": "Search the darkening centuries for the genetic spark that could hide human beings permanently from prescient hunters.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Deep down the Atreides bloodline, shimmering past Ghanima's unborn grandchildren, you glimpse a radiant blank space—a wild gene that turns every oracle blind and guarantees humanity can never again be trapped.",
                        "next": "b3_a04_e23",
                    },
                    {
                        "text": "Every genetic braid you inspect shifts like windblown silt under spice distortion. You lose the faint thread in black static, waking breathless with the bitter certainty that breeding freedom takes centuries.",
                        "next": "b3_a04_e24",
                    },
                    {
                        "text": "Spotting that future blind spot clarifies Jessica's fatal blindness: the Bene Gesserit sought a controllable Kwisatz Haderach to steer history, when survival actually demands a wild lineage no seer can predict.",
                        "next": "b3_a04_e22",
                    },
                ],
            },
            {
                "text": "Challenge the spice vision itself, refusing to grant even prophetic horror absolute tyranny over living human choices.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your fierce refusal breaks the hypnotic lock that ruined Paul Muad'Dib. By treating prescience as a shifting tide rather than stone scripture, you keep room for mercy inside the narrowest strait.",
                        "next": "b3_a04_e24",
                    },
                    {
                        "text": "Doubting the vision cannot erase the metallic hum of hunter-seekers echoing across the dark horizon. The black waves surge higher around your mind, mocking your hope for an easier exit.",
                        "next": "b3_a04_e22",
                    },
                    {
                        "text": "Questioning the oracle exposes a subtle trap buried inside spice-trance itself: the act of staring too long at extinction risks locking the very nightmare you are desperate to avoid.",
                        "next": "b3_a04_e23",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Lock onto the single gleaming hairline threading through Kralizec and bind your metabolism to endure its full length.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The blazing hairline cuts cleanly through three thousand five hundred years of darkness, converging straight onto a translucent living membrane beneath Shuloch's sands. You know at last what your skin must become.",
                        "next": "b3_a04_e22",
                    },
                    {
                        "text": "Holding a three-millennia span open inside a nine-year-old cortex scorches your sinuses with copper fire. You pitch forward off the bench, waking in Sabiha's trembling arms with blue fire behind your pupils.",
                        "next": "b3_a04_e24",
                    },
                    {
                        "text": "The gleaming thread guarantees humanity's survival across the stars, yet reveals the one final cost you never told Ghanima: to finish the Golden Path, your own living desert must first nearly die.",
                        "next": "b3_a04_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e15",
        "title": "Gurney's Suspicions at the Curtain Door",
        "prose": (
            "Surfacing from the abyss through cinnamon-slick tears, you catch hushed, furious voices just beyond the woven curtain seal. "
            "Gurney Halleck stands toe-to-toe with Namri, broad thumb hooked across his kindjal hilt. "
            "He has weighed the empty spice vials and caught the lethal excess: Namri crossed far beyond Lady Jessica's diagnostic dose into deliberate murder. "
            "Through the slit in the weave, you see Namri's dry hand drifting casually toward a poisoned throw-blade tucked inside his sash."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Call out calmly through the rug to warn Gurney about Namri's hidden sash blade and expose Javid's Temple orders.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear, unclouded warning reaches Gurney half a beat before Namri's wrist twitches. Gurney's heavy boot pins Namri's robe to the stone, snapping the poisoned dagger free while marveling at your lucid sanity.",
                        "next": "b3_a04_e23",
                    },
                    {
                        "text": "Startled by your sudden lucidity from behind the curtain, Namri hurls a smoke capsule across the hallway and bolts into the lower passages while Gurney curses violently in the stinging haze.",
                        "next": "b3_a04_e24",
                    },
                    {
                        "text": "Saving Gurney's life seals his fiercely protective awe, yet also confronts him with an impossible dilemma—because Jessica's written seal still forbids him to let a spice-changed Atreides walk free unchecked.",
                        "next": "b3_a04_e17",
                    },
                ],
            },
            {
                "text": "Stay silent behind the curtain and let Gurney's battle reflexes test Namri, using the distraction to slip your wrist knots.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "While Gurney's roar fills the passage and steel rings against limestone, your prana-bindu fingers work the rawhide knot loose effortlessly. By the time footsteps return, you are already perched beside the vent.",
                        "next": "b3_a04_e24",
                    },
                    {
                        "text": "Namri's poisoned dart grazes Gurney's sleeve before the veteran beats him back down the stair. You lose your clean opening when two alarmed Jacurutu sentries rush straight into your cell with drawn blades.",
                        "next": "b3_a04_e17",
                    },
                    {
                        "text": "Working your ropes free in silence lets you overhear Namri's desperate parting shout down the stair: Alia's death-squad thopters are already sweeping the outer erg to erase both captive and witness alike.",
                        "next": "b3_a04_e23",
                    },
                ],
            },
            {
                "text": "Step directly through the woven curtain with glowing indigo eyes and command both men to lower their steel.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Neither scarred veteran nor treacherous water-stealer expects a nine-year-old boy to walk out of a lethal spice coma radiating pharaonic stillness. Gurney drops to one knee while Namri stumbles backward in dread.",
                        "next": "b3_a04_e17",
                    },
                    {
                        "text": "Seeing an eerie, ancient composure shining from a child's small body sparks instant suspicion in Gurney's weathered eyes. He levels his kindjal between you and Namri alike, trusting neither voice in the cave.",
                        "next": "b3_a04_e23",
                    },
                    {
                        "text": "Your commanding entrance halts their duel instantly, yet confirms the darkest fear Lady Jessica wrote into Gurney's briefing: you are no longer Abomination, yet you are already far beyond any mortal boy.",
                        "next": "b3_a04_e24",
                    },
                ],
            },
            {
                "text": "[MENTAT] Trace every betrayal linking Javid, Alia's priests, and Jessica's seal aloud so Gurney sees the complete board.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "In six crisp sentences you lay bare Alia's secret bribe to Namri, Javid's corruption of the Regency, and Jessica's manipulated isolation. Gurney lowers his blade completely, realizing who truly serves House Atreides.",
                        "next": "b3_a04_e23",
                    },
                    {
                        "text": "Your blistering Mentat precision lands so coldly on Gurney's ears that he flinches from the machine-like cadence inside a child's mouth, hesitating long enough for Namri to slip into the dark corridor.",
                        "next": "b3_a04_e17",
                    },
                    {
                        "text": "Laying out the full conspiracy shatters Namri's cover completely—and forces Gurney to confess his deepest dread: Duncan Idaho has already acted on his own to pull Jessica clear of Arrakeen's trap.",
                        "next": "b3_a04_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e16",
        "title": "Sabiha's Whispered Key Before Dawn",
        "prose": (
            "In the dead hour before shift-change, Sabiha slips beneath the hanging rug holding an unsealed desert stillsuit, a half-full waterskin, and a brass latch-pin lifted from Namri's sleeping belt. "
            "Her slender hands shake slightly as she meets your spice-washed gaze—she knows the boy who entered Jacurutu has already grown immeasurably older inside this cave. "
            "She whispers urgently that Namri has oiled a silent knife to end you before Gurney finishes inspecting the upper windtraps."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Take the stillsuit and latch-pin swiftly, giving Sabiha a quiet desert blessing before vanishing toward the rock shafts.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You seal the stillsuit straps with silent Fremen economy and touch Sabiha's brow in old Tabr gratitude. She stands guard at the curtain long enough for your small boots to clear the inner shaft.",
                        "next": "b3_a04_e24",
                    },
                    {
                        "text": "Hurrying into the oversized stillsuit snags a shoulder catch against the sandstone bench with a sharp metallic clink. Heavy footsteps halt outside the seal, forcing you to sprint for the lower passage.",
                        "next": "b3_a04_e17",
                    },
                    {
                        "text": "Accepting her rescue saves your life, yet as Sabiha hands over the waterskin you smell bitter fear on her wrists—she knows Namri will guess instantly who unlocked your door once dawn breaks.",
                        "next": "b3_a04_e18",
                    },
                ],
            },
            {
                "text": "Urge Sabiha to flee into the southern dunes alongside you so Namri's vengeance can never reach her inside Jacurutu.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sabiha's dark eyes brighten with fierce relief as she straps on her pack without hesitation. Moving together through the shadowed water-galleries, her intimate knowledge of Fondak's locks carries you past every guard.",
                        "next": "b3_a04_e17",
                    },
                    {
                        "text": "Sabiha shakes her head stubbornly, insisting her grandmother and cousins still dwell inside these caves and would pay in blood if she vanished beside an Atreides fugitive.",
                        "next": "b3_a04_e18",
                    },
                    {
                        "text": "Offering her passage into the night forces a tender silence between you—both of you realizing that where you are going beyond the erg, no mortal companion can walk beside you for long.",
                        "next": "b3_a04_e24",
                    },
                ],
            },
            {
                "text": "Leave the stillsuit behind and take only the brass pin, knowing you will soon need no woven fabric to hoard water.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sabiha stares in breathless awe as you refuse the desert's most sacred garment without fear. Moving light and swift in thin cotton, you slip through an air-flue far too narrow for any stillsuited guard.",
                        "next": "b3_a04_e18",
                    },
                    {
                        "text": "Stepping bare-skinned toward the freezing nocturnal draft draws a sharp gasp from Sabiha, who thinks the spice fever has finally snapped your survival sense and catches your sleeve to hold you back.",
                        "next": "b3_a04_e24",
                    },
                    {
                        "text": "Refusing the stillsuit marks the exact boundary between human boyhood and metamorphosis—even Sabiha senses that the creature stepping toward the dark airlock is already shedding mortal desert law.",
                        "next": "b3_a04_e17",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Map the hidden windtrap exhaust chimney beneath Fondak's north sill and draw Sabiha a safe cover story.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Following the cool updraft by ear and nostril, you locate an unguarded limestone flue leading straight to the starlit crest while staging a broken grate so Namri blames Gurney's negligence instead of Sabiha.",
                        "next": "b3_a04_e24",
                    },
                    {
                        "text": "Prying the calcified windtrap baffle loose showers fine chalk dust across your ankles, leaving faint pale tracks that force you into an exhausting sprint before the morning watch sweeps the rock rim.",
                        "next": "b3_a04_e18",
                    },
                    {
                        "text": "Your flawless desert craft shields Sabiha cleanly from suspicion—and lets you spot fresh, sand-scoured footprints outside the outer sill belonging to a lone blind wanderer passing south of Jacurutu.",
                        "next": "b3_a04_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e17",
        "title": "The Last Test of Namri's Blade",
        "prose": (
            '"He who sells one knife to two masters dies on the narrow stone between their doors." '
            "--Oral Chronicle of the Cast Out, Jacurutu Fragment.\n\n"
            "Inside the tight basalt throat leading to Fondak's outer airlock, Namri steps straight out of shadow with a glistening, poison-edged crysknife leveled at your ribs. "
            "Alia's final death-sentence sits etched inside his rigid jaw, yet fear flickers behind his eyes as silver moonlight spills across your calm nine-year-old face. "
            "Concentrated spice metabolism hums like coiled lightning through every sinew in your small limbs."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Pivot beneath Namri's lunge with swift Weirding timing and turn his own poisoned blade back into his guard.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your small body vanishes beneath the arc of his thrust before his eyes can track the shift. Namri's crysknife clatters free and his breath stops short—clearing your path straight into the open erg.",
                        "next": "b3_a05_e01",
                    },
                    {
                        "text": "Namri anticipates a Bene Gesserit sidestep and clips your shoulder with the flat of his hilt as you slip past. Pain flares across your collarbone before your kick drives him crashing into the stone jamb.",
                        "next": "b3_a05_e02",
                    },
                    {
                        "text": "Namri falls with bitter astonishment shining in his fading eyes—whispering his son Javid's name once, proving how completely Baron Harkonnen's puppetry inside Alia turned a father's love into suicide.",
                        "next": "b3_a09_e01",
                    },
                ],
            },
            {
                "text": "Disarm Namri cleanly without killing him and command him to tell Alia that Paul's son is coming for Arrakeen.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A sharp nerve-strike numbs Namri's wrist and drops the poisoned blade harmlessly into the grit. Shaken to his marrow by your sovereign mercy, he staggers backward as you step out into the night.",
                        "next": "b3_a05_e02",
                    },
                    {
                        "text": "Refusing to finish an assassin inside a narrow tunnel nearly costs your throat when Namri draws a boot-spike left-handed. You wrench the airlock wheel open bleeding lightly across one forearm.",
                        "next": "b3_a09_e01",
                    },
                    {
                        "text": "Sparing Namri sends terror straight up the chain to Alia's Temple—yet you know the Baron inside her will execute a failed messenger anyway, spreading panic across Arrakeen's priesthood before you arrive.",
                        "next": "b3_a05_e01",
                    },
                ],
            },
            {
                "text": "Invoke Harum's ancient voice to freeze Namri in mid-stride and tell him Gurney Halleck already holds his Temple cipher.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The resonant bronze weight of an ancient desert sovereign freezes Namri's knees in the moonlight. Realizing both Jessica and Gurney have unraveled his double game, he drops his knife and retreats into shadow.",
                        "next": "b3_a09_e01",
                    },
                    {
                        "text": "Namri snarls that desert ghosts cannot turn steel and lunges recklessly down the stone throat. You dodge into the outer sandstorm with a torn sleeve and the ring of stone-chipped ivory behind you.",
                        "next": "b3_a05_e01",
                    },
                    {
                        "text": "Your pharaonic cadence breaks Namri's nerve, yet echoes chillingly off the basalt tunnel—reminding you that every witness who hears that inhuman weight will spread rumors of a demon loose in the dunes.",
                        "next": "b3_a05_e02",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Accelerate into prana-bindu blur, shatter Namri's wrist-guard in one strike, and clear the lock before sound catches up.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Spice-charged reflexes bend the tunnel into slow amber syrup. One surgical tap shatters Namri's knife grip, strips his waterskin, and carries you out onto the wind-swept rock shelf before his body hits the floor.",
                        "next": "b3_a05_e01",
                    },
                    {
                        "text": "Pushing a nine-year-old muscle frame to full Bene Gesserit blur cramps both calves sharply as you hit the outer grit. You roll cleanly behind a sandstone ridge before Jacurutu's horns can sound.",
                        "next": "b3_a09_e01",
                    },
                    {
                        "text": "Moving faster than any human eye can track confirms a stunning truth inside your bones: the massive spice saturation has already primed your blood for something far beyond normal human tissue.",
                        "next": "b3_a05_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e18",
        "title": "Gurney Halleck's Silent Release",
        "prose": (
            "On the wind-scoured rock ledge outside Jacurutu's upper seal, Gurney Halleck steps into the cold starlight with his drawn kindjal lowered exactly one hand's breadth from combat guard. "
            "No Harkonnen sneer distorts your mouth, and no Abomination frenzy clouds your breath—only an ancient, quiet sovereignty older than Caladan's crashing surf. "
            "Jessica's lethal warrant rests heavy inside his pouch while the black erg stretches open at your back; one word from you will decide whether old loyalty or obedience prevails."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Tell Gurney honestly that you passed Jessica's trial intact, and entrust him with a warning to carry back to her.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gurney searches your calm blue-in-blue eyes for three breathless seconds, then sheaths his kindjal with a fierce, relieved sigh. He bows his gray head once and steps aside so the night wind takes you.",
                        "next": "b3_a05_e02",
                    },
                    {
                        "text": "Gurney grips his blade tighter, torn between relief and terror at the ancient composure behind a boy's voice. He demands you swear on Duke Leto's tomb before reluctantly letting you slip past the ledge.",
                        "next": "b3_a05_e03",
                    },
                    {
                        "text": "Gurney accepts your message for Jessica—then quietly adds that Duncan Idaho has already seized her thopter and bound her for Salusa Secundus, meaning the Sisterhood's board is breaking wide open tonight.",
                        "next": "b3_a09_e02",
                    },
                ],
            },
            {
                "text": "Challenge Gurney to strike now if he truly believes the Baron rides inside you, standing motionless with open palms.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "No Abomination on earth could stand bare-chested before a lethal blade with such fearless, compassionate clarity. Tears glisten along Gurney's inkvine scar as he lowers the point into the sand and bids you run.",
                        "next": "b3_a05_e03",
                    },
                    {
                        "text": "Your fearless gamble pushes Gurney's raw battle-nerves straight to the edge. His blade point touches your sternum for one freezing instant before his wrist trembles and he curses you into the desert dark.",
                        "next": "b3_a09_e02",
                    },
                    {
                        "text": "Forcing Gurney to judge you by his own soul breaks Jessica's remote hold over her finest soldier—planting a quiet doubt in his chest that will echo across Arrakeen when the great reckoning arrives.",
                        "next": "b3_a05_e02",
                    },
                ],
            },
            {
                "text": "Ask Gurney to protect Sabiha and the innocent Jacurutu families once Alia discovers her hidden killers failed.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Asking mercy for a Cast Out girl when your own life hangs by a thread melts every doubt inside Gurney's chest. He pledges his blade to Sabiha's safety and waves you swiftly into the erg.",
                        "next": "b3_a09_e02",
                    },
                    {
                        "text": "Gurney grunts bitterly that he came to guard House Atreides, not babysit water-stealers who took Alia's coin. Still, he lowers his guard and grumbles that no blade will touch the girl while he breathes.",
                        "next": "b3_a05_e02",
                    },
                    {
                        "text": "Placing Sabiha under Gurney's shield secures her mortal life cleanly—yet watching the weathered warrior step back into the caves feels like closing the final door on your last living link to Caladan.",
                        "next": "b3_a05_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e19",
        "title": "Farewell to the Mortal Bride",
        "prose": (
            "At the windward dune crest above Jacurutu, Sabiha catches up to you barefoot over the cold shifting sand, holding out her woven scarf against the scouring night breeze. "
            "She felt the echo of the spice dream pass between you inside the stone pit—the unlived courtyard, the clear water, the warm human years that could belong to you both. "
            "Moonlight silvering her dark eyes, she begs you to abandon the terrifying road ahead and hide with her beneath the quiet stars while the Imperium burns itself away."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Press Sabiha's warm fingers briefly to your brow, thank her for her love, and step resolutely into the deep erg.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "No harsh word mars your parting beneath the twin moons. Sabiha wraps her scarf around her own shoulders with solemn grace, watching your small silhouette lengthen across the silver dune crest into legend.",
                        "next": "b3_a05_e03",
                    },
                    {
                        "text": "Sabiha catches your wrist with fierce desert strength, weeping that no universe deserves to steal a nine-year-old boy's skin. You pry her fingers loose gently, carrying her salt tears onto the cold sand.",
                        "next": "b3_a05_e04",
                    },
                    {
                        "text": "Walking away from Sabiha seals the final human debt before Shuloch—yet centuries later, inside a body four tons heavy, the dry touch of her fingers on this ridge will still ache like yesterday.",
                        "next": "b3_a09_e03",
                    },
                ],
            },
            {
                "text": "Tell Sabiha honestly that you must become something no mortal woman can hold so her children's children survive.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The terrible clarity in your voice silences her plea at once. Sabiha kneels in the blowing grit and touches her forehead to the sand—not to an emperor, but to a boy surrendering his humanity for strangers.",
                        "next": "b3_a05_e04",
                    },
                    {
                        "text": "Hearing a child speak calmly of surrendering human flesh makes Sabiha recoil in chill terror. She backs down the slip-face whispering prayers to Shai-Hulud while the desert wind erases your tracks.",
                        "next": "b3_a09_e03",
                    },
                    {
                        "text": "Telling her the stark truth preserves your honesty, yet leaves Sabiha carrying a dangerous secret back into the sietches—rumors of a boy-god preparing an unnatural union with the desert itself.",
                        "next": "b3_a05_e03",
                    },
                ],
            },
            {
                "text": "Accept her woven scarf around your throat and swear that even across centuries you will remember what mortal warmth felt like.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The scent of sage-ash and Fremen loom-wool settles warmly against your collarbone. Sabiha smiles sadly through the wind, knowing a single thread of honest human kindness travels with you into the furnace.",
                        "next": "b3_a09_e03",
                    },
                    {
                        "text": "Clinging to a physical keepsake makes every stride down the slip-face heavier than lead. Half a league out, the dry night gusts nearly rip the scarf away before you knot it tight.",
                        "next": "b3_a05_e03",
                    },
                    {
                        "text": "Taking her scarf binds mortal compassion to your journey, yet Chani's ancestral echo whispers softly inside your ribs that keepsakes eventually turn to dust while the oath outlives every weaver.",
                        "next": "b3_a05_e04",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Speak a quiet parting riddle that guides Sabiha safely away from Jacurutu before Alia's raiders strike at dawn.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Three precise desert landmarks slip from your lips, naming the exact southern rock hollow where safe water and Gurney's escort will meet her. Sabiha memorizes every syllable and turns southward in quiet wonder.",
                        "next": "b3_a05_e03",
                    },
                    {
                        "text": "Speaking explicit future bearings aloud sets the prescient web vibrating painfully behind your eyes. Sabiha stumbles back startled by the ringing finality in your tone before hastening down the ridge.",
                        "next": "b3_a09_e03",
                    },
                    {
                        "text": "Guiding Sabiha clear of Alia's raid buys her life cleanly—yet leaves one faint prescient ripple pointing straight toward Arrakeen, where your rescue of a Cast Out witness will soon rattle the Temple.",
                        "next": "b3_a05_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e20",
        "title": "The Sinking Moisture Rim of Shuloch",
        "prose": (
            "Two leagues beyond Jacurutu's sentry stones, the dunes dip around a buried ecological test rim left over from Liet-Kynes's forgotten surveys. "
            "Beneath a crust of dry salt-sand lies a trapped pocket of cool moisture smelling fiercely of raw spice bloom. "
            "When you drop your pack and kneel bare-armed beside the rim, the sand ripples alive around your knees—dozens of flat, translucent, leathery sandtrout surging upward toward the melange-drenched sweat beading on your skin."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Strip off every layer of stillsuit and cloth, rubbing dry spice-dust into your pores to call the little makers closer.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cool night air kisses your bare ribs while your spice-saturated sweat sends an irresistible chemical beacon into the dune. Translucent sandtrout glide smoothly out of the grit, circling your wrists in silent eagerness.",
                        "next": "b3_a05_e04",
                    },
                    {
                        "text": "Exposing bare skin to the freezing nocturnal erg raises gooseflesh along your spine while the hungry sandtrout dart timidly back beneath the crust until you steady your erratic heartbeat.",
                        "next": "b3_a05_e05",
                    },
                    {
                        "text": "Calling the little makers directly proves Liet-Kynes's deepest unwritten intuition: sandtrout are not blind pests, but planetary architects drawn irresistibly to any living vessel drenched in pure melange.",
                        "next": "b3_a09_e04",
                    },
                ],
            },
            {
                "text": "Study the sandtrout's moisture-encapsulating biology carefully first, calibrating your prana-bindu blood chemistry to match their secretions.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Merging Bene Gesserit cellular mastery with Kynes's ecological records inside Other Memory, you lower your skin acidity and open your pores to exact symbiotic harmony before touching a single creature.",
                        "next": "b3_a05_e05",
                    },
                    {
                        "text": "Over-analyzing the cellular chemistry slows your breathing just as dawn's first heat rises over the dunes. Two sandtrout burrow deep beneath the salt pan before you commit your fingers to the sand.",
                        "next": "b3_a09_e04",
                    },
                    {
                        "text": "Tuning your blood chemistry exposes the exact tragic secret of Arrakis's greening: as Alia's water canals spread across the north, these tiny creatures are fleeing into ever-smaller pockets to die.",
                        "next": "b3_a05_e04",
                    },
                ],
            },
            {
                "text": "Pause at the water-pocket's edge and speak a final Fremen prayer to Shai-Hulud before crossing the point of no return.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The old Sietch Tabr words drift peacefully over the hushed dunes. Honoring the desert's sacred cycle steadies your soul as you bend forward to receive the living covenant of the sand.",
                        "next": "b3_a09_e04",
                    },
                    {
                        "text": "Speaking the old prayer reminds you sharply how fiercely Stilgar and the traditional naibs will recoil from a boy who dares wear the Maker's own children as living skin.",
                        "next": "b3_a05_e04",
                    },
                    {
                        "text": "Your quiet benediction stirs Harum's council into grave silence—every ancestor witnessing the exact hour when the last true Fremen boy prepares to become the desert's final living vessel.",
                        "next": "b3_a05_e05",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Tap the ancient Fremen sand-rhythm that summons little makers and draw the largest colony straight to your palms.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "A soft, arrhythmic drumming of your knuckles brings a dense tide of healthy, vigorous sandtrout rippling straight out of the damp silt. They cluster eagerly around your bare wrists without hesitation.",
                        "next": "b3_a05_e04",
                    },
                    {
                        "text": "Your drumming carries slightly farther than planned across the hollow basin, drawing a curious juvenile worm rumbling along the distant ridge and forcing you to complete the gathering in breathless haste.",
                        "next": "b3_a09_e04",
                    },
                    {
                        "text": "Summoning the colony by ancient children's craft delivers a poignant shock: Fremen boys once stretched dead sandtrout over their fingers as a summer game, never guessing one child would refuse to peel them off.",
                        "next": "b3_a05_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e21",
        "title": "The First Living Glove",
        "prose": (
            "Plunging your bare hands into the cool sub-surface grit, you lift a quivering, translucent membrane the breadth of a man's palm. "
            "Crazed by the dense melange-essence oozing from your spice-saturated pores, the sandtrout refuses to curl away. "
            "Instead it stretches taut across your knuckles like wet, opalescent parchment, hugging every tendon until a pale ring of microscopic cilia kisses your wrist and locks fast with a soft, electric sting."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Hold your hand rock-steady and breathe through the stinging latch, welcoming the first sandtrout directly into your living dermis.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fire and cool desert nectar surge together down your forearm as the translucent sleeve seals flush over your skin. When you flex your fist, impossible hydraulic power hums cleanly beneath the milky sheen.",
                        "next": "b3_a05_e05",
                    },
                    {
                        "text": "The sudden chemical bite sends an involuntary spasm through your fingers, tearing the membrane slightly at the thumb before the hungry creature knits itself tighter across your scarred wrist.",
                        "next": "b3_a05_e06",
                    },
                    {
                        "text": "As the first glove locks permanently into your capillaries, a startling whisper rises inside Other Memory—Lady Jessica's distant horror already echoed across the future, realizing no Bene Gesserit ever conceived this.",
                        "next": "b3_a09_e05",
                    },
                ],
            },
            {
                "text": "Coat both arms simultaneously in rapid rhythm so the creatures form balanced seams before your immune system resists.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Working with swift Weirding precision, you scoop four translucent membranes over forearms and elbows before the first shock peaks. Edge meets edge in seamless living armor that drinks your heat cleanly.",
                        "next": "b3_a05_e06",
                    },
                    {
                        "text": "Multiple latches biting into your bloodstream at once unleash a blinding wave of white nausea. You collapse onto one knee in the grit, fighting to keep your lungs rhythmic until the fever balances.",
                        "next": "b3_a09_e05",
                    },
                    {
                        "text": "Layering both arms swiftly proves an extraordinary biological law: each sandtrout recognizes its neighbor's secretions, knitting into one unified organism that already treats your boyish frame as its core.",
                        "next": "b3_a05_e05",
                    },
                ],
            },
            {
                "text": "Pause for one last moment before adding a second creature, testing whether the membrane can still be peeled free.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your fingernails catch the pearlescent edge, then stop deliberately—confirming you cross this border by free, conscious choice rather than blind compulsion. You release the hem and reach back into the sand.",
                        "next": "b3_a09_e05",
                    },
                    {
                        "text": "Tugging at the latched cuff sends razor-sharp agony straight up your radial nerve as tiny cilia dig deeper in panic. Blood pearls beneath the translucent film, proving the threshold is already crossed.",
                        "next": "b3_a05_e05",
                    },
                    {
                        "text": "Testing the seam reveals that the symbiosis is already mutual: the sandtrout is not merely feeding on your spice-rich sweat, it is quietly shielding your mortal cells from desert dehydration forever.",
                        "next": "b3_a05_e06",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Direct your prana-bindu sweat glands to feed the sandtrout rhythmic melange pulses so the fusion becomes effortless.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Every pore obeys your cellular discipline, feeding pure sweet spice into the latching cilia without triggering tissue rejection. The translucent skin glides over shoulders and wrists with eerie, velvet perfection.",
                        "next": "b3_a05_e05",
                    },
                    {
                        "text": "Pumping concentrated melange outward through your dermis nearly drains your waking blood sugar dry. Darkness crowds your vision for five fierce heartbeats before the new skin begins returning steady energy.",
                        "next": "b3_a09_e05",
                    },
                    {
                        "text": "Harmonizing your metabolism directly with the little makers awakens a vast, wordless planetary pulse—letting you feel the distant thrum of every dying wild worm retreating across the southern erg.",
                        "next": "b3_a05_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e22",
        "title": "Cilia Piercing the Human Border",
        "prose": (
            "Dozens more sandtrout climb your ribcage, spine, and calves until their translucent rims fuse into a continuous, pulsing carapace from neck to ankle. "
            "White-hot lightning shoots straight through your bone marrow as millions of microscopic cilia pierce your bloodstream, rewriting lungs, kidneys, and nerve sheaths into a shared symbiotic engine. "
            "Inside your skull, Harum's inner council braces in silent awe while the frail mortality of nine-year-old Leto Atreides burns away into something three thousand years long."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Anchor your human name firmly inside Harum's council while allowing the symbiotic armor to rebuild every organ below your neck.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pain crests into blinding copper silence, then ebbs into limitless kinetic calm. Your human mind stands unbroken at the helm while your new living sheath breathes desert air without losing a single drop.",
                        "next": "b3_a05_e06",
                    },
                    {
                        "text": "The cellular rewrite hammers your heart into an erratic triple drumbeat that nearly blacks out your sight. You grip the cold sand until the furious biological storm finally locks into one steady pulse.",
                        "next": "b3_a05_e07",
                    },
                    {
                        "text": "Surviving the fusion intact extinguishes the Baron's last mocking whisper inside your bloodline forever—even Vladimir Harkonnen's memory falls mute before a transformation far beyond his petty human malice.",
                        "next": "b3_a09_e06",
                    },
                ],
            },
            {
                "text": "Surrender completely to the desert's fierce chemical fire, welcoming the irreversible end of human fragility and age.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every border between flesh and dune dissolves in one exhilarating rush of power. Rising from the salt rim, you feel heat, thirst, and exhaustion recoil harmlessly off your shimmering second skin.",
                        "next": "b3_a05_e07",
                    },
                    {
                        "text": "Yielding too eagerly lets the sandtrout's wild water-hunger surge up toward your jaw before Harum's sharp intervention halts the crawl below your chin, preserving your human face for the centuries ahead.",
                        "next": "b3_a09_e06",
                    },
                    {
                        "text": "Embracing the fire grants invincible desert vigor, yet carries one stark shadow: as you rise, you realize cold water on bare skin will henceforth burn like acid across your new body.",
                        "next": "b3_a05_e06",
                    },
                ],
            },
            {
                "text": "Hold tight to the memory of Chani's warm voice and Ghanima's face so the boy inside the sheath is never forgotten.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even as the milky carapace seals iron-tight over your ribs, your inner core keeps its fierce human warmth. You rise not as an unfeeling idol, but as a reluctant guardian wearing living armor.",
                        "next": "b3_a09_e06",
                    },
                    {
                        "text": "Fighting the cellular fire to preserve sentimental memory prolongs the agony across three excruciating minutes. Sweat boils into faint blue mist off your temples before the final seam locks cleanly.",
                        "next": "b3_a05_e06",
                    },
                    {
                        "text": "Preserving the boy inside the carapace guarantees your long reign will remain tragic rather than monstrous—and plants the quiet longing that will one day recognize an Ixian ambassador's gentle eyes.",
                        "next": "b3_a05_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e23",
        "title": "Testing the Skin That Is Not My Own",
        "prose": (
            "Copper dawn spills across the silent erg as the final translucent seam seals smoothly beneath your collarbone, leaving only your child's face, bare hands, and feet exposed above the pearlescent armor. "
            "No stillsuit clings to your limbs, yet not a molecule of moisture escapes into the dry breeze. "
            "Crouching beside a weathered basalt boulder, you test your altered sinews—feeling coiled, terrifying force hum beneath the living skin like a storm waiting to be unleashed."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Strike the weathered sandstone ledge bare-handed to measure the exact crushing limit of your new symbiotic frame.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your small fist splits solid desert sandstone into rattling shards without raising a red mark across your knuckles. Now you know no palace bronze door or Sardaukar shield in Arrakeen can bar your path.",
                        "next": "b3_a05_e07",
                    },
                    {
                        "text": "The sheer shockwave throws you off-balance into the loose grit as your mind races to recalibrate muscle memory to tenfold strength. You laugh softly, relearning how not to shatter everything you touch.",
                        "next": "b3_a05_e08",
                    },
                    {
                        "text": "Watching fractured stone tumble down the dune seals an irreversible realization: from this morning onward, you can never embrace Ghanima or touch a mortal friend without calculating every gram of pressure.",
                        "next": "b3_a09_e07",
                    },
                ],
            },
            {
                "text": "Sprint down the long windward slip-face to test whether your sandtrout hide can outrun an ornithopter over open dunes.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Each bounding stride clears twenty meters of soft sand without a single gasp for air. The desert rushes beneath your heels like dark water while dust plumes curl far behind your unflagging pace.",
                        "next": "b3_a05_e08",
                    },
                    {
                        "text": "Launching too steeply over a sharp ridge sends you tumbling sixty yards down a loose avalanche of quartz grit—yet the elastic living sheath absorbs every bruise without scraping a single patch of skin.",
                        "next": "b3_a09_e07",
                    },
                    {
                        "text": "Flying across the erg faster than any sandrider exposes you to a distant glint on the northern horizon—one of Alia's patrol thopters banking steeply in bewildered terror at a running blur with no shadow.",
                        "next": "b3_a05_e07",
                    },
                ],
            },
            {
                "text": "Turn northward toward Alia's encroaching green canals, tasting the damp air that is already poisoning the wild desert.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your hyper-acute nostrils catch the wet, loamy reek of irrigated trees miles away across the dunes. Every nerve in the sandtrout carapace coils with cold purpose to smash those qanat walls apart.",
                        "next": "b3_a09_e07",
                    },
                    {
                        "text": "The faint dampness drifting on the north wind makes your new skin prickle with angry, instinctive revulsion. You steady your breathing sharply so the creatures' dread of water never overrides your judgment.",
                        "next": "b3_a05_e07",
                    },
                    {
                        "text": "Scenting the northern canals reveals the grand paradox facing Stilgar's Fremen: the lush green paradise their grandfathers prayed for is now the exact poison killing the spice and freeing nobody.",
                        "next": "b3_a05_e08",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Attune your new carapace to the deep seismic hum beneath the dunes, listening for wild Makers and the blind Preacher's stride.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Through bare soles and living sandtrout nerves, the whole erg opens like a taut drumskin. You hear a colossal wild sandworm turning miles southward—and closer, two steady human footsteps walking straight into the sun.",
                        "next": "b3_a05_e07",
                    },
                    {
                        "text": "Opening your new sensory skin wide to the planetary vibration floods your ears with the thunder of distant mining rigs and windtraps. You clamp down your focus before the roar splits your concentration.",
                        "next": "b3_a09_e07",
                    },
                    {
                        "text": "Listening through the desert's living membrane confirms what no spy in Arrakeen dares whisper: the blind Preacher walks without fear of Shai-Hulud because the sand still recognizes the stride of Muad'Dib.",
                        "next": "b3_a05_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a04_e24",
        "title": "The First Leap Toward the Qanats",
        "prose": (
            '"At Shuloch I shed the thin mortality of a duke\'s son and stepped into the desert\'s own furnace; whoever seeks the boy I was must dig beneath that morning\'s sand." '
            "--The Stolen Journals.\n\n"
            "You rise from the hollow where nine-year-old Leto Atreides surrendered human fragility forever. "
            "Harum's inner council stands ordered and silent behind your brow; the sandtrout carapace drinks the fierce desert sun with humming kinetic hunger. "
            "Ahead wait Alia's gleaming water-catchment qanats—and far across the burning erg, a blind Preacher wearing your father's ruined face."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Bound straight toward Alia's northern water-catchment qanats to shatter her wet empire and wake the slumbering Fremen.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your bounding leaps eat the golden dunes like a falling meteor aimed straight at the lush northern rim. Word of an unkillable Demon of the Dunes will strike Arrakeen long before dusk.",
                        "next": "b3_a05_e08",
                    },
                    {
                        "text": "Racing straight toward the irrigated basins draws every patrol thopter in the northern sector into screeching pursuit. You dive smoothly beneath a dune crest, relishing the shock rippling through Alia's court.",
                        "next": "b3_a05_e01",
                    },
                    {
                        "text": "Choosing the qanats first guarantees open war with Alia's Regency—yet also fulfills Jessica's deepest dread, turning her grandson into an ecological storm no Bene Gesserit council can ever leash.",
                        "next": "b3_a09_e08",
                    },
                ],
            },
            {
                "text": "Turn across the deep southern erg to intercept the blind Preacher first and confront Paul Muad'Dib flesh to flesh.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You angle swiftly along the sun-baked wind-ridges where a tattered guide leads a sightless giant through open sand. Father and son will weigh the terrible Golden Path under bare Arrakis sky at last.",
                        "next": "b3_a05_e01",
                    },
                    {
                        "text": "Seeking the Preacher delays your strike against Alia's priests while her purges tighten around Sietch Tabr. Still, you know no dynasty can stand until the dead legend of Muad'Dib speaks his final peace.",
                        "next": "b3_a09_e08",
                    },
                    {
                        "text": "Running south to meet the blind prophet awakens a quiet ache inside Harum's calm assembly—for even wearing three millennia of armor, a son still hungers for his father to understand why he leaped.",
                        "next": "b3_a05_e08",
                    },
                ],
            },
            {
                "text": "Sweep wide past the smuggler ridges to signal Gurney Halleck that Jessica's trial succeeded and Arrakeen's storm begins.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Circling high above Jacurutu's outer outcrop, you leave one unmistakable stone cairn and vanish at blinding speed—letting Gurney witness with his own stunned eyes that Paul's son rides free of Abomination.",
                        "next": "b3_a09_e08",
                    },
                    {
                        "text": "Looping back near Fondak's ridges nearly draws a panicked lasgun volley from Namri's surviving pickets. You vault cleanly over a thirty-meter sandstone crag, leaving their shouted curses buried in swirling dust.",
                        "next": "b3_a05_e08",
                    },
                    {
                        "text": "Alerting Gurney pulls the old Caladan veterans straight into the gathering rebellion around Arrakeen's Great Square—ensuring that when the bronze Temple doors finally crack, honor will still stand beside power.",
                        "next": "b3_a05_e01",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Align your leap with the exact convergence of Preacher, qanat ruin, and Arrakeen riot along the Golden Path.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Every vector clicks into crystalline alignment across the burning dunes—the crumbling canals, the blind father's tears, Ghanima's awakening, and Alia's high window. You launch skyward into three thousand years of history.",
                        "next": "b3_a05_e08",
                    },
                    {
                        "text": "Locking so many turbulent threads at full sprint draws a hot silver ring across your indigo pupils. You hit the next dune crest hard, scattering glittering quartz while the living carapace sings around your heart.",
                        "next": "b3_a09_e08",
                    },
                    {
                        "text": "Seeing the full convergence grants unshakable momentum, yet leaves one deliberate, luminous blank spot waiting beyond the horizon—the unseen human future you have just given up your skin to protect.",
                        "next": "b3_a05_e01",
                    },
                ],
            },
        ],
    },
]

