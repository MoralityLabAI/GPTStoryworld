#!/usr/bin/env python3
"""Book IV: God Emperor of Dune (13,724 AG) — Part 1 Scene Specifications.

Covers:
  - spool_b4_act1 (8 encounters): Three Thousand Five Hundred Years
  - spool_b4_act2_siona (9 encounters): The Sareer & Siona's Shield
"""

from __future__ import annotations

from typing import Any, Dict, List

PART1_SCENES: List[Dict[str, Any]] = [
    # =========================================================================
    # SPOOL: spool_b4_act1 (8 encounters)
    # =========================================================================
    {
        "enc_id": "b4_citadel_3500",
        "title": "The Citadel Above the Sareer",
        "prose": (
            "\"I am the predator whose shadow keeps the herd awake across three thousand winters.\" "
            "— The Stolen Journals, Dar-es-Balat.\n\n"
            "Three thousand five hundred years after Jacurutu, you rest seven meters long upon an Ixian "
            "Royal Cart atop the Citadel tower. Below the sheer basalt parapet lies the walled Sareer—the "
            "last dry desert left on green Rakis—ringed by the dark pines of the Forbidden Forest. Rain "
            "clouds bruise the northern horizon; even distant mist stings your sandtrout rind like caustic "
            "salt. Moneo climbs the dry stone stair with a cedar cylinder in his trembling hand, bringing "
            "word that rebels have raided your lower crypts before dawn."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Tyranny_Scattering",
        "focal_npc": "char_moneo",
        "ally_npc": "char_siona",
        "graph_x": 3500,
        "graph_y": 0,
        "options": [
            {
                "text": "Unleash the forest D-wolves to test the raiders' nerve without killing their leader.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Moneo relays your coded whistle across the tower beacons, loosing sleek forest "
                            "hounds through wet ferns. Your predator's mercy sharpens the rebels' hatred to "
                            "diamond edge while driving their boldest runner toward your waiting snare."
                        ),
                        "next": "b4_siona_wolves_raid",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your command wakes the ancient sandworm hunger beneath your gray ribcage before "
                            "Moneo reaches the parapet. Seeing your eyes film pearl-white, your majordomo "
                            "freezes on the landing, terrified the Worm will devour all restraint."
                        ),
                        "next": "b4_moneo_worm_tremor",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo obeys with stiff formality, yet suspects you staged the crypt breach "
                            "yourself. As distant wolf-bays echo across the misted treeline, you sense a "
                            "sudden smudge in your prescient gaze where one rebel flees unseen."
                        ),
                        "next": "b4_siona_wolves_raid",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Seal the crypt stairs and interrogate Moneo on how his own daughter breached them.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Moneo's shoulders bow under the unspoken accusation, his fingers whitening on "
                            "the stolen seal's broken wax. Speaking calmly of Siona's pride rather than "
                            "striking him down steadies the trembling Worm coiled beneath your ribs."
                        ),
                        "next": "b4_moneo_worm_tremor",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo flares with rare ancestral stubbornness, reminding you that Fish Speaker "
                            "wards left the forest postern unlatched. Even as you argue in the dry hall, "
                            "the pack's howls ring out beneath the ironwood canopy."
                        ),
                        "next": "b4_siona_wolves_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Your quiet question cracks Moneo's careful courtier mask; he realizes you "
                            "grieve for the child he must surrender to history. Inside the silent vault, "
                            "the Worm rolls uneasily against your human memory of love."
                        ),
                        "next": "b4_moneo_worm_tremor",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Let the stolen journal pages reach the rebels so they read your true terror.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Tyranny_Scattering",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "You lift one pink, vestigial hand to halt the perimeter alarms, letting the "
                            "ciphered pages escape into wet pine shadows. Rebels who read your confession "
                            "will hate you more intelligently than mere palace assassins ever could."
                        ),
                        "next": "b4_siona_wolves_raid",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo protests that unleashing forbidden codices risks mutiny across the Fish "
                            "Speaker garrisons of Onn. His sudden tremor triggers a hot wave of pre-human "
                            "rage along your segments, forcing you both to halt."
                        ),
                        "next": "b4_moneo_worm_tremor",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "By relinquishing control over your own written testimony, you slip outside "
                            "Moneo's bureaucratic calculus. Down in the dark timber, Siona clutches the "
                            "volume against her ribs while D-wolves close the distance behind her."
                        ),
                        "next": "b4_siona_wolves_raid",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Turn inward to the ancestral chorus and weigh this century against Kralizec's dark.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_threshold": -0.20,
                "gate_cmp": "GTE",
                "secret": True,
                "reactions": [
                    {
                        "text": (
                            "Ancient Harum stills the clamoring pharaohs and warriors inside your skull "
                            "until only cool desert clarity remains. Looking down at Moneo's lined brow, "
                            "you measure how close the three-thousand-year harvest stands to ripeness."
                        ),
                        "next": "b4_moneo_worm_tremor",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Instead of stillness, your inner multitude roars with ancient Fremen bloodlust "
                            "at the insult to your crypt. The cart shudders on its suspensors as your "
                            "signal launches the wolf pack through dripping brush."
                        ),
                        "next": "b4_siona_wolves_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Between ancestral voices and Moneo's cautious silence, you catch the rarest "
                            "music of all: a blind future humming just beyond your oracle's reach. Moneo "
                            "reads the sudden hunger in your face and stiffens."
                        ),
                        "next": "b4_moneo_worm_tremor",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_siona_wolves_raid",
        "title": "D-Wolves in the Forbidden Forest",
        "prose": (
            "Mist coils thick between ancient ironwoods as Siona Atreides sprints from the Citadel "
            "perimeter with your stolen journal pressed beneath her sodden tunic. Behind her, sleek "
            "genetically bred D-wolves pull down her two rebel companions in silent, red bursts among "
            "wet bracken. Watching through distant scout-relays and your own inner sight, you brace to "
            "track her flight toward the Idaho River—only to feel your oracle strike an opaque gray "
            "smudge. For the first time in centuries, an Atreides child slips through the net of "
            "prescience like smoke through iron bars."
        ),
        "primary_axis": "Tyranny_Scattering",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_siona",
        "ally_npc": "char_moneo",
        "graph_x": 3570,
        "graph_y": -140,
        "options": [
            {
                "text": "Call off the pack at the river edge so Siona escapes carrying her fury intact.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "A single low chime from the Citadel parapet arrests the wolves mid-leap, "
                            "letting Siona plunge across the freezing boundary ditch alive. Meanwhile a "
                            "Tleilaxu shuttle touches down in Onn bearing a fresh Duncan Idaho."
                        ),
                        "next": "b4_duncan_ghola_arrival",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Siona clears the forest wall cursing your name, leaving Fish Speaker scouts "
                            "shaken by your mercy. On the road back toward Tuono, soft Museum Fremen "
                            "gawk nervously at the bloodied wolves returning through irrigated wheat."
                        ),
                        "next": "b4_museum_fremen",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Releasing her unharmed bewilders Moneo's trackers and leaves your oracle "
                            "delightfully blind to her next sanctuary. Before dawn fades, couriers "
                            "announce that the new Ixian ambassador has entered your outer courtyard."
                        ),
                        "next": "b4_hwi_noree_embassy",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Drive Siona straight toward Tuono's villages to watch whether the people shelter her.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "The hounds herd Siona out of the timber into the damp mud alleys of Tuono, "
                            "where costumed Museum Fremen bar their doors in polite panic. Only the "
                            "oldest canal-keepers remember enough water-pride to hide a bleeding fugitive."
                        ),
                        "next": "b4_museum_fremen",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Villagers scatter at the scent of royal hounds, leaving Siona to vanish "
                            "alone into a drainage culvert. Returning to the Citadel terrace, you find "
                            "the Ixian delegation waiting beneath rain-streaked stone arches."
                        ),
                        "next": "b4_hwi_noree_embassy",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo expected you to crush the village for complicity, yet you reward its "
                            "timid silence with cold irony. In the Citadel armory, a newly delivered "
                            "Duncan ghola wakes to find this green world unrecognizable."
                        ),
                        "next": "b4_duncan_ghola_arrival",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Probe the gray blur around Siona's flight to measure Ixian interference from afar.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "gate_axis": "Prescience_Humility",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "You strain your inner eye along the tangled timelines and taste two distinct "
                            "blindnesses: Siona's living blood, and a cold metallic silence radiating from "
                            "the Ixian embassy now ascending the stone ramp to your hall."
                        ),
                        "next": "b4_hwi_noree_embassy",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The prescient void refuses to yield its contours, leaving your ancient nerves "
                            "hummed raw with unfamiliar uncertainty. Seeking an older anchor, you summon "
                            "the newly arrived Duncan ghola before his handlers can coach him."
                        ),
                        "next": "b4_duncan_ghola_arrival",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Abandoning the oracle mid-search delights something rebellious beneath your "
                            "imperial discipline. Rather than chase shadows in the dark timber, you steer "
                            "the Royal Cart down toward Tuono's waterlogged Fremen festival."
                        ),
                        "next": "b4_museum_fremen",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Send a lone unarmored Fish Speaker to recover the dead rebels' bodies with honor.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Your quiet funerary order unsettles Siona's spies more deeply than any "
                            "gallows ever could; even her enemies mourn cleanly. Waiting back at the "
                            "Citadel, the newest Duncan studies your unexpected restraint with narrowed eyes."
                        ),
                        "next": "b4_duncan_ghola_arrival",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The Fish Speaker returns through soaking ferns murmuring liturgical hymns "
                            "that turn burial into propaganda. Along the Tuono canals, Museum Fremen "
                            "echo her chant without understanding a single desert syllable."
                        ),
                        "next": "b4_museum_fremen",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Word of your strange tenderness reaches the Ixian ambassador before she even "
                            "crosses your threshold. When Hwi Noree enters the spice-scented gallery, she "
                            "looks at your monstrous hide without a flicker of revulsion."
                        ),
                        "next": "b4_hwi_noree_embassy",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_moneo_worm_tremor",
        "title": "The Twitch of the Worm",
        "prose": (
            "Inside the windowless spice vault below the Citadel, thick cinnamon dust hangs motionless "
            "in dry air. Moneo backs half a step as the gray-green scales along your dorsal ridge "
            "ripple involuntarily and a milky film creeps across your recessed blue eyes. He knows the "
            "signs better than any living soul: the pre-human Worm is rising toward consciousness, "
            "ancient, territorial, and deaf to courtly nuance. Inside your skull, Alia's mocking ghost "
            "whispers how effortlessly a god slips into a beast when rage outruns memory."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Golden_Path",
        "focal_npc": "char_moneo",
        "ally_npc": "char_alia",
        "graph_x": 3570,
        "graph_y": 140,
        "options": [
            {
                "text": "Grip the memory of Paul and Ghanima to force the Worm back beneath human speech.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "You recite Ghanima's childhood laugh inside your skull until the pearly haze "
                            "retreats from your irises and your flipper-fins relax. Relieved beyond "
                            "words, Moneo announces that the latest Duncan ghola awaits his summons."
                        ),
                        "next": "b4_duncan_ghola_arrival",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The effort leaves your segments humming with dry heat while Moneo wipes cold "
                            "sweat from his neck. To steady your mind, you order the Royal Cart rolled "
                            "out toward the damp canals of Tuono."
                        ),
                        "next": "b4_museum_fremen",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Alia's inner voice laughs as your discipline holds, noting that only a soft "
                            "mortal heart could bruise you now. Almost on cue, Moneo whispers that the "
                            "Ixian envoy Hwi Noree awaits audience upstairs."
                        ),
                        "next": "b4_hwi_noree_embassy",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Let Moneo feel the full terror of the Worm so he never mistakes you for a tame king.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "You slam your armored snout inches from Moneo's knees, filling the chamber "
                            "with furnace-dry melange breath until he drops to one knee. Properly "
                            "chastened, he leads your cart down to inspect the Tuono Museum Fremen."
                        ),
                        "next": "b4_museum_fremen",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo holds his stance without flinching, eyes wide with quiet pity rather "
                            "than panic, shattering your theatrical rage. Shamed into stillness, you turn "
                            "your attention to the Ixian ambassador waiting above."
                        ),
                        "next": "b4_hwi_noree_embassy",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "The burst of raw Shai-Hulud violence thrills your ancestral warriors while "
                            "confirming Moneo's darkest fear about your fading humanity. Minutes later, "
                            "a fresh Duncan Idaho enters smelling of Tleilaxu preservative and rebellion."
                        ),
                        "next": "b4_duncan_ghola_arrival",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Ask Moneo gently if he still remembers the spice visions of his own rebel youth.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Moneo's tight jaw softens as he recalls the fire-lit terror of his own "
                            "desert testing decades ago, dissolving the Worm's tremor between you. He "
                            "escorts you gently toward the terrace where Hwi Noree waits."
                        ),
                        "next": "b4_hwi_noree_embassy",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The question wounds Moneo instead of comforting him; he remembers too well "
                            "what serving your Golden Path cost his freedom. He bows stiffly and clears "
                            "the corridor for the new Duncan Idaho."
                        ),
                        "next": "b4_duncan_ghola_arrival",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hearing a monster speak with aching nostalgia leaves Moneo guarding his "
                            "tears behind court etiquette. Seeking fresh air beyond the vault, you roll "
                            "outward to confront the costumed Museum Fremen along the road."
                        ),
                        "next": "b4_museum_fremen",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Summon the ancient desert memory of Shai-Hulud's hunger and bind it to your will.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Ecology_Spice",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "You drink the dry fury of the old erg without letting it swallow your mind, "
                            "remembering why every canal on Rakis must someday crack to dust. First, "
                            "you will test the newest Duncan against this age."
                        ),
                        "next": "b4_duncan_ghola_arrival",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The desert instinct surges too hot, scorching your inner composure until "
                            "Moneo opens the stone shutters to clear the melange haze. Below, Tuono's "
                            "green fields mock the dying sand of Arrakis."
                        ),
                        "next": "b4_museum_fremen",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo assumes you are indulging primordial madness, unaware you are "
                            "measuring the exact hour your sandtrout must break free. Up in the sunlit "
                            "gallery, Ix's quiet emissary waits with gentle eyes."
                        ),
                        "next": "b4_hwi_noree_embassy",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_duncan_ghola_arrival",
        "title": "The Newest Duncan Idaho",
        "prose": (
            "On the black basalt floor of the Citadel stands another resurrection from the Tleilaxu "
            "axolotl tanks: black goat-hair curls, lean swordmaster wrists, and dark eyes blazing with "
            "the clean loyalty of lost Caladan. He stares at your seven-meter gray bulk and recessed "
            "human face with unconcealed revulsion. His predecessor died trying to drive a blade "
            "through your cowl; this fresh Duncan still carries Paul Muad'Dib's voice fresh in his "
            "ears and bristles at the blue-clad Fish Speaker women guarding every arched doorway."
        ),
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_duncan",
        "ally_npc": "char_moneo",
        "graph_x": 3650,
        "graph_y": -180,
        "options": [
            {
                "text": "Name him commander of the Fish Speakers to shock his old Atreides pride awake.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Duncan's jaw tightens at the bitter jest, yet his soldier's honor accepts "
                            "the baton so he can judge your legions up close. Within days he marches "
                            "beside your cart toward Onn's roaring Siaynoq."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "He flings back that women soldiers worshipping a worm make a mockery of "
                            "Duke Leto's hawk banner. Moneo moves to intervene, while your mind turns "
                            "sharply toward the twin crises waiting beyond the Citadel."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Duncan suspects the commission is a leash designed to tame him, never "
                            "guessing you prize his antique outrage above every flatterer's obedience. "
                            "You summon him to witness Siaynoq's fever firsthand."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Speak gently of Caladan's sea-wind and confess how bitterly you miss old friends.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Mentioning the salt spray of Castle Caladan melts a sliver of frost in "
                            "Duncan's eyes, reminding him a real Atreides boy still breathes inside your "
                            "scales. Even so, both Siona and Hwi now demand your verdict."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Duncan cuts you off coldly, calling nostalgia a tyrant's cheapest perfume "
                            "after slaughtering dozens of his earlier selves. Stung into imperial iron, "
                            "you bid him attend the coming feast of Siaynoq."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo watches uneasily as your mournful cadence unsettles the swordmaster's "
                            "hatred without dissolving it. Duncan leaves the hall sworn to learn what "
                            "hides behind your mask before the crossroads closes."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Challenge him to inspect the Citadel armories and judge your peace by its fruits.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Duncan strides down the quiet barracks stunned to find neither torture pits "
                            "nor slave pens, only austere libraries and female guards chanting discipline. "
                            "You invite him to judge the deeper ecstasy awaiting at Siaynoq."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The suffocating stillness of your empire disgusts Duncan more than battle "
                            "ever did; he calls your peace a manicured graveyard. Dismissing him to "
                            "brood, you confront the two storms gathering outside."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "While Moneo expects the ghola to submit once he sees the absence of war, "
                            "Duncan quietly counts exit shafts and guard rotations. His watchful silence "
                            "follows your cart into Onn's festival square."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Warn him that every previous Duncan rebelled—and that you still bought another.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Your blunt candor strikes Duncan speechless; for one electric heartbeat he "
                            "glimpses the dark comedy of a god purchasing his own executioners. He bows "
                            "sharply and steps toward the twin paths ahead."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Infuriated by your casual ledger of his dead brothers, Duncan lays his hand "
                            "on an empty scabbard until Moneo's guards close ranks. You let him march "
                            "toward Siaynoq with anger burning clean."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Duncan realizes you are neither blind to his treason nor eager to crush it, "
                            "shattering every simple script the Tleilaxu whispered in his tank. Both of "
                            "you stand now at the season's true pivot."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_museum_fremen",
        "title": "The Museum Fremen of Tuono",
        "prose": (
            "Beside the mossy irrigation ditches of Tuono Village, costumed Museum Fremen shuffle "
            "through a theatrical sandwalk for gaping off-world pilgrims. Their decorative stillsuits "
            "flap unsealed at the collar; their carved wooden crysknives have never tasted flesh; "
            "and they spill cups of cold canal water onto emerald clover while reciting garbled litanies "
            "of Shai-Hulud. Inside your ancestral memory, Stilgar's fierce shade snarls at the ruin "
            "of his proud people—while Duncan watches from the shade of a willow with quiet, sickened "
            "contempt."
        ),
        "primary_axis": "Ecology_Spice",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_duncan",
        "graph_x": 3650,
        "graph_y": 0,
        "options": [
            {
                "text": "Correct the village naib's broken desert liturgy so the old discipline survives in seed.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your voice booms across the grass in crisp Chakobsa, showing the humbled "
                            "elders how a true catchpocket seals at the heel. Stilgar's shade nods "
                            "within you as your cortege turns toward Onn's Siaynoq."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The costumed actors drop flat on the wet mud, mistaking practical desert "
                            "craft for divine wrath and memorizing your syllables like dead magic. "
                            "Weary of worship, you roll onward toward the greater crossroads."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Duncan watches in reluctant astonishment as you mourn the very Fremen "
                            "wildness your own canals drowned. Leaving the chastened villagers behind, "
                            "you steer your armored cart toward the Fish Speaker feast."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Mock their plush stillsuits aloud and tell them the desert will soon reclaim their lawns.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Pilgrims gasp as you promise that dry sand will swallow these green ditches "
                            "once your body dissolves. Duncan stares sharply at the prophecy, realizing "
                            "your own death sits at the center of the crossroads."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The villagers treat your dark warning as a festive riddle and burst into "
                            "rehearsed applause, drowning out Stilgar's silent rage inside you. You "
                            "retreat from their carnival toward the roaring plaza of Siaynoq."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Only one barefoot girl beside the sluice gate stops clapping, her eyes "
                            "suddenly wide with genuine ancestral thirst. Leaving that quiet spark "
                            "behind, you roll upward toward the season's decisive choice."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Preserve their gentle village rituals as a mercy for a people exhausted by holy war.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_threshold": 0.35,
                "gate_cmp": "LTE",
                "reactions": [
                    {
                        "text": (
                            "You grant Tuono's elders fresh water tokens and let their children splash "
                            "unscolded in the ditch; better harmless pageantry than another sixty-billion "
                            "corpse jihad. Ahead, the drums of Siaynoq summon your legions."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Stilgar's ghost rails in your memory that domesticated wolves forget how to "
                            "hunt when the winter comes, and Duncan's face hardens in quiet agreement. "
                            "Troubled, you press straight toward the twin trials ahead."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Duncan expected cruel derision from a tyrant, yet your sudden pity for soft "
                            "mortals catches him off balance. The village banners trail behind as your "
                            "cart climbs toward the incense-thick feast of Onn."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Walk the canal bank with Duncan alone and compare these actors to the old Fedaykin.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Speaking softly of Sietch Tabr's harsh water-rings bridges three millennia "
                            "between swordmaster and worm for one fragile hour. Duncan nods grimly, "
                            "sensing that Siona and Hwi now embody the era's true fault line."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Duncan snarls that you yourself destroyed the Fedaykin to replace them with "
                            "obedient Fish Speakers, refusing your shared nostalgia. You let him ride "
                            "into Siaynoq's chanting throng to test his anger."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Stilgar's remembered voice blends with Duncan's raw honesty, clarifying "
                            "what no museum can preserve: freedom survives only when forced to run "
                            "wild. You turn your gaze squarely toward the approaching crossroads."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_hwi_noree_embassy",
        "title": "Embassy from the Ixian No-Globe",
        "prose": (
            "The bronze doors of your audience hall part, and Hwi Noree enters alone across the pale "
            "travertine floor. She carries neither weapon nor diplomatic flourish—only luminous dark "
            "eyes untouched by palace terror and a quiet, listening stillness that cuts straight through "
            "three thousand years of armored solitude. At a single breath you read Ix's masterstroke: "
            "grown inside a prescience-proof no-globe from the inverted cells of your old nemesis Malky, "
            "she is a living trap forged of pure human goodness, designed to make a god weep for the "
            "flesh he surrendered."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Jihad_Restraint",
        "focal_npc": "char_hwi",
        "ally_npc": "char_guild_tleilax",
        "graph_x": 3650,
        "graph_y": 180,
        "options": [
            {
                "text": "Welcome her without court shields and confess you recognize Ix's compassionate snare.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Tears brighten Hwi's lashes—not at exposure, but at the bottomless loneliness "
                            "beneath your candor. Her unfiltered pity shakes your ancient armor as the "
                            "season's double summons draws close."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your confession alerts the Ixian observers lingering in the gallery that "
                            "their no-globe secret is already pierced. Keeping Hwi near your cart, you "
                            "lead the diplomatic train into Onn's Siaynoq."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Ix calculated you would recoil or crush their gentle weapon; instead, your "
                            "quiet gratitude bewilders their handlers while binding Hwi to your tragic "
                            "purpose. The crossroads of Siona and Hwi opens wide."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Interrogate her coldly on the Ixian no-room where she was concealed from your oracle.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Hwi answers without evasion, describing windowless silver chambers built to "
                            "hide from gods, yet grieving that fear drove her homeland to such craft. "
                            "You command her to accompany you to Siaynoq."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Even beneath harsh imperial questioning, her gentle voice refuses to break "
                            "or lie, shaming the Worm's suspicion into uneasy silence. Dismissing the "
                            "embassy, you face the gathering storm of choices."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "By pretending anger over the no-room, you mask your secret delight that Ix "
                            "is learning to blind every future prophet. You invite Hwi to witness how "
                            "desperately your legions still crave a god."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Grant Ix expanded research charters in exchange for Hwi's candid counsel at court.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "gate_axis": "Golden_Path",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "The Ixian technocrats accept your generous seal with concealed jubilation, "
                            "unaware you are subsidizing the very no-ships that will outrun empire. Hwi "
                            "stays beside your throne as the crossroads arrives."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo warns under his breath that pampering Ixian workshops weakens your "
                            "spice leverage over the Guild and Landsraad. To reassure your worried "
                            "legions, you announce your appearance at Siaynoq."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hwi senses immediately that your bargain gives Ix rope while drawing her "
                            "into your final act, yet she bows in quiet courage. Both paths of your "
                            "last season now shimmer ahead."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Show her the dry scars of your sandtrout hide so she understands what mercy costs.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_threshold": 0.25,
                "gate_cmp": "LTE",
                "reactions": [
                    {
                        "text": (
                            "Instead of flinching from the pulsing silver seams along your neck, Hwi "
                            "bows her head in silent reverence for the boy still enduring inside. Her "
                            "quiet witness accompanies you into Siaynoq's storm."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Seeing her sorrow over your ruined flesh wakes a fierce, dangerous longing "
                            "to abandon the Golden Path altogether. Rattled by your own vulnerability, "
                            "you turn quickly to the waiting crossroads."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Ixian spies watching from the balcony expected revulsion and instead record "
                            "a chilling miracle: their engineered lure truly loves the monster. You lead "
                            "her into Onn to hear the legions sing."
                        ),
                        "next": "b4_fish_speaker_siaynoq",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_fish_speaker_siaynoq",
        "title": "Siaynoq in the Festival City of Onn",
        "prose": (
            "\"I believe in the God Emperor, Who divides Himself that we may endure.\" "
            "— Fish Speaker Chant of the Tenth Year.\n\n"
            "Ten thousand blue-uniformed Fish Speakers pack the tiered stone amphitheater of Onn for "
            "Siaynoq, the decennial Feast of Sharing. As your Royal Cart glides down the cinnamon-dusted "
            "ramp, women officers press their palms to the warm brass rail, weeping in rhythmic ecstasy "
            "while chanting your name. Beneath their radiant devotion you smell the old rot of every "
            "priesthood: liturgy hardening into blind compliance. In your inner memory, Alia's bitter "
            "laugh warns how swiftly a living teacher becomes an idol's cage."
        ),
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Tyranny_Scattering",
        "focal_npc": "char_alia",
        "ally_npc": "char_moneo",
        "graph_x": 3730,
        "graph_y": 0,
        "options": [
            {
                "text": "Preach harsh irony from the cart, warning them that gods must eventually be outgrown.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Your sharp riddle hushes the ecstatic chant into bewildered thought; a few "
                            "younger commanders actually hear the freedom hidden inside your mockery. "
                            "As lanterns flicker down across Onn, the true crossroads opens."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The legions only weep harder, inscribing your warning against blind faith "
                            "straight into their sacred prayer books before the incense cools. Alia's "
                            "ghost mocks your futility as night closes over the Sareer."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo grips his baton tightly, recognizing that you are deliberately "
                            "loosening the theological mortar of your own throne. Leaving the stirred "
                            "amphitheater behind, you confront the twin gambles of your last year."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Accept their fevered sacrament and tighten Fish Speaker discipline across the Imperium.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "You raise both small hands over the sea of weeping warriors, sealing the "
                            "oath of Siaynoq until every barracks on a million worlds vibrates with one "
                            "will. Now Siona and Hwi await your turn."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "A wave of suffocating Qizarate arrogance surges up from your ancestral "
                            "past, forcing you to clench your jaw against Alia's cold triumph. You roll "
                            "out of Onn under heavy skies toward the crossroads."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "By feeding the bureaucracy's appetite for sacred uniformity, you raise the "
                            "pressure inside the cage until even loyal officers whisper of escape. "
                            "Beneath the Citadel stars, two opposing fates summon you."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Summon the quietest provincial Fish Speaker captains forward and seed decentralized civic oaths.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Tyranny_Scattering",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Bypassing the gilded high priestesses of Onn, you charge rough frontier "
                            "officers with guarding villages rather than temples. Their astonished pride "
                            "plants local steel before you face your personal reckoning."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Senior Fish Speaker matrons bristle at the slight and whisper among the "
                            "colonnades that the Divided God grows erratic in his dotage. Their unease "
                            "trails your cart back to the Sareer's rim."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo expected a show of imperial unity and instead watches you quietly "
                            "fracture your own command hierarchy from within. Returning to the dry "
                            "tower, you weigh Siona's desert against Hwi's garden."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Hush the crowd with an ancient Zensunni lament that remembers Arrakis before thrones.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Your dry desert cadence strips the cathedral glitter from Onn until ten "
                            "thousand soldiers feel wind-scoured rock beneath their boots. Quiet and "
                            "sobered, they clear the ramp as your decisive hour arrives."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Few in the vast plaza still comprehend the archaic Chakobsa vowels; they "
                            "bow anyway, turning your grief for a lost planet into another incomprehensible "
                            "hymn. You depart toward the waiting crossroads."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "The stark lament silences Alia's mocking ghost inside your blood while "
                            "drawing a single tear down Moneo's weathered cheek. Outside Onn's walls, "
                            "two very different tests now claim your final season."
                        ),
                        "next": "b4_god_emperor_crossroads",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_god_emperor_crossroads",
        "title": "The Tyrant's Double Gamble",
        "prose": (
            "Midnight cools the pale sandstone of the Sareer while two irreconcilable reckonings "
            "tighten around your throne. Down in the dry southern basin, Siona Atreides burns with "
            "rebellious hatred—the possible keystone of your three-thousand-year breeding design, "
            "untested by the true desert and still blind to why you became a monster. Up in the "
            "lantern-lit pavilion above Onn, Hwi Noree waits with quiet Ixian grace, carrying both "
            "the secret of the no-room and the unbearable ache of mortal tenderness. Which storm "
            "do you enter first?"
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_siona",
        "ally_npc": "char_hwi",
        "graph_x": 3820,
        "graph_y": 0,
        "options": [
            {
                "text": "Summon Siona to the Sareer now and forge her hatred in desert thirst and spice.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Survival precedes every gentle comfort; without an unseeable bloodline, "
                            "humanity will perish in the dark. You seal the garden gates and dispatch "
                            "Fish Speakers to bring Siona straight before your cart."
                        ),
                        "next": "b4_siona_summons",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your own longing hesitates at the edge of the dry sand, remembering the "
                            "quiet lamp burning in Hwi's courtyard. Before Siona can be seized, your "
                            "cart turns almost involuntarily toward the Ixian pavilion."
                        ),
                        "next": "b4_hwi_garden_dialogue",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hwi expects your loneliness to draw you upward, while Siona braces for "
                            "execution in the dungeons. Defying both, you order the dry desert track "
                            "cleared for Siona's fateful summons."
                        ),
                        "next": "b4_siona_summons",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Roll to Hwi Noree's pavilion to face Ix's compassionate mirror and the no-room secret.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Even a god emperor deserves one hour of unguarded truth before the river "
                            "claims him. Your suspensors whisper along the sandstone arcade toward "
                            "Hwi Noree's solitary lamp and the secrets of Ix."
                        ),
                        "next": "b4_hwi_garden_dialogue",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Halfway to the pavilion, reports arrive that Siona's rebel cell is moving "
                            "explosives along the Sareer wall. Stern necessity overrides longing as "
                            "you veer southward to summon Moneo's defiant daughter."
                        ),
                        "next": "b4_siona_summons",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Siona believes she stands alone at the heart of your schemes, unaware that "
                            "an Ixian woman's gentle questions hold the key to no-ships and the "
                            "Scattering alike. You enter Hwi's twilight garden."
                        ),
                        "next": "b4_hwi_garden_dialogue",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Test Siona's blind spot against your oracle directly, trusting uncertainty over comfort.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Tyranny_Scattering",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "The opaque veil surrounding Siona calls to your weary spirit like cool rain "
                            "that cannot burn. Stepping gladly out of certainty, you command Moneo to "
                            "deliver his fierce daughter to the Sareer."
                        ),
                        "next": "b4_siona_summons",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Yet another prescient silence beckons nearer at hand—the Ixian no-globe "
                            "that shaped Hwi Noree's mind. Drawn by that twin mystery, you roll quietly "
                            "onto the terrace where Hwi waits."
                        ),
                        "next": "b4_hwi_garden_dialogue",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo fears the meeting will end in his daughter's execution, while Siona "
                            "prays for a martyr's knife. You disappoint them both by opening the "
                            "scorching desert trial of the Golden Path."
                        ),
                        "next": "b4_siona_summons",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Seek the human stillness in Hwi's voice to measure whether the Tyrant remains whole.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Ancestral_Self",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "secret": True,
                "reactions": [
                    {
                        "text": (
                            "Before entrusting humanity's fate to sandtrout and chaos, you must prove "
                            "the Worm has not swallowed your own soul. Under Hwi's calm gaze, your "
                            "final diplomatic chessboard clicks into motion."
                        ),
                        "next": "b4_hwi_garden_dialogue",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The ancestral multitude warns that tenderness near the finish line has "
                            "undone stronger Atreides before you. Hardening your heart, you turn from "
                            "Hwi's lantern and summon Siona to the dunes."
                        ),
                        "next": "b4_siona_summons",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "By walking openly into Ix's finest emotional trap without hatred or pride, "
                            "you turn Malky's malice into an unexpected covenant. Hwi rises from her "
                            "wicker chair as your cart enters the pavilion."
                        ),
                        "next": "b4_hwi_garden_dialogue",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    # =========================================================================
    # SPOOL: spool_b4_act2_siona (9 encounters)
    # =========================================================================
    {
        "enc_id": "b4_siona_summons",
        "title": "Siona Summoned to the Cart",
        "prose": (
            "\"He did not ask whether I loved him; he asked whether my bones could survive the "
            "silence after gods.\" — The Siona Testament.\n\n"
            "Fish Speakers escort Siona onto the sun-baked apron of the Sareer in her torn forest "
            "tunic, chin lifted and dark eyes burning with pure Atreides defiance. Moneo stands ten "
            "paces aside, gray-faced with the quiet agony of a father watching his last child step "
            "into the furnace he once barely survived. You dismiss every guard beyond earshot. "
            "Ahead stretches your preserved desert—sixty leagues of raw sand, boiling heat, and the "
            "unvarnished proof of what Siona truly is."
        ),
        "primary_axis": "Tyranny_Scattering",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_siona",
        "ally_npc": "char_moneo",
        "graph_x": 3920,
        "graph_y": -420,
        "options": [
            {
                "text": "Strip her of rebel pride and march her on foot deep into the dry dunes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "You toss a battered desert stillsuit at her dusty boots and roll straight "
                            "onto the burning crest without looking back. Snarling oaths under her "
                            "breath, Siona matches your pace into the Sareer."
                        ),
                        "next": "b4_sareer_march",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Siona refuses to crawl like a penitent and demands to know why you "
                            "slaughtered her friends before speaking a word of truth. Skipping the "
                            "long march, you reach straight for the spice phial."
                        ),
                        "next": "b4_spice_essence_test",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo braces for execution and watches instead as you grant his daughter "
                            "the ancient Fremen rite of survival. Siona seals her face-flap with trembling "
                            "rage and follows your furrow across pale sand."
                        ),
                        "next": "b4_sareer_march",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Offer her raw spice essence immediately so she witnesses the coming extinction herself.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "No lecture can crack three decades of righteous youth; only the burning "
                            "blue abyss of melange can show her Kralizec. Siona takes the dark crystal "
                            "phial with fearless, furious contempt."
                        ),
                        "next": "b4_spice_essence_test",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Siona dashes the offered phial aside, swearing she will never drink a "
                            "tyrant's poison on a palace floor. Smiling grimly, you drive her out onto "
                            "the scorching erg until thirst teaches humility."
                        ),
                        "next": "b4_sareer_march",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "She suspects a Bene Gesserit conditioning drug, never imagining you are "
                            "about to share the solitary nightmare that imprisoned your soul. Under "
                            "gathering stars, the spice agony begins."
                        ),
                        "next": "b4_spice_essence_test",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Honor her defiance openly before Moneo, naming her the heir to Atreides autonomy.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Moneo gasps aloud as Siona's fiery glare flickers with startled suspicion. "
                            "Refusing cheap flattery, she dares you to prove your words out where no "
                            "palace walls shelter either worm or rebel."
                        ),
                        "next": "b4_sareer_march",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Siona spits into the dry grit, declaring she wants no inheritance soaked "
                            "in three thousand years of blood. You answer by drawing the dark spice "
                            "essence from your hidden cowl."
                        ),
                        "next": "b4_spice_essence_test",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Your unexpected praise shatters Moneo's careful distance and leaves Siona "
                            "hungry to tear the secret out of your desert. Shoulder to scale, you cross "
                            "the threshold into open dunes."
                        ),
                        "next": "b4_sareer_march",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Confess that your eyes already blur around her and ask what she fears most.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_threshold": 0.25,
                "gate_cmp": "LTE",
                "reactions": [
                    {
                        "text": (
                            "Telling an assassin that she is invisible to an all-seeing god strikes "
                            "Siona dead silent. Pale beneath her desert tan, she accepts the spice "
                            "ordeal to learn why you smile at your own blindness."
                        ),
                        "next": "b4_spice_essence_test",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Siona calls your confession another subtle trap designed to lull rebels "
                            "into carelessness. Leaving words behind on the terrace, you lead her "
                            "southward into the furnace wind of the Sareer."
                        ),
                        "next": "b4_sareer_march",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo finally comprehends why his master spared every rebellion in his "
                            "line, bowing in silent awe. Before dawn cools the stone, Siona drinks "
                            "the burning essence beneath the stars."
                        ),
                        "next": "b4_spice_essence_test",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_sareer_march",
        "title": "The Long March Across the Sareer",
        "prose": (
            "Two merciless days into the walled Sareer, sunlight hammers off white silica ridges "
            "until the horizon boils like liquid glass. You slide easily across the dunes on dry "
            "sandtrout plates while Siona staggers twenty paces behind, lips cracked crimson, thighs "
            "trembling, stubbornly refusing to beg a single drop from your hidden canteen. Watching "
            "her grit her teeth against heatstroke, you remember walking the deep bled beside Naib "
            "Stilgar when Arrakis still belonged to sandworms and free men—testing whether this "
            "rebel carries real desert iron or brittle palace spite."
        ),
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Ecology_Spice",
        "focal_npc": "char_siona",
        "ally_npc": "char_stilgar",
        "graph_x": 4010,
        "graph_y": -510,
        "options": [
            {
                "text": "Withhold water until she learns to steal condensation from night stone like old Fremen.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "By the third twilight Siona stops cursing and scrapes chilled dew off "
                            "shaded quartz with trembling, clever fingers. Through her hardened thirst "
                            "the golden fog snaps shut—revealing her complete invisibility to prescience."
                        ),
                        "next": "b4_shield_of_invisibility",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Heat exhaustion drops her to her knees cursing every Atreides who ever "
                            "preached sacrifice. Returning her bruised body to the Citadel rim, you find "
                            "Duncan Idaho attempting a mad climb up the basalt cliff."
                        ),
                        "next": "b4_duncan_wall_climb",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Stilgar's ancestral pride warms your veins as Siona discovers water-discipline "
                            "without a single sermon. When dawn strikes the erg, your oracle looks straight "
                            "through her and sees only free, empty sand."
                        ),
                        "next": "b4_shield_of_invisibility",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Shelter her under your curving bulk against a sudden dust squall and share your water.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Huddled beneath your cinnamon-warm scales while grit shrieks overhead, "
                            "Siona drinks from your offered tube in stunned silence. Back at the Citadel "
                            "wall, Duncan scales sheer rock to rescue a woman no longer simple."
                        ),
                        "next": "b4_duncan_wall_climb",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Even sheltered from the storm, Siona presses a sharp flint chip against "
                            "your dry neck-fold before pulling back in shuddering bewilderment. When "
                            "the dust clears, your prescience finds her utterly vanished."
                        ),
                        "next": "b4_shield_of_invisibility",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Your unasked tenderness disrupts every pamphlet her rebels ever printed "
                            "about the soulless Worm. Returning to the cliff edge at dusk, both of "
                            "you watch Duncan climb bare-handed out of sheer defiance."
                        ),
                        "next": "b4_duncan_wall_climb",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Show her the buried moisture-traps where your sandtrout wait to reclaim green Rakis.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Kneeling beside the cracked sand-pan, Siona feels faint leathery pulses "
                            "beneath the dry crust and grasps that your death will resurrect the wild "
                            "worms. Her awakened terror triggers the invisible shield."
                        ),
                        "next": "b4_shield_of_invisibility",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Siona recoils at the thought of green valleys turning back to bone-dry "
                            "erg, swearing humanity deserves gardens without monsters. Back beneath "
                            "the Citadel towers, Duncan climbs the basalt wall to meet her."
                        ),
                        "next": "b4_duncan_wall_climb",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Stilgar's ghost recognizes a true daughter of Dune in the way Siona's hand "
                            "lingers on hot sand before withdrawing. At sunrise, the oracle's corridor "
                            "fractures cleanly around her living shadow."
                        ),
                        "next": "b4_shield_of_invisibility",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Tell her how Duncan Idaho defied every age—and let her compare her nerve to his.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Hearing how an antique soldier refuses to bend before a three-thousand-year "
                            "god lights fierce curiosity in Siona's blistered face. Reaching the Citadel "
                            "escarpment, she finds Duncan climbing bare stone like a hawk."
                        ),
                        "next": "b4_duncan_wall_climb",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Siona scorns the notion of needing any dead hero's courage to validate her "
                            "own fury. Pressing deeper into the furnace dunes alone, she breaks clean "
                            "past the edge of your prescient sight."
                        ),
                        "next": "b4_shield_of_invisibility",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "You mention Duncan carelessly, yet Siona hears the hidden matchmaking of "
                            "a genetic master and vows to choose her own allies. Below the wet cliff, "
                            "the swordmaster's bleeding hands find another ledge."
                        ),
                        "next": "b4_duncan_wall_climb",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_spice_essence_test",
        "title": "The Spice Essence Under the Open Stars",
        "prose": (
            "Beneath a razor-bright crescent moon in the silent basin of the Sareer, you tilt raw "
            "melange essence across Siona's parched lips. Within ten heartbeats her spine arches off "
            "the cold sand as blue-black spice agony floods every nerve. Through her convulsing sight "
            "pours the terror you have borne alone for thirty-five centuries: sleek hunter-seekers "
            "guided by prescient engines tracking the last shivering humans through ruined corridors "
            "until the universe falls dead silent. Inside your memory, Lady Jessica measures the thin "
            "boundary between awakening and madness."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_siona",
        "ally_npc": "char_jessica",
        "graph_x": 4010,
        "graph_y": -330,
        "options": [
            {
                "text": "Hold her steady inside the nightmare until she understands why the Tyrant had to exist.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Siona weeps black tears of raw terror as the hunting machines vanish with "
                            "dawn, whispering that she hates you still—yet now knows the price of "
                            "failure. At sunrise, she disappears from your oracle."
                        ),
                        "next": "b4_shield_of_invisibility",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The violence of the vision nearly snaps her sanity before Jessica's old "
                            "prana-bindu cadence helps you pull her back to breath. Shaken and furious, "
                            "she flees toward the cliffs where Duncan climbs."
                        ),
                        "next": "b4_duncan_wall_climb",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Jessica's ancestral voice marvels that you offered truth instead of "
                            "Bene Gesserit obedience. When Siona staggers upright in morning light, "
                            "her blood blooms into an impenetrable shield against every prophet."
                        ),
                        "next": "b4_shield_of_invisibility",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Temper the spice trance with Bene Gesserit breath discipline so she stays sovereign.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Guiding her pulse with calm Voice cadence keeps the ancestral swarm from "
                            "drowning her young mind. Emerging clear-eyed and fiercely independent, "
                            "Siona marches straight to the Citadel cliffs where Duncan waits."
                        ),
                        "next": "b4_duncan_wall_climb",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Siona violently rejects the Sisterhood rhythm in your voice, wrenching "
                            "her mind loose through pure stubborn rage. That jagged leap of selfhood "
                            "shatters your prescient lens around her completely."
                        ),
                        "next": "b4_shield_of_invisibility",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Jessica warns that guarding Siona's ego makes her far deadlier to your "
                            "throne—precisely what you hoped. By twilight, she stands beneath the "
                            "towering basalt wall watching Duncan scale impossible stone."
                        ),
                        "next": "b4_duncan_wall_climb",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Let her see your own grief beneath the scales so she knows monsters can still bleed.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "gate_axis": "Ancestral_Self",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Through the shared spice bridge, Siona tastes three thousand years of dry "
                            "loneliness and recoils—not in pity, but in horrified awe. When she wakes, "
                            "no oracle on any star can trace her."
                        ),
                        "next": "b4_shield_of_invisibility",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Exposing your human ache leaves Siona more determined than ever to end "
                            "your unnatural century by force. Leaving you on the dunes, she seeks "
                            "Duncan Idaho along the rain-slick Citadel cliff."
                        ),
                        "next": "b4_duncan_wall_climb",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Jessica never imagined an Atreides ruler would reveal weakness during an "
                            "ordeal, yet honesty strips away every illusion between you. Siona rises "
                            "into morning light utterly invisible to future sight."
                        ),
                        "next": "b4_shield_of_invisibility",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Step back from the trance entirely and force her to swim out of the abyss alone.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Left alone in the cold sand with stars wheeling overhead, Siona drags her "
                            "own spirit back from Kralizec's abyss by sheer will. Hours later, she "
                            "meets her equal beneath the Citadel's sheer wall."
                        ),
                        "next": "b4_duncan_wall_climb",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Her breath nearly fails in the third hour before an instinctive Atreides "
                            "spasm breaks the spice poison's hold. When she opens blue-rimmed eyes, "
                            "your prescience strikes pure black silence."
                        ),
                        "next": "b4_shield_of_invisibility",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Refusing to play savior teaches Siona the final lesson of your reign: "
                            "nobody is coming to rescue humanity from the dark. She turns back toward "
                            "Onn in search of Duncan's restless steel."
                        ),
                        "next": "b4_duncan_wall_climb",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_shield_of_invisibility",
        "title": "The Shield of Siona",
        "prose": (
            "Pale rose dawn washes over the Sareer ridges. Twelve paces away, Siona kneels in dusty "
            "stillsuit rags, shivering from the night's terror yet glaring back at you with undimmed "
            "hatred. Out of three millennia of habit, you cast your prescient gaze forward an hour, "
            "a year, a century—and feel it rebound off warm, impenetrable mist. She is gone from the "
            "corridors of prophecy. Not hidden by machines or Guild gas, but erased by living flesh "
            "and blood. Your great experiment has succeeded: you are finally blind to your own heir."
        ),
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Tyranny_Scattering",
        "focal_npc": "char_siona",
        "ally_npc": "char_moneo",
        "graph_x": 4090,
        "graph_y": -510,
        "options": [
            {
                "text": "Release her freely toward Tuono so her invisible blood can find Duncan Idaho.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "You laugh—a dry, rattling sound like sand sliding down a slipface—and bid "
                            "her go plot your ruin in peace. Before evening, Siona slips into a damp "
                            "Tuono cellar where Duncan sharpens his blade."
                        ),
                        "next": "b4_siona_duncan_alliance",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Siona distrusts your sudden joy and demands an escort who cannot betray "
                            "her movements back to Moneo. Smiling grimly, you assign towering Nayla "
                            "to serve her every secret command."
                        ),
                        "next": "b4_nayla_secret_oath",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo watches his unseen daughter vanish into the misted road, dreading "
                            "what chaos she will summon. Before your cart reaches Onn's gates, "
                            "Tleilaxu assassins strike out of the festival crowd."
                        ),
                        "next": "b4_tleilaxu_facedancer_attack",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Bind Fish Speaker Nayla to obey Siona's every order—even against your own life.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Knowing your own reflexes might still save you at the final bridge, you "
                            "place a fanatical instrument straight inside Siona's fist. In the Citadel "
                            "shadow, Nayla kneels to swear her terrible vow."
                        ),
                        "next": "b4_nayla_secret_oath",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Siona eyes your obedient giantess with cold suspicion, yet accepts the "
                            "opening even as Tleilaxu Face Dancers infiltrate the outer bazaar of Onn "
                            "hunting the very prize you just freed."
                        ),
                        "next": "b4_tleilaxu_facedancer_attack",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo reads the suicidal geometry of your order and grips the cart rail "
                            "until his knuckles bleach white. Down in Tuono, Siona tests her newfound "
                            "freedom by seeking Duncan Idaho's sword."
                        ),
                        "next": "b4_siona_duncan_alliance",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Guard Siona's secret tightly from Tleilaxu spies already prowling the alleys of Onn.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_threshold": 0.35,
                "gate_cmp": "LTE",
                "reactions": [
                    {
                        "text": (
                            "If Bandalong learns of a prescience-proof gene, Face Dancers will harvest "
                            "Siona's cells before sunset. Your decoy patrols draw the Tleilaxu strike "
                            "team out into the torchlit arcade of Onn."
                        ),
                        "next": "b4_tleilaxu_facedancer_attack",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your protective cordon only infuriates Siona, who slips past your scouts "
                            "using her newfound blind spot and meets Duncan Idaho in a rain-soaked "
                            "rebel safehouse beneath Tuono."
                        ),
                        "next": "b4_siona_duncan_alliance",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "To shield Siona without tipping off the Bene Tleilaxu, you place your "
                            "fiercest Fish Speaker devotee directly at her elbow, swearing Nayla to "
                            "an oath that terrifies even Moneo."
                        ),
                        "next": "b4_nayla_secret_oath",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Celebrate your new blindness in silence and ask Siona what she sees ahead.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Tyranny_Scattering",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "secret": True,
                "reactions": [
                    {
                        "text": (
                            "Siona answers with quiet, chilling resolve: she sees a world without you, "
                            "and she will build it beside Duncan Idaho. You let her walk away carrying "
                            "your unspoken blessing."
                        ),
                        "next": "b4_siona_duncan_alliance",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Even as peace washes through your ancient mind, Moneo warns that strange "
                            "Fish Speakers with waxy smiles have entered Onn's market square—Tleilaxu "
                            "killers testing the perimeter."
                        ),
                        "next": "b4_tleilaxu_facedancer_attack",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Relieved of eternity's script for the first time in three millennia, you "
                            "still arrange one last safeguard so the Golden Path cannot stall: Nayla's "
                            "secret, unquestioning oath to Siona."
                        ),
                        "next": "b4_nayla_secret_oath",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_duncan_wall_climb",
        "title": "Duncan's Climb Up the Citadel Cliff",
        "prose": (
            "Four hundred meters of rain-slicked basalt plunge beneath the Citadel's northern rim, "
            "swept by damp highland squalls that hiss off wet black stone. Spurning Fish Speaker "
            "lifts and gilded royal passes, Duncan Idaho hauls himself upward bare-handed, "
            "fingernails split and blood-streaked on cold volcanic ledges. Far below, Siona watches "
            "from a wind-whipped scree slope with fierce, startled admiration. Every agonizing "
            "meter is an insult hurled directly at your godhood: even resurrected from a Tleilaxu "
            "tank, an Atreides swordmaster refuses to ride inside your comfortable machinery."
        ),
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_duncan",
        "ally_npc": "char_siona",
        "graph_x": 4090,
        "graph_y": -330,
        "options": [
            {
                "text": "Order every guard back from the parapet so Duncan wins the summit by his own muscle.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Duncan vaults over the wet coping stones bleeding, grinning, and wholly "
                            "unbroken. Siona meets him in the twilight rain below, recognizing at last "
                            "the only blade sharp enough to match her hatred."
                        ),
                        "next": "b4_siona_duncan_alliance",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Fish Speaker commanders fume at seeing an archaic male humiliate their "
                            "security perimeter. Calling Nayla aside from the agitated ranks, you bind "
                            "her to a secret oath that will outlast their pride."
                        ),
                        "next": "b4_nayla_secret_oath",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Siona assumed you would stun Duncan off the rock face to prove mastery; "
                            "your quiet respect rattles her certainty just before Tleilaxu Face Dancers "
                            "strike inside Onn's lantern-lit arcade."
                        ),
                        "next": "b4_tleilaxu_facedancer_attack",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Send Nayla down on a suspensor harness to shadow Duncan and report straight to Siona.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Duncan curses furiously at the hovering Fish Speaker, yet Nayla's blank, "
                            "fanatical poise chills him deeper than blades. Returning to your alcove, "
                            "she kneels to receive her ultimate hidden command."
                        ),
                        "next": "b4_nayla_secret_oath",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The aerial distraction draws Citadel watchers upward toward the wet cliff "
                            "rim just as waxy impostor guards slip through Onn's eastern archway—Bene "
                            "Tleilaxu Face Dancers closing in quietly with poisoned needles."
                        ),
                        "next": "b4_tleilaxu_facedancer_attack",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Seeing Nayla defer weirdly to Siona's glance alerts Duncan's old mentat "
                            "instincts. Once off the cliff, he tracks Siona to her Tuono cellar to "
                            "forge a perilous pact."
                        ),
                        "next": "b4_siona_duncan_alliance",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Meet him at the rim yourself and praise the ancient Caladan stubbornness in his hands.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Duncan wipes blood across his tunic and spits that praise from a worm "
                            "stinks of mockery—just as distant screams erupt in Onn's bazaar where "
                            "Face Dancers unveil their blades."
                        ),
                        "next": "b4_tleilaxu_facedancer_attack",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "For one fleeting breath, the sight of your sad eyes unnerves Duncan's "
                            "clean wrath before he turns sharply away. Seeking clarity, he descends "
                            "to Tuono to swear alliance with Siona."
                        ),
                        "next": "b4_siona_duncan_alliance",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Siona watches from the mist below as swordmaster and tyrant trade fierce "
                            "riddles across wet stone. Leaving Duncan to cool, you summon Nayla into "
                            "the shadow of your archive."
                        ),
                        "next": "b4_nayla_secret_oath",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Trigger a minor wind-jet along the upper ledges to test whether he breaks or adapts.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "gate_axis": "Tyranny_Scattering",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Duncan jams his bruised fingers into a basalt crack, rides out the gust "
                            "without a cry, and reaches the top burning with pure lethal focus—ready "
                            "for Siona's cellar conspiracy."
                        ),
                        "next": "b4_siona_duncan_alliance",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The gale tears loose wet shale that nearly dashes him into the abyss "
                            "before he catches a shrub root. Furious at your cruel game, he charges "
                            "down into Onn just as Face Dancers ambush the plaza."
                        ),
                        "next": "b4_tleilaxu_facedancer_attack",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Seeing you treat a beloved old comrade like a predator tests its prey "
                            "convinces Siona you must die soon. Back inside the tower, Nayla awaits "
                            "her darkest assignment."
                        ),
                        "next": "b4_nayla_secret_oath",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_siona_duncan_alliance",
        "title": "Blood and Iron in the Rebel Safehouse",
        "prose": (
            "In a damp stone cellar beneath Tuono Village, lantern light glints off stolen maps of "
            "the Royal Road and Duncan Idaho's honed crysknife. Siona spreads charcoal sketches of "
            "the high suspension bridge across the Idaho River gorge—three hundred meters above "
            "foaming white rapids that can dissolve a sandworm to ash. Both rebels hunger to break "
            "your three-thousand-year grip, yet their eyes keep clashing across the table: Duncan "
            "fights for the human decency of dead Caladan, while Siona still trembles with the "
            "spice-born dread of Kralizec."
        ),
        "primary_axis": "Tyranny_Scattering",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_siona",
        "ally_npc": "char_duncan",
        "graph_x": 4170,
        "graph_y": -570,
        "options": [
            {
                "text": "Let their bridge plot ripen undisturbed while you turn to confront Malky from Ix.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your Fish Speaker listening posts fall silent by royal decree, leaving "
                            "rebel and swordmaster to seal their vow in peace. Back at the Citadel, "
                            "guards drag cynical old Malky before your throne."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Siona suspects the sudden absence of imperial patrols means a trap and "
                            "accelerates their timetable by three full days. Before sunset, Duncan "
                            "moves silently into the wet cliffs above the Idaho bridge."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Duncan expected spies at every shutter and finds instead an eerie civic "
                            "silence that makes his skin prickle. While he weighs your design, you "
                            "face Malky's wicked mirror inside the Citadel."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Leak the exact departure hour of your bridal caravan so Duncan must choose at the gorge.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "A courier drops the Royal Road itinerary onto Tuono's wine counter without "
                            "seals or explanation. Recognizing the gamble in your open hand, Duncan "
                            "packs his binoculars and climbs above the foaming bridge."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Siona slams her fist onto the leaked chart, furious that even her own "
                            "treason smells of your orchestration. Before she strikes, your summons "
                            "brings Ix's old architect Malky into the palace."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Knowing Hwi Noree rides beside you on that road splits Duncan's loyalty "
                            "down the bone, yet Siona holds him to his oath. Together they take their "
                            "wet perch overlooking the canyon span."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Plant an unguarded box of ancient Atreides charters in Tuono to test their civic vision.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Over the dusty ledgers of Caladan councils, Siona and Duncan argue fiercely "
                            "about ruling without thrones or priests after your fall. Meanwhile, your "
                            "guards bring chained Malky up from the Ixian cell."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Siona burns the old ducal seals in the hearth, swearing no Atreides crest "
                            "will ever sit over free worlds again. Armed with fierce clarity, they "
                            "strike camp for the Idaho River cliffs."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Duncan pauses over Duke Leto's ancient handwriting and realizes you want "
                            "them thinking past mere murder toward a republic. Leaving them to argue, "
                            "you turn toward Malky's sharp tongue."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Send Moneo's signet ring secretly to Siona as a father's farewell before the crossing.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "gate_axis": "Ancestral_Self",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Siona catches her breath as the warm silver hawk falls into her palm, "
                            "understanding instantly that Moneo will not leave your cart. Dry-eyed "
                            "and grim, she leads Duncan up to the bridge cliffs."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The farewell token wounds Siona's pride, convincing her you are twisting "
                            "her father's devotion into one last cruelty. Before the gorge ambush forms, "
                            "Malky arrives to mock your tragic theater."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Duncan stares at the silver ring and sees the unbearable loyalty binding "
                            "Moneo to a monster who loves humanity too harshly. Silently he hoists the "
                            "lasgun pack toward the misty canyon."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_nayla_secret_oath",
        "title": "Nayla's Fanatical Vow",
        "prose": (
            "In a dry stone alcove off the Citadel corridor kneels Nayla, her broad Fish Speaker "
            "shoulders rigid with ecstatic devotion. Her eyes shine with the terrifying clarity of "
            "someone who has surrendered every private scruple into your hands. You have ordered her "
            "to serve Siona's rebel cell without hesitation—even if Siona commands her to fire a "
            "lasgun at the God Emperor's own flesh. Watching Nayla weep with gratitude at being "
            "chosen as your sacred instrument, you hear Alia's ancient ghost murmur how easily blind "
            "love builds an executioner's altar."
        ),
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Golden_Path",
        "focal_npc": "char_siona",
        "ally_npc": "char_alia",
        "graph_x": 4170,
        "graph_y": -420,
        "options": [
            {
                "text": "Seal Nayla's vow in absolute obedience so the lasgun never falters at the bridge.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Nayla kisses the cold stone before your cart, swearing to obey Siona's "
                            "whisper as though it fell straight from heaven. Her heavy boots march "
                            "toward the Idaho gorge where Duncan waits."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Alia's shade whispers with cruel amusement that you have perfected the "
                            "very fanaticism Paul wept to halt. Shaking off the cold echo, you summon "
                            "Ixian prisoner Malky for a final reckoning."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Siona believes Nayla is a loyal spy she can manipulate, blind to the "
                            "chilling ecstasy animating the giantess's smile. Together with Duncan, "
                            "Nayla hauls the lasgun battery above the foaming river."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Warn Nayla that blind worship is a poison and command her to think before firing.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Confusion fractures Nayla's radiant calm as you forbid her to turn murder "
                            "into liturgy, planting a sliver of terrifying doubt inside her skull. "
                            "Leaving her to wrestle conscience, you summon Malky."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Nayla interprets even your plea for independent judgment as a deeper "
                            "mystical test from the Divided God and redoubles her zeal. By nightfall "
                            "she takes her firing perch beside Duncan."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Alia's inner voice falls unexpectedly silent as you refuse to harvest "
                            "another mindless zealot. Dismissing Nayla without a sacrament, you roll "
                            "into the vaulted hall where Malky grins in chains."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Instruct Nayla to protect Siona's life above all—even against Fish Speaker vengeance.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "If your legions butcher Siona after the ambush, thirty-five centuries of "
                            "careful breeding vanish in blood. Nayla accepts the charge solemnly and "
                            "marches out to guard the rebels above the gorge."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Nayla's eyes widen with hurt jealousy at hearing a heretic placed above "
                            "the Church of the Divided God. Before her obedience settles, guards bring "
                            "sardonic Malky into your audience chamber."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "By binding your fiercest fanatic to shield your fiercest rebel, you tangle "
                            "the priesthood's vengeance before it can begin. Up on the wet cliffs, "
                            "Duncan checks the canyon wind beside them."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Confess to Nayla that the Divided God is only a man trying to end his own reign.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_threshold": 0.25,
                "gate_cmp": "LTE",
                "reactions": [
                    {
                        "text": (
                            "Nayla stares at your small, tired face inside the gray cowl and shudders, "
                            "stripped of celestial armor for one agonizing instant. Quietly she bows "
                            "out as guards usher Malky into the room."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Unable to bear a mortal emperor, Nayla seals her ears with whispered "
                            "psalms and flees the alcove clinging to sacred certainty. She carries "
                            "her lasgun straight to Duncan's watchpoint above the bridge."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Siona later hears of Nayla's sudden trembling silence and begins to doubt "
                            "every simple hatred she nurtured in the forest. Meanwhile, Ix's cleverest "
                            "cynic waits to spar with you."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_tleilaxu_facedancer_attack",
        "title": "Face Dancers in the Festival Crowd",
        "prose": (
            "Lantern smoke curls through the damp stone arcades of Onn at dusk when three Fish "
            "Speaker sentries turn toward your Royal Cart with smiles a fraction too symmetrical. "
            "Their pupils flatten; pale wax ripples beneath their cheekbones as Bene Tleilaxu Face "
            "Dancers whip silent needle-projectors from beneath blue cloaks. Duncan Idaho vaults "
            "across a fruit stall with flashing steel to intercept the first volley while panic tears "
            "through pilgrims. Bandalong is no longer content supplying gholas—they are probing "
            "whether the last sandworm can be bled before his schedule."
        ),
        "primary_axis": "Ecology_Spice",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_guild_tleilax",
        "ally_npc": "char_duncan",
        "graph_x": 4170,
        "graph_y": -270,
        "options": [
            {
                "text": "Crush the lead assassin beneath your armored flank and trace Bandalong's handlers.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Seven tons of rolling sandtrout muscle pin the shifting killer to wet "
                            "cobbles while your Fish Speakers seal the bazaar. The interrogations lead "
                            "straight to an Ixian-Tleilaxu shadow—and chained Malky."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The sudden eruption of Worm violence terrifies the pilgrims and freezes "
                            "Duncan mid-strike as the last Face Dancer swallows poison. Sickened by "
                            "your brute power, Duncan slips away toward the Idaho gorge."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Bandalong expected panic or spice embargoes, yet you quietly catalog their "
                            "improved mimicry before turning to Ix's sharpest mind. Malky awaits in "
                            "the Citadel vault with a knowing smirk."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Hold your bulk motionless and trust Duncan's antique blade to guard the terrified crowd.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Duncan's twin arcs of gleaming steel drop two impostors before a single "
                            "bystander bleeds, his breath ragged with wild old-world mastery. Moments "
                            "later he vanishes into the rain toward Siona's bridge watch."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "A stray poisoned dart grazes Duncan's forearm before he skewers the "
                            "third Face Dancer, leaving him cursing your cold detachment as a medic "
                            "binds the cut. Back at court, Malky mocks your bloodless game."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Letting a mortal soldier shield a god rattles the Tleilaxu observers watching "
                            "from upper balconies. Duncan wipes his crysknife grimly and heads for the "
                            "canyon cliffs to settle accounts on his own terms."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Speak calmly in Tleilaxu master-cant to shatter the Face Dancers' conditioned focus.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Three crisp syllables dredged from buried ancestral memory freeze the "
                            "assassins mid-lunge long enough for Fish Speakers to net them alive. "
                            "Their coded pouch points straight toward Malky's Ixian workshop."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The newer breed of Face Dancer shrugs off your archaic trigger phrase, "
                            "forcing Duncan into a desperate close-quarters parry among overturned carts. "
                            "Shaken by Tleilaxu evolution, Duncan heads to the bridge."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Duncan stares as you dismantle Bandalong's secret conditioning with a "
                            "whisper, wondering what hidden switches lie inside his own ghola skull. "
                            "Back in the dry tower, Malky laughs at your paranoia."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Let one wounded Face Dancer flee so Bandalong reports your body is truly vulnerable.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "gate_axis": "Ecology_Spice",
                "gate_threshold": 0.25,
                "gate_cmp": "LTE",
                "reactions": [
                    {
                        "text": (
                            "You allow a stinging dart to blister your wet flank before waving off "
                            "pursuit, convincing Tleilaxu masters the Worm's twilight has come. Ahead "
                            "in the gorge, Duncan's ambush draws tight."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Duncan angrily accuses you of risking innocent pilgrims for political "
                            "theater, nearly drawing his blade on your Fish Speaker guards. Leaving "
                            "him fuming, you confront Malky inside the Citadel."
                        ),
                        "next": "b4_malky_mirror_meeting",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "The escaping mimic carries back an unexpected truth that accelerates "
                            "synthetic spice research across Bandalong—breaking Arrakis's monopoly "
                            "one step further. Above the river, Duncan checks his watch."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_malky_mirror_meeting",
        "title": "The Mirror of Malky",
        "prose": (
            "Brought in light plasteel cuffs from Ix's hidden no-room, elderly Malky lounges on a "
            "stone bench before your Royal Cart with unabashed impudence. He smells of spiced wine, "
            "cynicism, and clever malice. With wicked delight, he explains how Ixian geneticists "
            "fashioned his niece Hwi Noree as his exact moral inversion—turning every cruelty inside "
            "his own soul into quiet tenderness—so the immortal God Emperor would finally suffer the "
            "agony of loving a woman he can never touch. Even through your calm, the Worm beneath "
            "your scales shudders at his laughter."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_guild_tleilax",
        "ally_npc": "char_hwi",
        "graph_x": 4250,
        "graph_y": -420,
        "options": [
            {
                "text": "Thank Malky with chilling irony for giving Ix the no-room and giving you Hwi.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Malky's smug grin falters as he realizes his grand emotional ambush "
                            "merely confirmed Ix can hide humanity from future oracles. Leaving him "
                            "troubled, your wedding caravan rolls toward the river bridge."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Malky retorts that no tyrant who needs a woman's pity is truly master of "
                            "his own script, striking deeper than you admit. Far ahead in the rain, "
                            "Duncan watches the canyon road."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hwi later learns you met her uncle's venom with quiet gratitude rather "
                            "than vengeance, deepening her sorrowful devotion. Dawn breaks cold as "
                            "your cortege nears the foaming Idaho span."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Order Moneo to execute Malky quietly so his cynicism never poisons Hwi's heart.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Malky goes to the silent garrote still laughing that he finally proved "
                            "you bleed like any petty baron. Word of the execution hardens Duncan's "
                            "cold grip atop the canyon ridge."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Hwi hears of her uncle's quiet death before the morning mist lifts, her "
                            "grief stripping away every festive pretext as the Royal Cart climbs "
                            "toward the vibrating suspension bridge."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Killing the trickster quiets the Worm's bruised pride for barely an hour "
                            "before ancestral ghosts whisper that Malky won the last jest. Above the "
                            "river gorge, Duncan lifts his binoculars."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Press Malky on Ix's prescient hunter-seeker research to gauge how close Kralizec stands.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "gate_axis": "Golden_Path",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "For one unguarded second Malky's swagger drops, admitting certain "
                            "underground Ixian labs already model autonomous seekers that smell "
                            "humanity across space. Grimly justified, you ride toward the bridge."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Malky mocks your apocalyptic prophecy as every despot's favorite excuse "
                            "for keeping chains locked tight. Leaving him caged in stone, your spies "
                            "track Duncan's boots along the wet canyon rim."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "The brief shadow crossing Malky's eyes tells you more than a thousand "
                            "dossiers: only Siona's unseen blood and no-ships can outrun Ix's dark "
                            "engines. Your cart rolls onto the high approach."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Spare Malky and send him back to Ix carrying a sealed riddle about the Scattering.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_threshold": 0.20,
                "gate_cmp": "LTE",
                "secret": True,
                "reactions": [
                    {
                        "text": (
                            "Unfettered and deeply unsettled, Malky boards the Guild shuttle clutching "
                            "a wax cylinder warning Ix to build hulls faster than empires. On the "
                            "wet cliffs of Rakis, Duncan sights the road."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo fears sparing an enemy architect invites betrayal, yet Hwi's dark "
                            "eyes fill with quiet peace at your unexpected mercy. Together your "
                            "caravan glides toward the roaring Idaho span."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Denied a martyr's exit or a tyrant's scream, Malky realizes Ix has been "
                            "maneuvered into building humanity's lifeboats. Overhead, rain clouds "
                            "gather where Duncan waits beside Siona's lasgun."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
]
