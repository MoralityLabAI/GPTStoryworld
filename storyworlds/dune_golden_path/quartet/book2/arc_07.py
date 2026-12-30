#!/usr/bin/env python3
"""Dune Messiah · Book II of The Golden Path (10,205–10,207 AG) — Arc 07.

24 bespoke SweepWeave 0.1.9 encounters (b2_a07_e01 .. b2_a07_e24):
Zensunni philosophical duels between Paul and Hayt, Alia's lethal level-eleven
training dummy, Alia's forbidden spice overdose in Hayt's arms, and the creeping
whisper of ancestors inside her mind.
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    # ------------------------------------------------------------------
    # TIER 1 (e01..e08): Zensunni Philosophical Duels Between Paul & Hayt
    # ------------------------------------------------------------------
    {
        "id": "b2_a07_e01",
        "title": "The Steel-Eyed Dialectic in the Cloister",
        "prose": (
            "\"To know a trap is already to stand partway inside its jaws; only the fool believes sight alone confers freedom.\" "
            "— Zensunni Commentary of the Ghola Hayt. Moonlight drops white rectangles across the basalt floor of your northern "
            "cloister as Hayt paces beside you, his Tleilaxu metal eyes catching cold sparks from the glowglobes. He carries "
            "Duncan Idaho's coiled shoulders yet speaks with the clipped paradoxes of a Mentat philosopher. Beyond the lattice, "
            "Alia watches silently while desert wind rattles the spice-scented palms."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Challenge Hayt to prove that a resurrected ghola possesses any will outside the Tleilaxu design.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt bows with dry Zensunni courtesy, observing that a sword forged by enemies still cuts the throat "
                            "its wielder selects. His silver lenses narrow as he acknowledges your sharp grasp of imperial traps."
                        ),
                        "next": "b2_a07_e09",
                    },
                    {
                        "text": (
                            "The ghola counters that your own golden vision binds you far more tightly than any axolotl tank "
                            "bound him. Alia lets out a brittle breath behind the screen, unsettled by his quiet audacity."
                        ),
                        "next": "b2_a07_e10",
                    },
                    {
                        "text": (
                            "Though Hayt concedes the logic aloud, a faint tremor crosses his jaw—as if arguing for his own "
                            "slavery stirred an older, fiercer ghost buried beneath Tleilaxu conditioning that neither of you can yet name."
                        ),
                        "next": "b2_a07_e11",
                    },
                ],
            },
            {
                "text": "Concede that prescience traps the oracle and ask Hayt how a Zensunni walks without a map.",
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
                            "Hayt's severe mouth softens into a shadow of old Duncan's grin as he quotes the Wanderer's Sutras: "
                            "the foot learns the dune only by yielding to its slope. Briefly, the cloister feels unguarded."
                        ),
                        "next": "b2_a07_e10",
                    },
                    {
                        "text": (
                            "He warns sharply that humility spoken by an Emperor who commands sixty-one billion graves sounds "
                            "like luxury. Alia steps into the moonlight, irritated that you invite a Tleilaxu creature to lecture the Throne."
                        ),
                        "next": "b2_a07_e11",
                    },
                    {
                        "text": (
                            "Your confession loosens something unseen in Hayt's Mentat posture; later you realize he was not "
                            "comforting you at all, but testing whether grief had finally cracked the bronze shell of Muad'Dib's certainty."
                        ),
                        "next": "b2_a07_e09",
                    },
                ],
            },
            {
                "text": "Turn the question onto Alia behind the lattice and demand whether pre-born memory solves Hayt's riddle.",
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
                            "Alia glides from shadow with practiced composure, declaring that memory is only stone until living "
                            "will carves it. Hayt inclines his head toward her with unmistakable fascination glittering across his steel irises."
                        ),
                        "next": "b2_a07_e11",
                    },
                    {
                        "text": (
                            "Your sister flinches at being dragged into a philosophical snare, snapping that neither brother nor "
                            "ghola understands the clamor inside her skull. The cloister air turns cold with sudden sibling hostility."
                        ),
                        "next": "b2_a07_e09",
                    },
                    {
                        "text": (
                            "Alia answers in an eerily mature cadence that does not belong to a sixteen-year-old girl, and Hayt "
                            "catches the discrepancy instantly—filing the vocal shift away behind his unreadable, reflective stare."
                        ),
                        "next": "b2_a07_e10",
                    },
                ],
            },
            {
                "text": "[MENTAT] Dissect the hidden syllogism inside Hayt's koan to expose the Tleilaxu trigger buried beneath his courtesy.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "You unwind three nested premises in rapid Mentat cadence until Hayt freezes mid-stride, startled by "
                            "the precision of your projection. He admits openly that the masters of Bene Tleilax shaped his tongue as a scalpel."
                        ),
                        "next": "b2_a07_e09",
                    },
                    {
                        "text": (
                            "Hayt parries each deduction with counter-axioms of dizzying speed, proving his own Mentat cortex "
                            "was honed expressly to outrun Atreides suspicion. Alia watches the verbal fencing with wide, feverish delight."
                        ),
                        "next": "b2_a07_e11",
                    },
                    {
                        "text": (
                            "Your proof isolates the exact pause where Hayt's speech skips a beat, yet the discovery unsettles "
                            "you: his true threat is not hatred of House Atreides, but the unbearable mercy of his lingering love."
                        ),
                        "next": "b2_a07_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e02",
        "title": "The Practice Kinjal and the Dead Hand",
        "prose": (
            "Dawn mist evaporates from the inner courtyard where black-painted fighting posts stand scarred by Fedaykin knives. "
            "You toss Hayt a weighted wooden practice kinjal without warning; his left hand snatches the hilt from midair in "
            "the exact reverse-grip Duncan Idaho taught you beneath Caladan's rain. For two heartbeats the ghola stares at his "
            "own fingers as though they belonged to a stranger. Nearby, Stilgar keeps his palm resting casually atop his real blade."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Press immediately into a fast Caladan sparring sequence to wake the swordmaster sleeping inside his muscles.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Wood clacks against wood in blinding cadence as Hayt pivots on his heel, blocking a feint only "
                            "Ginaz masters know. Sweat beads his temples while Stilgar mutters a wary Fremen blessing against ghosts."
                        ),
                        "next": "b2_a07_e10",
                    },
                    {
                        "text": (
                            "Hayt deliberately lowers his wooden point and takes your strike across his forearm, refusing to "
                            "let nostalgia puppet his limbs. He reminds you coldly that forcing a resurrection invites madness."
                        ),
                        "next": "b2_a07_e11",
                    },
                    {
                        "text": (
                            "Mid-parry, his shoulder dips a fraction lower than Duncan's ever did—a subtle Tleilaxu correction "
                            "wired into his cerebellum that reveals his resurrected reflexes were tuned for a single fatal opening."
                        ),
                        "next": "b2_a07_e12",
                    },
                ],
            },
            {
                "text": "Order Hayt to drop the wooden blade and debate instead why flesh remembers what the mind refuses.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "He lays the practice kinjal precisely across the flagstones and answers that nerve-paths are "
                            "stubborn historians. Stilgar relaxes a fraction, preferring quiet philosophy to blades spinning near his Emperor."
                        ),
                        "next": "b2_a07_e11",
                    },
                    {
                        "text": (
                            "Stilgar scowls openly, declaring that a warrior who only talks of knives grows soft as an "
                            "off-world clerk. Hayt's steel eyes flicker between you and the Naib, gauging the widening rift."
                        ),
                        "next": "b2_a07_e12",
                    },
                    {
                        "text": (
                            "Even empty-handed, Hayt's thumb keeps tracing the vanished callus where Duncan's ring once sat—"
                            "betraying that the ghola studies his own resurrected body with the same clinical dread you hide."
                        ),
                        "next": "b2_a07_e10",
                    },
                ],
            },
            {
                "text": "Invite Stilgar to test Hayt's balance in Fremen knife-stance so the desert judges what Caladan made.",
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
                            "Stilgar circles low with desert economy while Hayt adapts within four breaths, yielding ground like "
                            "blown sand rather than stone. The Naib nods curtly, granting the ghola grudging warrior respect."
                        ),
                        "next": "b2_a07_e12",
                    },
                    {
                        "text": (
                            "Stilgar's fierce feint nearly sweeps Hayt's boots out from under him, and the old Fremen spits "
                            "into the dust—insisting no Tleilaxu vat can breed the water-discipline of a true sietch fighter."
                        ),
                        "next": "b2_a07_e10",
                    },
                    {
                        "text": (
                            "Watching the bout, you notice Hayt deliberately hides half his speed from Stilgar, allowing the "
                            "Naib to feel superior so the imperial guard will underestimate how swiftly a ghola can strike."
                        ),
                        "next": "b2_a07_e11",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Shift inside Hayt's blink-interval to read his carotid pulse and nerve-latency before his blade settles.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your fingertips brush his wrist faster than sight, confirming an unnaturally calm heartbeat beneath "
                            "blazing prana-bindu speed. Hayt exhales in quiet admiration, recognizing the full terror of Bene Gesserit training."
                        ),
                        "next": "b2_a07_e10",
                    },
                    {
                        "text": (
                            "Hayt pivots out of your blind flank with impossible acceleration, reminding you that Tleilaxu "
                            "myelin enhancement narrowed the gap between mortal reflex and Weirding grace. Stilgar's hand freezes on his hilt."
                        ),
                        "next": "b2_a07_e12",
                    },
                    {
                        "text": (
                            "At contact your nerves register a brief, unmistakable spike of protective panic in his blood—"
                            "not killer's adrenaline, but the phantom agony of a man who still remembers dying in a cave for you."
                        ),
                        "next": "b2_a07_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e03",
        "title": "Jessica's Sealed Dispatch from Caladan",
        "prose": (
            "A Guild courier cylinder smells faintly of sea-salt and Caladan moss when you crack its Atreides wax in the quiet "
            "study. Lady Jessica's micro-script burns with restrained alarm: the Sisterhood dreads both the Tleilaxu ghola walking "
            "your halls and the pre-born daughter ruling your Temple. She warns that Reverend Mothers never allow an Abomination "
            "to mature unchecked, and asks sharply whether you still guard Alia's solitude or merely spend her like coinage."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Send back a defiant Atreides reply rejecting Wallach IX's terror of Alia and claiming sovereignty over her mind.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "You seal the ridulian crystal with Duke Leto's hawk signet, affirming that Arrakis will never "
                            "submit its children to Sisterhood euthanasia. Alia learns of your defense and stands noticeably taller at vespers."
                        ),
                        "next": "b2_a07_e11",
                    },
                    {
                        "text": (
                            "Even across light-years you feel Jessica's fierce disappointment—she knows pride alone never held "
                            "back an ancestral flood, and your defiance leaves Alia believing no discipline can bind a goddess."
                        ),
                        "next": "b2_a07_e12",
                    },
                    {
                        "text": (
                            "When the courier departs, you catch a tiny pinprick along the cylinder's rim: someone inside your "
                            "own Keep already read Jessica's warning before the seal ever reached your desk."
                        ),
                        "next": "b2_a07_e13",
                    },
                ],
            },
            {
                "text": "Accept Jessica's clinical assessment and institute strict Bene Gesserit observation rituals around Alia's quarters.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Silent monitors begin logging Alia's pulse-rates, sleep intervals, and spice intake according to "
                            "Wallach IX protocols. Your mother's distant counsel brings cold order back into a palace drunk on miracles."
                        ),
                        "next": "b2_a07_e12",
                    },
                    {
                        "text": (
                            "Alia discovers the discreet chimes and shatters two obsidian urns in fury, accusing you of turning "
                            "our mother's cowardice into a cage while Jessica hides comfortably beside Caladan's safe waves."
                        ),
                        "next": "b2_a07_e13",
                    },
                    {
                        "text": (
                            "Reviewing the first ledger, you realize Alia calmly forged her own metabolic readouts using "
                            "prana-bindu control—teaching you how easily a pre-born mind outmaneuvers the Sisterhood's ancient gauges."
                        ),
                        "next": "b2_a07_e11",
                    },
                ],
            },
            {
                "text": "Share Jessica's exact letter openly with Alia so mother and daughter face the peril without courtly lies.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia reads the damp-scented parchment twice without flinching, then presses it briefly against "
                            "her cheek. Candor strips away some of her defensive hauteur, letting her own small voice surface."
                        ),
                        "next": "b2_a07_e13",
                    },
                    {
                        "text": (
                            "Bitterness curls Alia's mouth as she mocks Jessica for fleeing the desert after pouring the Water "
                            "of Life into an unborn womb. The letter widens the abyss separating Caladan from Arrakeen."
                        ),
                        "next": "b2_a07_e11",
                    },
                    {
                        "text": (
                            "Halfway through the page Alia corrects a grammatical quirk in Jessica's handwriting before reaching "
                            "the line—showing you she no longer distinguishes the living mother on Caladan from the phantom inside her."
                        ),
                        "next": "b2_a07_e12",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Cross-check Jessica's warning against your own ancestral vault to test whether Abomination leaves a telltale harmonic.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Turning inward, you inspect the sealed gallery of male and female forebears and isolate the subtle "
                            "undertone of parasitic hunger—arming yourself with an exact diagnostic before Alia slips past rescue."
                        ),
                        "next": "b2_a07_e11",
                    },
                    {
                        "text": (
                            "The inner vault roars back with thousand-voiced resentment at your intrusion, reminding you that "
                            "even the Kwisatz Haderach walks on thin ice above the same dark chasm swallowing his sister."
                        ),
                        "next": "b2_a07_e13",
                    },
                    {
                        "text": (
                            "Among the muffled echoes you catch a heavy, familiar sneer carrying Giedi Prime's oily cadence—"
                            "confirming Jessica feared the wrong ghost, for the predator waiting inside Atreides blood is Harkonnen."
                        ),
                        "next": "b2_a07_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e04",
        "title": "The Paradox of the Predicted Step",
        "prose": (
            "In the vaulted wind-garden atop the Keep, water trickles across carved granite basins at a cost that could buy "
            "three Fremen sietches. Hayt stops beside a flowering jasmine bush and asks his sharpest Zensunni riddle yet: if "
            "Muad'Dib sees tomorrow's footfall today, does he walk toward destiny or flee from it? His metal irises reflect the "
            "amber dusk while Chani lingers near the archway, listening for any crack in your weary iron calm."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_duncan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Answer that the oracle walks a narrow ridge between worse extinctions, choosing pain so humanity breathes.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt listens without interruption, recognizing the heavy arithmetic behind your crown. Beside the "
                            "archway, Chani's shoulders ease slightly as your voice recovers the calm authority of Sietch Tabr."
                        ),
                        "next": "b2_a07_e12",
                    },
                    {
                        "text": (
                            "The ghola replies softly that every tyrant in human archives justified slaughter by claiming worse "
                            "monsters waited down the unseen road. Chani tightens her shawl, angered by the razor inside his tone."
                        ),
                        "next": "b2_a07_e13",
                    },
                    {
                        "text": (
                            "Your own certainty echoes hollowly across the granite water, because you know the narrowest ridge "
                            "ahead requires an inhuman metamorphosis you still lack the stomach to name aloud before Chani."
                        ),
                        "next": "b2_a07_e14",
                    },
                ],
            },
            {
                "text": "Admit that perfect foresight turns a living man into an actor reading lines he despises.",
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
                            "Hayt bows lower than before, whispering that only a prisoner who names his bars can begin "
                            "searching for a file. Chani steps forward to lay warm desert fingers gently over your forearm."
                        ),
                        "next": "b2_a07_e13",
                    },
                    {
                        "text": (
                            "He challenges you immediately: if you hate the script, drop the crown tonight and vanish into "
                            "the dunes. Silence falls heavily across the garden because both of you know you will not."
                        ),
                        "next": "b2_a07_e14",
                    },
                    {
                        "text": (
                            "Chani smiles gently at your honesty, yet the flicker in Hayt's silver optics shows he just "
                            "calculated the exact emotional lever by which a conspirator could make an Emperor welcome his own ruin."
                        ),
                        "next": "b2_a07_e12",
                    },
                ],
            },
            {
                "text": "Ask Hayt why the Tleilaxu taught a resurrected blade Zensunni philosophy instead of mere assassination.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt touches a jasmine petal and explains that poison kills flesh, whereas a clean question "
                            "dismantles an empire's faith from within. His candor earns an involuntary flash of respect from you."
                        ),
                        "next": "b2_a07_e14",
                    },
                    {
                        "text": (
                            "He deflects with a dry riddle about clay asking the potter why the glaze was blue, frustrating "
                            "Chani until she urges you sharply to lock the Tleilaxu spy in the lower dungeons."
                        ),
                        "next": "b2_a07_e12",
                    },
                    {
                        "text": (
                            "As he speaks of dismantling gods, you realize the Tleilaxu overreached: Zensunni doubt also "
                            "erodes the masters' own hypnotic walls, turning their manufactured assassin into a philosopher who can choose."
                        ),
                        "next": "b2_a07_e13",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Deliberately blur the next three minutes of time-sight to test whether Hayt moves inside the blind eddy.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Releasing your iron grip on the oracle, you feel an exhilarating rush of genuine surprise as "
                            "Hayt steps left instead of right. For three breaths the Keep stops feeling like a tomb."
                        ),
                        "next": "b2_a07_e12",
                    },
                    {
                        "text": (
                            "Cold fog instantly rushes through the unguarded gap—carrying Navigator Edric's murky interference "
                            "and reminding you how swiftly hidden assassins exploit every moment Muad'Dib lowers his prescient shield."
                        ),
                        "next": "b2_a07_e14",
                    },
                    {
                        "text": (
                            "Inside the brief blur you glimpse something terrifyingly bright: Hayt is not merely veiled by "
                            "Edric's conspiracy, but stands at a hinge where his awakening could shatter the timeline altogether."
                        ),
                        "next": "b2_a07_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e05",
        "title": "Metal Eyes in the Spice-Lamp Glow",
        "prose": (
            "\"A Mentat does not ask whether he is loyal; he asks which premise makes betrayal mathematically inevitable.\" "
            "— Imperial Intelligence Note on the Ghola Hayt. Late after midnight, blue spice-oil lamps hiss inside your war "
            "chamber while Hayt spreads casualty tallies from three rebellious worlds across the plaz table. His Tleilaxu eyes "
            "never blink as he reads the tiny tremor beneath your lower eyelid, then asks softly whether you keep him close "
            "to heal an old wound or to study the knife."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Assign Hayt to audit the Qizarate's secret casualty books so his Mentat coldness serves restraint.",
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
                            "Hayt aligns the parchment strips with crisp precision, uncovering two unauthorized legionary "
                            "levies before the oil lamps gutter. Even Princess Irulan's spies acknowledge the ghola's lethal administrative clarity."
                        ),
                        "next": "b2_a07_e13",
                    },
                    {
                        "text": (
                            "He objects that auditing a flood with an abacus changes nothing while your priests preach holy "
                            "fire in your name. His blunt arithmetic cuts deeper than any rebel pamphlet."
                        ),
                        "next": "b2_a07_e14",
                    },
                    {
                        "text": (
                            "Handing him the ledgers gives Hayt full visibility into your troop deployments—yet you notice he "
                            "redacts three vulnerable sietch coordinates before filing copies where Irulan's couriers might glimpse them."
                        ),
                        "next": "b2_a07_e15",
                    },
                ],
            },
            {
                "text": "Tell Hayt flatly that you keep him near because every Atreides watches the enemy's finest gift.",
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
                            "A clipped, metallic gleam answers in Hayt's gaze as he accepts the harsh bargain without flinching. "
                            "Clear hostility is simpler to navigate than counterfeit affection inside an imperial court."
                        ),
                        "next": "b2_a07_e14",
                    },
                    {
                        "text": (
                            "Your bluntness hardens the wall between you; Hayt retreats into formal Mentat deference, withholding "
                            "the subtle intuitive leaps that once belonged to Duncan Idaho's wild heart."
                        ),
                        "next": "b2_a07_e15",
                    },
                    {
                        "text": (
                            "Outside the chamber door, Irulan's informant reports your suspicion back to the conspirators—"
                            "inadvertently convincing Scytale to accelerate the hidden compulsion already ticking inside Hayt's skull."
                        ),
                        "next": "b2_a07_e13",
                    },
                ],
            },
            {
                "text": "Confess quietly that you missed Duncan's honest voice in a palace full of kneeling sycophants.",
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
                            "Hayt goes utterly motionless above the casualty rolls, the blue lamp-flame reflecting like twin "
                            "stars on his forged corneas. When he speaks again, his tone carries a warmer, older rasp."
                        ),
                        "next": "b2_a07_e15",
                    },
                    {
                        "text": (
                            "He warns you sternly never to confuse grief with wisdom, insisting that Duncan died in the "
                            "desert caves and no sentimentality can summon a dead man back from vat-grown cells."
                        ),
                        "next": "b2_a07_e13",
                    },
                    {
                        "text": (
                            "Your admission strikes an invisible fault line inside Hayt's mind: the Tleilaxu counted on your "
                            "guilt weakening you, never imagining that genuine brotherhood could fracture their own mental shackles."
                        ),
                        "next": "b2_a07_e14",
                    },
                ],
            },
            {
                "text": "[MENTAT] Run a three-variable Bayesian projection aloud on Hayt's own survival odds if the Wallach conspiracy succeeds.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "You lay out the cold numbers showing the Bene Tleilax discard spent gholas like cracked vials "
                            "once an Emperor falls. Hayt verifies every decimal silently, his allegiance tipping subtly toward Atreides survival."
                        ),
                        "next": "b2_a07_e13",
                    },
                    {
                        "text": (
                            "Hayt smiles bleakly and adjusts your denominator downward, pointing out that a man who has already "
                            "died once cannot be bribed with longevity. Your cold math bounces off his Zensunni detachment."
                        ),
                        "next": "b2_a07_e15",
                    },
                    {
                        "text": (
                            "In correcting your third variable, Hayt inadvertently cites a Tleilaxu pricing metric for Guild "
                            "bribery—handing you a priceless vector straight back toward Scytale and Navigator Edric's hidden purse."
                        ),
                        "next": "b2_a07_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e06",
        "title": "The Empty Stool of the Old Swordmaster",
        "prose": (
            "Inside the private armory, Duncan Idaho's scarred leather stool still sits beside the whetstone rack where nobody "
            "dares move it. Hayt enters bearing a sealed pouch of melange incense from Alia's Temple and halts two paces from "
            "the worn bench. His metal eyes measure the faint notches carved by a Ginaz blade years before Arrakis drowned in "
            "pilgrims. You watch his breath catch—just once—as past and present scrape together like dry flint."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Invite Hayt to sit upon Duncan's stool and claim whatever fragments of Caladan still answer his touch.",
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
                            "Hayt lowers himself slowly onto the worn leather, his fingers brushing the notched crossbar with "
                            "startled familiarity. For one breathless instant the Tleilaxu mask slips and Caladan's rain seems near."
                        ),
                        "next": "b2_a07_e14",
                    },
                    {
                        "text": (
                            "He refuses stiffly, stepping backward until his shoulders meet the stone rack. Sitting in a dead "
                            "man's chair, he tells you sharply, is how ghosts devour the living."
                        ),
                        "next": "b2_a07_e15",
                    },
                    {
                        "text": (
                            "As Hayt touches the wood, a sharp spike of phantom vertigo forces him to brace his palm—proving "
                            "the dormant memory-engrams are neither dead nor harmless, merely waiting for unbearable emotional pressure."
                        ),
                        "next": "b2_a07_e16",
                    },
                ],
            },
            {
                "text": "Have the old stool burned in the courtyard brazier so Hayt serves as himself rather than a shadow.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Dry leather crackles cleanly into grey ash under desert wind, and Hayt watches the smoke rise "
                            "with austere Zensunni approval. Letting go of relics clears the air between sovereign and advisor."
                        ),
                        "next": "b2_a07_e15",
                    },
                    {
                        "text": (
                            "An unexpected flash of anger crosses Hayt's composed brow before he masters it; even a ghola who "
                            "denies his former life resents watching his lone monument reduced to cinders."
                        ),
                        "next": "b2_a07_e16",
                    },
                    {
                        "text": (
                            "Later, sifting the cooled brazier, a servant recovers a melted bronze rivet bearing Lady Jessica's "
                            "old Caladan ward-mark—reminding you how deeply your mother's past choices still inhabit every room."
                        ),
                        "next": "b2_a07_e14",
                    },
                ],
            },
            {
                "text": "Question Hayt about Alia's frequent visits to the armory and why she sends him carrying Temple incense.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt replies with calm precision that your sister seeks an interlocutor who does not kneel "
                            "before her title. His answer strips away court gossip and exposes Alia's aching human isolation."
                        ),
                        "next": "b2_a07_e16",
                    },
                    {
                        "text": (
                            "His silver gaze cools instantly as he reminds you that the Priestess of Arrakeen answers to "
                            "no brother's leash. You sense a fierce, unexpected protectiveness already forming around Alia."
                        ),
                        "next": "b2_a07_e14",
                    },
                    {
                        "text": (
                            "He mentions almost casually that Alia has begun sparring with the mechanical dummy past midnight—"
                            "planting the first cold warning that your sister is hunting danger to drown out inner voices."
                        ),
                        "next": "b2_a07_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e07",
        "title": "Alia Behind the Obsidian Lattice",
        "prose": (
            "Carved obsidian screens separate the royal gallery from the lower courtyard where Hayt spars mentally with visiting "
            "Qizarate scholars. You find Alia standing barefoot on the cool flagstones behind the fretwork, her emerald robes "
            "trailing dust while her gaze tracks every economy of Hayt's lean wrists. She is sixteen by the calendar, yet "
            "her eyes carry the bruised fatigue of ten thousand matriarchs who never chose to share one adolescent pulse."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Warn Alia gently that Hayt is a Tleilaxu instrument forged to find soft seams in Atreides armor.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia leans her forehead briefly against the carved stone, conceding that she knows the danger "
                            "better than any Mentat. Brotherly candor keeps her anchored beside you a little longer."
                        ),
                        "next": "b2_a07_e15",
                    },
                    {
                        "text": (
                            "She spins on her heel with flashing eyes, snapping that you married political convenience while "
                            "forbidding her the single man in Arrakeen who looks at her without trembling."
                        ),
                        "next": "b2_a07_e16",
                    },
                    {
                        "text": (
                            "As she whispers Hayt's name, a subtle chorus of ancient women seems to sigh beneath her breath—"
                            "revealing that it is not only Alia's lonely heart hungering for a male anchor, but her passengers too."
                        ),
                        "next": "b2_a07_e09",
                    },
                ],
            },
            {
                "text": "Encourage Alia to walk openly with Hayt rather than hiding behind screens like a veiled oracle.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Surprise softens Alia's sharp jaw into genuine youth as she thanks you and steps down toward "
                            "the sunlit arcade. Watching Hayt greet her as an equal calms the restless tension in her stance."
                        ),
                        "next": "b2_a07_e16",
                    },
                    {
                        "text": (
                            "Temple deacons watching from the colonnade murmur scandalized warnings at the Saint conversing "
                            "unguarded with an unclean Tleilaxu construct. Your leniency hands Korba's priests fresh gossip."
                        ),
                        "next": "b2_a07_e09",
                    },
                    {
                        "text": (
                            "Down in the courtyard Hayt notices your silhouette above the lattice and executes a tiny, "
                            "ironic bow—knowing full well you just placed your sister inside the blast radius of his conditioning."
                        ),
                        "next": "b2_a07_e15",
                    },
                ],
            },
            {
                "text": "Ask Alia directly why she has stopped attending the morning spice-trance briefings with your council.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "She admits in a clipped whisper that the future has grown cloudy wherever Hayt and the Guild "
                            "conspirators tread, leaving her frustrated and restless inside the vast basalt Temple."
                        ),
                        "next": "b2_a07_e09",
                    },
                    {
                        "text": (
                            "Alia bristles instantly, declaring that she sees enough blood in her own dreams without sitting "
                            "beside greybeards who beg her to bless taxes and troop barges."
                        ),
                        "next": "b2_a07_e15",
                    },
                    {
                        "text": (
                            "Her pupils dilate slightly when she mentions blurred prescience—tipping you off that she has "
                            "already begun considering a heavier, forbidden dose of raw melange to tear open the veil."
                        ),
                        "next": "b2_a07_e16",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop a soft, maternal harmonic beneath your greeting to test how many personalities flinch inside Alia.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia steadies her diaphragm immediately and mirrors your pitch with wicked amusement, proving "
                            "her own ego still holds the helm tightly against the Bene Gesserit triggers buried in her nerves."
                        ),
                        "next": "b2_a07_e15",
                    },
                    {
                        "text": (
                            "Fury blazes across her young face as she warns you never to aim Jessica's training-leash at "
                            "her throat again. The obsidian gallery rings with the sudden clash of two Atreides wills."
                        ),
                        "next": "b2_a07_e09",
                    },
                    {
                        "text": (
                            "Her body obeys for half a heartbeat before snapping free—and in that sliver of hesitation, a "
                            "coarse, masculine chuckle seems to rattle deep behind her vocal cords, gone before she blinks."
                        ),
                        "next": "b2_a07_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e08",
        "title": "The Zensunni Koan of the Unborn River",
        "prose": (
            "Hot afternoon air hums across the dry aqueduct terrace where you and Hayt conclude your week of philosophical "
            "fencing. Below, Arrakeen's sandstone rooftops shimmer beneath drifting melange dust while Temple bells toll "
            "the ninth hour. Hayt poses a final Zensunni koan: when a river knows every canyon before rain falls, can water "
            "still quench thirst? Down inside the Keep's basement gymnasium, the metallic whine of a combat dummy begins."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Reply that water quenches thirst only by flowing forward, even if the riverbed carves bone.",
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
                            "Hayt bows with quiet solemnity, acknowledging that a sovereign who accepts erosion may still "
                            "survive it. Both of you turn toward the stairwell as the metallic hum below climbs a sharper pitch."
                        ),
                        "next": "b2_a07_e16",
                    },
                    {
                        "text": (
                            "He challenges your metaphor cleanly, observing that rivers drown villages without malice while "
                            "an Emperor chooses every dike he breaks. The debate ends unresolved beneath the ringing bells."
                        ),
                        "next": "b2_a07_e09",
                    },
                    {
                        "text": (
                            "Even as you speak of inevitable flow, the distant sound of Alia's practice machinery reminds you "
                            "that someone beneath this very floor is already trying to dam her own terrible torrent by force."
                        ),
                        "next": "b2_a07_e10",
                    },
                ],
            },
            {
                "text": "Shatter the koan by pouring your ceremonial teacup onto the dusty parapet and walking downstairs.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt laughs aloud—a genuine, unguarded sound that startles the terrace guards—declaring your "
                            "gesture the purest Zensunni rebuttal he has witnessed since waking from the Tleilaxu tanks."
                        ),
                        "next": "b2_a07_e09",
                    },
                    {
                        "text": (
                            "Nearby Fremen sentries stiffen at wasted moisture soaking into bare stone, reminding you that "
                            "philosophical theater carries a bitter price among desert folk who still measure life in drops."
                        ),
                        "next": "b2_a07_e10",
                    },
                    {
                        "text": (
                            "Stepping into the cool stairwell, you notice Hayt pausing just long enough to press one fingertip "
                            "into the evaporating tea—an old Fremen habit Duncan learned in Sietch Tabr that Hayt shouldn't know."
                        ),
                        "next": "b2_a07_e16",
                    },
                ],
            },
            {
                "text": "Ask Hayt to accompany you straight to the subterranean gymnasium before Alia pushes her training too far.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt falls into step at your left shoulder with effortless martial synchronization, his Mentat "
                            "senses already calculating the blade-velocity whining behind the vaulted bronze doors below."
                        ),
                        "next": "b2_a07_e10",
                    },
                    {
                        "text": (
                            "He warns you softly that bursting into Alia's sanctuary with a guardian in tow will make her "
                            "notch the training dummy higher out of sheer wounded pride."
                        ),
                        "next": "b2_a07_e16",
                    },
                    {
                        "text": (
                            "Descending the stone steps, you see Hayt's pupils narrow toward the bronze doorway with unmistakable "
                            "urgency—telling you he already fears what stalks your sister in the quiet hours."
                        ),
                        "next": "b2_a07_e09",
                    },
                ],
            },
        ],
    },
    # ------------------------------------------------------------------
    # TIER 2 (e09..e16): Level-Eleven Dummy & Forbidden Spice Overdose
    # ------------------------------------------------------------------
    {
        "id": "b2_a07_e09",
        "title": "The Subterranean Gymnasium of the Keep",
        "prose": (
            "\"Pain is an honest counterweight when adulation threatens to lift the soul off solid ground.\" "
            "— Princess Irulan, Private Journals of Arrakeen. Beneath three stories of basalt, the royal gymnasium smells "
            "of heated machine oil, ozone, and sharp cinnamon sweat. In the center of the sprung mat stands an Ixian "
            "multi-armed fighting mechanoid gleaming with eight articulated rapier-limbs. Alia circles the chrome torso "
            "with a bare blade in each fist while Hayt watches from the observation rail, his Tleilaxu eyes measuring every gear-whine."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Step onto the mat edge and command Alia to keep the mechanoid capped at non-lethal training speed.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia halts with twin steel points dipped toward the floorboards, conceding with a wry smile that "
                            "even a Saint owes her Emperor one intact sister before evening prayers."
                        ),
                        "next": "b2_a07_e17",
                    },
                    {
                        "text": (
                            "Defiance flares across her cheekbones as she tells you safety breeds dull nerves—and dull nerves "
                            "cannot outrun the invisible choir pressing against her temples every time the gymnasium falls silent."
                        ),
                        "next": "b2_a07_e18",
                    },
                    {
                        "text": (
                            "Beside the iron rail, Hayt notes softly that Alia's gaze never left the brass speed-dial while "
                            "agreeing with you; obedience to a brother will not hold once you leave the room."
                        ),
                        "next": "b2_a07_e19",
                    },
                ],
            },
            {
                "text": "Stay quiet along the observation rail with Hayt and study why Alia craves mortal peril.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt whispers beside your ear that absolute focus on survival quiets inner noise better than any "
                            "drug. Watching Alia's fluid grace, you understand the terrible relief she buys with every parry."
                        ),
                        "next": "b2_a07_e18",
                    },
                    {
                        "text": (
                            "Alia catches sight of your silhouettes above the rail and snaps an angry slash across the dummy's "
                            "parry-bar, furious at being observed like a caged specimen in Wallach IX's menagerie."
                        ),
                        "next": "b2_a07_e19",
                    },
                    {
                        "text": (
                            "From the high rail you notice Hayt's knuckles have gone white on the bronze bar—not from Mentat "
                            "detachment, but from the visceral dread of seeing an Atreides child dance among live edges."
                        ),
                        "next": "b2_a07_e17",
                    },
                ],
            },
            {
                "text": "Offer to spar against Alia personally with blunted crysknives so human breath replaces cold Ixian gears.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia's taut shoulders drop at the familiar Atreides challenge, and for ten intense minutes "
                            "brother and sister trade desert footwork that sweeps the palace's suffocating incense from both minds."
                        ),
                        "next": "b2_a07_e19",
                    },
                    {
                        "text": (
                            "She refuses bitterly, saying you always hold back half a beat to spare her ribs whereas the "
                            "Ixian machine never flatters a goddess or flinches from spilling royal blood."
                        ),
                        "next": "b2_a07_e17",
                    },
                    {
                        "text": (
                            "Even while trading practice parries with you, Alia steals a glance toward Hayt on the rail—"
                            "measuring whether the ghola admires her lethal economy more than the Emperor's own."
                        ),
                        "next": "b2_a07_e18",
                    },
                ],
            },
            {
                "text": "[MENTAT] Inspect the Ixian mechanoid's torque-relays and blade-edge tolerances to calculate its exact kill-envelope.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your rapid structural scan exposes a hairline timing-drift in the sixth wrist-servo that turns "
                            "standard patterns unpredictable above level nine. Alia listens sharply, honoring precision over lectures."
                        ),
                        "next": "b2_a07_e17",
                    },
                    {
                        "text": (
                            "Alia smiles like a shark when you report the dangerous servo-drift and thanks you for confirming "
                            "the machine still holds surprises capable of testing Bene Gesserit prana-bindu."
                        ),
                        "next": "b2_a07_e19",
                    },
                    {
                        "text": (
                            "Checking the manufacturer's serial stamp beneath the housing, you discover an unauthorized palace "
                            "armorer silently swapped the blunt practice tips for honed plasteel edges two weeks ago."
                        ),
                        "next": "b2_a07_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e10",
        "title": "Eleven Notches on the Brass Selector",
        "prose": (
            "Alia discards her emerald robe onto the stone bench until she stands completely bare upon the warm gymnasium "
            "mat—stripped not for vanity, but so no fold of fabric can snag a steel wrist at lethal velocity. Her slender "
            "fingers twist the mechanoid's brass dial past level nine, past the crimson warning stop at ten, clicking solidly "
            "into level eleven. No living swordmaster in the Imperium drills at eleven. Hayt's intake of breath cuts the stillness."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Reach for the wall kill-switch immediately before the eight steel arms accelerate into lethal resonance.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your palm slams the brass cutoff half a second before engagement, dropping the mechanoid's arms "
                            "with a dead hiss. Alia trembles with thwarted adrenaline yet concedes you saved her from reckless pride."
                        ),
                        "next": "b2_a07_e18",
                    },
                    {
                        "text": (
                            "Alia intercepts your wrist in midair with blistering prana-bindu force, eyes blazing dark blue "
                            "as she warns you never to emasculate her discipline in front of a Tleilaxu witness."
                        ),
                        "next": "b2_a07_e19",
                    },
                    {
                        "text": (
                            "Before the blades lock down, you see Hayt had already stepped off the rail ready to hurl "
                            "himself across the mat—his protective reflex outrunning every cool Mentat calculation in his skull."
                        ),
                        "next": "b2_a07_e20",
                    },
                ],
            },
            {
                "text": "Stand back and trust Alia's pre-born prana-bindu mastery to conquer the level-eleven gauntlet.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia bows her bright head once in fierce gratitude as the servos scream alive. Trusting her "
                            "strength honors the terrifying truth of what the Water of Life forged inside Jessica's womb."
                        ),
                        "next": "b2_a07_e19",
                    },
                    {
                        "text": (
                            "Hayt rounds on you in cold anger, asking whether an Emperor gambles his only heir's blood "
                            "to prove a point about Sisterhood muscle-control. The air cracks between you and the ghola."
                        ),
                        "next": "b2_a07_e20",
                    },
                    {
                        "text": (
                            "As Alia settles into her opening stance, you realize with a cold shiver that she is not fighting "
                            "for mastery at all—she is courting near-death to feel whether her body still belongs solely to her."
                        ),
                        "next": "b2_a07_e18",
                    },
                ],
            },
            {
                "text": "Ask Hayt openly as a Ginaz-shaped Mentat whether Alia's posture can survive level-eleven cadence.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt scans her foot alignment and shoulder angle in two seconds, naming the exact sixth-beat "
                            "blind spot to Alia. She adjusts her left heel three millimeters and rewards him with a startled smile."
                        ),
                        "next": "b2_a07_e20",
                    },
                    {
                        "text": (
                            "Alia cuts across Hayt's analysis with crisp scorn, insisting no ghola rebuilt from dead cells "
                            "can measure reflexes sharpened by millennia of Reverend Mother muscle memory."
                        ),
                        "next": "b2_a07_e18",
                    },
                    {
                        "text": (
                            "Hayt's steel eyes linger on Alia's bare, poised stillness for half a heartbeat too long—revealing "
                            "that Tleilaxu neutrality has already shattered under the terrifying magnetism of St. Alia."
                        ),
                        "next": "b2_a07_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Synchronize your breathing with Alia's diaphragm to calibrate her entry-tempo before the chrome arms blur.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Two Atreides lungs draw air in identical Weirding rhythm until time seems to thicken like warm "
                            "amber. Alia locks onto your calm cadence and enters the steel storm completely centered."
                        ),
                        "next": "b2_a07_e18",
                    },
                    {
                        "text": (
                            "She snaps her breath off-rhythm intentionally to break your lead, reminding you through clenched "
                            "teeth that she is not your echo or Jessica's apprentice, but an independent storm."
                        ),
                        "next": "b2_a07_e20",
                    },
                    {
                        "text": (
                            "Matched breath-for-breath with your sister, you feel a jarring phantom echo inside her ribcage—"
                            "a second heartbeat rhythm belonging to an ancient fighter who thrills recklessly at steel drawing close."
                        ),
                        "next": "b2_a07_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e11",
        "title": "The Flash of Chrome and Bare Muscle",
        "prose": (
            "At level eleven the mechanoid ceases to resemble metal and becomes a shrieking cage of silver light. Alia melts "
            "inside its reach—hip pivoting a hair's breadth past a decapitating sweep, heels snapping across the mat in rapid "
            "Weirding intervals that make the eye ache to follow. Sparks spit where her twin practice knives deflect triple-jointed "
            "wrists. Sweat beads bright along her spine while Hayt whispers split-second countdowns beneath his breath."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Call out the mechanoid's fourth-quadrant feint just before the lower steel arm arcs toward her ankle.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia vaults cleanly over the low sweep without losing her counter-strike, shearing two copper "
                            "flex-cables from the mechanoid's flank as sparks rain harmlessly across her gleaming shins."
                        ),
                        "next": "b2_a07_e19",
                    },
                    {
                        "text": (
                            "Your sudden shout nearly disrupts her inner timing; Alia recovers by a brutal corkscrew roll "
                            "and hisses at you to keep quiet before a brother's mercy costs her a tendon."
                        ),
                        "next": "b2_a07_e20",
                    },
                    {
                        "text": (
                            "You realize seconds later that your prescient warning matched the exact millisecond Hayt's lips "
                            "shaped the same cue—two very different minds locked onto one desperate urge to keep her breathing."
                        ),
                        "next": "b2_a07_e21",
                    },
                ],
            },
            {
                "text": "Hold absolute silence beside Hayt so Alia owns every split-second triumph and terror alone.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Uninterrupted, Alia enters a state of luminous kinetic grace where mind and nerve fuse cleanly. "
                            "Even Hayt lowers his head in hushed awe at the impossible beauty of Weirding mastery."
                        ),
                        "next": "b2_a07_e20",
                    },
                    {
                        "text": (
                            "The bout stretches past ninety grueling seconds as Alia's breath turns ragged and the steel "
                            "blur closes inward—making your silence feel less like respect and more like frozen helplessness."
                        ),
                        "next": "b2_a07_e21",
                    },
                    {
                        "text": (
                            "Across the mat you catch a wild, intoxicated laughter rising in Alia's throat—not serenity, "
                            "but the ecstatic recklessness of ancestral warriors seizing control of a sixteen-year-old body."
                        ),
                        "next": "b2_a07_e19",
                    },
                ],
            },
            {
                "text": "Signal Hayt to step onto the mat perimeter with a heavy weighted baton in case a servo jams.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt vaults the rail silently and plants himself at the exact vector where a shattered arm "
                            "would ricochet, turning his body into a living shield without disturbing Alia's line of sight."
                        ),
                        "next": "b2_a07_e21",
                    },
                    {
                        "text": (
                            "Spotting Hayt closing in with a rescue baton ignites Alia's fury; she drives the mechanoid "
                            "toward his corner intentionally, forcing the ghola to backpedal before spinning away with a fierce laugh."
                        ),
                        "next": "b2_a07_e19",
                    },
                    {
                        "text": (
                            "Standing within arm's reach of the lethal blur, Hayt falls unconsciously into Ginaz guard-stance—"
                            "his body remembering decades of swordmaster vows while his eyes stay fixed on Alia's flashing blades."
                        ),
                        "next": "b2_a07_e20",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Launch a spinning steel practice weight through the mechanoid's blind arc to shatter its upper governor mid-strike.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Your Weirding throw threads three whirling arms without touching Alia and bursts the brass "
                            "governor in a spray of amber oil. Alia freezes mid-lunge, startled into breathless laughter."
                        ),
                        "next": "b2_a07_e19",
                    },
                    {
                        "text": (
                            "The shattered governor triggers an erratic failsafe spasm that sends two rogue blades whistling "
                            "past Alia's collar before she shears them off, glaring at your meddling through misted sweat."
                        ),
                        "next": "b2_a07_e21",
                    },
                    {
                        "text": (
                            "Hayt catches the rebounding iron weight bare-handed without looking away from Alia, remarking "
                            "dryly that both Atreides children solve mortal grief by trying to outrun steel."
                        ),
                        "next": "b2_a07_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e12",
        "title": "The Crimson Nick Beneath the Ribs",
        "prose": (
            "On the hundredth beat the sixth steel arm slips past Alia's parry by two millimeters and draws a bright crimson "
            "line across the taut skin beneath her left ribs. Instead of retreating, Alia snarls in a voice far older than "
            "her years, drives both blades straight into the mechanoid's chest housing, and wrenches the spinning axle apart "
            "in a shower of violet sparks. Smoke curls around her heaving chest while blood trickles down toward her hip."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Order the shattered mechanoid melted down tonight so Alia stops carving her anguish into her own skin.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia presses one palm over the shallow cut, her fury ebbing into sudden exhaustion as she nods "
                            "once. Removing the lethal toy buys her bruised nerves a fragile night of peace."
                        ),
                        "next": "b2_a07_e20",
                    },
                    {
                        "text": (
                            "She laughs harshly through panting breaths, reminding you that melting one Ixian machine only "
                            "means she will summon live Fedaykin sparring partners tomorrow—and human hands bleed back."
                        ),
                        "next": "b2_a07_e21",
                    },
                    {
                        "text": (
                            "Looking down at the smoking wreckage, you recognize the precise twisting wrist-break Alia used "
                            "to kill the core—it was not Jessica's style, nor Duncan's, but a brutal gladiator stroke from Giedi Prime."
                        ),
                        "next": "b2_a07_e22",
                    },
                ],
            },
            {
                "text": "Praise her lethal finish calmly while examining the cut with clinical Fremen water-discipline.",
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
                            "Your dry desert calm grounds her racing pulse instantly; Alia wipes the blood droplet with "
                            "her thumb and touches it to her forehead in the old sietch salute to survival."
                        ),
                        "next": "b2_a07_e21",
                    },
                    {
                        "text": (
                            "Hayt speaks up tightly from beside the bench, accusing you of applauding self-destruction "
                            "because Fremen pride prefers scarred martyrs over living sisters who dare ask for rest."
                        ),
                        "next": "b2_a07_e22",
                    },
                    {
                        "text": (
                            "Even as she smiles at your praise, Alia's fingers tremble microscopically when she releases "
                            "the hilts—betraying that the crimson sting thrilled something dark inside her she cannot explain."
                        ),
                        "next": "b2_a07_e20",
                    },
                ],
            },
            {
                "text": "Demand sharply whose voice just snarled from her throat when the sixth blade drew blood.",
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
                            "Alia goes pale beneath her sheen of sweat, whispering hoarsely that she barely heard the snarl "
                            "herself. Naming the intrusion cracks her denial before the shadow sinks deeper roots."
                        ),
                        "next": "b2_a07_e22",
                    },
                    {
                        "text": (
                            "Wounded pride seals her expression behind cold porcelain as she accuses you of echoing Lady "
                            "Jessica's paranoid slurs against Abomination whenever your sister shows fierce Atreides temper."
                        ),
                        "next": "b2_a07_e20",
                    },
                    {
                        "text": (
                            "Hayt glances sharply from Alia's flushed throat to your grim face—piecing together for the "
                            "first time that the true peril inside the Temple is not external treason, but internal possession."
                        ),
                        "next": "b2_a07_e21",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Guide Alia's carotid and adrenal cadence down from combat-shock using direct prana-bindu pressure across her collar.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Two poised fingers along her collarbone slow her runaway capillaries until the cut seals to "
                            "a clean dry hairline. Alia exhales against your shoulder, briefly sixteen years old again."
                        ),
                        "next": "b2_a07_e20",
                    },
                    {
                        "text": (
                            "Her nervous system resists your hand with a violent metabolic kick, proving how fiercely Alia "
                            "guards sovereignty over her own flesh even against the brother who shares her blood."
                        ),
                        "next": "b2_a07_e22",
                    },
                    {
                        "text": (
                            "While steadying her pulse, you feel the lingering residue of raw melange already humming inside "
                            "her bloodstream—confirming she has been testing heavier spice doses in secret for days."
                        ),
                        "next": "b2_a07_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e13",
        "title": "Hayt's Cloak Across the Smoking Gears",
        "prose": (
            "Before any palace attendant can cross the threshold, Hayt lifts Alia's discarded linen cloak from the bench and "
            "steps quietly across the oil-spattered mat. He drapes the warm cloth over her damp shoulders without a flicker of "
            "courtly awe or furtive embarrassment, his Tleilaxu steel eyes holding hers with austere tenderness. Alia freezes "
            "under his calm palms as though a desert wind had suddenly stopped howling inside a crowded vault."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Withdraw quietly from the gymnasium doorway and leave Alia and Hayt this single unguarded moment.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Closing the heavy bronze door behind you grants your sister the rare mercy of an unscripted "
                            "conversation. Even a living goddess needs one room where an Emperor does not watch."
                        ),
                        "next": "b2_a07_e21",
                    },
                    {
                        "text": (
                            "In the corridor outside, Stilgar's guard captain frowns heavily at leaving the Regent-in-waiting "
                            "alone with a Tleilaxu asset, warning that your indulgence feeds dangerous rumors across Arrakeen."
                        ),
                        "next": "b2_a07_e22",
                    },
                    {
                        "text": (
                            "Through the closing slit you see Alia press her forehead lightly against Hayt's black tunic—"
                            "forging an emotional bond that neither Tleilaxu masters nor your own prescience accounted for."
                        ),
                        "next": "b2_a07_e23",
                    },
                ],
            },
            {
                "text": "Step beside Hayt and remind him sharply that comforting an Atreides Priestess carries imperial risk.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt bows with flawless formality and steps two paces back, acknowledging the throne's boundary. "
                            "Yet Alia grips his cloak tighter around her ribs, refusing to surrender the warmth he offered."
                        ),
                        "next": "b2_a07_e22",
                    },
                    {
                        "text": (
                            "Alia flares at your jealous policing, declaring that Hayt treated her like a mortal woman for "
                            "five seconds—more charity than your whole Qizarate hierarchy has shown her in twelve years."
                        ),
                        "next": "b2_a07_e23",
                    },
                    {
                        "text": (
                            "Hayt meets your warning with an unreadable Zensunni stillness, murmuring that risk only frightens "
                            "men who expect to live twice—a quiet reminder that his loyalty is already outgrowing his makers."
                        ),
                        "next": "b2_a07_e21",
                    },
                ],
            },
            {
                "text": "Ask Hayt plainly why a Mentat who claims no past moves with such tenderness around your sister.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt answers with disarming clarity that two creatures manufactured by others recognize each "
                            "other's solitude immediately. Alia stares up at his metallic eyes as though hearing her own secret spoken."
                        ),
                        "next": "b2_a07_e23",
                    },
                    {
                        "text": (
                            "He refuses to dissect compassion on a Mentat slate, telling you briskly that if an Emperor "
                            "must ask why a bleeding girl deserves a cloak, the throne has hollowed him completely."
                        ),
                        "next": "b2_a07_e21",
                    },
                    {
                        "text": (
                            "Your question cracks a subtle seal in Hayt's voice; for an instant his diction echoes old "
                            "Duncan Idaho speaking to Lady Jessica on Caladan—showing how deeply Atreides fidelity sleeps inside him."
                        ),
                        "next": "b2_a07_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e14",
        "title": "The Forbidden Flagons of Raw Essence",
        "prose": (
            "\"She who drinks the desert's fire to force tomorrow open invites yesterday's ghosts to kick down the door.\" "
            "— Bene Gesserit Marginalia on Pre-Born Oracles. Deep inside Alia's sealed sanctuary, cinnamon fumes hang thick "
            "as syrup around a crystal decanter of unrefined melange essence. Frustrated by the Guild Navigator's murky veil "
            "hiding your enemies, Alia holds a brimming goblet to her lips while the oil sconces shiver. Only Hayt's quiet "
            "knock at the outer vestibule interrupts her lethal pour."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Dash the brimming crystal goblet from Alia's hand before raw essence floods her pre-born nervous system.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Blue-violet fire splashes across the porphyry mosaic instead of her throat. Alia gasps in sudden "
                            "horror at how close she stepped to the cliff, clutching your sleeve as the fumes sting her eyes."
                        ),
                        "next": "b2_a07_e22",
                    },
                    {
                        "text": (
                            "She twists aside with lightning grace and drinks half the fiery draft anyway before the crystal "
                            "shatters, laughing wildly that no brother can bar her from the golden fog."
                        ),
                        "next": "b2_a07_e23",
                    },
                    {
                        "text": (
                            "Even as the spilled essence pools across the tiles, its sharp odor hits Alia's lungs—and you "
                            "realize someone among her temple acolytes deliberately refined this flask to twice ceremonial potency."
                        ),
                        "next": "b2_a07_e24",
                    },
                ],
            },
            {
                "text": "Stay your hand and watch whether Alia's raw spice plunge can finally pierce Edric's hidden conspiracy.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia drains the searing essence in one fearless swallow, and for six blinding heartbeats her "
                            "voice maps the exact shadows moving across Arrakeen before her knees buckle beneath her."
                        ),
                        "next": "b2_a07_e23",
                    },
                    {
                        "text": (
                            "No clean vision comes—only a choking maelstrom of screaming memories as her body arches backward. "
                            "You bought zero clarity against the conspirators and nearly shattered your sister's mind."
                        ),
                        "next": "b2_a07_e24",
                    },
                    {
                        "text": (
                            "Inside the swirling blue vapor Alia cries out two names—Scytale and Chani—before coughing hard, "
                            "revealing that the conspirators' snare is closing far closer to your private bedchamber than you guessed."
                        ),
                        "next": "b2_a07_e22",
                    },
                ],
            },
            {
                "text": "Open the vestibule door immediately to summon Hayt so his grounded presence breaks Alia's solitary trance.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt strides inside with zero hesitation, diagnosing the toxic melange saturation in one glance "
                            "and stepping smoothly beside Alia to steady her trembling elbow before she drinks deeper."
                        ),
                        "next": "b2_a07_e24",
                    },
                    {
                        "text": (
                            "Humiliated by Hayt witnessing her desperate hunger for the goblet, Alia tips the remaining drops "
                            "down her throat out of sheer wounded bravado, challenging his steel eyes to judge her."
                        ),
                        "next": "b2_a07_e22",
                    },
                    {
                        "text": (
                            "Hayt recognizes the subtle wax-resin sealing the decanter immediately—identifying a Tleilaxu "
                            "chemical catalyst slipped into Alia's spice cellar to weaken her ego boundaries on cue."
                        ),
                        "next": "b2_a07_e23",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Anchor Alia's consciousness to a single shared childhood memory of Sietch Tabr before the spice vapor takes hold.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "You speak the exact rhythm of dry wind over Tabr's moisture seals when she was four years old, "
                            "pulling Alia back from the ancestral abyss with tears glistening along her lashes."
                        ),
                        "next": "b2_a07_e22",
                    },
                    {
                        "text": (
                            "Alia shudders and pushes away from your anchor, sobbing bitterly that she was never truly four "
                            "years old—she was already ten thousand dead women pretending to hold a child's wooden hoop."
                        ),
                        "next": "b2_a07_e24",
                    },
                    {
                        "text": (
                            "Your memory-bridge steadies her outer breath, yet across the brief shared link you glimpse a "
                            "huge, laughing shadow lounging just outside the bright circle of Tabr—patient, ravenous, and waiting."
                        ),
                        "next": "b2_a07_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e15",
        "title": "The Spice Overdose in Hayt's Arms",
        "prose": (
            "The raw melange detonates through Alia's veins like liquid lightning. Her eyes turn blinding cobalt-black, her "
            "knees give way across the scented tiles, and a torrent of dead tongues spills from her parted lips while her "
            "pulse hammers toward lethal rupture. Before her skull strikes the stone border, Hayt drops to both knees and "
            "catches her convulsing frame tightly against his chest—his face taut with unmistakable human terror as he begs "
            "her to hold fast to his voice."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Kneel opposite Hayt and direct him step by step to keep Alia's airway clear through prana-bindu spasms.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt follows every subtle pressure command with uncanny precision, cradling Alia's burning neck "
                            "until the violet tremor beneath her ribs slows from lethal flutter to steady pounding."
                        ),
                        "next": "b2_a07_e23",
                    },
                    {
                        "text": (
                            "Alia arches violently against both your hands, striking Hayt's cheekbone with wild strength as "
                            "ancient voices snarl through her clenched teeth against any male hand restraining them."
                        ),
                        "next": "b2_a07_e24",
                    },
                    {
                        "text": (
                            "Through the panic Hayt whispers 'Hold on, my lady' in the exact broken tenor Duncan used at "
                            "Arrakeen's fall—proving that love for Alia is cracking the Tleilaxu lock from the inside."
                        ),
                        "next": "b2_a07_e17",
                    },
                ],
            },
            {
                "text": "Command Hayt to release her and carry Alia into the cold stone bath yourself under Atreides guard.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt surrenders her weight carefully into your arms without protest, clearing the corridor of "
                            "gawking priests while you plunge Alia's fevered wrists into cool desert-cistern water."
                        ),
                        "next": "b2_a07_e24",
                    },
                    {
                        "text": (
                            "The instant you pry Alia from Hayt's chest, her delirium turns jagged and terrified—her fingers "
                            "clawing blindly back toward the ghola's tunic as if his touch were her only solid wall."
                        ),
                        "next": "b2_a07_e17",
                    },
                    {
                        "text": (
                            "Standing empty-handed by the overturned flask, Hayt stares down at the cinnamon smear across "
                            "his palms—and you watch cold Mentat detachment lose its final battle against raw devotion."
                        ),
                        "next": "b2_a07_e23",
                    },
                ],
            },
            {
                "text": "Listen intently to every fractured phrase pouring from Alia's spice-trance before silencing the overdose.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Amid the rushing babel you catch clear warnings of bright atomic light and twin infant cries—"
                            "shattering fragments of tomorrow bought at the steep price of your sister's trembling breath."
                        ),
                        "next": "b2_a07_e17",
                    },
                    {
                        "text": (
                            "Hayt rounds on you fiercely while shielding Alia's head, swearing aloud that if you harvest "
                            "prophecies while your sister's heart tears apart, Muad'Dib is no better than the Tleilaxu."
                        ),
                        "next": "b2_a07_e23",
                    },
                    {
                        "text": (
                            "Halfway through her prophecy the voice shifts smoothly from oracle-chant into a sly, chuckling "
                            "baritone—mocking your helplessness before collapsing back into Alia's hoarse, frightened sob."
                        ),
                        "next": "b2_a07_e24",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Trigger an emergency metabolic neutralizer cadence through Alia's vagus nerve to purge the raw melange spike.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Your fingertips trace the Bene Gesserit detox-sequence down her sternum until Alia's own cellular "
                            "chemistry flips the toxic essence benign. She goes limp in Hayt's arms, breathing deep and clean."
                        ),
                        "next": "b2_a07_e23",
                    },
                    {
                        "text": (
                            "Her overcharged metabolism fights the shift violently, burning hot against your palms before "
                            "slowly yielding—leaving both of you drenched in cinnamon sweat across the cold mosaic."
                        ),
                        "next": "b2_a07_e17",
                    },
                    {
                        "text": (
                            "Even as her bloodstream clears, the overdose accomplished what years of discipline prevented: "
                            "the heavy doors of Other Memory now hang slightly ajar, leaking whispers into her waking breath."
                        ),
                        "next": "b2_a07_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e16",
        "title": "Breathing Through the Cinnamon Furnace",
        "prose": (
            "Midnight settles over the Keep while Alia lies wrapped in rough desert blankets across the low divan, her head "
            "resting still against Hayt's shoulder as the melange fever drains slowly from her cheeks. Every few minutes her "
            "eyelids twitch and she murmurs snatches of Chakobsa, Old Terran Greek, and vanished Bene Gesserit litanies. "
            "Hayt holds her pale wrist steadily between two fingers, counting each beat with silver eyes that refuse to blink."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Let Hayt keep counting her heartbeat aloud so his steady mortal voice anchors Alia back to the present.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt speaks in a low, unhurried cadence—naming the room, the stone, the year, and her single "
                            "name—until Alia's twitching fingers unclench and rest calmly against his collar."
                        ),
                        "next": "b2_a07_e24",
                    },
                    {
                        "text": (
                            "Each time Hayt speaks her name, Alia shivers and mutters that too many others inside her "
                            "like the sound of a handsome ghola's voice—unsettling even his stoic Mentat poise."
                        ),
                        "next": "b2_a07_e17",
                    },
                    {
                        "text": (
                            "Watching Hayt's gentle vigil, you realize the Bene Tleilax built a flaw into their masterpiece: "
                            "the stronger his anchor becomes for Alia, the more fiercely he will resist destroying House Atreides."
                        ),
                        "next": "b2_a07_e18",
                    },
                ],
            },
            {
                "text": "Summon Fremen Suk-trained healers and seal Alia's sanctuary against everyone except blood kin.",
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
                            "Quiet desert attendants sponge her brow with salt-water compresses and brew bitter sage-root "
                            "tea to dull spice resonance, bringing austere sietch order back into the scented chamber."
                        ),
                        "next": "b2_a07_e17",
                    },
                    {
                        "text": (
                            "When the healers touch Alia's shoulder to move Hayt aside, she wakes abruptly in icy rage—"
                            "forbidding anyone to banish the only person in Arrakeen who held her without fear."
                        ),
                        "next": "b2_a07_e18",
                    },
                    {
                        "text": (
                            "One old Fremen midwife pulls you aside by the archway, whispering gravely that she has seen "
                            "this exact fever before in Sayyadina novices—when the ancestors refuse to leave the body they borrowed."
                        ),
                        "next": "b2_a07_e24",
                    },
                ],
            },
            {
                "text": "Question Alia gently as her eyes open about what waited beyond the cinnamon veil.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia looks up with aching clarity and whispers that she saw no clean victory—only darkness "
                            "gathering around your eyes and a harsh, necessary road stretching past both your lifetimes."
                        ),
                        "next": "b2_a07_e18",
                    },
                    {
                        "text": (
                            "She turns her face sharply into Hayt's shoulder, refusing to surrender another scrap of vision "
                            "to an Emperor who treats his sister's agony like an intelligence report."
                        ),
                        "next": "b2_a07_e24",
                    },
                    {
                        "text": (
                            "Her answer trails off into an eerie pause as she stares past your shoulder at an empty corner—"
                            "quietly asking whether Grandfather is allowed inside the sanctuary now that the seal is broken."
                        ),
                        "next": "b2_a07_e17",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Weave a quiet Bene Gesserit ward-litany across Alia's threshold to close the fractured ancestral gate.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Chanting the ancient Sisterhood cadence beside her pillow, you feel the psychic static in the "
                            "room recede like a falling tide. Alia's breathing deepens into genuine, dreamless sleep."
                        ),
                        "next": "b2_a07_e24",
                    },
                    {
                        "text": (
                            "Your ward brushes against a wall of fierce ancestral resentment inside Alia's mind, throwing "
                            "a sharp migraine behind your own eyes and proving the door will never lock completely again."
                        ),
                        "next": "b2_a07_e18",
                    },
                    {
                        "text": (
                            "Half-asleep, Alia murmurs thanks—not to Paul Muad'Dib, but in Jessica's youthful tone, showing "
                            "you how perilously thin the membrane between living daughter and ancestral chorus has worn."
                        ),
                        "next": "b2_a07_e17",
                    },
                ],
            },
        ],
    },
    # ------------------------------------------------------------------
    # TIER 3 (e17..e24): Creeping Ancestors, Abomination Dread & The Chasm
    # ------------------------------------------------------------------
    {
        "id": "b2_a07_e17",
        "title": "The Chorus Behind the Unborn Door",
        "prose": (
            "\"An adult mind builds walls before the dead arrive; a pre-born child builds its walls out of the dead themselves.\" "
            "— Reverend Mother Gaius Helen Mohiam, Sealed Transcripts. Two mornings after her spice overdose, Alia sits "
            "before a silver vanity in her shuttered dressing room, brushing auburn hair with stiff, mechanical strokes. "
            "Her lips move silently without sound, answering arguments nobody else in the room can hear. When you step across "
            "the mosaic threshold, three distinct expressions flicker across her young face before she chooses her own."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Sit quietly behind her mirror and ask Alia to name which ancestors are loudest this morning.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia sets the silver brush down with trembling precision and lists four insistent matriarchs "
                            "by name, shrinking their clamor into manageable facts while brother and sister face the glass together."
                        ),
                        "next": "b2_a08_e01",
                    },
                    {
                        "text": (
                            "She snaps the mirror shutters closed hard enough to crack the mother-of-pearl inlay, protesting "
                            "that naming the dead only invites them closer to the front of her tongue."
                        ),
                        "next": "b2_a08_e02",
                    },
                    {
                        "text": (
                            "In listing the nagging Reverend Mothers, Alia skips conspicuously over one heavy silence at the "
                            "back of her mind—a male presence she is already too frightened or too intrigued to admit aloud."
                        ),
                        "next": "b2_a04_e01",
                    },
                ],
            },
            {
                "text": "Relieve Alia of Temple administrative audiences immediately so stress stops feeding the ancestral clamor.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Relief briefly softens the violet bruises beneath her eyes as she yields the gold petition-seals "
                            "into your palm, glad to trade ten thousand pilgrims for one silent afternoon."
                        ),
                        "next": "b2_a08_e02",
                    },
                    {
                        "text": (
                            "She rises furiously from the velvet bench, warning you that stripping the Saint of her public "
                            "throne will convince Korba's Qizarate priests that Muad'Dib's own house is crumbling from within."
                        ),
                        "next": "b2_a04_e01",
                    },
                    {
                        "text": (
                            "As soon as the administrative routine stops occupying her conscious mind, the quiet room grows "
                            "twice as loud inside her skull—proving idleness is even deadlier to a pre-born than exhaustion."
                        ),
                        "next": "b2_a08_e01",
                    },
                ],
            },
            {
                "text": "Send urgent word across Guild space begging Lady Jessica to return from Caladan for Alia's sake.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia does not look away from your reflection when you speak our mother's name; beneath layers "
                            "of proud resentment, a small daughter's yearning answers through the cold silence."
                        ),
                        "next": "b2_a04_e01",
                    },
                    {
                        "text": (
                            "Her voice drops into icy scorn as she forbids you to summon the woman who abandoned Arrakis "
                            "rather than look into the adult eyes of the infant she poisoned in Sietch Tabr."
                        ),
                        "next": "b2_a08_e01",
                    },
                    {
                        "text": (
                            "Before your courier even leaves the chamber, you remember how long Guild folding takes—and know "
                            "dreadfully that whatever is unfolding inside Arrakeen will detonate long before Jessica's frigate lands."
                        ),
                        "next": "b2_a08_e02",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Teach Alia the male-female partition geometry that lets the Kwisatz Haderach hold the inner gallery silent.",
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
                            "Guiding her breath through the geometric lattice of memory-walls, you watch her shoulders unclench "
                            "as the clamoring gallery steps backward behind clear glass—fragile, yet firmly governed."
                        ),
                        "next": "b2_a08_e01",
                    },
                    {
                        "text": (
                            "Alia tries the partition twice before gasping in frustration: your architecture grew from a "
                            "finished boy's ego, whereas her mind was flooded before she ever owned a single private room."
                        ),
                        "next": "b2_a04_e01",
                    },
                    {
                        "text": (
                            "When her walls snap briefly into place, one clever voice slips underneath the sill before it "
                            "shuts—flattering her discipline with silky, aristocratic warmth that chills your Atreides spine."
                        ),
                        "next": "b2_a08_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e18",
        "title": "The Whisper of the Fat Baron",
        "prose": (
            "Late sunlight bleeds crimson through the high slits of Alia's map chamber while she studies tax rosters from "
            "Giedi Prime. You catch her rolling a jeweled spice-orb lazily between thumb and forefinger—the exact sensual "
            "habit Baron Vladimir Harkonnen indulged before signing executions. When she speaks of crushing recalcitrant "
            "Landsraad houses, a greasy, cultured amusement curls beneath her young soprano, as though an old predator were "
            "leaning fondly over her shoulder from inside the bone."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Strike the jeweled orb from her palm and name Baron Vladimir Harkonnen's creeping cadence outright.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The gemstone clatters across the basalt tiles while Alia stares at her own empty fingers in "
                            "sudden sick revulsion. Shocking her awake severs the Baron's silky mimicry before it settles."
                        ),
                        "next": "b2_a08_e02",
                    },
                    {
                        "text": (
                            "Alia's eyes narrow with cold, unnerving composure as she reminds you she slew the Baron once "
                            "with a gom jabbar needle—and mocks you for trembling at a dead grandfather's ghost."
                        ),
                        "next": "b2_a08_e03",
                    },
                    {
                        "text": (
                            "Even as she apologizes smoothly for the harsh decree, you hear a faint, subterranean chuckle "
                            "in her breathing rhythm—realizing the Baron enjoys being denounced because anger keeps the door open."
                        ),
                        "next": "b2_a04_e02",
                    },
                ],
            },
            {
                "text": "Ask Alia calmly why she reads Giedi Prime's ledgers instead of delegating industrial tithes to Mentats.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "She blinks slowly, caught off guard by your mild tone, and admits the old Harkonnen trade "
                            "routes feel strangely intuitive—leading her to push the dark scroll away with visible uneasiness."
                        ),
                        "next": "b2_a08_e03",
                    },
                    {
                        "text": (
                            "Alia defends her ruthless audit sharply, arguing that Atreides sentimentality never built "
                            "a treasury whereas knowing how predators count coin keeps your empire from starving."
                        ),
                        "next": "b2_a04_e02",
                    },
                    {
                        "text": (
                            "Her defense reproduces verbatim a cynical maxim from Baron Harkonnen's private accounting "
                            "vault—confirming that your grandfather is already offering her clever bargains in exchange for quiet."
                        ),
                        "next": "b2_a08_e02",
                    },
                ],
            },
            {
                "text": "Warn Alia that the Baron's blood sleeps inside both of you and thrives whenever power turns sensual.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Sharing your own private vigilance against the Harkonnen taint strips away Alia's shame; she "
                            "grips your forearm tightly, swearing aloud that Giedi Prime will never wear Atreides flesh."
                        ),
                        "next": "b2_a04_e02",
                    },
                    {
                        "text": (
                            "She pulls back sharply, insisting your male line can seal its dark rooms whereas hers must "
                            "keep talking back to the shadows alone while you wrestle with destiny."
                        ),
                        "next": "b2_a08_e02",
                    },
                    {
                        "text": (
                            "Though Alia swears resistance tonight, you feel the bitter irony chilling the chamber: in "
                            "forging a vast religious empire, you built the very golden banquet table the Baron always craved."
                        ),
                        "next": "b2_a08_e03",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Confront the Baron's parasitic echo directly along the shared bloodline to measure how strong his foothold is.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": (
                            "You turn the cold floodlight of Kwisatz Haderach awareness straight into the Harkonnen vault, "
                            "forcing the oily phantom back into deep shadow while Alia draws a startled, unobstructed breath."
                        ),
                        "next": "b2_a08_e02",
                    },
                    {
                        "text": (
                            "The Baron's laughter swells inside the bloodline like dark grease on fire, taunting you that "
                            "every empire eventually kneels to appetite—and your bright sister already listens when the choir shrieks."
                        ),
                        "next": "b2_a04_e02",
                    },
                    {
                        "text": (
                            "Pressing into the memory-rift reveals an ominous truth: the Baron is not forcing Alia's walls "
                            "by brute strength at all—he is waiting patiently until grief over your fall breaks her will."
                        ),
                        "next": "b2_a08_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e19",
        "title": "Jessica's Mirror in Ancestral Glass",
        "prose": (
            "Alia unrolls Lady Jessica's Bene Gesserit diagnostic scroll beside a polished bronze reflector in the quiet "
            "scriptorium. The parchment details the ancient Wallach IX tests for Abomination: erratic empathy, sudden shifts "
            "in vocabulary, hunger for extreme sensation, and secret dialogues with the unburied. Alia looks up with wet, "
            "defiant eyes and whispers that the Jessica living inside her skull judges her far more cruelly than the mother on Caladan."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Remind Alia that the inner Jessica is only a frozen snapshot from Sietch Tabr, not our living mother.",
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
                            "The sharp distinction lands like cool water on Alia's brow; separating a frightened pregnant "
                            "memory from the real woman on Caladan loosens one tight knot around her heart."
                        ),
                        "next": "b2_a08_e03",
                    },
                    {
                        "text": (
                            "Alia shakes her head fiercely, crying that the frozen snapshot lives inside her breath every "
                            "minute while the living woman sends cold diagnostic scrolls from across the stars."
                        ),
                        "next": "b2_a08_e04",
                    },
                    {
                        "text": (
                            "Even as you defend Jessica's humanity, you realize your mother fled Arrakis precisely because "
                            "looking at Alia's eyes forced her to confront the irreversible price of surviving the desert."
                        ),
                        "next": "b2_a04_e03",
                    },
                ],
            },
            {
                "text": "Work through Wallach IX's diagnostic checklist honestly with Alia so Sisterhood wisdom guards her without shame.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Item by sober item you weigh each symptom together without terror, turning a Sisterhood "
                            "death-warrant into a practical shield that Alia can actually hold in her own steady hands."
                        ),
                        "next": "b2_a08_e04",
                    },
                    {
                        "text": (
                            "When you reach the clause authorizing Reverend Mothers to execute confirmed Abominations, "
                            "Alia tears the parchment in half and hurls both strips into the scriptorium coal-pan."
                        ),
                        "next": "b2_a04_e03",
                    },
                    {
                        "text": (
                            "Testing the fourth diagnostic trigger—sudden sensory craving—makes both of you fall silent "
                            "together, remembering the level-eleven blades and the brimming goblet of unrefined spice."
                        ),
                        "next": "b2_a08_e03",
                    },
                ],
            },
            {
                "text": "Burn the Wallach IX scroll cleanly and swear that Atreides blood writes its own covenant of survival.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Ash curls upward in crisp orange sparks while Alia watches with fierce loyalty igniting in "
                            "her dark-blue gaze, proud that her brother refuses to let distant witches define her soul."
                        ),
                        "next": "b2_a04_e03",
                    },
                    {
                        "text": (
                            "Burning warnings never extinguishes the fire they describe; even as the parchment curls black, "
                            "the heavy weight of Jessica's unspoken dread lingers over both your shoulders."
                        ),
                        "next": "b2_a08_e03",
                    },
                    {
                        "text": (
                            "As the flame dies, Alia murmurs that burning scrolls feels wonderfully decisive—echoing a "
                            "ruthless imperial certainty that makes your own heart ache for the gentle child she never got to be."
                        ),
                        "next": "b2_a08_e04",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch a calm, unhurried harmonic straight past the ancestral clamor to summon only Alia's singular birth-self.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Your calibrated chord slips cleanly beneath ten thousand dead tongues until Alia blinks and "
                            "speaks in her own unguarded girl's voice—exhausted, honest, and fiercely grateful for the stillness."
                        ),
                        "next": "b2_a08_e03",
                    },
                    {
                        "text": (
                            "Three clashing matriarchs surge against your vocal command simultaneously, forcing Alia to clap "
                            "both hands over her ears as the bronze reflector vibrates on the oak table."
                        ),
                        "next": "b2_a04_e03",
                    },
                    {
                        "text": (
                            "While the Voice holds her crowd quiet, Alia confides rapidly that she fears what will happen "
                            "to her sanity the day Muad'Dib is no longer standing beside her to sing the ghosts down."
                        ),
                        "next": "b2_a08_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e20",
        "title": "The Priestess Who Cannot Pray Alone",
        "prose": (
            "Midnight empties the vast golden basilica of Alia's Temple until only tall melange censers hiss beneath a "
            "hundred-meter basalt dome. You find Alia kneeling on the bare stone steps below her own towering alabaster "
            "statue while Hayt stands motionless beside her, letting her press his warm scarred knuckles tightly against "
            "her cheek. Her eyes are shut against the echo of ten thousand ancestors while the ghola's metallic gaze rises "
            "calmly to meet yours across the shadowed nave."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Acknowledge Hayt with a quiet incline of your head and ask him to stand watch over Alia's solitude.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt bows solemnly without moving his steadying hand from Alia's cheek, accepting an unspoken "
                            "commission far older than Tleilaxu steel. Alia lets out a long, quiet sigh in the dark."
                        ),
                        "next": "b2_a08_e04",
                    },
                    {
                        "text": (
                            "Alia opens her eyes with bitter clarity and warns you not to hand her care off to another "
                            "man like a state duty while you drift deeper into your own private prescient cage."
                        ),
                        "next": "b2_a08_e05",
                    },
                    {
                        "text": (
                            "Entrusting Alia to the ghola seals a perilous wager: if Scytale's hidden trigger ever activates "
                            "Hayt's murderous conditioning, the sword now sleeps directly inside your sister's sanctuary."
                        ),
                        "next": "b2_a04_e04",
                    },
                ],
            },
            {
                "text": "Step down to the altar steps and kneel beside Alia yourself so brother and sister share the heavy silence.",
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
                            "Hayt yields a half-step smoothly as you lower yourself onto the cold basalt beside Alia, "
                            "letting two orphans of Sietch Tabr lean shoulder to shoulder beneath the absurd gilded dome."
                        ),
                        "next": "b2_a08_e05",
                    },
                    {
                        "text": (
                            "The vast basilica makes brotherhood feel rehearsed; Alia pulls her sleeve back, whispering that "
                            "even here the incense smells of sixty-one billion graves neither of you can pray away."
                        ),
                        "next": "b2_a04_e04",
                    },
                    {
                        "text": (
                            "Kneeling at her elbow, you notice Hayt gazing up at the giant alabaster idol with sharp Zensunni "
                            "pity—seeing clearly how worship crushes the living children whose names are carved into stone."
                        ),
                        "next": "b2_a08_e04",
                    },
                ],
            },
            {
                "text": "Order the golden statue shrouded and the nocturnal censers doused so melange fumes stop feeding her trance.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Temple servants hurry forward with sand-buckets to smother the burning spice-braziers, clearing "
                            "the vaulted nave until desert night-air flows cool and unintoxicated around Alia's pale brow."
                        ),
                        "next": "b2_a04_e04",
                    },
                    {
                        "text": (
                            "The sudden gloom triggers a wave of claustrophobic panic in Alia; she clutches Hayt's wrist "
                            "harder, insisting the voices grow boldest whenever Arrakeen's ceremonial lights go dim."
                        ),
                        "next": "b2_a08_e04",
                    },
                    {
                        "text": (
                            "By dawn, Qizarate zealots interpret your smothered censers as a grim omen of divine wrath "
                            "against Arrakeen—fueling street hysteria just as unseen conspirators prepare their next blow."
                        ),
                        "next": "b2_a08_e05",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Share a single quiet desert sunset from your own childhood memory to displace the temple's roaring ghosts.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "You evoke the wind-rippled red ridge above Sietch Tabr before the Jihad began, and Alia's "
                            "knuckles loosen slowly around Hayt's fingers as living nostalgia pushes back the hungry dead."
                        ),
                        "next": "b2_a08_e04",
                    },
                    {
                        "text": (
                            "The bright memory only sharpens Alia's grief, reminding her that you knew fifteen years of "
                            "clean, single-voiced youth before the desert claimed you while she woke already ancient."
                        ),
                        "next": "b2_a04_e04",
                    },
                    {
                        "text": (
                            "Hayt listens to your whispered memory of Tabr's red dusk and blinks slowly—an impossible ache "
                            "crossing his silver gaze as though he, too, remembers waiting beneath a desert ledge for Duke Leto's son."
                        ),
                        "next": "b2_a08_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e21",
        "title": "Hayt's Mentat Audit of the Inner Voices",
        "prose": (
            "In the quiet library above the water-gardens, Hayt spreads three wax impression slates covered in crisp Mentat "
            "shorthand. Without malice or triumph, he shows you his clinical mapping of Alia's speech over the past fortnight: "
            "archaic grammar surges during twilight, pulse acceleration whenever blood is discussed, and a recurring masculine "
            "syllable-drop after melange exposure. Hayt folds his hands and asks softly whether you wish to treat a symptom "
            "or confront the siege."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Authorize Hayt to design a daily Mentat-Zensunni grounding regimen tailored specifically to anchor Alia's ego.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt accepts the charge with grave intensity, combining Zensunni breath-riddles and Mentat "
                            "verification loops that give Alia sharp intellectual tools to separate her thoughts from ghosts."
                        ),
                        "next": "b2_a08_e05",
                    },
                    {
                        "text": (
                            "When Alia learns Hayt charted her speech slips on wax slates, pride wounds her deeply—she "
                            "accuses both of you of turning her private vulnerability into a laboratory dossier."
                        ),
                        "next": "b2_a08_e06",
                    },
                    {
                        "text": (
                            "Studying his clean shorthand, you realize Hayt omitted one crucial observation from the slates: "
                            "Alia's linguistic drift drops to zero only when his own hand rests within reach of hers."
                        ),
                        "next": "b2_a04_e05",
                    },
                ],
            },
            {
                "text": "Destroy the wax slates immediately so no Bene Gesserit or Tleilaxu spy ever captures proof of Alia's fracture.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "You press the warm slates flat above the brazier until every notation melts smooth, protecting "
                            "your sister's Regency from whispers that could ignite civil war across the Imperium."
                        ),
                        "next": "b2_a08_e06",
                    },
                    {
                        "text": (
                            "Hayt watches the melted wax with cool disappointment, remarking that emperors always smash "
                            "the barometer right before a Coriolis storm tears the palace shutters loose."
                        ),
                        "next": "b2_a04_e05",
                    },
                    {
                        "text": (
                            "Melting the wax leaves every single datum intact inside Hayt's Mentat memory—forcing you to "
                            "wonder whether he brought the slates merely to test if you had the courage to face the truth."
                        ),
                        "next": "b2_a08_e05",
                    },
                ],
            },
            {
                "text": "Challenge Hayt on how a Tleilaxu ghola learned enough about Bene Gesserit Abomination to run this audit.",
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
                            "Hayt answers without evasion that the Bene Tleilax once bred their own failed Kwisatz Haderach "
                            "and studied inner collapse closely—giving you grim new insight into Scytale's real masters."
                        ),
                        "next": "b2_a04_e05",
                    },
                    {
                        "text": (
                            "Your suspicion chills the library instantly; Hayt gathers his slates and remarks bitterly that "
                            "if you see poison even in an attempt to save your sister, then the conspirators have already won."
                        ),
                        "next": "b2_a08_e05",
                    },
                    {
                        "text": (
                            "As he recounts Tleilaxu psychiatric notes, a tiny involuntary grimace crosses his face—revealing "
                            "that his masters threatened him with similar mental erasure if he ever broke from their script."
                        ),
                        "next": "b2_a08_e06",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-correlate Hayt's vocal-shift timestamps against the spice shipments entering Alia's Temple from outside Arrakeen.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Two Mentat minds interlock across the table in rapid synergy, pinpointing an exact match between "
                            "Alia's darkest twilight episodes and incense batches shipped via a shell CHOAM factor."
                        ),
                        "next": "b2_a08_e05",
                    },
                    {
                        "text": (
                            "The ledger trail vanishes inside Navigator Edric's protected diplomatic manifests, proving that "
                            "external sabotage and internal hunger are feeding each other faster than palace guards can audit."
                        ),
                        "next": "b2_a04_e05",
                    },
                    {
                        "text": (
                            "Your shared correlation reveals a chilling second vector: the same shell broker who spiked Alia's "
                            "incense also routed sterile herbal compounds toward Princess Irulan's private apothecary."
                        ),
                        "next": "b2_a08_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e22",
        "title": "The Pact of Flesh Against the Dead",
        "prose": (
            "Rain never falls over Arrakeen, yet cool dampness rises from the subterranean qanat beneath the mulberry arbor "
            "where Alia and Hayt stand closer than imperial etiquette allows. She wears no crown or Temple gold—only a simple "
            "grey desert tunic—and holds his scarred palm flat against her heartbeat. Two unnatural beings, one born too old "
            "and one woken from death, stare silently at each other as you step through the lantern-lit archway."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Bless their unspoken alliance openly, trusting living love to guard Alia better than marble laws.",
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
                            "Alia's eyes shine with sudden fierce relief while Hayt drops to one knee before you—not as "
                            "a Tleilaxu pawn, but with the unmistakable solemn gravity of an Atreides swordmaster."
                        ),
                        "next": "b2_a08_e06",
                    },
                    {
                        "text": (
                            "Stilgar's distant disapproving shadow hovers in your thoughts; uniting the Priestess of Arrakeen "
                            "with a vat-born ghola will scandalize every conservative Naib from Tabr to the southern erg."
                        ),
                        "next": "b2_a08_e07",
                    },
                    {
                        "text": (
                            "Granting your blessing frees Alia from hiding—yet in the warm lantern glow you see how terribly "
                            "vulnerable she becomes if the Tleilaxu trigger ever forces Hayt to raise steel against your house."
                        ),
                        "next": "b2_a04_e06",
                    },
                ],
            },
            {
                "text": "Demand Hayt swear an explicit Zensunni oath before witnesses never to turn his conditioning against Atreides blood.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt speaks the spare Zensunni vow with ringing clarity, promising to break his own hands "
                            "before striking your kin—and Alia seals the oath with a fierce, luminous nod."
                        ),
                        "next": "b2_a08_e07",
                    },
                    {
                        "text": (
                            "He refuses flatly to offer a dishonest pledge, warning you that hypnotic triggers ignore verbal "
                            "oaths—and that only awakening his original dead self could ever guarantee his blade."
                        ),
                        "next": "b2_a04_e06",
                    },
                    {
                        "text": (
                            "Alia whispers fiercely that she would rather trust Hayt's honest hesitation than any priest's "
                            "gilded oath—showing you how completely her loyalty has begun shifting toward the ghola."
                        ),
                        "next": "b2_a08_e06",
                    },
                ],
            },
            {
                "text": "Remind them both softly that Arrakeen's storms are closing in and private sanctuary cannot outlast this week.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Both lovers straighten beside the qanat wall, accepting the coming tempest without illusion. "
                            "Realism hardens their fragile warmth into disciplined readiness before the palace traps spring."
                        ),
                        "next": "b2_a04_e06",
                    },
                    {
                        "text": (
                            "Alia begs you quietly to stop dragging tomorrow's ash into every warm hour left to them, "
                            "resenting how Muad'Dib's vision turns even an evening garden into a battlefield briefing."
                        ),
                        "next": "b2_a08_e06",
                    },
                    {
                        "text": (
                            "Hayt looks straight into your eyes and asks softly whether you warned them out of protection "
                            "or because watching two people choose the unpredicted present makes the blind oracle ache."
                        ),
                        "next": "b2_a08_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e23",
        "title": "The Crack in the Oracular Silence",
        "prose": (
            "\"When two futures pull a prophet in opposite directions, the tearing sound is heard first by those who love him.\" "
            "— From the Apocrypha of Arrakeen. Before dawn, a panting Fedaykin messenger arrives from Otheym's slum quarter "
            "bearing desperate pleas for your presence, while across the hall Chani wakes pale and dizzy from the secret "
            "diet eroding her womb. Alia grips your wrist with cold fingers, whispering that the ancestral choir just went "
            "eerily silent—as though waiting for thunder."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_chani",
        "options": [
            {
                "text": "Turn first toward Chani's chamber and prepare an immediate desert return to Sietch Tabr's clean air.",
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
                            "Chani draws a fierce breath of relief when you speak Sietch Tabr's name, her eyes brightening "
                            "with old desert fire as Alia hurriedly summons trusted Fedaykin ornithopters for flight."
                        ),
                        "next": "b2_a08_e07",
                    },
                    {
                        "text": (
                            "Stilgar's courier protests that ignoring dying Fedaykin veteran Otheym will look like imperial "
                            "cowardice across the slums—leaving you torn between the woman you love and the men who bled for you."
                        ),
                        "next": "b2_a08_e08",
                    },
                    {
                        "text": (
                            "As you pack for the desert, Alia shivers beside the archway: returning Chani to Tabr's heavy "
                            "melange diet will bring heirs at last, yet every vision ends in red birth-sand."
                        ),
                        "next": "b2_a04_e07",
                    },
                ],
            },
            {
                "text": "Prepare to answer Otheym's slum summons directly, stepping willingly toward the hidden trap waiting in Arrakeen.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "You buckle your crysknife over a scarred stillsuit with quiet fatalism, honoring an old warrior's "
                            "bond even though metallic glare already prickles behind your prescient eyelids."
                        ),
                        "next": "b2_a04_e07",
                    },
                    {
                        "text": (
                            "Chani catches your wrist at the threshold with fierce Fremen anger, begging you not to walk "
                            "into an obvious conspiracy snare while your own heirs remain unborn and your sister trembles."
                        ),
                        "next": "b2_a08_e07",
                    },
                    {
                        "text": (
                            "Alia whispers suddenly in a strangely hollow tone that the voices inside her just applauded "
                            "your departure—because an eyeless Emperor leaves the Temple Regent standing wholly alone."
                        ),
                        "next": "b2_a08_e08",
                    },
                ],
            },
            {
                "text": "Summon Hayt to decode both Otheym's courier seal and Chani's herbal tonic before committing your step.",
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
                            "Hayt examines both clues with cool precision, warning you within ten breaths that the contraceptive "
                            "poison and the slum summons belong to the exact same coordinated Wallach IX pincer."
                        ),
                        "next": "b2_a08_e08",
                    },
                    {
                        "text": (
                            "Chani flares at letting a Tleilaxu ghola sniff her private medicines, snatching the phial "
                            "back and insisting only a Fremen water-master or Sayyadina belongs near her hearth."
                        ),
                        "next": "b2_a04_e07",
                    },
                    {
                        "text": (
                            "Holding Otheym's mud-stained seal under the glowglobe, Hayt's fingers hesitate briefly—triggered "
                            "by a faint familiar scent of Face Dancer sweat that his conscious mind cannot yet name."
                        ),
                        "next": "b2_a08_e07",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the twin diverging timelines through the sudden silence to weigh atomic blinding against Tabr's high price.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": (
                            "Time splits cleanly before your inner sight: scorching J-rays in Otheym's alley on one branch, "
                            "Chani's blazing fertility and a terrifying 3,500-year Golden Path waiting beyond Sietch Tabr on the other."
                        ),
                        "next": "b2_a08_e07",
                    },
                    {
                        "text": (
                            "The vision slams shut against a dense metallic knot where Hayt, Alia, and an unseen dwarf "
                            "collide—leaving salt tears stinging your eyes as prescience refuses to offer a painless door."
                        ),
                        "next": "b2_a04_e07",
                    },
                    {
                        "text": (
                            "Through the brief crack you see Alia standing nine years hence beneath falling rain on Arrakis, "
                            "smiling with Baron Harkonnen's cold eyes—showing how much rides on what breaks her next."
                        ),
                        "next": "b2_a08_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a07_e24",
        "title": "Threshold of the Unseen Chasm",
        "prose": (
            "Blue twilight drains the last heat from the Temple's highest loggia while Arrakeen's million lanterns kindle "
            "below like fallen constellations. Hayt stands at your left elbow with his Tleilaxu eyes gleaming softly; Alia "
            "stands at your right, one pale hand clamped tightly over her ceremonial dagger as ancestral murmurs wash behind "
            "her brow. Across light-years, Lady Jessica's unanswered warnings hang over the wind. Beneath this parapet, both "
            "Sietch Tabr's desert trail and Otheym's waiting flash demand your next footfall."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Charge Alia and Hayt together with holding Arrakeen's fragile balance while you reclaim Fremen clarity in Tabr.",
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
                            "Hayt bows with quiet steel resolve while Alia straightens beneath her emerald mantle, steadied "
                            "by your trust as desert wind sweeps across the loggia toward Sietch Tabr's distant rocks."
                        ),
                        "next": "b2_a08_e08",
                    },
                    {
                        "text": (
                            "Alia whispers urgently that leaving her alone on the basalt throne with only a Tleilaxu "
                            "philosopher invites every wolf in the Landsraad and every ghost in her blood to strike."
                        ),
                        "next": "b2_a08_e01",
                    },
                    {
                        "text": (
                            "Even as Hayt vows to guard your sister's sanity, you catch him scanning the eastern slum "
                            "quarter where Otheym lives—sensing the buried atomic trap already humming beneath Arrakeen."
                        ),
                        "next": "b2_a04_e08",
                    },
                ],
            },
            {
                "text": "Concede Hayt's opening Zensunni riddle and step deliberately off your prescient rails into the unseen night.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt's metallic eyes gleam with profound Zensunni respect as you release the iron script, "
                            "choosing raw mortal courage over the petrified perfection of an oracle's cage."
                        ),
                        "next": "b2_a08_e01",
                    },
                    {
                        "text": (
                            "Alia shudders violently as your prescient anchor lifts, crying that without Muad'Dib holding "
                            "the timeline taut, chaos will pour straight through the cracks in both Keep and Temple."
                        ),
                        "next": "b2_a04_e08",
                    },
                    {
                        "text": (
                            "Stepping down the dark loggia stairs, you feel Jessica's distant Bene Gesserit terror echoing "
                            "in the breeze—for unscripted freedom is the one weapon neither Sisterhood nor Empire knows how to survive."
                        ),
                        "next": "b2_a08_e08",
                    },
                ],
            },
            {
                "text": "Hold the imperial vision rigid and march straight toward the blinding trial waiting in Arrakeen's alleys.",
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
                            "Every nerve locks into Weirding readiness as you embrace the scorching cost ahead, knowing "
                            "that walking voluntarily into the furnace may be the only way to break the conspiracy's grip."
                        ),
                        "next": "b2_a04_e08",
                    },
                    {
                        "text": (
                            "Hayt steps briefly across your path, arguing sharply that martyrdom is the laziest exit left "
                            "to a god—and warning that your sacrifice will abandon Alia to the whispering abyss."
                        ),
                        "next": "b2_a08_e08",
                    },
                    {
                        "text": (
                            "Behind you on the lantern-lit loggia, Alia whispers goodbye in two overlapping voices—one a "
                            "terrified sister clinging to Hayt's sleeve, the other a cool, patient monarch measuring your crown."
                        ),
                        "next": "b2_a08_e01",
                    },
                ],
            },
            {
                "text": "[MENTAT] Synthesize Hayt's audit, Jessica's Caladan warning, and Alia's spice visions into a unified counter-conspiracy doctrine.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": (
                            "Every scattered clue snaps into cold Mentat symmetry: Edric's fog, Irulan's poison, Scytale's "
                            "ghola, and Alia's internal siege are four jaws of one snare—and now you hold its exact hinge."
                        ),
                        "next": "b2_a08_e08",
                    },
                    {
                        "text": (
                            "Hayt inspects your brilliant deduction and quietly circles its fatal flaw: your equations still "
                            "leave out the wild variable of human love, which will shatter every neat matrix before dawn."
                        ),
                        "next": "b2_a04_e08",
                    },
                    {
                        "text": (
                            "Completing the synthesis brings chilling clarity—for even with every conspirator mapped, you "
                            "recognize that saving Alia's soul and saving Chani's womb cannot both be bought at the same price."
                        ),
                        "next": "b2_a08_e01",
                    },
                ],
            },
        ],
    },
]
