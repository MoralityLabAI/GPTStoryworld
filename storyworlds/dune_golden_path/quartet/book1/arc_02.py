#!/usr/bin/env python3
"""Dune · Book I of The Golden Path (10,191–10,193 AG) — Arc 02.

Arrakeen landing, Shadout Mapes and the crysknife, the hunter-seeker, the
water-sellers' banquet, Liet-Kynes at the spice harvester, Yueh's betrayal,
and the night the shields fell.
"""

from __future__ import annotations

ARC_SPECS: list[dict] = [
    # -----------------------------------------------------------------------
    # b1_a02_e01 -> ['b1_a02_e09', 'b1_a02_e10', 'b1_a02_e11']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e01",
        "title": "The Ramp into White Fire",
        "prose": (
            '"To know Arrakis is to learn that welcome and ambush share the same dry wind." '
            "—From the Manual of Muad'Dib by the Princess Irulan. "
            "Heat strikes like an open furnace door as the Atreides lighter vents onto Arrakeen's "
            "blasted apron. Above the green-and-black hawk banner, a silver sky bleeds all moisture "
            "from your lips. Beyond the trooper cordon, hooded locals whisper 'Lisan al-Gaib' "
            "through blue-on-blue eyes while Harkonnen ground crews linger suspiciously near the baggage pallets."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Halt beside the barrier and meet the whispering crowd's spice-stained gaze without imperial armor.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "An old desert woman presses two fingers to her lips in silent awe, and Jessica notes how swiftly the Missionaria seed takes root when pride steps aside.",
                        "next": "b1_a02_e09",
                    },
                    {
                        "text": "A burly Arrakeen factor spits dryly into the dust, reminding your escort that city water-sellers respect coin and shield strength far more than whispered sietch folklore.",
                        "next": "b1_a02_e10",
                    },
                    {
                        "text": "As the crowd parts, you catch Duncan watching a hooded chanter whose calluses belong to neither desert stone nor spice dredge—a Harkonnen agitator seeding premature worship.",
                        "next": "b1_a02_e11",
                    },
                ],
            },
            {
                "text": "Order your house troopers to double the perimeter and audit every Harkonnen cargo manifest immediately.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sergeant's batons snap into crisp formation around the baggage skids, flushing two unauthorized grease-stained loaders before they can slip a listening bead inside the ducal trunks.",
                        "next": "b1_a02_e10",
                    },
                    {
                        "text": "The desert crowd recoils from naked Atreides steel, their hushed reverence curdling into hard suspicion that these newcomers differ from the Baron only in the cut of their tunics.",
                        "next": "b1_a02_e11",
                    },
                    {
                        "text": "Your inspection confiscates a decoy cipher while an innocent-looking water cask rolls past unchecked, carrying a hairline weld Jessica's sharp eyes catch only when the ramp retracts.",
                        "next": "b1_a02_e09",
                    },
                ],
            },
            {
                "text": "Walk closely at Jessica's shoulder and ask why the Bene Gesserit planted legends in this furnace.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica answers in a whisper pitched beneath the rotor wash, admitting the Missionaria Protectiva lays escape ladders for endangered sisters—and warning you never to mistake myth for shelter.",
                        "next": "b1_a02_e11",
                    },
                    {
                        "text": "Her spine stiffens beneath the travel cloak as she rebukes your bluntness within earshot of Imperial observers, insisting survival on Dune demands discipline before moral interrogation.",
                        "next": "b1_a02_e09",
                    },
                    {
                        "text": "Even as she defends the Sisterhood's foresight, her trembling fingers betray a sharper fear: the desert voices sound too hungry, as though the legend already slipped Bene Gesserit control.",
                        "next": "b1_a02_e10",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Breathe the raw cinnamon gust and trace which faces along the tarmac recur in blood.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A dizzying shimmer freezes the tarmac: you mark the exact baggage handler whose hands smell of poison grease and the quiet desert courier waiting beyond the shade wall.",
                        "next": "b1_a02_e09",
                    },
                    {
                        "text": "The desert spice hits like scorching glass behind your optic nerves, staggering your stride until Duncan's gloved hand steadies your elbow under the watchful stare of Guild clerks.",
                        "next": "b1_a02_e10",
                    },
                    {
                        "text": "Your flash of foresight reveals not Harkonnen blades but green banners burning across alien skies, forcing you to realize the crowd's adoration may prove deadlier than the Baron's assassins.",
                        "next": "b1_a02_e11",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e02 -> ['b1_a02_e10', 'b1_a02_e11', 'b1_a02_e12']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e02",
        "title": "The Twenty Palms of Arrakeen",
        "prose": (
            "Twenty ancient date palms ring the Residency forecourt, their fronds rattling like dry bone "
            "above damp drip-basins guarded by liveried watermen. Outside the iron gates, gaunt beggars "
            "wait with cracked cups for a single wrung hand-towel. Each palm drinks the daily share "
            "of five desert families, a brazen imperial brag carved in chlorophyll. Your father refuses "
            "to fell them before the city elders, yet Jessica measures the quiet hatred collecting beneath their shade."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Propose capping the decorative fountains and piping half the courtyard allotment directly to public cisterns.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Word spreads through the outer quarters before sunset, softening Fremen watchers along the ridge who expected another fat water-baron hoarding moisture behind palace iron.",
                        "next": "b1_a02_e12",
                    },
                    {
                        "text": "Arrakeen's water-shippers mutter over their ledgers that the new Duke cheapens the currency of power, warning that charity breeds riots faster than drought ever could.",
                        "next": "b1_a02_e10",
                    },
                    {
                        "text": "When your engineers open the courtyard valves, they discover Harkonnen plumbers siphoned the main cistern months ago—leaving you with half the water reserves your manifest promised.",
                        "next": "b1_a02_e11",
                    },
                ],
            },
            {
                "text": "Preserve the twenty palms untouched as visible proof that House Atreides commands Arrakeen's wealth.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The visiting CHOAM factors relax at the sight of wet roots, reading the surviving palms as assurance that House Atreides intends to honor imperial commerce without rash upheaval.",
                        "next": "b1_a02_e10",
                    },
                    {
                        "text": "A veiled desert gardener lingers by the shaded trunks and murmurs that every leaf costs a child's breath, turning the courtyard's cool shadow cold as a grave.",
                        "next": "b1_a02_e12",
                    },
                    {
                        "text": "Jessica quietly points out a silver sheen beneath the wet gravel: the Harkonnens salted the drip channels with slow metal toxins meant to wither the trees and shame your rule.",
                        "next": "b1_a02_e11",
                    },
                ],
            },
            {
                "text": "Question the silent head gardener about the root drains and the beggars gathered outside the gate.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The old man drops his servile crouch just long enough to sketch how subterranean windtraps feed the Residency, earning you a cautious nod from the shadow of the palms.",
                        "next": "b1_a02_e11",
                    },
                    {
                        "text": "He replies only in practiced palace platitudes, eyes lowered to his copper watering-can while he gauges whether an Atreides heir asks from pity or clever espionage.",
                        "next": "b1_a02_e12",
                    },
                    {
                        "text": "Beneath his polite bowing, you notice Fremen stillsuit scars along his cheekbones; the Residency's lowest servant is already counting your water wealth for a hidden sietch council.",
                        "next": "b1_a02_e10",
                    },
                ],
            },
            {
                "text": "[MENTAT] Compute the palm transpiration rate against Residency cistern logs to expose hidden water diversion.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your swift arithmetic isolates a thirty-liter nightly discrepancy beneath the south basin, uncovering a secret Harkonnen smugglers' tap and a dead-drop alcove bricked beside the pump.",
                        "next": "b1_a02_e12",
                    },
                    {
                        "text": "The watermaster bristles at a fifteen-year-old questioning his sealed brass gauges, stalling your audit until your father's steward enforces access under chilly Landsraad protocol.",
                        "next": "b1_a02_e10",
                    },
                    {
                        "text": "The missing liters do not flow to Harkonnen spies at all—your numbers trace them outward into a desert catchment pipe feeding an unknown Fremen sanctuary beneath the Shield Wall.",
                        "next": "b1_a02_e11",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e03 -> ['b1_a02_e11', 'b1_a02_e12', 'b1_a02_e13']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e03",
        "title": "Shadout Mapes and the Maker's Tooth",
        "prose": (
            "Packing crates crowd the Great Hall beneath the mounted black bull's head of the Old Duke "
            "when Shadout Mapes enters with folded desert cloth. Her weathered face holds wind-carved "
            "stillness, eyes dark blue to the sclera. She unwraps a milky, translucent blade that drinks "
            "the room's dim amber light and tests Jessica with an ancient riddle: 'Do you know this thing?' "
            "One false syllable here will seal a crysknife in blood before your household even unpacks."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Stand silent beside the packing crates and let Jessica answer the desert riddle on Bene Gesserit instinct.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica catches the shift in Mapes's knuckles at the word 'Maker,' completing the ritual phrasing so smoothly that the housekeeper keens in awestruck relief and kneels.",
                        "next": "b1_a02_e11",
                    },
                    {
                        "text": "Mapes's grip tightens over the unfixed tooth until Jessica deliberately bares her wrist for the customary blood-price, leaving a stinging line of crimson across silk and stone.",
                        "next": "b1_a02_e12",
                    },
                    {
                        "text": "Even as Mapes swears her oath to the Revered One, her sideways glance lingers on your brow—convinced the prophecy names not the mother's wisdom, but the son's coming storm.",
                        "next": "b1_a02_e13",
                    },
                ],
            },
            {
                "text": "Step between Mapes and your mother, naming the blade a sandworm tooth forged by desert craft.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your calm naming of Shai-Hulud's tooth strips away theater; Mapes lowers her wrist in grave respect and vows that no Harkonnen poison will cross the kitchen threshold unseen.",
                        "next": "b1_a02_e12",
                    },
                    {
                        "text": "Mapes hisses that an off-world boy should not speak lightly of an unsheathed crysknife, forcing Jessica to intervene before desert law demands a deeper cut to restore honor.",
                        "next": "b1_a02_e13",
                    },
                    {
                        "text": "When Mapes yields the silk sheath, she presses a second warning into your palm: the traitor inside this house wears no Harkonnen badge and walks freely near your father's cup.",
                        "next": "b1_a02_e11",
                    },
                ],
            },
            {
                "text": "Signal the doorway guards to hold their blades back while probing who sent Mapes into the Residency.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your restraint keeps armed troopers from spilling Fremen blood on day one, and Mapes repays the courtesy by naming the treacherous corridors where Harkonnen servants left false keys.",
                        "next": "b1_a02_e13",
                    },
                    {
                        "text": "Mapes laughs dryly at palace interrogation, declaring that the desert sends whom it pleases and that your father's shields will not stop the knife already sleeping in his house.",
                        "next": "b1_a02_e11",
                    },
                    {
                        "text": "Though Mapes passes your scrutiny, her hesitation at mentioning Liet-Kynes reveals a vast underground network already watching every step House Atreides takes inside Arrakeen.",
                        "next": "b1_a02_e12",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop your register half an octave and command Mapes to lay the bare crysknife flat on the crate.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Mapes's sinewy forearm obeys before thought can rebel, setting the shimmering blade down gently while tears of terrifying religious certainty spill down her wind-leathered cheeks.",
                        "next": "b1_a02_e12",
                    },
                    {
                        "text": "Your vocal hook snaps a fraction too sharp; Mapes shudders free with a fierce whisper that the true Voice does not merely compel flesh—it commands the desert's respect.",
                        "next": "b1_a02_e11",
                    },
                    {
                        "text": "Jessica's face goes pale beside the bull's horns, realizing your Voice already bends Fremen hearts without Sisterhood permission—and that Mapes now sees a messiah where you sought an ally.",
                        "next": "b1_a02_e13",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e04 -> ['b1_a02_e12', 'b1_a02_e13', 'b1_a02_e14']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e04",
        "title": "The Wall of the Conservatory",
        "prose": (
            '"A woman who leaves a secret among wet leaves trusts only another trained eye to read the rot." '
            "—From Collected Sayings of Muad'Dib by the Princess Irulan. "
            "Inside the Residency's sealed conservatory, humid air smells of Caladan moss and sharp jasmine "
            "stolen from a dying planet. Behind a broad fern leaf, Lady Margot Fenring's neat Bene Gesserit "
            "pin-code waits on a strip of thin-leaf film: the Harkonnen trap is already sprung, and "
            "betrayal stands closer than your father's own shadow."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Decode Margot Fenring's cipher with Jessica and weigh which senior retainer holds the deepest leverage.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Together you strip away Count Fenring's courtly gloss and isolate the warning's core: someone trusted with medical or shield keys has been compromised through an emotional hostage.",
                        "next": "b1_a02_e12",
                    },
                    {
                        "text": "Jessica rejects any doubt cast upon Thufir Hawat or Dr. Yueh's Imperial Conditioning, insisting the Sisterhood's warning points toward an imported servant or smuggler liaison.",
                        "next": "b1_a02_e13",
                    },
                    {
                        "text": "Reading the second cipher layer alone, you realize Margot Fenring warns for the breeding line, not for Duke Leto—the Sisterhood already counts your father among the dead.",
                        "next": "b1_a02_e14",
                    },
                ],
            },
            {
                "text": "Burn the film over a conservatory brazier before Hawat's men mistake Bene Gesserit ciphers for treason.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The leaf curls into scentless ash before the corridor latch clicks, protecting Jessica from Hawat's mounting paranoia while preserving every syllable inside your trained memory.",
                        "next": "b1_a02_e13",
                    },
                    {
                        "text": "Destroying the physical warning deprives Duke Leto of hard proof against Harkonnen infiltration, forcing your household to fight blind against ghosts behind every plaster wall.",
                        "next": "b1_a02_e14",
                    },
                    {
                        "text": "As smoke thins against the misted glass, you glimpse a tiny mechanical eye withdrawing along the roof drain—someone already knew Lady Fenring left a message among the ferns.",
                        "next": "b1_a02_e12",
                    },
                ],
            },
            {
                "text": "Share the intact warning directly with Duke Leto's inner council despite Bene Gesserit secrecy vows.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your candor steadies the Duke's brow; he immediately orders rotating watch codes on the shield house and doubles Duncan's desert patrols beyond the Shield Wall.",
                        "next": "b1_a02_e14",
                    },
                    {
                        "text": "Hawat's bloodshot Mentat eyes narrow at the Bene Gesserit hand script, twisting an honest warning into fresh fuel for his tragic suspicion that Jessica herself leaks palace secrets.",
                        "next": "b1_a02_e12",
                    },
                    {
                        "text": "Only later do you notice who stayed quiet during the briefing: Dr. Yueh nodded calmly beside the map table, measuring exactly how little you truly knew about the blade at his back.",
                        "next": "b1_a02_e13",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-index Margot's phrasing with Imperial Court absences to map the Baron's hidden timetable.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You link Count Fenring's sudden departure, missing Guild spice-freight schedules, and three silenced weather satellites—deducing an imperial-backed strike will hit before your first spice quota clears.",
                        "next": "b1_a02_e13",
                    },
                    {
                        "text": "The variables stack faster than human nerves can anchor; your Mentat focus strains against one impossible blank space where an unbreakable Suk oath should never be able to bend.",
                        "next": "b1_a02_e14",
                    },
                    {
                        "text": "Your deduction exposes the cruelest geometry of all: Emperor Shaddam IV did not merely permit the Harkonnen trap—he lent it the weight of the Golden Lion Throne itself.",
                        "next": "b1_a02_e12",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e05 -> ['b1_a02_e13', 'b1_a02_e14', 'b1_a02_e15']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e05",
        "title": "The Needle in the Headboard",
        "prose": (
            "Morning light slices through high slatted shutters across your quiet bedchamber. A whisper "
            "of displaced air lifts the hairs along your neck: from a dark knot in the carved headboard "
            "glides a five-centimeter suspensor needle, sleek as a silver wasp and humming on a faint "
            "control beam. Its poisoned nose sweeps the shadow beside your bed. One jerky breath draws "
            "its motion-blind optic directly toward your carotid artery."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Weirding",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Freeze every muscle into wooden stillness and let the blind suspensor cone drift past your throat.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You slow your pulse until even your eyelashes stay dead still; the hunter-seeker hovers an inch from your cheek, fails to read life, and swings lazily toward the bright doorway.",
                        "next": "b1_a02_e13",
                    },
                    {
                        "text": "A bead of sweat breaks down your temple and catches the light; the needle whips back with a shrill whine, forcing you to dive sideways across the stone hearth.",
                        "next": "b1_a02_e14",
                    },
                    {
                        "text": "Just as the needle drifts clear, Shadout Mapes throws the chamber door wide with a fresh tunic—turning your survival into a split-second contest for her throat instead of yours.",
                        "next": "b1_a02_e15",
                    },
                ],
            },
            {
                "text": "Hurl a heavy bronze filmbook across the opposite shutter to bait the operator's narrow sightline.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The bronze binding clangs loud against the wall; the operator yanks the seeker toward the phantom target, giving you the clear angle to smash its control cone into dead metal.",
                        "next": "b1_a02_e14",
                    },
                    {
                        "text": "The assassin ignores the obvious decoy and cuts diagonally toward your throwing shoulder, grazing your sleeve with a cold hiss of poison before skidding into the bedpost.",
                        "next": "b1_a02_e15",
                    },
                    {
                        "text": "Crushing the downed needle beneath a silver tray, you notice its relay crystal is calibrated to a local masonry resonance—meaning the killer sits alive behind this very wall.",
                        "next": "b1_a02_e13",
                    },
                ],
            },
            {
                "text": "Track the faint suspensor hum back toward the plaster seam before making any defensive strike.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your eyes lock on the hairline crack beneath the carved fish-frieze; you shatter the seeker against the jamb and immediately mark the exact hollow where the Harkonnen pilot breathes.",
                        "next": "b1_a02_e15",
                    },
                    {
                        "text": "That heartbeat of calculation nearly costs your eye—the needle shears a tuft of hair above your brow before your boot slams it flat against the tiled floor.",
                        "next": "b1_a02_e13",
                    },
                    {
                        "text": "When guards rush in, you realize the assassination attempt served a double purpose: even in failure, it plunges Thufir Hawat into lethal self-reproach and divides your father's guard.",
                        "next": "b1_a02_e14",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Explode out of total stillness in a single prana-bindu snap and catch the needle behind its nose.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Faster than the hidden operator can twitch his console, your fingers pinch the slick body behind its venomous tip and drive its nose hard into the iron doorplate until it sparks dead.",
                        "next": "b1_a02_e14",
                    },
                    {
                        "text": "The suspensor field bucks violently inside your fist, scoring your palm raw before you slam the whining device into the stone sill and sever its humming drive.",
                        "next": "b1_a02_e13",
                    },
                    {
                        "text": "Holding the snapped metallic husk while Mapes gasps from the threshold, you feel a cold Bene Gesserit calm override boyhood terror—and wonder how much human warmth just died with it.",
                        "next": "b1_a02_e15",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e06 -> ['b1_a02_e14', 'b1_a02_e15', 'b1_a02_e16']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e06",
        "title": "A Man Sealed in Mortar",
        "prose": (
            "Sledgehammers crack open the Residency's inner wall, spilling white gypsum dust over "
            "a gaunt Harkonnen agent sealed alive behind fresh mortar with water tubes and a console "
            "cradle. He trembles under Atreides shock-lances, his eyes wide with chemical conditioning "
            "and dread. Beside the rubble, old Thufir Hawat's leathery face turns gray with shame: "
            "a killer slept inside the walls his Mentat sweep had certified clean."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Demand the captive be interrogated alive without torture so his unguarded speech reveals his handlers.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stripped of Harkonnen brutality, the stunned mason weeps and admits Piter de Vries's overseers walled him in five weeks early—proving the trap predates even the Imperial edict.",
                        "next": "b1_a02_e15",
                    },
                    {
                        "text": "Before your gentleness can draw out a single name, a buried cyanide capsule cracks behind his molars, leaving only bitter almond smoke and Hawat's grim silence.",
                        "next": "b1_a02_e16",
                    },
                    {
                        "text": "His dying whisper does not curse House Atreides; he begs forgiveness from a tall woman in Arrakeen's market, revealing the Baron holds entire civilian neighborhoods hostage by blood.",
                        "next": "b1_a02_e14",
                    },
                ],
            },
            {
                "text": "Defend Thufir Hawat publicly before the captains so his shaken Mentat authority does not fracture.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hawat's shoulders straighten as he bows over his clenched fists, channeling wounded pride into a sweeping acoustic scan that uncovers three more sealed listening alcoves before dusk.",
                        "next": "b1_a02_e14",
                    },
                    {
                        "text": "The old Master of Assassins hears pity where you offered loyalty; his sapho-stained lips tighten as he resolves to prove himself by hunting a grander traitor inside the Duke's bedchamber.",
                        "next": "b1_a02_e15",
                    },
                    {
                        "text": "Your grace buys unity among the house guards, yet Duncan murmurs afterward that an exhausted Mentat chasing phantom witches is more dangerous than a blind wall.",
                        "next": "b1_a02_e16",
                    },
                ],
            },
            {
                "text": "Inspect the assassin's ration tubes and mortar seams yourself to judge who else knew the crawlspace.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fresh calcium smudges along the outer cornice prove someone inside the Residency passed the pilot a final power cell last night—narrowing the mole to household clearance.",
                        "next": "b1_a02_e16",
                    },
                    {
                        "text": "Guards crowd the dusty breach and trample the mortar apron before you can collect clean samples, leaving only vague impressions and rising anger among Duke Leto's officers.",
                        "next": "b1_a02_e14",
                    },
                    {
                        "text": "Among the pilot's discarded wrappers sits a Suk-grade sedative vial, yet you dismiss it as stolen medical stock—missing the most terrifying clue in Arrakeen.",
                        "next": "b1_a02_e15",
                    },
                ],
            },
            {
                "text": "[MENTAT] Reconstruct the Baron's budget for a single suicidal seeker and deduce what larger blow it masks.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your cold probability tree snaps into focus: this cheap assassination was never meant to end House Atreides—it is bait designed to blind Hawat while the true stroke targets the shields.",
                        "next": "b1_a02_e16",
                    },
                    {
                        "text": "Even with flawless logic, every branch of your Mentat forecast ends in a stark shadow: the Baron's expenditure exceeds Harkonnen treasury limits unless an invisible partner pays the freight.",
                        "next": "b1_a02_e15",
                    },
                    {
                        "text": "Presenting the calculus wins Duncan's dark admiration, yet chills your own marrow—because the same math shows your house cannot win a conventional war inside Arrakeen's walls.",
                        "next": "b1_a02_e14",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e07 -> ['b1_a02_e15', 'b1_a02_e16', 'b1_a02_e09']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e07",
        "title": "The Orange Catholic Bible",
        "prose": (
            "In the cool shade of the training room, Dr. Wellington Yueh opens his palm to reveal a "
            "space-traveler's miniature Orange Catholic Bible bound in worn black hide. Beneath the "
            "diamond tattoo of Imperial Suk Conditioning on his forehead, deep purple rings bruise his "
            "lower lids. He speaks softly of his vanished Bene Gesserit wife, Wanna, and whispers that "
            "he hates the Harkonnens with an ache no oath can cool—yet his left thumb rubs his wedding ring raw."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Accept the tiny Bible with sincere gratitude and ask Yueh to read the verse Wanna loved most.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Yueh's voice cracks on the cadence of 'Thou shalt not disfigure the soul,' and your gentleness pierces him so deeply that he quietly vows to safeguard you even in ruin.",
                        "next": "b1_a02_e09",
                    },
                    {
                        "text": "He snaps the silver clasp shut too abruptly, excusing himself to inspect the Duke's med-kit while leaving an unmistakable chill of unspoken guilt behind in the sunlit room.",
                        "next": "b1_a02_e15",
                    },
                    {
                        "text": "Later, thumbing the micro-printed pages, you find a margin pencil line beneath a passage on betrayal and mercy—a confession written by a prisoner who dares not speak aloud.",
                        "next": "b1_a02_e16",
                    },
                ],
            },
            {
                "text": "Probe Yueh's nervous twitch with Bene Gesserit observation and ask whether the Baron still holds Wanna.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For half a breath his breathing locks in pure agony before Suk discipline reasserts its mask, planting a quiet certainty in your gut that grief can crack even imperial steel.",
                        "next": "b1_a02_e15",
                    },
                    {
                        "text": "Yueh retreats behind stiff physician's dignity, reminding you that a Suk doctor cannot take human life and gently chiding you for turning Jessica's suspicion against old friends.",
                        "next": "b1_a02_e16",
                    },
                    {
                        "text": "Your sharp question terrifies him into hastening his private countermeasures—not to halt his bargain with the Baron, but to ensure a desert fremkit waits hidden for you and Jessica.",
                        "next": "b1_a02_e09",
                    },
                ],
            },
            {
                "text": "Pocket the Bible and urge Jessica to verify the Suk School's unbreakable reputation through Sisterhood archives.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica listens without dismissing your unease, noting that Wanna was herself a Bene Gesserit—meaning whoever broke Yueh's wife knew how to twist love into a master lever.",
                        "next": "b1_a02_e16",
                    },
                    {
                        "text": "Even Jessica smiles gently at the impossibility of a broken Suk diamond, assuring you that millennia of Imperial law rest on the absolute purity of that black forehead mark.",
                        "next": "b1_a02_e09",
                    },
                    {
                        "text": "Her confident dismissal echoes through your mind hours later when you recall Piter de Vries's reputation—a twisted Mentat prides himself most on shattering whatever the Imperium calls unbreakable.",
                        "next": "b1_a02_e15",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e08 -> ['b1_a02_e16', 'b1_a02_e09', 'b1_a02_e10']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e08",
        "title": "Duncan's Oath at the Sietch Gate",
        "prose": (
            "Dust cakes Duncan Idaho's black curls as he returns from his diplomatic embassy to "
            "Naib Stilgar's Fremen. He smells of ozone, dry creosote, and raw melange, his green "
            "eyes bright with fierce respect. Spreading a battered desert map across the armory bench, "
            "he warns you that Arrakeen's garrison towns are rotten cages—only the deep desert holds "
            "warriors strong enough to break Harkonnen and Imperial steel alike."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Ask Duncan to teach you Fremen fighting stances and desert water discipline alongside Atreides blade work.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan grins like a wolf and slips a wooden practice crysknife into your palm, showing how shieldless desert fighters strike fast without telegraphing blade speed.",
                        "next": "b1_a02_e09",
                    },
                    {
                        "text": "Gurney Halleck's shield-training reflexes clash sharply with Duncan's raw desert lunges, leaving your ribs bruised while Duncan laughs that Arrakis punishes polite palace fencing.",
                        "next": "b1_a02_e10",
                    },
                    {
                        "text": "Between bouts, Duncan confides that Stilgar already tracks Atreides bloodlines with fierce interest—meaning an alliance with the sietches may bind your future to a war you never chose.",
                        "next": "b1_a02_e16",
                    },
                ],
            },
            {
                "text": "Urge Duncan to reinforce Arrakeen's city garrison before chasing phantom legions across open sand.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Though reluctant to leave the open erg, Duncan salutes and drills the shield-wall patrol squads until their reaction times shave down to a knife's edge.",
                        "next": "b1_a02_e10",
                    },
                    {
                        "text": "His jaw sets stubbornly as he argues that the Fremen outnumber Imperial censuses tenfold—and that neglecting them wastes the one weapon the Baron never counted.",
                        "next": "b1_a02_e16",
                    },
                    {
                        "text": "By pulling Duncan off the desert track, you keep your finest swordmaster close to the Residency—yet leave Stilgar wondering whether House Atreides prefers Guild gold to blood oaths.",
                        "next": "b1_a02_e09",
                    },
                ],
            },
            {
                "text": "Press Duncan on whether Stilgar's warriors truly rival the Emperor's feared Sardaukar legions.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan drops his voice to iron gravity: he watched Fremen women and youths overwhelm armed raiders without shields, proving Arrakis forges killers sharper than Salusa Secundus.",
                        "next": "b1_a02_e16",
                    },
                    {
                        "text": "He frowns at your clinical tone, warning that Fremen are proud desert folk bound by sacred water law, not mercenary dice to be rattled across a nobleman's war table.",
                        "next": "b1_a02_e09",
                    },
                    {
                        "text": "As Duncan describes their quiet fanaticism, a sudden chill grips your chest: if you ever unleash desert legions against the Imperium, no noble banner will ever call them back.",
                        "next": "b1_a02_e10",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Spar Duncan shieldless at blinding prana-bindu speed to test desert close-quarters timing.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You blur past Duncan's feint and tap his ribs before his steel clears half an arc; he stares in stunned delight, swearing Stilgar himself would weep to witness such speed.",
                        "next": "b1_a02_e09",
                    },
                    {
                        "text": "Duncan's Ginaz swordmaster instinct meets your sudden burst with a bruising forearm parry that sends both blades clattering, grinning fiercely as he tests your balance under pressure.",
                        "next": "b1_a02_e16",
                    },
                    {
                        "text": "Catching his breath against the stone pillar, Duncan realizes your mother has already forged you into something deadlier than a standard duke's son—and quietly swears he will die before you fall.",
                        "next": "b1_a02_e10",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e09 -> ['b1_a02_e17', 'b1_a02_e18', 'b1_a02_e19']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e09",
        "title": "The Water-Sellers' Toast",
        "prose": (
            '"At the formal tables of Arrakeen, men measure a ruler\'s longevity by how clumsily he spills his cup." '
            "—From In My Father's House by the Princess Irulan. "
            "Crystal glows along the Residency's banquet table while water-shipper Lingar Bewt, "
            "spice smugglers, and gilded factors watch you preside in your father's delayed chair. "
            "Beside the silver flagons sit damp hand-towels meant to be wrung for beggars outside. "
            "Bewt raises a dripping goblet with a silken sneer, testing whether House Atreides understands Arrakis."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Lift your untouched water cup and toast the honest labor of Arrakis rather than water-baron monopolies.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bewt's smug smile freezes as Imperial Planetologist Kynes inclines his head in rare approval, while smaller spice merchants murmur that this boy carries Duke Leto's iron spine.",
                        "next": "b1_a02_e17",
                    },
                    {
                        "text": "The guilded water-factors exchange frosty glances down the damask cloth, already calculating how swiftly a shipping strike can parch out an idealistic new Duke.",
                        "next": "b1_a02_e18",
                    },
                    {
                        "text": "As applause fades, Jessica's finger-code flashes across her napkin: the smuggler Esmar Tuek approves your courage, yet knows Arrakeen's merchants will sell you to the Baron by dawn.",
                        "next": "b1_a02_e19",
                    },
                ],
            },
            {
                "text": "Match Bewt's courtly poise with cool Landsraad etiquette while privately mapping each guest's debt chain.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your poised parry denies Bewt any scandal to carry back to Carthag, buying precious days of calm while Arrakeen's bankers hesitate to call in Atreides credit lines.",
                        "next": "b1_a02_e18",
                    },
                    {
                        "text": "Kynes's eyes veil with quiet disappointment across the silver centerpiece, mistaking your polished composure for the same imperial indifference that bled Arrakis under the Harkonnens.",
                        "next": "b1_a02_e19",
                    },
                    {
                        "text": "Beneath polite laughter, a Harkonnen plant seated beside the spice-guild attaché slips a coded bead beneath his plate—reassured that you still fight by parlor rules while knives gather outside.",
                        "next": "b1_a02_e17",
                    },
                ],
            },
            {
                "text": "Turn the table's mockery back on Bewt by asking what his water-sellers fear from an ecological bloom.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bewt sputters wine onto his lace cuff while Kynes stares at you with sudden, electric shock—wondering how an off-world child stumbled so near the Fremen's deepest dream.",
                        "next": "b1_a02_e19",
                    },
                    {
                        "text": "Several minor nobles laugh nervously at talk of greening Dune, dismissing your remark as Caladan fantasy while Guild observers quietly record your unsettling curiosity.",
                        "next": "b1_a02_e17",
                    },
                    {
                        "text": "Though you rattle Bewt, Jessica catches the flash of panic in Kynes's pupils: you just threatened the water-barons' profit and exposed a planetary secret in the same breath.",
                        "next": "b1_a02_e18",
                    },
                ],
            },
            {
                "text": "[MENTAT] Read the guests' eye-flicks, jewelry debts, and seating alignments to unmask the Baron's table spy.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "In six seconds of cold calculation you expose the silent Guild courier timing his glances with Bewt's servant, allowing Jessica to steer every dangerous question straight past his snare.",
                        "next": "b1_a02_e18",
                    },
                    {
                        "text": "Your relentless stare unsettles the water-shipper's consort into spilling spiced wine across the table, turning subtle reconnaissance into an awkward hush among imperial diplomats.",
                        "next": "b1_a02_e17",
                    },
                    {
                        "text": "The deepest pattern chilled your pulse: none of the city magnates truly expect House Atreides to remain in Arrakeen past the next moon—they are dining with ghosts out of morbid politeness.",
                        "next": "b1_a02_e19",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e10 -> ['b1_a02_e18', 'b1_a02_e19', 'b1_a02_e20']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e10",
        "title": "The Guild Banker's Cold Ledger",
        "prose": (
            "Across the banquet's golden epergne leans the Spacing Guild's local banker, pale fingers "
            "drumming beside his spice-wine goblet. When you question why no weather satellites orbit "
            "Arrakis to track Coriolis storms, his veiled eyes turn hard as polished quartz. He speaks "
            "of 'prohibitive Guild freight rates' and warns that whoever disrupts melange quotas learns "
            "how swiftly off-world starlanes freeze shut."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Press the banker calmly on who pays the Guild enough melange to keep Arrakis's skies blind.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A tiny pulse jumps beneath the banker's jaw before he recovers his ledger smile, confirming your boldest guess: someone on Dune pays staggering spice bribes to hide the southern desert.",
                        "next": "b1_a02_e18",
                    },
                    {
                        "text": "He cuts you short with glacial insolence, advising the Atreides heir to concern himself with harvesting spice rather than questioning the Spacing Guild's eternal neutrality.",
                        "next": "b1_a02_e19",
                    },
                    {
                        "text": "Esmar Tuek coughs softly into his fist from three seats away—silently warning you that probing Guild blind spots invites faster destruction than offending the Baron himself.",
                        "next": "b1_a02_e20",
                    },
                ],
            },
            {
                "text": "Assure the Guild representative that House Atreides guarantees uninterrupted spice shipments and strict CHOAM order.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The banker's posture softens by a fraction of an inch, offering temporary credit forbearance on replacement carryall parts that Duke Leto's mechanics desperately require.",
                        "next": "b1_a02_e19",
                    },
                    {
                        "text": "His thin smile mocks your promise as he recites the exact age of your crippled Harkonnen harvesters, making plain he already knows your quota cannot be met.",
                        "next": "b1_a02_e20",
                    },
                    {
                        "text": "Though your diplomacy calms the table, you spot the banker signing an unseen clearance slip under the cloth—already pricing Harkonnen troop transports through folded space.",
                        "next": "b1_a02_e18",
                    },
                ],
            },
            {
                "text": "Suggest quietly that true power belongs not to those who ship melange, but to those who can halt it.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dead silence drops over your end of the table; the banker's knuckles whiten around crystal as a primal terror flickers behind his bland bureaucratic veneer.",
                        "next": "b1_a02_e20",
                    },
                    {
                        "text": "Jessica's subtle kick under the table warns you back from the precipice; threatening the Guild's lifeblood without a desert fortress behind you sounds like a child's suicide boast.",
                        "next": "b1_a02_e18",
                    },
                    {
                        "text": "Years before you ever ride a sandworm, your casual phrase plants a seed in Guild intelligence files—marking young Paul Atreides as an existential anomaly to be erased.",
                        "next": "b1_a02_e19",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Sense the banker's spice-addicted dread and glimpse the Guild's secret terror of Arrakis.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through a sudden rift in candle-haze you perceive folded-space Navigators swimming in amber gas—utterly dependent, utterly blind to their own extinction if Arrakis ever breaks free.",
                        "next": "b1_a02_e18",
                    },
                    {
                        "text": "The spice haze recoils against your unprepared skull with hammering vertigo, forcing you to grip the linen edge while the banker watches your dilated pupils with icy fascination.",
                        "next": "b1_a02_e20",
                    },
                    {
                        "text": "You comprehend the Guild's deepest trap in a single flash: because Navigators choose only the safe narrow line, their cowardice binds them straight into the Golden Path's jaws.",
                        "next": "b1_a02_e19",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e11 -> ['b1_a02_e19', 'b1_a02_e20', 'b1_a02_e21']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e11",
        "title": "Jessica's Riposte at the High Table",
        "prose": (
            "Before the second course settles, the banquet turns into a bloodless duel of knives wrapped "
            "in wine-talk. When a sleek smuggler's consort sneers at desert 'water-beggars' and hints "
            "that Caladan softness cannot survive Arrakeen, Lady Jessica shifts a single shoulder. "
            "Every Bene Gesserit gesture turns the table's mockery inside out while Imperial Judge of "
            "the Change Kynes studies mother and son from beneath hooded brows."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Second Jessica's subtle reproof and invite Kynes to speak on how Arrakis disciplines every newcomer.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Kynes warms despite his official reserve, quoting an old desert proverb about water-thieves that leaves Bewt's faction blushing darkly beneath the candelabras.",
                        "next": "b1_a02_e19",
                    },
                    {
                        "text": "The smuggler Tuek interrupts smoothly to steer talk back to spice tariffs, unwilling to let an Imperial Planetologist turn a polite dinner into a desert sermon.",
                        "next": "b1_a02_e20",
                    },
                    {
                        "text": "In the quiet after Kynes speaks, Jessica's glance confirms a startling truth: the Imperial Judge is no neutral clerk—his heart beats to the secret rhythm of the sietches.",
                        "next": "b1_a02_e21",
                    },
                ],
            },
            {
                "text": "Interrupt the veiled insults directly and remind the guests that Duke Leto holds royal fief here.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your ringing ducal edge stills the murmuring table in an instant, proving that House Atreides will not play docile lamb while vultures circle its salt.",
                        "next": "b1_a02_e20",
                    },
                    {
                        "text": "Jessica barely conceals her displeasure at your bluntness; a young heir who flashes naked steel at dinner teaches rival houses exactly where his pride can be pricked.",
                        "next": "b1_a02_e21",
                    },
                    {
                        "text": "Duke Leto enters the hall just as the silence settles, his weary smile praising your nerve even while he hears in your tone how swiftly Arrakis is hardening his son.",
                        "next": "b1_a02_e19",
                    },
                ],
            },
            {
                "text": "Watch the serving staff rather than the nobles and signal Jessica when a decanter changes hands oddly.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet alert catches a nervous steward swapping your father's chilled flagon, allowing Jessica to overturn the vessel 'by accident' and spare the hall an open poison scandal.",
                        "next": "b1_a02_e21",
                    },
                    {
                        "text": "Your sideways scrutiny draws stares from the Guild attaché, who notes in his private dispatch that the Atreides household already smells the treason festering beneath its own roof.",
                        "next": "b1_a02_e19",
                    },
                    {
                        "text": "When the spilled wine tests clean by poison-snooper afterward, you realize the swap was only a dry run—an unseen adversary testing your household's reflexes before the real blow.",
                        "next": "b1_a02_e20",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e12 -> ['b1_a02_e20', 'b1_a02_e21', 'b1_a02_e22']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e12",
        "title": "Fitted in the Desert's Own Way",
        "prose": (
            "Dawn hangs bronze above the landing pads as Liet-Kynes straps a desert-worn stillsuit "
            "across your shoulders before the spice inspection flight. His pale robes smell of dried "
            "sage and clean rock. Reaching down to check your thigh-pads and ankle-seals, the Imperial "
            "Planetologist freezes: without instruction, you secured every catchtube and nose-plug "
            "desert-fashion. Beneath his breath slips an involuntary Fremen whisper: 'He shall know your ways as though born to them.'"
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Ask Kynes honestly why he spoke a Fremen prophecy aloud over a simple stillsuit strap.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Kynes checks the sky before answering quietly that Dune tests men in small gestures—and anyone who respects water without vanity may yet earn the desert's listening ear.",
                        "next": "b1_a02_e20",
                    },
                    {
                        "text": "The planetologist's mask slams shut at once, muttering about local superstition as he steps back toward the ornithopter wing with guarded imperial formality.",
                        "next": "b1_a02_e21",
                    },
                    {
                        "text": "Though he waves away the remark, you feel the weight of Jessica's Missionaria myths tightening around your throat—even a scientist of Arrakis hungers for a promised deliverer.",
                        "next": "b1_a02_e22",
                    },
                ],
            },
            {
                "text": "Adjust your father's collar-seal with matching precision and vow to learn every law of the open erg.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duke Leto clasps your shoulder in proud surprise while Kynes's weather-lined eyes soften, quietly slipping an extra paracompass and spare literjon into your flight pack.",
                        "next": "b1_a02_e21",
                    },
                    {
                        "text": "Gurney Halleck grumbles from the cockpit hatch that noble heirs should trust shield generators first and desert leather second, sparking a gruff debate over Arrakeen tactics.",
                        "next": "b1_a02_e22",
                    },
                    {
                        "text": "Fastening your father's suit seals, a sudden chill crosses your palms—an inexplicable foreboding that you will soon need these tight desert valves far more than he ever will.",
                        "next": "b1_a02_e20",
                    },
                ],
            },
            {
                "text": "Inquire about the planetary water cycle and whether Arrakis once held open seas beneath its dunes.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fire wakes behind Kynes's guarded gaze; he speaks briefly of salt flats, hidden botanical stations, and the stubborn patience required to bend a dead world back toward rain.",
                        "next": "b1_a02_e22",
                    },
                    {
                        "text": "He cuts the conversation short as an Imperial ornithopter mechanic drifts too close, reminding you sharply that ecology on Dune is a state secret measured in blood.",
                        "next": "b1_a02_e20",
                    },
                    {
                        "text": "His guarded mention of ancient testing stations hidden under the sand lingers in your memory—a lifeline waiting in the dark should Arrakeen burn tonight.",
                        "next": "b1_a02_e21",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Feel the dry wind shift across your stillsuit seals and name the hidden Coriolis pressure trough.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Kynes stops dead on the boarding step, staring as you trace the static-heavy crosswind off the Shield Wall; from this breath forward he counts you not as tourist nobility, but as kin.",
                        "next": "b1_a02_e22",
                    },
                    {
                        "text": "Your desert intuition runs ahead of your vocabulary, drawing a wry correction from Kynes about dune shear—yet even his rebuke carries the warmth of a master instructing an apprentice.",
                        "next": "b1_a02_e21",
                    },
                    {
                        "text": "Reading the dry gust beside the humming wing-vanes, you realize why Kynes watches Duke Leto with grief: the planetologist already knows the Emperor's storm is faster than any weather front.",
                        "next": "b1_a02_e20",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e13 -> ['b1_a02_e21', 'b1_a02_e22', 'b1_a02_e23']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e13",
        "title": "Wormsign Over the Crawler",
        "prose": (
            '"To witness a Maker swallow steel is to learn how briefly empires lease the sand." '
            "—From A Child's History of Muad'Dib by the Princess Irulan. "
            "Duke Leto banks the command ornithopter over a crippled spice factory belching golden "
            "plumes across the erg. No carryall answers the distress band; only a foaming line of "
            "static-charged sand races straight toward the crawler at forty knots. Raw cinnamon smoke "
            "pours through the vent slats, stinging your eyes as a subterranean giant shakes the dunes."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Call the coordinates of the wormsign's crest so Duke Leto can flare low beside the crawler deck.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear bearing lets the Duke kiss his skids onto firm leeward sand with seconds to spare, pulling frantic spice workers out of the rattling crawler hatches before collapse.",
                        "next": "b1_a02_e21",
                    },
                    {
                        "text": "A violent thermal off the melange blow slams the wing-vanes sideways, bruising your shoulder against the canopy strut while radio static drowns out the panicked spotters.",
                        "next": "b1_a02_e22",
                    },
                    {
                        "text": "Even as you time the sand-wake, you spot the missing carryall's beacon blinking faintly ten kilometers north—deliberately towed off-station by Harkonnen saboteurs paid in CHOAM gold.",
                        "next": "b1_a02_e23",
                    },
                ],
            },
            {
                "text": "Demand the escort thopters circle high with las-flares to drive the advancing creature off course.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Kynes shouts you down over the intercom, warning that fire and energy only enrage a Maker—yet your rapid escort spacing keeps the rescue corridor open above the dust cloud.",
                        "next": "b1_a02_e22",
                    },
                    {
                        "text": "Two escort pilots waste fatal seconds banking wide to deploy useless decoy flares, leaving your father's own aircraft dangerously overloaded when the crawler crew rushes the ladder.",
                        "next": "b1_a02_e23",
                    },
                    {
                        "text": "Watching the colossal silver ring-mouth breach like a furnace gate, you grasp why Imperial technology means nothing out here: no shield or cruiser can intimidate Arrakis itself.",
                        "next": "b1_a02_e21",
                    },
                ],
            },
            {
                "text": "Monitor the Guild-band radio frequencies to record which Arrakeen dispatchers failed to launch the carryall.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You capture three clipped dead-channel clicks between a phantom desert relay and Arrakeen tower, proving someone inside your flight control deliberately strangled the carryall wing.",
                        "next": "b1_a02_e23",
                    },
                    {
                        "text": "Gurney snaps at you to drop the console and grab a tow-line; forensic transcripts will not lift twenty-one men out of a sandworm's gullet while the ground drops away.",
                        "next": "b1_a02_e21",
                    },
                    {
                        "text": "The logged relay frequency matches no Harkonnen cipher—it carries a standard Imperial weather-service header, hinting that the conspiracy reaches straight into the Padishah Emperor's court.",
                        "next": "b1_a02_e22",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Inhale the burning raw melange plume and let time split open above the rising worm.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The desert explodes into luminous geometry: you see the exact heartbeat the dune will cave, guiding Duke Leto's hand on the throttle before the golden sand-mouth even breaches.",
                        "next": "b1_a02_e22",
                    },
                    {
                        "text": "Unfiltered spice-sight blinds your eyes in violet flame; you stagger back from the windscreen gasping for air while Kynes catches your collar and whispers a Fremen prayer in shock.",
                        "next": "b1_a02_e23",
                    },
                    {
                        "text": "Beneath the worm's roar, your vision locks onto a crimson banner and your father's pale corpse—revealing that saving these workers today will not turn tonight's knife.",
                        "next": "b1_a02_e21",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e14 -> ['b1_a02_e22', 'b1_a02_e23', 'b1_a02_e24']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e14",
        "title": "Damn the Spice, Save the Men",
        "prose": (
            "Sand begins to slide inward toward a sucking funnel beneath the stranded harvester's "
            "treads. Twenty-one dust-blinded crewmen spill down the steel ramp as Duke Leto barks "
            "into his throat-mic: 'Damn the spice—dump the ballast and lift every man!' "
            "Beside the rear hatch, Liet-Kynes watches a noble lord sacrifice a million Solaris of "
            "melange for human breath, while raw spice dust settles thick across your trembling tongue."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Vault down onto the collapsing sand-lip to drag the stunned rear spotter aboard the lifting ornithopter.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You haul the coughing spotter clear just as the crawler tips nose-first into a gaping canyon of crystal teeth, earning roaring cheers from men who expected to die for CHOAM margins.",
                        "next": "b1_a02_e24",
                    },
                    {
                        "text": "Loose sand collapses beneath your boots; Duncan has to lean half out the cabin door to snag your harness, leaving your father furious over the reckless risk to his heir.",
                        "next": "b1_a02_e22",
                    },
                    {
                        "text": "As the spotter clutches your stillsuit sleeve, his spice-blue eyes widen in terrified reverence—he swears to the cabin crew that the Duke's son walks untouched by Shai-Hulud.",
                        "next": "b1_a02_e23",
                    },
                ],
            },
            {
                "text": "Jettison the ornithopter's spare armor plates and fuel pods to double cabin lift for the evacuees.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The stripped aircraft surges upward cleanly ahead of the dust shockwave, carrying every last harvester hand while Kynes whispers that he could almost love this strange new Duke.",
                        "next": "b1_a02_e23",
                    },
                    {
                        "text": "The empty fuel pods draw a violent ground tremor from a second trailing worm, rattling the fuselage rivets as Leto fights overloaded wings clear of the canyon rim.",
                        "next": "b1_a02_e24",
                    },
                    {
                        "text": "Stripping the craft saves twenty-one lives today, yet leaves your wing escort dangerously short of defensive plating if Harkonnen ambush squads strike on the flight back to Arrakeen.",
                        "next": "b1_a02_e22",
                    },
                ],
            },
            {
                "text": "Hold Kynes's gaze across the crowded cabin and ask whether House Atreides just earned the desert's respect.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For the first time, the Imperial Planetologist speaks without disguise: he pledges quiet shelter in the deep desert if the wolves of the Imperium close around Arrakeen.",
                        "next": "b1_a02_e22",
                    },
                    {
                        "text": "Kynes looks back down at the swirling crater where the crawler vanished and answers coldly that Arrakis measures worth over years of thirst, not one dramatic afternoon.",
                        "next": "b1_a02_e23",
                    },
                    {
                        "text": "Behind Kynes's quiet admiration lies a darker grief—he already knows the Emperor ordered him to watch House Atreides bleed, and your father's nobility just shattered his neutrality.",
                        "next": "b1_a02_e24",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Brace the tilting hatch frame with total prana-bindu balance and sling three trapped men inside.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your slight adolescent frame moves with impossible leverage, whipping three heavy men off the crumbling sand-lip as the wing-vanes snap upward ahead of the colossal worm's breath.",
                        "next": "b1_a02_e23",
                    },
                    {
                        "text": "The sheer strain tears ligaments across your shoulder blade even as the final man clears the sill, forcing Jessica's pain-control litany through your clenched teeth during the climb.",
                        "next": "b1_a02_e24",
                    },
                    {
                        "text": "Every rescued worker stares in hushed wonder at the boy who outraced a sandworm's vortex; beside you, Duncan realizes legends are born faster on Dune than armies can kill them.",
                        "next": "b1_a02_e22",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e15 -> ['b1_a02_e23', 'b1_a02_e24', 'b1_a02_e17']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e15",
        "title": "Spiced Beer and the Poisoned Note",
        "prose": (
            "Late night hangs heavy with jasmine and suspicion in the Residency gallery. Duncan Idaho "
            "staggers down the marble hall reeking of cheap Arrakeen spiced beer, roaring bitter slurs "
            "about 'Bene Gesserit witches' before collapsing into Jessica's stunned gaze. Hours earlier, "
            "Thufir Hawat's agents intercepted a coded Harkonnen dispatch claiming Lady Jessica is the "
            "traitor inside House Atreides—a calculated smear designed to rot your father's fortress from within."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Confront Thufir Hawat beside Jessica and force the wounded Mentat to see the Baron's forged bait.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica strips off her calm mask and unleashes raw Bene Gesserit Voice across the chamber, shaking Hawat's certainty just enough to reveal how easily Harkonnen lies poisoned his data.",
                        "next": "b1_a02_e17",
                    },
                    {
                        "text": "Displaying Jessica's terrifying vocal power backfires on the old Master of Assassins—Hawat recoils in deeper dread, convinced no ordinary mortal could resist such witchery.",
                        "next": "b1_a02_e23",
                    },
                    {
                        "text": "Even as Hawat bows in rigid apology, you catch the tragedy in his watery eyes: the Baron's note succeeded simply by draining your household's finest mind of sleep and trust.",
                        "next": "b1_a02_e24",
                    },
                ],
            },
            {
                "text": "Pull drunken Duncan into a quiet alcove and sober him with sharp questions about who poured his cup.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through slurred rage Duncan admits he followed a whispered lead about a palace spy—and suddenly sobers as he realizes Harkonnen tavern girls steered him straight into shaming Jessica.",
                        "next": "b1_a02_e24",
                    },
                    {
                        "text": "Duncan shoves away from your grip with wounded pride, swearing he guards Duke Leto's back while blind nobles play polite politics with a Sisterhood that owes loyalty only to itself.",
                        "next": "b1_a02_e17",
                    },
                    {
                        "text": "Steadying Duncan's sleeve, you smell faint sedative spice beneath the beer fumes; someone drugged his drink not just to insult Jessica, but to pull your best swordmaster off tonight's watch.",
                        "next": "b1_a02_e23",
                    },
                ],
            },
            {
                "text": "Counsel Jessica to conceal the insult from Duke Leto so your father faces Arrakeen's crises undivided.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica swallows her hurt with aristocratic grace, keeping Duke Leto's final hours free of household civil war while quietly tightening her own watch over the corridors.",
                        "next": "b1_a02_e23",
                    },
                    {
                        "text": "Duke Leto already knows of the forged note and feigns cold distance toward Jessica to bait the true traitor—leaving your mother grieving alone in a silent, misread house.",
                        "next": "b1_a02_e24",
                    },
                    {
                        "text": "Keeping the rift hidden preserves outward dignity, yet allows the genuine mole to slip unnoticed beneath the shadow of everyone's gaze fixed squarely on Lady Jessica.",
                        "next": "b1_a02_e17",
                    },
                ],
            },
            {
                "text": "[MENTAT] Audit the forged Harkonnen cipher's syntax and prove the traitor holds medical, not court, access.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your clinical breakdown strips away Piter de Vries's clumsy stylistic thumbprint in minutes, clearing Jessica cleanly and forcing Duncan to drop to one knee in fierce remorse.",
                        "next": "b1_a02_e24",
                    },
                    {
                        "text": "You prove Jessica's innocence beyond doubt, yet your own Mentat logic still trips over the sacred Suk dogma—excluding Dr. Yueh on an axiom the Baron already broke.",
                        "next": "b1_a02_e17",
                    },
                    {
                        "text": "Hawat stares in quiet awe as a fifteen-year-old out-reasons him on his own craft, whispering that Duke Leto never told you half of what Mentat training sleeps inside your blood.",
                        "next": "b1_a02_e23",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e16 -> ['b1_a02_e24', 'b1_a02_e17', 'b1_a02_e18']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e16",
        "title": "The Baron's Floating Shadow",
        "prose": (
            "In the vaulted cipher room, a captured Harkonnen micro-spool casts green shadows over "
            "your father's war table. Decoded fragments confirm the unthinkable: Baron Vladimir "
            "Harkonnen has bankrupted decades of spice reserves to charter Spacing Guild Heighliners "
            "for ten legions—and two of them march in borrowed Harkonnen black while wearing the "
            "unmistakable drill cadence of Emperor Shaddam IV's Sardaukar terror troops."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Urge Duke Leto to abandon Arrakeen tonight and pull the surviving Atreides household into Fremen sietches.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Though Leto refuses to flee his post like a broken outlaw, he heeds your urgency enough to pre-stage hidden fremkits and dispatch Duncan ahead to alert Kynes's desert contacts.",
                        "next": "b1_a02_e24",
                    },
                    {
                        "text": "Your father's captains reject desert flight as dishonorable retreat, insisting Arrakeen's house shields and Shield Wall caves can withstand any conventional Landsraad assault.",
                        "next": "b1_a02_e18",
                    },
                    {
                        "text": "Listening silently by the medicine cabinet, Dr. Yueh catches your plan for desert flight—and begins furiously altering his betrayal so you and Jessica might still reach the sand alive.",
                        "next": "b1_a02_e17",
                    },
                ],
            },
            {
                "text": "Propose smuggling proof of the disguised Sardaukar straight to the Landsraad High Council via Guild courier.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Leto immediately seals three cipher cylinders for allied Great Houses; even if Arrakeen falls, fear of Sardaukar collusion may yet restrain the Emperor from erasing your name.",
                        "next": "b1_a02_e18",
                    },
                    {
                        "text": "Gurney laughs bitterly over the map: the Spacing Guild will never carry dispatches that threaten its own spice bribe, leaving your noble appeal locked inside Arrakeen's starport.",
                        "next": "b1_a02_e17",
                    },
                    {
                        "text": "Your sealed dispatches expose a harsher imperial truth—the Great Houses already fear your father's growing popularity and will mourn House Atreides only after the looting ends.",
                        "next": "b1_a02_e24",
                    },
                ],
            },
            {
                "text": "Authorize an immediate preemptive raid on Giedi Prime's spice hoards to shatter the Baron's financing.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duke Leto's dark eyes blaze with Caladan steel as he approves a daring covert strike on Harkonnen silos, buying your house pride and a final stinging wound against the Baron.",
                        "next": "b1_a02_e17",
                    },
                    {
                        "text": "Committing your sharpest commandos off-world thins Arrakeen's inner wall guards on the very night when every blade will be needed along the generator corridors.",
                        "next": "b1_a02_e18",
                    },
                    {
                        "text": "The bold strike proves the Baron bled his treasury dry to buy this ambush—meaning if House Atreides survives even in exile, the Harkonnen empire will already be hollow inside.",
                        "next": "b1_a02_e24",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e17 -> ['b1_a03_e01', 'b1_a07_e01', 'b1_a10_e01']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e17",
        "title": "The Broken Diamond of Suk",
        "prose": (
            '"A million deaths were not enough for Yueh—yet even in treason he forged one sliver of vengeance." '
            "—From A Time of Reflection by the Princess Irulan. "
            "Past midnight, soft slippers whisper down the generator corridor. Dr. Wellington Yueh stands "
            "under a flickering glowglobe, a slim stunner dart concealed inside his physician's cuff. "
            "Beneath the black Suk diamond on his brow, tears cut shining tracks through dust. "
            "He whispers Wanna's name like a shattered prayer as his hand reaches toward the shield switch."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Step from the archway and confront Yueh quietly, asking whether the Baron truly left Wanna alive.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Yueh breaks into dry sobs and admits Wanna is already dead, yet before guards arrive he forces his hidden escape coordinates and signet ring straight into your desert pack.",
                        "next": "b1_a03_e01",
                    },
                    {
                        "text": "Grief twists Yueh's hand faster than mercy: his dart clips your shoulder with numbing fire, dropping you into spinning dark just as the great house shields collapse overhead.",
                        "next": "b1_a07_e01",
                    },
                    {
                        "text": "Even while paralyzing your limbs to fulfill his hideous bargain, Yueh whispers the poison-tooth plan into your ear—turning his betrayal into a blade aimed squarely at Baron Harkonnen's throat.",
                        "next": "b1_a10_e01",
                    },
                ],
            },
            {
                "text": "Sound the corridor klaxon immediately and tackle the doctor before his hand touches the shield relay.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your alarm wakes the inner watch seconds early, letting loyal troopers rally around Jessica and punch a desperate gap toward the waiting desert ornithopters before fire seals the roof.",
                        "next": "b1_a10_e01",
                    },
                    {
                        "text": "Yueh triggers a pre-wired deadman breaker as you collide; the shield hum dies anyway while Harkonnen shock pods scream down through the unshielded night sky above Arrakeen.",
                        "next": "b1_a07_e01",
                    },
                    {
                        "text": "Wrestling the weeping physician to the floor costs the moment he meant to plant the poison tooth in your father's jaw—yet buys you and Jessica three priceless minutes toward the erg.",
                        "next": "b1_a03_e01",
                    },
                ],
            },
            {
                "text": "Shadow Yueh in dead silence to learn which Harkonnen accomplices open the outer Residency gates.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "From the mezzanine shadow you identify every compromised watch officer and the exact cargo lock left unbarred, memorizing names that will feed your underground war across Arrakis.",
                        "next": "b1_a07_e01",
                    },
                    {
                        "text": "Waiting for intelligence costs the last breath of shield protection; crimson tracer shells erupt along the outer wall before you can reach your father's private study.",
                        "next": "b1_a03_e01",
                    },
                    {
                        "text": "Watching Yueh sabotage the power relays while weeping uncontrollably teaches you the hardest lesson of governance: terror does not break loyalty—love held hostage breaks everything.",
                        "next": "b1_a10_e01",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the cold thread of Yueh's sorrow and seize the exact second between treason and rescue.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Time slows to crystalline dust: you see both the doomed Residency and the secret fremkit Yueh stashed in the ornithopter, turning inevitable fall into a razor-edged survival path.",
                        "next": "b1_a03_e01",
                    },
                    {
                        "text": "The terrible clarity splits your mind between saving your father and saving yourself; every branch where Leto lives ends in ash, crushing your chest as the first shells fall.",
                        "next": "b1_a10_e01",
                    },
                    {
                        "text": "Your eyes lock with Yueh's in horrifying mutual understanding—he realizes you already see the Baron's victory and still choose to survive long enough to break the Imperium in two.",
                        "next": "b1_a07_e01",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e18 -> ['b1_a03_e02', 'b1_a07_e02', 'b1_a10_e02']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e18",
        "title": "The Hum That Died",
        "prose": (
            "You hear the disaster first as an absence: the deep sub-audible vibration of the house "
            "Holtzman shield drops out of the masonry like a stopped heart. Dust motes fall straight "
            "down through the Residency arches. A second later, orange flares bloom across the black "
            "sky above Arrakeen spaceport, followed by the thunderous crack of landing barges and "
            "distant cries of Atreides guards cut down before their personal belts can spark."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Sprint to Jessica's quarters with stillsuits and blades before Harkonnen breach squads seal the stairwells.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You reach Jessica as the outer courtyard erupts in white phosphor, strapping on Kynes's desert leather together while loyal servants jam the bronze corridor bolts behind you.",
                        "next": "b1_a03_e02",
                    },
                    {
                        "text": "Smoke and splintered plaster choke the upper landing; two black-armored boarders burst through the archway, forcing a frantic knife-clash in flickering emergency light.",
                        "next": "b1_a10_e02",
                    },
                    {
                        "text": "Even as you flee down the service stair, you hear a cool Sardaukar whistle beneath Harkonnen battle cries—confirming the Emperor's hand personally lights Arrakeen's funeral pyre.",
                        "next": "b1_a07_e02",
                    },
                ],
            },
            {
                "text": "Reroute emergency battery cells to the perimeter searchlights to expose the disguised Sardaukar dropships.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Blinding white beams catch two imperial troop carriers descending in stripped hull paint, giving Gurney's surviving gunners clean firing arcs and buying precious escape minutes.",
                        "next": "b1_a07_e02",
                    },
                    {
                        "text": "A salvo of lasgun bursts instantly shears the light towers into molten slag, showering the balcony with burning stone and cutting off the main hallway toward your father's wing.",
                        "next": "b1_a03_e02",
                    },
                    {
                        "text": "The brief flare illuminates not only Harkonnen stormtroopers, but city water-factors opening Arrakeen's inner gates from within—betrayal spreading faster than fire across dry palm fronds.",
                        "next": "b1_a10_e02",
                    },
                ],
            },
            {
                "text": "Rally the stunned corridor sentries into a shieldless wedge and fight toward Duke Leto's study.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your ringing voice snaps six young troopers out of panic; they form around you with drawn kindjals and smash through a stunned Harkonnen vanguard on the west terrace.",
                        "next": "b1_a10_e02",
                    },
                    {
                        "text": "You fight to the carved door of your father's wing only to find it scorched open and empty save for spent stunner darts and crimson smears along the threshold.",
                        "next": "b1_a03_e02",
                    },
                    {
                        "text": "A dying sergeant presses his coded signal key into your hand and begs you not to die on stone—swearing House Atreides lives as long as one heir breathes beyond the walls.",
                        "next": "b1_a07_e02",
                    },
                ],
            },
            {
                "text": "[MENTAT] Map the shock-wave delays of each explosion to locate the sole unblocked exit out of Arrakeen.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Triangulating muzzle flashes and acoustic echoes through the dark walls, you identify an unguarded storm-drain culvert opening straight onto the leeward sands beneath the landing field.",
                        "next": "b1_a03_e02",
                    },
                    {
                        "text": "Your cold calculation predicts the precise grid where Sardaukar encirclement snaps shut, forcing you to abandon trapped household friends so Jessica and the Atreides line can slip free.",
                        "next": "b1_a07_e02",
                    },
                    {
                        "text": "In the split second of acoustic mapping, you realize why no city alarm rang from the Guild tower: the Spacing Guild silenced every off-world beacon ten minutes before the first shot.",
                        "next": "b1_a10_e02",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e19 -> ['b1_a03_e03', 'b1_a07_e03', 'b1_a10_e03']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e19",
        "title": "Mapes's Dying Warning",
        "prose": (
            "In the smoke-wreathed passage outside Duke Leto's quarters, Shadout Mapes drags herself "
            "across glazed floor tiles on torn elbows. Dark blood pools beneath her desert robes from "
            "a jagged knife wound between her shoulder blades. Her spice-blue eyes find yours through "
            "drifting plaster dust; she gasps one broken word—'Traitor!'—as her unfixed crysknife "
            "clatters loose beside your boot and heavy Harkonnen boots echo around the turning."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Kneel beside dying Mapes, claim her crysknife in desert honor, and swear her water will not be wasted.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mapes exhales her final breath in fierce peace, pressing a hidden sietch route-charm into your fingers as the warm milk-white tooth settles into your palm like a living vow.",
                        "next": "b1_a03_e03",
                    },
                    {
                        "text": "Pausing for desert ritual lets the vanguard round the arch; Jessica has to drag you backward behind a toppled marble urn as stunner bolts chip sparks off the tiles.",
                        "next": "b1_a10_e03",
                    },
                    {
                        "text": "Lifting the crysknife, you notice the wound in Mapes's back was not struck by a Harkonnen blade—it bears the clean surgical thrust of someone she turned her back to in trust.",
                        "next": "b1_a07_e03",
                    },
                ],
            },
            {
                "text": "Use the smoke-filled bend to ambush the pursuing Harkonnen point-man before he sights Lady Jessica.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You pivot low beneath the invader's slow shield-sweep and drive steel cleanly beneath his gorget, clearing the dark stairwell so Jessica can seize the emergency desert packs.",
                        "next": "b1_a10_e03",
                    },
                    {
                        "text": "The boarder's heavier gauntlet catches your wrist on the parry, slamming your spine against carved limestone until Jessica's swift palm-strike snaps his helmet sideways.",
                        "next": "b1_a07_e03",
                    },
                    {
                        "text": "Stripping the dead trooper's pack, you freeze at the silver imperial seal stamped beneath his black Harkonnen breastplate—the Baron brought Salusa Secundus killers into your home.",
                        "next": "b1_a03_e03",
                    },
                ],
            },
            {
                "text": "Listen closely to Mapes's choking syllables to catch who struck her down inside your father's hall.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Her dry lips shape 'the doctor' before her gaze dims, shattering the ancient Imperial illusion of the Suk School and warning you never to trust mercy from any captive hall.",
                        "next": "b1_a07_e03",
                    },
                    {
                        "text": "Artillery thunder outside drowns her dying whisper into ragged air, leaving only the bitter certainty that betrayal struck from within the sanctuary your father trusted most.",
                        "next": "b1_a03_e03",
                    },
                    {
                        "text": "As Jessica closes Mapes's eyes, your mother murmurs that the housekeeper died shielding Duke Leto—proving Fremen loyalty outlived half the noble oaths sworn in the Landsraad.",
                        "next": "b1_a10_e03",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Sweep up the bloodied crysknife in one unbroken motion and silence two advancing boarders.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You blur across the blood-slick tiles faster than trained killers can track; two slow strokes pierce shield and throat alike, fulfilling the crysknife's ancient law before sliding into shadow.",
                        "next": "b1_a10_e03",
                    },
                    {
                        "text": "The first raider drops before he can shout, yet the second's crackling shield throws your shoulder wide against the pillar, forcing you and Jessica to vanish down the servant chute.",
                        "next": "b1_a03_e03",
                    },
                    {
                        "text": "Wiping dark blood from Mapes's blade, you feel zero adolescent tremor in your hands—and Jessica watches with sudden dread as her son crosses seamlessly into the killer the desert requires.",
                        "next": "b1_a07_e03",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e20 -> ['b1_a03_e04', 'b1_a07_e04', 'b1_a10_e04']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e20",
        "title": "The Tooth of Lethal Mist",
        "prose": (
            "Through the half-shuttered alcove you witness the cruelest mercy ever wrought on Arrakis. "
            "Duke Leto lies paralyzed on a stone slab, eyes wide and burning with helpless fury while "
            "Dr. Yueh pries open his jaw to seat a false molar packed with deadly nerve-gas. "
            "'Remember the tooth,' Yueh weeps over your father's brow, slipping the ducal hawk ring "
            "off Leto's stiff finger so he can smuggle it to you in the waiting desert night."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Hold your breath in the alcove shadow and let Yueh plant the vengeance meant to slay the Baron.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears burn behind your dry eyes as you accept the brutal arithmetic: you cannot rescue your father alive, yet his final breath may still scatter Harkonnen blood across Arrakeen.",
                        "next": "b1_a07_e04",
                    },
                    {
                        "text": "A stray sob scrapes your throat; Yueh glances toward the curtain with broken gratitude, leaving the ducal ring on the sill before Harkonnen stretchers slam through the double doors.",
                        "next": "b1_a03_e04",
                    },
                    {
                        "text": "Standing frozen while your father is sold like cattle fractures something inside your heart forever—teaching you the cold ruthlessness required to outlive Baron Vladimir Harkonnen.",
                        "next": "b1_a10_e04",
                    },
                ],
            },
            {
                "text": "Burst out with drawn steel to wrench your paralyzed father free from Yueh's trembling hands.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Leto's paralyzed pupils plead desperately for you to run; Yueh presses the hawk ring into your fist and shoves you through the hidden garden latch seconds before Harkonnen guards swarm in.",
                        "next": "b1_a03_e04",
                    },
                    {
                        "text": "A Harkonnen sergeant's stun-wand flashes across your ribs as you lunge; only Jessica's sudden distraction from the gallery keeps you from being bound beside your dying Duke.",
                        "next": "b1_a10_e04",
                    },
                    {
                        "text": "Your desperate charge interrupts Yueh's final instruction—leaving Leto uncertain whether the nerve-gas will claim the Baron himself or merely Piter de Vries's cruel sneer.",
                        "next": "b1_a07_e04",
                    },
                ],
            },
            {
                "text": "Memorize the exact Harkonnen officers claiming Duke Leto so every name enters your Kanly ledger.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold Mentat clarity catalogs every badge, scar, and voice-print in the chamber, sealing a blood debt that will hound House Harkonnen from Arrakeen to Giedi Prime.",
                        "next": "b1_a10_e04",
                    },
                    {
                        "text": "Detaching into cold observation shields your sanity tonight, yet Jessica shudders later when she realizes you watched your father's capture without shedding a single tear.",
                        "next": "b1_a07_e04",
                    },
                    {
                        "text": "Among the laughing Harkonnen captors stands a silent, pale colonel in unmarked armor whose posture betrays Imperial Sardaukar command—confirming the Throne itself signed Leto's death warrant.",
                        "next": "b1_a03_e04",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e21 -> ['b1_a03_e05', 'b1_a07_e05', 'b1_a10_e05']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e21",
        "title": "Old Iron Against the Caves",
        "prose": (
            "Above the Residency's shattered parapet, ancient thunder rolls across the Shield Wall. "
            "Baron Harkonnen dragged antique projectile artillery out of museum vaults—weapons forgotten "
            "for millennia since Holtzman shields ruled war—and aims their high-explosive iron directly "
            "at the basalt caves where Atreides regiments took shelter. Rockslides bury entire companies "
            "alive while Duncan Idaho rallies the last intact skirmishers along the burning landing strip."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Signal Gurney Halleck's trapped ridge platoons to abandon the caves and scatter toward the smuggler wastes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your coded flare pierces the rising dust just in time; Gurney's remnant breaks out across the scree before the third barrage seals the cavern mouths in tons of blackened shale.",
                        "next": "b1_a07_e05",
                    },
                    {
                        "text": "Harkonnen spotters lock onto your bright signal arc within seconds, walking heavy shells down the hillside and forcing you and Duncan into a blind dive through jagged trenches.",
                        "next": "b1_a03_e05",
                    },
                    {
                        "text": "Saving Gurney's men splits your surviving forces in two—leaving them to wander among Arrakis's smugglers believing you and Jessica perished beneath Arrakeen's flames.",
                        "next": "b1_a10_e05",
                    },
                ],
            },
            {
                "text": "Link up with Duncan's rear guard to seize a fueled ornithopter before Sardaukar cutters ring the field.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan cuts a roaring arc through two stunned las-troopers while you prime the wing-vanes, lifting cleanly off the burning tarmac straight into the moonlit desert wind.",
                        "next": "b1_a03_e05",
                    },
                    {
                        "text": "Artillery shrapnel shreds the port stabilizer as you clear the fence, forcing a bone-rattling low flight over razor dunes while enemy spotlights sweep the smoke behind you.",
                        "next": "b1_a10_e05",
                    },
                    {
                        "text": "Climbing over the blazing city, you watch the Baron's archaic cannons turn modern shield-warfare into farce—proving whoever breaks stale imperial doctrine rules the battlefield.",
                        "next": "b1_a07_e05",
                    },
                ],
            },
            {
                "text": "Turn a captured Harkonnen lasgun toward a distant fuel dump to blind the artillery spotters in smoke.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A pillar of greasy black fire swallows the Shield Wall ridge, scrambling the Baron's rangefinders and giving dozens of bleeding Atreides troopers cover to slip into the night.",
                        "next": "b1_a10_e05",
                    },
                    {
                        "text": "One stray flicker grazes a stray trooper's flickering shield rim across the depot—only sheer luck prevents a subatomic blast that would have erased half of Arrakeen.",
                        "next": "b1_a07_e05",
                    },
                    {
                        "text": "As the depot explodes, you see Harkonnen banners already rising over the Residency towers; House Atreides as a Caladan duchy has ceased to exist before sunrise.",
                        "next": "b1_a03_e05",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Dart between falling mortar bursts at impossible speed and cut down the Sardaukar ridge spotter.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You sprint straight across a rain of iron splinters in focused prana-bindu calm, silencing the elite Sardaukar observer on his tripod before his hand can drop the final range marker.",
                        "next": "b1_a10_e05",
                    },
                    {
                        "text": "The Sardaukar veteran reacts with terrifying Salusa Secundus reflex, slashing your stillsuit sleeve wide before Duncan's swift blade finishes the duel in flying red dust.",
                        "next": "b1_a07_e05",
                    },
                    {
                        "text": "Standing over an Imperial shock-trooper slain by a fifteen-year-old boy, Duncan laughs wildly into the burning wind—knowing now that the Emperor made a fatal mistake leaving you alive.",
                        "next": "b1_a03_e05",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e22 -> ['b1_a03_e06', 'b1_a07_e06', 'b1_a10_e06']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e22",
        "title": "The Gag in the Ornithopter",
        "prose": (
            '"Never bind a Bene Gesserit\'s tongue while leaving her son\'s throat unstopped." '
            "—From Songs of Muad'Dib by the Princess Irulan. "
            "Bound wrist-and-ankle on the vibrating floor of a Harkonnen ornithopter, you watch the "
            "burning glow of Arrakeen shrink into the black horizon. Three captors haul you and a "
            "gagged Lady Jessica toward the deep erg to leave two bodies for the worms. One brutal "
            "guard is stone-deaf—immune to Voice—while the nervous pilot glances back with sweat on his neck."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Speak softly to the anxious guard beside Jessica, sowing suspicion that his captain intends to cheat him.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cool, barbed cadence turns the two hearing captors against one another in seconds, drawing the pilot's blade away from Jessica's throat long enough for her to slip her gag.",
                        "next": "b1_a03_e06",
                    },
                    {
                        "text": "The deaf brute catches your moving lips and slams a heavy boot across your ribs, bruising your breath while the pilot snarls orders to keep the prisoners mute.",
                        "next": "b1_a07_e06",
                    },
                    {
                        "text": "Even while buying seconds, you hear the guard mention the Baron ordered your deaths staged as desert accidents—meaning the Harkonnens dare not let a Truthsayer examine their lie.",
                        "next": "b1_a10_e06",
                    },
                ],
            },
            {
                "text": "Work your hidden wrist-sinews patiently against the nylon cord while signaling Jessica with eye-blinks.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica catches your timing in a single blink; the instant your fingers slide free, mother and son strike in silent synchrony before the deaf guard can raise his stunner.",
                        "next": "b1_a10_e06",
                    },
                    {
                        "text": "The sharp cord slices skin off your wrists before loosening, dripping crimson onto the aluminum deck and alerting the nervous rear guard to lunge forward with a knife.",
                        "next": "b1_a03_e06",
                    },
                    {
                        "text": "As your fingers finally clear the knot, your palm brushes the strange fremkit Yueh stashed beneath the rear seat—realizing the traitor already armed your escape before he died.",
                        "next": "b1_a07_e06",
                    },
                ],
            },
            {
                "text": "Promise the wavering pilot the secret location of House Atreides's hidden water-hoard in exchange for mercy.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Greed flashes across the Harkonnen trooper's narrow eyes; he leans down to cut Jessica's gag for confirmation—stepping squarely into the kill-zone of a Bene Gesserit adept.",
                        "next": "b1_a07_e06",
                    },
                    {
                        "text": "The pilot laughs harshly at your obvious stall, mocking Atreides gold as dead paper while dipping the ornithopter's nose toward a stark moonlit expanse of worm-haunted erg.",
                        "next": "b1_a03_e06",
                    },
                    {
                        "text": "Your bluff works too cleanly: the guard strips off Jessica's gag expecting riches, only to freeze in terror when her first calm syllable turns his own spine into obedient glass.",
                        "next": "b1_a10_e06",
                    },
                ],
            },
            {
                "text": "[VOICE] Tune every harmonic to the nervous guard's fear and command: 'Remove her gag—now.'",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your pitched syllable locks directly onto the man's nervous system; his fingers tear Jessica's binding off before thought can wake, unleashing her own lethal Voice across the cabin.",
                        "next": "b1_a03_e06",
                    },
                    {
                        "text": "Engine roar and altitude dry your throat just enough to soften the command; the guard hesitates half-obedient, giving Jessica the split second she needs to kick his weapon loose.",
                        "next": "b1_a10_e06",
                    },
                    {
                        "text": "As the helpless Harkonnen drops to his knees weeping in terror at your command, Jessica stares at you over his trembling shoulder—awestruck and chilled by the raw power rising in her son.",
                        "next": "b1_a07_e06",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e23 -> ['b1_a03_e07', 'b1_a07_e07', 'b1_a10_e07']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e23",
        "title": "The Thopter Drop Into Burning Air",
        "prose": (
            "The cabin erupts in chaos two thousand meters above moonlit dunes. With two captors "
            "down, the stone-deaf Harkonnen giant lunges across the tilted bulkhead while the "
            "unmanned ornithopter rolls sharply toward a towering black Coriolis dust-front. "
            "Wind howls through the cracked canopy, whipping sand across your eyes as the control "
            "yoke bucks wildly and the desert floor rushes upward to claim mother and son alike."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Kick the deaf brute's knee off-balance toward the open hatch while Jessica wrenches the control stick level.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your heel cracks cleanly behind his joint as the aircraft banks hard; the giant tumbles into roaring night air while Jessica hauls the nose up clear of a razor dune crest.",
                        "next": "b1_a03_e07",
                    },
                    {
                        "text": "His iron hand clamps onto your ankle as he slides, dragging you half out over whistling emptiness until Jessica slashes his sleeve free with a captured Harkonnen knife.",
                        "next": "b1_a10_e07",
                    },
                    {
                        "text": "Dropping your first adversary into the dark erg leaves an eerie calm in your blood—the sudden certainty that Arrakis will never allow innocent boys to reach tomorrow.",
                        "next": "b1_a07_e07",
                    },
                ],
            },
            {
                "text": "Dive straight for the bucking pilot's yoke and plunge the ornithopter headlong into the rising dust-wall.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The violent negative-G drop slams the deaf giant unconscious against the ceiling rib while blinding storm grit hides your descent from every Harkonnen pursuit craft behind you.",
                        "next": "b1_a03_e07",
                    },
                    {
                        "text": "Static lightning rips along the flapping wing-vanes as sand strips paint off the windscreen, shaking the tail-boom nearly loose before you fight the skids onto sheltered rock.",
                        "next": "b1_a07_e07",
                    },
                    {
                        "text": "Riding the furious gale feels terrifyingly natural under your hands, as though the howling desert itself opens a narrow seam only for those reckless enough to enter.",
                        "next": "b1_a10_e07",
                    },
                ],
            },
            {
                "text": "Secure Yueh's hidden fremkit and your father's signet ring first before helping Jessica wrestle the cockpit.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You strap the precious desert pack tight across your chest before leaping forward to stun the last guard, ensuring stilltent, literjons, and ducal ring survive the crash intact.",
                        "next": "b1_a07_e07",
                    },
                    {
                        "text": "That vital heartbeat lets the brute shatter the radio console and nearly snap Jessica's wrist before you slam his temple into the instrument cowling with the heavy pack.",
                        "next": "b1_a10_e07",
                    },
                    {
                        "text": "Tucked inside the fremkit lies Yueh's final scribbled note confirming your father's poison tooth—a cold ember of grief that lights your eyes as the storm swallows the craft.",
                        "next": "b1_a03_e07",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Flow straight along the rolling fuselage wall and drop the deaf giant with one nerve-strike.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Zero wasted motion: you use the aircraft's roll as momentum, driving two stiffened fingers into his brachial plexus so cleanly he collapses boneless while you level the wings.",
                        "next": "b1_a10_e07",
                    },
                    {
                        "text": "Turbulence jolts your strike half a centimeter off center, rattling your knuckles against steel armor before a second snapping palm-heel finally puts the colossal guard under.",
                        "next": "b1_a03_e07",
                    },
                    {
                        "text": "Taking the pilot's yoke while the cabin settles into howling darkness, you realize your mother taught you prana-bindu for survival—never guessing it would forge a desert warlord.",
                        "next": "b1_a07_e07",
                    },
                ],
            },
        ],
    },
    # -----------------------------------------------------------------------
    # b1_a02_e24 -> ['b1_a03_e08', 'b1_a07_e08', 'b1_a10_e08']
    # -----------------------------------------------------------------------
    {
        "id": "b1_a02_e24",
        "title": "Duncan's Last Stand at the Botanical Station",
        "prose": (
            "Dawn smears blood-red along the lip of a rocky basin where Duncan Idaho sweeps down in "
            "a scarred scout-thopter to guide you and Jessica into Liet-Kynes's concealed imperial "
            "testing station. Below ancient stone hatches hum silent dew-collectors and dark earth. "
            "Yet high overhead, black Sardaukar troop-carriers already comb the ridges—and Duncan "
            "draws both blades by the narrow tunnel door, smiling the fierce Caladan grin of a man choosing his ground."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Clasp Duncan's scarred forearm once, swear his sacrifice will not be vain, and vanish into the tunnel.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan salutes you as Duke Paul Atreides for the first time before turning into the Sardaukar storm, buying you and Jessica the clean passage into the roaring Coriolis desert.",
                        "next": "b1_a03_e08",
                    },
                    {
                        "text": "The ringing clash of steel echoes down the subterranean stone behind you, tearing at your restraint as Kynes drags you deeper toward the buried ornithopter cavern.",
                        "next": "b1_a07_e08",
                    },
                    {
                        "text": "Looking back one final instant, you feel a terrifying premonition that this will not be the last time Duncan Idaho dies for House Atreides across the centuries ahead.",
                        "next": "b1_a10_e08",
                    },
                ],
            },
            {
                "text": "Order Duncan to seal the blast-door and retreat beside you into the deep erg rather than die alone.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan shakes his head with laughing devotion: someone must jam the hydraulic lock from outside so nineteen Sardaukar bleed here instead of reaching your waiting wings.",
                        "next": "b1_a10_e08",
                    },
                    {
                        "text": "Arguing in the corridor wastes critical seconds; red las-beams begin slicing the outer rock seal as Kynes physically pulls you away from your dying swordmaster's side.",
                        "next": "b1_a03_e08",
                    },
                    {
                        "text": "Though Duncan refuses flight, your grief-struck command plants a fierce ember in Kynes's chest—convincing the planetologist to risk his own life hiding you from the Emperor's wrath.",
                        "next": "b1_a07_e08",
                    },
                ],
            },
            {
                "text": "Ask Liet-Kynes for the true secret of the underground garden before fleeing into the approaching storm.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Running beside rows of desert grass beneath pale glowglobes, Kynes entrusts you with the ecological map of Arrakis—binding House Atreides's rebirth to the green dream of the Fremen.",
                        "next": "b1_a07_e08",
                    },
                    {
                        "text": "Shouts of breaching troopers shake dust from the cavern ceiling; Kynes thrusts a water-map into your coat and snaps that theories mean nothing if you die inside a cave.",
                        "next": "b1_a10_e08",
                    },
                    {
                        "text": "Glancing at the thriving roots nourished by hidden desert aquifers, you realize your father's fall is not an ending—it is the dry seed splitting open in the dark.",
                        "next": "b1_a03_e08",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Peer past the roaring dust-front and choose the exact dark vector no Imperial tracker expects.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through amber spice-haze you behold the single narrow funnel through the lethal Coriolis storm where wings survive—steering mother and son directly toward the open erg and Sietch Tabr.",
                        "next": "b1_a03_e08",
                    },
                    {
                        "text": "The terrible vision splits into blazing corridors of future jihad; you choke back bile at the cost of surviving tonight, yet grip the hawk ring tighter and step into the wind.",
                        "next": "b1_a10_e08",
                    },
                    {
                        "text": "Your eyes widen as Kynes hands over the flight keys: you see both the planetologist's lonely desert martyrdom and the shattered throne awaiting whoever masters the sand.",
                        "next": "b1_a07_e08",
                    },
                ],
            },
        ],
    },
]

