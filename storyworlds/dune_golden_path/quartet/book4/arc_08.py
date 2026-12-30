"""Book IV (God Emperor of Dune) · Arc 08: Moneo's Farewell, Dar-es-Balat Ridulian Journals & The Royal Road Procession.

24 bespoke SweepWeave 0.1.9 encounters (b4_a08_e01 .. b4_a08_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b4_a08_e01",
        "title": "The Ledger of Unspoken Treasons",
        "prose": (
            "\"A faithful servant learns to read his master's silences the way desert hunters read bent grass after wind.\" "
            "—The Stolen Journals. "
            "Pale mist clings to the Citadel's high ramparts while Majordomo Moneo lays the final Tuono convoy manifests across your armored cart's brass lectern. "
            "His weathered fingers pause beside a conspicuous omission where the Idaho River bridge patrol rosters should appear. "
            "Above the distant valley, bruised storm clouds gather over the cedar canopy as three millennia of patient cruelty tighten toward a single morning."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Rest one stubby fin upon the missing roster line and ask Moneo what his silence protects.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo meets your ancient blue-in-blue eyes without flinching, conceding in a whisper that certain Fish Speaker pickets have already withdrawn from the gorge heights at his quiet tacit leave.",
                        "next": "b4_a08_e09",
                    },
                    {
                        "text": "A sharp muscle jumps along Moneo's jaw as he retreats half a pace, insisting the missing roster is a clerk's clerical lapse rather than treason he refuses to name aloud.",
                        "next": "b4_a08_e10",
                    },
                    {
                        "text": "Moneo calmly folds the manifest shut, yet the tiny silver tremor at his temple reveals he already suspects you altered those very bridge orders before his ink ever dried.",
                        "next": "b4_a08_e11",
                    },
                ],
            },
            {
                "text": "Approve the flawed convoy ledger untouched so Moneo knows the road stays intentionally open.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Relief and profound sorrow cross Moneo's face together as he seals the parchment with your signet wax, recognizing that you are granting the future permission to break your grip.",
                        "next": "b4_a08_e10",
                    },
                    {
                        "text": "Moneo bristles at your deliberate negligence, warning in crisp bureaucratic cadence that leaving the river approaches unguarded invites humiliation rather than the orderly wedding spectacle the realm expects.",
                        "next": "b4_a08_e11",
                    },
                    {
                        "text": "Your casual wax impression rattles Moneo more than anger would; he glances backward toward Hwi's quarters, realizing you have woven even her gentle presence into the final bait.",
                        "next": "b4_a08_e09",
                    },
                ],
            },
            {
                "text": "Inquire softly whether the mist tastes of Sareer grit or the coming river deluge.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo inhales the damp rampart air with practiced discipline, reporting that wind currents over the basin have turned wet enough to sting any exposed segment of your sandtrout hide.",
                        "next": "b4_a08_e11",
                    },
                    {
                        "text": "Moneo replies stiffly that meteorological musings waste precious departure hours, reminding you that dignitaries along the Tuono road expect the Tyrant's punctual arrival regardless of unseasonable squalls.",
                        "next": "b4_a08_e09",
                    },
                    {
                        "text": "While Moneo dutifully recites hygrometer readings from the southern ridge, his guarded posture betrays how desperately he hopes rain alone might postpone the blood waiting above the river.",
                        "next": "b4_a08_e10",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Probe the shimmering haze beyond Tuono to confirm where your oracle sight goes cleanly blind.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Golden probability filaments snap cleanly into velvety darkness around the northern span, filling your chest with fierce exultation as Moneo watches a rare human smile soften your cowl.",
                        "next": "b4_a08_e09",
                    },
                    {
                        "text": "The spice-trance rebounds violently off the unseen void, sending an involuntary ripple down your colossal segments that drives Moneo's bootheels scraping backward across the damp basalt stones.",
                        "next": "b4_a08_e10",
                    },
                    {
                        "text": "Your prescient sweep catches no glimpse of Siona herself, yet it illuminates Moneo's own lonely silhouette standing beside your cart at the exact instant steel cables begin to part.",
                        "next": "b4_a08_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e02",
        "title": "A Father's Measure of the Trap",
        "prose": (
            "Glass panes in the Citadel's western solarium rattle beneath rising gusts sweeping off the walled Sareer. "
            "Moneo dismisses the Fish Speaker attendants with a crisp flick of two fingers and stands alone before your raised dais, hands clasped behind his dark tunic. "
            "In the dry silence he confesses without drama that he has decoded Nayla's irregular courier pulses and knows his daughter Siona waits somewhere along the road to Tuono. "
            "He does not beg for her pardon, nor does he offer to summon an intercepting legion."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Honor Moneo's candor by affirming that Siona carries the shield humanity needs to survive.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo closes his eyes for a slow heartbeat, accepting the harsh consolation that every sleepless decade spent shaping his rebellious daughter served a horizon far wider than his grief.",
                        "next": "b4_a08_e10",
                    },
                    {
                        "text": "Moneo's shoulders harden beneath his silver-trimmed collar as he retorts that lofty talk of human survival offers thin shelter to a father who must watch his child become an assassin.",
                        "next": "b4_a08_e11",
                    },
                    {
                        "text": "Even as Moneo bows gratefully to your praise of Siona, a bitter flicker in his gaze admits he still wonders whether she hates him more fiercely than she hates the Worm.",
                        "next": "b4_a08_e12",
                    },
                ],
            },
            {
                "text": "Challenge Moneo sharply on whether fatherly pride or sworn duty kept his hand from arresting her.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo straightens with quiet Atreides pride, answering that love and obedience merged at last the night he saw Siona emerge unmarked from your desert ordeal in the dry Sareer.",
                        "next": "b4_a08_e11",
                    },
                    {
                        "text": "A flush climbs Moneo's weathered throat as he insists no living Fish Speaker could have seized Siona without slaughtering the very bloodline you spent thirty-five centuries cultivating.",
                        "next": "b4_a08_e12",
                    },
                    {
                        "text": "Your barbed interrogation exposes an iron secret Moneo never spoke aloud: he deliberately burned two informant dossiers last week so neither you nor his clerks would be forced to act.",
                        "next": "b4_a08_e10",
                    },
                ],
            },
            {
                "text": "Remind Moneo of his own fiery youth when he struck against your Peace before kneeling.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A wry, ghostlike smile touches Moneo's mouth as he recalls his tattered desert pamphlets, acknowledging that Siona inherited his stubborn marrow without his eventual exhaustion under your throne.",
                        "next": "b4_a08_e12",
                    },
                    {
                        "text": "Moneo winces at the memory of his humbled rebellion, arguing curtly that he had the wisdom to surrender before pulling the entire Imperium's roof down onto innocent worlds.",
                        "next": "b4_a08_e10",
                    },
                    {
                        "text": "Invoking his youth unsettles Moneo's poise; he realizes with sudden chill that you kept him beside your cart all these decades specifically to witness his daughter finish what he abandoned.",
                        "next": "b4_a08_e11",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Summon Paul Muad'Dib's haunted voice to speak father-to-father across the Gulf of time.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "As your cadence shifts into your dead father's dry Fremen burr, Moneo drops instinctively to one knee, weeping silent tears for every Atreides parent who raised children for a sharper furnace.",
                        "next": "b4_a08_e10",
                    },
                    {
                        "text": "The sudden chorus of dead ancestors rattles Moneo's nerves; he backs toward the solarium archway, pleading that he needs the living Tyrant's counsel today rather than ghosts from Sietch Tabr.",
                        "next": "b4_a08_e11",
                    },
                    {
                        "text": "Paul's borrowed tone cuts deeper than you intended, stirring a fierce flash of defiance in Moneo that reminds you how closely his blood mirrors the blind Preacher who refused your skin.",
                        "next": "b4_a08_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e03",
        "title": "Jessica's Counsel in the Blood",
        "prose": (
            "When Moneo leaves to marshal the ceremonial litters, the immense vaulted hall falls quiet save for the dry rasp of your ribbed segments settling on polished marble. "
            "Inside the crowded labyrinth of Other Memory, Lady Jessica steps forward from the ancestral press with cool Bene Gesserit composure. "
            "She studies your fondness for Moneo and the fragile Ixian bride awaiting your procession, reminding you how she once defied the Sisterhood out of love and loosed a galaxy's fire."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Invite Jessica's cool scrutiny to audit whether mortal affection clouds your final descent.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica's inner voice calibrates your pulse like a Reverend Mother inspecting an acolyte, confirming that your love for Hwi sharpens your parting grief without bending the Golden Path's arc.",
                        "next": "b4_a08_e11",
                    },
                    {
                        "text": "Jessica reproves you with crisp Caladan austerity, insisting that no Bene Gesserit trained in prana-bindu would carry a beloved witness onto a bridge wired for catastrophic collapse.",
                        "next": "b4_a08_e12",
                    },
                    {
                        "text": "Under Jessica's unforgiving gaze you catch a secret motive you kept hidden even from yourself: part of you welcomes Hwi's presence because dying wholly unmourned had finally grown unbearable.",
                        "next": "b4_a08_e13",
                    },
                ],
            },
            {
                "text": "Reject Jessica's clinical breeding calculus and claim the lonely sovereignty of your own sacrifice.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your stern rebuttal quiets the inner gallery; Jessica inclines her proud head in silent acknowledgment that her grandson surpassed every breeding chart Wallach IX ever dared to draw.",
                        "next": "b4_a08_e12",
                    },
                    {
                        "text": "Jessica refuses to recede into the ancestral dusk, countering that every tyrant who calls himself sovereign eventually mistakes his private exhaustion for cosmic necessity.",
                        "next": "b4_a08_e13",
                    },
                    {
                        "text": "As you push Jessica back toward the quiet edge of memory, Baron Harkonnen's distant chuckle ripples across the psychic dark, pleased whenever you sever compassion from ruthless design.",
                        "next": "b4_a08_e11",
                    },
                ],
            },
            {
                "text": "Ask Jessica how she endured watching Duke Leto walk knowingly into Arrakeen's fatal snare.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tenderness briefly softens Jessica's marble discipline as she recalls the Duke's grey eyes on Caladan, offering you the calm courage needed to face Moneo's unblinking farewell.",
                        "next": "b4_a08_e13",
                    },
                    {
                        "text": "Jessica snaps back that your grandfather walked into a trap seeking to save his son, whereas you spent thirty-five centuries engineering the very spears pointed at your flanks.",
                        "next": "b4_a08_e11",
                    },
                    {
                        "text": "Touching that ancient wound reveals a sharp irony inside your blood: Moneo mirrors your grandfather's doomed loyalty far more faithfully than any Imperial courtier you ever tested.",
                        "next": "b4_a08_e12",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Convene Harum's inner council beside Jessica to lock every ancestral swarm into silent harmony.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Harum's bronze pharaonic stillness folds seamlessly around Jessica's luminous intellect, leaving your mind crystal-clear and sovereign as the Citadel bells chime for the Dar-es-Balat descent.",
                        "next": "b4_a08_e11",
                    },
                    {
                        "text": "The ancestral multitude surges against Harum's treaty for one dizzying breath, protesting the approaching water-death until your prana-bindu breath forces ten thousand terrified echoes back into order.",
                        "next": "b4_a08_e12",
                    },
                    {
                        "text": "Within the hushed council, Jessica quietly whispers a warning you cannot unhear: the Bene Gesserit will eventually decipher your buried journals and twist your lessons into a fresh orthodoxy.",
                        "next": "b4_a08_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e04",
        "title": "Bridal Linen Beneath Iron Clouds",
        "prose": (
            "Hwi Noree glides through the tall amber archway carrying folded white wedding linen spun on Ix, her dark eyes luminous with a gentleness that no genetic artisan could counterfeit by cynicism alone. "
            "She pauses beside your armored cart, smelling faintly of rain-washed cedar and warm spice-oil. "
            "Having passed Moneo in the corridor moments ago, she asks in a hushed, steady voice why your faithful majordomo bowed to her with the stricken reverence usually reserved for the dying."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Tell Hwi gently that Moneo mourns the passing of an age rather than a single morning.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi lays her warm palm carefully against the cool metal rim of your cart, accepting your veiled answer with quiet grace while promising not to flinch before whatever waits in Tuono.",
                        "next": "b4_a08_e12",
                    },
                    {
                        "text": "Hwi shakes her head softly, refusing courtly riddles and urging you to honor her with unvarnished truth if shadows have already gathered along the wedding highway.",
                        "next": "b4_a08_e13",
                    },
                    {
                        "text": "Her calm acceptance hides an acute Ixian perception; by the slight tightening around her mouth you realize she already intuited that Moneo's daughter stands at the center of this storm.",
                        "next": "b4_a08_e14",
                    },
                ],
            },
            {
                "text": "Offer Hwi immediate sanctuary back within the Citadel walls before the procession departs.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi smiles through bright, unshed tears and refuses shelter, declaring that if the boy inside the worm must cross dark water today, he shall not cross it alone.",
                        "next": "b4_a08_e13",
                    },
                    {
                        "text": "Your protective offer stirs an unexpected flash of indignation in Hwi, who reminds you she is an Ixian ambassador and chosen bride rather than fragile porcelain to lock in a vault.",
                        "next": "b4_a08_e14",
                    },
                    {
                        "text": "In testing whether Hwi will flee, you uncover the cruelest edge of Ix's trap: her creator Malky shaped her to stay beside you precisely when staying seals both your fates.",
                        "next": "b4_a08_e12",
                    },
                ],
            },
            {
                "text": "Admire the bridal weave aloud and speak of ancient Tuono's stones as though no ambush exists.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi welcomes the brief shelter of ordinary warmth, unfolding the silver-hemmed sleeve so you can feel the cool thread across your human face before the damp wind rises.",
                        "next": "b4_a08_e14",
                    },
                    {
                        "text": "Hwi listens politely to your antiquarian lore about Tuono, yet her shadowed eyes quietly rebuke you for wrapping imminent peril inside the polished armor of imperial ritual.",
                        "next": "b4_a08_e12",
                    },
                    {
                        "text": "While you praise the Ixian embroidery, Hwi notices the faint tremor in your fingers when you mention Duncan Idaho, quietly grasping how many jealousies converge on this road.",
                        "next": "b4_a08_e13",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Search every branching thread around Hwi to see if any unclouded path spares her life.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Every luminous line that saves Hwi snaps back toward a stagnant galaxy consumed by silent hunter-seekers, leaving your throat parched with sorrow as she watches you silently choose humanity.",
                        "next": "b4_a08_e12",
                    },
                    {
                        "text": "The spice vision fractures into blinding static where Hwi's no-globe origin intersects Siona's blind spot, jolting your frame hard enough to make Hwi reach forward in alarm.",
                        "next": "b4_a08_e13",
                    },
                    {
                        "text": "Your desperate oracle glance reveals an unbearable mercy: Hwi already senses her brief span will end beside yours, yet she counts this single shared morning worth ten lifetimes on Ix.",
                        "next": "b4_a08_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e05",
        "title": "The Scent of Old Sietch Discipline",
        "prose": (
            "\"We traded stillsuits for silk, yet the desert waits patiently beneath every irrigated orchard on Rakis.\" "
            "—Moneo's Private Marginalia. "
            "On the stone landing above the archive lift, Moneo presses a small tarnished brass water-ring and a stoppered tube of red Sareer sand into the recessed tray beside your cowl. "
            "He remembers aloud the old Fremen stories Stilgar's descendants used to whisper by charcoal fire, asking whether any spark of real desert water-discipline can survive the green planet you built."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Assure Moneo that the desert will reclaim Rakis the moment your living skin breaks apart.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo's eyes widen with sudden awe as he touches the dry sand vial, finally grasping that your death will unleash ten thousand sandtrout to drink the rivers back into deep dune.",
                        "next": "b4_a08_e13",
                    },
                    {
                        "text": "Moneo grimaces at the prospect of verdant plains turning once more to scorching erg, warning that billions of soft citizens will curse the memory of Shai-Hulud when the wells run dry.",
                        "next": "b4_a08_e14",
                    },
                    {
                        "text": "Even as Moneo nods respectfully to your ecological prophecy, his downward glance reveals quiet dread that Siona's children will inherit famine alongside the freedom she is about to seize.",
                        "next": "b4_a08_e15",
                    },
                ],
            },
            {
                "text": "Scorn the Museum Fremen's hollow pageantry and praise Moneo's own hard-won inner restraint.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo bows deeply, visibly moved that you recognize his quiet daily self-mastery as truer heir to Naib Stilgar's code than all the painted spears parading outside Onn.",
                        "next": "b4_a08_e14",
                    },
                    {
                        "text": "Moneo objects with dry humility, reminding you that he grew soft behind palace ledgers while you deliberately reduced the old tribes to costumed curiosities for off-world tourists.",
                        "next": "b4_a08_e15",
                    },
                    {
                        "text": "Your compliment lands like a funeral eulogy; Moneo lifts his gaze with calm clarity, recognizing that a master only settles his emotional accounts when the final journey has begun.",
                        "next": "b4_a08_e13",
                    },
                ],
            },
            {
                "text": "Argue that imperial order required taming Fremen ferocity until humanity hungered for wider skies.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo inclines his grey head in analytical accord, noting that bottling human restlessness across ten thousand worlds has built pressure no single empire will ever contain again.",
                        "next": "b4_a08_e15",
                    },
                    {
                        "text": "Moneo quietly disputes your thesis, murmuring that prolonged captivity breeds dull sheep far more often than bold pioneers unless an extraordinary shock tears the pasture fence open.",
                        "next": "b4_a08_e13",
                    },
                    {
                        "text": "By defending your bureaucratic Peace in such cold prose, you watch Moneo subtly slip the tarnished water-ring back into his sleeve as a private relic for whatever waits below.",
                        "next": "b4_a08_e14",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Draw the dry heat of old Shai-Hulud across your hide so Moneo feels the worm beneath the throne.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A hot cinnamon gust rolls off your armored segments, evaporating mist from the stone floor as Moneo whispers Stilgar's ancient invocation to the Maker with unshaken desert reverence.",
                        "next": "b4_a08_e13",
                    },
                    {
                        "text": "The sudden wave of dry predatory heat triggers Moneo's ancestral reflex of terror; he drops the brass water-ring clattering across the basalt before steadying his breathing with visible effort.",
                        "next": "b4_a08_e14",
                    },
                    {
                        "text": "As your sandtrout membranes shiver in ecstatic remembrance of open dunes, Moneo observes with startling sharpness how violently your body already yearns to escape this wet world.",
                        "next": "b4_a08_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e06",
        "title": "The Bene Gesserit Postscript",
        "prose": (
            "Before the archive lift descends, a courier delivers a micro-etched strip bearing the seal of Wallach IX: congratulations on your wedding to Hwi Noree, couched in immaculate diplomatic flattery. "
            "Inside your mind, Lady Jessica's sharp analytical shadow decodes the hidden cadence between every polite syllable. "
            "The Sisterhood believes your sudden hunger for an Ixian bride marks the final softening of an aging god, never guessing how tightly your hidden journals will bind their future."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Send back a curt spice-ration decree that leaves Wallach IX guessing at your true vigor.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica approves the crisp austerity of your counter-stroke, noting that starving the Sisterhood's certainty will force their ablest Reverend Mothers to study Dar-es-Balat with genuine humility.",
                        "next": "b4_a08_e14",
                    },
                    {
                        "text": "Jessica warns from within your blood that petty spice threats merely confirm the Sisters' caricature of you as a hoarding monster rather than a teacher shaping their survival.",
                        "next": "b4_a08_e15",
                    },
                    {
                        "text": "While you dictate the barbed reply, you catch Hwi studying the courier tube in quiet grief, realizing how little mercy survives between ancient orders competing for tomorrow.",
                        "next": "b4_a08_e16",
                    },
                ],
            },
            {
                "text": "Include a subtle ancestral phrase only Reverend Mothers who share Jessica's line can decode.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica's memory warms with rare pride as your coded cadence plants a quiet seed of kinship that will guide future Sisters toward understanding your buried ridulian confession.",
                        "next": "b4_a08_e15",
                    },
                    {
                        "text": "Jessica cautions sharply that handing Wallach IX cryptic hints invites clever Truthsayers to claim you begged for their eventual absolution before the Royal Road fell.",
                        "next": "b4_a08_e16",
                    },
                    {
                        "text": "The coded allusion satisfies your ancestral lineage yet carries an unintended sting: Hwi guesses at once that you are already drafting legacies for an era in which neither of you breathes.",
                        "next": "b4_a08_e14",
                    },
                ],
            },
            {
                "text": "Crumple the Wallach IX parchment untouched and let future hunger teach the Sisterhood.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica bows silently within your memory as the torn message drifts away, recognizing that real survival discipline cannot be mailed in diplomatic envelopes but must be forged in famine.",
                        "next": "b4_a08_e16",
                    },
                    {
                        "text": "Jessica flares with old Bene Gesserit resentment at your contempt, insisting the Sisterhood kept humanity's genetic memory intact long before the first Atreides ever set foot on Dune.",
                        "next": "b4_a08_e14",
                    },
                    {
                        "text": "Your silent dismissal thrills the older conquerors inside your blood, reminding you how narrow the ridge remains between visionary teacher and vindictive autocrat.",
                        "next": "b4_a08_e15",
                    },
                ],
            },
            {
                "text": "[VOICE] Imprint a resonant acoustic command into the courier's memory so Wallach IX hears your parting cadence.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Three harmonics stacked across centuries lock cleanly into the messenger's nervous system; Jessica murmurs in quiet awe that every Reverend Mother on Wallach IX will shiver when those syllables replay.",
                        "next": "b4_a08_e14",
                    },
                    {
                        "text": "The overwhelming weight of your millennial Voice nearly shatters the courier's composure, forcing Jessica to chide you inside your skull for testing thunder against a fragile earthen vessel.",
                        "next": "b4_a08_e15",
                    },
                    {
                        "text": "As the dazed courier stumbles away carrying your vocal seal, Hwi watches with sorrowful lucidity, noting how easily the god within you can still bend flesh without touching it.",
                        "next": "b4_a08_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e07",
        "title": "Moneo's Ring Upon the Parapet",
        "prose": (
            "Rain-scented wind sweeps the stone parapet overlooking the terraced plain toward Dar-es-Balat. "
            "Moneo slips the heavy majordomo signet from his forefinger, polishing its Atreides hawk crest against his dark sleeve before sliding it back into place. "
            "He turns to you with the quiet, terrible calm of a man who has finished grieving in private. "
            "He asks only one final grace before the convoy rolls: that when Siona springs her ambush, the worm will not strike back to kill her."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Pledge your word as Atreides that Siona will live to inherit the broken empire.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo exhales a long, trembling breath that seems to lift thirty years from his bent shoulders, bowing with his hand over his heart as though knighted for one last vigil.",
                        "next": "b4_a08_e15",
                    },
                    {
                        "text": "Moneo stares back skeptically, reminding you that the primal worm inside your segments obeys ancient reflexes no polite royal pledge can always leash once fire strikes your hide.",
                        "next": "b4_a08_e16",
                    },
                    {
                        "text": "Your solemn oath gives Moneo peace, yet the sharp stillness in his eyes reveals he now expects to pay for his daughter's survival with his own body beside your cart.",
                        "next": "b4_a08_e09",
                    },
                ],
            },
            {
                "text": "Refuse false comfort and tell Moneo that Siona must earn her survival without royal shielding.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "After a brief wince, Moneo nods with grim desert resolve, accepting that a shielded rebel could never command the fierce authority required to steer humanity out of chaos.",
                        "next": "b4_a08_e16",
                    },
                    {
                        "text": "Grief briefly breaks Moneo's immaculate court poise; his voice cracks as he accuses you of turning even a father's dying plea into one more cruel test of genetic fitness.",
                        "next": "b4_a08_e09",
                    },
                    {
                        "text": "Your harsh refusal forces Moneo to harden his spine, unknowingly steeling him to shout the Fish Speaker battle cry when the bridge cables finally shear beneath his boots.",
                        "next": "b4_a08_e15",
                    },
                ],
            },
            {
                "text": "Ask Moneo to ride in a trailing carriage far behind your cart so he escapes the blast.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo smiles gently and refuses, insisting that a majordomo who watched the Golden Path through decades of terror will not abandon his Lord at the final turn of the road.",
                        "next": "b4_a08_e09",
                    },
                    {
                        "text": "Moneo bristles with fierce wounded honor, declaring that hiding in the rear convoy would brand him a coward before both the Fish Speakers and his own ruthless daughter.",
                        "next": "b4_a08_e15",
                    },
                    {
                        "text": "Your quiet attempt to spare Moneo reveals an unexpected truth: he has already written his farewell letters to Siona and hidden them inside the archive seal awaiting Dar-es-Balat.",
                        "next": "b4_a08_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e08",
        "title": "The Compass of the Blind Spot",
        "prose": (
            "In the pale atrium before the Dar-es-Balat lift, Hwi Noree stands beside your cart while Jessica's ancestral presence hums softly behind your temples. "
            "For three thousand five hundred years you navigated every empire, plague, and conspiracy by the blazing compass of prescience. "
            "Now, at the threshold of your last day, Siona's genetic shadow spreads across tomorrow like cool indigo ink, restoring the perilous gift your father Paul lost in Sietch Tabr: true surprise."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_hwi",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Celebrate the creeping darkness aloud to Hwi as humanity's liberation from locked futures.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi listens with luminous wonder, clasping her fingers together as she realizes your vast loneliness ends the very instant a human soul steps beyond every oracle's net.",
                        "next": "b4_a08_e16",
                    },
                    {
                        "text": "Hwi shivers slightly against the cool breeze, confessing gently that welcoming unknown danger feels noble only until you picture the real blood spilled inside that unmapped dark.",
                        "next": "b4_a08_e09",
                    },
                    {
                        "text": "Your joyful praise of blindness stirs an uneasy echo from Jessica within your mind, reminding you that unseen futures also shelter predators no Atreides can anticipate in time.",
                        "next": "b4_a08_e10",
                    },
                ],
            },
            {
                "text": "Confess to Hwi the quiet terror of stepping unarmed into an afternoon you cannot foresee.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi steps closer until her cheek nearly grazes your cowl, whispering that fear makes you gloriously human again after three millennia trapped behind divine armor.",
                        "next": "b4_a08_e09",
                    },
                    {
                        "text": "Hwi's tender concern briefly falters into alarm, forcing you to realize how frightening it is for mortal companions to hear the God Emperor admit he walks half-blind.",
                        "next": "b4_a08_e10",
                    },
                    {
                        "text": "Speaking your dread aloud disarms Jessica's critical scrutiny inside Other Memory, yet it alerts Hwi to the sheer imminence of the catastrophe hovering beyond the Dar-es-Balat seals.",
                        "next": "b4_a08_e16",
                    },
                ],
            },
            {
                "text": "Rely on cold Mentat geometry where oracle sight ends, calculating every bridge vector by reason.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Wind speed, cable tension, and Duncan Idaho's old tactical habits align cleanly in your mind, restoring crisp composure as Hwi admires the quiet steadiness returning to your gaze.",
                        "next": "b4_a08_e10",
                    },
                    {
                        "text": "Hwi gently lays a finger against your cart rail, chiding you softly that reducing your wedding day to ballistic geometry steals the last drop of tenderness left between you.",
                        "next": "b4_a08_e16",
                    },
                    {
                        "text": "Cold Mentat projection maps the sniper perches accurately, yet Jessica's ancestral whisper mocks how even now you cannot bear to surrender the illusion of complete mastery.",
                        "next": "b4_a08_e09",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the ragged rim of Siona's blind spot to verify how widely her shield spreads.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Like dawn breaking through black shutters, you sense her unseen lineage fanning across a billion future worlds, outrunning every mechanical hunter-seeker Kralizec could ever spawn.",
                        "next": "b4_a08_e16",
                    },
                    {
                        "text": "Pressing directly against the edge of the prescient void sends a white lance of migraine behind your temples, leaving Hwi rushing to steady a flask of cool water near your lips.",
                        "next": "b4_a08_e09",
                    },
                    {
                        "text": "At the faint periphery of Siona's shadow you glimpse a startling echo: Ixian no-ships drifting beyond all sight, proving mechanical craft and Atreides blood have already begun to converge.",
                        "next": "b4_a08_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e09",
        "title": "Descent Into the Buried Crypts",
        "prose": (
            "\"Dig deeply beneath Dar-es-Balat, scholars of the Scattering, and weigh my cruelty against the bones you did not have to bury.\" "
            "—The Dar-es-Balat Excavation Index. "
            "Heavy suspensor cables hum as your four-ton carriage sinks into the bone-dry granite vaults below Dar-es-Balat. "
            "Recycled desert air burns deliciously crisp along your ribbed flanks, carrying the sharp cinnamon tang of the vast hidden melange cisterns nearby. "
            "At the center of the low stone chamber glows the Ixian dictatel, its crystalline platen poised for the final entries of the Stolen Journals."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Breathe the dry crypt air deeply and command Moneo to seal all outer relays before dictation.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo throws the mechanical cutoff levers with brisk precision, severing every Ixian monitor cable so only ancient stone and silent crystal witness your concluding testimony.",
                        "next": "b4_a08_e17",
                    },
                    {
                        "text": "Moneo hesitates beside the relay console, warning that isolating the deep crypt completely leaves your convoy blind if sudden weather shifts or rebel strikes erupt above ground.",
                        "next": "b4_a08_e18",
                    },
                    {
                        "text": "As the last relay dies with a hollow click, Moneo examines the Ixian casing suspiciously, realizing the technocrats who forged this dictatel may have buried passive echoes inside its quartz.",
                        "next": "b4_a08_e19",
                    },
                ],
            },
            {
                "text": "Inspect the Ixian dictatel's optical core with Moneo to ensure no Tleilaxu or Ixian tamper lingers.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo opens the brass prism housing with steady hands; every facet gleams clean and unetched, confirming that your ridulian sheets will sleep untouched until distant centuries crack the vault.",
                        "next": "b4_a08_e18",
                    },
                    {
                        "text": "Moneo grumbles quietly as he tests the delicate lenses, remarking that your lifelong habit of buying tools from Ixian rivals always leaves a faint bitter taste inside sacred rooms.",
                        "next": "b4_a08_e19",
                    },
                    {
                        "text": "Your careful check uncovers a subtle Ixian maker's stamp hidden inside the housing—proof that even Ix's secret no-room engineers anticipated someone someday unearthing this subterranean confession.",
                        "next": "b4_a08_e17",
                    },
                ],
            },
            {
                "text": "Pause by the vault threshold to let Moneo witness the true depth of the hidden chamber.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo gazes along the dry granite ribs reminiscent of ancient Sietch Tabr, whispering in hushed reverence that you built one final desert cavern beneath a drowned world.",
                        "next": "b4_a08_e19",
                    },
                    {
                        "text": "The claustrophobic weight of buried stone tightens Moneo's chest; he urges you to finish the last crystal sheets swiftly before the storm clouds above make the Royal Road impassable.",
                        "next": "b4_a08_e17",
                    },
                    {
                        "text": "Watching Moneo measure the vault's hidden proportions, you realize he is memorizing the exact seismic geometry—not to betray you, but to verify that Siona never accidentally collapses it.",
                        "next": "b4_a08_e18",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Taste the vault's desiccated drafts to balance the subterranean humidity for thousand-year preservation.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every moisture membrane across your sandtrout hide reads the dry air like an ancient Fremen still-gauge; you guide Moneo to adjust one brass baffle until the vault becomes timelessly arid.",
                        "next": "b4_a08_e17",
                    },
                    {
                        "text": "The intoxicating dryness wakes fierce desert hunger deep inside your worm segments, making you sway violently against the stanchions until Moneo steadies the carriage brakes with strained arms.",
                        "next": "b4_a08_e18",
                    },
                    {
                        "text": "Your desert-honed senses detect trace seepage from an unmapped aquifer far beneath the granite floor—a slow geological clock guaranteeing these buried records will surface only in the proper millennium.",
                        "next": "b4_a08_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e10",
        "title": "Inkless Light on Ridulian Crystal",
        "prose": (
            "Thin wafers of ridulian crystal glide through the dictatel's silent beam, catching your thoughts directly as luminous geometric script without touching paper or ink. "
            "Moneo stands beside the receiving tray in gloved hands, stacking each completed sheet into a lead-lined plasteel case. "
            "Here rests the unedited heart of your three-millennia reign: every lonely joke, every deliberate cruelty, every bitter warning addressed to historians who will call you monster long after your dust blows dry."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_moneo",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Inscribe your unvarnished terror of Kralizec so future ages grasp why the Peace had to hurt.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Luminous characters race across the crystal wafer in stark, merciless clarity; Moneo reads three lines before averting his eyes, whispering that no honest historian will ever sleep soundly again.",
                        "next": "b4_a08_e18",
                    },
                    {
                        "text": "Moneo frowns slightly as he lifts the glowing sheet, warning that stark apocalyptic prophecies sound dangerously close to the excuses every common despot invents to justify his chains.",
                        "next": "b4_a08_e19",
                    },
                    {
                        "text": "Your chilling lines evoke the ghost of Princess Irulan's polished chronicles within your mind, exposing how cleanly truth curdles into myth the moment living ink turns to scripture.",
                        "next": "b4_a08_e20",
                    },
                ],
            },
            {
                "text": "Record an intimate tribute to Moneo's quiet courage and seal it before he can read the leaf.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even though you fold the wafer face down into the plasteel sleeve, Moneo catches the softening around your eyes and bows so deeply his silver hair brushes his knees.",
                        "next": "b4_a08_e19",
                    },
                    {
                        "text": "Moneo stiffens as you swiftly conceal the sheet, insisting dryly that humble servants belong in administrative footnotes rather than inside the immortal confessions of a god.",
                        "next": "b4_a08_e20",
                    },
                    {
                        "text": "Burying Moneo's name inside the secret journals ensures future Bene Gesserit archivists will dissect his devotion for centuries, turning his private heartbreak into an endless seminar riddle.",
                        "next": "b4_a08_e18",
                    },
                ],
            },
            {
                "text": "Weave deliberate contradictions into the margins so scholars must think rather than worship.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo chuckles softly as ironic paradoxes bloom across the translucent page, admiring how you plant barbed puzzles to stop future priests from building fresh dogmas atop your bones.",
                        "next": "b4_a08_e20",
                    },
                    {
                        "text": "Moneo sighs and sets the crystal wafer down with exasperation, arguing that playful riddles will only ensure weary scholars misread your hardest sacrifices as arrogant vanity.",
                        "next": "b4_a08_e18",
                    },
                    {
                        "text": "Each mischievous riddle you project masks a sharper ache: you are writing furiously to people not yet born because no living soul except Hwi can bear your whole truth.",
                        "next": "b4_a08_e19",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Channel Princess Irulan's crisp courtly diction to polish the final manifesto into enduring steel.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Irulan's lucid historian cadence steadies your surging thoughts, etching crystal paragraphs of luminous precision that Moneo stacks into the archive case with breathless quiet awe.",
                        "next": "b4_a08_e18",
                    },
                    {
                        "text": "Irulan's cool Corrino polish grates against the raw Fremen marrow beneath your words, forcing you to scrub two ornate lines before Moneo notices the abrupt tonal fracture.",
                        "next": "b4_a08_e19",
                    },
                    {
                        "text": "Borrowing your great-aunt's literary poise reveals a poignant symmetry across three millennia: the chronicler who once endured a loveless marriage now lends beauty to your final wedding eve.",
                        "next": "b4_a08_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e11",
        "title": "The Chorus of Dead Mothers",
        "prose": (
            "While Moneo fetches a fresh canister of blank ridulian sheets from the outer chamber, the silence beneath Dar-es-Balat fills with competing voices inside your blood. "
            "Lady Jessica's disciplined Bene Gesserit timbre spars sharply with your mother Chani's fierce desert cadence. "
            "One insists your journals must preserve statecraft and genetic lucidity; the other demands you confess the human heartbeat you buried under four tons of living sandtrout armor."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Side with Chani's desert honesty and etch the raw ache of every love you sacrificed.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Warmth floods your inner labyrinth as Chani's quiet approval steadies your hand; the dictatel captures lines of fierce mortal longing that humanize the Tyrant across distant millennia.",
                        "next": "b4_a08_e19",
                    },
                    {
                        "text": "Jessica's sharp rebuke slices through your tender prose, warning that sentimental confessions will hand hostile Bene Gesserit editors proof that the Golden Path dissolved into self-pity.",
                        "next": "b4_a08_e20",
                    },
                    {
                        "text": "Writing Chani's grief onto immortal crystal stirs a bitter twist inside your chest: the closest you ever came to her warmth again was an Ixian diplomat built inside a hidden room.",
                        "next": "b4_a08_e21",
                    },
                ],
            },
            {
                "text": "Follow Jessica's severe lucidity and frame your final pages as cold instruction in survival.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica's cool cadence shapes your dictatel entries into razor-edged aphorisms on hydraulic despotism, breeding diversity, and the necessity of scattering beyond every single throne.",
                        "next": "b4_a08_e20",
                    },
                    {
                        "text": "Chani's desert voice rises in stinging reproach inside your memory, asking why her son would rather be remembered as a brilliant lecture than as a boy who once wept in Sietch Tabr.",
                        "next": "b4_a08_e21",
                    },
                    {
                        "text": "Your clinical precision satisfies Jessica's ancestral rigor, yet when you review the glowing sheet you notice how coldly it mirrors the very Sisterhood manuals you spent centuries mocking.",
                        "next": "b4_a08_e19",
                    },
                ],
            },
            {
                "text": "Hold both mothers' grief in tension without letting either voice eclipse your sovereign judgment.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Desert tenderness and Bene Gesserit steel braid seamlessly onto the crystal leaf, creating a balanced testament that neither fanatics nor cold cynics can cleanly claim for themselves.",
                        "next": "b4_a08_e21",
                    },
                    {
                        "text": "Balancing two fierce lineages drains your concentration; the dictatel beam briefly blurs, leaving overlapping double-lines across the wafer that force you to begin the passage anew.",
                        "next": "b4_a08_e19",
                    },
                    {
                        "text": "In harmonizing Jessica and Chani, you notice a silent third witness watching from the back of memory—your twin Ghanima, smiling sadly at how hard you still work to justify your bargain.",
                        "next": "b4_a08_e20",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Open the deepest ancestral well so Jessica, Chani, and Ghanima co-sign the Golden Path's epitaph.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Three luminous generations converge through your living voice in serene accord, flooding the crystal wafer with an aching, crystalline wisdom that quiets every competing shadow in your blood.",
                        "next": "b4_a08_e19",
                    },
                    {
                        "text": "Opening the deep ancestral gates too abruptly nearly lets Alia's haunted anguish surge beside the mothers, forcing you to clamp down with ruthless prana-bindu control before the beam warps.",
                        "next": "b4_a08_e20",
                    },
                    {
                        "text": "Through the merged clarity of three dead women, you perceive a humbling truth: your immortality never rescued humanity from tragedy—it merely ensured tragedy would remain freely chosen.",
                        "next": "b4_a08_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e12",
        "title": "Hwi Beside the Glowing Wafer",
        "prose": (
            "Soft footsteps echo across the granite flags as Hwi Noree descends the service stair bearing a porcelain pot of pale melange tea. "
            "She sets the tray upon a basalt plinth beside the humming dictatel and watches golden light ripple across a freshly etched ridulian wafer. "
            "When her gaze alights upon a single unadorned sentence you inscribed solely for her, tears brim quietly along her lashes without spilling, honoring a tenderness neither time nor empire could touch."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Invite Hwi to press her own thumbprint beside the crystal line as your chosen witness.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi touches the cool crystal margin with reverent steadiness, sealing her mortal warmth alongside your immortal words so future ages will know the Tyrant once loved without conquest.",
                        "next": "b4_a08_e20",
                    },
                    {
                        "text": "Hwi draws her fingers back softly, murmuring that her brief presence should never risk distorting the austere historical record you suffered three millennia to leave behind.",
                        "next": "b4_a08_e21",
                    },
                    {
                        "text": "From the shadowed archway Moneo watches Hwi's gentle gesture in silent torment, realizing your love for her has made today's unavoidable sacrifice twice as heavy for both of you.",
                        "next": "b4_a08_e22",
                    },
                ],
            },
            {
                "text": "Erase the tender line cleanly so future enemies can never weaponize your devotion to Hwi.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi nods with heartbreaking understanding as the violet erasure beam wipes the crystal clear, whispering that what lives between two hearts needs no granite museum to endure.",
                        "next": "b4_a08_e21",
                    },
                    {
                        "text": "A quiet shadow crosses Hwi's luminous face as the sentence vanishes, revealing how deeply it hurts to see even your final private honesty subordinated to millennial statecraft.",
                        "next": "b4_a08_e22",
                    },
                    {
                        "text": "Though the wafer now gleams blank of her name, your own voice trembles half a note as you resume dictating—leaving a rhythmic fracture sharp scholars will someday wonder about.",
                        "next": "b4_a08_e20",
                    },
                ],
            },
            {
                "text": "Pour Hwi a quiet blessing in ancient Fremen tongue before lifting the tea bowl near your face.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi drinks the aromatic spice-tea solemnly, accepting the old Sietch Tabr hospitality rite as a truer wedding vow than any pageant awaiting along the Tuono highway.",
                        "next": "b4_a08_e22",
                    },
                    {
                        "text": "The steam rising from the hot tea makes your exposed sandtrout cheeks prickle sharply, startling Hwi into pulling the porcelain cup swiftly away with an apologetic intake of breath.",
                        "next": "b4_a08_e20",
                    },
                    {
                        "text": "Speaking the archaic Fremen blessing stirs an uncanny stillness in Moneo across the room, reminding him that Hwi is the sole soul alive to whom you speak like a mortal groom.",
                        "next": "b4_a08_e21",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Share with Hwi the sunlit Caladan sea-memory your ancestors guarded across ten thousand years.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cadence softens into salt wind, kelp beds, and gulls wheeling over Castle Caladan; Hwi closes her eyes in radiant peace, breathing the ocean neither of you will ever sail.",
                        "next": "b4_a08_e20",
                    },
                    {
                        "text": "Recalling Caladan's boundless water wakes an involuntary shudder of terror through your pre-worm segments, forcing you to cut the memory short before panic breaks the vault's hush.",
                        "next": "b4_a08_e21",
                    },
                    {
                        "text": "As Hwi listens entranced to your ancestral sea, you recognize with sudden bittersweet irony that she loves the vanished Atreides prince inside you far more than any Ixian programmer planned.",
                        "next": "b4_a08_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e13",
        "title": "The Spice Hoard That Outlives Gods",
        "prose": (
            "\"Hoard what men mistake for destiny, then die and let the vault door open onto their greed.\" "
            "—From the Final Crystal of Dar-es-Balat. "
            "Beyond the transcription room yawns an obsidian cistern holding a silent, cinnamon-sharp ocean of raw melange mined over three millennia. "
            "Moneo stands upon the iron catwalk staring down at enough spice to buy a hundred Great Houses ten times over. "
            "Inside your blood, Jessica's quiet calculation traces how this buried mountain will shatter Guild and Sisterhood monopolies long after your bones melt."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Dictate a cryptic coordinates cipher so neither Guild nor Sisterhood can seize the hoard lightly.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo records the layered mathematical key onto the final crystal leaf, admiring how the puzzle will compel starving factions to cooperate or destroy themselves before finding the spice.",
                        "next": "b4_a08_e21",
                    },
                    {
                        "text": "Moneo warns with a quiet frown that burying treasure behind clever riddles invites centuries of brutal excavation wars across Rakis long after Siona's generation turns to dust.",
                        "next": "b4_a08_e22",
                    },
                    {
                        "text": "Inside your blood, Jessica smiles darkly at your cipher, observing that any Sisterhood archivist patient enough to crack your code will immediately inherit your monopoly over the stars.",
                        "next": "b4_a08_e23",
                    },
                ],
            },
            {
                "text": "Instruct Moneo to leave an unadorned ledger showing how famine will drive humanity into the Scattering.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo enters the grim ration curves without hesitation, finally understanding that starving the old imperial centers is the hammer that breaks humanity free of single-planet dependence forever.",
                        "next": "b4_a08_e22",
                    },
                    {
                        "text": "Moneo grips the catwalk rail until his knuckles pale, protesting that watching whole star systems beg for melange feels more like vengeance than a shepherd's stern deliverance.",
                        "next": "b4_a08_e23",
                    },
                    {
                        "text": "The stark ration tables calm your Mentat conscience, yet Jessica whispers from Other Memory that even planned famine spawns warlords who will worship hunger as a fresh creed.",
                        "next": "b4_a08_e21",
                    },
                ],
            },
            {
                "text": "Scatter a handful of raw orange melange over the walkway and breathe the ancient desert fire.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sharp cinnamon dust curls around Moneo's boots as your ancient eyes brighten with wild blue luminance, reminding him that the real spice belongs to living worms rather than treasuries.",
                        "next": "b4_a08_e23",
                    },
                    {
                        "text": "Moneo coughs lightly in the potent melange cloud and steps back, murmuring that reckless theatrical gestures do nothing to answer who will guard these subterranean seals tomorrow.",
                        "next": "b4_a08_e21",
                    },
                    {
                        "text": "The stinging perfume triggers a sudden rush of longing through your sandtrout membranes, betraying to Moneo how desperately the beast beneath your skin anticipates returning to open sand.",
                        "next": "b4_a08_e22",
                    },
                ],
            },
            {
                "text": "[MENTAT] Project five centuries of post-tyrant melange scarcity to calibrate the vault's exact release triggers.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Market collapses, Tleilaxu axolotl breakthroughs, and Ixian navigation engines snap into clean mathematical alignment; you tune the seismic timer so Dar-es-Balat opens neither too early nor too late.",
                        "next": "b4_a08_e21",
                    },
                    {
                        "text": "Even razor-sharp Mentat calculus stumbles where Siona's unseen descendants scramble future trade lanes, forcing you to accept wide uncertainty margins while Moneo watches in tense silence.",
                        "next": "b4_a08_e22",
                    },
                    {
                        "text": "Your economic projection exposes an ironical footnote: the Bene Gesserit will survive the coming Famine Times primarily by trading secrets salvaged from the very vault you are sealing today.",
                        "next": "b4_a08_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e14",
        "title": "Riddles for the Unborn Archaeologists",
        "prose": (
            "Before the dictatel cools, you lean forward upon your armored carriage to etch the stinging marginal notes meant to haunt future translators. "
            "Inside your blood, Lady Jessica watches closely while the distant, cracked echo of St. Alia whispers cautionary laughter from the outer dark. "
            "You know how relentlessly Reverend Mothers and imperial archivists flatten living fire into pious commentary, so every final aphorism is sharpened like a crysknife hidden inside velvet prose."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Taunt future Bene Gesserit translators directly for failing to see why a god bred his killers.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica concedes with a dry ancestral sigh that your barbed provocation will pierce Wallach IX's complacency faster than any polite treatise ever could across fifteen hundred quiet years.",
                        "next": "b4_a08_e22",
                    },
                    {
                        "text": "Jessica's pride flares sharply behind your eyes as she chides you for mocking the very discipline of observation and endurance that kept your own Atreides line from madness.",
                        "next": "b4_a08_e23",
                    },
                    {
                        "text": "Alia's ghostly whisper applauds your venomous wit from the back of memory, unsettling you with the reminder of how easily righteous mockery slides toward bitter isolation.",
                        "next": "b4_a08_e24",
                    },
                ],
            },
            {
                "text": "Write a stark, humble warning about Abomination and the trap of absolute power for future readers.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica grows tenderly solemn within your mind while Alia's restless phantom quiets at last, honored that you refused to disguise the true spiritual price paid for pre-born memory.",
                        "next": "b4_a08_e23",
                    },
                    {
                        "text": "Jessica worries that confessing your lifelong battle against inner swarms will arm hostile priests to dismiss the entire Golden Path as the fevered delirium of a possessed mutant.",
                        "next": "b4_a08_e24",
                    },
                    {
                        "text": "Your sober warning rings truer than any boast, yet it forces you to confront an aching doubt: whether Siona's untaught rebels can keep tyranny dead without remembering its scent.",
                        "next": "b4_a08_e22",
                    },
                ],
            },
            {
                "text": "Close the journals with an unfinished sentence that leaves the final meaning to the Scattering.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The dictatel beam flickers out mid-cadence, leaving white crystal space beneath your final clause; Jessica acknowledges that an open ending refuses to imprison tomorrow inside your voice.",
                        "next": "b4_a08_e24",
                    },
                    {
                        "text": "Jessica bristles at the deliberate theatrical truncation, insisting that half-finished oracle riddles merely guarantee ten rival cults will shed blood arguing over your missing final verb.",
                        "next": "b4_a08_e22",
                    },
                    {
                        "text": "Leaving the last crystal leaf incomplete gives you an exhilarating rush of mortal relief—for the first time in thirty-five hundred years, someone else must write the next line.",
                        "next": "b4_a08_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e15",
        "title": "Dust of the Old Erg Under Glass",
        "prose": (
            "In a quiet alcove off the crystal gallery stands a sealed plasteel reliquary containing a patched Fremen stillsuit, weathered sand-compactor, and twin maker hooks scarred by Sietch Tabr's ancient dunes. "
            "Moneo holds up a glowglobe so amber light glides across the scarred titanium barbs. "
            "Inside your living hide, millions of dormant sandtrout stir faintly toward the vanished dry ocean of old Arrakis while Chani's ancestral memory tastes salt, creosote, and fierce desert wind."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_chani",
        "options": [
            {
                "text": "Instruct Moneo to bury the maker hooks beside the journals so future wanderers recall how worms are ridden.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo unlocks the glass cabinet with reverent care and places the scarred hooks atop your crystal cases, recognizing a quiet promise that Shai-Hulud's desert craft will someday awaken again.",
                        "next": "b4_a08_e23",
                    },
                    {
                        "text": "Moneo hesitates before touching the brittle relic, objecting softly that museum artifacts cannot resurrect true desert grit once green rivers have softened every bone on Rakis.",
                        "next": "b4_a08_e24",
                    },
                    {
                        "text": "As the hooks clink softly against the plasteel journal lid, Chani's fierce ghost laughs gently inside your chest at how thoroughly you turned your own tomb into a sandrider's primer.",
                        "next": "b4_a08_e17",
                    },
                ],
            },
            {
                "text": "Leave the stillsuit untouched behind glass as proof that the old desert died to buy humanity time.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo lowers the glowglobe thoughtfully, accepting your unsentimental clarity that the Golden Path demanded breaking even the fiercest desert nobility before scattering its seed to the stars.",
                        "next": "b4_a08_e24",
                    },
                    {
                        "text": "Moneo lingers wistfully by the sealed case, murmuring that burying nostalgia behind transparent armor feels colder than letting the honest grit of the past turn back to sand.",
                        "next": "b4_a08_e17",
                    },
                    {
                        "text": "Turning away from the patched stillsuit stings Chani's quiet presence in your blood, reminding you how completely your transformation estranged you from the lean boy who once ran the erg.",
                        "next": "b4_a08_e23",
                    },
                ],
            },
            {
                "text": "Ask Moneo whether Siona ever touched these relics during her midnight raid on your archives.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A flash of proud memory warms Moneo's tired eyes; he admits Siona once lingered ten minutes studying the maker hooks, instinctively sensing the wild strength waiting inside the dry Sareer.",
                        "next": "b4_a08_e17",
                    },
                    {
                        "text": "Moneo answers stiffly that his daughter cared only for breaking your spy ledgers during her raid, refusing to romanticize the museum trophies stacked beneath your throne.",
                        "next": "b4_a08_e23",
                    },
                    {
                        "text": "Mentioning Siona's raid makes Moneo glance back toward the vaulted stairs, acutely aware that the girl who stole your journals once is now waiting in wet hills to steal your breath.",
                        "next": "b4_a08_e24",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Attune your sandtrout hide to the faint scent of ancient spice-blow still clinging to the hooks.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A deep sub-audible thrum vibrates from your ribbed belly through the granite floor, answering the oldest rhythm of Arrakis as Moneo steadies himself against the trembling alcove wall in awe.",
                        "next": "b4_a08_e23",
                    },
                    {
                        "text": "The ancient worm-hunger surges so fiercely beneath your chest that your jaw clenches shut, forcing Moneo to dim the glowglobe and step back until your human face regains command.",
                        "next": "b4_a08_e24",
                    },
                    {
                        "text": "Through the sensory resonance of your living skin, you feel the exact pearl of awareness each sandtrout will carry into the dry dunes—an endless dreaming echo that will outlive every empire.",
                        "next": "b4_a08_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e16",
        "title": "Sealing the Moisture Locks of Dar-es-Balat",
        "prose": (
            "The final plasteel chest clicks into its recessed granite cradle, and dry nitrogen sighs softly through the subterranean vents. "
            "Moneo grips the heavy spoked locking wheel of Dar-es-Balat's inner barrier, muscles corded along his weathered forearms as the massive seismic doors glide inward. "
            "Hwi Noree waits quietly near the ascending suspensor lift, holding her dark cloak tight against the chill while three thousand five hundred years of memory slip permanently beneath the earth."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Order Moneo to engage the geological lock permanently so not even your own hand can reopen it.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo drives the sheared locking pin flush into the stone frame with one steady blow, sealing the Stolen Journals inside a timeless silence that belongs entirely to unborn centuries.",
                        "next": "b4_a08_e24",
                    },
                    {
                        "text": "Moneo pauses half a turn short of the shear-pin, protesting softly that destroying the last administrative key leaves no recourse if a sudden flood breaches the lower strata tomorrow.",
                        "next": "b4_a08_e17",
                    },
                    {
                        "text": "Hearing the irreversible metallic snap echo down the granite hall, Hwi closes her eyes in quiet understanding—recognizing that you have just closed the final chapter of your own reign.",
                        "next": "b4_a08_e18",
                    },
                ],
            },
            {
                "text": "Pause beside the closing seam and thank Moneo quietly for forty years of unfailing guardianship.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo's composure breaks for one fierce, dignified heartbeat; he presses his forehead lightly against the cool flank of your cart and whispers that serving your terrible vision honored his whole life.",
                        "next": "b4_a08_e17",
                    },
                    {
                        "text": "Moneo turns his face hastily toward the locking wheel to hide sudden tears, insisting gruffly that a majordomo expects crisp orders on convoy morning rather than tender farewells.",
                        "next": "b4_a08_e18",
                    },
                    {
                        "text": "Your unprecedented gratitude reaches Hwi by the lift doors, confirming beyond every polite doubt that Moneo knows far more about today's hidden destination than any courtier dares confess.",
                        "next": "b4_a08_e24",
                    },
                ],
            },
            {
                "text": "Verify the surface vibration gauges with Moneo before lifting back toward the gathering storm.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo reads off clean dry-chamber pressure and steady bedrock seals, then gestures crisply toward the waiting lift as distant thunder vibrates faintly down the vertical granite shaft.",
                        "next": "b4_a08_e18",
                    },
                    {
                        "text": "Moneo taps the fluctuating barometric dial with grim frustration, warning that atmospheric pressure above Dar-es-Balat has plunged fast enough to guarantee heavy rain before noon.",
                        "next": "b4_a08_e24",
                    },
                    {
                        "text": "The seismic needles tremble faintly from heavy traffic moving along the northern ridge—too light for Fish Speaker armor, yet unmistakably rhythmic like small teams hoisting heavy weapons.",
                        "next": "b4_a08_e17",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Press your sensitive dermal plates against the stone seam to verify every moisture barrier holds tight.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your pre-worm hide reads microscopic thermal currents through three meters of granite, confirming zero water intrusion as Moneo nods in silent relief and signals the lift ascent.",
                        "next": "b4_a08_e24",
                    },
                    {
                        "text": "A stray bead of condensation near the outer airlock hisses like acid against your ridge plate, drawing a sharp protective cry from Hwi as you recoil swiftly into the carriage frame.",
                        "next": "b4_a08_e17",
                    },
                    {
                        "text": "Through the cold bedrock you feel the deep underground river feeding the Idaho basin miles away—the ancient enemy of your species roaring patiently toward your final afternoon.",
                        "next": "b4_a08_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e17",
        "title": "Banners Unfurled on the Royal Road",
        "prose": (
            "\"The God Emperor rolled down from Dar-es-Balat under a sky the color of wet slate, and every banner snapped like a warning whip.\" "
            "—Oral Chronicle of the Last Procession. "
            "Your armored Ixian cart emerges onto the broad basalt crown of the Royal Road leading toward ancient Tuono. "
            "Towering thunderheads boil across the western horizon in open defiance of imperial weather grids. "
            "Moneo takes his brisk marching pace beside your bronze fenders while Fish Speaker pennants crack violently in cold damp wind smelling of bruised cedar and coming rain."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Command the Fish Speaker banners held high and advance at steady ceremonial speed into the wind.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo raises his baton without hesitation; silver horns answer along the causeway as the royal column rolls steadily toward the dark valley like an unstoppable tide of history.",
                        "next": "b4_a09_e01",
                    },
                    {
                        "text": "Moneo strides closer to shout above the rising gusts, urging you to double the escort pace and reach Tuono's dry stone keep before those black squalls break over your bare flanks.",
                        "next": "b4_a09_e02",
                    },
                    {
                        "text": "Holding strict ceremonial pace reassures the cheering roadside villages, yet Hwi notes from beneath her cloak how cleanly your rigid timetable delivers the convoy straight onto the rebels' mark.",
                        "next": "b4_a05_e01",
                    },
                ],
            },
            {
                "text": "Trim the escort vanguard back so fewer young Fish Speakers ride near the forward bridge span.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo reads your quiet mercy in an instant and relays terse hand-signals, sparing two whole platoons of devout women from standing beside your carriage when the valley turns lethal.",
                        "next": "b4_a09_e02",
                    },
                    {
                        "text": "Moneo frowns at the sudden thinning of your outer screen, arguing that stripping away forward scouts violates every security code he swore upon the Golden Path to maintain.",
                        "next": "b4_a05_e01",
                    },
                    {
                        "text": "Pulling the vanguard back leaves an eerie corridor of empty basalt ahead—a silent stage clearance that causes alert Fish Speaker captains to exchange puzzled, uneasy glances behind you.",
                        "next": "b4_a09_e01",
                    },
                ],
            },
            {
                "text": "Lean slightly toward the western ridge to scent the wild desert dust still surviving beneath the storm.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through the damp river mist you catch one clean ribbon of dry Sareer grit carried off the high wall, steadying your ancient blood as Moneo watches with respectful silence.",
                        "next": "b4_a05_e01",
                    },
                    {
                        "text": "Cold moisture rolls straight across the causeway instead, stinging your nostrils with raw wet pine and drawing a sharp hiss from your throat that makes Moneo brace beside the canopy.",
                        "next": "b4_a09_e01",
                    },
                    {
                        "text": "Your brief turn toward the western cliffs catches Hwi's observant gaze; she follows your eyes up to the wet crags and silently understands you are measuring where hidden watchers perch.",
                        "next": "b4_a09_e02",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Ride the cart's low vibrations along the basalt highway as though steering a maker across storm-swept dunes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every wheel tremor reads like deep desert sand beneath your ribs; you balance four tons of pre-worm mass with effortless Fremen grace while Moneo strides tall beside your roaring track.",
                        "next": "b4_a09_e01",
                    },
                    {
                        "text": "The metallic whine of Ixian suspensors mocks old desert memory, triggering an irritable lash of your tail segment that splashes mud across the hems of nearby Fish Speaker guards.",
                        "next": "b4_a09_e02",
                    },
                    {
                        "text": "Attuning yourself to the roadbed vibration reveals a subtle acoustic hollowness far ahead—the resonant steel hum of the great suspension bridge vibrating under rising canyon wind.",
                        "next": "b4_a05_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e18",
        "title": "The Weather Satellites Fall Silent",
        "prose": (
            "Half a league down the Royal Road, Moneo jogs up beside your wheel housing with a rain-speckled telemetry strip flapping in his fist. "
            "The orbital weather-control satellites stationed above the Idaho watershed have drifted cleanly off-grid—neither broken by storm nor hijacked by clumsy force, but subtly silenced by Ixian-grade override codes. "
            "Dense maritime cloudbanks surge unimpeded across the gorge ahead while distant lightning illuminates the wet granite cliffs flanking Tuono's valley."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Smile calmly at the telemetry strip and forbid Moneo from summoning emergency orbital overrides.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo pockets the damp strip without arguing, recognizing that the weather failure is neither accident nor surprise, and quietly orders the attendants to ready the oilskin weather-shield.",
                        "next": "b4_a09_e02",
                    },
                    {
                        "text": "Moneo's composure cracks into urgent alarm; he pleads that rolling unarmed into a deliberate downpour violates the most elementary survival law of your three-millennia physiology.",
                        "next": "b4_a09_e03",
                    },
                    {
                        "text": "Your serene acceptance chills Moneo's spine—it confirms Ixian technicians or Guild conspirators lent quiet hardware to the very ambush his daughter is now springing ahead.",
                        "next": "b4_a05_e02",
                    },
                ],
            },
            {
                "text": "Dispatch an immediate cipher demanding Ix and the Spacing Guild account for the orbital drift.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo relays the blistering imperial ultimatum through the field commline, buying nervous discipline across the convoy while forcing every off-world embassy to sweat behind their no-screens.",
                        "next": "b4_a09_e03",
                    },
                    {
                        "text": "Static crackles back from the orbital relay stations; Moneo lowers the handset with dark irony, observing that even the Tyrant's wrath can no longer outrun a storm already breaking overhead.",
                        "next": "b4_a05_e02",
                    },
                    {
                        "text": "The delayed reply from Ix carries suspiciously polished apologies, proving the technocrats already wagered heavily on a post-Leto universe and left the sky open on purpose.",
                        "next": "b4_a09_e02",
                    },
                ],
            },
            {
                "text": "Order the armored cart's bronze storm-hood raised halfway so you can still watch the darkening sky.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Heavy hinged plates swing smoothly over your upper segments, shielding your vulnerable hide while leaving your ancient human face free to drink the cold electric wind of the coming tempest.",
                        "next": "b4_a05_e02",
                    },
                    {
                        "text": "Moneo objects sharply that half-closed armor leaves water channels exposed along your flanks, struggling manually with the stiff brass latches as wind gusts whip his grey cloak.",
                        "next": "b4_a09_e02",
                    },
                    {
                        "text": "Raising the bronze shield halfway casts deep shadow across your cowl, preventing roadside observers—and distant scopes along the cliffs—from reading whether you ride in dread or triumph.",
                        "next": "b4_a09_e03",
                    },
                ],
            },
            {
                "text": "[MENTAT] Trace the orbital telemetry drift backwards to identify which faction coordinated the weather blackout.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Harmonic phase errors betray an unmistakable signature: Fish Speaker insider authorization paired with Ixian timing, proving Nayla opened the sky herself under your own ancient command to obey Siona.",
                        "next": "b4_a09_e02",
                    },
                    {
                        "text": "Three contradictory relay logs scramble your rapid deduction; the storm front arrives faster than clean proof, leaving Moneo gripping your carriage rail with tightened jaw.",
                        "next": "b4_a09_e03",
                    },
                    {
                        "text": "Decoding the silent satellites yields a grimly amused insight: the Guild Steersmen watched the storm build from orbit and dared not intervene lest their spice rations vanish even sooner.",
                        "next": "b4_a05_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e19",
        "title": "Hwi Beneath the Oilskin Canopy",
        "prose": (
            "Wind gusts tug fiercely at the dark oilskin awning stretched over your royal carriage as the basalt road tilts downward toward the misty Idaho valley. "
            "Hwi Noree sits tucked beside the warm bronze handrail near your face, her dark hair blown across her cheek and her cloak smelling of damp wool and rosemary. "
            "Watching a faint shiver race across your ribbed segments at each distant crack of thunder, she asks with quiet courage whether the water waiting below truly frightens the ancient worm inside you."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Admit honestly to Hwi that the worm recoils from water while the man inside longs for peace.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi rests her warm forehead gently against the cool edge of your cart rail, honoring your split nature with tender stillness as rain-heavy mist washes across the stone milestones.",
                        "next": "b4_a09_e03",
                    },
                    {
                        "text": "Hwi's bright eyes darken with quiet anguish; she begs softly to know why a soul exhausted by three thousand years of solitude cannot simply turn the wheels back toward dry stone.",
                        "next": "b4_a09_e04",
                    },
                    {
                        "text": "Walking just outside the awning's edge, Moneo overhears your rare admission and lengthens his stride abruptly, fiercely guarding his composure against the ache of your honesty.",
                        "next": "b4_a05_e03",
                    },
                ],
            },
            {
                "text": "Reassure Hwi with serene detachment that death for a sandworm is merely awakening into many dreams.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi listens captivated as you describe pearls of awareness scattering back into living desert dust, her mortal fear easing into luminous wonder beside your colossal frame.",
                        "next": "b4_a09_e04",
                    },
                    {
                        "text": "Hwi shakes her head softly against the canvas snap, whispering that cosmic metaphors of endless dreaming feel heartbreakingly cold beside the warmth of a single shared afternoon.",
                        "next": "b4_a05_e03",
                    },
                    {
                        "text": "Your poetic calm hides a stinging realization: while your pearls of awareness will sleep for ages inside future worms, Hwi's brief, radiant consciousness has only this single mortal flame.",
                        "next": "b4_a09_e03",
                    },
                ],
            },
            {
                "text": "Urge Hwi to tell you of Ix's subterranean gardens so her voice drowns out the rising thunder.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi paints miniature terraces of moss, copper lamps, and quiet water-chimes in her musical voice, carving a bright island of human warmth inside the grim advance toward the river.",
                        "next": "b4_a05_e03",
                    },
                    {
                        "text": "Hwi begins speaking of home, then falters as the memory of her uncle Malky's calculating shadow intrudes, reminding both of you that even her tenderness was forged as a weapon.",
                        "next": "b4_a09_e03",
                    },
                    {
                        "text": "Listening to Hwi's gentle storytelling lulls Moneo's vigilance for two paces—long enough for him to miss a brief glint of binoculars blinking twice on the wet ridge ahead.",
                        "next": "b4_a09_e04",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Speak a forgotten wedding hymn from ancient Earth so Hwi hears the deepest music of mankind.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Millennia dissolve beneath your resonant ancient verse; tears of pure joy shine on Hwi's cheeks as she realizes no monarch in human history ever offered a bride so vast a gift.",
                        "next": "b4_a09_e03",
                    },
                    {
                        "text": "Too many archaic tongues crowd behind your palate at once, twisting the tender cadence into a booming, alien resonance that startles the nearby carriage attendants into fearful silence.",
                        "next": "b4_a09_e04",
                    },
                    {
                        "text": "The forgotten bridal song moves Moneo to quiet awe beside your wheel, yet it also reminds him with chilling clarity that you are performing your wedding vows right now because Tuono will never see them.",
                        "next": "b4_a05_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e20",
        "title": "Hymns of the Marching Fish Speakers",
        "prose": (
            "Three disciplined columns of Fish Speaker guards swing along the wet basalt causeway in iron step, singing an ecstatic wedding liturgy whose refrain echoes off the wooded hills. "
            "Their eyes shine with fierce devotion to the God Emperor who granted them empire, peace, and Siaynoq. "
            "Moneo marches tight-lipped beside your fender, bitterly aware that one of their own—fanatical Nayla—already crouches somewhere ahead with a lasgun pointed at your path under Siona's command."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Let the Fish Speakers sing unbroken so their fierce harmony steadies the convoy against coming shock.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The swelling choir rises cleanly over the muttering thunder, filling the highway with unbroken cohesion as Moneo lifts his chin and matches his stride to their ancient battle cadence.",
                        "next": "b4_a09_e04",
                    },
                    {
                        "text": "Moneo grimaces at the ecstatic chorus, muttering beside your fender that blind liturgical rapture will only turn to bloody hysteria the moment their living god falls from the bridge.",
                        "next": "b4_a09_e05",
                    },
                    {
                        "text": "The roaring hymn echoes straight up the gorge walls, masking the faint whine of charging lasgun capacitors waiting along the wet basalt ledge where Siona watches the road.",
                        "next": "b4_a05_e04",
                    },
                ],
            },
            {
                "text": "Signal Moneo to hush the hymns and impose grim Fremen silence across the remaining march.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo's crisp hand-sweep cuts the singing dead; in the sudden stark quiet every bootfall sounds crisp and alert, restoring the wary discipline of desert raiders approaching hostile ground.",
                        "next": "b4_a09_e05",
                    },
                    {
                        "text": "Cutting off the sacred wedding chant bewilders the senior Fish Speaker officers, whose uneasy whispers ripple rapidly down the flanks as they wonder what dark omen offended their Lord.",
                        "next": "b4_a05_e04",
                    },
                    {
                        "text": "In the eerie silence that follows, you hear wind rushing loudly beneath the distant suspension arches—and Moneo catches the subtle pause in the birdsong along the northern pines.",
                        "next": "b4_a09_e04",
                    },
                ],
            },
            {
                "text": "Remind Moneo softly that Fish Speaker armies were built to scatter humanity once the leash snaps.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo nods gravely as he scans the fierce, self-reliant women striding around your carriage, appreciating that their fierce cohesion will carry human colonies across uncharted galaxies after the fall.",
                        "next": "b4_a05_e04",
                    },
                    {
                        "text": "Moneo scowls at your cool detachment, reminding you that breaking the leash over millions of armed believers usually buys decades of civil fire before anyone builds peaceful ships.",
                        "next": "b4_a09_e04",
                    },
                    {
                        "text": "Your unsentimental remark makes Moneo glance back toward the trailing banners with sudden pity, seeing these devout women not as royal protectors but as the wild seed of tomorrow's storms.",
                        "next": "b4_a09_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e21",
        "title": "Museum Fremen Along the Causeway",
        "prose": (
            "Near the stone shrine overlooking the valley bend, a cluster of Museum Fremen kneels in bright woven mock-stillsuits, tossing dried yellow spice-blossoms across the damp basalt before your rolling wheels. "
            "Their faces gleam with theatrical piety wholly untouched by thirst or sandstorm. "
            "Inside your ancestral mind, Lady Jessica exchanges a sharp look of sorrow with Naib Stilgar's stern ghost, mourning how three millennia of safe canals tamed the fiercest warriors the cosmos ever bred."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Acknowledge the kneeling reenactors with a brief blessing so their quiet myth survives the coming upheaval.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your dignified nod sends ripples of tearful relief through the roadside villagers; Jessica observes quietly within your blood that gentle ritual sometimes shelters memory until harsh seasons wake it.",
                        "next": "b4_a09_e05",
                    },
                    {
                        "text": "Stilgar's fierce ancestral voice snarls in disgust inside your skull, cursing painted actors who wear fake catchpockets in the rain while forgetting the sacred law of water.",
                        "next": "b4_a09_e06",
                    },
                    {
                        "text": "Bowing mildly to the costumed crowd masks a sharp pang of guilt: you deliberately hollowed out their desert soul so no second Jihad could ever ignite before humanity learned to scatter.",
                        "next": "b4_a05_e05",
                    },
                ],
            },
            {
                "text": "Roll past the painted crowd in cold silence, refusing to dignify counterfeit desert piety.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's stern shade approves your stony contempt as your carriage crushes the wilted blossoms under bronze treads, reminding the roadside watchers that real endurance is never earned by costume.",
                        "next": "b4_a09_e06",
                    },
                    {
                        "text": "Jessica reproves your icy disdain inside Other Memory, pointing out that mocking ordinary folk for growing soft inside the very peace you enforced is unworthy of an Atreides.",
                        "next": "b4_a05_e05",
                    },
                    {
                        "text": "Among the hushed, offended reenactors one lean youth keeps his gaze locked coolly on your cowl—a quiet reminder that rebel sympathies have already spread far beyond Siona's small cell.",
                        "next": "b4_a09_e05",
                    },
                ],
            },
            {
                "text": "Recall aloud to Jessica how hunger and restored dunes will forge harder children than old Tabr knew.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica and Stilgar both grow still within your blood, recognizing that once your sandtrout reclaim Rakis, softness will evaporate faster than rainwater on hot erg stone.",
                        "next": "b4_a05_e05",
                    },
                    {
                        "text": "Jessica counters briskly inside your mind that romanticizing future hardship ignores the millions of innocent farmers who will watch their terraced orchards wither back into sterile dust.",
                        "next": "b4_a09_e05",
                    },
                    {
                        "text": "Speaking of returning deserts under darkening skies stirs an unsettling thrill through your pre-worm hide—as if the landscape itself already tastes the salt of your impending dissolution.",
                        "next": "b4_a09_e06",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Let Naib Stilgar's old sietch cadence resonate quietly within you to honor the last true Fremen.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Stilgar's gravelly Tabr blessing fills your inward silence with crisp dry clarity, restoring the clean, unblinking warrior honor of the desert as the mist-wrapped gorge opens ahead.",
                        "next": "b4_a09_e05",
                    },
                    {
                        "text": "Stilgar's ancient loyalty clashes violently with your memory of Duncan's rebellion against him, stirring an abrupt surge of grief that tightens your throat beneath the bronze weather-hood.",
                        "next": "b4_a09_e06",
                    },
                    {
                        "text": "Calling Stilgar's stern shade forward makes Jessica whisper a sharp truth: of everyone alive along this road today, Siona alone carries the untamed ferocity the old Naib would recognize.",
                        "next": "b4_a05_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e22",
        "title": "First Raindrops on Living Hide",
        "prose": (
            "\"Water is the knife my body fears most, yet only rain can wash a god clean back into sand.\" "
            "—The Stolen Journals, Last Unsealed Note. "
            "Heavy silver drops suddenly break from the bruised clouds and spatter across the basalt highway. "
            "Two fat droplets blow beneath the royal awning and strike the rim of your cowl, hissing faint wisps of bitter blue smoke across your sandtrout membranes like molten needles. "
            "Moneo lunges forward to pull the bronze shield down tight while Hwi gasps softly at the acrid scent of burning flesh."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Endure the burning drops calmly and steady Moneo's frantic hands on the bronze canopy latches.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your serene command arrests Moneo's panic; his trembling fingers lock the bronze rain-hood swiftly into place while Hwi gently blots stray mist from the outer ledge with her scarf.",
                        "next": "b4_a09_e06",
                    },
                    {
                        "text": "Even as you speak calmly, an involuntary spasm shudders along your armored spine, confirming Moneo's worst fear that the squall is already eroding your focus before the bridge.",
                        "next": "b4_a09_e07",
                    },
                    {
                        "text": "Suppressing the sharp acid sting with prana-bindu discipline impresses Moneo deeply, yet Hwi reads the pale tightness around your mouth and realizes how lethal the swollen river ahead truly is.",
                        "next": "b4_a05_e06",
                    },
                ],
            },
            {
                "text": "Order the cart sealed tight and command the column to press swiftly toward the bridge span.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Brass gaskets hiss shut against the thickening downpour; Moneo waves the drivers forward at brisk speed as sheets of silver rain lash across the gleaming stone incline.",
                        "next": "b4_a09_e07",
                    },
                    {
                        "text": "Moneo shouts through the closing slit that speeding across rain-slicked basalt risks sliding the four-ton carriage straight through the guardrails long before reaching Tuono's side.",
                        "next": "b4_a05_e06",
                    },
                    {
                        "text": "Driving faster through the rain brings the high suspension span looming into sight ten minutes early—catching half the escort lagging behind while Hwi braces quietly against the shaking frame.",
                        "next": "b4_a09_e06",
                    },
                ],
            },
            {
                "text": "Ask Hwi to pull the dry cloak tighter around herself so the squall chills neither her nor Moneo.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Touched by your concern amid your own burning pain, Hwi draws her cloak closer and slips a warm dry hand briefly over Moneo's chilled wrist in shared quiet solidarity.",
                        "next": "b4_a05_e06",
                    },
                    {
                        "text": "Hwi protests tenderly against your self-neglect, insisting that dry wool matters nothing beside the smoking silver blisters raising across your exposed brow.",
                        "next": "b4_a09_e06",
                    },
                    {
                        "text": "Your gentle care for two doomed companions softens Moneo's weathered face into sudden devastation, revealing that he still secretly hoped until this rain fell that you might change your mind.",
                        "next": "b4_a09_e07",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Tighten your living sandtrout plates in rhythmic overlap to shed the stinging squall like desert armor.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Millions of symbiotic cells interlock into a seamless pearl-grey carapace that turns every stray raindrop into harmless steam, leaving Moneo breathless at the primordial power you still command.",
                        "next": "b4_a09_e06",
                    },
                    {
                        "text": "Forcing your sandtrout hide into emergency defense triggers a violent reflex roll through the carriage springs, nearly pitching Moneo onto the wet road before he catches the grab-bar.",
                        "next": "b4_a09_e07",
                    },
                    {
                        "text": "Locking your dermal membranes tight keeps the sky's rain at bay, yet it reveals a chilling certainty inside your cells: no symbiotic armor on earth could survive immersion in the Idaho River.",
                        "next": "b4_a05_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e23",
        "title": "The Scent of Wet Cedar and Duncan's Ghost",
        "prose": (
            "Rain curtains thin briefly as the Royal Road curves around a towering basalt shoulder, revealing dense wet cedars clinging to the cliffs above the foaming Idaho River gorge. "
            "Ozone, crushed pine resin, and cold river spray flood the carriage air. "
            "Even where Siona's genetic shield swallows every prescient thread, you sense the unmistakable, stubborn human presence of Duncan Idaho perched somewhere high in those dark evergreens—an old swordmaster keeping one last violent promise."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_hwi",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Speak softly to Hwi of Duncan Idaho's fierce loyalty across a hundred ghola lifetimes.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi bows her head with aching grace, understanding that you forgive both Duncan's rebellion and her brief night of warmth with him as threads belonging to the same human fire.",
                        "next": "b4_a09_e07",
                    },
                    {
                        "text": "A flush of quiet guilt rises along Hwi's throat; she whispers that she never meant her compassion for Duncan to sharpen the blade he now holds above your road.",
                        "next": "b4_a09_e08",
                    },
                    {
                        "text": "Praising Duncan's defiant soul calms Hwi's heart, yet it leaves an unspoken irony lingering in the mist: the very faithfulness you cherished in him guarantees he will not flinch today.",
                        "next": "b4_a05_e07",
                    },
                ],
            },
            {
                "text": "Scan the dripping pine ridges openly so whoever watches through lenses knows you come unbowed.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your steady blue-in-blue gaze sweeps calmly across the black cliff line; Hwi watches your regal stillness with solemn pride, knowing the Atreides hawk will never cower before its hunters.",
                        "next": "b4_a09_e08",
                    },
                    {
                        "text": "Hwi catches your sleeve lightly in dismay, fearing that presenting your unshielded face to the rain-swept heights invites an immediate sniper bolt before the procession even touches the bridge.",
                        "next": "b4_a05_e07",
                    },
                    {
                        "text": "Your deliberate stare fixes precisely upon a wet cedar outcrop three hundred meters up—making an unseen watcher freeze half a breath behind cold optical glass in startled awe.",
                        "next": "b4_a09_e07",
                    },
                ],
            },
            {
                "text": "Weigh whether Duncan's outrage will anchor Siona's new world or fracture it into bitter faction.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mentat probability confirms an odd harmony: Duncan's archaic Atreides honor and Siona's fierce future-blindness will balance each other cleanly once the dust settles over Rakis.",
                        "next": "b4_a05_e07",
                    },
                    {
                        "text": "Hwi gently challenges your clinical calculus, reminding you that two stubborn souls forged in hatred of a god rarely build serene marriages once their shared enemy disappears.",
                        "next": "b4_a09_e07",
                    },
                    {
                        "text": "Calculating Duncan's future alongside Siona brings an unexpected pang of jealousy through your ancient chest—reminding you how deeply the mortal boy inside you still envies men who can hold her.",
                        "next": "b4_a09_e08",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your spice sight around Duncan's visible wake to read the shadow cast by Siona beside him.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Like silver water parting around an invisible granite pillar, Duncan's blazing trajectory bends sharply around Siona's void—confirming that your final gift to humanity stands armed and ready overhead.",
                        "next": "b4_a09_e07",
                    },
                    {
                        "text": "The sharp contrast between Duncan's bright probability trail and Siona's pitch-black silence sends dazzling vertigo through your vision, forcing Hwi to murmur softly until your breath steadies.",
                        "next": "b4_a09_e08",
                    },
                    {
                        "text": "Tracing Duncan's visible silhouette reveals a third blazing figure perched higher than both of them—Nayla, radiating ecstatic Fish Speaker obedience as she sights down the canyon mist.",
                        "next": "b4_a05_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a08_e24",
        "title": "At the Threshold of the Gorge",
        "prose": (
            "The Royal Road narrows onto the massive stone abutment where colossal silver suspension cables soar out into sheets of wind-driven rain above the roaring Idaho River. "
            "Far below, swollen white rapids boil across dark basalt boulders like liquid venom. "
            "Moneo steps up onto the armored carriage lip beside Hwi Noree, rain streaming down his calm grey temples. "
            "Neither of them asks to turn back; their eyes meet yours with quiet, unbroken clarity as the final crossing begins."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Give Moneo the quiet nod of dismissal from fear and roll your cart onto the singing bridge span.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo straightens with radiant Atreides dignity, gripping the carriage stanchion beside Hwi as your armored wheels thunder smoothly out onto the swaying wet iron of the Idaho span.",
                        "next": "b4_a09_e08",
                    },
                    {
                        "text": "Thunder detonates directly overhead as your front treads cross the bridge seam; Moneo braces sharply against a violent crosswind while steel cables groan high above the boiling river.",
                        "next": "b4_a09_e01",
                    },
                    {
                        "text": "As the stone abutment falls behind you, Hwi clasps Moneo's hand and lifts a serene smile toward your cowl—two mortal hearts choosing loyalty over safety at the edge of eternity.",
                        "next": "b4_a05_e08",
                    },
                ],
            },
            {
                "text": "Pause three heartbeats at the abutment to memorize Hwi's face and Moneo's unshaken loyalty.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three thousand five hundred years compress into one luminous instant of gratitude; you lock their rain-bright faces into the deepest pearl of your memory before urging the carriage forward.",
                        "next": "b4_a09_e01",
                    },
                    {
                        "text": "Your brief halt makes the trailing Fish Speaker captains tighten formation nervously, drawing uneasy glances from Moneo who fears delay will drag even more escorts onto the span.",
                        "next": "b4_a05_e08",
                    },
                    {
                        "text": "Holding motionless on the gorge lip grants the unseen snipers above a clean breathing pause—yet Hwi meets your eyes with boundless tenderness, grateful for those three stolen seconds.",
                        "next": "b4_a09_e08",
                    },
                ],
            },
            {
                "text": "Whisper the ancient Fremen desert farewell beneath the storm as the iron span begins to shudder.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo answers softly in the old Tabr cadence—blessing the coming and going of the Maker—as your armored carriage glides out into the silver mist toward the climax of the Golden Path.",
                        "next": "b4_a05_e08",
                    },
                    {
                        "text": "Cold river gusts snatch half the ancient desert words off your lips, stinging your face with wet spray while the suspension towers moan ominously under mounting squall pressure.",
                        "next": "b4_a09_e08",
                    },
                    {
                        "text": "Speaking the Maker's farewell wakes a fierce exultant hum throughout your sandtrout hide, confirming to Moneo that the Tyrant rides onto this bridge not as a victim but as an architect.",
                        "next": "b4_a09_e01",
                    },
                ],
            },
        ],
    },
]

