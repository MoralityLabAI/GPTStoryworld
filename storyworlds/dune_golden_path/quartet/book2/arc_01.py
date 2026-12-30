"""Book II (Dune Messiah) · Arc 01: The Keep of Muad'Dib, the Sixty-One Billion Ledger, Bronso's Histories & Chani's Sorrow.

24 bespoke SweepWeave 0.1.9 encounters (b2_a01_e01 .. b2_a01_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b2_a01_e01",
        "title": "The Basalt Shadow of Arrakeen",
        "prose": (
            "\"To know a trap is already to have walked halfway into its jaws; the wise ask why the bait still smells of home.\" "
            "—from Analysis of History: Muad'Dib by Bronso of Ix. "
            "Twelve years after the Lion Throne fell to House Atreides, dawn gilds the two-kilometer basalt curtain of your Keep above Arrakeen. "
            "Far below, green irrigation strips bite into the old erg while pilgrim tents choke the dusty approaches. "
            "Naib Stilgar waits beside the embrasure with a crimson Jihad ledger tucked beneath his arm, and Chani watches from the cool archway with desert-blue eyes."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Summon Stilgar to the parapet and demand the raw planetary casualties before morning court opens.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar unclasps the leather folio without flinching, respecting your refusal to hide behind court buffers as he cites dead worlds with the flat grit of a veteran sietch commander.",
                        "next": "b2_a01_e02",
                    },
                    {
                        "text": "Stilgar stiffens beneath the gilded hawk crest, muttering that an Emperor should leave bleak tallies to the Qizarate clerks rather than bruise his spirit before receiving Landsraad envoys.",
                        "next": "b2_a01_e03",
                    },
                    {
                        "text": "As Stilgar reads the grim margins aloud, Chani catches his subtle omission of three rebellious sietches, realizing your most loyal Naib has begun curating truth to shield his god.",
                        "next": "b2_a01_e04",
                    },
                ],
            },
            {
                "text": "Leave the ledger unopened and walk straight to Chani's side out of the clerks' hearing.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's shoulders ease a fraction as your palm brushes her wrist in the old Tabr water-salute, reclaiming one quiet heartbeat of Usul before the basalt hall swallows you both.",
                        "next": "b2_a01_e04",
                    },
                    {
                        "text": "Stilgar clears his throat behind you, reminding you stiffly that three Guild couriers and Princess Irulan already wait in the scriptorium while private sentiment delays imperial business.",
                        "next": "b2_a01_e03",
                    },
                    {
                        "text": "Holding Chani's gaze reveals the faint salt-line of sleeplessness beneath her eyes; she senses that even when you step away from the throne, your mind stays chained to distant stars.",
                        "next": "b2_a01_e02",
                    },
                ],
            },
            {
                "text": "Send Stilgar ahead with the tally and ask after the confiscated Ixian scrolls from the night watch.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar nods grimly and dispatches a runner toward the archival wing, admitting that Bronso's banned commentaries spread faster through pilgrim bazaars than Qizarate censors can burn them.",
                        "next": "b2_a01_e03",
                    },
                    {
                        "text": "Chani frowns at your sudden preoccupation with dead historians, warning sharply that imperial paranoia feeds the very priests who turn Arrakeen's bazaars into cages of whispers.",
                        "next": "b2_a01_e04",
                    },
                    {
                        "text": "Your mention of Bronso draws an involuntary flicker across Stilgar's weathered face, exposing that Princess Irulan requested private access to the contraband spool an hour before dawn.",
                        "next": "b2_a01_e02",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the dry morning wind along the basalt towers to spot which thread bends toward ruin.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Spice-fire ignites behind your lids, laying bare the iron lattice of today's audiences so cleanly that Stilgar steps back in hushed reverence before your unblinking blue stare.",
                        "next": "b2_a01_e02",
                    },
                    {
                        "text": "The oracle surge slams against an unexpected static murk along the western horizon, leaving a metallic taste on your tongue while Chani grips your elbow against the sudden vertigo.",
                        "next": "b2_a01_e04",
                    },
                    {
                        "text": "Inside the vision you hear Irulan's quill scratching beside a strange humming voice not yet arrived on Arrakis, proving that tomorrow's trap already has ink wet inside your own Keep.",
                        "next": "b2_a01_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e02",
        "title": "The Sixty-One Billion Ledger",
        "prose": (
            "Inside the cool stone map-alcove beneath the Keep's central dome, Stilgar spreads the gilded Jihad Census across a table carved from black desert basalt. "
            "Columns of crimson ink tabulate twelve years of Fremen crusade: sixty-one billion dead, ninety planets sterilized, five hundred worlds demoralized, and forty ancient religions erased from human memory. "
            "Stilgar traces the margins with scarred fingers, puzzled by the bitterness hardening your jaw as you stare at the triumph of your legions."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Force Stilgar to read the sterilized world count aloud until the human scale strikes home.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's voice falters halfway through the dead biospheres, his water-discipline recoiling at the thought of ninety living worlds turned to ash under the green and black Atreides banner.",
                        "next": "b2_a01_e05",
                    },
                    {
                        "text": "The old Naib straightens his back and answers without apology, insisting that water-fat infidels who mocked Muad'Dib brought the desert wind upon their own soft cities.",
                        "next": "b2_a01_e06",
                    },
                    {
                        "text": "Halfway down the column Stilgar pauses over an appended priest's gloss, revealing that Korba's Qizarate scribes quietly inflated conversion tallies to justify seizing more CHOAM shipping quotas.",
                        "next": "b2_a01_e07",
                    },
                ],
            },
            {
                "text": "Order an immediate imperial audit of the Qizarate war-chests built atop these dead planets.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sharp administrative decree snaps Stilgar back into decisive action, giving his practical desert mind a concrete nest of priestly corruption to sweep clean before sunset.",
                        "next": "b2_a01_e06",
                    },
                    {
                        "text": "Stilgar warns in a low rumble that auditing Korba's treasurers will look like distrust of the Fedaykin brotherhood, tempting restless legions to whisper that court clerks rule Arrakeen.",
                        "next": "b2_a01_e05",
                    },
                    {
                        "text": "Opening the shipping annexes uncovers Princess Irulan's neat marginalia beside the spice-tithe rows, demonstrating that your consort's official histories track every gram of blood-bought revenue.",
                        "next": "b2_a01_e07",
                    },
                ],
            },
            {
                "text": "Seal the crimson ledger and summon historical filmbooks from Old Terra for a darker comparison.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar watches in solemn silence as you lock the clasp, sensing the heavy ancestral grief behind your command to retrieve forgotten conquerors from the imperial vault.",
                        "next": "b2_a01_e05",
                    },
                    {
                        "text": "He shakes his head in stubborn confusion, asking why the Mahdi would stain a victorious morning with dead legends from wet barbarian worlds ten thousand years gone.",
                        "next": "b2_a01_e07",
                    },
                    {
                        "text": "Before the vault clerk departs, you spot fresh finger-oil on the locking bar—someone already accessed the Old Terra terror archives last night without entering a court requisition.",
                        "next": "b2_a01_e06",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-correlate the ninety sterilized worlds against Guild transport rates and missing melange levies.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Numbers snap into crystalline geometry behind your eyes: seven sterilized sectors coincide exactly with clandestine Tleilaxu spice-smuggling lanes, stunning Stilgar into immediate operational alert.",
                        "next": "b2_a01_e06",
                    },
                    {
                        "text": "Stilgar bristles at your cold numerical breakdown, muttering that Mentat arithmetic reduces Fremen blood sacrifices to merchant columns indistinguishable from the old Harkonnen tax ledgers.",
                        "next": "b2_a01_e05",
                    },
                    {
                        "text": "The discrepancy reveals a chilling second pattern: someone inside the Imperial Secretariat deliberately diverted sixty tons of refined melange toward Wallach IX while the Jihad headlines distracted the council.",
                        "next": "b2_a01_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e03",
        "title": "The Condemned Historian's Scroll",
        "prose": (
            "Tall slit windows pour dry amber light across the private scriptorium, illuminating shelves of ridulian crystal chronicles penned in Princess Irulan's disciplined hand. "
            "On the reading lectern rests a dull Ixian shigawire projector seized by Qizarate security from a pilgrim caravan: Bronso of Ix's banned Analysis of History: Muad'Dib. "
            "Irulan stands poised beside the desk in pale Corrino silk, her Bene Gesserit stillness betraying only a knife-edge curiosity as she awaits your verdict on the dead heretic."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Play Bronso's opening indictment aloud and ask Irulan where his analysis cuts closest to bone.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan meets your candor with unexpected scholarly precision, conceding that Bronso alone understood how your priesthood weaponized legend to entrap both subjects and Emperor alike.",
                        "next": "b2_a01_e07",
                    },
                    {
                        "text": "Her chin lifts with cool Imperial hauteur as she reminds you that entertaining treasonous Ixian pamphlets undermines the official chronicles she painstakingly drafted to stabilize your reign.",
                        "next": "b2_a01_e06",
                    },
                    {
                        "text": "While commenting on Bronso's syntax, Irulan quotes a paragraph that has not yet played on the shigawire spool, inadvertently proving she studied a smuggled copy days before the seizure.",
                        "next": "b2_a01_e08",
                    },
                ],
            },
            {
                "text": "Confiscate the projector for the Qizarate censors and forbid further Ixian commentary inside the Keep.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan bows with flawless court composure, handing over the metallic reel while observing softly that burned ink always lends an executed historian twice the aura of a martyr.",
                        "next": "b2_a01_e06",
                    },
                    {
                        "text": "Behind the door, Stilgar's entering footsteps hesitate; he remembers when Atreides honor never feared an unarmed scholar's tongue, and his weathered frown says more than protest.",
                        "next": "b2_a01_e08",
                    },
                    {
                        "text": "As your hand closes over the warm casing, you notice the shigawire drum has already been duplicated on a fresh crystal sleeve tucked inside Irulan's loose sleeve-fold.",
                        "next": "b2_a01_e07",
                    },
                ],
            },
            {
                "text": "Ask Irulan why a Corrino princess preserves the ravings of a man who mocked her own father.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A brief glint of respect warms Irulan's cool eyes; she answers that Shaddam's daughter knows the exact smell of an empire rotting behind painted triumphs.",
                        "next": "b2_a01_e07",
                    },
                    {
                        "text": "Her posture freezes into Bene Gesserit marble, rebuking your taunt with a reminder that you keep her as a gilded ghost while Chani holds every true chamber of the Keep.",
                        "next": "b2_a01_e08",
                    },
                    {
                        "text": "Your sharp probe triggers a micro-dilation in her pupils—not anger for Shaddam, but silent dread that you might ask who funded Bronso's printing presses on Ix.",
                        "next": "b2_a01_e06",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop your register half an octave and command Irulan to name who delivered Bronso's uncut reel.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "The calibrated harmonic slips beneath her Sisterhood conditioning before she can brace; a Guild courier's dockside code leaves her lips, and she stares at you in pale shock.",
                        "next": "b2_a01_e07",
                    },
                    {
                        "text": "Irulan bites the inside of her cheek to snap free of the compulsion, trembling with quiet fury as she warns that using Voice on your own consort breeds enemies inside your walls.",
                        "next": "b2_a01_e06",
                    },
                    {
                        "text": "Her coerced syllable dies half-formed—not from resistance, but because a deeper Bene Gesserit block snaps shut in her throat, proving Reverend Mother Mohiam recently reinforced her silence.",
                        "next": "b2_a01_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e04",
        "title": "Usul in the Hall of Gold",
        "prose": (
            "Before the morning petitioners flood the Grand Reception Hall, its soaring obsidian arches echo like an empty canyon hollowed from black ice. "
            "Your emerald-veined throne sits ten meters above the polished floor—engineered by court architects so every human entering through the bronze doors shrinks to the stature of an ant. "
            "Chani waits beside the lowest step in plain desert linen, fingering the ceremonial gold braid sewn onto your cuff where a stillsuit catchpocket seal once sat."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Step down from the dais and swear to Chani that the throne is only armor worn against the Jihad.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani presses her forehead briefly against your collarbone, drinking the quiet truth of your voice while whispering that armor worn for twelve winters eventually grows straight into the ribs.",
                        "next": "b2_a01_e08",
                    },
                    {
                        "text": "She pulls back a pace and glances up at the towering emerald seat, replying sharply that the man who fears removing his armor has already surrendered to the men who forged it.",
                        "next": "b2_a01_e09",
                    },
                    {
                        "text": "Even as Chani accepts your embrace, you catch Stilgar watching from the colonnade with troubled awe—he no longer sees a Naib comforting his woman, only a deity stooping to touch mortal clay.",
                        "next": "b2_a01_e07",
                    },
                ],
            },
            {
                "text": "Explain calmly that smallness before the Landsraad would invite a second, bloodier civil war.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani listens with the hard pragmatism of Liet-Kynes's daughter, conceding reluctantly that hungry Great Houses respect only a cliff-wall too steep for their claws to climb.",
                        "next": "b2_a01_e09",
                    },
                    {
                        "text": "Her desert eyes flash with sudden grief as she tells you that you now speak with Princess Irulan's cadence, measuring love and honor in cold imperial terror.",
                        "next": "b2_a01_e07",
                    },
                    {
                        "text": "Your rational defense lands cleanly, yet Chani notices your gaze drifting past her shoulder toward the unseen timeline—confirming her secret fear that you rehearse even your tenderness.",
                        "next": "b2_a01_e08",
                    },
                ],
            },
            {
                "text": "Promise Chani a quiet week back in Sietch Tabr once the next diplomatic cycle closes.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A fierce, rare smile breaks across Chani's weathered face as she speaks of cool cave air, honest spice-coffee, and sleeping where no Qizarate bell counts the hours.",
                        "next": "b2_a01_e08",
                    },
                    {
                        "text": "Chani laughs bitterly under the vault, reminding you that you made the identical promise three dust-seasons ago before Korba built another shrine atop the southern ridge.",
                        "next": "b2_a01_e09",
                    },
                    {
                        "text": "Naming Sietch Tabr calms her heart, yet a cold stab of memory warns you that returning to the caves carries a darker harvest than the sunlit exile she imagines.",
                        "next": "b2_a01_e07",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Hold back the vision of Chani's bloodline fate and look only at her living face today.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "By sheer discipline you shutter the gleaming timelines until only the warm dust-scent of Chani's hair remains, earning a breathless whisper of gratitude as she feels Usul truly return.",
                        "next": "b2_a01_e08",
                    },
                    {
                        "text": "Shutting the oracle's eye rips a jagged ache behind your temples; Chani catches your sudden wince and demands fiercely what terrible thing you refuse to let her share.",
                        "next": "b2_a01_e09",
                    },
                    {
                        "text": "In the single blind second you buy for love, a stray reflection in the obsidian pillar shows Irulan watching from the upper gallery with a vial-stain faint upon her fingertips.",
                        "next": "b2_a01_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e05",
        "title": "Statistics of Ancient Tyrants",
        "prose": (
            "\"History forgives the butcher who wears a prophet's robe until the robe itself begins to weigh heavier than the sword.\" "
            "—from Words of Muad'Dib by Princess Irulan. "
            "In the dim archival chamber you project ancient Old Terra filmbooks across the basalt wall—forgotten empires of mud and iron. "
            "You recite the dead of Hitler and Genghis Khan aloud, laughing dryly at their pitiful millions compared to your sixty-one billion. "
            "Stilgar stands rigidly beside the projector, horrified not by the slaughter of strangers, but by your blasphemy against the Fremen name."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Press the bitter comparison until Stilgar sees how fanaticism turns free Fremen into imperial executioners.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silence stretches like dry rawhide before Stilgar lowers his chin, admitting in a cracked murmur that some returning Fedaykin no longer look their own mothers in the eye.",
                        "next": "b2_a01_e10",
                    },
                    {
                        "text": "Stilgar slaps his fist against his crysknife hilt, protesting vehemently that the desert tribes fought for water and liberation rather than the cowardly madness of dead earth kings.",
                        "next": "b2_a01_e11",
                    },
                    {
                        "text": "Your harsh lesson lands deeper than intended: Stilgar realizes you despise the very devotion that sustains him, planting a quiet fracture between the Naib and his Emperor.",
                        "next": "b2_a01_e12",
                    },
                ],
            },
            {
                "text": "Soften your mockery and remind Stilgar that you shoulder the blood-debt so Fremen need not bear it alone.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Relief washes over Stilgar's scarred cheeks as he salutes with fierce loyalty, mistaking your tragic irony for the burden of a merciful Mahdi guarding his chosen tribe.",
                        "next": "b2_a01_e12",
                    },
                    {
                        "text": "From the doorway Chani watches your comforting words in stony silence, recognizing that feeding Stilgar's worship only locks the old warrior deeper into priestly obedience.",
                        "next": "b2_a01_e10",
                    },
                    {
                        "text": "Stilgar departs steadied, yet his closing remark—that Alia's temple sermons teach the exact same doctrine of sacred guilt—chills your spine with the sound of her growing power.",
                        "next": "b2_a01_e11",
                    },
                ],
            },
            {
                "text": "Shut off the Old Terra holos and compare them directly against Bronso of Ix's banned indictment.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Linking dead emperors to Bronso's contemporary critique sharpens Stilgar's political eye; he agrees to retrieve the full unedited interrogation spool from the Qizarate vault tonight.",
                        "next": "b2_a01_e11",
                    },
                    {
                        "text": "Stilgar spits on the basalt tile at Bronso's name, arguing fiercely that giving an Ixian traitor equal weight with Muad'Dib's vision invites rebellion across the garrison worlds.",
                        "next": "b2_a01_e10",
                    },
                    {
                        "text": "The juxtaposition exposes an uncomfortable symmetry: Stilgar notices that the words you quote from Bronso mirror the private warnings Chani whispers when the lamps go dark.",
                        "next": "b2_a01_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Calculate the generational decay curve of a conquering warrior caste drowned in tribute water.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You lay out three generations of hydraulic wealth rotting sietch grit into pampered nostalgia; Stilgar's eyes widen as he recognizes the exact softening already infecting young Arrakeen guards.",
                        "next": "b2_a01_e10",
                    },
                    {
                        "text": "Stilgar rejects the cold projection with proud heat, swearing that Shai-Hulud and the deep bled will always winnow weak Fremen faster than any imperial palace can spoil them.",
                        "next": "b2_a01_e12",
                    },
                    {
                        "text": "Your Mentat model yields an unintended verdict: the Jihad did not merely conquer the Imperium—it stripped Fremen identity down to a brittle museum piece awaiting a single sharp blow.",
                        "next": "b2_a01_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e06",
        "title": "The Qizarate Censors' Brazier",
        "prose": (
            "Acrid smoke curls beneath the vaulted ribs of the Lower Cloister where Korba's Qizarate missionaries feed contraband Ixian tracts into a hammered bronze brazier. "
            "Three shackled Arrakeen scribes kneel on the flagstones with ink-blackened thumbs, accused of copying Bronso of Ix's forbidden chapter on the bankruptcy of miracles. "
            "The presiding priest extends a crimson death-warrant toward your signet ring while Stilgar watches from the shadows, torn between sietch justice and temple decree."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Strike the death-warrant aside and commute the scribes' sentence to public archival service.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The bronze hall falls dead silent as the trembling scribes collapse in tears; Stilgar steps forward swiftly to unlock their irons himself, relieved to see mercy outrank priestly bloodlust.",
                        "next": "b2_a01_e11",
                    },
                    {
                        "text": "The Qizarate missionary bows stiffly while his acolytes exchange dark glances, already preparing sermons that explain your leniency as an inscrutable test before the true purge begins.",
                        "next": "b2_a01_e12",
                    },
                    {
                        "text": "As the eldest scribe rises, he presses a folded strip of spice-paper into your palm—not gratitude, but a warning that Korba copied Bronso's loudest heresy for his own secret faction.",
                        "next": "b2_a01_e13",
                    },
                ],
            },
            {
                "text": "Sign the banishment order to the southern spice mines without granting the priests a public execution.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar approves the cold compromise with a curt nod, noting that exile removes seditious pamphlets from the bazaar without giving Qizarate zealots fresh martyr blood to preach over.",
                        "next": "b2_a01_e12",
                    },
                    {
                        "text": "The chief censor scowls over the softened wax seal, protesting softly that St. Alia's temple council expects decisive fire against anyone mocking the divine lineage of Atreides.",
                        "next": "b2_a01_e11",
                    },
                    {
                        "text": "Your calculated middle course convinces the watching guards that even the Emperor now bargains timidly with Korba's bureaucracy, quietly elevating the priesthood's true shadow over the Keep.",
                        "next": "b2_a01_e13",
                    },
                ],
            },
            {
                "text": "Pluck a half-charred page from the brazier and read Bronso's indictment straight to the stunned clerics.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ash drifts from your fingertips as your calm recitation strips the mystery from forbidden ink, leaving the censors paralyzed by an Emperor unafraid to voice his own sharpest critic.",
                        "next": "b2_a01_e11",
                    },
                    {
                        "text": "Horror ripples across the robed choir; they scramble backward as though you spoke a curse, while Stilgar mutters grimly that mocking your own altar destabilizes every garrison on Dune.",
                        "next": "b2_a01_e13",
                    },
                    {
                        "text": "Reading the scorched line reveals a deliberate alteration in the local print: someone inserted a veiled taunt about Chani's barrenness that Bronso of Ix never wrote.",
                        "next": "b2_a01_e12",
                    },
                ],
            },
            {
                "text": "[VOICE] Command the presiding priest to extinguish his brazier bare-handed and confess whose gold bought the arrest.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Steel resonance hammers the cleric's spine; his fingers freeze inches above the embers as Korba's deputy blurts out a list of temple informers taking bribes from off-world Guild factors.",
                        "next": "b2_a01_e11",
                    },
                    {
                        "text": "The terrified priest obeys blindly, searing his palms before Stilgar wrenches him back—the raw display of imperial compulsion wins silence, yet turns every watching deacon's awe into cold hatred.",
                        "next": "b2_a01_e12",
                    },
                    {
                        "text": "Even under the lash of Voice, the priest's stammered confession names an unexpected patron: one of Alia's own temple scribes authorized the raid without informing either you or Stilgar.",
                        "next": "b2_a01_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e07",
        "title": "Irulan's Dual Ink",
        "prose": (
            "Behind silk-latticed screens overlooking the terraced botanical garden, Princess Irulan lays two bound manuscripts side by side on a cedar writing table. "
            "The gilded folio on the left is her published Conversations with Muad'Dib, fragrant with court praise and liturgical cadences; the black-bound ledger on the right contains raw, unsparing notes echoing Bronso of Ix's coldest doubts. "
            "She holds a bone stylus poised between them, waiting to see whether the Emperor prefers his monument or his autopsy."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Read the black private diary first and invite Irulan to sharpen its hardest paragraphs.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Surprise cracks Irulan's polished composure; for an unguarded hour you speak not as captor and consort, but as two trapped witnesses weighing the price of an unchosen crown.",
                        "next": "b2_a01_e14",
                    },
                    {
                        "text": "Irulan narrows her emerald eyes and snaps the leather cover shut, accusing you of feigning humility only to harvest the Bene Gesserit intelligence hidden inside her private margins.",
                        "next": "b2_a01_e12",
                    },
                    {
                        "text": "Leafing past the public critique, your thumb brushes a coded dietary log tucked between pages—exact lunar dates tracking Chani's meals with cold, clinical Bene Gesserit regularity.",
                        "next": "b2_a01_e13",
                    },
                ],
            },
            {
                "text": "Direct Irulan to weave subtle warnings against fanatical priesthoods into her next published chronicle.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan inclines her golden head with genuine respect for the maneuver, sketching three crisp epigraphs that will poison Qizarate arrogance across ten thousand imperial schoolrooms.",
                        "next": "b2_a01_e12",
                    },
                    {
                        "text": "She reminds you dryly that you deny her your bed and your dynasty yet still expect her pen to repair the theology your own legions loosed across the stars.",
                        "next": "b2_a01_e13",
                    },
                    {
                        "text": "Irulan agrees readily—too readily—and you catch the flicker of relief in her posture, realizing that official editorial travel grants her a clean courier channel straight back to Wallach IX.",
                        "next": "b2_a01_e14",
                    },
                ],
            },
            {
                "text": "Compare her gilded chronicle directly with the desert truth Chani knows inside Sietch Tabr.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet loyalty to Chani strips away court pretense; Irulan lowers her stylus with a tight breath, acknowledging that official histories always miss the real salt of a life.",
                        "next": "b2_a01_e13",
                    },
                    {
                        "text": "Color flares faintly along Irulan's high cheekbones as she retorts that desert concubines vanish into footnotes while dynastic chronicles decide which house survives a thousand years.",
                        "next": "b2_a01_e12",
                    },
                    {
                        "text": "Mentioning Chani's name causes Irulan's wrist to tremble one millimeter over the inkwell, betraying a guilt far sharper than simple jealousy toward a favored rival.",
                        "next": "b2_a01_e14",
                    },
                ],
            },
            {
                "text": "[MENTAT] Audit the lexical drift across Irulan's drafts to extract the hidden Sisterhood briefing embedded inside.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Syntax spacing and cadence breaks snap into an unmistakable Bene Gesserit acrostic; Irulan pales as you recite her covert Wallach IX status report verbatim without touching the cipher key.",
                        "next": "b2_a01_e13",
                    },
                    {
                        "text": "Caught off guard, Irulan retreats into cool defiance, warning that a Mentat Emperor who dissects every breath of his household will soon discover no loyalty left worth measuring.",
                        "next": "b2_a01_e14",
                    },
                    {
                        "text": "The decoded pattern carries a chill deeper than Sisterhood intrigue: the embedded timing intervals assume Paul Atreides will leave no living heir before the next solstice.",
                        "next": "b2_a01_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e08",
        "title": "The Unworn Stillsuit",
        "prose": (
            "Inside the moisture-sealed private apartments, damp mist from the palace palm gardens clings like heresy to the outer plasteel glass. "
            "On the woven sleeping rug Chani has laid your salt-scarred desert stillsuit beside the gold-embroidered Atreides robe worn for Landsraad audiences. "
            "The catchpocket tubes smell faintly of cinnamon and old sietch spice-weave. "
            "Chani kneels beside the grey fabric, looking up to ask softly whether the Emperor still remembers how to tighten his own noseplugs without a servant."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Strip off the gilded robe, seal the old stillsuit cuffs yourself, and test every thigh-pad valve.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Muscle memory takes over your fingers before thought arrives; Chani's throat tightens with fierce joy as she checks the shoulder lock and whispers the desert blessing for safe water.",
                        "next": "b2_a01_e14",
                    },
                    {
                        "text": "The aged gasket scrapes awkwardly over your softened court wrist, and Chani sighs sadly as she adjusts the strap herself, mourning how palace air dulls even a Fedaykin's hands.",
                        "next": "b2_a01_e13",
                    },
                    {
                        "text": "Reaching into the chest catchpocket, your fingers meet a dry, unfamiliar herbal packet slipped inside by someone in the household staff—silent proof that even your bedroom lacks true privacy.",
                        "next": "b2_a01_e15",
                    },
                ],
            },
            {
                "text": "Acknowledge the painful truth that the desert we loved is shrinking beneath our own greening canals.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani folds her hands across her knees, honoring your blunt honesty as Liet-Kynes's daughter who sees both the miracle of open trees and the quiet death of wild sand.",
                        "next": "b2_a01_e14",
                    },
                    {
                        "text": "She bristles at your fatalism, insisting fiercely that her father dreamed of living water without turning free Fremen into soft palace courtesans frightened of dry wind.",
                        "next": "b2_a01_e15",
                    },
                    {
                        "text": "Speaking of the dying erg softens Chani's eyes toward another silence: she touches her flat belly briefly, equating the drying of wild sand with her own unanswered prayers for a child.",
                        "next": "b2_a01_e13",
                    },
                ],
            },
            {
                "text": "Keep the imperial cloak draped over one shoulder and ask Chani to help you endure this hollow cage.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani rises and leans her cheek against your chest without reproach, swearing that as long as Usul breathes inside the gold braid, she will stand beside you against every court shark.",
                        "next": "b2_a01_e13",
                    },
                    {
                        "text": "Her hand freezes on the embroidered hawk, warning in a whisper sharp as a crysknife that asking a Fremen woman to bless a cage asks her to bury her own soul.",
                        "next": "b2_a01_e15",
                    },
                    {
                        "text": "Through the half-open doorway, you catch Princess Irulan pausing silently in the corridor before gliding away, reminding both of you that every tender gesture inside this Keep has spectators.",
                        "next": "b2_a01_e14",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the micro-crystalline dust still trapped in the heel-pumps to gauge the southern erg's moisture shift.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Rubbing the faint ochre silt between thumb and finger, you taste elevated dew-salts from the northern qanats; Chani beams with sudden pride that desert instinct still runs deeper than imperial ink.",
                        "next": "b2_a01_e14",
                    },
                    {
                        "text": "Your precise ecological reading troubles Chani more than comfort could; if humidity already stains the deep southern rim, then Shai-Hulud's domain is retreating faster than any official chart admits.",
                        "next": "b2_a01_e15",
                    },
                    {
                        "text": "Beneath the desert silt clings a trace of refined spice-perfume found nowhere in the erg—someone wore or handled your old suit recently, studying every fold of Muad'Dib's private skin.",
                        "next": "b2_a01_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e09",
        "title": "The Grand Reception Hall's Geometry",
        "prose": (
            "Afternoon light slices through crimson clerestory apertures across the Grand Reception Hall, a basalt cavern wide enough to swallow the entire ancient capital of Caladan beneath a single arch. "
            "Every column tapers inward toward your distant throne, an architectural engine calibrated to shrink approaching ambassadors into apologetic insects. "
            "Walking the echoing stone floor beside Chani, you feel the Keep's sheer tonnage pressing downward—less a fortress built to protect an Atreides than a mausoleum designed to entomb him alive."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Order the dais lowered to floor level so petitioners meet Muad'Dib eye to eye.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's eyes brighten at the stroke of desert defiance, imagining the dismay of Korba's architects when stone-cutters dismantle their precious temple of vertical intimidation.",
                        "next": "b2_a01_e14",
                    },
                    {
                        "text": "Stilgar intercepts the stonemason's summons with quiet alarm, arguing that off-world nobles will read a lowered seat not as Fremen brotherhood, but as weakness inviting knives.",
                        "next": "b2_a01_e16",
                    },
                    {
                        "text": "When masons lift the lowest basalt slab, they uncover fresh Ixian listening-filaments threaded beneath the mortar—proving your own colossal throne room has been wired against you for months.",
                        "next": "b2_a01_e15",
                    },
                ],
            },
            {
                "text": "Leave the monstrous proportions intact as a brutal lesson to every conspirator entering Arrakeen.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar nods grimly from the pillar shadow, satisfied that the Keep's stark basalt majesty keeps greedy CHOAM syndics sweating before they dare utter a single petition.",
                        "next": "b2_a01_e16",
                    },
                    {
                        "text": "Chani turns her back on the towering emerald chair, saying softly that you have begun thinking like a Corrino architect who mistakes heavy stone for lasting strength.",
                        "next": "b2_a01_e15",
                    },
                    {
                        "text": "Surveying the forced perspective from the entrance, a cold irony overtakes you: the same geometry that dwarfs ambassadors isolates the Emperor so thoroughly that he cannot read the twitch of an assassin's hand.",
                        "next": "b2_a01_e14",
                    },
                ],
            },
            {
                "text": "Trace the prescient shadow cast by the bronze doors and brace for the strange embassy approaching.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your eyes lock onto the bronze threshold where tomorrow's heavy metallic rollers will scar the floor; Chani slips her warm fingers into yours, silently steadying you against the coming storm.",
                        "next": "b2_a01_e15",
                    },
                    {
                        "text": "Chani pulls her hand away in sudden frustration, pleading with you to live in the solid air of this afternoon instead of haunting rooms already crowded with unborn ghosts.",
                        "next": "b2_a01_e14",
                    },
                    {
                        "text": "At the edge of the vision, Irulan stands beside the doors with her head tilted toward an unreadable orange haze—a blind spot hanging directly over your own audience chamber.",
                        "next": "b2_a01_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e10",
        "title": "Wounded Fedaykin at the Water Gate",
        "prose": (
            "Outside the Keep's northern Water Gate, a column of discharged Fedaykin veterans back from the rim-world campaigns leans on scarred staffs beneath the shade of imported date palms. "
            "Several wear empty pinned sleeves or scarred eye-patches from laser barrages fought in your name; ahead of them, plump Qizarate clerks stroll past open reflecting pools wasting liter after liter into the dry breeze. "
            "Stilgar stands tight-lipped beside you on the walkway, watching an old Tabr comrade spit bitter dust into the ornamental fountain."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Walk down unescorted among the maimed veterans and greet every surviving Fedaykin by sietch name.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bitter muttering breaks into hushed, fierce emotion as scarred men clasp your forearms in the old desert grip; Stilgar blinks hard against rare moisture stinging his weathered eyelids.",
                        "next": "b2_a01_e18",
                    },
                    {
                        "text": "One blind veteran refuses to drop to his knee, rasping loudly that warm handshakes will not restore the clean desert brotherhood your priests traded for gold altars.",
                        "next": "b2_a01_e17",
                    },
                    {
                        "text": "Clasping an amputated trooper's left wrist, you feel the faint tremor of suppressed fever—and hear him whisper that a veteran named Otheym down in the slums holds darker news for Usul alone.",
                        "next": "b2_a01_e19",
                    },
                ],
            },
            {
                "text": "Drain the ornamental reflecting pools immediately and turn their water allotment over to veteran sietch pensions.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cheers crack like dry thunder from the ragged line as sluice valves groan shut; Stilgar's grin cuts sharp and young again, praising an order worthy of a true desert Naib.",
                        "next": "b2_a01_e18",
                    },
                    {
                        "text": "Palace stewards scramble in flustered protest, whispering that off-world dignitaries already mock Arrakeen's austerity while Qizarate ministers glare from the upper balustrade.",
                        "next": "b2_a01_e19",
                    },
                    {
                        "text": "As the decorative basin empties, a watching veteran murmurs to his neighbor that even an Emperor's decree cannot put the water back inside the hearts of young Fremen raised soft in city stucco.",
                        "next": "b2_a01_e17",
                    },
                ],
            },
            {
                "text": "Summon Stilgar's senior Naibs tonight to hear every veteran grievance behind sealed basalt doors.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar grips his belt-rings and dispatches runners to three loyal desert sietches, relieved to pull real grievances out of priestly courts and back into honorable Naib council.",
                        "next": "b2_a01_e18",
                    },
                    {
                        "text": "Several gaunt veterans jeer quietly as you turn back toward the basalt ramparts, convinced that closed councils merely bury inconvenient heroes beneath another layer of parchment.",
                        "next": "b2_a01_e19",
                    },
                    {
                        "text": "Dispatching the council summons exposes an unsettling gap: two of your oldest Fedaykin squad leaders have been quietly reassigned to off-world tithe posts without your signature.",
                        "next": "b2_a01_e17",
                    },
                ],
            },
            {
                "text": "[VOICE] Call out across the plaza in the raw cadence of Sietch Tabr to halt the Qizarate guards shoving veterans aside.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every temple spear drops to the cobbles in instant, involuntary paralysis while the scarred Fedaykin roar in fierce pride, reminded that Muad'Dib's voice still belongs to the deep erg.",
                        "next": "b2_a01_e18",
                    },
                    {
                        "text": "The humiliated Qizarate captain slinks back with burning eyes, and Chani later cautions you quietly that publicly breaking Korba's officers drives their resentment underground where knives sharpen fastest.",
                        "next": "b2_a01_e19",
                    },
                    {
                        "text": "In the stunned hush following your command, one hooded observer at the bazaar edge fails to flinch—an off-worlder with flat metallic poise who slips effortlessly into the alley smoke.",
                        "next": "b2_a01_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e11",
        "title": "The Interrogation Transcript of Bronso",
        "prose": (
            "\"You cannot kill a true question by stopping the throat that spoke it; silence merely turns the dead man's argument into an echo everyone finishes themselves.\" "
            "—The Bronso Trial Transcript, Appendix IV. "
            "Inside a windowless vault you play the unedited shigawire recording of Bronso of Ix's final interrogation before Qizarate executioners silenced him. "
            "Bronso's voice emerges unhurried, almost gentle, dismantling the myth of the savior-emperor piece by piece. "
            "Princess Irulan listens with folded hands while Stilgar's knuckles whiten around his crysknife sheath."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Let the full unedited interrogation run to Bronso's final breath so neither Stilgar nor Irulan can hide from it.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "When the wire clicks empty, even Stilgar stands hushed by the condemned scholar's courage, while Irulan concedes softly that Bronso loved truth more cleanly than any courtier in Arrakeen.",
                        "next": "b2_a01_e19",
                    },
                    {
                        "text": "Stilgar slams his palm onto the projector switch in fierce distress, swearing that letting a dead heretic mock the Mahdi inside his own Keep corrodes every oath holding the Imperium upright.",
                        "next": "b2_a01_e18",
                    },
                    {
                        "text": "Listening past the Qizarate static reveals an overlooked murmur in the final ten seconds: Bronso addresses his interrogator as though recognizing an imperial insider standing just behind the veil.",
                        "next": "b2_a01_e20",
                    },
                ],
            },
            {
                "text": "Ask Irulan whether Bronso's critique could ever have been answered with open debate instead of a garrote.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan looks up with a flash of honest sorrow, replying that open argument requires a mortal ruler—never a living messiah whose priesthood collapses the instant he admits error.",
                        "next": "b2_a01_e19",
                    },
                    {
                        "text": "She folds her hands smoothly and deflects the question back onto your own shoulders, reminding you that no priest hanged Bronso without knowing the Lion Throne would stay silent.",
                        "next": "b2_a01_e20",
                    },
                    {
                        "text": "Her measured defense of political necessity accidentally echoes a phrasing from Bene Gesserit Wallach IX primers, confirming how tightly Sisterhood doctrine still shapes her counsel.",
                        "next": "b2_a01_e18",
                    },
                ],
            },
            {
                "text": "Order the shigawire locked in your personal chest rather than returned to Korba's temple archives.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar seals the iron coffer with your personal hawk signet, agreeing grimly that priests who hoard forbidden testimony inevitably twist it into fresh weapons against rivals.",
                        "next": "b2_a01_e18",
                    },
                    {
                        "text": "Irulan warns coolly that hoarding contraband truth inside the royal apartments only deepens Chani's suspicion that the Keep has turned into a vault of whispered ghosts.",
                        "next": "b2_a01_e20",
                    },
                    {
                        "text": "Securing the original reel reveals an archive serial mismatch—two unauthorized duplicate copies were struck on Ixian equipment inside Arrakeen before the original ever reached your vault.",
                        "next": "b2_a01_e19",
                    },
                ],
            },
            {
                "text": "[MENTAT] Isolate the background acoustics on Bronso's tape to identify the hidden witness behind the inquisitor.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Filtering out the breathing cadence exposes the wet hiss of a spice-gas rebreather and the crisp rustle of Bene Gesserit robes—proving an off-world coalition attended Bronso's final hour.",
                        "next": "b2_a01_e19",
                    },
                    {
                        "text": "Irulan freezes beside the desk as you name the Sisterhood vocal tic on the recording, snapping defensively that chasing shadows in static turns an Emperor into a suspicious tyrant.",
                        "next": "b2_a01_e18",
                    },
                    {
                        "text": "Deeper still beneath the interrogation hum lies a rhythmic whistle you have never heard in this life—a Tleilaxu mnemonic cadence calibrated to lodge inside an unsuspecting listener's nerves.",
                        "next": "b2_a01_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e12",
        "title": "Alia's Incense in the Keep",
        "prose": (
            "Sweet, dizzying spice-incense rolls down the basalt gallery ahead of fifteen-year-old St. Alia of the Knife. "
            "Pilgrims chanting beyond the outer courtyard walls call her the Womb of Heaven, and even iron-spined Stilgar drops automatically to one knee as her gold-hemmed robe whispers across the stone. "
            "Her adolescent face holds the ancient, watchful poise of ten thousand Bene Gesserit foremothers, and in her slender palm rests a sheaf of Qizarate edicts awaiting imperial ratification."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Raise Stilgar from his knee and speak to Alia strictly as a brother concerned for her sanity.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For one naked second the thousand-year mask slips and a lonely fifteen-year-old girl clings briefly to your sleeve, whispering that the crowd inside her skull grows louder every dusk.",
                        "next": "b2_a01_e20",
                    },
                    {
                        "text": "Alia's eyes flash with sharp, pre-born indignation as she reminds you that stripping away her temple aura in front of Stilgar weakens the only shield guarding your flank.",
                        "next": "b2_a01_e19",
                    },
                    {
                        "text": "Stilgar rises reluctantly, yet his shaken glance between brother and sister betrays a sudden dread—the mortal men of the desert have begun fearing Alia's quiet smile more than Shai-Hulud.",
                        "next": "b2_a01_e21",
                    },
                ],
            },
            {
                "text": "Review her temple edicts line by line and veto Korba's demand for mandatory pilgrim blood-oaths.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia taps the crossed-out parchment with wry, ancient amusement, acknowledging that Korba's vanity needs regular pruning before the Qizarate forgets whose knife carved their throne.",
                        "next": "b2_a01_e19",
                    },
                    {
                        "text": "Her jaw sets with sudden severity; she warns that restraining the temple rituals without replacing them leaves three million Arrakeen pilgrims hungry for a harsher prophet.",
                        "next": "b2_a01_e21",
                    },
                    {
                        "text": "Beneath the vetoed clause lies an innocuous customs exemption granting Guild moisture-freighters direct passage to the Temple Plaza—a conduit Alia did not realize Korba slipped beneath her seal.",
                        "next": "b2_a01_e20",
                    },
                ],
            },
            {
                "text": "Ask Alia what her own clouded prescience sees gathering around the Guild embassy.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia tilts her chin and describes the exact same swirling orange murk blinding your own sight, confirming that a Navigator's prescient screen has closed over Arrakeen's court.",
                        "next": "b2_a01_e21",
                    },
                    {
                        "text": "She laughs with eerie, layered harmony that makes Stilgar touch his water-rings, warning you not to lean on her visions when your own sight already walks on razor edges.",
                        "next": "b2_a01_e20",
                    },
                    {
                        "text": "While sharing her trance fragments, Alia slips briefly into an unfamiliar, booming masculine cadence before catching herself—a fleeting tremor of an ancestral predator testing her inner gates.",
                        "next": "b2_a01_e19",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Reach across your shared Atreides bloodline to sound the ancestral choir thronging behind Alia's eyes.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your steady inner resonance calms the babbling multitude behind her brows like cool cave water; Alia exhales shakily and whispers a heartfelt warning about an approaching Guild tank.",
                        "next": "b2_a01_e21",
                    },
                    {
                        "text": "The ancestral tide snaps back with furious static, slamming both of you against the basalt wall as Alia hisses that you must never trespass inside the locked rooms of her mind.",
                        "next": "b2_a01_e20",
                    },
                    {
                        "text": "In the brief harmonic bridge you catch a slick, gloating chuckle deep beneath her maternal memories—a terrifying Harkonnen echo waiting patiently for your sister's defenses to tire.",
                        "next": "b2_a01_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e13",
        "title": "The Dry Cradle of the Consort",
        "prose": (
            "By the amber flicker of a spice-oil lamp, Chani crushes dried desert rue and mountain sage across a stone mortar inside the inner bedchamber. "
            "Twelve years of marriage have passed without a second child since the Harkonnen raid took your firstborn Leto, and every sterile lunar cycle etches quieter grief beneath her desert tan. "
            "Outside the arched doorway, Princess Irulan's soft slippers pause for one breathless instant on the marble floor while your prescient memory whispers the fatal price of Chani's conception."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Cover Chani's herb-stained hands with yours and swear you want her living beside you more than any heir.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears shine bright and rare against Chani's water-disciplined cheeks as she leans into your shoulder, grateful that for tonight Usul values her living breath above an imperial succession table.",
                        "next": "b2_a01_e20",
                    },
                    {
                        "text": "Chani pulls her hands gently free and shakes her head with fierce Fremen pride, declaring that an Atreides without blood-heirs hands the Lion Throne straight back to Bene Gesserit schemers.",
                        "next": "b2_a01_e21",
                    },
                    {
                        "text": "Even as she melts into your tenderness, you catch the quiet grief inside your own chest—knowing that protecting her from childbirth only buys borrowed seasons against an unforgiving timeline.",
                        "next": "b2_a01_e22",
                    },
                ],
            },
            {
                "text": "Urge Chani to consult the sietch Sayyadinas in Tabr rather than palace physicians loyal to the court.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani nods eagerly at the thought of old desert healers uncorrupted by Arrakeen politics, packing her woven herb-pouch with sudden hope that clean cave air will mend her blood.",
                        "next": "b2_a01_e20",
                    },
                    {
                        "text": "She pauses over the mortar with sudden suspicion, asking why the omniscient Emperor sends his own woman to herbalists instead of admitting what his dark dreams already foretold.",
                        "next": "b2_a01_e22",
                    },
                    {
                        "text": "Mentioning palace physicians causes Irulan's shadow outside the archway to glide silently away faster than court decorum allows—a tiny betrayal confirming your consort fears an honest blood assay.",
                        "next": "b2_a01_e21",
                    },
                ],
            },
            {
                "text": "Question Chani carefully about her daily palace diet without naming your suspicion of Irulan.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani recites her simple meals of spice-bread, date paste, and evening tea with amused indulgence, unknowingly handing your Mentat memory the exact routine through which an unseen hand strikes.",
                        "next": "b2_a01_e22",
                    },
                    {
                        "text": "Her desert instincts flare instantly at your roundabout questioning; she slams the pestle down and demands why you interrogate her kitchen like a Harkonnen poison-snooper instead of speaking plainly.",
                        "next": "b2_a01_e20",
                    },
                    {
                        "text": "When Chani remarks casually that Irulan herself insists on sweetening the nightly carafe, a terrible relief fights cold anger in your throat: the poison keeps Chani alive a little longer.",
                        "next": "b2_a01_e21",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Peer into the bitter branching futures around Chani's womb to measure how long her grace remains.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The golden haze parts on two merciless paths—early barrenness or lethal birth—giving you the grim clarity to shield her remaining months without letting grief crack your composure.",
                        "next": "b2_a01_e20",
                    },
                    {
                        "text": "The vision recoils like hot iron as Chani catches the vacant, glowing void in your eyes, crying out softly that the oracle has stolen even the warmth of her bedroom.",
                        "next": "b2_a01_e22",
                    },
                    {
                        "text": "At the blurred margin of the birth-vision, one expected infant silhouette splits unexpectedly into a second shadow you cannot resolve—an impossible blind spot hiding inside your own bloodline.",
                        "next": "b2_a01_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e14",
        "title": "The Qanat Engineer's Warning",
        "prose": (
            "Across the stone drafting table in the ecological ministry, royal hydrographers unroll translucent maps glowing with emerald contour lines. "
            "Liet-Kynes's ancient dream is succeeding too swiftly: open canals, dew-collectors, and spreading date orchards push moist air southward into the deep erg every season. "
            "Stilgar leans forward beside you, frowning at the crimson boundary showing where Shai-Hulud's wild territories shrink each year—and with them, the spice beds sustaining the entire Known Universe."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Decree an inviolate deep-erg sanctuary so wild sandworms never lose their ancient breeding dunes.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar exhales a long breath of genuine relief, swearing that a Fremen world without wild Shai-Hulud would turn Arrakis into just another fat, forgettable water-planet of the Imperium.",
                        "next": "b2_a01_e21",
                    },
                    {
                        "text": "The chief hydrographer protests nervously that halting the southern qanats breaks the Mahdi's sacred promise of paradise to ten million desert tribesmen who bled for green shade.",
                        "next": "b2_a01_e23",
                    },
                    {
                        "text": "Drawing the sanctuary line uncovers a hidden Spacing Guild survey overlay tucked beneath the ministry map—off-world smugglers already chart dying worm-ranges to forecast melange price collapse.",
                        "next": "b2_a01_e22",
                    },
                ],
            },
            {
                "text": "Accelerate the northern greening belts while tightening CHOAM's imperial monopoly over every remaining spice blow.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The ministry planners bow briskly over their calculating boards, praising an imperial policy that marries visible Fremen paradise with tighter economic leverage over Guild Navigators and Landsraad houses.",
                        "next": "b2_a01_e21",
                    },
                    {
                        "text": "Stilgar steps away from the glowing contours in grim disgust, muttering that turning Shai-Hulud into a fenced cash-crop mocks the memory of Pardot and Liet-Kynes alike.",
                        "next": "b2_a01_e22",
                    },
                    {
                        "text": "Tightening the spice choke-point achieves immediate leverage, yet Chani later warns you that starving the Guild only drives terrified Navigators into desperate secret alliances with Bene Tleilax.",
                        "next": "b2_a01_e23",
                    },
                ],
            },
            {
                "text": "Invite Chani into the drafting chamber to judge her father's legacy against the Empire's survival.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani traces her father's old elevation marks with quiet reverence, proposing a balanced wind-trap rhythm that honors living water while sparing the deepest worm-ergs from careless greed.",
                        "next": "b2_a01_e23",
                    },
                    {
                        "text": "Court engineers stiffen resentfully as an unlettered desert concubine corrects their irrigation curves, whispering afterward that the Emperor lets private sentiment govern planetary hydrology.",
                        "next": "b2_a01_e22",
                    },
                    {
                        "text": "Bending close to the water-table ledger, Chani spots an unaccounted moisture diversion feeding a sealed private vault near the spaceport—an artificial chamber pressurized for an incoming Guild tank.",
                        "next": "b2_a01_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e15",
        "title": "The Throne of Iron Sight",
        "prose": (
            "At the summit of the Keep's highest spire, twilight burns violet across the Shield Wall while raw melange incense curls from a brass tripod beside your divan. "
            "You let prescience flood your optic nerves and feel time harden instantly into riveted bronze rails: every footstep, every sentence, every tremor of Chani's breathing already scripted before flesh performs it. "
            "Chani sits quietly by the embrasure watching you shiver inside an unblinking trance that turns foresight itself into the cruelest prison ever built."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Snuff the spice tripod immediately and choose one small, unscripted hour of blind human uncertainty.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The suffocating amber smoke clears from the spire; Chani lets out a trembling laugh of relief and pours plain cold water for two mortals who briefly do not know tomorrow.",
                        "next": "b2_a01_e24",
                    },
                    {
                        "text": "Closing the inner eye brings no true peace—your conditioned Mentat nerves twitch at every corridor footstep, reminding Chani how deeply the fear of surprise now owns you.",
                        "next": "b2_a01_e22",
                    },
                    {
                        "text": "In the quiet darkness after the embers die, Alia knocks once at the stair door to report that a fresh prescient shadow has just landed at Arrakeen spaceport.",
                        "next": "b2_a01_e23",
                    },
                ],
            },
            {
                "text": "Hold the trance steady and map the narrowest channel that prevents a second, wilder Jihad.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your iron focus threads a knife-thin ridge between galactic bloodbath and dynastic collapse, leaving you exhausted yet convinced that self-imprisonment still spares billions of uncounted lives.",
                        "next": "b2_a01_e24",
                    },
                    {
                        "text": "Chani rises in silent anguish and walks to the outer ledge, unable to bear watching the boy she loved turn himself into a cold brass astrolabe measuring dead planets.",
                        "next": "b2_a01_e23",
                    },
                    {
                        "text": "Following the restraint corridor reveals an eerie price: the only trajectory that starves the Jihad requires Muad'Dib himself to lose every earthly thing his hands still cling to.",
                        "next": "b2_a01_e22",
                    },
                ],
            },
            {
                "text": "Confide honestly to Chani that prescience does not grant freedom—it locks the prophet into acting out his own trap.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani kneels beside the divan and clasps your cold fingers in hers, weeping quietly not from pity, but from fierce comprehension of the cage you hid behind imperial marble.",
                        "next": "b2_a01_e23",
                    },
                    {
                        "text": "Your confession shakes her desert certainty; she insists fiercely that a true Fremen always cuts the snare with his crysknife instead of walking meekly where an oracle points.",
                        "next": "b2_a01_e24",
                    },
                    {
                        "text": "Speaking the paradox aloud brings a sudden, dizzying realization: if an enemy brings a blind spot into your court, that very danger might also be the only door out of stagnation.",
                        "next": "b2_a01_e22",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Push past the safe near-term veil to glimpse the monstrous millennial track waiting beyond your reign.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "For three blinding heartbeats you behold an inhuman, sand-armored tyranny spanning three millennia to inoculate mankind against extinction—and recoil knowing your own mortal soul lacks the cruelty to wear it.",
                        "next": "b2_a01_e24",
                    },
                    {
                        "text": "Cold sweat drenches your tunic as the sheer scale of the Secher Nbiw breaks your breathing; Chani cries out for guards while you wave them fiercely back from the abyss.",
                        "next": "b2_a01_e22",
                    },
                    {
                        "text": "Dropping back into the present twilight, you recognize a terrifying truth: the enemies now converging on Arrakeen think they hunt a tyrant, unaware they are merely nudging a far stranger seed awake.",
                        "next": "b2_a01_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e16",
        "title": "Irulan's Bargain at the Balcony",
        "prose": (
            "Twin moons frost the basalt battlements as Princess Irulan intercepts you alone on the wind-scoured western balcony. "
            "No clerks hover in the shadows; her royal cloak whips crisp against the night chill while she states her terms with surgical Bene Gesserit poise. "
            "She reminds you that her father's bloodline legitimizes the Lion Throne before the Landsraad, and asks plainly whether you will finally give her the dynastic child she was promised—or force her to seek another guarantor."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Refuse her bed firmly while offering her full imperial patronage as historian and royal counselor.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan absorbs the refusal without losing one hair of dignity, conceding quietly that clear honesty stings cleaner than the polite imperial evasion you offered for twelve empty winters.",
                        "next": "b2_a01_e23",
                    },
                    {
                        "text": "Her eyes flash glacial green in the moonlight as she replies that gilded inkwells cannot warm a childless womb or quiet Reverend Mother Mohiam's furious dispatches from Wallach IX.",
                        "next": "b2_a01_e17",
                    },
                    {
                        "text": "Turning back toward the lighted arch, Irulan murmurs that a woman denied her husband's seed must guard her own survival—confirming she has already moved from petitions to covert action.",
                        "next": "b2_a01_e24",
                    },
                ],
            },
            {
                "text": "Warn Irulan bluntly that any child she bears by another man will cost her conspirators their heads.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The cold political calculus registers across Irulan's disciplined features; she bows her golden head, acknowledging that no House in the Landsraad dares openly challenge Atreides steel yet.",
                        "next": "b2_a01_e24",
                    },
                    {
                        "text": "Irulan answers with brittle, razor-thin defiance, noting that threatening a Corrino princess proves your fear of the Sisterhood's breeding ledger runs deeper than your boasted omniscience.",
                        "next": "b2_a01_e23",
                    },
                    {
                        "text": "Your harsh threat accidentally tips your hand: Irulan realizes you expect conventional palace adultery rather than a deeper conspiracy shielding itself behind Guild Navigator silence.",
                        "next": "b2_a01_e17",
                    },
                ],
            },
            {
                "text": "Speak gently of Lady Jessica's defiance on Caladan, inviting Irulan to break free of Wallach IX's leash.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For one startled heartbeat Irulan's icy armor softens; invoking your mother's rebellion touches a buried hunger in Shaddam's daughter to become more than a Sisterhood brood-pawn.",
                        "next": "b2_a01_e23",
                    },
                    {
                        "text": "She laughs softly and shakes her head, reminding you that Jessica rebelled for a Duke who loved her completely—whereas you offer Irulan neither throne-bed nor trust.",
                        "next": "b2_a01_e24",
                    },
                    {
                        "text": "Mentioning Jessica causes Irulan's gaze to flicker toward the darkened spaceport beacon, betraying dread that Mohiam's wrath will fall on her before she can ever choose her own conscience.",
                        "next": "b2_a01_e17",
                    },
                ],
            },
            {
                "text": "[VOICE] Lock onto the hollow cadence beneath Irulan's pride and demand what Wallach IX promised in return for Chani's bloodline.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your calibrated whisper bypasses her defensive training cleanly; Irulan gasps and grips the stone rail, blurting out that the Sisterhood only seeks to keep the Atreides genes out of wild hands.",
                        "next": "b2_a01_e23",
                    },
                    {
                        "text": "Irulan wrenches her shoulder away from the compulsion, eyes blazing with humiliated fury as she swears that your mother's art turned against a trapped wife will haunt this Keep.",
                        "next": "b2_a01_e17",
                    },
                    {
                        "text": "Even broken open by Voice, Irulan's choked half-sentence betrays genuine shock—she realizes you know nothing yet of the strange Tleilaxu companion sailing into Arrakeen orbit tonight.",
                        "next": "b2_a01_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e17",
        "title": "The Blind Spot in the Spice Haze",
        "prose": (
            "\"Where two oracles stare into the same glass, neither sees the other's knife; there is only gray smoke where certainty used to stand.\" "
            "—The Dune Messiah, Private Journals. "
            "Alone over the Keep's star-table before midnight, you reach effortlessly for tomorrow's diplomatic threads—and slam into a smooth, unreadable smudge blanketing the inner palace. "
            "No ordinary assassin can hide from Muad'Dib's sight; only another prescient mind can cast such opaque fog, pointing straight toward a Spacing Guild Navigator stepping onto Arrakis."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Treat the opaque void as an immediate weapon warning and double Stilgar's Fedaykin watch on every corridor.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar mobilizes his grizzled desert guards within minutes, sealing every air-shaft and service arch so that whatever enters behind the Navigator's haze meets sharpened Fremen steel.",
                        "next": "b2_a02_e01",
                    },
                    {
                        "text": "The sudden lockdown sends nervous whispers racing through the court quarters, alerting hidden agents inside your household that Muad'Dib has already detected their prescient cloak.",
                        "next": "b2_a02_e02",
                    },
                    {
                        "text": "Doubling the guards secures the outer gates cleanly, yet leaves a glaring irony untouched: the fog centers not outside the walls, but around a meeting already scheduled inside your hall.",
                        "next": "b2_a02_e03",
                    },
                ],
            },
            {
                "text": "Welcome the terrifying blankness as a rare window where chance might finally crack your iron script.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A strange, fierce exhilaration steadies your pulse for the first time in twelve years—finally facing an unscripted horizon where choice carries the sharp weight of genuine risk.",
                        "next": "b2_a02_e02",
                    },
                    {
                        "text": "Stilgar stares at your quiet smile in baffled alarm, unable to fathom why the Emperor greets a Guild stealth screen as though a long-awaited friend just knocked at the gate.",
                        "next": "b2_a02_e03",
                    },
                    {
                        "text": "Embracing uncertainty frees your breath, yet a cold Mentat whisper warns that enemies who hire a Guild Navigator to blind an oracle do not come merely to talk philosophy.",
                        "next": "b2_a02_e01",
                    },
                ],
            },
            {
                "text": "Trace the edges around the fog using pure Mentat deduction instead of raw spice vision.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mapping every visible ripple ringing the silent core exposes its exact geometry: four distinct political powers—Guild, Sisterhood, Bene Tleilax, and a court insider—meet inside that single blind halo.",
                        "next": "b2_a02_e01",
                    },
                    {
                        "text": "The cold analytical sweep catches three shipping anomalies but misses the emotional vector, tempting you to underestimate how desperately an immortal Guild Steersman fears losing spice.",
                        "next": "b2_a02_e03",
                    },
                    {
                        "text": "Your perimeter equations identify a single missing name on the landing roster: a Guild Ambassador calling himself Edric whose tank already sits in orbital descent above Arrakeen.",
                        "next": "b2_a02_e02",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Strike the rim of the Navigator's veil directly with full Atreides oracle force to read who stands beside him.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Golden lightning tears a razor hairline across the orange murk—long enough to glimpse Reverend Mother Mohiam's hood, a shifting Tleilaxu face, and a pair of gleaming steel eyes.",
                        "next": "b2_a02_e01",
                    },
                    {
                        "text": "The colliding prescient fields detonate in blinding white static behind your skull, dropping you to one knee beside the star-table while alerting the Navigator that you felt his wake.",
                        "next": "b2_a02_e02",
                    },
                    {
                        "text": "Through the shuddering seam you catch an even sharper shock: Princess Irulan sits quietly at the conspirators' table, not out of hatred for Paul, but terror for her own lost throne.",
                        "next": "b2_a02_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e18",
        "title": "Stilgar's Council of Naibs",
        "prose": (
            "Deep beneath the Keep's basalt foundations, Stilgar convenes three gray-bearded desert Naibs around a low brass spice-coffee urn—no Qizarate banners, no court transcribers. "
            "The weathered chieftains speak bluntly in old Chakobsa: priests now tax sietch water-caches for golden spires, young Fremen abandon stillsuits for perfumed silks, and veteran Fedaykin mutter that Muad'Dib listens only to off-world clerks. "
            "Stilgar meets your gaze steadily, asking whether the Emperor still remembers how a Naib keeps faith with his tribe."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Pour the bitter spice-coffee yourself and revoke every Qizarate water-tax levied against the deep sietches.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Knuckles rap hard against the basalt floor in fierce desert approval; the three elders drink beside you as brothers, swearing their blades will stand fast when off-world vipers strike.",
                        "next": "b2_a02_e02",
                    },
                    {
                        "text": "One scarred Naib accepts his cup with narrowed eyes, warning bluntly that revoking one tax means nothing while Korba's missionaries still run the pilgrim courts above their heads.",
                        "next": "b2_a02_e03",
                    },
                    {
                        "text": "While the elders toast the restoration of sietch law, Stilgar quietly passes you a wax-sealed note from an unnamed Fedaykin captain reporting strange Tleilaxu buyers prowling Arrakeen's old quarter.",
                        "next": "b2_a02_e04",
                    },
                ],
            },
            {
                "text": "Remind the Naibs gravely that the Imperium spans a million worlds and cannot be ruled solely by desert custom.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar bows his graying head in heavy, disciplined acceptance, steadying the impatient elders by reminding them that governing star-lanes demands harsh compromises unknown in Sietch Tabr.",
                        "next": "b2_a02_e03",
                    },
                    {
                        "text": "The eldest chieftain sets his untouched cup upon the stone and rises stiffly, remarking that the boy who killed Jamis for water-honor would never have spoken like a CHOAM accountant.",
                        "next": "b2_a02_e04",
                    },
                    {
                        "text": "Your cool statecraft silences open dissent around the urn, yet Chani later tells you that two of those Naibs rode straight back into the erg muttering of betrayal.",
                        "next": "b2_a02_e02",
                    },
                ],
            },
            {
                "text": "Warn the council openly that an off-world coalition approaches Arrakeen and challenge them to hold the line.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Common peril strips away petty resentment like a Coriolis gale; every crysknife guard clicks softly in unison as the Naibs vow to purge Arrakeen's alleys of Guild and Tleilaxu spies.",
                        "next": "b2_a02_e02",
                    },
                    {
                        "text": "The desert chieftains trade skeptical glances, asking why the prophet who shattered Emperor Shaddam's Sardaukar suddenly fears a floating Guild fish and a handful of pale merchants.",
                        "next": "b2_a02_e04",
                    },
                    {
                        "text": "Naming the off-world threat sparks an unexpected confession from the youngest Naib: his own water-clerks recently accepted Guild bribes to misfile transit cargo arriving from Wallach IX.",
                        "next": "b2_a02_e03",
                    },
                ],
            },
            {
                "text": "[VOICE] Bind the council room with the stark, low authority of Muad'Dib at Cave of Ridges before faction fractures the tribe.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "The ancient war-leader resonance sweeps through the cellar stone; every elder bows low with glistening eyes, unified once more under the unquestioned discipline that broke the Shield Wall.",
                        "next": "b2_a02_e02",
                    },
                    {
                        "text": "The elders obey immediately, yet Stilgar catches the faint Bene Gesserit harmonic beneath your desert accent—reminding him painfully that even Usul now wields witch-craft over old friends.",
                        "next": "b2_a02_e03",
                    },
                    {
                        "text": "Compelled into blunt honesty, one chieftain lets slip a dangerous rumor already circling the southern erg: dissatisfied Fedaykin veterans are whispering that Alia's temple listens better than the Keep.",
                        "next": "b2_a02_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e19",
        "title": "Encrypted Dispatch from Wallach IX",
        "prose": (
            "On your black-glass cipher desk lies an intercepted Spacing Guild courier cylinder lifted from Princess Irulan's household steward an hour before midnight. "
            "Inside curl three micro-dots etched in Reverend Mother Gaius Helen Mohiam's crisp Wallach IX script, paired with an unlisted Bene Tleilax cargo manifest clearing Arrakeen orbital customs under diplomatic immunity. "
            "Irulan stands across the lamp-lit table in poised silence, neither denying the seal nor offering a single syllable of defense until you choose how to break the lock."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Place the unbroken Wallach IX cipher before Irulan and invite her to confess her role freely.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your restraint disarms her practiced armor; Irulan admits quietly that Mohiam pressed her for court intelligence, while swearing she never consented to any blade aimed at your life.",
                        "next": "b2_a02_e03",
                    },
                    {
                        "text": "Irulan folds her palms smoothly over the cylinder and counters with cool disdain, insisting that a consort kept as an ornament breaks no law by reading letters from her own school.",
                        "next": "b2_a02_e04",
                    },
                    {
                        "text": "Watching her eyes skim the Tleilaxu annex reveals an unmistakable flicker of genuine terror—whatever cargo sails down from orbit tonight exceeds anything Mohiam promised her in writing.",
                        "next": "b2_a02_e05",
                    },
                ],
            },
            {
                "text": "Arrest Irulan's steward silently and feed false Atreides vulnerability data back along the Sisterhood channel.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan pales as she grasps the cold elegance of your counter-stroke, realizing her secret corridor to Wallach IX has just become an imperial snare drawing her own allies closer.",
                        "next": "b2_a02_e04",
                    },
                    {
                        "text": "She lifts her chin and warns softly that Reverend Mother Mohiam reads forged cadences like smeared ink—playing clever games with the Sisterhood will only accelerate their endgame.",
                        "next": "b2_a02_e05",
                    },
                    {
                        "text": "Reviewing the steward's ledger uncovers an unexpected second addressee: identical courier chimes were routed straight into Korba's Qizarate accounting house twice within the past month.",
                        "next": "b2_a02_e03",
                    },
                ],
            },
            {
                "text": "Confront Irulan over the Tleilaxu transit manifest and demand to know what abomination rides inside their hold.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shock cracks Irulan's composure clean through; she whispers bitterly that she begged the others never to unleash a Tleilaxu weapon inside the Keep, confirming the coalition is already fraying.",
                        "next": "b2_a02_e05",
                    },
                    {
                        "text": "She regains her glacial control in two breaths and refuses to utter a single word, daring you to execute Emperor Shaddam's daughter and watch the Landsraad rise in flames.",
                        "next": "b2_a02_e03",
                    },
                    {
                        "text": "Even through her refusal, the faint tremor along her jaw betrays an aching guilt: the Tleilaxu gift was tailored specifically to wound an old, unhealed scar inside Paul Atreides's heart.",
                        "next": "b2_a02_e04",
                    },
                ],
            },
            {
                "text": "[MENTAT] Reconstruct the burned outer seal and decode Mohiam's triple-layered Sisterhood battle-language in seconds.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Micro-dot spacing and archaic Galach verb roots yield the entire conspiracy architecture: Wallach IX, Guild Ambassador Edric, and a Tleilaxu Face Dancer have already sealed their pact against your throne.",
                        "next": "b2_a02_e03",
                    },
                    {
                        "text": "Irulan stares across the desk in cold dread as you recite Mohiam's private directives aloud, whispering that a Mentat who reads every thought leaves his captives nothing left to lose.",
                        "next": "b2_a02_e04",
                    },
                    {
                        "text": "The final decoded line hits harder than any assassin's blade: Mohiam explicitly instructs Irulan to keep Chani barren at all costs until the Atreides dynasty can be salvaged on Sisterhood terms.",
                        "next": "b2_a02_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e20",
        "title": "Chani's Midnight Vigil",
        "prose": (
            "Deep bronze bells across Arrakeen toll the midnight liturgical hour to Muad'Dib, their brazen echoes vibrating even through the Keep's meter-thick basalt walls. "
            "Inside your quiet apartment, Chani refuses the silk-draped imperial divan and sits cross-legged on woven Tabr matting beside a single clay water-flask. "
            "She lifts her face to yours in the dim glow and says softly that the Emperor wears your face like a death-mask while Usul slowly starves behind polished stone."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Kneel beside Chani on the woven desert matting and share water from the clay flask without a word of empire.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The clay rim tastes of honest earth and old sietch silence; Chani rests her cheek against your hand, feeling the stiff imperial mask fall away until only Usul breathes beside her.",
                        "next": "b2_a02_e04",
                    },
                    {
                        "text": "Even sitting on the rough weave, a courier bell chimes beyond the outer lock and pulls your gaze toward the door—proving Chani's sorrowful point before either of you speaks.",
                        "next": "b2_a02_e05",
                    },
                    {
                        "text": "Drinking quietly beside her brings a piercing clarity: Chani already senses that tomorrow's foreign embassies mark the beginning of the end for the quiet years you stole together.",
                        "next": "b2_a02_e06",
                    },
                ],
            },
            {
                "text": "Tell Chani that if you abandon the throne tonight, Korba's priesthood will drown the stars in worse fire.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani lowers her eyes to the woven pattern, honoring the terrible logic binding you to the chair while whispering that she will fight beside you even inside a tomb.",
                        "next": "b2_a02_e05",
                    },
                    {
                        "text": "Her chin comes up sharp as flint as she tells you that a man who stays prisoner to save the galaxy eventually forgets what living human warmth feels like.",
                        "next": "b2_a02_e06",
                    },
                    {
                        "text": "Speaking Korba's name reminds Chani of something Stilgar muttered earlier: the temple priests already stockpile ceremonial scrolls celebrating your martyrdom before a single enemy blade has even struck.",
                        "next": "b2_a02_e04",
                    },
                ],
            },
            {
                "text": "Ask Chani to walk the deep desert with you again—away from basalt keeps, thrones, and bronze bells.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Wild longing lights Chani's blue-within-blue gaze as she whispers of open sand beneath two moons, swearing she would trade every gold dome in Arrakeen for one clean night in the erg.",
                        "next": "b2_a02_e06",
                    },
                    {
                        "text": "She touches your cheek with aching tenderness and shakes her head, knowing too well that the desert only takes back a blind man or a corpse once the Mahdi wears a crown.",
                        "next": "b2_a02_e04",
                    },
                    {
                        "text": "Your wistful plea echoes with eerie prescient gravity across the silent room—a shadow of the solitary walk into Shai-Hulud's dunes already waiting at the far edge of your reign.",
                        "next": "b2_a02_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e21",
        "title": "The Guild Envoy's Request for Humidity",
        "prose": (
            "Before first light, flustered port-master clerks deliver an unprecedented protocol demand sealed with the golden infinity-loop of the Spacing Guild. "
            "Ambassador Edric, a third-stage Guild Navigator, demands permission to roll a sealed plasteel tank flooded with pressurized orange melange gas straight into your Grand Reception Hall. "
            "Princess Irulan watches coolly from the map table as you weigh admitting an alien oracle whose mere presence blinds your sight inside your own basalt stronghold."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Grant Edric's tank full entry under tight Fremen guard so you can watch the Navigator's fear up close.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar stations picked Fedaykin along the basalt ramp while port clerks rush to clear the bronze tracks, letting the Guild see that Muad'Dib does not flinch from a floating fish.",
                        "next": "b2_a02_e05",
                    },
                    {
                        "text": "Veteran guards murmur uneasily as maintenance crews lay heavy bronze rollers across sacred floor-tiles, convinced you invite an unclean off-world sorcerer straight into the heart of Dune.",
                        "next": "b2_a02_e06",
                    },
                    {
                        "text": "As you sign the admission seal, Irulan lets out an infinitesimal breath of relief—confirming that Edric's arrival carries a crucial hidden cue for the conspiracy inside your palace.",
                        "next": "b2_a02_e07",
                    },
                ],
            },
            {
                "text": "Force the Guild Ambassador to wait in the scorching dry air of the outer spaceport until he states his full cargo.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your icy delay rattles the Guild delegation immediately; frantic port dispatches beg for pressurized climate relief, reminding every watching House who still holds the spice tap in one hand.",
                        "next": "b2_a02_e06",
                    },
                    {
                        "text": "Irulan observes smoothly that humiliating a Steersman publicly risks wild CHOAM freight surcharges across twelve imperial sectors before your own legions can resupply their desert garrisons.",
                        "next": "b2_a02_e07",
                    },
                    {
                        "text": "Holding Edric at the tarmac exposes an unplanned detail in his retinue manifest: a second diplomatic pod listed under Bene Tleilax registry detaches quietly toward the Keep's guest wing.",
                        "next": "b2_a02_e05",
                    },
                ],
            },
            {
                "text": "Inspect the tank's spice-gas filtration specs personally to ensure no concealed weapon rides beneath Edric's fins.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your security engineers strip the tank's external manifold specs down to the last gasket, verifying no atomic needle or hunter-seeker hides inside the amber carriage frame.",
                        "next": "b2_a02_e07",
                    },
                    {
                        "text": "Guild technical attachés erupt in brittle diplomatic protest along the basalt gallery, accusing House Atreides of treating neutral interstellar navigators like captured Harkonnen smugglers hauled in chains.",
                        "next": "b2_a02_e05",
                    },
                    {
                        "text": "Checking the purity valves reveals why Edric needs such dense orange fog: the saturation is double normal respiration levels—deliberately calibrated to widen his prescient blind spot across your entire throne room.",
                        "next": "b2_a02_e06",
                    },
                ],
            },
            {
                "text": "[MENTAT] Compute Edric's orbital burn-mass and spice consumption to deduce what hidden companion rode down in his shadow.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Ballistic mass deficits snap cleanly into focus: Edric's lighter carried eighty-four unexplained kilograms inside a dampened life-capsule—someone flesh-and-blood shielded beneath the Navigator's prescient screen.",
                        "next": "b2_a02_e05",
                    },
                    {
                        "text": "Irulan steps swiftly aside as your cold calculations trace the hidden passenger's weight, warning crisply that guessing ghosts from freight bills only feeds court hysteria before dawn.",
                        "next": "b2_a02_e06",
                    },
                    {
                        "text": "Checking the biometric ballast ratios sends an icy jolt down your spine: the mystery passenger matches the exact height, bone density, and martial center of gravity of a dead Swordmaster.",
                        "next": "b2_a02_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e22",
        "title": "Whispers of a Bene Tleilax Gift",
        "prose": (
            "\"Never ask what the Tleilaxu want in payment for a miracle; ask instead which scar inside your memory they measured before opening their tanks.\" "
            "—On Face Dancers and Axolotl Tanks, Imperial Security Digest. "
            "Minutes before sunrise, Fedaykin intelligence scouts hurry up the basalt stairs with breathless port reports: a Tleilaxu embassy led by a gray-cloaked emissary named Scytale has disembarked unarmed. "
            "Beside him walks a silent, broad-shouldered figure with dark curled hair, a Ginaz Swordmaster's stride, and gleaming metal eyes forged by Tleilaxu artisans."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Order the spaceport cordon held back and admit the Tleilaxu gift straight to the morning audience.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Steeling your breath against the flood of Caladan boyhood memories, you choose to meet the resurrected ghost face to face in open court rather than let rumor rot your Fedaykin.",
                        "next": "b2_a02_e06",
                    },
                    {
                        "text": "Stilgar grips your elbow in rare, urgent dread, whispering that Tleilaxu gholas are unclean flesh crawled out of forbidden vats and ought to be burned on the landing tarmac.",
                        "next": "b2_a02_e07",
                    },
                    {
                        "text": "Agreeing to receive the gift seals the conspirators' first opening—yet a stubborn spark of Atreides love refuses to believe that anything wearing Duncan Idaho's bones belongs wholly to his makers.",
                        "next": "b2_a02_e08",
                    },
                ],
            },
            {
                "text": "Demand full genetic and Mentat conditioning audits before the metal-eyed stranger crosses your threshold.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your security analysts draft immediate diagnostic protocols for Mentat and Zensunni triggers, buying vital discipline against whatever psychological snare Bene Tleilax wove behind those metallic pupils.",
                        "next": "b2_a02_e07",
                    },
                    {
                        "text": "The scouts report back grimly that the Tleilaxu envoy Scytale smiles indulgently at your safeguards, claiming the ghola himself will gladly submit to any knife or question Muad'Dib prefers.",
                        "next": "b2_a02_e08",
                    },
                    {
                        "text": "Preliminary port telemetry already reveals one chilling anomaly: the resurrected man carries advanced Zensunni philosophy training alongside Mentat computation—an ideological blade sharpened specifically for an Emperor's doubts.",
                        "next": "b2_a02_e06",
                    },
                ],
            },
            {
                "text": "Send word to Alia immediately, warning her that an echo of her mother's dead guard walks Arrakeen.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia arrives at the upper gallery within moments, her ancient eyes glowing with eerie, sudden hunger as she whispers that this ghola's arrival tilts every thread of her own future.",
                        "next": "b2_a02_e08",
                    },
                    {
                        "text": "Your warning backfires softly—Alia bristles at being sheltered like a child and vows to greet the metal-eyed stranger herself before your court priests decide his fate.",
                        "next": "b2_a02_e06",
                    },
                    {
                        "text": "Seeing Alia's breath quicken at the mere description of Duncan's stride warns you that the Tleilaxu weapon may not cut only at Paul—it has already caught your sister's restless heart.",
                        "next": "b2_a02_e07",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your sight back across the bloodied stone corridor where Duncan Idaho died to test what returns today.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Memory and foresight braid like twin crysknives: you see Sardaukar blades cutting Duncan down to save your flight, and glimpse a buried spark beneath Tleilaxu steel waiting to shatter its leash.",
                        "next": "b2_a02_e06",
                    },
                    {
                        "text": "The spice haze snaps violently back from the metal-eyed silhouette, leaving only a cold ringing warning that a ghola built to destroy Muad'Dib will strike precisely when love blinds you.",
                        "next": "b2_a02_e07",
                    },
                    {
                        "text": "At the edge of that blazing echo you hear a name not yet spoken in your court—Hayt—and sense that awakening the true Duncan inside him will require an agony neither of you yet imagines.",
                        "next": "b2_a02_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e23",
        "title": "The Silent Tea Service",
        "prose": (
            "In the quiet gray hour before morning court, Princess Irulan personally carries a hammered silver tray of steaming spice-coffee into the anteroom adjoining Chani's quarters. "
            "Her Bene Gesserit composure looks flawless—until your prana-bindu trained eye catches a two-millisecond hesitation of her ringed thumb above Chani's earthen cup. "
            "Chani steps out from the inner hanging wrapped in a plain shawl, smiling politely as she reaches toward the warm handle while the unspoken secret hangs razor-thin between the three of you."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Golden_Path",
        "power": "Power_Weirding",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Intercept the cup smoothly, switch it for your own glass, and hold Irulan's gaze in dead silence.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's throat locks tight as you raise the tainted cup calmly without spilling a drop; Chani catches the icy tension instantly, her hand sliding smoothly beneath her shawl toward her crysknife.",
                        "next": "b2_a02_e07",
                    },
                    {
                        "text": "Irulan masks her panic behind polished imperial etiquette, thanking you sweetly for testing the brew's temperature while Chani frowns at the bitter court theater playing out over breakfast.",
                        "next": "b2_a02_e08",
                    },
                    {
                        "text": "The faint bitter ester brushing your palate confirms the compound instantly: not a lethal venom, but a Bene Gesserit contraceptive—raising the agonizing question of whether stopping her saves or condemns Chani.",
                        "next": "b2_a02_e01",
                    },
                ],
            },
            {
                "text": "Let Chani drink undisturbed this morning, silently accepting Irulan's cruel mercy as a shield against fatal birth.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your heart aches with silent, terrible irony as Chani sips gratefully; you guard one more living season for your beloved by permitting your political enemy's quiet sabotage to continue.",
                        "next": "b2_a02_e08",
                    },
                    {
                        "text": "Irulan reads your deliberate inaction in a heartbeat and shivers slightly—suddenly terrified of an omniscient Emperor who watches poison poured into his lover's cup without lifting a finger.",
                        "next": "b2_a02_e01",
                    },
                    {
                        "text": "As Chani sets the cup down, she remarks lightly on its faint chalky aftertaste—reminding you that desert instincts will not stay blind to Irulan's kitchen tricks for long.",
                        "next": "b2_a02_e07",
                    },
                ],
            },
            {
                "text": "Dismiss the servants and tell Chani openly to trust nothing poured outside her own Fremen hearth.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's eyes blaze with fierce desert clarity as she dumps the silver carafe cleanly into the dry stone basin, swearing that no Corrino hand will touch her food again.",
                        "next": "b2_a02_e07",
                    },
                    {
                        "text": "Irulan straightens with cold wounded pride, declaring that baseless accusations before morning audience degrade the majesty of House Atreides far worse than any rival plot.",
                        "next": "b2_a02_e01",
                    },
                    {
                        "text": "Freeing Chani from the subtle drug restores fierce trust between you—yet your prescient memory chills immediately, knowing that the fertility diet she will now begin starts the final clock ticking.",
                        "next": "b2_a02_e08",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Catch a single cooling droplet on your fingertip and neutralize its subtle Bene Gesserit chemistry inside your own blood.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Prana-bindu cellular catalysis identifies every alkaloid chain within two heartbeats; you name the exact Wallach IX contraceptive formula softly, turning Irulan chalk-white beside her silver tray.",
                        "next": "b2_a02_e07",
                    },
                    {
                        "text": "The chemical burn settles harmlessly inside your stomach, yet Irulan meets your stare with sudden reckless resolve, daring you to reveal your knowledge to Chani and face the storm that follows.",
                        "next": "b2_a02_e08",
                    },
                    {
                        "text": "Transmuting the trace reveals a startling secondary binder mixed beneath the Sisterhood tonic—an unusual Tleilaxu stabilizer proving Irulan no longer brews her secret vials alone.",
                        "next": "b2_a02_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a01_e24",
        "title": "The Doors of the Grand Hall Open",
        "prose": (
            "\"An emperor never hears the lock click shut; he hears only trumpets announcing guests who already hold the key.\" "
            "—Bronso of Ix, Last Fragment Before Execution. "
            "Ochre sunlight strikes the high crimson slits of the Grand Reception Hall as morning trumpets echo down two kilometers of black basalt. "
            "Naib Stilgar straightens his ceremonial crysknife beside your emerald dais, Chani watches steadfastly from the side alcove, and Princess Irulan takes her gilded station. "
            "Slowly, the colossal bronze doors swing wide to admit a rolling orange spice-gas tank and a broad-shouldered stranger with gleaming metal eyes."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Remain seated high on the emerald throne and meet the Guild tank with full imperial majesty.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The forced perspective of the towering hall presses down upon the approaching delegation; even Edric's webbed hands twitch nervously against the plasteel glass beneath Muad'Dib's unblinking blue gaze.",
                        "next": "b2_a02_e01",
                    },
                    {
                        "text": "Chani watches you ascend the high emerald steps with quiet sorrow, whispering to Stilgar that every meter between your boots and the floor widens the canyon around Usul's heart.",
                        "next": "b2_a02_e02",
                    },
                    {
                        "text": "From the elevated dais you see what court clerks miss: as the orange tank rolls forward, its prescient murk swallows Irulan, Scytale, and the metal-eyed ghola in one seamless cloak.",
                        "next": "b2_a02_e08",
                    },
                ],
            },
            {
                "text": "Descend the basalt stairs to greet the metal-eyed stranger on level stone as a comrade of House Atreides.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's spine straightens with fierce pride and Chani's eyes shine warmly as you step down from imperial gold, shaking the Tleilaxu envoy's careful court script before a word is spoken.",
                        "next": "b2_a02_e02",
                    },
                    {
                        "text": "Your Fedaykin guards hiss softly in alarm as you walk straight within blade-reach of an unscreened Tleilaxu creation, while Scytale bows with a sleek, calculating smile.",
                        "next": "b2_a02_e08",
                    },
                    {
                        "text": "Standing eye to metallic eye with the ghola sends a visceral tremor through your bones: his posture mirrors Duncan Idaho perfectly, yet behind the silver orbs sleeps a cold, foreign watchfulness.",
                        "next": "b2_a02_e01",
                    },
                ],
            },
            {
                "text": "Signal Stilgar to ring the diplomatic party with silent Fedaykin veterans while you address Edric first.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Twelve scarred desert fighters glide into position without a clink of armor, stripping away the Guild's ceremonial theatrics and forcing Edric to state his errand cleanly under desert eyes.",
                        "next": "b2_a02_e01",
                    },
                    {
                        "text": "Ambassador Edric emits an offended bubble-hiss through his voder speaker, protesting that surrounding a Guild Steersman with drawn crysknives insults every treaty binding the Imperium together.",
                        "next": "b2_a02_e08",
                    },
                    {
                        "text": "While your guards encircle the glowing tank, you catch Princess Irulan exchanging one razor-brief glance with Scytale—confirming that the Wallach IX conspiracy has stepped openly onto Arrakeen stone.",
                        "next": "b2_a02_e02",
                    },
                ],
            },
            {
                "text": "[VOICE] Open the audience with a single calibrated harmonic that rattles Edric's tank-glass and tests the ghola's hidden conditioning.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your resonant greeting strips the court chatter down to stunned silence; Edric recoils inside his amber soup while the metal-eyed stranger stiffens involuntarily into an old Caladan guard salute.",
                        "next": "b2_a02_e08",
                    },
                    {
                        "text": "Scytale spreads his gray sleeves smoothly to deflect the shockwave, warning in honeyed tones that testing a generous diplomatic gift with Bene Gesserit tricks betrays an Emperor's secret fear.",
                        "next": "b2_a02_e01",
                    },
                    {
                        "text": "Watching the ghola fight your vocal compulsion reveals a chilling truth: Tleilaxu masters reinforced his nerves against Voice, leaving only human memory and paradox to crack whatever trap sleeps inside him.",
                        "next": "b2_a02_e02",
                    },
                ],
            },
        ],
    },
]
