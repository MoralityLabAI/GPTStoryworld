#!/usr/bin/env python3
"""Book I: Dune — Part 1 (Act I: Caladan & The Falling Shields + Act II-A: Deep Desert & Sietch Tabr).

Covers 15 hand-crafted SweepWeave 0.1.9 encounter specifications:
  - spool_b1_act1 (6): b1_caladan_gom_jabbar .. b1_night_of_shields
  - spool_b1_act2_desert (9): b1_tent_terrible_purpose .. b1_desert_council_war
"""

from __future__ import annotations

from typing import Any, Dict, List

BOOK1_PART1_SPECS: List[Dict[str, Any]] = [
    # =========================================================================
    # SPOOL 1: ACT I — CALADAN & THE FALLING SHIELDS (6 encounters)
    # =========================================================================
    {
        "id": "b1_caladan_gom_jabbar",
        "title": "The Box and the Needle",
        "is_opening": True,
        "graph_x": 0,
        "graph_y": 0,
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_jessica",
        "ally_npc": "char_irulan",
        "prose": (
            "\"A beginning is the time for taking the most delicate care that the balances are correct.\" "
            "— Princess Irulan, Manual of Muad'Dib.\n\n"
            "Sea rain hammers the leaded panes of Castle Caladan while Reverend Mother Gaius Helen Mohiam "
            "holds the green-tipped gom jabbar a finger's breadth from your throat. Your right hand rests "
            "inside her black box; nerve-induction fire climbs from knuckles to elbow as if flesh were "
            "peeling cleanly from bone. Beyond the oak doors, Lady Jessica waits in rigid silence, torn "
            "between the Sisterhood that forged her and the son she dared to bear out of love. The old "
            "witch watches your pupils for the animal flinch."
        ),
        "options": [
            {
                "text": "Recite the Litany Against Fear inwardly and hold your hand motionless inside the blazing box.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Heat crests and breaks like Caladan surf against rock; when Mohiam withdraws the box, "
                            "your skin is unmarred, and Jessica exhales a sharp, proud breath beyond the threshold as "
                            "the Reverend Mother murmurs that no boy has endured so much."
                        ),
                        "next": "b1_arrakeen_landing",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your jaw locks against a scream while sweat beads beneath your collar; you pass the "
                            "humanity test by a razor's edge, yet Mohiam's narrowed gaze notes how dangerously your "
                            "prana-bindu discipline trembles under ancestral anger."
                        ),
                        "next": "b1_arrakeen_landing",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Stillness holds your nerves steady, yet beneath the litany a colder clarity awakens: "
                            "the Sisterhood did not test whether you are human, only whether an unscheduled male "
                            "can be collared before Arrakis rewrites their breeding ledger."
                        ),
                        "next": "b1_arrakeen_landing",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Study Mohiam's breathing and eyelid twitches to measure the Sisterhood's hidden fear of you.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Even through searing agony you catch the Reverend Mother's micro-hesitation when you "
                            "mention Arrakis; she recognizes your mother's illicit training instantly and concedes "
                            "a wintry, guarded respect before lowering the poisoned needle."
                        ),
                        "next": "b1_arrakeen_landing",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Mohiam senses your scrutiny and twists the pain dial a ruthless fraction higher, "
                            "forcing your eyes back toward the floor while reminding Jessica afterward that clever "
                            "tools require tighter harnesses than dull ones."
                        ),
                        "next": "b1_arrakeen_landing",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Reading her face reveals an unexpected tremor of dread—not for House Atreides, "
                            "whose doom she already treats as settled, but for a dark gulf in the breeding plan "
                            "where even the Reverend Mothers dare not look."
                        ),
                        "next": "b1_arrakeen_landing",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Meet Mohiam's hooded gaze unflinchingly and reject the Sisterhood's claim over Atreides blood.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "GTE",
                "gate_threshold": -0.20,
                "reactions": [
                    {
                        "text": (
                            "Your voice rings with a dry authority older than fifteen summers; Mohiam snaps the "
                            "box shut in veiled alarm, while Jessica steps inside half-terrified and half-exultant "
                            "that her son refuses every Bene Gesserit leash."
                        ),
                        "next": "b1_arrakeen_landing",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Defiance earns you a stinging rebuke from the old Truthsayer; she warns that pride "
                            "never turned a Harkonnen blade on Arrakis, leaving Jessica pale with dread as the "
                            "Guild shuttle waits beyond the cliffs."
                        ),
                        "next": "b1_arrakeen_landing",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Mohiam's lip curls into an unsettling smile: defiance, she whispers, is merely another "
                            "wild gene the Missionaria Protectiva knows how to harvest once the desert strips an "
                            "Atreides down to desperation."
                        ),
                        "next": "b1_arrakeen_landing",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Speak aloud of the sun-bleached cavern and the blue-eyed desert girl from your waking dreams.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "The name of a cavern you have never visited stills Mohiam's veined hand completely; "
                            "for one stark second the Truthsayer stares at a boy who has already begun stepping "
                            "outside the Sisterhood's carefully tended calendar."
                        ),
                        "next": "b1_arrakeen_landing",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Mohiam dismisses dreams as adolescent spice-hunger, yet she questions Jessica harshly "
                            "once you depart, planting a brittle suspicion between mother and son before your "
                            "House even boards the waiting Heighliner."
                        ),
                        "next": "b1_arrakeen_landing",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "As the words leave your tongue, the rain-washed study blurs briefly into dry cinnamon "
                            "air and roaring crowds; you realize with quiet chill that speaking a vision aloud "
                            "gives it weight, like stepping onto sliding scree."
                        ),
                        "next": "b1_arrakeen_landing",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_arrakeen_landing",
        "title": "The Dry Wind of Arrakeen",
        "graph_x": 140,
        "graph_y": 0,
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Ecology_Spice",
        "focal_npc": "char_jessica",
        "ally_npc": "char_duncan",
        "prose": (
            "Arrakeen greets House Atreides with furnace glare and the metallic tang of cinnamon dust. "
            "Outside the Residency gates, twenty irrigated date palms drink enough water every day to "
            "sustain a hundred desert men—a monument to imperial excess watched by silent, ragged beggars. "
            "Inside the cool stone portico, Shadout Mapes clutches a hidden crysknife beneath her robes, "
            "testing Lady Jessica with ancient Missionaria riddles, while Duncan Idaho arrives straight "
            "from the Fremen sietches with word that Harkonnen sabotage already festers across the spice works."
        ),
        "options": [
            {
                "text": "Question the palm trees' water waste openly and vow to earn Arrakis's respect by desert standards.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Duncan flashes a wolfish grin and murmurs that Stilgar's desert fighters notice every "
                            "drop a ruler spills; word spreads through the servants' quarters before sundown that "
                            "the young Atreides understands thirst."
                        ),
                        "next": "b1_banquet_politics",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The Residency steward stiffens, insisting those palms anchor local water-merchants' "
                            "confidence in Duke Leto's wealth; your desert candor unsettles the town elites even "
                            "as unseen watchers slip inside the palace walls."
                        ),
                        "next": "b1_hunter_seeker",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Shadout Mapes catches your remark from the doorway and whispers a strange blessing "
                            "in Chakobsa—making you wonder how much of your own conscience was already anticipated "
                            "by centuries-old Bene Gesserit pamphlets."
                        ),
                        "next": "b1_hunter_seeker",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Walk the Residency perimeters with Duncan Idaho and drill the guard shifts against Harkonnen infiltrators.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Duncan shows you every blind corner along the shield-wall vents and praises your "
                            "soldier's eye; hardened Atreides troopers double the courtyard watch while the Duke "
                            "prepares to face the town's anxious power brokers."
                        ),
                        "next": "b1_banquet_politics",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Too many masonry corridors were altered during the Harkonnen departure to sweep in a "
                            "single afternoon; despite Duncan's vigilance, an unsealed ventilation shaft above your "
                            "sleeping alcove remains dangerously overlooked."
                        ),
                        "next": "b1_hunter_seeker",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Reviewing guard rosters reveals a subtler vulnerability than knives in the dark: "
                            "half the town's merchants already trade secrets with Guild bankers who profit whether "
                            "hawk or griffin rules Arrakeen."
                        ),
                        "next": "b1_banquet_politics",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Stand quietly as Jessica invokes the Missionaria Protectiva cadence to win Shadout Mapes's loyalty.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "When Jessica names the milky blade a 'maker of death,' Mapes drops to her knees in "
                            "weeping awe, swearing service to the household and warning softly of a traitor hidden "
                            "within the Residency."
                        ),
                        "next": "b1_hunter_seeker",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Mapes yields the crysknife to Jessica's trained rhythm, yet Duncan frowns from the "
                            "archway—uneasy at seeing proud desert people steered by Sisterhood folklore rather "
                            "than honest alliances forged in daylight."
                        ),
                        "next": "b1_banquet_politics",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Watching Mapes kiss Jessica's sleeve leaves a cold grit in your throat: the myth "
                            "works far too easily, like dry brush waiting for a single careless spark to consume "
                            "both prophet and faithful."
                        ),
                        "next": "b1_hunter_seeker",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Send for Dr. Liet-Kynes's arid weather logs and inspect the Residency's deep windtrap cisterns.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Down in the humid stone cisterns, condensation rings reveal how fiercely Arrakis "
                            "guards every vapor molecule; Kynes's dry marginalia earn your respect before the "
                            "planetologist ever enters Duke Leto's dining hall."
                        ),
                        "next": "b1_banquet_politics",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The cistern ledgers are half-erased by retreating Harkonnen clerks, and your absence "
                            "from the upper wing leaves your quarters unguarded until a faint suspensor whine "
                            "draws you back upstairs."
                        ),
                        "next": "b1_hunter_seeker",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Comparing windtrap yield against official CHOAM census rolls exposes an astonishing "
                            "discrepancy: far more people live beyond the Shield Wall than the Imperium's maps "
                            "admit, and someone is paying to keep them invisible."
                        ),
                        "next": "b1_banquet_politics",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_hunter_seeker",
        "title": "The Floating Needle",
        "graph_x": 280,
        "graph_y": -100,
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_jessica",
        "ally_npc": "char_harkonnen",
        "prose": (
            "Morning sunlight slashes across your bedchamber while you finish reviewing filmbook notes on "
            "Arrakis's flora. Then a faint insect whine breaks the dry hush. Slipping from a crack behind "
            "the carved headboard, a five-centimeter metallic hunter-seeker hovers on silent suspensors, "
            "its poisoned tip twitching toward the tremor of your pulse. Somewhere inside the Residency's "
            "thick stone masonry, a Harkonnen operator peers through its pinpoint optical lens, blind to "
            "anything that does not move. One breath too quick means instant death."
        ),
        "options": [
            {
                "text": "Lock every muscle into prana-bindu stillness until the hovering dart drifts into snatching range.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "You become carved marble until the needle passes your cheek; then your palm closes "
                            "behind its tail cone and smashes the nose flat against the doorpost before the "
                            "assassin's relay even registers motion."
                        ),
                        "next": "b1_banquet_politics",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your fingers catch the slick alloy casing a hair too late, grazing your sleeve with "
                            "crushed venom dust; Jessica's face drains of color as guards tear open the plaster "
                            "wall to find a walled-up Harkonnen corpse."
                        ),
                        "next": "b1_carryall_worm",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Holding that shattered needle reveals a chilling detail: the micro-suspensor is "
                            "Imperial-grade rather than Giedi Prime surplus, hinting that Baron Harkonnen is not "
                            "hunting House Atreides alone."
                        ),
                        "next": "b1_banquet_politics",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Hurl your heavy filmbook projector across the room to lure the operator's blind lens off-line.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "The dart snaps toward the clattering metal decoy, exposing its control vector long "
                            "enough for you to crush it beneath a heavy stool and guide Thufir Hawat's men straight "
                            "to the concealed wall chamber."
                        ),
                        "next": "b1_banquet_politics",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The operator recovers faster than expected, whipping the needle back across the "
                            "threshold just as Shadout Mapes bursts in; only your desperate shove keeps the "
                            "assassin's dart from her throat."
                        ),
                        "next": "b1_carryall_worm",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "While guards drag the half-starved operator from his mortar coffin, you notice the "
                            "man's relief at dying quickly—proof that the Baron's real trap for your father is "
                            "still coiled deeper inside the household."
                        ),
                        "next": "b1_carryall_worm",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Follow the razor-bright prescient flash of the dart's pivot and strike where it has not yet turned.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Your hand moves half a heartbeat ahead of the machine's arc, closing neatly over the "
                            "dead center of its casing; Jessica stares at your unshaken pulse and whispers that "
                            "your reflexes no longer belong solely to training."
                        ),
                        "next": "b1_carryall_worm",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "A dizzying double-image floods your vision—two versions of the bedroom overlapping—and "
                            "though you dash the needle into stone, the sudden migraine leaves you gripping the "
                            "bedpost while guards flood the corridor."
                        ),
                        "next": "b1_banquet_politics",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Capturing the hunter-seeker by foresight feels eerily like lifting a chess piece "
                            "whose fall was scripted hours ago; for the first time you wonder whether knowing the "
                            "next second frees a man or traps him."
                        ),
                        "next": "b1_carryall_worm",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Shield the entering housemaid from the dart and trace Harkonnen bricklayers through local whispers.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Pulling Mapes clear as you smash the needle wins fierce devotion from the desert-born "
                            "servants; before noon an anonymous water-carrier slips Atreides guards the names of "
                            "three smuggler crews paid by Harkonnen agents."
                        ),
                        "next": "b1_banquet_politics",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The brief delay lets the sealed assassin swallow his suicide capsule before Thufir "
                            "can question him, costing your father crucial proof of how the Baron's men bypassed "
                            "the palace sweeps."
                        ),
                        "next": "b1_carryall_worm",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Mapes presses her forehead to the floor in gratitude, yet mutters darkly about an "
                            "enemy inside the Duke's own circle—someone too trusted for ordinary house-guards "
                            "to suspect."
                        ),
                        "next": "b1_banquet_politics",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_banquet_politics",
        "title": "Water at the Duke's Table",
        "graph_x": 380,
        "graph_y": 80,
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_jessica",
        "ally_npc": "char_guild_tleilax",
        "prose": (
            "Beneath the mounted black bull's head of old Duke Paulus, the Arrakeen dining hall glitters "
            "with crystal flagons and covert malice. Water-shipper Lingar Bewt, CHOAM financiers, Guild "
            "representative Esmar Tuek, and Imperial Planetologist Liet-Kynes sit ringed around your "
            "father's table while floating poison-snoopers drift above spiced wine. When Duke Leto insists "
            "the used hand-washing towels be given to desert beggars outside the doors, the water-barons "
            "stiffen in quiet fury, and Jessica's subtle hand-signs warn that every sentence spoken tonight "
            "is a blade in velvet."
        ),
        "options": [
            {
                "text": "Back Duke Leto's water charity publicly and shame the water-shippers before the entire hall.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Your calm defense of the beggars silences Lingar Bewt's sneer; across the table "
                            "Liet-Kynes lifts his silver cup a millimeter in approval, recognizing a Duke's heir "
                            "who refuses to treat thirst as private merchandise."
                        ),
                        "next": "b1_carryall_worm",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The water-merchants mask their resentment behind icy courtesies, yet Esmar Tuek "
                            "notes quietly that offended monopolists rarely protect a new governor's supply lines "
                            "when storms gather over Arrakeen."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even as Bewt sputters, you catch Dr. Yueh watching from the shadowed gallery with "
                            "unbearable sorrow in his dark eyes—a hairline crack of human grief no poison-snooper "
                            "in the room can detect."
                        ),
                        "next": "b1_carryall_worm",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Counter the Guild banker's thinly veiled threats over spice quotas with cool Landsraad steel.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "When the banker hints that CHOAM directors expect uninterrupted harvests, your "
                            "measured reply reminds every noble guest that House Atreides holds legal fief-right "
                            "and will not be bullied by hired accountants."
                        ),
                        "next": "b1_carryall_worm",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The Guild representative smiles thinly and retreats into ledger formalities, leaving "
                            "Duke Leto with the unmistakable certainty that orbital transport tariffs will tighten "
                            "the instant Harkonnen raiders test his flanks."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Between the banker's polished phrases you glimpse a deeper truth: the Spacing Guild "
                            "does not care who bleeds on Dune so long as the orange dust flows uninterrupted to "
                            "their hidden navigators."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Draw Dr. Liet-Kynes into a candid exchange on windtraps, dew collectors, and deep-desert life.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Kynes's stiff imperial mask cracks into genuine fire as he speaks of root-binding "
                            "grasses and hidden micro-climates; before dessert is cleared, he invites you and the "
                            "Duke on tomorrow's desert inspection flight."
                        ),
                        "next": "b1_carryall_worm",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The CHOAM delegates laugh awkwardly at your earnest ecological questions, mocking "
                            "dreamers who imagine grass growing on Dune, while Kynes retreats behind cautious "
                            "silence until the hall empties."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Under Kynes's dry scientific cadence pulses the cadence of a secret priesthood: "
                            "the Imperial Judge of the Change is not merely cataloging sand—he is sheltering a "
                            "planetary conspiracy centuries in the making."
                        ),
                        "next": "b1_carryall_worm",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Mirror Jessica's discreet Bene Gesserit hand-signals to expose which guest serves Harkonnen gold.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Working in silent tandem with Jessica, you trap a smuggler agent into contradicting "
                            "his own shipping dates, handing Duke Leto a crisp map of which Arrakeen factions will "
                            "sell the gates at midnight."
                        ),
                        "next": "b1_carryall_worm",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The Guild banker notices the swift glances between mother and son and chills the "
                            "table with a pointed toast to Bene Gesserit subtleties, reminding everyone how little "
                            "the Great Houses trust witches."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Jessica's flawless command of the room unsettles even your father's lieutenants; "
                            "reading the subtle recoil on Thufir Hawat's distant reports, you realize her very "
                            "competence makes her the Baron's easiest scapegoat."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_carryall_worm",
        "title": "Sign of Shai-Hulud",
        "graph_x": 490,
        "graph_y": -40,
        "primary_axis": "Ecology_Spice",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_duncan",
        "ally_npc": "char_stilgar",
        "prose": (
            "Far beyond the northern Shield Wall, Duke Leto's ornithopter banks over a boiling plume of "
            "cinnamon spice dust. Below, an ancient factory crawler churns across an open spice blow while "
            "its escort carryall is mysteriously nowhere in the sky. Then Liet-Kynes points toward a faint "
            "ridge rippling across the erg like a submarine wake—wormsign, massive and closing fast. "
            "Twenty-six workers are trapped on the doomed metal hull while your father's escort craft can "
            "barely lift them all if you dive straight into the Maker's path."
        ),
        "options": [
            {
                "text": "Urge Duke Leto to abandon the spice harvest and dive straight down to lift every trapped crewman.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Wings groaning under overloaded weight, the Duke's craft clears the dunes seconds "
                            "before a ringed titan swallows the crawler whole; Kynes murmurs quietly beside you "
                            "that this Duke values flesh above melange."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Every worker survives, though the lost harvester drops Atreides spice output below "
                            "CHOAM's quarterly demand; back in Arrakeen, Duncan warns that the missing carryall "
                            "proves Baron Harkonnen's saboteurs already sit inside your hangars."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "As the colossal mouth engulfs steel and saffron dust alike, a sudden reverence grips "
                            "your chest: no imperial house truly owns Arrakis; every governor merely squats on the "
                            "back of a living god."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Hold your gaze on the sandworm's breaching rings and trace the fierce chemistry of the spice blow.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Ozone and raw melange blast through the cabin vents, snapping your Mentat-trained "
                            "mind into startling focus; for a heartbeat you perceive the sandworm's life-cycle as "
                            "the pulsing axle of the entire Imperium."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The concentrated spice plume rushes straight to your blood, blinding you with "
                            "jagged flashes of burning city towers until Duncan steadies your shoulder and slams "
                            "the cabin air-seals shut."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Watching the Maker roar back beneath the dunes, you notice the tiny spark of "
                            "lightning flickering inside its gullet—an ecological weapon far deadlier than any "
                            "Landsraad frigate if someone learned how to ride it."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Log the missing carryall's beacon codes immediately to expose the CHOAM sabotage syndicate.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Your cool diagnostic sweep captures the jammed relay frequencies before the crawler "
                            "vanishes; Duncan uses those signatures at dusk to arrest two Harkonnen mechanics "
                            "tampering with the garrison's wing-locks."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Kynes watches your clinical focus on salvage ledgers with veiled disappointment, "
                            "murmuring that offworld rulers always calculate contracts faster than they learn "
                            "the law of the desert."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "The jammed carryall frequency carries an encryption key issued not on Giedi Prime "
                            "but at the Imperial court on Kaitain—confirming that Shaddam IV himself wants House "
                            "Atreides crippled before nightfall."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Repeat Kynes's quiet desert invocation to Shai-Hulud and ask how the Fremen read wormsign.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Kynes's eyes widen behind his stillsuit goggles; in quiet respect he adjusts your "
                            "collar-seal properly and whispers that you already wear the suit in the Fremen way, "
                            "without ever having been taught."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Duke Leto glances back at your easy rapport with the Imperial ecologist, half-amused "
                            "and half-sober as he realizes Arrakis is already reshaping his son faster than "
                            "Caladan ever did."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hearing the native invocation from an Atreides mouth jolts Kynes into an unguarded "
                            "murmur about Stilgar's southern sietches—revealing a refuge beyond the Shield Wall "
                            "should the Residency walls fall."
                        ),
                        "next": "b1_night_of_shields",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_night_of_shields",
        "title": "The Falling of the House Shields",
        "graph_x": 600,
        "graph_y": 0,
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Jihad_Restraint",
        "focal_npc": "char_duncan",
        "ally_npc": "char_harkonnen",
        "prose": (
            "Midnight splits open with the scream of falling lighters and antique artillery shells pounding "
            "Atreides troops inside their limestone caves. Wellington Yueh has dropped the Residency "
            "shields, selling Duke Leto into Baron Harkonnen's floating grasp—yet the broken physician "
            "also slipped you your father's ducal signet and a desert fremkit before fleeing to his doom. "
            "Beneath the ruined ecological station, Duncan Idaho stands blood-slicked in a narrow granite "
            "corridor, twin blades whirling against disguised Imperial Sardaukar to buy you one minute of "
            "life while two escape corridors beckon beyond the smoke."
        ),
        "options": [
            {
                "text": "Seize Yueh's fremkit, lift off with Jessica, and dive straight into the howling Coriolis storm.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "You pitch the ornithopter's wings into the screaming wall of dust where no Harkonnen "
                            "pursuer dares follow; lightning cracks over the canopy as Arrakis swallows the heir "
                            "of Caladan into its secret heart."
                        ),
                        "next": "b1_tent_terrible_purpose",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Sand-scour strips your tail vanes before you reach the deep erg, slamming the "
                            "ornithopter down along the western escarpment where silent desert shadows close "
                            "around the wreckage with drawn stillsuit knives."
                        ),
                        "next": "b1_tent_terrible_purpose",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "A fierce updraft tears you off the storm-edge toward a concealed smuggler beacon "
                            "flashing beneath the basalt crags—Gurney's old emergency code blinking through the "
                            "ash of burning Arrakeen."
                        ),
                        "next": "b1_smuggler_sanctuary",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Follow Gurney's coded distress flare westward toward the smuggler ridges beyond the Shield Wall.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Skimming low beneath the Harkonnen search-beams, you touch down along the broken "
                            "caravan track where spice smugglers and surviving Atreides troopers pull your battered "
                            "ornithopter under camouflage netting."
                        ),
                        "next": "b1_smuggler_sanctuary",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Harkonnen patrol thopters sweep the smuggler flats with lasguns, forcing you into a "
                            "narrow canyon shelter beside desperate water-runners who know far too much about the "
                            "Baron's price on your head."
                        ),
                        "next": "b1_smuggler_sanctuary",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Sardaukar interceptors block the western pass entirely; forced to bank south with "
                            "empty fuel cells, you ride the storm-front into the open dunes with nothing left "
                            "except Yueh's desert stilltent."
                        ),
                        "next": "b1_tent_terrible_purpose",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Swear blood vengeance as Duncan holds the Sardaukar door, gripping your father's ducal signet ring.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "GTE",
                "gate_threshold": -0.20,
                "reactions": [
                    {
                        "text": (
                            "Duncan dies standing atop nineteen Sardaukar bodies so you can clear the tunnel; "
                            "cold fury hardens inside your ribs as you drive southward into the dunes, carrying "
                            "a debt only an empire can pay."
                        ),
                        "next": "b1_tent_terrible_purpose",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Rage slows your launch by ten lethal seconds; flack shatters your port wing and "
                            "forces a brutal skid onto the smuggler flats while Harkonnen searchlights comb the "
                            "smoking ridges behind you."
                        ),
                        "next": "b1_smuggler_sanctuary",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even as you swear to burn Giedi Prime and Kaitain alike, a cold detachment whispers "
                            "that Baron Harkonnen thrives on predictable vendettas—if you would survive, you must "
                            "enter the shadows he cannot count."
                        ),
                        "next": "b1_smuggler_sanctuary",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Trust Liet-Kynes's sealed escape shaft beneath the ecological lab to vanish into the open bled.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Kynes locks the granite hatch behind you with quiet serenity, sending you down the "
                            "cool botanical conduit to a waiting ornithopter primed for the deep desert while he "
                            "remains behind to face Imperial arrest."
                        ),
                        "next": "b1_tent_terrible_purpose",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Collapsed masonry blocks the lower desert exit, forcing you and Jessica through a "
                            "smuggler water-tunnel that surfaces miles west among wary contraband runners watching "
                            "Arrakeen burn on the horizon."
                        ),
                        "next": "b1_smuggler_sanctuary",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Inside Kynes's hidden flight satchel you find coded Fremen water-maps beside a "
                            "sealed crysknife sheath—proof the planetologist chose House Atreides as his final "
                            "gamble before the storm closed in."
                        ),
                        "next": "b1_tent_terrible_purpose",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    # =========================================================================
    # SPOOL 2: ACT II-A — DEEP DESERT & SIETCH TABR (9 encounters)
    # =========================================================================
    {
        "id": "b1_tent_terrible_purpose",
        "title": "The Stilltent and the Terrible Purpose",
        "graph_x": 720,
        "graph_y": -280,
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Jihad_Restraint",
        "focal_npc": "char_jessica",
        "ally_npc": "char_harkonnen",
        "prose": (
            "\"Greatness is a transitory experience. It is never consistent. It depends in part upon the "
            "myth-making imagination of humankind.\" — Princess Irulan, Arrakis Awakening.\n\n"
            "Buried beneath twenty feet of storm-piled sand inside a sealed stilltent, cinnamon-rich air "
            "cracks open your Mentat-trained mind like dry clay. Grief hits before memory finishes forming: "
            "your father is dead on a Harkonnen table, and the Baron's own vicious blood flows through your "
            "mother's concealed parentage into your veins. Worse still, vast futures roar across your skull—"
            "green-and-black banners sweeping across sixty-one billion throats in a howling Fremen jihad "
            "waged in your name."
        ),
        "options": [
            {
                "text": "Recoil from the vision of galactic holy war and swear to bend every choice away from jihad.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Trembling in the humid dark, you grip your mother's hand and vow never to loose "
                            "fanatic legions upon the stars; when morning clears the dunes, you dig out determined "
                            "to honor Kynes's quiet dream."
                        ),
                        "next": "b1_kynes_desert_death",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Every time you push the burning banners away, the vision folds back along another "
                            "canyon wall; survival itself demands desert shelter, and shelter draws armed Fremen "
                            "out of the basalt shadows."
                        ),
                        "next": "b1_jamis_tahaddi",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Rejecting the crusade strips away prescient certainty, leaving a terrible clarity: "
                            "the race-consciousness of humanity hungers for violent mingling, and your mercy alone "
                            "may never be strong enough to stop it."
                        ),
                        "next": "b1_kynes_desert_death",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Confront Lady Jessica with the hidden truth of her Harkonnen father and the Sisterhood's breeding web.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Jessica breaks down for the first time in your life, weeping both for Leto and for "
                            "the freakish genetic ladder that made you; stripping away her illusions clears the "
                            "air before you face Stilgar's patrol."
                        ),
                        "next": "b1_jamis_tahaddi",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your cold Mentat dissection wounds Jessica more deeply than any Harkonnen whip; "
                            "silence settles thick inside the stilltent until thumper vibrations outside force "
                            "mother and son back into desperate alliance."
                        ),
                        "next": "b1_kynes_desert_death",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Naming Baron Harkonnen as your grandfather reveals a chilling symmetry: the Baron's "
                            "ruthlessness and the Duke's honor now share one skull, waiting to see which ancestor "
                            "claims your desert survival."
                        ),
                        "next": "b1_jamis_tahaddi",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Plunge deeper into the spice trance to map the narrow canyon where House Atreides still lives.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Time unfolds like sunlit dunes seen from high ridge crests; you trace a razor-thin "
                            "corridor past Harkonnen thopters toward Stilgar's cavern while catching a first faint "
                            "glimpse of a far longer golden road."
                        ),
                        "next": "b1_kynes_desert_death",
                        "slope": "ascendant",
                        "extra_effects": [("char_atreides", "Golden_Path", 0.08)],
                    },
                    {
                        "text": (
                            "The torrent of overlapping timelines nearly snaps your awareness in two; Jessica "
                            "slaps cold stillsuit moisture across your forehead as dawn breaks and Fremen scouts "
                            "ring your buried ridge."
                        ),
                        "next": "b1_jamis_tahaddi",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Deep inside the trance you discover an abyss the oracle cannot illuminate—a sudden "
                            "mist obscuring a knife-fight in lamplight, proving that even absolute vision goes "
                            "blind whenever free men duel to the death."
                        ),
                        "next": "b1_jamis_tahaddi",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Accept the terrible purpose as the only weapon sharp enough to break Shaddam and the Baron.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Grief freezes into diamond clarity; when you unseal the tent flap and step onto "
                            "the scarlet dawn dunes, you no longer look like a fugitive boy, and Jessica shivers "
                            "at the sudden command in your stride."
                        ),
                        "next": "b1_jamis_tahaddi",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Jessica warns sharply that embracing fanaticism makes you a captive of the very "
                            "crowd you intend to rule, yet desert necessity already drives you toward the rocks "
                            "where Kynes's loyalists gather."
                        ),
                        "next": "b1_kynes_desert_death",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "You whisper the name Muad'Dib before anyone has given it to you, feeling the vast "
                            "machinery of myth click shut around your ankles like iron fetters disguised as a crown."
                        ),
                        "next": "b1_kynes_desert_death",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_kynes_desert_death",
        "title": "The Planetologist's Last Lecture",
        "graph_x": 820,
        "graph_y": -340,
        "primary_axis": "Ecology_Spice",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_chani",
        "prose": (
            "Out on the blinding salt flats where Harkonnen troopers abandoned Liet-Kynes without a "
            "stillsuit, the dying ecologist hears his dead father's dry voice lecturing above a swelling "
            "pre-spice blow until the earth itself erupts and claims him. Across the jagged basin at "
            "Sietch Tabr's outer watchpost, Stilgar and Kynes's fiery young daughter Chani receive the "
            "distress drum from the flats. Grieving and wary, the Fremen troop surrounds you and Jessica "
            "beneath hanging basalt ledges, weighing whether your water belongs to the tribe or to Kynes's dream."
        ),
        "options": [
            {
                "text": "Swear before Stilgar and Chani that Arrakis will bloom into the green world Kynes mapped.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Chani's fierce grief softens into taut wonder; lowering her crysknife, she tells "
                            "Stilgar that her father risked death for this Atreides heir, securing you refuge "
                            "inside the hidden wind-traps of Sietch Tabr."
                        ),
                        "next": "b1_sandrider_trial",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Stilgar grunts that offworld promises evaporate faster than dew at noon; before any "
                            "outsider touches Kynes's ecological legacy, your mother must prove her weirding worth "
                            "before the sietch's dying Reverend Mother."
                        ),
                        "next": "b1_water_of_life_jessica",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Pledging paradise stirs a perilous whisper among the rear guards—not Kynes's patient "
                            "botany, but old Missionaria verses promising a green miracle delivered in a single "
                            "generation by an offworld messiah."
                        ),
                        "next": "b1_missionaria_codex",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Ask Chani quietly how her father balanced the greening dream against the survival of Shai-Hulud.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Chani studies your eyes with sudden sharpness—no outsider has ever asked that "
                            "paradox aloud—and leads you down the hidden scree trail to show you how desert "
                            "riders revere the Grandfather."
                        ),
                        "next": "b1_sandrider_trial",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Stilgar interrupts gruffly, saying such philosophical riddles belong to the wise "
                            "women praying in the deep cavern vaults rather than unproven fugitives whose "
                            "water-rings remain uncounted under the blazing sun."
                        ),
                        "next": "b1_water_of_life_jessica",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Her low answer exposes a fault line running straight through Kynes's legacy: "
                            "the green paradise the tribes pray for and the dry erg that births melange cannot "
                            "forever occupy the same horizon."
                        ),
                        "next": "b1_missionaria_codex",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Weave Kynes's martyrdom into the Lisan al-Gaib prophecy to bind the grieving tribes instantly.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Older troopers drop to one knee muttering the desert litany while Jessica's dark "
                            "eyes flash warning; the Missionaria script takes hold like wildfire, pulling every "
                            "factions' eyes toward the cavern rites."
                        ),
                        "next": "b1_missionaria_codex",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Chani's blade snaps back up toward your chest, furious that an offworlder would "
                            "wrap her father's blood in priestcraft; Stilgar barely stays her hand and orders "
                            "you marched straight to the Reverend Mother."
                        ),
                        "next": "b1_water_of_life_jessica",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "The chant swells so swiftly along the rock ledges that even Stilgar looks unsettled—"
                            "reminding you that a prophet who rides borrowed scripture soon discovers the crowd "
                            "holds the reins."
                        ),
                        "next": "b1_missionaria_codex",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Check your stillsuit seals in silent desert courtesy and ask only for a fair trial of worth.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Stilgar spits onto the rock in formal tribute to your water-discipline and clasps "
                            "your forearm; a boy who wastes neither moisture nor boasts deserves a place on the "
                            "open sands beside the troop."
                        ),
                        "next": "b1_sandrider_trial",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your restraint impresses Stilgar, though old Ramallo's messengers insist Jessica "
                            "cannot remain unexamined inside the sietch—pulling your household directly toward "
                            "the trial of the drowned worm."
                        ),
                        "next": "b1_water_of_life_jessica",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Chani walks beside you down the shadowed passage and murmurs that humility is "
                            "rarer than rain on Arrakis, though her gaze lingers thoughtfully on the ducal "
                            "signet hidden beneath your glove."
                        ),
                        "next": "b1_sandrider_trial",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_jamis_tahaddi",
        "title": "Tahaddi al-Burhan",
        "graph_x": 820,
        "graph_y": -180,
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Jihad_Restraint",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_chani",
        "prose": (
            "Inside the rock cavern of Sietch Tabr, glowglobes cast harsh amber across a ring of "
            "blue-within-blue eyes. Furious at having been tripped by Jessica on the scree slope, Jamis "
            "invokes tahaddi al-burhan—the challenge to the death—claiming your water and your life. "
            "Chani presses her own crysknife into your palm and whispers how Jamis favors a low shoulder "
            "feint. Yet your muscles remember years of slow shield-fighting drills with Duncan and Gurney, "
            "and in this shadowed hollow your prescience lies utterly blind."
        ),
        "options": [
            {
                "text": "End Jamis cleanly when forced, then weep genuine tears at his funeral and call him friend.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "When salt moisture rolls down your cheeks beside the deathstills, a hush of awe "
                            "sweeps the cavern: 'He gives moisture to the dead!' Stilgar seals your kinship "
                            "and invites you to train upon the open dunes."
                        ),
                        "next": "b1_sandrider_trial",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Some hardline warriors suspect an offworld trick until Harah steps forward to bind "
                            "your household oath; shaken by your first kill, you follow Jessica deeper into "
                            "the cavern where Ramallo awaits."
                        ),
                        "next": "b1_water_of_life_jessica",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "As the water-rings clink into your hand, you realize grief itself has become liturgy: "
                            "the tribe remembers your tears not as a boy's sorrow, but as the sign of a destined "
                            "Usul."
                        ),
                        "next": "b1_sandrider_trial",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Strike with merciless Bene Gesserit speed so every warrior sees the lethal price of defiance.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "You pivot outside Jamis's lunge and finish the bout in four blinding heartbeats; "
                            "shocked murmurs ripple across the circle as Stilgar recognizes a killer forged far "
                            "beyond desert blades."
                        ),
                        "next": "b1_sandrider_trial",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Jessica watches with cold unease as the crowd roars for blood rather than mourning; "
                            "she urges you away from the exultant fighters toward the quiet chamber where the "
                            "sietch's old Reverend Mother lies failing."
                        ),
                        "next": "b1_water_of_life_jessica",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Looking down at Jamis's cooling frame, you taste an icy exhilaration that terrifies "
                            "you more than fear ever did—the ghost of the Baron's arena laughing faintly beneath "
                            "your stillsuit."
                        ),
                        "next": "b1_water_of_life_jessica",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Ask twice if Jamis yields, breaking his rhythm until the blind moment opens without hatred.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "The crowd hisses at your unfamiliar mercy until Stilgar realizes you simply never "
                            "knew Fremen law forbids surrender; when you finally strike true, Chani touches your "
                            "wrist with fierce, quiet relief."
                        ),
                        "next": "b1_sandrider_trial",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your hesitation nearly costs your ribs when Jamis switches hands mid-lunge; bleeding "
                            "lightly through your torn tunic, you endure the tribe's harsh scrutiny until Jessica "
                            "claims sanctuary as Sayyadina."
                        ),
                        "next": "b1_water_of_life_jessica",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Surviving a duel unseen by prescience restores a fragile human humility: here, on "
                            "sweat-slick stone, fate did not carry your arm—your own living nerves chose when to "
                            "strike."
                        ),
                        "next": "b1_sandrider_trial",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Accept Harah and Jamis's sons with plain domestic honor, rejecting messianic titles altogether.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Harah lifts her chin in proud surprise as you accept her as a servant of honor "
                            "rather than spoil; even the skeptical elders nod as Jessica prepares to shoulder the "
                            "tribe's sacred burden."
                        ),
                        "next": "b1_water_of_life_jessica",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Refusing the whispered name of Mahdi baffles the younger Zealots, forcing Stilgar "
                            "to test your nerve beneath the open desert sky before rumors of weakness spread "
                            "across the cavern."
                        ),
                        "next": "b1_sandrider_trial",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Yet the very plainness of your gesture strikes the Fremen as deeper mystery; "
                            "Jessica warns softly that a modest messiah is often ten times harder to unseat "
                            "than a boastful one."
                        ),
                        "next": "b1_water_of_life_jessica",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_water_of_life_jessica",
        "title": "The Agony in the Cavern",
        "graph_x": 940,
        "graph_y": -320,
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_jessica",
        "ally_npc": "char_alia",
        "prose": (
            "Deep inside Sietch Tabr's moisture-sealed sanctuary, dying Reverend Mother Ramallo hands Lady "
            "Jessica a horn of bitter blue fluid drowned from a stunted Maker. To save the tribe's memory "
            "and your sanctuary, Jessica drinks—transmuting lethal bile molecule by molecule inside her "
            "bloodstream. Too late, Ramallo feels the unborn child within Jessica's womb: little Alia "
            "wakes prematurely to an ocean of ancestral voices before she has ever drawn breath. Outside "
            "the curtain, the tribe drinks the sweetened water in spice-drunk communion while Chani draws "
            "near you in the dim amber glow."
        ),
        "options": [
            {
                "text": "Anchor Jessica's mind across the cavern and guard your unborn sister against the waking ancestral swarm.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your steady voice pierces the spice haze as Jessica completes the chemical reversal; "
                            "inside her womb a fierce, brilliant spark steadies, though Jessica whispers afterward "
                            "that Alia will never know an ordinary childhood."
                        ),
                        "next": "b1_chani_son_leto",
                        "slope": "ascendant",
                        "extra_effects": [("char_alia", "Ancestral_Self", 0.12)],
                    },
                    {
                        "text": (
                            "A wave of shared female memory washes out of the sanctuary and nearly drowns your "
                            "own boundary; staggering back into the cool rock gallery, you throw yourself into "
                            "guerrilla drills to escape the echoes."
                        ),
                        "next": "b1_fedaykin_guerrilla",
                        "slope": "contested",
                        "extra_effects": [("char_alia", "Ancestral_Self", -0.08)],
                    },
                    {
                        "text": (
                            "Through the brief psychic link you hear Ramallo's horrified gasp—'Abomination!'—and "
                            "realize the Sisterhood's deepest terror now sleeps beneath your mother's ribs, "
                            "waiting for the southern cisterns to bloom."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "subversive",
                        "extra_effects": [("char_alia", "Ancestral_Self", -0.10)],
                    },
                ],
            },
            {
                "text": "Lead Chani beyond the spice-drunk crowd into quiet basalt shadows and choose mortal tenderness.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Far from the chanting hall, Chani's warm hand grounds you in skin, breath, and "
                            "cinnamon-scented laughter; for one rare night the oracle's metallic voice falls quiet "
                            "beside the woman of your earliest dream."
                        ),
                        "next": "b1_chani_son_leto",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Even in the quiet alcove, the tau of the sietch hums through the stone floor; "
                            "Chani clings to you with fierce tenderness yet warns that Harkonnen patrols are "
                            "already probing the northern water-basins."
                        ),
                        "next": "b1_fedaykin_guerrilla",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Kissing Chani beneath the spice fog brings a piercing double-vision: the joy of "
                            "a child soon to come, shadowed by the brittle price every future throne demands "
                            "from love."
                        ),
                        "next": "b1_chani_son_leto",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Let the enthralled sietch hail Jessica's survival as proof of the Voice from the Outer World.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Reverend Mother Jessica emerges draped in desert robes and absolute authority; "
                            "hundreds of warriors pledge their blades to Muad'Dib's weirding commandos before "
                            "the spice-orgy lanterns even dim."
                        ),
                        "next": "b1_fedaykin_guerrilla",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The feverish devotion frightens even Jessica, who feels the tribe's shared memory "
                            "pulling her away from Caladan's restraint toward the secret southern water-vaults "
                            "hoarded for jihad."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Watching grown naibs kneel before your mother reveals how swiftly awe erodes "
                            "brotherhood; inside Jessica's womb, pre-born Alia absorbs every syllable of their "
                            "worship with ancient, hungry attention."
                        ),
                        "next": "b1_chani_son_leto",
                        "slope": "subversive",
                        "extra_effects": [("char_alia", "Jihad_Restraint", 0.10)],
                    },
                ],
            },
            {
                "text": "Analyze the drowned Maker's blue poison to learn how water reshapes the planet's melange chemistry.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Studying the catalyst left in the earthen bowl unlocks a staggering ecological "
                            "secret: water is both Arrakis's paradise and the Maker's lethal chain-reaction "
                            "trigger—knowledge stored down in the southern catchbasins."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Stilgar frowns at your clinical probing of sacred water and insists that no man "
                            "truly grasps the Maker's chemistry until he has fought Harkonnen harvesters in "
                            "the open erg."
                        ),
                        "next": "b1_fedaykin_guerrilla",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "One drop of that unconverted bile still glints like sapphire venom at the cup's "
                            "rim; a cold tremor tells you that someday you will have to drink what no man has "
                            "survived."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_sandrider_trial",
        "title": "Calling the Grandfather of the Desert",
        "graph_x": 940,
        "graph_y": -160,
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Ecology_Spice",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_chani",
        "prose": (
            "Dawn burns copper along the high dune crest south of Sietch Tabr. Stilgar presses two "
            "curved maker hooks into your palms while a thumper pounds out its steady, hypnotic pulse on "
            "the leeward slipface. Half a league out across the bled, the desert heaves upward in a rolling "
            "mound wider than an Imperial frigate—not an ordinary beast, but a scarred Grandfather of the "
            "erg trailing lightning and fierce cinnamon wind. To become a true Fremen man, you must run "
            "into the thunder and scale the living mountain."
        ),
        "options": [
            {
                "text": "Sprint down the slipface, plant both maker hooks beneath a ring segment, and ride Shai-Hulud.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Sand blasts your goggles as you pry open the tender pink underside; the titan rolls "
                            "skyward to shield its flesh, carrying you high above the roaring erg while Stilgar "
                            "shouts that Muad'Dib is a sandrider."
                        ),
                        "next": "b1_fedaykin_guerrilla",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "A violent crest-lurch slams your ribs against horny scale before your second hook "
                            "bites true; bruised and triumphant, you bring the Grandfather round to lift Chani "
                            "and Stilgar's troop onto its back."
                        ),
                        "next": "b1_chani_son_leto",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Standing tall atop half a kilometer of muscle and fire, you feel how effortlessly "
                            "desert mastery transforms a duke's son into a myth—already Stilgar's men watch "
                            "your silhouette with half-religious awe."
                        ),
                        "next": "b1_fedaykin_guerrilla",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Drive the Grandfather far past the customary turn-mark to prove Muad'Dib masters even the deep erg.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "You hold the titan through twenty leagues of blistering wind until even veteran "
                            "riders cheer hoarsely behind you; from that noon onward, the young warriors beg "
                            "to join your weirding death commandos."
                        ),
                        "next": "b1_fedaykin_guerrilla",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Pushing the beast until its rings groan exhausts the troop's water reserves; Chani "
                            "chides your stubborn display afterward in the southern palmaries, reminding you "
                            "that pride kills faster than Harkonnens."
                        ),
                        "next": "b1_chani_son_leto",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Stilgar watches you tame the colossal Maker with a subtle shift in his posture—"
                            "the tragic moment when a free naib begins surrendering his peerhood to become a "
                            "worshipper."
                        ),
                        "next": "b1_fedaykin_guerrilla",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Shut out prescient sight completely and trust only boot-grip, wind-balance, and living nerve.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Without a single foreseen heartbeat, every muscle sings with raw desert joy; "
                            "you leap onto the rolling back by pure human instinct and dismount laughing beside "
                            "Chani in the warm twilight dust."
                        ),
                        "next": "b1_chani_son_leto",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The Grandfather's sudden veer catches you off-stride, forcing a gritty scramble "
                            "along its smoking flank; yet earning the ride without oracle crutches seals an "
                            "honest brotherhood with Stilgar's raiders."
                        ),
                        "next": "b1_fedaykin_guerrilla",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "For one exhilarating hour the open desert belongs to living chance again—"
                            "reminding you how sweet unscripted mortality tastes beside Chani before duty "
                            "drags you back under the shadow of imperial war."
                        ),
                        "next": "b1_chani_son_leto",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Steer the colossal Maker gently away from the salt pan so no sandtrout brood is crushed beneath.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Guiding the titan with minimal hook-pressure lets it submerge unharmed at the "
                            "southern rim; Chani smiles through her veil, saying her father would have wept "
                            "with pride to see such gentle command."
                        ),
                        "next": "b1_chani_son_leto",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "A younger naib grumbles that sparing a worm's flanks shows soft Caladan habits, "
                            "forcing you to prove your steel in the raiding camps before the southern tribes "
                            "trust your battle plans."
                        ),
                        "next": "b1_fedaykin_guerrilla",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Feeling the immense heartbeat slow beneath your boots confirms Kynes's deepest "
                            "maxim: the desert is not an obstacle to conquer, but a delicate rhythm that "
                            "punishes every clumsy master."
                        ),
                        "next": "b1_chani_son_leto",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_fedaykin_guerrilla",
        "title": "The Weirding Way in the Erg",
        "graph_x": 1060,
        "graph_y": -320,
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_harkonnen",
        "prose": (
            "Two burning years have forged an army out of exile. Along sun-baked basalt ledges south of "
            "the Shield Wall, black-robed Fedaykin death commandos drill in the Bene Gesserit weirding "
            "way—moving in silent bursts that turn ordinary knife-fighters into ghosts. Below on the "
            "erg, two sabotaged Harkonnen spice crawlers vomit black smoke while Rabban's relief thopters "
            "flee in panic. Yet the price of victory shows in every scarred face: Stilgar's young warriors "
            "whisper your name like a prayer before battle, and Chani asks quietly how far the fire will run."
        ),
        "options": [
            {
                "text": "Restrict Fedaykin strikes strictly to Harkonnen garrisons and harvesters, sparing every civilian village.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your strict discipline keeps the war focused on spice logistics rather than "
                            "slaughter; town artisans secretly feed intelligence to Stilgar's runners as the "
                            "sietch naibs gather to plan the decisive campaign."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Several Fedaykin captains chafe at sparing collaborators in Carthag, warning that "
                            "mercy lets Rabban's spies report your staging ridges—driving you to seek sharper "
                            "clarity in the sacred cavern."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even as you forbid reprisals, your scouts find crude chalk crescents painted "
                            "on Arrakeen cisterns by unseen zealots—proving the legend of Muad'Dib now breeds "
                            "its own theology beyond your orders."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Unleash the complete Bene Gesserit weirding curriculum so no Sardaukar legion can withstand your troops.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Within a month, five Fedaykin dismantle an entire disguised Sardaukar platoon "
                            "without a single loss; thunderous battle chants shake the cliffs as naibs from "
                            "distant sietches ride north for war council."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Jessica warns sharply that handing Sisterhood combat arts to zealous raiders "
                            "creates an unstoppable instrument; haunted by visions of distant stars aflame, "
                            "you confront the blind veil in your own sight."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Watching young desert boys execute lethal prana-bindu strikes with ecstatic smiles "
                            "freezes your marrow: you have invented the deadliest infantry since Salusa "
                            "Secundus, and they believe paradise lies through blood."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Refuse to challenge Stilgar for naibhood, insisting a ruler needs peers rather than kneeling devotees.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "By declaring that a Duke leads through chosen captains rather than killing his "
                            "own teacher, you break old Fremen precedent and preserve Stilgar's steady wisdom "
                            "for the coming council of sietches."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Traditionalists mutter behind veiled mouths that custom demands blood proof; "
                            "to silence their doubts without slaying Stilgar, you look toward an older, far "
                            "deadlier ordeal inside Sietch Tabr."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Stilgar clasps your shoulder with fierce loyalty—yet even as you elevate him as "
                            "equal, his eyes drop respectfully before yours, proving that sparing a friend "
                            "cannot undo the crown gathering over your brow."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Burn captured spice blows selectively to strangle Rabban's CHOAM deliveries and force imperial panic.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Melange reserves across the Imperium plummet within weeks; frantic Guild couriers "
                            "report that Shaddam IV is mobilizing the Great Houses in orbit—exactly the crisis "
                            "you need to force a final reckoning."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Older desert riders flinch at scorching the Maker's gift as a weapon of commerce, "
                            "forcing heated debate around the fire-pits before the assembled naibs will commit "
                            "their southern legions."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Watching saffron smoke smudge the clean sky confirms an ugly imperial truth: "
                            "to defeat Baron Harkonnen's economics, you are already learning to treat a sacred "
                            "world as a throat to squeeze."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_chani_son_leto",
        "title": "The Child of the Southern Palmaries",
        "graph_x": 1060,
        "graph_y": -160,
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_chani",
        "ally_npc": "char_alia",
        "prose": (
            "Far south of the impassable storm belt, green date fronds rustle above hidden moisture seals "
            "no Guild satellite is paid to photograph. In the cool shade of the women's chambers, Chani "
            "cradles your infant son Leto while four-year-old Alia watches from a stone bench, speaking "
            "with the eerie, razor-sharp cadence of a thousand vanished Reverend Mothers. Outside, desert "
            "hawks circle above quiet cisterns. For one brief twilight, war seems a continent away—yet "
            "your prescient sense tingles with a sudden jagged static drifting down from the northern storms."
        ),
        "options": [
            {
                "text": "Hold Chani and your infant son close without probing the futures for how soon sorrow comes.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "You lower the shields of foresight and savor the warmth of your son's small fingers "
                            "curled around your thumb; Chani laughs softly against your chest before duty calls "
                            "you north to the war council."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Because you refused to scan the storm-line, no warning reaches the nursery ridge "
                            "when grey Imperial troop-ships drop out of the dust clouds with Sardaukar blades "
                            "drawn."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even in deliberate blindness, four-year-old Alia murmurs a chilly riddle about "
                            "blood on palm leaves—reminding you that turning away from the oracle cannot halt "
                            "the Emperor's hunters."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Sit beside pre-born Alia as an equal confidant so loneliness does not hand her to the chorus.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Alia's haunted eyes soften into rare, fierce gratitude as you listen without flinching; "
                            "she warns you in a steady whisper that only the unconverted Water of Life can pierce "
                            "the coming imperial fog."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "ascendant",
                        "extra_effects": [("char_alia", "Ancestral_Self", 0.12)],
                    },
                    {
                        "text": (
                            "Other Fremen mothers back away from the archway, crossing their wrists against "
                            "the uncanny child-witch, while news of enemy scout-wings forces the elders to "
                            "summon an emergency war council."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Beneath Alia's precocious wit you catch a fleeting, booming cadence that sounds "
                            "disturbingly like old Baron Harkonnen—an ancestral splinter already probing the "
                            "edges of her young ego."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "subversive",
                        "extra_effects": [("char_alia", "Ancestral_Self", -0.08)],
                    },
                ],
            },
            {
                "text": "Sweep the storm horizon with heightened spice-sight to map any hidden Sardaukar drop paths.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Your foresight snags on a dark knot in the upper troposphere—a blind gap that "
                            "only full Kwisatz Haderach awakening can clear, sending you straight toward the "
                            "sealed vial of drowned-worm bile."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The prescient glare splits apart before you can pin down the exact ridge; even as "
                            "you shout orders to scatter the sentries, Imperial drop-ships scream down through "
                            "the southern haze."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Chani watches your eyes glaze with distant blue fire and pulls baby Leto tighter "
                            "to her shoulder, whispering that the prophet is already stealing away the husband "
                            "she loves."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Swear to Chani by desert water-bond that no imperial princess will ever displace her at your hearth.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Chani seals your promise with a fierce kiss and presses her desert amulet into "
                            "your palm; strengthened by her trust, you ride back toward Sietch Tabr's war "
                            "council with undivided heart."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Before your vow finishes echoing across the palmary, alarm drums pound from the "
                            "outer escarpment—enemy raiders have breached the storm screen and are descending "
                            "toward the family cavern."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "You mean every syllable, yet a cold Bene Gesserit certainty whispers behind your "
                            "temples that thrones are bought with dynastic paper, and love is rarely granted "
                            "a clean title."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_water_of_life_paul",
        "title": "The Place We Cannot Look",
        "graph_x": 1160,
        "graph_y": -320,
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_jessica",
        "ally_npc": "char_chani",
        "prose": (
            "\"To know a thing well, know its limits. Only when pushed beyond its tolerances will true "
            "nature be seen.\" — Collected Sayings of Muad'Dib.\n\n"
            "You have done what every Reverend Mother swore would kill any man: swallowed a single drop "
            "of unconverted Water of Life. For three weeks your body lies rigid in Sietch Tabr's inner "
            "vault while Jessica despairs and Chani refuses to let the tribe reclaim your water. Inside "
            "the abyss, male and female ancestral tides roar together into a blinding nexus—a cold, "
            "voracious radiance where you see the Emperor's orbital armada, the Guild's trembling terror, "
            "and a terrifying road stretching millennia beyond Arrakis."
        ),
        "options": [
            {
                "text": "Seize full command of the Kwisatz Haderach nexus and map every orbital move above Arrakis.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your eyes snap open blazing like sapphire stars; you rise instantly, naming every "
                            "House banner circling Dune and ordering the Family Atomics moved into position "
                            "beneath the northern Shield Wall."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "ascendant",
                        "extra_effects": [("char_atreides", "Golden_Path", 0.10)],
                    },
                    {
                        "text": (
                            "Total clarity floods your nerves at a steep mortal cost—even Chani's tear-streaked "
                            "face looks briefly like a painted figure inside an already-finished chronicle as "
                            "you march straight toward Shaddam's landing plain."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Seeing simultaneously forward and backward reveals the dark irony at the heart "
                            "of the Sisterhood's dream: the Kwisatz Haderach is not a liberator of time, "
                            "but its most lucid prisoner."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Reach first toward Chani's trembling touch, anchoring the ancestral storm in one living voice.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Her drop of fresh spice water touches your cracked lips and draws your soul back "
                            "from the void; holding her tightly, you wake whole enough to face the Emperor's "
                            "silver pavilion as a man rather than a ghost."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Clinging to mortal tenderness blurs the sharpest edges of the oracle; when you "
                            "step outside, Jessica warns that Shaddam's lighters are already touching down, "
                            "leaving only the Shield Wall gamble."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Chani weeps with relief, yet beneath your quiet embrace you feel ten thousand "
                            "ancestors murmuring impatiently inside your blood—testing whether love can hold "
                            "back an awakening dynasty."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Follow the drowned Maker's chemistry to its core and master the chain reaction that can unmake melange.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "secret": True,
                "reactions": [
                    {
                        "text": (
                            "Inside the molecular trance you grasp the ultimate lever of civilization: pour "
                            "Water of Death into one pre-spice mass and every sandworm on Dune dies forever—"
                            "giving you absolute checkmate over the Emperor and Guild."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "ascendant",
                        "extra_effects": [("char_guild_tleilax", "pEcology_Spice", -0.15)],
                    },
                    {
                        "text": (
                            "Jessica recoils in horror as you speak the ecological kill-switch aloud, warning "
                            "that threatening the Makers breaks Stilgar's deepest taboo even as the storm "
                            "gathers over the Shield Wall."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Waking with the planet's extinction coiled inside a single formula tastes like "
                            "ashes on your tongue: he who can destroy a thing controls it, yet becomes bound "
                            "forever to the threat."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Cast off Jessica's terror and claim the male genetic corridor the Bene Gesserit dared not enter.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "You rise from the bier with quiet, sovereign authority, telling your awed mother "
                            "that the Sisterhood's breeding ledger ended the instant you drew breath; the "
                            "sietches assemble behind you for the Shield Wall assault."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The fierce male tide of ancestral warlords surges through your veins like liquid "
                            "bronze; Jessica steps back trembling, fearing she has survived the Baron's ambush "
                            "only to crown a harsher conqueror."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "In the quiet after waking you recognize the blind shadow waiting inside the "
                            "Emperor's tent—a failed genetic cousin standing beside Shaddam's throne whose "
                            "blade remains hidden even from the Kwisatz Haderach."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_desert_council_war",
        "title": "The Gathering of the Sietches",
        "graph_x": 1160,
        "graph_y": -160,
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_jessica",
        "prose": (
            "A hundred desert naibs pack the vaulted amphitheater of Sietch Tabr, the sharp scent of "
            "spice-coffee and oiled crysknives hanging thick beneath the rock ceiling. Scouts from the "
            "northern rim drop panting to the floor with stupendous news: Emperor Shaddam IV himself has "
            "arrived in high orbit with five legions of Sardaukar and the banners of the Great Houses to "
            "crush the spice rebellion personally. Silence falls across ten thousand armed warriors as "
            "Stilgar lays his water-ringed blade at your boots, waiting to hear whether Muad'Dib fights "
            "for a free desert or an empire."
        ),
        "options": [
            {
                "text": "Lift Stilgar as an equal war-chief and pledge this campaign strictly to freeing Arrakis.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Stilgar rises with gleaming eyes and clasps your wrist before the cheering hall; "
                            "united as free tribes rather than blind zealots, the naibs commit their Makers "
                            "to storming the Shield Wall gap."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Several southern firebrands cry out that Shaddam's orbiting fleets will never "
                            "leave Dune free unless Muad'Dib marches straight into the Emperor's own pavilion "
                            "and breaks the Golden Lion Throne."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even as you speak of humble liberation, the chorus shouting 'Lisan al-Gaib!' drowns "
                            "out your cautious phrases—showing how swiftly a war of self-defense hardens into "
                            "holy conquest."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Unfurl the green-and-black Atreides banner and summon every sietch to shatter Shaddam's throne.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Ten thousand blades rattle against stillsuit armor in a deafening roar; the tribes "
                            "pour out into the gathering Coriolis gale, sworn to carry the hawk of Atreides "
                            "straight across the Imperial landing plain."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Jessica pulls your elbow aside as the hall erupts, warning fiercely that you have "
                            "lit a furnace hotter than any Family Atomic—and that the Emperor's silver hull "
                            "waits at the center of the blaze."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Watching seasoned naibs weep with religious ecstasy beneath your father's torn flag "
                            "sends an icy shiver down your spine: Duke Leto fought for honor, yet his banner "
                            "now leads an unstoppable crusade."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Time the entire offensive to the monstrous Coriolis storm that will blind the Imperial fleet.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Your precise weather calculations stun the veteran storm-watchers; knowing the "
                            "electric dust-wall will strip Shaddam's defensive shields to nothing, the sappers "
                            "move out with the hidden Family Atomics."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "A fierce wind-shift arrives two hours early, scattering half the northern worm-teams "
                            "and forcing your elite Fedaykin vanguard to push directly toward the Emperor's "
                            "silver pavilion through blinding grit."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Weaponizing Arrakis's own great storms confirms how thoroughly you have merged "
                            "Mentat geometry with desert fury—leaving Shaddam's admirals helpless against a "
                            "planet turned into an artillery battery."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Let Reverend Mother Jessica's commanding presence bind hesitant southern tribes under sacred oath.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Jessica steps onto the basalt dais and speaks three resonant phrases in Voice; "
                            "every rival water-claim dissolves into breathless unity as the combined tribes "
                            "march straight for the Emperor's camp."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Stilgar obeys without question, yet his shadowed eyes reveal a quiet grief that "
                            "Sisterhood command now decides what free Fremen councils once settled by honest "
                            "voice before battle."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even while Jessica wins you the room, you feel the iron irony of her triumph: "
                            "she broke the Bene Gesserit plan out of love, only to forge a messianic priesthood "
                            "far wilder than anything on Wallach IX."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
]
