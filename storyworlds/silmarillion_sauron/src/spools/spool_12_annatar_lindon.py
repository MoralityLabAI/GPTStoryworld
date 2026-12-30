#!/usr/bin/env python3
"""Spool 12 · Act XII · Annatar at Lindon & Galadriel's Scrutiny (enc_170 .. enc_184).
3-lane braided diamond DAG (depth 6, 15 scenes, 100% reachable from enc_170)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_12_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_170",
        "title": "At the Silver Quays of Mithlond — Emissary of Aulë",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.98, "Order_Chaos", "Greater Than or Equal To", -0.98),
        "prose": (
            "Five quiet centuries after Eönwë's banners folded at the edge of sunken Beleriand, you "
            "step onto the wave-washed granite quays of Mithlond in raiment of spun silver and pale "
            "gold. No soot of Angband clings to your hems; no wolf-shadow troubles the harbor gulls "
            "wheeling over the Gulf of Lhûn. Tall, unhurried, bearing bronze calipers of immaculate "
            "Valinorean proportion, you name yourself Annatar — Lord of Gifts, emissary of Aulë's "
            "house sent back to heal a weary Middle-earth. Salt wind carries the clang of shipyard "
            "adzes, the clear voices of white-cloaked harbor guards, and three unmistakable currents "
            "running through Lindon: above the northern cliffs waits High King Gil-galad's citadel; "
            "along the swan-prowed piers stands Círdan the Shipwright watching every tide; and south "
            "across the gulf murmur Noldorin smiths hungry for forgotten craft."
        ),
        "options": [
            {
                "text": "Present your credentials formally to the northern herald-guard and request audience before High King Gil-galad.",
                "reactions": [
                    {
                        "text": "Your serene cadence and faultless Quenya accent disarm the watch-captain at once. Bearing your silver-etched tablet of Aulëan measure, his runners climb the cliff-road toward Forlindon while you follow unhurriedly, already reading the wariness etched into the High King's clean banners and disciplined harbor battlements.",
                        "next": "enc_171",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.35, 0.14),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pElendil_Terror", 0.06),
                            ("pAule_Craft", 0.06),
                            ("p2Eonwe_Aule_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Even as the northern heralds bow to your luminous poise, a gray-bearded shipwright steps from the timber-slip and intercepts your gaze with eyes older than the Moon. Before Gil-galad's gates open, Círdan quietly invites you to walk the wet mole beside his waiting swan-ships.",
                        "next": "enc_172",
                        "des": ("pGaladriel_Guile", 0.45, "Guile_Candor", 0.35, 0.06, ("Morgoth_Echo", -0.10, 0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("pElendil_Terror", -0.06),
                            ("FairForm_Terror", 0.06),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Your stately greeting lingers so deliberately on the sorrows of craft left unfinished in Beleriand that two Noldorin apprentices hauling brass fittings catch every syllable. Before the northern escort returns, they beg to row you south across the gulf to Harlindon's workshops.",
                        "next": "enc_173",
                        "des": ("Craft_Sorcery", 0.45, "pCelebrimbor_Craft", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pFeanor_Craft", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Walk straight down the sea-misted slipways to greet Círdan the Shipwright before any lord's herald announces you.",
                "reactions": [
                    {
                        "text": "Approaching the oldest Elf on these shores without pomp wins a quiet pause from the harbor masters. Círdan sets down his oak plane, wipes pine resin from his knuckles, and studies your luminous silhouette against the western glare with unsettling, unhurried salt-wise calm.",
                        "next": "enc_172",
                        "des": ("FairForm_Terror", 0.40, "Guile_Candor", -0.35, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", -0.06),
                            ("Order_Chaos", 0.08),
                            ("pGaladriel_Guile", -0.06),
                            ("pMelian_Fair", 0.06),
                        ],
                    },
                    {
                        "text": "Your subtle remarks on hulls braced against the Straight Road strike a chord so sharp that Círdan's brow clouds instantly. Rather than linger at the slipway, he signals a silver-cloaked escort to conduct you directly uphill to High King Gil-galad's watchful court.",
                        "next": "enc_171",
                        "des": ("pElendil_Terror", -0.45, "Morgoth_Echo", 0.35, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pElendil_Terror", -0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "While Círdan weighs your fair speech in silence, your passing correction of a warped bronze tiller-pin draws a circle of admiring Noldorin smiths from the southern ferry. Within minutes their masters claim you for the brass-foundries of Harlindon across the sunlit firth.",
                        "next": "enc_173",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("pCelebrimbor_Fair", 0.08),
                            ("p2Cel_Galadriel_Sauron", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Bypass the royal banners altogether and take a skiff directly to the brass-smelters of Harlindon.",
                "reactions": [
                    {
                        "text": "You cross the sparkling Gulf of Lhûn like a scholar seeking peers rather than crowns. Along Harlindon's terraced workshops, restless Noldorin jewel-wrights crowd around your unannounced arrival, breathless as you name alloys forgotten since the ruin of Gondolin and Nargothrond.",
                        "next": "enc_173",
                        "des": ("Craft_Sorcery", 0.50, "Guile_Candor", 0.35, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Evading the High King's quays confirms every suspicion among Lindon's harbor wardens. Before your skiff even clears the outer buoy, a swift swan-cutter brings Círdan's quiet summons alongside your gunwale, turning your detour straight back onto the Shipwright's pier.",
                        "next": "enc_172",
                        "des": ("pGaladriel_Guile", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "News of a radiant stranger quoting Aulë's private ratios reaches Forlindon faster than your oars strike south. A formal escort in star-blue cloaks intercepts you at the southern pier with Gil-galad's polite, immovable command to present yourself first before the High King.",
                        "next": "enc_171",
                        "des": ("Order_Chaos", 0.40, "Domination_Mercy", 0.35, 0.02),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.06),
                            ("pElendil_Terror", -0.06),
                            ("p2Eonwe_Aule_Sauron", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Unfold a small Aulëan prism on the quay wall, splitting grey sea-light into the forgotten gold-and-silver shimmer of Valinor.",
                "vis": make_metric_gate("FairForm_Terror", 0.25, "Craft_Sorcery", 0.25, 0.85),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "Guile_Candor", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "A hushed gasp ripples across the silver stone as your faceted crystal casts the vanished mingled light of Laurelin and Telperion across the wet cobbles. Smiths from Harlindon weep openly and press around you, already convinced only a true disciple of Aulë holds such radiance.",
                        "next": "enc_173",
                        "des": ("FairForm_Terror", 0.45, "Craft_Sorcery", 0.45, 0.12, ("Ring_Anchor", 0.20, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "The dazzling double light draws Gil-galad's own heralds down the cliff-stair at a run. Yet behind their wonder you feel a cold, watchful tremor from Forlindon's high tower — as though the High King already mistrusts any stranger who gilds grief so effortlessly.",
                        "next": "enc_171",
                        "des": ("Guile_Candor", 0.45, "pElendil_Terror", 0.35, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("pElendil_Terror", 0.06),
                            ("pMelian_Fair", 0.08),
                        ],
                    },
                    {
                        "text": "Círdan alone refuses to blink at the prism's golden gleam, shielding his sea-grey eyes as if from a false beacon on a reef. 'Light remembered is dear,' he murmurs softly at your elbow, 'yet counterfeited dawn has wrecked taller ships than mine.'",
                        "next": "enc_172",
                        "des": ("pGaladriel_Guile", 0.50, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGaladriel_Guile", 0.10),
                            ("p2Finrod_Melian_Sauron", -0.08),
                            ("Morgoth_Echo", 0.06),
                            ("FairForm_Terror", 0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_171",
        "title": "Audience Before High King Gil-galad and Young Elrond",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.98, "FairForm_Terror", "Greater Than or Equal To", -0.98),
        "prose": (
            "In Forlindon's white-pillared hall overlooking the western sea, High King Gil-galad sits "
            "beneath a canopy of blue and silver stars, his tall spear Aiglos resting within reach "
            "against the dais. At his right hand stands Elrond Half-elven — young in the count of the "
            "Eldar, yet carrying in his twilight-grey eyes the clear, unsparing memory of Sirion and "
            "Eärendil's star. You speak with effortless grace of the Valar's sorrow over Middle-earth's "
            "slow fading, offering Aulë's craft to keep leaf, stone, and song unwithering on these "
            "shores. Gil-galad listens without interrupting, his jaw set with the stern caution of "
            "Fingolfin's line, while Elrond leans faintly forward, weighing every pause between your "
            "polished Valinorean phrases against old histories of the First Age."
        ),
        "options": [
            {
                "text": "Invoke Eönwë's mercy and Aulë's patronage openly, offering to place your entire lore under the High King's seal.",
                "reactions": [
                    {
                        "text": "Gil-galad's eyes narrow at the mention of Eönwë's host; he remembers too well that no Maia named Annatar stood beside the Herald on the fields of Beleriand. Courteous yet immovable, he bids you depart his realm before nightfall, sealing Forlindon's gates against your gifts.",
                        "next": "enc_174",
                        "des": ("pElendil_Terror", -0.45, "Guile_Candor", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pElendil_Terror", -0.12),
                            ("p2Eonwe_Aule_Sauron", -0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pGaladriel_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Elrond replies with quiet diplomacy that the High King neither commands nor forbids the private counsel of Finarfin's house south of the gulf. Dismissed politely from the star-hall, you find an unexpected courier awaiting you at the stair-foot bearing Lady Galadriel's silver-waxed summons.",
                        "next": "enc_175",
                        "des": ("FairForm_Terror", 0.45, "p2Eonwe_Aule_Sauron", 0.35, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Your flawless bow masks a cold flash of contempt as Gil-galad refuses even to inspect your scroll of ratios. Walking down the windy cliff-path, you note which lesser counselors glanced sideways in hungry regret when their king turned away Aulë's science.",
                        "next": "enc_174",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.35, 0.04, ("Autonomy_Fealty", 0.30, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pElendil_Anchor", 0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Address young Elrond directly, appealing to a loremaster's grief over how swiftly memory and beauty decay east of the sea.",
                "reactions": [
                    {
                        "text": "For half a breath Elrond's clear gaze softens at the thought of preserving the dying bloom of the First Age — then hardens with uncanny foresight. 'What refuses to pass becomes a snare,' he murmurs, backing Gil-galad's cold decree to bar you from Lindon.",
                        "next": "enc_174",
                        "des": ("Ring_Anchor", 0.45, "pElendil_Anchor", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pElendil_Anchor", 0.12),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Elrond declines your counsel for Forlindon, yet notes aloud that Lady Galadriel alone in Lindon remembers the halls of Aulë firsthand and can judge your speech. Thus Gil-galad's own herald sends you across the gulf straight into Finarfin's daughter's piercing scrutiny.",
                        "next": "enc_175",
                        "des": ("FairForm_Terror", 0.45, "pGaladriel_Guile", -0.35, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("pMelian_Fair", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("p2Cel_Galadriel_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Testing Elrond reveals that the Half-elven youth already thinks like a sentinel of the West rather than a hungry smith. You bow graciously and withdraw from Forlindon, marking him in your ledger as a foe far subtler than his years suggest.",
                        "next": "enc_174",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("pElendil_Terror", -0.06),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Speak gently of Finarfin's golden house and ask leave to pay respects to Lady Galadriel in Harlindon.",
                "reactions": [
                    {
                        "text": "Gil-galad's austere mouth tightens, yet courtesy to his elder kinswoman stays his hand from arresting you outright. Under watchful escort you are ferried south to Harlindon's golden birch-woods, where Galadriel awaits your gilded titles with eyes cold as star-ice.",
                        "next": "enc_175",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.40, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Mentioning Galadriel triggers a quick, unspoken glance between Gil-galad and Elrond; they have already exchanged sealed letters warning of an unnamed shadow stirring in the East. The High King rises beside Aiglos and bids you leave Lindon's borders entirely.",
                        "next": "enc_174",
                        "des": ("pGaladriel_Guile", 0.45, "Morgoth_Echo", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pGaladriel_Guile", 0.12),
                            ("pElendil_Terror", -0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Your serene reverence for the House of Finarfin reassures half the Noldorin retainers standing along the colonnade, even as Gil-galad remains unmoved. Crossing southward to meet Galadriel, you carry the first murmur of sympathy already working against the High King's caution.",
                        "next": "enc_175",
                        "des": ("pCelebrimbor_Fair", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pCelebrimbor_Fair", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Let a single restrained flash of ancient Maia authority chill the hall, reminding the High King how small his western strip remains.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.05, "Domination_Mercy", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.25, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "For half a heartbeat the sea-breeze dies in the colonnade and the silver sconces burn tall and rigid. Gil-galad's knuckles whiten around Aiglos; Elrond steps cleanly before the dais. Though you immediately resume your mild smile, the High King pronounces Lindon forever closed to you.",
                        "next": "enc_174",
                        "des": ("Domination_Mercy", 0.50, "FairForm_Terror", -0.40, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pElendil_Terror", -0.14),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pGaladriel_Guile", 0.12),
                        ],
                    },
                    {
                        "text": "That brief, unmistakable flare of primordial majesty unsettles the guards yet fascinates two ambitious Noldorin envoys from Eregion seated near the pillar. Even as Gil-galad expels you from Forlindon, they slip silently after you toward the southern ferry to Harlindon.",
                        "next": "enc_175",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("FairForm_Terror", -0.08),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "You catch the metallic taste of old Angband pride on your tongue and force it swiftly back behind immaculate courtesy — annoyed with yourself for showing Gil-galad and young Elrond even one hairline millimeter of iron beneath the gilded mask as the northern doors close behind your heels.",
                        "next": "enc_174",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.35, 0.02, ("FairForm_Terror", 0.25, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("pElendil_Terror", -0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_172",
        "title": "Círdan's Salt-Wise Gaze Upon the Harbor",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.98, "Morgoth_Echo", "Greater Than or Equal To", -0.98),
        "prose": (
            "Along the white stone mole of Mithlond, Círdan the Shipwright walks beside you where tall "
            "swan-vessels rock on the incoming tide. Unlike the restless Noldor, he wears no crown of "
            "gems and covets no forge-secret; his silver beard carries sea-salt and the quiet patience "
            "of one who awoke beside Cuiviénen before the Sun ever rose. He asks gentle, unhurried "
            "questions: why an emissary of Aulë arrived on foot from the eastern passes rather than "
            "stepping down a white gangplank from Tol Eressëa, and why the gulls wheel wide around "
            "your golden hem. Watching the weary Eldar boarding a west-bound ship in the mist, you "
            "feel Círdan's deep, unclouded perception probing the seam between Mairon's genuine craft "
            "and Annatar's invented errand."
        ),
        "options": [
            {
                "text": "Speak truthfully of your ancient love for well-wrought stone and sea-timber, letting Mairon's oldest grief bleed into Annatar's voice.",
                "reactions": [
                    {
                        "text": "Because the sorrow in your tone is not wholly feigned, Círdan's sharp scrutiny pauses in quiet pity rather than alarm. Yet his sea-wise instinct still whispers warning; he lets you cross south toward Galadriel's halls while silently doubling the watch upon the gulf.",
                        "next": "enc_175",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Guile_Candor", -0.08),
                            ("pGaladriel_Guile", -0.08),
                            ("pMelian_Fair", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Listening to departing Elves sing a lament for the fading woods behind them, you turn the conversation gently toward why so many Eldar dread sailing West yet weep as Middle-earth dims — a melancholy Círdan knows too bitterly to dismiss.",
                        "next": "enc_176",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("pElendil_Anchor", 0.08),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Even your cleanest candor carries the faint, unmistakable geometry of a spirit who cannot bear leaving a shore unimproved. Círdan nods gravely and sends word ahead to Harlindon that a power older than the Sun walks the southern road.",
                        "next": "enc_175",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Autonomy_Fealty", 0.08),
                            ("Craft_Sorcery", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("p2Aule_Manwe_Sauron", 0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Weave an intricate Valinorean explanation — claiming Ulmo's mists turned your vessel eastward so you might witness Middle-earth's blight firsthand.",
                "reactions": [
                    {
                        "text": "Círdan knows every current of Ulmo's seas better than any living child of Ilúvatar, and a faint crease deepens beside his eye as your tale slips half a measure off the true tide. Smoothly he excuses himself — dispatching a gull-rider straight to Lady Galadriel.",
                        "next": "enc_175",
                        "des": ("Guile_Candor", 0.45, "pGaladriel_Guile", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pGaladriel_Guile", 0.12),
                            ("p2Finrod_Melian_Sauron", -0.08),
                            ("pElendil_Terror", -0.08),
                            ("FairForm_Terror", -0.04),
                        ],
                    },
                    {
                        "text": "Though the Shipwright himself remains cool and unreadable beside the mooring-posts, two weary Teleri mariners overhearing your quiet promise to mend the wasting eastern groves linger after he leaves, confessing over cold harbor mist how painfully the Eldar cling to these dimming Middle-earth shores.",
                        "next": "enc_176",
                        "des": ("FairForm_Terror", 0.40, "Guile_Candor", 0.45, 0.08, ("pGaladriel_Guile", 0.25, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Ring_Anchor", 0.10),
                            ("pCelebrimbor_Fair", 0.08),
                            ("p2Cel_Galadriel_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "You realize halfway through the pier that Círdan cannot be seduced with cleverness: he has waited ten thousand years for ships to sail home and wants nothing of your order. Quietly you pivot south toward hungrier hearts in Harlindon.",
                        "next": "enc_176",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pGaladriel_Guile", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Question Círdan's own duty: ask whether sending the noblest Eldar westward year by year is mercy or slow surrender of Middle-earth.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "Autonomy_Fealty", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.15, "FairForm_Terror", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "The question strikes directly at the unspoken sorrow of the Havens. Círdan answers with quiet granite dignity that only pride seeks to freeze the music of the World — yet every dockside craftsman within earshot burns silently at the thought of abandoning their halls.",
                        "next": "enc_176",
                        "des": ("Order_Chaos", 0.50, "Ring_Anchor", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pElendil_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Círdan turns fully toward you, and for a breath his eyes shine with the stark clarity of the First Dawn: 'So spoke those who loved their own works more than the sea.' He refuses further speech, leaving you to face Galadriel's sharper inquest.",
                        "next": "enc_175",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pGaladriel_Guile", 0.12),
                            ("pElendil_Terror", -0.10),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Even while disagreeing with you, Círdan acknowledges your bitter logic — that those who remain east of the Mountains will soon seek arts stronger than wood and sail to stay the twilight. You pocket that admission as pure gold.",
                        "next": "enc_176",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_173",
        "title": "Whispering Among the Restless Noldorin Smiths of Harlindon",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.98, "Guile_Candor", "Greater Than or Equal To", -0.98),
        "prose": (
            "South of the Gulf of Lhûn, beneath the iron-rich spurs of the Ered Luin, the Noldorin "
            "smithies of Harlindon burn late into the blue dusk. Here dwell jewel-wrights who still "
            "remember the cold white fire of Gondolin and the proud workshops of Tirion, now cramped "
            "into modest timber halls under Gil-galad's cautious peace. Stepping lightly among glowing "
            "bellows and trays of pale amethyst, you adjust a crucible's draft with one casual finger "
            "and watch dull silver flash to mirror clarity. Instantly every hammer stills. Hungry "
            "eyes lift from charcoal-smudged benches as you murmur of arts that could make their "
            "fading woods rival Valinor itself — while across the courtyard a royal courier watches "
            "with narrowed eyes and an older smith sighs over the slow waning of their sunlit years."
        ),
        "options": [
            {
                "text": "Teach a cleaner flux-ratio for tempering star-silver freely, asking no oath and claiming only fellowship in Aulë's craft.",
                "reactions": [
                    {
                        "text": "The smiths marvel as brittle silver bends smooth as warm wax without losing its edge. In the hushed glow around the hearth, master jewel-wrights open their hearts to you, confessing the quiet dread of fading that drives every Noldo still lingering in Middle-earth.",
                        "next": "enc_176",
                        "des": ("Craft_Sorcery", 0.50, "FairForm_Terror", 0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Craft", 0.12),
                            ("pCelebrimbor_Fair", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("pFeanor_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Your generous lesson electrifies the workshop — and terrifies the High King's watching clerk, who spurs north at once. By dawn, mounted heralds descend from Forlindon bearing Gil-galad's sealed edict forbidding you any hearth or furnace within Lindon.",
                        "next": "enc_174",
                        "des": ("pGaladriel_Guile", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGaladriel_Guile", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("pCelebrimbor_Craft", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "For an unguarded hour beside clean bellows and honest silver, old Mairon breathes easily again — reminded why Aulë once loved your hands, even as your mind calculates how easily grateful artisans follow the teacher who enlarges their horizon.",
                        "next": "enc_176",
                        "des": ("Domination_Mercy", -0.40, "pAule_Craft", 0.45, 0.04, ("Morgoth_Echo", -0.20, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("pAule_Craft", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hint softly that Gil-galad's timid border-watch wastes Noldorin genius while bolder kin already gather eastward in Eregion.",
                "reactions": [
                    {
                        "text": "Your poison is spun so fine it tastes like righteous pride. Younger smiths slam their tongs onto the anvil, muttering that Fëanor's grandson Celebrimbor would never cage their craft — yet a royal warden hears the sedition and brings Gil-galad's swift ban crashing down.",
                        "next": "enc_174",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("pGaladriel_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "The elders hush the hotheads yet cannot deny your diagnosis: Lindon is a waiting-room for the West, while every autumn steals a shade more brightness from their leaves. Drawn into quiet confidence, they speak candidly of their ache for an unwithering realm.",
                        "next": "enc_176",
                        "des": ("Ring_Anchor", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Word of your sharp comparison between Forlindon's spears and Eregion's furnaces leaps along the guild road before midnight — ensuring that even when Gil-galad shuts his door, half Harlindon's smiths already know your name as a martyr of high craft.",
                        "next": "enc_174",
                        "des": ("pCelebrimbor_Craft", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pCelebrimbor_Craft", 0.12),
                            ("pCelebrimbor_Fair", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pElendil_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Ask the master smiths to show you their finest work, flattering Fëanor's memory while diagnosing the exact flaw in their alloys.",
                "reactions": [
                    {
                        "text": "When you trace a hairline stress-seam in a silver coronet by touch alone and explain how Fëanor himself solved lattice-fatigue in Tirion, the older craftsmen stare in stunned awe — trusting you instantly with their deepest fear of Middle-earth's slow dimming.",
                        "next": "enc_176",
                        "des": ("Craft_Sorcery", 0.45, "pFeanor_Craft", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pFeanor_Craft", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "One sharp-eared apprentice recognizes a subtle turn of technical smith-speech that vanished before the long Siege of Angband and slips hurried word uphill to Forlindon. By sunset Gil-galad's silver-cloaked captains bar the terraced forge-lane and escort you politely yet firmly outside the northern ward.",
                        "next": "enc_174",
                        "des": ("Morgoth_Echo", 0.45, "pGaladriel_Guile", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("pGaladriel_Guile", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Your clinical diagnosis proves to every smith in the room that Celebrimbor's new guild in Hollin needs a teacher of your caliber. Quietly you collect letters of introduction written in eager Noldorin hand before the High King's notice arrives.",
                        "next": "enc_176",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Inscribe a tiny ring-band of quenched copper with an Aulëan resonance-knot so it holds ember-warmth long after leaving the hearth.",
                "vis": make_metric_gate("Craft_Sorcery", 0.30, "Ring_Anchor", 0.15, 0.85),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Guile_Candor", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Passed from trembling hand to hand, the humble copper band stays warm as summer noon while frost dusts the window-ledge. No smith forgets the quiet thrill of matter obeying will — and every whisper turns toward defeating the sorrow of fading itself.",
                        "next": "enc_176",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.45, 0.14, ("Order_Chaos", 0.30, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pElendil_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "The bound heat hums with a faint metallic undertone that makes an old veteran of Nargothrond drop the band in sudden dread. Before midnight Gil-galad's sealed ban strikes the forge-door, yet two master smiths secretly keep your sketches hidden in their chests.",
                        "next": "enc_174",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pElendil_Anchor", 0.12),
                            ("pElendil_Terror", -0.10),
                            ("pGaladriel_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "You leave the warm inscribed ring sitting innocently upon the master anvil as a modest gift without price or oath. Watching the jewel-wrights' fingers hesitate a heartbeat and then close eagerly around its living warmth confirms the grand binding architecture already crystallizing inside your mind.",
                        "next": "enc_176",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_174",
        "title": "Closed Gates of Lindon — Refused by the High King",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.98, "Order_Chaos", "Greater Than or Equal To", -0.98),
        "prose": (
            "Before the tall silver-bound doors of Forlindon's outer bastion, Gil-galad's heralds read "
            "the High King's decree in ringing Sindarin: Annatar, untested of the Valar, is denied "
            "seat, forge, and audience within the bounds of Lindon. Sea-mist rolls cold off the Blue "
            "Mountains as the iron-shod leaves swing shut with deliberate finality. Behind the bars, "
            "spear-points gleam steady as frost; along the lower terrace, Noldorin smiths watch in "
            "stung silence, resentful that a king who fears shadows would turn away a master who "
            "promises to heal the waning world. Even this public refusal is raw ore waiting for the "
            "hammer: down in Harlindon's golden groves Galadriel waits to test your tongue, while "
            "Celeborn already argues hotly with ambitious craftsmen over whether to cast you out."
        ),
        "options": [
            {
                "text": "Accept the High King's rebuff with luminous, wounded humility so every watching craftsman pities your gracious restraint.",
                "reactions": [
                    {
                        "text": "You bow low before the closed bronze doors without a flicker of anger, wishing Gil-galad peace beneath his watchful stars. That immaculate poise shames the harsh decree in the eyes of every watching smith — and compels Galadriel to grant you open debate beneath the mallorns.",
                        "next": "enc_177",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pCelebrimbor_Fair", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("pGaladriel_Guile", -0.06),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Your serene, unhurried departure along the cliff-road makes Celeborn's blunt warnings sound petty and provincial to Harlindon's proud guild-masters. By evening half the Noldorin quarter is debating fiercely over banked hearths whether Lindon's Sindarin-wedded lords truly understand Noldorin craft or destiny at all.",
                        "next": "enc_178",
                        "des": ("Guile_Candor", 0.45, "p2Cel_Galadriel_Sauron", -0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pCelebrimbor_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Even as you smile meekly and step back down the rain-slick granite cobbles toward the gulf, a cold iron ledger closes neatly inside your mind: Forlindon's bronze doors are barred today, yet one day steel-clad armies will remember every spear lifted along this cliff.",
                        "next": "enc_177",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.40, 0.04, ("FairForm_Terror", 0.25, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pElendil_Terror", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Deliver a measured, cutting farewell aloud — mourning that fear of past wars has blinded Lindon's rulers to Middle-earth's healing.",
                "reactions": [
                    {
                        "text": "Your resonant Quenya carries cleanly past the stone guardhouse into the terraced smiths' market below. Celeborn strides out in cold Sindarin anger to silence your parting speech, sparking an open, bitter clash between his wary councilors and Harlindon's hungry, resentful Noldorin artisans.",
                        "next": "enc_178",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.40, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("pGaladriel_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Your dignified indictment reaches Lady Galadriel before the mist clears. Refusing to let your rhetoric go unanswered before the Noldor, she steps out beneath Harlindon's golden boughs to cross minds with you in full view of her people.",
                        "next": "enc_177",
                        "des": ("pGaladriel_Guile", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pGaladriel_Guile", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", -0.06),
                            ("pElendil_Terror", -0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "A sharp, unmistakable edge of scorn leaks through your polished eloquence, thrilling the proudest Fëanorian survivors along the lower terrace while confirming young Elrond's bleakest marginal note in the High King's private chronicle: this fair-spoken messenger neither forgets nor forgives refusal.",
                        "next": "enc_178",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pFeanor_Craft", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Leave a sealed golden cipher of Aulëan theorems upon the gate-stone for any smith bold enough to pick it up after you turn away.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.05, "Guile_Candor", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Scarcely have your unhurried footsteps faded down the misted sea-road when a daring junior smith snatches the gleaming cipher-plate before Celeborn's watch can seize it. Inside an hour its radical annealing ratios divide Harlindon's ambitious forge-masters sharply against Celeborn's stiff distrust.",
                        "next": "enc_178",
                        "des": ("Craft_Sorcery", 0.50, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pElendil_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Galadriel herself lifts the gleaming tablet from the wet stone, studying its exact geometric cadence with narrowed star-bright eyes. Recognizing a mastery far older than any mortal smith, she summons you beneath the golden boughs to answer who taught you such balance.",
                        "next": "enc_177",
                        "des": ("pGaladriel_Guile", 0.50, "Ring_Anchor", 0.35, 0.06, ("Craft_Sorcery", 0.35, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("pGaladriel_Guile", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pAule_Craft", 0.08),
                            ("p2Eonwe_Aule_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Though Forlindon's royal guards confiscate your etched golden plate before dusk and lock it behind steel, three keen-eyed jewelers have already copied its opening annealing theorem by heart — planting an incurable hunger for your secret teaching straight across the Gulf of Lhûn.",
                        "next": "enc_178",
                        "des": ("Order_Chaos", 0.45, "pCelebrimbor_Craft", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_175",
        "title": "First Meeting With Galadriel of the House of Finarfin",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.98, "pGaladriel_Guile", "Greater Than or Equal To", -0.98),
        "prose": (
            "In a clearing of silver-barked birches overlooking Harlindon's terraces stands Galadriel "
            "of the Golden House of Finarfin — tall as an Elf-lord, her hair catching the late western "
            "sun like braided gold and starlight. Unlike Gil-galad's soldiers, she remembers the Two "
            "Trees of Valinor firsthand, sat long at the knee of Melian in Menegroth, and wept when "
            "her brother Finrod Felagund died in the dark pits of Tol-in-Gaurhoth beneath your own "
            "werewolf-spells. When her calm, piercing gaze meets yours, you feel a faint, electric "
            "pressure against the outer wall of your mind — not crude force, but Melian's old clarity "
            "searching for the true spirit behind Annatar's radiant mask. Beside her, Celeborn watches "
            "coldly, while whispers from the eastern road speak of dwarven treasures beyond the mountains."
        ),
        "options": [
            {
                "text": "Meet her gaze with unblinking Valinorean serenity, speaking fondly of Tirion's white stairs and Aulë's quiet workshops.",
                "reactions": [
                    {
                        "text": "You hold the veil of Mairon before your spirit like polished obsidian behind clear glass. Galadriel finds no breach to pierce, yet her certainty only hardens: no spirit named Annatar ever walked Aulë's halls in Aman. Beside her, Celeborn steps forward to challenge your presence openly.",
                        "next": "enc_178",
                        "des": ("Guile_Candor", 0.50, "pGaladriel_Guile", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pGaladriel_Guile", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("pMelian_Fair", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Your vivid description of Tirion's crystal masonry carries undeniable First-Age truth — because you once studied Aulë's blueprints yourself. Unsettled yet unable to prove deceit aloud, Galadriel watches tightly as dwarven traders arrive at the southern gate bearing rumors of wondrous silver from Khazad-dûm.",
                        "next": "enc_179",
                        "des": ("Craft_Sorcery", 0.45, "FairForm_Terror", 0.45, 0.08, ("pGaladriel_Guile", 0.15, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.08),
                            ("pGaladriel_Guile", -0.06),
                            ("p2Cel_Galadriel_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Beneath your flawless courtesy, a fleeting memory of Finrod's song in Tol-in-Gaurhoth flickers across the abyss of your thought. You shutter it in an instant — yet Galadriel's fingers tighten whitely around her silver sleeve as an old, nameless chill strikes her heart.",
                        "next": "enc_178",
                        "des": ("Morgoth_Echo", 0.45, "pFinrod_Craft", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("pGaladriel_Guile", 0.14),
                            ("pFinrod_Craft", 0.10),
                            ("p2Finrod_Melian_Sauron", -0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Mirror Galadriel's own veiled ambition — praising her desire to rule a fair, unwithering realm of her own in Middle-earth.",
                "reactions": [
                    {
                        "text": "Your shaft flies straight to the one secret pride Galadriel still wrestles beneath her starlight grace. For a heartbeat her luminous eyes flare with startled recognition — then freeze into iron resolve. She turns to Celeborn, warning that a tempter who names hidden hunger is doubly dangerous.",
                        "next": "enc_178",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pGaladriel_Guile", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Though Galadriel declines your flattery with regal chill, she asks sharply where on these fading shores a realm could endure without decay — inadvertently drawing your attention eastward toward the green hills of Hollin and the newly opened dwarven mines beneath the Misty Mountains.",
                        "next": "enc_179",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your quiet tribute to sovereign beauty echoes oddly against Melian's old lessons in Doriath. Galadriel measures you not as a mere herald, but as a rival architect of worlds — deepening the silent duel between you while the watching smiths hear only gracious diplomacy.",
                        "next": "enc_178",
                        "des": ("FairForm_Terror", 0.45, "pMelian_Order", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pMelian_Order", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.08),
                            ("pGaladriel_Guile", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Speak gently of Melian's Girdle in Doriath, asking whether preservation of beauty without isolation is not the highest craft left to Arda.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.05, "pMelian_Fair", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Guile_Candor", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Naming Melian's Girdle silences the clearing. Galadriel's gaze turns deep and solemn, caught between grief for lost Doriath and sharp wonder that this stranger understands the exact seam between enchantment and preservation. Even Celeborn pauses as eastern trade-news interrupts the hush.",
                        "next": "enc_179",
                        "des": ("pMelian_Fair", 0.45, "Order_Chaos", 0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Fair", 0.12),
                            ("pMelian_Order", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pGaladriel_Guile", -0.06),
                        ],
                    },
                    {
                        "text": "Galadriel answers coolly that Melian bound forest and song by grace, never by metal or subtle leverage. Yet watching her own mind weigh the problem of preservation shows you that even the wisest Elf on Middle-earth feels the pull of what you intend to forge.",
                        "next": "enc_178",
                        "des": ("Ring_Anchor", 0.45, "pGaladriel_Guile", 0.40, 0.08, ("Domination_Mercy", 0.0, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pGaladriel_Guile", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Celeborn bristles visibly at a smooth-tongued eastern stranger invoking Doriath's vanished queen as though they had walked Menegroth as peers. His abrupt Sindarin rebuke breaks the silver hush cleanly — yet earns an impatient, defiant murmur from Noldorin jewelers waiting near the birch-grove's edge.",
                        "next": "enc_178",
                        "des": ("Guile_Candor", 0.45, "p2Cel_Galadriel_Sauron", -0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("pCelebrimbor_Fair", 0.08),
                            ("pMelian_Fair", 0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Drop every pretense of humility for one silent breath and let Galadriel feel the full, crystalline discipline of an older Maia mind.",
                "vis": make_metric_gate("Order_Chaos", 0.25, "Autonomy_Fealty", 0.20, 0.85),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.20, "Craft_Sorcery", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "No shadow escapes you — only vast, blinding geometric magnitude, cold as high star-glass. Galadriel does not flinch, yet color drains from her cheeks as she realizes she stands before no minor servant of Aulë, while rumors of Khazad-dûm's silver suddenly feel like the spark before an avalanche.",
                        "next": "enc_179",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pGaladriel_Guile", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("FairForm_Terror", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "The silent collision of wills leaves every leaf on the silver birches trembling without wind. Galadriel seals her mind behind a wall of bright diamond and murmurs to Celeborn that whatever guise you wear, Celebrimbor must be warned before Eregion welcomes you.",
                        "next": "enc_178",
                        "des": ("pGaladriel_Guile", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pGaladriel_Guile", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.14),
                            ("pElendil_Terror", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Measuring her luminous resilience excites a cold, rare respect inside you: among all the Children remaining in Middle-earth, Finarfin's daughter alone can look straight into Mairon's core without blinking. You withdraw smoothly to seek ground where her voice carries less weight.",
                        "next": "enc_179",
                        "des": ("FairForm_Terror", 0.40, "Craft_Sorcery", 0.40, 0.04, ("Autonomy_Fealty", 0.35, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.06),
                            ("Craft_Sorcery", 0.08),
                            ("pGaladriel_Guile", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_176",
        "title": "The Melancholy of Fading — Why the Eldar Still Hunger for Valinor",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.98, "Ring_Anchor", "Greater Than or Equal To", -0.98),
        "prose": (
            "At twilight above Harlindon's terraced gardens, you sit beside three elder Noldorin "
            "craftsmen watching autumn gold drift down from tall beech trees into the dark sea-firth. "
            "With wine untouched between them, they voice the quiet sickness gnawing at every Elf who "
            "refused the West after Morgoth's fall: Middle-earth moves too swiftly. Seasons blur; "
            "mortal kingdoms sprout and rot like marsh-reeds; beloved groves dim year by year until "
            "memory itself hurts more than winter. They do not wish to return as penitent exiles to "
            "Valinor's lowest benches — they want Valinor's undying stillness right here in their own "
            "lands. Listening in patient sympathy, you perceive the exact spiritual fulcrum of the "
            "Second Age: you need never sell the Eldar tyranny when you can sell them permanence."
        ),
        "options": [
            {
                "text": "Frame permanence as an engineering problem: argue that fëa-tuned vessels can anchor living light against Time's erosion.",
                "reactions": [
                    {
                        "text": "The elders lean forward as if warmed by a vanished Sun. Hearing their deepest grief translated into crisp Aulëan craft strips away every caution — and one master whispers excitedly that a matchless silver ore just uncovered beneath Khazad-dûm might hold such light without tarnish.",
                        "next": "enc_179",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.45, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Craft", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("pFeanor_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Your cool thesis that decay is merely unmastered physics excites the jewelers so fiercely that their debate spills into Harlindon's mallorn-court — drawing Lady Galadriel herself out of the twilight to dismantle your premise before the assembled Noldor.",
                        "next": "enc_177",
                        "des": ("Order_Chaos", 0.45, "pGaladriel_Guile", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Even as you sketch golden resonance-equations on parchment, a quiet truth strikes you: you are not wholly lying. You truly despise rot and entropy as deeply as any Noldo here — only your remedy requires a single master axis.",
                        "next": "enc_179",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.35, 0.04, ("Order_Chaos", 0.40, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Weep softly with them over lost Beleriand, persuading them that the Valar abandoned Middle-earth to slow neglect.",
                "reactions": [
                    {
                        "text": "Tears shine convincingly along your lashes in the lantern-light, and the Noldor feel understood as never before since the breaking of the world. Yet a watchful maiden of Galadriel's household overhears your veiled indictment of Manwë and fetches her lady straight to the mallorn-boughs.",
                        "next": "enc_177",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("pManwe_Echo", 0.08),
                            ("pCelebrimbor_Fair", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Moved by your grief, the eldest silversmith leans close and speaks in confidence of Celebrimbor's new guild beyond the Misty Mountains' western eaves — and of a gleaming true-silver vein the Dwarves of Durin's hall have newly struck deep beneath Caradhras.",
                        "next": "enc_179",
                        "des": ("pCelebrimbor_Fair", 0.45, "Craft_Sorcery", 0.35, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pCelebrimbor_Fair", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Turning their aching homesickness gently against Valinor's distant, unhurried calm plants a quiet resentment inside Harlindon's elder craftsmen that neither Gil-galad's stern edicts nor Galadriel's sharp warnings beneath the golden mallorn-boughs will easily uproot once evening council convenes.",
                        "next": "enc_177",
                        "des": ("Autonomy_Fealty", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.06),
                            ("pManwe_Echo", 0.08),
                            ("p2Aule_Manwe_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Offer a candid, austere counsel: admit that arresting Time demands binding part of the maker's own spirit into crafted matter.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", 0.00, "Craft_Sorcery", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Guile_Candor", "Less Than or Equal To", 0.45, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Far from recoiling, the boldest Noldorin masters glow with fierce Fëanorian fire: did not their greatest smith pour his soul into the Silmarils? Immediately they speak of Khazad-dûm's miraculous new metal — the sole substance worthy of holding an immortal spark.",
                        "next": "enc_179",
                        "des": ("Craft_Sorcery", 0.45, "pFeanor_Craft", 0.45, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", -0.08),
                            ("pFeanor_Craft", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your stark honesty cuts deeper than flattery ever could, startling Galadriel's nearby watchers. Within the hour you are summoned beneath the golden mallorn-boughs to defend whether binding fëa into ore is healing or the oldest trap of Morgoth.",
                        "next": "enc_177",
                        "des": ("pGaladriel_Guile", 0.45, "Morgoth_Echo", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", -0.10),
                            ("Ring_Anchor", 0.12),
                            ("pGaladriel_Guile", 0.10),
                            ("pElendil_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "One gentle goldsmith shudders at the cost of dividing one's own spirit, reminding you how sharply the Eldar fear diminishment — a weakness you quietly file beside your designs for rings that promise preservation while secretly draining independence.",
                        "next": "enc_177",
                        "des": ("Domination_Mercy", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("pGaladriel_Guile", 0.08),
                            ("pElendil_Anchor", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_177",
        "title": "Debate Beneath the Mallorn-Boughs — Galadriel's Piercing Questions",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.98, "pGaladriel_Guile", "Greater Than or Equal To", -0.98),
        "prose": (
            "Beneath young mallorn-boughs nurtured from Númenórean seed, Galadriel questions you "
            "before a ringed assembly of Harlindon's scholars and visiting smiths from Eregion. Her "
            "voice is never raised, yet every inquiry strikes like a cold chisel testing hollow gold: "
            "which hall of Aulë did you quit when the Ships sailed? Why did Manwë send no word by "
            "the white eagles of Tol Eressëa? And why does your promised remedy for fading resemble "
            "so closely the pride that once unmade Tirion? Watching the listeners' faces, you see the "
            "real battlefield is not Galadriel's own heart — she will never trust you — but what "
            "Celebrimbor's visiting apprentices think Galadriel's distrust means: timeless wisdom, or "
            "the jealous caution of a queen who fears being eclipsed by the Gwaith-i-Mírdain."
        ),
        "options": [
            {
                "text": "Answer her challenges with gentle, sorrowful precision — casting her suspicion as an understandable scar from Beleriand's wars.",
                "reactions": [
                    {
                        "text": "Your serene compassion turns Galadriel's sharpest blade subtly back against her standing. While she remains wholly unconvinced, Eregion's visiting jewel-wrights whisper that Finarfin's daughter sees Morgoth behind every forge-door — sowing the exact rift between Lindon and the Mírdain you came to cultivate.",
                        "next": "enc_181",
                        "des": ("Guile_Candor", 0.50, "p2Cel_Galadriel_Sauron", -0.45, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.14),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("pCelebrimbor_Fair", 0.10),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Galadriel counters cleanly: grief did not dim her memory of Valinor's roster, and your name is absent from Aulë's house. Recognizing Lindon is exhausted ground, you bow with stately grace and announce your departure eastward toward Hollin before dawn.",
                        "next": "enc_180",
                        "des": ("pGaladriel_Guile", 0.50, "Autonomy_Fealty", 0.35, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pGaladriel_Guile", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("p2Aule_Manwe_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your sorrowful, compassionate tone rings so unnervingly close to unfallen Mairon before Melkor's discord began that even Galadriel hesitates for one frozen half-breath — buying Eregion's watching envoys all the quiet reassurance they need to carry your radiant renown swiftly eastward.",
                        "next": "enc_181",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.35, 0.04, ("pGaladriel_Guile", 0.25, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("pCelebrimbor_Fair", 0.10),
                            ("pGaladriel_Guile", -0.06),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Turn the debate strictly to metallurgy and cosmology, challenging Galadriel to refute your Aulëan proofs before the listening smiths.",
                "reactions": [
                    {
                        "text": "For twenty breathless minutes you trace harmonic crystal-lattices and light-binding ratios no mortal or Sindarin lord could ever invent. Galadriel cannot fault a single theorem; the visiting Mírdain break into hushed applause, convinced her political doubts pale beside true mastery.",
                        "next": "enc_181",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.14),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Galadriel refuses to be trapped in technical dispute: 'Fëanor's theorems were spotless too, yet his oath burned Alqualondë.' The silence turns glacial. Seeing Lindon's court closed tight behind her words, you pack your calipers and turn your horse toward the eastern passes.",
                        "next": "enc_180",
                        "des": ("pGaladriel_Guile", 0.45, "pFeanor_Craft", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pGaladriel_Guile", 0.12),
                            ("pFeanor_Craft", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pElendil_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Invoking Fëanor's dark shadow before Celebrimbor's proud visiting apprentices backfires subtly on Galadriel herself: Fëanor's surviving line despises being lectured on humility by Finarfin's house, handing you the exact dynastic wedge required to split Eregion cleanly from Lindon's influence.",
                        "next": "enc_181",
                        "des": ("Guile_Candor", 0.45, "pFeanor_Craft", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("pFeanor_Craft", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Acknowledge openly that you wear a new name for a new Age, invoking Ilúvatar's mercy upon spirits who repent old errors to rebuild.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.35, "FairForm_Terror", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Morgoth_Echo", "Less Than or Equal To", 0.35, "Guile_Candor", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "The audacious half-truth freezes Galadriel mid-question — for how can a proud Noldo who herself defied the Ban of the Valar condemn another spirit for seeking grace through labor? Taking advantage of her stunned pause, you step cleanly onto the road east toward Hollin.",
                        "next": "enc_180",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.45, 0.12, ("pEonwe_Mercy", -0.10, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("pEonwe_Mercy", -0.10),
                            ("pGaladriel_Guile", -0.08),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Galadriel's eyes blaze suddenly with dread recognition: only a spirit who once knelt before Eönwë speaks so smoothly of new names and old errors! Yet without proof to name you Sauron aloud, her sharp warning only mystifies the eager craftsmen listening nearby.",
                        "next": "enc_181",
                        "des": ("pGaladriel_Guile", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGaladriel_Guile", 0.14),
                            ("Guile_Candor", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("pEonwe_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Speaking the word 'repentance' aloud beneath young golden mallorn-leaves stirs an odd, unbidden quiet inside your own ancient spirit before cool architectural ambition reasserts its iron grid. You bow with immaculate grace and ride east, leaving Harlindon deeply divided over what you truly are.",
                        "next": "enc_180",
                        "des": ("Order_Chaos", 0.40, "pAule_Mercy", -0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pAule_Mercy", -0.08),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Press a covert mental probe against Galadriel's guard to learn exactly what she has already written to Celebrimbor.",
                "vis": make_metric_gate("Guile_Candor", 0.30, "pGaladriel_Guile", 0.25, 0.85),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.10, "Ring_Anchor", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Your hairline silver thread brushes her outer ward and recoils from pure star-fire — yet in that fractional spark you read the priceless truth: she fears Celebrimbor already covets your craft, and her letters carry suspicion without a single name! Armed with that epistemic key, you widen the schism at once.",
                        "next": "enc_181",
                        "des": ("Guile_Candor", 0.50, "p2Galadriel_Cel_Sauron", 0.45, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.14),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("pGaladriel_Guile", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Galadriel catches your subtle probe instantly and snaps her mental shield shut like an iron gate, her voice ringing clear across the grove: 'Look closely, smiths — an emissary of Aulë does not pick the lock of a kinswoman's thought!' Smiling thinly, you take your leave for Hollin.",
                        "next": "enc_180",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pGaladriel_Guile", 0.14),
                            ("FairForm_Terror", -0.10),
                            ("pElendil_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "You glimpse not only her dread for Celebrimbor, but her aching memory of Finrod's death — proof that if she ever pierces your name, Lindon and Lórien will burn before kneeling. Swiftly you shift your entire campaign to Eregion.",
                        "next": "enc_181",
                        "des": ("Order_Chaos", 0.45, "pFinrod_Craft", 0.40, 0.04, ("Morgoth_Echo", 0.20, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pFinrod_Craft", 0.10),
                            ("p2Finrod_Melian_Sauron", -0.10),
                            ("Guile_Candor", 0.10),
                            ("pGaladriel_Guile", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_178",
        "title": "Celeborn's Distrust vs the Smiths' Ambition",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.98, "p2Galadriel_Cel_Sauron", "Greater Than or Equal To", -0.98),
        "prose": (
            "In Harlindon's stone market-court, the cool air crackles with an older fault-line than "
            "Lindon itself: Sindarin suspicion against Noldorin hunger. Celeborn of Doriath — kinsman "
            "of slain Thingol, proud and slow to forgive either Fëanor's sons or eastern strangers — "
            "stands beside Galadriel's white-cloaked guards demanding that every workshop close its "
            "doors to Annatar before nightfall. Opposite him cluster a score of master jewel-wrights "
            "whose packs are already strapped for the long eastward road to Eregion, furious that a "
            "Grey-elf lord who never touched an anvil in Tirion would lecture them on craft. You "
            "stand quietly between the two factions like an unlit taper awaiting flint. Meanwhile "
            "Galadriel's swiftest riders are already saddling grey horses to carry her sealed "
            "warnings ahead of you across Eriador toward Celebrimbor's towers."
        ),
        "options": [
            {
                "text": "Let Celeborn's Sindarin haughtiness convict itself — defending the dignity of Noldorin smithcraft with gentle, deferential sorrow.",
                "reactions": [
                    {
                        "text": "Your soft refusal to insult Celeborn makes his sharp distrust of Noldorin ambition look all the harsher before the assembled smiths. By nightfall a dozen master craftsmen renounce Lindon's caution outright, vowing to ride ahead with you and widen the gulf between Forlindon and the Mírdain.",
                        "next": "enc_181",
                        "des": ("Guile_Candor", 0.50, "p2Cel_Galadriel_Sauron", -0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.14),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("pCelebrimbor_Fair", 0.10),
                            ("pThingol_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Even before Galadriel's grey-cloaked couriers can clear the stone bridge of Baranduin, Noldorin smith-boys thrilled by your poised, gentle rebuttal race eastward on fresh ponies, spreading luminous tales of Aulë's wronged emissary persecuted by Doriath's suspicious, jealous remnants.",
                        "next": "enc_182",
                        "des": ("FairForm_Terror", 0.45, "pCelebrimbor_Craft", 0.40, 0.08, ("pGaladriel_Guile", 0.30, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("pCelebrimbor_Fair", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Celeborn sees straight through your meek, unhurried posture and snaps his white knuckles to his silver hilt, muttering Thingol's old curse upon smooth-tongued makers — yet his open Sindarin anger only drives three wavering Harlindon jewelers straight into your eastward caravan.",
                        "next": "enc_181",
                        "des": ("pGaladriel_Guile", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pGaladriel_Guile", 0.10),
                            ("pThingol_Guile", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stir the Noldorin smiths' pride directly — reminding them that Menegroth's rulers always feared Fëanorian mastery they could not match.",
                "reactions": [
                    {
                        "text": "The old First-Age wound tears open in an instant. Celeborn's face turns white as winter ash while Harlindon's jewel-wrights roar in defiance, swearing that Celebrimbor will never bow to Lindon's narrow counsel — forging the exact political schism you need before reaching Hollin.",
                        "next": "enc_181",
                        "des": ("Autonomy_Fealty", 0.45, "pFeanor_Craft", 0.45, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pFeanor_Craft", 0.14),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("pGaladriel_Guile", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "While Celeborn and Harlindon's guild-masters trade bitter First-Age memories of Doriath and Alqualondë beneath the lanterns, your swift golden tokens slip unseen into departing merchant-packs bound for Ost-in-Edhil — ensuring your fair renown easily outruns Galadriel's sealed riders across Eriador.",
                        "next": "enc_182",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Craft", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("pThingol_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Galadriel watches the stone courtyard split cleanly along ancient First-Age bloodlines and realizes with a chill how effortlessly you weaponized Noldorin pride against her kinsman. Her sealed couriers spur east in desperate haste, yet your radiant rumor already flies faster than horses.",
                        "next": "enc_182",
                        "des": ("Order_Chaos", 0.45, "p2Galadriel_Cel_Sauron", 0.45, 0.04, ("Guile_Candor", 0.35, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.14),
                            ("pGaladriel_Guile", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pCelebrimbor_Fair", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Offer Celeborn an immaculate bronze astrolabe as a token of peace while quietly handing the smiths your coded itinerary to Hollin.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.05, "Guile_Candor", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.10, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Celeborn refuses coldly to touch the gleaming bronze astrolabe, leaving its engraved star-rings suspended in your open palm before fifty watching craftsmen. That silent tableau of a gracious Aulëan gift spurned by stubborn Sindarin distrust travels eastward faster than Galadriel's couriers ever can.",
                        "next": "enc_182",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.45, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Fair", 0.14),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("pGaladriel_Guile", 0.06),
                        ],
                    },
                    {
                        "text": "Beneath the courtyard's bronze fountain at midnight, six ambitious apprentices decode your finely etched travel-marks and slip away before dawn to spread burning word among the Gwaith-i-Mírdain that Lindon's rulers now choke every noble art out of petty fear.",
                        "next": "enc_181",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Even Celeborn's stern, wary harbor-lieutenants pause in involuntary admiration at the hairline precision of your bronze star-gears before escorting you south — proving once more along the road to Hollin that spotless craft melts suspicion far faster than empty boasts.",
                        "next": "enc_182",
                        "des": ("Order_Chaos", 0.45, "pAule_Craft", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("pGaladriel_Guile", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_179",
        "title": "Hearing of Mithril Struck Deep Beneath Khazad-dûm",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.98, "Ring_Anchor", "Greater Than or Equal To", -0.98),
        "prose": (
            "In a lantern-lit traders' hostel along the eastern edge of Harlindon, three stocky "
            "Dwarven merchants of Longbeard kin unroll a strip of oiled sealskin upon a cedar table. "
            "Inside lies a raw nugget no larger than a walnut, yet your Aulëan blood answers it like "
            "a struck tuning-fork: true-silver — mithril — mined newly from the deep black roots of "
            "Caradhras beneath Khazad-dûm. Light slides across its unpolished facet without losing a "
            "single spark; hammered thin it holds steel's edge without steel's weight, and never "
            "tarnishes under centuries of salt or ash. Worse for Lindon — and glorious for your grand "
            "design — the Dwarves boast that the Noldorin smiths of Eregion have already planted "
            "Ost-in-Edhil right beside the West-gate of Moria to trade for every ounce of this "
            "miraculous ore."
        ),
        "options": [
            {
                "text": "Purchase a splinter of raw mithril with pure gold and test its spirit-conductance quietly by lamplight before turning east.",
                "reactions": [
                    {
                        "text": "When your silent will brushes the silver grain, the metal answers with startling, crystalline obedience — holding tenfold the fëa-resonance of common gold! Leaving Lindon behind without regret, you saddle your pale horse and ride straight toward the holly-green hills of Eregion.",
                        "next": "enc_180",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.50, 0.14),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Before the Longbeard traders leave at dawn, you flatter their master-miners in faultless Khuzdul-cadenced courtesy and send ahead a gleaming silver sample etched with your Aulëan mark — guaranteeing your name reaches Celebrimbor's workshops days ahead of Galadriel's warning couriers.",
                        "next": "enc_182",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.40, 0.08, ("Craft_Sorcery", 0.35, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Craft", 0.12),
                            ("pCelebrimbor_Fair", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Holding Aulë's truest metal in your bare palm sends a clean thrill of pure creation through your spirit — reminding you that Eregion's furnaces, not Lindon's damp cliffs, are where the destiny of the Second Age will be hammered.",
                        "next": "enc_180",
                        "des": ("Order_Chaos", 0.45, "pAule_Craft", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Question the Longbeard merchants closely on the friendship between Narvi of Khazad-dûm and Celebrimbor's Gwaith-i-Mírdain.",
                "reactions": [
                    {
                        "text": "Over dark ale the Dwarves speak freely of how Celebrimbor welcomes dwarf-craft without Sindarin hauteur, trading star-gems for mithril right beneath the misty crags. Seeing at once how to frame yourself as bridge between Aulë's Dwarves and Fëanor's heir, you send swift fair tidings ahead of Galadriel's letters.",
                        "next": "enc_182",
                        "des": ("Guile_Candor", 0.50, "pCelebrimbor_Craft", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Learning that Eregion already thrives upon unguarded green borders far east of Gil-galad's watchful spears convinces you not to waste another fruitless afternoon in Lindon's mist. At sunrise you turn your silver cloak toward the eastern ford and ride swiftly for Hollin.",
                        "next": "enc_180",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Listening to their proud boasting over Khazad-dûm's shafts, you also note with cool calculation the Dwarves' own stubborn hunger for rare hoards — filing away a second future ring-design alongside the Elven craft, should Durin's Folk ever require golden chains.",
                        "next": "enc_182",
                        "des": ("Domination_Mercy", 0.45, "Ring_Anchor", 0.45, 0.04, ("Order_Chaos", 0.25, -0.25)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Whisper a subtle Aulëan blessing over the Dwarves' scales so they boast of your radiant generosity along the entire road to Eregion.",
                "reactions": [
                    {
                        "text": "The dwarven merchants depart convinced they met a true spirit of their own Maker Mahal walking in silver grace. Everywhere along the East Road their loud praise precedes you — burying Galadriel's dry warning scrolls beneath an avalanche of wonder before you ever sight Hollin.",
                        "next": "enc_182",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.45, 0.14),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pCelebrimbor_Fair", 0.14),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("pAule_Craft", 0.10),
                            ("pGaladriel_Guile", -0.06),
                        ],
                    },
                    {
                        "text": "Your effortless command of Mahal's ancient forge-blessings earns warm dwarven hospitality and safe Longbeard escort across the wild rolling foothills of Eriador, speeding your quiet departure from Lindon's frosty, suspicious western shores straight toward the gleaming red holly-groves of Eregion.",
                        "next": "enc_180",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Beneath your warm, gracious smile you savor the sharpest irony left in Middle-earth: Aulë's own stone-born children from Khazad-dûm are unknowingly carrying Mairon's golden renown straight across Eriador to the unguarded threshold of Fëanor's ambitious grandson in Ost-in-Edhil.",
                        "next": "enc_182",
                        "des": ("Morgoth_Echo", 0.40, "Guile_Candor", 0.45, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("pAule_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weigh a hidden truth: test whether mithril's light-holding lattice resists Morgoth's taint or can be linked to an unseen master band.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", 0.05, "Craft_Sorcery", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Resting the cold sliver beside a thread of dark volcanic glass in your purse, you feel the exact harmonic coupling snap into focus: bright silver can preserve Elven realms in spotless beauty while still answering one deeper, molten chord forged far in the East. You ride immediately for Hollin.",
                        "next": "enc_180",
                        "des": ("Ring_Anchor", 0.50, "Morgoth_Echo", 0.40, 0.14, ("Order_Chaos", 0.35, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pElendil_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "The metallurgical discovery thrills your architect's heart so fiercely that you dispatch two eager Harlindon apprentices eastward by night with preliminary sketches of light-trapping mithril alloys — guaranteeing Celebrimbor awaits your arrival in feverish anticipation before Galadriel's messengers ever cross the ford.",
                        "next": "enc_182",
                        "des": ("Craft_Sorcery", 0.45, "pCelebrimbor_Craft", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Mithril's stubborn, star-bright purity surprises even your ancient lore: unlike coarse Angband iron, it rejects blunt terror and bends only to subtle harmonic law. You ride east toward Hollin resolved to keep your fair guise unblemished until the last jewel is set.",
                        "next": "enc_180",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.45, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_180",
        "title": "Turning Your Back on Lindon — Riding East Toward Hollin",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.98, "FairForm_Terror", "Greater Than or Equal To", -0.98),
        "prose": (
            "At the crest of the Blue Mountains you rein in your white horse and look back once over "
            "the grey shimmer of the Gulf of Lhûn. Behind you lie Gil-galad's barred cliffs, Círdan's "
            "westward-bound swan-ships, and Galadriel's watchful eyes beneath golden boughs — a small, "
            "cautious remnant clinging to sea-mist while the rest of Middle-earth waits unshaped. "
            "Ahead unrolls the broad green expanse of Eriador: empty barrow-downs, rushing silver "
            "rivers, and far against the snow-bright teeth of the Misty Mountains the holly-red hills "
            "of Eregion, where the Gwaith-i-Mírdain hammer night and day without a High King's curb. "
            "Beside you ride three eager Noldorin smiths who chose your road over Lindon's safety, "
            "already arguing whether Celebrimbor will greet you at the city gate or in his high tower."
        ),
        "options": [
            {
                "text": "Travel at measured, regal pace along the high road so every roadside settlement sees an unhurried emissary with nothing to hide.",
                "reactions": [
                    {
                        "text": "Your luminous calm turns the long crossing of Eriador into a quiet triumphal progress. By the time red holly-trees rise beside the rushing Glanduin, white-cloaked wardens of Eregion stand ready to swing the gleaming marble gates of Ost-in-Edhil wide in your honor.",
                        "next": "enc_183",
                        "des": ("FairForm_Terror", 0.50, "Order_Chaos", 0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pGaladriel_Guile", -0.06),
                        ],
                    },
                    {
                        "text": "Word of your unhurried Valinorean majesty travels so swiftly up the green Glanduin valley that Celebrimbor himself leaves his master-crucible unattended and rides down through the red holly-glens to greet Aulë's renowned emissary before you even reach Ost-in-Edhil's outer wall.",
                        "next": "enc_184",
                        "des": ("pCelebrimbor_Fair", 0.45, "Craft_Sorcery", 0.45, 0.08, ("FairForm_Terror", 0.35, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pCelebrimbor_Fair", 0.14),
                            ("pCelebrimbor_Craft", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Along the misted stone crossing of the Brandywine you mend a collapsed drainage culvert in three effortless strokes of Aulëan craft, leaving wandering Elves and mortal herdsmen alike whispering in awe that the Valar have remembered Middle-earth at last.",
                        "next": "enc_183",
                        "des": ("Domination_Mercy", -0.40, "pAule_Craft", 0.45, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("pAule_Craft", 0.10),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Drill your accompanying Harlindon smiths nightly around the campfire in subtle principles of power-binding before Ost-in-Edhil comes in sight.",
                "reactions": [
                    {
                        "text": "By the time the white spires of Ost-in-Edhil lift above the crimson holly-woods, your three companions have become fervent evangelists of your doctrine. They ride straight through the marble archway proclaiming that a second Fëanor has come to lift Eregion above every realm of Arda.",
                        "next": "enc_183",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("pFeanor_Craft", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "One young smith sends a charcoal sketch of your harmonic circle ahead by swift falcon. Before your boots even cross the city bridge, Celebrimbor himself strides out onto the white terrace with soot on his cuffs and fire in his eyes.",
                        "next": "enc_184",
                        "des": ("pCelebrimbor_Craft", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("pCelebrimbor_Craft", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Craft_Sorcery", 0.10),
                        ],
                    },
                    {
                        "text": "Watching how eagerly bright Noldorin minds absorb your half-disclosed geometric secrets around the roadside fire fills you with cool, clinical satisfaction: when proud ambition does the seducing for you, the hidden architect barely needs to raise his voice.",
                        "next": "enc_183",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Cel_Galadriel_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Detour silently by night to survey the distant eastern horizon toward Mordor's smoking rim before entering Eregion's bright valley.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.05, "Morgoth_Echo", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "Ring_Anchor", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Far beyond the misty passes your hidden eye measures the black volcanic cone of Orodruin sleeping beneath the Ash Mountains — the sole furnace on earth hot enough to master what Eregion will forge. Returning to your luminous guise by dawn, you ride calmly toward Ost-in-Edhil's shining gates.",
                        "next": "enc_183",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.45, 0.12, ("Autonomy_Fealty", 0.35, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "The cold clarity of strategic distance sharpens every word you prepare for Fëanor's grandson. Riding directly up the gleaming avenue of Hollin, you step straight into Celebrimbor's waiting embrace carrying two entire ages of calculation behind one serene smile.",
                        "next": "enc_184",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pCelebrimbor_Fair", 0.08),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "For a fleeting breath atop the dark ridge, the bleak ash-plains of the East look harsh beside Hollin's singing streams — yet you remember Gil-galad's shut bronze doors and harden your will before descending to the white gates.",
                        "next": "enc_183",
                        "des": ("Domination_Mercy", 0.40, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("Morgoth_Echo", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_181",
        "title": "Planting Seeds of Division Between Lindon and the Mírdain",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.98, "p2Cel_Galadriel_Sauron", "Greater Than or Equal To", -0.98),
        "prose": (
            "At the mossy crossroads where the Great East Road splits north toward Forlindon's "
            "sea-facing watch-towers and south-east toward Hollin's bright jewel-halls, you overtake "
            "an embassy of the Gwaith-i-Mírdain riding home from Lindon with empty diplomatic pouches "
            "and tight, injured mouths. Gil-galad's chamberlains lectured them coolly on restraint; "
            "Galadriel pressed sealed admonitions into their leader's hand urging Celebrimbor to guard "
            "Ost-in-Edhil's workshops against unproven eastern strangers. Sitting beside their "
            "lantern-lit pavilion over silver cups of pale Dorwinion wine, you watch pride and wounded "
            "dignity kindle behind their clear Noldorin eyes. You need never slander Galadriel "
            "coarsely — far deadlier to make Celebrimbor believe Galadriel mistakes every bold craft "
            "for deceit, while making Galadriel dread how completely Celebrimbor now hungers for your "
            "forbidden Aulëan science."
        ),
        "options": [
            {
                "text": "Praise Galadriel's cautious honor sorrowfully while observing that queens of old blood rarely trust new furnaces they do not rule.",
                "reactions": [
                    {
                        "text": "Every word sounds like pure magnanimity, yet its sting slides straight beneath the Mírdain's proud skin. Convinced Galadriel's suspicion is merely dynastic jealousy aimed at Fëanor's heir, the envoys escort you straight to the gleaming white gates of Ost-in-Edhil in triumphant defiance.",
                        "next": "enc_183",
                        "des": ("Guile_Candor", 0.50, "p2Cel_Galadriel_Sauron", -0.50, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Cel_Galadriel_Sauron", -0.14),
                            ("p2Galadriel_Cel_Sauron", 0.14),
                            ("pCelebrimbor_Fair", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Stung by how effortlessly your gracious framing exposes Lindon's condescension, the chief herald of the Mírdain rides straight into Ost-in-Edhil ahead of dawn and brings Celebrimbor himself out to greet you before any cautionary seal from Harlindon can even be broken.",
                        "next": "enc_184",
                        "des": ("FairForm_Terror", 0.45, "pCelebrimbor_Craft", 0.45, 0.08, ("p2Cel_Galadriel_Sauron", -0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "One older silver-haired envoy murmurs uneasily over his wine-cup that Galadriel walked beneath Valinor's light and seldom errs in judging hearts — yet even he admits Lindon offers Eregion no cure for Middle-earth's fading, opening the white gate to your counsel.",
                        "next": "enc_183",
                        "des": ("pGaladriel_Guile", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Share two unpublished Aulëan diagrams for binding star-light inside clear crystal, inviting the Mírdain to judge by fruit rather than rumor.",
                "reactions": [
                    {
                        "text": "Silence falls over the wine-cups as the jewel-smiths trace your hairline silver lines with shaking fingers. Rumors from Lindon turn instantly to dust beside living genius; within two days they usher you beneath the bright white arches of Ost-in-Edhil like a returning prince.",
                        "next": "enc_183",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("pFeanor_Craft", 0.10),
                        ],
                    },
                    {
                        "text": "The chief craftsman folds your diagram like a sacred relic and gallops non-stop to Celebrimbor's citadel. When you enter Hollin's holly-bordered avenue, Fëanor's grandson already waits on the marble terrace burning to test your proofs alongside his own.",
                        "next": "enc_184",
                        "des": ("pCelebrimbor_Craft", 0.50, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pCelebrimbor_Craft", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "As the eager Mírdain envoys copy your luminous crystal-theorems in breathless haste beneath the pavilion lanterns, you deliberately leave the third harmonic column blank — ensuring only Annatar's personal hand inside Ost-in-Edhil can complete what their proud hunger has already begun.",
                        "next": "enc_183",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.04, ("Craft_Sorcery", 0.30, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Speak bluntly of Gil-galad's political fear — arguing that Forlindon dreads Eregion eclipsing the High King's fading western shore.",
                "reactions": [
                    {
                        "text": "Your crisp geopolitical diagnosis strips away courtly polite fictions. Eregion's envoys nod grimly: why should the richest workshops in Middle-earth bow to a distant sea-king who only watches the western horizon? They ride home ready to fling Ost-in-Edhil's white gates open to you.",
                        "next": "enc_183",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", -0.06),
                            ("pElendil_Terror", -0.10),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("pCelebrimbor_Craft", 0.10),
                        ],
                    },
                    {
                        "text": "Though your sharp geopolitical candor stirs quiet unease in one young diplomat still loyal to Gil-galad's starry banner, Eregion's proud master-smiths overrule him at once and summon Celebrimbor personally to hear your bold vision of an independent, unwithering Hollin.",
                        "next": "enc_184",
                        "des": ("Domination_Mercy", 0.45, "pFeanor_Craft", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pFeanor_Craft", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pElendil_Anchor", 0.10),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Dividing the High King's western spear cleanly from Eregion's golden forge satisfies your cold strategist's eye twice over: first it opens Celebrimbor's guarded vaults to your rings, and second it ensures Forlindon will march too late if swords are ever drawn.",
                        "next": "enc_183",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Craft a deliberate epistemic feint: send a courteous open letter back to Galadriel thanking her for testing your lore, knowing the Mírdain will read her cold silence as arrogance.",
                "vis": make_metric_gate("Guile_Candor", 0.35, "p2Galadriel_Cel_Sauron", 0.25, 0.85),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.00, "Order_Chaos", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "The double mirror snaps shut with mathematical beauty: Galadriel reads your serene letter and realizes with a chill that Celebrimbor will soon think her warnings spiteful, while the Mírdain admire your humility and lead you straight to Celebrimbor's waiting hearth.",
                        "next": "enc_184",
                        "des": ("Guile_Candor", 0.50, "p2Galadriel_Cel_Sauron", 0.45, 0.14, ("p2Cel_Galadriel_Sauron", -0.15, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.14),
                            ("p2Cel_Galadriel_Sauron", -0.14),
                            ("pGaladriel_Guile", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Fair", 0.12),
                        ],
                    },
                    {
                        "text": "Galadriel's terse, sharp reply arrives at Eregion's western watch-gate just as your immaculate silver-cloaked entourage rides up the avenue — and sounds so curt beside your luminous, patient courtesy that Ost-in-Edhil's wardens unbar the tall white portal wide with apologetic bows.",
                        "next": "enc_183",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.45, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Fair", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Steering two brilliant Noldorin minds purely through what each believes the other thinks of your hidden heart brings a rare, cold joy to your spirit — living proof that true sovereignty is forged out of mirrored perception long before steel ever strikes.",
                        "next": "enc_183",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.12),
                            ("pGaladriel_Guile", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_182",
        "title": "Galadriel's Warning Letters Outpaced by Your Fair Renown",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.98, "pCelebrimbor_Craft", "Greater Than or Equal To", -0.98),
        "prose": (
            "Across the sunlit green plains of Minhiriath and the crimson holly-dotted foothills of "
            "Hollin, a silent race unfolds without a single drawn sword or sounded horn. Behind you "
            "gallop two white-cloaked Lindon couriers bearing Galadriel's silver-sealed parchment "
            "and High King Gil-galad's terse royal signet, urging Celebrimbor to close Ost-in-Edhil "
            "against an unnamed eastern stranger who walks in false Valinorean splendor. Ahead of "
            "their tiring horses flies something swifter than any steed: your fair renown — carried "
            "by Longbeard merchants praising Mahal's kin, Harlindon apprentices clutching flawless "
            "alloy ratios, and roadside singers repeating your promise to halt Middle-earth's long "
            "autumn. At the last stone river-ford before Eregion's white valley, hooves ring hard "
            "behind you while Ost-in-Edhil's bright marble watch-towers gleam scarcely three leagues ahead."
        ),
        "options": [
            {
                "text": "Let the royal couriers overtake you calmly at the ford and offer them fresh bread and blessing, neutralizing their alarm through sheer radiance.",
                "reactions": [
                    {
                        "text": "When Galadriel's breathless riders find you healing a lame pack-mule beside the ford in unhurried golden serenity, their urgent warning begins to feel absurd even on their own tongues. Entering Ost-in-Edhil together, you watch the white gates swing open for you first.",
                        "next": "enc_183",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.45, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pCelebrimbor_Fair", 0.14),
                            ("p2Cel_Galadriel_Sauron", -0.14),
                            ("Domination_Mercy", -0.06),
                            ("pGaladriel_Guile", -0.06),
                        ],
                    },
                    {
                        "text": "The couriers refuse your bread with stiff Lindon discipline and spur ahead into Ost-in-Edhil — yet when Celebrimbor breaks Galadriel's vague seal beside the glowing samples your smiths already delivered, he strides straight out to greet you in curious defiance of her fears.",
                        "next": "enc_184",
                        "des": ("pCelebrimbor_Craft", 0.50, "p2Galadriel_Cel_Sauron", 0.40, 0.08, ("FairForm_Terror", 0.30, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pCelebrimbor_Craft", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Your serene, unhurried forbearance beside the shallow river-stones leaves the younger Lindon courier visibly torn between Gil-galad's grim sealed parchment and the radiant emissary smiling gently in the autumn sunlight — softening the urgent edge of his oral report before Ost-in-Edhil's council.",
                        "next": "enc_183",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("FairForm_Terror", 0.10),
                            ("pElendil_Terror", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send a swift silver-crested messenger ahead with an original theorem solving mithril-to-gold inlay bonding so Celebrimbor greets you before reading his mail.",
                "reactions": [
                    {
                        "text": "No master jeweler alive could leave such a problem half-read. Galadriel's sealed parchment lies unopened beside an inkwell while Celebrimbor himself rushes out beneath the white banners of Ost-in-Edhil, eyes blazing with the pure creative fire of Fëanor's house.",
                        "next": "enc_184",
                        "des": ("Craft_Sorcery", 0.50, "pCelebrimbor_Craft", 0.50, 0.14),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pCelebrimbor_Craft", 0.14),
                            ("pFeanor_Craft", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.14),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Your luminous mathematical gift sparks an instant, exuberant celebration among the Gwaith-i-Mírdain's silver-cloaked gate-wardens. By the time Lindon's dusty, winded riders clatter over the stone bridge an hour later, the white gates of Ost-in-Edhil have already welcomed you with harps and glowing braziers.",
                        "next": "enc_183",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                        ],
                    },
                    {
                        "text": "Even when Celebrimbor finally breaks Galadriel's silver wax and glances through her cautious warning later that evening, your flawless mithril-inlay proof sits gleaming brightly upon his marble workbench — making her unsubstantiated dread look pale and timid against living truth.",
                        "next": "enc_184",
                        "des": ("Ring_Anchor", 0.45, "Guile_Candor", 0.45, 0.04, ("pCelebrimbor_Craft", 0.40, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("pGaladriel_Guile", 0.08),
                            ("Craft_Sorcery", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Call a brief, subtle mist off the rushing Glanduin to tangle the couriers' ford-crossing until your own retinue enters Hollin uncontested.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "Craft_Sorcery", "Less Than or Equal To", 0.60),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.20, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "White river-vapor thickens effortlessly over the cobbles behind you — no crude black storm, only an autumn chill that blinds Lindon's horses for three priceless hours. Uncontested and serene, you ride smoothly up to the gleaming marble archway of Ost-in-Edhil.",
                        "next": "enc_183",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", -0.35, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", -0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "The subtle river-weaving buys you a clean, unhurried first hour alone inside the vaulted hall with Celebrimbor before Lindon's damp, shivering couriers ever reach the outer gate — though the faint cold tang of old sorcery lingers briefly upon your palms.",
                        "next": "enc_184",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                        ],
                    },
                    {
                        "text": "Galadriel's veteran scout recognizes unnatural river-mist the instant his grey steed shies violently on dry ford-stone — adding one more dark, damning footnote to his lady's private ledger, even though the three-hour delay still lets Ost-in-Edhil's bright portal receive you first.",
                        "next": "enc_183",
                        "des": ("pGaladriel_Guile", 0.45, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pGaladriel_Guile", 0.12),
                            ("pElendil_Terror", -0.08),
                            ("FairForm_Terror", -0.06),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_183",
        "title": "The White Gates of Ost-in-Edhil Open Wide",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.98, "pCelebrimbor_Fair", "Greater Than or Equal To", -0.98),
        "prose": (
            "Above the rushing silver waters of the Sirannon stand the white marble gates of "
            "Ost-in-Edhil — City of the Jewel-smiths — framed by red-berried holly trees and tall "
            "bronze-rimmed water-wheels driving singing polishing-stones along terraced canals. Unlike "
            "Lindon's sea-haunted battlements and wary spear-walls, everything here smells of clean "
            "pine-charcoal, hot silver, and breathless creative ambition. No iron halberds bar your "
            "road; instead, master artisans in blue-and-silver guild aprons line the pale stone "
            "bridge, lifting crystal lanterns and chiming small brass hammers in Aulëan salute as the "
            "carved marble doors roll open wide. High above the terraced courtyards rises the great "
            "domed House of the Mírdain, its tall north windows glowing warm with crucible-light — "
            "where Celebrimbor, grandson of Fëanor, awaits the Lord of Gifts."
        ),
        "options": [
            {
                "text": "Pause upon the marble threshold to bless the city's furnaces in pure Quenya, honoring Eregion as the true heir of Tirion.",
                "reactions": [
                    {
                        "text": "Your ringing Valinorean blessing echoes off white marble and bronze water-wheels alike, moving elder smiths to quiet tears of pride. Escorted straight up the gleaming colonnade beneath falling holly-leaves, you ascend toward Celebrimbor's master workshop already crowned in Eregion's awe.",
                        "next": "enc_184",
                        "des": ("FairForm_Terror", 0.50, "Order_Chaos", 0.45, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Fair", 0.14),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Looking up at the soaring white dome of the Mírdain, even Mairon's iron calculation softens for one honest breath: here at last are minds bright enough to grasp real geometry without flinching. You climb the stairs eager to meet Fëanor's grandson.",
                        "next": "enc_184",
                        "des": ("Craft_Sorcery", 0.50, "Domination_Mercy", -0.35, 0.08, ("Order_Chaos", 0.35, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Beneath your radiant Quenya cadence and serene uplifted hands, you quietly map every water-gate, curtain-wall thickness, and narrow marble bridge-span crossing the Sirannon — an unsentimental architect who blesses a bright city while already knowing how to hold or break its walls.",
                        "next": "enc_184",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Walk briskly among the street-level benches first, complimenting apprentices and inspecting Ost-in-Edhil's mithril-working tools firsthand.",
                "reactions": [
                    {
                        "text": "Kneeling beside a startled apprentice's lathe to true a wobbling ruby-drill in two effortless strokes wins the entire lower city before you even reach the palace. Word flies ahead up the marble stairs that Annatar wears greatness lighter than any mortal prince.",
                        "next": "enc_184",
                        "des": ("Craft_Sorcery", 0.50, "FairForm_Terror", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("pCelebrimbor_Fair", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Examining their glowing crucibles firsthand reveals how far Eregion's master smiths have already advanced — and the exact metallurgical threshold where their finest silver-craft still stumbles without Maia lore. Ascending toward Celebrimbor's vaulted hall, you know precisely which secret to offer first.",
                        "next": "enc_184",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                        ],
                    },
                    {
                        "text": "Two sharp-eyed Lindon-born smiths watching silently from a shadowed marble archway note how swiftly your hands memorize every kiln, flue, and alloy ledger across the guild — yet their muted unease vanishes beneath the thunderous applause escorting you uphill to Celebrimbor.",
                        "next": "enc_184",
                        "des": ("Guile_Candor", 0.45, "pGaladriel_Guile", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pGaladriel_Guile", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Present a sealed silver casket at the archway containing pure unblemished Valinorean flux-salts refined by your own Maia craft.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.10, "FairForm_Terror", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Ring_Anchor", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "When the gate-master lifts the silver lid, white crystalline salts shimmer with faint starry fire that smells of snow upon Taniquetil. A reverent hush sweeps the entire courtyard — erasing the last shred of Lindon's warnings as you ascend to Celebrimbor's waiting embrace.",
                        "next": "enc_184",
                        "des": ("Craft_Sorcery", 0.50, "pCelebrimbor_Fair", 0.45, 0.14, ("FairForm_Terror", 0.35, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Fair", 0.14),
                            ("pCelebrimbor_Craft", 0.14),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Your luminous crystalline flux-salts carry an infinitesimal harmonic signature tuned invisibly to your own ancient fëa — a silent metallurgical primer that will render every rare alloy refined inside Ost-in-Edhil subtly receptive once the great ring-forging begins in earnest.",
                        "next": "enc_184",
                        "des": ("Ring_Anchor", 0.50, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even the watchful Longbeard stone-carvers of Khazad-dûm visiting the western market bow deeply in bearded reverence to the silver casket's Valinorean purity — sealing Eregion's marble gate wide behind your heels as the tall domed doors of the Mírdain part.",
                        "next": "enc_184",
                        "des": ("Order_Chaos", 0.45, "pAule_Craft", 0.45, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pAule_Craft", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_184",
        "title": "First Greeting With Celebrimbor, Grandson of Fëanor",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.98, "pCelebrimbor_Craft", "Greater Than or Equal To", -0.98),
        "prose": (
            "Inside the vaulted white hall of the Gwaith-i-Mírdain, tall north-facing lancet windows "
            "pour clear mountain light across long marble benches strewn with spun silver wire, "
            "star-sapphires, and half-cut mithril rings. Celebrimbor son of Curufin steps forward to "
            "meet you himself — dark-haired, fresh charcoal still dusting his slender fingers, his "
            "keen grey eyes shining with the fierce, restless brilliance of Fëanor tempered by quiet "
            "determination to redeem his grandfather's bitter legacy through healing craft. Upon a "
            "carved oak side-table rests Galadriel's warning scroll weighted beneath a raw crystal "
            "prism, read yet pointedly unheeded. Celebrimbor clasps your wrist in warm craftsman's "
            "greeting and asks candidly whether your Aulëan lore can truly preserve the fading beauty "
            "of Middle-earth without repeating the ruinous pride of the Silmarils."
        ),
        "options": [
            {
                "text": "Promise a fellowship of pure preservation — swearing to help Celebrimbor heal Arda's decay and surpass Fëanor without blood or oath.",
                "reactions": [
                    {
                        "text": "Celebrimbor's grey eyes kindle with unmistakable joy; you have spoken the exact dream he carries in secret. Sweeping Galadriel's cautionary parchment aside, he leads you straight toward the inner crucibles of Ost-in-Edhil where the first essays in Ring-lore await.",
                        "next": "enc_185",
                        "des": ("FairForm_Terror", 0.50, "Craft_Sorcery", 0.45, 0.14),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_13_eregion_rings"],
                        "deactivate_spools": ["spool_12_annatar_lindon"],
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("pCelebrimbor_Fair", 0.14),
                            ("p2Cel_Galadriel_Sauron", -0.14),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Your promise rings so clean and noble that even your own dark memory grows strangely quiet for a heartbeat. Walking side by side with Fëanor's grandson into Eregion's vaulted foundry, you enter the greatest collaboration — and deepest trap — of the Second Age.",
                        "next": "enc_185",
                        "des": ("Domination_Mercy", -0.45, "Order_Chaos", 0.45, 0.08, ("Morgoth_Echo", -0.15, -0.25)),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_13_eregion_rings"],
                        "deactivate_spools": ["spool_12_annatar_lindon"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pCelebrimbor_Fair", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("pAule_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Even as you clasp Celebrimbor's warm hand and vow no oath of blood shall mar his rings, your hidden smile gauges the exact depth of his trust — knowing a smith who hates Fëanor's tyranny will never suspect chains forged out of grace.",
                        "next": "enc_185",
                        "des": ("Guile_Candor", 0.50, "Ring_Anchor", 0.45, 0.04),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_13_eregion_rings"],
                        "deactivate_spools": ["spool_12_annatar_lindon"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Address Galadriel's scroll openly right on his bench — inviting Celebrimbor to test every single principle of your craft under his own keen eye.",
                "reactions": [
                    {
                        "text": "Your fearless, unblinking candor disarms Celebrimbor's last hesitation completely. Smiling dryly at his kinswoman's excessive western caution, he turns Galadriel's silver-sealed letter face-down beneath the crystal prism and invites you to claim the honored master's seat beside Eregion's highest furnace.",
                        "next": "enc_185",
                        "des": ("Guile_Candor", 0.45, "p2Cel_Galadriel_Sauron", -0.50, 0.14),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_13_eregion_rings"],
                        "deactivate_spools": ["spool_12_annatar_lindon"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.14),
                            ("p2Galadriel_Cel_Sauron", 0.14),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "Celebrimbor warmly appreciates your quiet respect for his independent judgment; he vows to weigh every new alloy with true Fëanorian rigor while accepting you gladly as chief counselor of the Gwaith-i-Mírdain — beginning the breathless, fateful work of Ost-in-Edhil's golden years.",
                        "next": "enc_185",
                        "des": ("Craft_Sorcery", 0.45, "pFeanor_Craft", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_13_eregion_rings"],
                        "deactivate_spools": ["spool_12_annatar_lindon"],
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pFeanor_Craft", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pGaladriel_Guile", -0.06),
                        ],
                    },
                    {
                        "text": "Even while agreeing to work openly and transparently beside his bench, you notice Celebrimbor still keeps one proud, unbowed corner of his mind strictly to himself — a stubborn Fëanorian spark you will need to watch carefully once the greatest rings take shape.",
                        "next": "enc_185",
                        "des": ("Order_Chaos", 0.45, "pGaladriel_Guile", 0.40, 0.04, ("pCelebrimbor_Craft", 0.35, -0.25)),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_13_eregion_rings"],
                        "deactivate_spools": ["spool_12_annatar_lindon"],
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Pick up an unfinished mithril band from his table and sketch the first secret geometry of a Ring of Power straight onto his wax slate.",
                "reactions": [
                    {
                        "text": "Celebrimbor catches his breath as the recursive harmonic circles lock cleanly together across the slate. Neither Galadriel's warnings nor Lindon's decrees exist for him any longer — only the luminous architecture of the Rings of Power beginning tonight in Eregion.",
                        "next": "enc_185",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.50, 0.14),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_13_eregion_rings"],
                        "deactivate_spools": ["spool_12_annatar_lindon"],
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.14),
                            ("pCelebrimbor_Craft", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pElendil_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Tracing the closed mathematical loop of spirit-binding alloy across the wax slate makes Celebrimbor's slender fingers tremble with awe and faint dread alike — yet fierce creative curiosity triumphs instantly, sealing your fateful partnership inside the shining heart of the Mírdain.",
                        "next": "enc_185",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_13_eregion_rings"],
                        "deactivate_spools": ["spool_12_annatar_lindon"],
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("pCelebrimbor_Craft", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "You leave the hidden master-frequency wholly absent from the etched wax diagram, revealing to Celebrimbor only the radiant preserving curve that heals fading wood and stone — already laying the unseen lock in silence before the first ring-gold is ever poured.",
                        "next": "enc_185",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.45, 0.04),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_13_eregion_rings"],
                        "deactivate_spools": ["spool_12_annatar_lindon"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                        ],
                    },
                ],
            },
            {
                "text": "Speak softly of Aulë's sorrow over broken Beleriand and offer Celebrimbor an equal chair as co-architect of a healed, ordered Middle-earth.",
                "vis": make_metric_gate("FairForm_Terror", 0.30, "Order_Chaos", 0.25, 0.85),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.05, "pCelebrimbor_Craft", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "Treated neither as a suspect kinsman of Fëanor nor a pupil, Celebrimbor stands taller beneath the bright skylight and swears the brotherhood of the anvil with you. Together you step into the roaring inner foundry of Eregion as the Age of the Rings opens.",
                        "next": "enc_185",
                        "des": ("Order_Chaos", 0.50, "FairForm_Terror", 0.45, 0.14, ("Domination_Mercy", 0.0, -0.30)),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_13_eregion_rings"],
                        "deactivate_spools": ["spool_12_annatar_lindon"],
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Fair", 0.14),
                            ("pCelebrimbor_Craft", 0.14),
                            ("p2Cel_Galadriel_Sauron", -0.14),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Your luminous vision of an unwithering, harmoniously ordered Middle-earth echoes the finest unbroken melody of Mairon before Melkor ever called — making Celebrimbor's joyful trust whole and absolute as the roaring master-furnaces of Ost-in-Edhil flare bright against the evening snow.",
                        "next": "enc_185",
                        "des": ("pAule_Craft", 0.45, "Craft_Sorcery", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_13_eregion_rings"],
                        "deactivate_spools": ["spool_12_annatar_lindon"],
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pAule_Craft", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "As Celebrimbor turns eagerly to kindle the silver master-forge beneath the northern skylight, you glance once at Galadriel's disregarded warning upon the carved side-table and smile faintly: Lindon kept its spears, while Annatar just won the jewel-heart of Middle-earth.",
                        "next": "enc_185",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.45, 0.04),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_13_eregion_rings"],
                        "deactivate_spools": ["spool_12_annatar_lindon"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.14),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("Ring_Anchor", 0.12),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_12_encounters(start_index: int = 169) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_12_annatar_lindon",
        specs=SPOOL_12_SPECS,
        start_creation_index=start_index,
        act_num=12,
    )

