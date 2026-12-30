#!/usr/bin/env python3
"""Spool 05 · Act V · The Silmarils, Ungoliant & Return of Morgoth (enc_063 .. enc_077).
3-lane braided diamond DAG (15 scenes, 53 options, 159 reactions, 100% reachable from enc_063)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_05_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_063",
        "title": "The Cry at Lammoth — Ungoliant's Web Closes on Melkor",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.95,
            "Autonomy_Fealty", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Three Ages of your cold, ordered regency over Angband shatter in a single terrible "
            "breath. Across the frozen passes west of the Ered Engrin rips the loudest cry ever "
            "uttered in the northern world — Melkor's own voice, stripped of Valarin majesty and "
            "stretched raw with mortal terror as echoing coastal cliffs catch the shriek and hurl "
            "it back across Lammoth forever. Beneath your feet, Angband's iron galleries shudder. "
            "Deep magma-shafts vomit amber sparks as Gothmog's Balrogs surge from their three-age "
            "slumber like waking lightning, while Thuringwethil's winged scouts beat frantic wings "
            "against the vaulting. Beyond the western glacier, a dome of choking blackness swells "
            "where Ungoliant's webs tighten around your returned master — and through that pitch "
            "void burns an impossible, diamond radiance of three stolen jewels. You stand at the "
            "great basalt map-table as the old order ends."
        ),
        "options": [
            {
                "text": "Sound the war-horns at once and take command of the western relief column ahead of Gothmog's fiery host.",
                "reactions": [
                    {
                        "text": "Your brass signal-horns cut cleanly through the subterranean panic, locking Orc-captains and lesser flame-spirits into ordered files before Gothmog can seize sole initiative. Riding ahead toward the glacial pass, you prove that even in crisis Angband answers your geometry first and raw fury second.",
                        "next": "enc_064",
                        "des": ("Order_Chaos", 0.50, "pGothmog_Order", 0.35, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pGothmog_Order", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog bursts from the magma-well snorting white flame, furious to find your iron vanguard already marshaled across the high defile. For half a heartbeat fire meets cold steel before Melkor's second agonized shriek drives you both westward into the teeth of the gale.",
                        "next": "enc_064",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pGothmog_Terror", -0.12),
                            ("Morgoth_Echo", 0.08),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Even as you muster the relief banners, your swift command seals Angband's inner vaults and secures three Ages of regency ledgers before Melkor's eyes can fall upon them — riding to the rescue without surrendering the levers of your northern realm.",
                        "next": "enc_066",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.04, ("Order_Chaos", 0.25, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pMelkor_Fealty", 0.08),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Send Thuringwethil's shadow-scouts ahead to sample the black cloud smothering Lammoth before committing your main reserves.",
                "reactions": [
                    {
                        "text": "Three of Thuringwethil's swiftest vampyre-bats plunge toward the coastal hollow and vanish without even an echo; a fourth reels back half-blinded, bearing black frost that drinks lantern-light. You realize at once that Melkor's companion is no Maia, but a ravenous void-born parasite.",
                        "next": "enc_065",
                        "des": ("Craft_Sorcery", -0.40, "pUngoliant_Anchor", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pUngoliant_Anchor", 0.14),
                            ("Craft_Sorcery", -0.08),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your measured delay lets Gothmog's Balrogs absorb the first suffocating wave of spider-web while you chart the exact radius of the Unlight from the upper ice-ridge — turning Melkor's extremity into a clinical dissection of a primordial predator.",
                        "next": "enc_065",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("pGothmog_Order", 0.10),
                            ("pMelkor_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Melkor's piercing howl splits the glacier a second time, carrying an unmistakable note of humiliation. Seeing the Vala who once toppled the Pillars of the Lamps reduced to screaming for aid alters every calculation inside your mind before you even cross the pass.",
                        "next": "enc_064",
                        "des": ("Autonomy_Fealty", 0.50, "Morgoth_Echo", -0.35, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Morgoth_Echo", -0.08),
                            ("pMelkor_Fealty", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Remain at the great Iron Gate in austere dignity to prepare an immaculate throne-hall for your returning sovereign.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.25, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.45, "Autonomy_Fealty", "Greater Than or Equal To", -0.45),
                "reactions": [
                    {
                        "text": "While Gothmog races blind into the western frost, you strip every loose banner from Angband's nave, kindle sulfur-braziers along exact meridians, and lay three centuries of tribute-rolls before the black dais. When Melkor staggers home scorched and raging, order itself greets him.",
                        "next": "enc_066",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pMelkor_Order", 0.14),
                            ("pMelkor_Fealty", -0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                    {
                        "text": "Leaving the Balrogs to spend their fury against Ungoliant spares your finest smiths, armorers, and Orc-engineers from pointless slaughter beneath the cliffs, yet Gothmog's snarling heralds already whisper through the sulfur-tunnels that Aulë's dainty goldsmith stayed dry indoors while demons bled on the freezing ice.",
                        "next": "enc_066",
                        "des": ("Guile_Candor", 0.45, "pGothmog_Order", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Standing motionless at the bronze threshold as black mist sweeps the mountain-wall, you feel the tremor of stolen light pass overhead like a bruised star. Your keen craftsman's eye recognizes at once that whatever burns inside Melkor's clenched fist outstrips every bright alloy ever forged beneath Utumno.",
                        "next": "enc_065",
                        "des": ("Craft_Sorcery", 0.45, "pFeanor_Craft", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pFeanor_Craft", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash your full lieutenant's dread across the deep pits, driving every lurking servant upward so Angband meets Melkor as one iron fist.",
                "reactions": [
                    {
                        "text": "Shadows harden into razor-edged ranks along the volcanic stair as your cold will clamps onto ten thousand Orc-minds at once. Even the Balrogs pause half a stride at the sheer sovereign weight of your command before plunging west through the ice-pass.",
                        "next": "enc_064",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pGothmog_Terror", -0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "You sweep forward in black volcanic mail behind the roaring Balrog wedge, drinking in the intoxicating storm of white flame, howling terror, and shattered Valinorean treasure — feeling the old dark harmony of Utumno surge back through every frozen vein of northern Arda as your master returns.",
                        "next": "enc_066",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.45, 0.08, ("Autonomy_Fealty", -0.20, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("pMelkor_Fealty", -0.12),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "Forcing the trembling pit-thralls up into the freezing coastal sleet reveals a chilling metaphysical resonance: wherever Ungoliant's thick Unlight drifts across the ice-floes, even your iron mind-tether momentarily slips from their skulls, hinting at an older, hungrier void-magic far stranger than Melkor's own discord.",
                        "next": "enc_065",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", -0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pUngoliant_Anchor", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_064",
        "title": "Dispatching the Balrogs Across the Ice-Pass",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.95,
            "Morgoth_Echo", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Above the narrow glacial defile of Lammoth, freezing salt-wind lashes your dark cloak as "
            "you look down upon a nightmare. Coiled like a mountain of tar-black mist, Ungoliant has "
            "swollen to monstrous bulk after drinking the Two Trees dry; thick, lightless webs pin "
            "Melkor to the frost-crusted scree while his right fist clutches a smoking iron coffer "
            "blazing with unbearable white fire. Beside you on the basalt ledge, Gothmog's Balrogs "
            "strain like chained furnaces, whips of sevenfold flame spitting sparks that hiss dead "
            "whenever they touch the spider's black vapor. Gothmog barks for an immediate headlong "
            "drop straight into the ravine to hack the creature apart. Yet one clumsy avalanche or "
            "stray lash could bury the priceless jewels or turn the spider's lethal venom straight "
            "onto Melkor's throat."
        ),
        "options": [
            {
                "text": "Order Gothmog's Balrogs to strike in a calibrated pincer of interlocking flame-whips, shearing webs without scorching Melkor.",
                "reactions": [
                    {
                        "text": "Reluctantly obeying your clean firing-arcs, seven Balrogs descend along opposite cliff-rims and snap synchronized lattices of white fire straight across Ungoliant's upper strands. The monster shrieks in agony, loses her choking grip, and flees shrieking south while Melkor drags himself upright, breathing scorched smoke.",
                        "next": "enc_067",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.35, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pMelkor_Fealty", -0.08),
                            ("pUngoliant_Anchor", -0.06),
                        ],
                    },
                    {
                        "text": "As the disciplined whips carve the Unlight apart, your eye catches not Melkor's triumph but his trembling knees and blistered, smoking knuckles clutching the jewel-box. The Vala who once shattered continents needed his lieutenants to save him from a spider.",
                        "next": "enc_068",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.06, ("Morgoth_Echo", 0.0, -0.28)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your cool precision keeps the three burning gems wholly untouched by falling boulders or stray Balrog fire. Rising amid the soot, Melkor locks his molten stare onto your unruffled stance and commands you immediately to his deepest smithy.",
                        "next": "enc_067",
                        "des": ("pMelkor_Order", 0.45, "pFeanor_Craft", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pMelkor_Order", 0.12),
                            ("pFeanor_Craft", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash Gothmog's Balrogs without leash or caution, letting primal flame clash freely against primal void.",
                "reactions": [
                    {
                        "text": "With an earth-shaking roar, Gothmog leaps sheer off the cliff-lip, his flame-legion raining down like shattered meteors. Blinding fire rips through Unlight in thunderous explosions; Ungoliant flees howling into the southern gloom, leaving Gothmog swollen with bloody pride before Melkor's charred feet.",
                        "next": "enc_068",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.40, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Order_Chaos", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pGothmog_Terror", -0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "The ferocious clash of sevenfold flame against choking black web melts half the coastal glacier into boiling scree while you watch wholly unharmed from the basalt crest — calculating both how deeply Ungoliant wounded Melkor's majesty and how perilously careless Gothmog remains in open war.",
                        "next": "enc_068",
                        "des": ("Guile_Candor", 0.45, "pGothmog_Order", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "In the roaring crimson glare of shattered ice-spires and scorching Balrog whips, Melkor stumbles clear of the torn webs clutching the searing jewels hard against his iron breastplate — roaring for a master diadem forged before nightfall to lock their blazing fire away from his ruined palms.",
                        "next": "enc_067",
                        "des": ("FairForm_Terror", -0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pMelkor_Fealty", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hold the Balrogs back for three measured heartbeats so Melkor pays the full humiliation of desperation before rescue arrives.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.10, "Guile_Candor", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("pMelkor_Fealty", "Greater Than or Equal To", -0.35, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Three slow heartbeats stretch like an age while Ungoliant's black coils squeeze another ragged scream from Melkor's throat. When you finally drop your hand and loose the Balrogs, Melkor lives — yet you have taken the exact measure of his terror and his diminished strength.",
                        "next": "enc_068",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("Morgoth_Echo", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("pUngoliant_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog catches the icy stillness of your raised gauntlet across three agonizing heartbeats before the charge and narrows his blazing eyes in dangerous suspicion — yet neither demon nor scorched Dark Lord can prove your deliberate pause was anything save prudent, disciplined battle-timing on treacherous ice.",
                        "next": "enc_068",
                        "des": ("p2Gothmog_Melkor_Sauron", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.14),
                            ("pGothmog_Order", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Those extra moments of crushing pressure sear the Silmarils even deeper into Melkor's flesh before the webs part. Staggering up the pass in agonized silence, he trusts only your cold smith's hands to pry the burning treasure from his blistered grip.",
                        "next": "enc_067",
                        "des": ("Craft_Sorcery", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pFeanor_Craft", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_065",
        "title": "Studying the Unlight — Ungoliant's Famine of Void",
        "acceptability": make_gate_and(
            "Craft_Sorcery", "Greater Than or Equal To", -0.95,
            "Guile_Candor", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "After Gothmog's whips drive Ungoliant screaming south toward the shadowed precipices of "
            "Ered Gorgoroth, a lingering shroud of her Unlight still pools inside Lammoth's icy basin. "
            "It is not honest night such as Varda's stars illuminate, but a heavy, ravenous negation "
            "that swallows flame, warmth, and even memory itself. Kneeling alone at the dead hollow's "
            "rim with quartz phials and silver calipers, you watch frost crystals crumble silently into "
            "nothing wherever the black mist drifts. Scattered across the scorched ice lie glistening "
            "shards of Noldorin jewels Ungoliant chewed and spat away — bright splinters of Formenos "
            "still vibrating with Aulëan symmetry beside the foulest hunger of the outer Void. Few "
            "minds in Eä could stand between pure craft and pure famine without breaking."
        ),
        "options": [
            {
                "text": "Seal a measured ribbon of Unlight inside inscribed obsidian phials to study how negation unravels spirit-light.",
                "reactions": [
                    {
                        "text": "Your cold enchantments snare three threads of living void-mist inside double-walled volcanic glass. Even sealed, the phial drinks the glow from your rings and chills your marrow — giving you a sinister key to sorceries of blinding gloom that Aulë's halls never conceived.",
                        "next": "enc_068",
                        "des": ("Craft_Sorcery", -0.45, "pUngoliant_Anchor", 0.50, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("pUngoliant_Anchor", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Testing the captive negation against a single spark of your own spirit reveals a frightening law: Ungoliant's hunger grows faster than any creature it devours. Seeing how closely Melkor's malice now mirrors that self-consuming void sharpens your quiet distance from him.",
                        "next": "enc_068",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.40, 0.06, ("Morgoth_Echo", 0.10, -0.28)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "A stray splinter of broken Formenos gem rolls against your phial and refuses to dim — holding its silver chime even submerged in void-mist! Astonished by Elven craft that resists Unlight itself, you gather every shattered shard for your private bench.",
                        "next": "enc_069",
                        "des": ("Craft_Sorcery", 0.45, "pFeanor_Craft", 0.45, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pFeanor_Craft", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("pUngoliant_Anchor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Ignore the foul void-vapor and gather the shattered crystal-dust of Formenos to dissect Fëanor's optical geometry.",
                "reactions": [
                    {
                        "text": "Even broken to bright grit beneath spider-fangs, Fëanor's gems refract starlight along impossible twelvefold axes. Turning away from Ungoliant's sterile rot with craftsman's contempt, you hurry back toward Angband's laboratories burning to decipher how an Elf outshone Aulë's apprentices.",
                        "next": "enc_069",
                        "des": ("Craft_Sorcery", 0.50, "pFeanor_Craft", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pFeanor_Craft", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pUngoliant_Anchor", -0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Among the sparkling rubble you uncover a half-melted silver caliper engraved in Valinorean Tengwar — proof that Fëanor mastered harmonic alloys unknown even in Almaren. You slip the relic beneath your mantle without entering a word in Melkor's tribute-rolls.",
                        "next": "enc_069",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pFeanor_Craft", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Comparing the bright Valinorean crystal shards to the steaming black blood Melkor spilled across the frozen scree confirms a stark, unsettling truth: your returned master stole living beauty he can neither craft nor endure, bleeding away his own primordial greatness merely to clutch it in pain.",
                        "next": "enc_068",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("pFeanor_Craft", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Scour the basin clean with clean volcanic fire, refusing to let Ungoliant's mindless anti-order pollute your northern marches.",
                "reactions": [
                    {
                        "text": "Roaring blue furnace-flames sweep the narrow glacial ravine at your lifted palm, burning away every greasy ribbon of spider-mist until honest black stone and clean starlight return. Watching mindless chaos yield swiftly to disciplined fire restores the crisp, austere clarity of Mairon the Architect.",
                        "next": "enc_069",
                        "des": ("Order_Chaos", 0.50, "Morgoth_Echo", -0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Morgoth_Echo", -0.10),
                            ("pUngoliant_Anchor", -0.12),
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Melkor's frost-bitten outriders report your blistering cleansing sweep back to Angband's inner court with uneasy awe — admiring your fierce architectural control over the wasteland while quietly noting how little reverence you showed for the monstrous void-ally who helped slay the Two Trees of Valinor.",
                        "next": "enc_068",
                        "des": ("pMelkor_Order", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pMelkor_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Where your disciplined cleansing flame melts the blackened ice-crust down to raw scree, three scorched silver drafting-plaques from Fëanor's looted treasury glint wholly intact beneath the ash — drawing your keen surveyor's mind swiftly from Ungoliant's sterile void toward the peerless craft of the Noldor.",
                        "next": "enc_069",
                        "des": ("Craft_Sorcery", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Breathe a sliver of the cold Unlight inward to test whether a Maia of Aulë can bind Void-famine into his own shadow-form.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.05, "Craft_Sorcery", "Less Than or Equal To", 0.55),
                "perf": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.40, "Ring_Anchor", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "Freezing blackness coils around your spirit like liquid tar, dimming your aura until even snow refuses to reflect your silhouette. You wrestle the famine into submission by sheer iron will — emerging colder, darker, and infinitely harder to read than before.",
                        "next": "enc_068",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.45, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Craft_Sorcery", -0.12),
                            ("pUngoliant_Anchor", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", -0.08),
                        ],
                    },
                    {
                        "text": "The void-chill bites back fiercely, threatening to unmake your crisp Aulëan form until you anchor your essence onto a single silver crystal shard at your knee — teaching you an unforgettable lesson about tethering spirit to forged matter.",
                        "next": "enc_069",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.35, 0.08, ("Ring_Anchor", 0.25, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("pUngoliant_Anchor", 0.10),
                            ("pFeanor_Craft", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Tasting even one drop of that bottomless, light-starved craving leaves you grimly certain of Melkor's eventual doom: whoever feeds solely on negation inevitably shrinks into a hollow husk. You climb the freezing pass back to Angband wearing darker shadows and a far cooler, lonelier ambition.",
                        "next": "enc_068",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_066",
        "title": "Kneeling Before a Changed Master — Morgoth Bauglir",
        "acceptability": make_gate_and(
            "Autonomy_Fealty", "Greater Than or Equal To", -0.95,
            "pMelkor_Fealty", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "In the cavernous basalt hall of Angband's deepest seat, Melkor sits enthroned once more "
            "— yet the towering, shifting sovereign who once walked Valinor in blinding splendor is "
            "gone beyond recall. Locked permanently inside a hulk of scorched, volcanic dread, he "
            "resembles a blackened peak veined with sluggish lava; his gaze darts nervously across "
            "the shadows, and from the blistered hands clamped upon his lap spills the searing white "
            "radiance of the three stolen Silmarils. Before his iron footstool you lay three Ages of "
            "meticulous regency ledgers: rebuilt tunnels, bred Orc-cohorts, stockpiled iron, and "
            "watch-towers stretching south toward Beleriand. Beside the throne, Gothmog watches in "
            "smoldering silence, hoping Morgoth's paranoid jealousy will blast the steward who ruled "
            "too capably in his absence."
        ),
        "options": [
            {
                "text": "Bow with flawless, serene formality and present your three-age ledgers as humble tribute to the King of the World.",
                "reactions": [
                    {
                        "text": "Your spotless deference disarms Morgoth's twitching paranoia while your crisp inventories dazzle his hunger for war. Dismissing Gothmog's muttered snarls with a blackened hand, Morgoth invests you as Chief Architect of Angband and commands you to forge a crown worthy of his burning spoil.",
                        "next": "enc_067",
                        "des": ("Guile_Candor", 0.50, "pMelkor_Order", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Order", 0.14),
                            ("pMelkor_Fealty", -0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "Even as you lower your brow to the basalt floor, your keen eyes scan the looted Formenos chests piled beside the dais — spotting Fëanor's crystalline treatises and silver tools untouched amid the ash. Morgoth grants you free access to the spoils without grasping their true worth.",
                        "next": "enc_069",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pFeanor_Craft", 0.12),
                            ("pMelkor_Fealty", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Your gracious kneeling stokes Gothmog's venomous distrust: the Lord of Balrogs reads every immaculate column of your ledger as proof you planned never to hand Angband back. Yet Morgoth needs your mind far too keenly to indulge a demon's grudge.",
                        "next": "enc_067",
                        "des": ("pGothmog_Order", 0.45, "Order_Chaos", 0.40, 0.04, ("Autonomy_Fealty", 0.10, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Speak bluntly as co-architect of the North, warning that blind rage will waste the empire you preserved for three Ages.",
                "reactions": [
                    {
                        "text": "Sulfur-smoke erupts from Morgoth's iron collar as he rises half a stride in towering wrath — yet he checks the blow when he sees you neither flinch nor draw steel. Grudgingly respecting steel that meets his own, he assigns you the Iron Crown itself.",
                        "next": "enc_067",
                        "des": ("Guile_Candor", -0.45, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", -0.12),
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.12),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Your stark, unvarnished candor stings Morgoth's scorched pride so sharply that he snarls through choking smoke and waves you out of the inner throne-hall into the outer vaults — leaving you blissfully free and unguarded among the plundered books, lenses, and crystal-craft carried from Formenos.",
                        "next": "enc_069",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("pFeanor_Craft", 0.10),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Gothmog barks a crackling laugh of black sparks as Morgoth's wounded fury shakes the iron pillars of the nave, yet even the Lord of Balrogs shifts back half a pace seeing a solitary Maia challenge the Dark Lord to his face and walk away intact.",
                        "next": "enc_067",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pGothmog_Terror", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Ask leave to inspect the stolen treasures of Formenos directly, flattering Morgoth's triumph over Valinor while mapping Fëanor's craft.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.05, "Guile_Candor", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "FairForm_Terror", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "Praising his sack of the Two Trees and the slaying of Finwë soothes Morgoth's bruised ego like cool oil. He gestures grandly toward the silver-bound chests of Formenos, granting you private study of every stolen instrument and theorem while his own gaze stays fixed solely on the three jewels.",
                        "next": "enc_069",
                        "des": ("Craft_Sorcery", 0.50, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pFeanor_Craft", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "As you bend over the plundered Noldorin reliquaries, Morgoth's scorching gaze lingers upon your bright smith's fingers: 'First fashion me a band of iron to seat these three fires above my brow,' he growls, 'then take what dust remains.'",
                        "next": "enc_067",
                        "des": ("pMelkor_Order", 0.45, "Ring_Anchor", 0.40, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Listening to Morgoth boast of poisoning Laurelin and Telperion fills your precise mind with a sudden, chilly revulsion: he destroyed light he could have governed. You bow politely and withdraw to Fëanor's notebooks before he catches the frost in your eyes.",
                        "next": "enc_069",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", -0.40, 0.04, ("Domination_Mercy", 0.0, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pFeanor_Craft", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_067",
        "title": "Forging the Iron Crown for the Three Burning Jewels",
        "acceptability": make_gate_and(
            "Craft_Sorcery", "Greater Than or Equal To", -0.95,
            "Order_Chaos", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "In Angband's deepest magma-hearth, where rivers of black iron hiss across granite "
            "troughs, you stand over the grand anvil before the greatest metallurgical trial since "
            "the Two Lamps. Inside lead-lined bronze tongs rest the three Silmarils — three heartbeats "
            "of blended gold and silver starfire that burn untouched by shadow, etching your own dark "
            "silhouette straight into the flagstones behind you. Neither Gothmog nor any lesser "
            "servant dares draw within ten paces without blistering; Morgoth himself looms in the "
            "smoke-archway, impatient for a heavy iron crown that will proclaim him King of the "
            "World while lifting the searing jewels off his ruined hands. Every hammer-blow upon this "
            "black alloy demands Aulë's loftiest precision — yet a master smith always decides what "
            "secret geometry lives inside the metal he seals."
        ),
        "options": [
            {
                "text": "Forge a work of severe, balanced perfection — seating all three Silmarils cleanly in black star-iron without flaw.",
                "reactions": [
                    {
                        "text": "For seven sleepless watches your hammer sings with clean Aulëan measure until the great jagged diadem cools in black oil and clasps all three Silmarils in symmetrical claws. Even Morgoth falls silent when the terrible splendor settles upon his brow, elevating you above every captain of Angband.",
                        "next": "enc_070",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.14),
                            ("pFeanor_Craft", 0.10),
                            ("pAule_Craft", 0.08),
                            ("Morgoth_Echo", -0.04),
                        ],
                    },
                    {
                        "text": "Handling the living hallow of the Silmarils scorches your palms white-hot even through enchanted tongs — yet the pure beauty of their locked radiance wakes an ache for unmarred creation that lingers long after Morgoth turns toward raising Thangorodrim.",
                        "next": "enc_070",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.40, 0.06, ("Morgoth_Echo", -0.15, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "When the crowned Dark Lord strides back to the map-hall, word of the jewel-theft has already sparked bloodshed across the western sea. You wash the bright star-dust from your fingers as swift messengers bring alarming rumors from Aman.",
                        "next": "enc_071",
                        "des": ("Guile_Candor", 0.40, "pFeanor_Craft", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pMelkor_Order", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Inscribe microscopic harmonic channels inside the iron brow-band so the crown's weight slowly magnifies Morgoth's inward drag.",
                "reactions": [
                    {
                        "text": "Invisible beneath the jagged spires, your hairline grooves funnel every pulse of Silmaril heat straight down into the iron collar's spine. Morgoth feels only awesome mass and regal dread, never guessing his loyal smith forged a gilded yoke around his diminishing will.",
                        "next": "enc_070",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Working hair-thin binding-runes into living star-iron beside the blazing Silmarils reveals how forged rings and crowns can siphon spirit-weight silently across centuries without breaking their bearer's pride — an audacious metallurgical prototype for the far subtler golden bands you will one day craft in Eregion.",
                        "next": "enc_071",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "As Morgoth lifts the finished crown onto his head, a faint tremor crosses his brow before pride masks the pain. He orders the great slag-mountains heaped above Angband's gates at once, leaning heavily upon your counsel while his own strength slowly coarsens.",
                        "next": "enc_070",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Leave one hairline release-notch beneath the central bezel so a deft knife could pry a Silmaril free in a future age.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.05, "Autonomy_Fealty", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.05, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "With a needle of diamond-steel you leave an unnoticeable stress-seam along the central claw — sturdy enough to survive battle-axes, yet yielding to one exact leverage angle. You smile faintly in the soot: no tyrant's crown should ever lack a secret key.",
                        "next": "enc_071",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.45, 0.12, ("Craft_Sorcery", 0.35, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pFeanor_Craft", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Whether that secret notch one day serves your own hand or some desperate thief from Beleriand, you refuse to lock the finest light in Arda into unbreakable finality. Morgoth accepts the blazing diadem completely blind to the hairline mercy hidden inside his iron.",
                        "next": "enc_071",
                        "des": ("Domination_Mercy", -0.40, "Craft_Sorcery", 0.45, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pLuthien_Mercy", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Sealing the flawed claw under a thin glaze of blackened adamant demands nerve of ice while Morgoth watches six paces away. When he turns satisfied toward the fortress plans, your heartbeat scarcely quickens — mastery proven under the Dark Lord's own eyes.",
                        "next": "enc_070",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Quench the glowing crown in sorcerous shadow-blood so its blackened iron radiates crushing dread across every hall of Angband.",
                "reactions": [
                    {
                        "text": "Foul crimson steam roars to the rafters as dark incantations fuse into the cooling iron, framing the pure Silmarils in serrated claws of terror. Morgoth laughs in awful triumph as the diadem locks onto his skull — binding his reign and yours alike to relentless dread.",
                        "next": "enc_070",
                        "des": ("Morgoth_Echo", 0.50, "Craft_Sorcery", -0.45, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("pGothmog_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "The dark quenching burns away every trace of Aulë's gentle schooling from the alloy, leaving raw jagged majesty that makes Orcs and Balrogs alike drop to their knees — though the three jewels themselves blaze fiercer in quiet defiance of the stain.",
                        "next": "enc_071",
                        "des": ("FairForm_Terror", -0.50, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pAule_Craft", -0.10),
                        ],
                    },
                    {
                        "text": "As the sorcerous black iron hisses cool inside its crimson trough, thick choking fumes stream swiftly up Angband's volcanic flues to join the rising ash-plumes overhead — dark harbingers of the triple smoking slag-mountains Morgoth now commands you to heave skyward above his iron gates.",
                        "next": "enc_070",
                        "des": ("Ring_Anchor", 0.40, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pMelkor_Order", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_068",
        "title": "Morgoth's Burned Hands — Measuring a Diminished Vala",
        "acceptability": make_gate_and(
            "Autonomy_Fealty", "Greater Than or Equal To", -0.95,
            "Order_Chaos", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "In the stifling ash-gallery behind the iron throne, you attend Morgoth while no Balrog "
            "or thrall dares listen. The Iron Crown weighs heavily upon his skull, its three jewels "
            "casting merciless white light across his scorched brow, while both his colossal hands "
            "remain blackened, split, and perpetually agonized from clutching the hallowed casket "
            "across the ice. The acrid odor of charred flesh clings to the basalt chamber. Yet to "
            "your razor-sharp Ainu perception, the burned palms are merely the outward symptom of a "
            "far deeper ruin: to poison the Two Trees and pour his hatred into the bedrock of Middle-earth, "
            "the mightiest of all created spirits has spent his native potency like spilled oil. He "
            "can no longer walk fair, nor mend his wounds, nor bear to risk himself outside his deep "
            "pits. You stand two paces from a shrinking god."
        ),
        "options": [
            {
                "text": "Offer cool ointments of tempered ash-oil and quiet reassurance, binding his wounded paranoia wholly to your indispensable service.",
                "reactions": [
                    {
                        "text": "Your deft, unhurried hands wrap his blackened wrists in chilled silver-mesh salves that dull the throb without challenging his majesty. Grateful yet suspicious of all others, Morgoth entrusts you with the entire western intelligence web as reports of Noldorin blood begin arriving from Aman.",
                        "next": "enc_071",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.08),
                            ("pMelkor_Fealty", -0.12),
                            ("pMelkor_Order", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Gothmog_Melkor_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Tenderness from Mairon is a sharper weapon than Gothmog's axe: while you dress his burns, Morgoth mutters half-mad boasts about his poisoned roots beneath Beleriand — giving you an exact map of where his dispersed Ring-element runs strongest in Middle-earth's matter.",
                        "next": "enc_072",
                        "des": ("Ring_Anchor", 0.50, "Guile_Candor", 0.40, 0.08, ("Autonomy_Fealty", 0.25, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pMelkor_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "Looking closely at the weeping sores that even a Vala cannot heal brings a sudden, chilling clarity: power poured into hatred weakens its master forever. You bow politely and step toward the western watch-towers already planning a cleaner sovereignty than his.",
                        "next": "enc_071",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", -0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Diagnose his spiritual dissipation aloud with clinical precision, urging him to centralize power instead of wasting it in blind spite.",
                "reactions": [
                    {
                        "text": "Morgoth's molten eyes flare with murderous rage at having his diminishment named aloud — yet the sheer accuracy of your analysis freezes his clenched fist. Rather than strike you down, he snaps that you may take command of the western coastal scouts and prove your cold wisdom.",
                        "next": "enc_072",
                        "des": ("Guile_Candor", -0.45, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", -0.12),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("pMelkor_Order", 0.12),
                        ],
                    },
                    {
                        "text": "He snarls back that Arda itself is now his vast Ring — every gold vein and storm-cloud answering his malice! The phrase strikes your mind like lightning: if diffusing power across a continent dilutes a Vala, concentrating power into one focused vessel could elevate a Maia.",
                        "next": "enc_072",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Your blunt clinical reckoning bruises Morgoth's raw Valarin pride deeply enough that he summons Gothmog's fiery escort back to the inner throne, reassigning you coldly to the western watch-rooms to sift incoming intelligence from Aman's shores while he broods alone over his burning wounds.",
                        "next": "enc_071",
                        "des": ("pMelkor_Fealty", 0.45, "p2Gothmog_Melkor_Sauron", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pMelkor_Fealty", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", -0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stand silently in the white glare of the Silmarils, quietly calibrating how far Morgoth's aura has shrunk since Utumno's heyday.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.35, "Guile_Candor", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Measuring the exact thinning of his spiritual radiance gives you an intoxicating revelation: Morgoth has traded boundless Valarin might for earthly bulk and jealous terror. When the Valar finally break him in some distant age, his throne will lie empty for a wiser architect.",
                        "next": "enc_072",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Even diminished, Morgoth senses the quiet calculation behind your still eyes and grins horribly through smoke: 'You wait to outlive me, little smith. Good — only sharp knives stay useful.' He dispatches you west to watch for the returning Exiles.",
                        "next": "enc_071",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.08, ("pMelkor_Fealty", 0.10, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your silent audit confirms that the three Silmarils hurt Morgoth not merely by Varda's hallow, but because pure unmarred craft rejects chaotic tyranny. Turning toward the western lookout, you vow your own works will never betray their maker's hand.",
                        "next": "enc_072",
                        "des": ("Craft_Sorcery", 0.45, "pFeanor_Craft", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pFeanor_Craft", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_069",
        "title": "The Stolen Lore of Fëanor — Craft Beyond Aulë's Pupils",
        "acceptability": make_gate_and(
            "Craft_Sorcery", "Greater Than or Equal To", -0.95,
            "Order_Chaos", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Behind locked basalt doors in your quiet upper sanctum, you spread the looted treasures "
            "of Formenos across a slate drafting-table: charred leather folios in Fëanor's crisp "
            "script, broken lenses of diamond-quartz, and silver calipers stained with dried starlight. "
            "For the first time since the Great Music, genuine astonishment cuts through Mairon's "
            "immortal pride. Where Aulë hammered continents and you perfected tectonic geometry, "
            "this fiery mortal-framed Elf discovered silima — a crystalline lattice that captured the "
            "living radiance of the Two Trees so beauty could outlast its own death! Examining his "
            "refraction equations beside fragments of shattered seeing-stones, you feel the whole "
            "architecture of Arda shift beneath your fingertips. Whoever deciphers how spirit binds "
            "permanently into crafted matter holds the secret of everlasting dominion — or healing."
        ),
        "options": [
            {
                "text": "Apply Fëanor's structural lattice immediately to Angband's grand engineering, translating his gem-ratios into towering volcanic masonry.",
                "reactions": [
                    {
                        "text": "Adapting Fëanor's twelvefold stress-angles to basalt buttresses and magma-flues lets you draft triple volcanic fortresses far taller than natural stone could ever bear. You fold the stolen folios away and descend to the gate-quarries ready to raise Thangorodrim itself.",
                        "next": "enc_070",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("pFeanor_Craft", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Even while turning Noldorin crystal-geometry into black fortresses, you marvel at the sheer burning ego embedded in Fëanor's margins — recognizing an adversary whose fierce genius will stop at nothing, not even kinslaying, to reclaim what he wrought.",
                        "next": "enc_072",
                        "des": ("pFeanor_Craft", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pFeanor_Craft", 0.14),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Turning luminous Elven gem-craft into jagged black iron bastions gives you a cold, austere thrill across your knuckles: Fëanor built shimmering jewels for proud wonder, while you translate his deepest harmonic laws into towering volcanic walls built to shatter armies and lock a continent still.",
                        "next": "enc_070",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Copy Fëanor's spirit-binding theorems into your private cipher and burn the originals so neither Morgoth nor Gothmog ever sees them.",
                "reactions": [
                    {
                        "text": "Blue flames curl through the Formenos parchments once every crystal ratio sits locked inside your flawless memory. Morgoth may own the stolen Silmarils on his brow, yet Mairon alone now owns the intellectual seed that will one day blossom into the Great Rings.",
                        "next": "enc_072",
                        "des": ("Guile_Candor", 0.50, "Ring_Anchor", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("pFeanor_Craft", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Reducing priceless Formenos treatises to white ash pains your Aulëan instincts for half a breath, yet total secrecy buys priceless sovereignty: when Fëanor's proud kin eventually cross the western sea, you will understand the hidden lattice of their finest works better than their own grandchildren.",
                        "next": "enc_072",
                        "des": ("Autonomy_Fealty", 0.50, "Craft_Sorcery", 0.40, 0.08, ("Guile_Candor", 0.25, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pFeanor_Craft", 0.10),
                        ],
                    },
                    {
                        "text": "Brushing the last curl of white parchment ash into a cold bronze brazier, you descend smoothly toward the roaring iron quarries carrying a calm, secret superiority: while Morgoth heaps crude volcanic rubble solely to intimidate Beleriand, your own horizon already reaches two Ages past him.",
                        "next": "enc_070",
                        "des": ("Order_Chaos", 0.45, "pMelkor_Fealty", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Invert Fëanor's luminous crystal-diagrams into dark sorcerous mirrors designed to spy upon Noldorin hosts across the western sea.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.15, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.10, "Domination_Mercy", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Polishing dense volcanic glass along Fëanor's exact palantír curvature yields a chilling black scrying-bowl that pierces sea-fog and mountain distance alike. Peering swiftly west across dark starlit waves, you catch the first scarlet flare of burning white swan-ships lighting the cold Firth of Drengist.",
                        "next": "enc_072",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.45, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Twisting the proudest Elf-lord's luminous optics into cold instruments of dark surveillance delights Morgoth's bitter malice when you unveil the gleaming obsidian bowl before his throne. He bids you raise a towering fortress-crest atop Thangorodrim's triple peaks to house your watchful peering towers.",
                        "next": "enc_070",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Even inverted inside black volcanic glass and quenched in Angband's bitter sulfur-smoke, Fëanor's crystalline curves still hum with fierce, stubborn mathematical brilliance — proving to your quiet respect that true sub-creation cannot be wholly degraded without leaving a keen, dangerous edge behind in the craft.",
                        "next": "enc_072",
                        "des": ("pFeanor_Craft", 0.45, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pFeanor_Craft", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Set a splinter of Formenos silima inside your golden calipers and strike the pure harmonic that binds living light without enslaving it.",
                "secret": True,
                "vis": make_metric_gate("Craft_Sorcery", 0.30, "Ring_Anchor", 0.15, 0.72, "pFeanor_Craft", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.05, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "The crystal splinter rings with a high, aching chord that silences every hammer in Angband. Soot falls away from the drafting-table as a vision opens between Formenos and Aulë's forge — an unwritten crucible where Mairon and Fëanor's craft meet beyond Morgoth's shadow.",
                        "next": "page_secret_05",
                        "des": ("Craft_Sorcery", 0.55, "pFeanor_Craft", 0.50, 0.18, ("Ring_Anchor", 0.20, -0.35)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pFeanor_Craft", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "Twin streams of golden and silver geometry leap cleanly from your calipers, revealing how light can be anchored in lasting beauty without draining either maker or world — pulling you into a hushed secret crucible outside Angband's black calendar.",
                        "next": "page_secret_05",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Just as the crystalline overtone peaks, a tremor of Morgoth's dark rage shatters the splinter across the slate — leaving glowing dust on your sleeves as distant warning-horns announce crimson fire rising over the western coast at Losgar.",
                        "next": "enc_072",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.45, -0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("pFeanor_Craft", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_070",
        "title": "Raising the Triple Peaks of Thangorodrim",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.95,
            "Craft_Sorcery", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Above the deep iron doors of Angband, Morgoth demands a barrier visible from the green "
            "vales of Beleriand — three stupendous volcanic peaks piled high from broken slag, tunnel "
            "dross, and molten basalt torn out of the northern crust. Under your lifted baton, forty "
            "thousand chained thralls, stone-giants, and fire-spirits heave smoking black strata "
            "into the freezing stars until the triple fangs of Thangorodrim dwarf the Iron Mountains "
            "themselves, vomiting sulfur-plumes that blot out half the northern sky. Ash snows "
            "steadily across the grass of Ard-galen. Every vent and buttress answers your surveying "
            "lines: you can shape these peaks into an impregnable citadel of cool engineering, a "
            "vast choking furnace of sorcerous dread, or a hollow monument that blinds Morgoth while "
            "giving you hidden sally-gates to the outer world."
        ),
        "options": [
            {
                "text": "Engineer clean counter-buttresses, vented air-shafts, and interlocking killing-fields turning Thangorodrim into an unbreakable military machine.",
                "reactions": [
                    {
                        "text": "Your load-bearing ribs lock the slag-heaps into razor-edged bastions capable of withstanding siege for centuries, while concealed culverts keep Angband's deep barracks breathable beneath the ash. When the first Noldorin vanguard arrives beneath the stars, they face steel geometry rather than crude rubble.",
                        "next": "enc_073",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pMelkor_Order", 0.14),
                            ("pGothmog_Order", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Even suspicious Gothmog begrudgingly admires the vast recessed fire-gates and sheltered lava-ramps you carve straight into the central volcanic peak's throat — allowing his roaring Balrog squadrons to pour completely unseen onto the ash-plain whenever a rash Noldorin vanguard pushes too close to Angband.",
                        "next": "enc_074",
                        "des": ("pGothmog_Order", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Standing alone atop the highest smoking parapet as the triple volcanic chimneys settle into a steady roaring draft, you gaze south across Ard-galen's starlit plain with quiet pride — Aulë's ancient structural discipline reborn in black iron-stone, poised to test the proud returning Elves.",
                        "next": "enc_073",
                        "des": ("Autonomy_Fealty", 0.45, "pAule_Craft", 0.40, 0.04, ("Order_Chaos", 0.35, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Choke the triple chimneys with sulfur-curses and dark smoke-screens so permanent gloom blankets every northern league.",
                "reactions": [
                    {
                        "text": "Black billowing canopies unroll leagues southward from your rigged fumaroles, blotting Varda's starlight and choking the air with acrid despair. Morgoth exults in the suffocating dark, letting his Balrogs hunt invisible beneath the ash-veil as Fëanor's vanguard draws near.",
                        "next": "enc_074",
                        "des": ("Morgoth_Echo", 0.50, "Craft_Sorcery", -0.45, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.12),
                            ("Order_Chaos", -0.08),
                            ("pMelkor_Fealty", -0.10),
                            ("pUngoliant_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Beneath your rolling sulfur-black ash-curtain, forty thousand iron-shod Orc-regiments march south through the mountain-passes toward Hithlum utterly undetected until the very eve of battle — trading crisp Aulëan visibility for the suffocating, primal terror of unseen shadow-legions surging straight out of blinding volcanic night.",
                        "next": "enc_073",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pGothmog_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Yet even as your blackest vents belch choking poison across the northern marches, deep basalt chambers rattle angrily under unvented magma-pressures far below — reminding your cool surveyor's mind that unchecked Morgothian malice always gnaws quietly at the structural foundations beneath its own iron throne.",
                        "next": "enc_074",
                        "des": ("Order_Chaos", -0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Order_Chaos", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("pMelkor_Order", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Drive the slave-gangs ruthlessly day and night to finish before the Elves can organize, sacrificing weak thralls to speed.",
                "reactions": [
                    {
                        "text": "Thousands of broken Orcs and enslaved trolls vanish beneath sliding lava-talus, yet the triple peaks stand finished months ahead of every forecast. Standing above the smoking graveyard, you feel only cold satisfaction at an equation balanced in flesh and basalt.",
                        "next": "enc_073",
                        "des": ("Domination_Mercy", 0.55, "Order_Chaos", 0.35, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.12),
                            ("pMelkor_Order", 0.10),
                            ("pAule_Mercy", 0.12),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "The sheer relentless pace and merciless toll of crushed thralls delights Gothmog's flame-whipped captains and terrorizes every surviving Orc-lieutenant into breathless, mute obedience — forging a hardened iron Angband where even a heartbeat of hesitation dies faster beneath the lash than open treason ever could.",
                        "next": "enc_074",
                        "des": ("pGothmog_Terror", -0.45, "Morgoth_Echo", 0.45, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pGothmog_Terror", -0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Completed whole seasons ahead of Morgoth's darkest schedule, the sheer black iron ramparts stand fully manned with cauldrons of boiling pitch, bolted murder-holes, and recessed Balrog sally-ports long before Fëanor's rash crimson banners race blindly out across the barren cinders of Dor Daedeloth.",
                        "next": "enc_074",
                        "des": ("pMelkor_Order", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pFeanor_Craft", -0.06),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Carve secret private galleries and unmarked posterns inside the western peak known solely to your own cipher-sealed servants.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "Autonomy_Fealty", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Craft_Sorcery", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Behind false seams of solid porphyry, your quiet stone-smiths hollow out three unmarked exits opening straight onto the western passes — ensuring that if Morgoth's paranoia or Valarin wrath ever seals Angband's main gate, Mairon still walks free.",
                        "next": "enc_073",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.50, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "From those unmapped western arrow-slits cut high inside the smoking slag-wall you command an unobstructed eagle's watch over all of Dor Daedeloth, placing yourself in prime vantage to witness Gothmog's coming Balrog ambush against Fëanor without ever standing beneath the demon-captain's jealous shadow.",
                        "next": "enc_074",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.45, 0.08, ("Autonomy_Fealty", 0.30, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("pFeanor_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Before sealing the unmarked porphyry doors behind smooth volcanic seams, you cache silver measuring-calipers, ciphered copies of Fëanor's crystal diagrams, and unmarred copper drafting-plates inside the secret western vault — laying the quiet, independent foundation of your own future dominion beyond Morgoth's sight.",
                        "next": "enc_073",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.45, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pFeanor_Craft", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_071",
        "title": "Spies Report the Kinslaying at Alqualondë",
        "acceptability": make_gate_and(
            "Guile_Candor", "Greater Than or Equal To", -0.95,
            "Order_Chaos", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Out of the freezing western sea-mist collapses one of Thuringwethil's far-ranging "
            "shadow-falcons, its wings crusted with salt-ice and its beak bearing a bone cipher-tube "
            "from the outer coasts of Aman. Unrolling the hair-thin vellum across your slate table, "
            "you read intelligence more astonishing than any siege-report: consumed by madness over "
            "the stolen Silmarils, Fëanor has led the Noldor in naked slaughter against their own "
            "Teleri kin at the white Swan-haven of Alqualondë, dyeing pearl-strewn quays crimson "
            "to seize the white fleet! Mandos himself has uttered the Doom of the North upon the "
            "Exiles. Across the throne-hall, Morgoth roars with ugly laughter, delighted to watch "
            "Ilúvatar's Firstborn butcher one another. You read the dispatch twice in cold silence: "
            "divided by blood-guilt, the fiercest warriors of Aman are nonetheless crossing the sea."
        ),
        "options": [
            {
                "text": "Send silent whisperers south into Doriath and Falas to leak the truth of Alqualondë, poisoning Thingol against the coming Noldor.",
                "reactions": [
                    {
                        "text": "Long before the first Exiles knock at Menegroth's gates, your veiled rumors drift down the Sirion like thin winter mist — ensuring that Elu Thingol and Melian will greet Fëanor's blood-stained kin with frost instead of unified Elven arms.",
                        "next": "enc_075",
                        "des": ("Guile_Candor", 0.50, "pThingol_Guile", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pThingol_Guile", 0.14),
                            ("p2Melian_Thingol_Feanor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.06),
                            ("pMelian_Fair", -0.08),
                        ],
                    },
                    {
                        "text": "Across the green woods of Doriath, Melian's keen Maia intuition catches the faint shadow riding your southern wind, yet not even her girdle can un-spill Teleri blood at Alqualondë. Your subtle whisper fractures Beleriand's coming alliances before a single Noldorin banner reaches Middle-earth.",
                        "next": "enc_075",
                        "des": ("pMelian_Order", 0.45, "Guile_Candor", 0.45, 0.08, ("FairForm_Terror", 0.15, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pMelian_Order", 0.10),
                            ("p2Melian_Thingol_Feanor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "While your veiled rumors travel quietly southward down the Sirion toward Thingol's halls in Menegroth, you simultaneously tighten Angband's northern killing-fields — calculating cleanly that an Elven prince reckless enough to butcher his own kindred at Alqualondë will charge blindly into Gothmog's waiting fire.",
                        "next": "enc_074",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pThingol_Guile", 0.10),
                            ("pFeanor_Craft", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Study Fëanor's psychology in the dispatch and lay a deliberate bait of retreating Orcs to lure him far ahead of his host.",
                "reactions": [
                    {
                        "text": "A mind hot enough to burn bridges with both Valar and Teleri will never wait for flank-guards when Thangorodrim gleams on the horizon. You draft a feigned collapse across Ard-galen designed specifically to draw Fëanor alone into Gothmog's waiting Balrog ring.",
                        "next": "enc_074",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pFeanor_Craft", -0.08),
                        ],
                    },
                    {
                        "text": "Gothmog grins through curling black smoke and trailing embers when you trace the crisp basalt kill-box geometry across the slate war-table — a rare, chilling moment of harmony between Angband's two rival captains united seamlessly by the approaching scent of hot Valinorean blood.",
                        "next": "enc_074",
                        "des": ("Domination_Mercy", 0.45, "pGothmog_Order", 0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Even while plotting Fëanor's fiery death-snare across Dor Daedeloth, your careful eye marks a darker omen buried at the footnote of the scout's cipher: the Valar have not fallen passive in Valinor, and strange new vessels of blinding light are rumored inside Aulë's workshops.",
                        "next": "enc_075",
                        "des": ("Craft_Sorcery", 0.45, "pAule_Craft", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pManwe_Echo", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Warn Morgoth gravely that Valinor's silence masks a counter-stroke — urging fortification against whatever new light the Valar fashion.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.05, "Craft_Sorcery", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.20, "Morgoth_Echo", "Less Than or Equal To", 0.65),
                "reactions": [
                    {
                        "text": "Knowing Aulë's stubborn heart better than Morgoth ever did, you predict that Varda and the Smith will not leave Middle-earth in starlit dark forever. You order deep vaulted shutters and subterranean storehouses sealed just before strange new lights break the sky.",
                        "next": "enc_075",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pAule_Craft", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("Morgoth_Echo", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Morgoth sneers down from his smoking iron dais at your austere caution while reveling loudly in the Elves' bloody kinslaying — until pale silver Isil and blazing golden Anar tear open his darkened heavens weeks later, proving your cool foresight worth ten legions of Balrogs.",
                        "next": "enc_075",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", -0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", -0.10),
                            ("pMelkor_Order", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Hearing of Alqualondë's pearl-white quays and carved swan-harbors drowned in Elven kin-blood brings an unexpected, austere chill even to Mairon's hardened heart: how swiftly the brightest Children of Ilúvatar descend into senseless carnage whenever unbridled passion outruns sovereign order and measured law.",
                        "next": "enc_074",
                        "des": ("Domination_Mercy", -0.45, "p2Melian_Thingol_Feanor", 0.40, 0.04, ("Order_Chaos", 0.30, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_072",
        "title": "The Burning of the Swan-Ships at Losgar",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.95,
            "Guile_Candor", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Upon the jagged western watch-crag above Hithlum's snowy wall, you lift your eyes as a "
            "sudden scarlet furnace climbs the starlit sky far across the Firth of Drengist. Scouts "
            "scramble up the frost-bitten steps breathless with disbelief: Fëanor has made landfall "
            "in Middle-earth aboard stolen white swan-ships — and rather than send the vessels back "
            "across the strait for his half-brother Fingolfin's greater host stranded on the freezing "
            "ice of Araman, he has torched the entire fleet at Losgar! Crimson light paints the "
            "underside of Thangorodrim's ash-clouds like fresh blood. Below in the dark, Fëanor's "
            "blazing vanguard stands fierce, proud, and fatally severed from two-thirds of the Noldorin "
            "strength — an astonishing gift of hubris handed straight to Angband's war-room."
        ),
        "options": [
            {
                "text": "Commit the northern Orc-legions immediately through the passes of Ered Wethrin to crush Fëanor's isolated vanguard under the stars.",
                "reactions": [
                    {
                        "text": "Moving with ruthless speed before Fëanor's camp can entrench beside Lake Mithrim, you hurl forty thousand black-armored Orcs down through the mountain-gates under starlight — launching the thunderous storm of Dagor-nuin-Giliath while the smoke of Losgar still stains the sky.",
                        "next": "enc_073",
                        "des": ("Order_Chaos", 0.50, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("pFeanor_Craft", -0.06),
                        ],
                    },
                    {
                        "text": "Your swift operational strike through Ered Wethrin wins even brooding Morgoth's grim approval, yet watching carved white swan-timber blaze sky-high out of sheer fraternal spite fills you with cold strategic certainty that these Valinorean Exiles will fight Angband with terrible, suicidal fire.",
                        "next": "enc_073",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Even as your main iron-clad Orc-legions pour swiftly westward down the snowy passes toward Lake Mithrim, you post hardened cold-weather watchers along the far northern ice-straits of Helcaraxë — refusing to assume that Fingolfin's betrayed host will meekly turn back or lie down to freeze.",
                        "next": "enc_075",
                        "des": ("Guile_Candor", 0.45, "pFingolfin_Terror", -0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pFingolfin_Terror", -0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Send stealthy scouts north toward the Grinding Ice of Helcaraxë to track whether Fingolfin's betrayed host dares cross on foot.",
                "reactions": [
                    {
                        "text": "While Morgoth laughs that the ice-straits have buried Fingolfin forever, your cold-hardened scouts return half-frozen with chilling news: thousands of blue-cloaked Noldor are cutting stairways straight across the grinding bergs, forged into steel by betrayal just as strange new lights rise over the world.",
                        "next": "enc_075",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pFingolfin_Terror", -0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("pGaladriel_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Watching the crimson glare of Losgar stain the clouds across the dark firth while imagining Fingolfin's silent column bleeding across the grinding ice teaches you the truest secret of the Noldor: their deepest, deadliest wound is not Angband's black steel, but each other's pride.",
                        "next": "enc_075",
                        "des": ("Autonomy_Fealty", 0.45, "p2Melian_Thingol_Feanor", 0.40, 0.08, ("Guile_Candor", 0.30, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.12),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Holding back your main northern Orc-columns just long enough to verify Fingolfin's desperate ice-crossing grants Fëanor's vanguard precious hours to dig fortified palisades and bright watch-fires along the icy shores of Lake Mithrim before your forward scouts finally clash beneath Varda's stars.",
                        "next": "enc_073",
                        "des": ("pFeanor_Craft", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pFeanor_Craft", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Stand silent in the red firelight mourning the wanton destruction of the white swan-ships — marveling at such mad waste of Teleri craft.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.05, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Morgoth_Echo", "Less Than or Equal To", 0.55, "Domination_Mercy", "Less Than or Equal To", 0.55),
                "reactions": [
                    {
                        "text": "Swans carved of pearl-white timber and living song, torched to charcoal solely to spite a half-brother! Genuine craftsman's disdain hardens in your chest: Fëanor has sunk as far into reckless chaos as Morgoth himself, leaving only disciplined will worthy to govern Middle-earth.",
                        "next": "enc_075",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Craft", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pFeanor_Craft", -0.08),
                        ],
                    },
                    {
                        "text": "Your quiet Aulëan contempt for Fëanor's reckless arson sharpens your cold tactical edge: a proud prince who burns his own fleet behind him leaves himself no retreat and can only charge blindly forward. You wheel your Orc-standards into Mithrim ready to break his fury.",
                        "next": "enc_073",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Far across the blackened, ash-strewn firth, the sharp scent of scorched white cedar and melted silver fittings mingles unexpectedly with the first pale luminous glow climbing out of the distant West — warning every sharp eye on the crags that Valinor is answering darkness with light.",
                        "next": "enc_075",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_073",
        "title": "Dagor-nuin-Giliath — The Battle Under Stars",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.95,
            "Domination_Mercy", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Beneath Varda's crystal-cold starlight, the shores of Lake Mithrim erupt in ten terrible "
            "days of slaughter such as Middle-earth has never witnessed. Fresh from the unmarred "
            "splendor of Aman, the Noldor charge with eyes burning silver-white; their long Valinorean "
            "blades shear black Angband iron like brittle ice, and your carefully drilled Orc-legions "
            "shatter in screaming disarray across the frozen plain of Ard-galen. From a jagged basalt "
            "ridge above the rout, you watch Morgoth's first great northern host broken to shreds by "
            "a fraction of its own number. Fëanor's crimson banner flies at the razor tip of the "
            "pursuit, outrunning even his own cavalry in blazing wrath straight toward Thangorodrim's "
            "gates. Unless you master this rout right now, the Noldor will carry victory to your "
            "very threshold."
        ),
        "options": [
            {
                "text": "Reform the broken Orc-flanks along the black ash-dykes into a disciplined fighting retreat that draws Fëanor onto Gothmog's Balrogs.",
                "reactions": [
                    {
                        "text": "Stepping visibly into the hail of Elven arrows, your iron voice snaps fleeing captains back into angled shield-walls that yield yard by measured yard. Blind with victory, Fëanor sprints straight into the Balrog ambush — leaving his shattered house ripe for a false parley.",
                        "next": "enc_077",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Your cool sacrifice of three outer Orc-battalions buys precious hours to seal Angband's main gates — yet as you climb back toward the iron ramparts, fresh silver trumpets ring across the western plain, announcing Fingolfin's impossible crossing of the Ice.",
                        "next": "enc_076",
                        "des": ("Order_Chaos", 0.45, "pFingolfin_Terror", -0.40, 0.08, ("Domination_Mercy", 0.25, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pFingolfin_Terror", -0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Watching the terrible silver brilliance of Valinorean steel shear straight through rows of black iron shields teaches you an unforgettable military truth: brute Orc-numbers alone will never crush the High Elves without sharper metallurgy, deeper political division, and far deadlier fire-born monsters beneath Angband.",
                        "next": "enc_076",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("pGlaurung_Autonomy", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Take the field personally in terrifying black iron mail, shattering a Noldorin spear-wedge to prove Angband's lieutenant does not flee.",
                "reactions": [
                    {
                        "text": "Smoke and lightning boil from your gauntlets as you wade into the silver-helmed cavalry, snapping two Valinorean lances in bare hands and driving back Maedhros's outriders in frozen awe. Though you withdraw before encirclement, every Noldorin survivor carries your dread name back to Mithrim.",
                        "next": "enc_076",
                        "des": ("FairForm_Terror", -0.50, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("pFingolfin_Terror", -0.14),
                            ("pGothmog_Terror", -0.10),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Clashing briefly blade-to-gauntlet with Fëanor's tall red-haired eldest son across the starlit snow stamps Maedhros's fierce, proud gaze indelibly into your memory — handing you the exact psychological key you will need to bait him cleanly into false parley once his burning father falls.",
                        "next": "enc_077",
                        "des": ("Autonomy_Fealty", 0.45, "pFeanor_Craft", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pFeanor_Craft", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "A glancing upward stroke from a luminous Aman-forged longsword sears a thin sizzling scar straight across your blackened iron pauldron — stinging your immortal Ainu pride and planting a cold, patient hatred for Noldorin steel that will burn undimmed across three long Ages of Arda.",
                        "next": "enc_076",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.45, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pFeanor_Craft", 0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Pull your elite smith-guards and intelligence officers cleanly back inside Angband, abandoning the shattered Orc-levies to buy time.",
                "reactions": [
                    {
                        "text": "Without sentiment or hesitation you cut the broken forward regiments loose, saving every master armorer, wolf-breeder, and surveyor behind the iron gate. While Fëanor spends his rage slaughtering expendable Orcs, you already draft the diplomatic trap for his eldest son.",
                        "next": "enc_077",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Gothmog snarls scorching insults at your cold-blooded withdrawal behind the bolted portcullis until Morgoth himself nods curtly from the deep smoke-archway: expendable Orc-hosts breed swiftly enough in Angband's crowded pits, whereas the sole mind capable of engineering the northern empire cannot be replaced.",
                        "next": "enc_076",
                        "des": ("pMelkor_Order", 0.45, "p2Gothmog_Melkor_Sauron", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pMelkor_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Preserving your silver-sealed spy cadres intact amid the screaming Orcish rout pays swift, lethal dividends: before Varda's stars pale toward dawn, your surviving shadow-scouts lay exact strength-counts upon your slate table detailing both Fëanor's bruised camp and Fingolfin's fresh banners nearing the western wall.",
                        "next": "enc_076",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pFingolfin_Terror", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave phantom fog-illusions across the marshes of Mithrim to split Fëanor's cavalry from his slower spear-columns.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.55, "Guile_Candor", "Greater Than or Equal To", -0.05),
                "perf": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.35, "Morgoth_Echo", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Pale spectral mists coil upward from the frozen lake at your murmured chord, mimicking distant signal-fires and severing Fëanor's fiery vanguard from Maedhros's supporting horsemen. The sorcery costs little blood and breaks the Elven formation cleanly down its seam.",
                        "next": "enc_077",
                        "des": ("Craft_Sorcery", -0.45, "Guile_Candor", 0.50, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pMelian_Fair", -0.08),
                        ],
                    },
                    {
                        "text": "Even with their keen Aman-bright eyes sharpened by the light of Valinor, proud Noldorin cavalry captains reel bewildered inside your layered spectral phantoms — offering Middle-earth its earliest chill taste of the terrifying wraith-craft that will one day make Tol-in-Gaurhoth infamous across all Beleriand.",
                        "next": "enc_076",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.45, 0.08, ("Craft_Sorcery", -0.20, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pFinrod_Craft", -0.08),
                        ],
                    },
                    {
                        "text": "Your clinging phantom mist slows the main Noldorin pursuit just long enough for Gothmog's Balrogs to encircle and strike down reckless Fëanor beneath Thangorodrim's cliffs, while leaving your own bright hands cleanly unstained by open melee — poised to snare Maedhros with smooth words next.",
                        "next": "enc_077",
                        "des": ("FairForm_Terror", 0.40, "Guile_Candor", 0.45, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.06),
                            ("Craft_Sorcery", -0.08),
                            ("pMelkor_Order", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_074",
        "title": "Fëanor's Fall Beneath Gothmog's Balrogs",
        "acceptability": make_gate_and(
            "Morgoth_Echo", "Greater Than or Equal To", -0.95,
            "Order_Chaos", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Drunk on triumph and blazing with his terrible Oath, Fëanor outruns his own cavalry onto "
            "the black ash-wastes of Dor Daedeloth with scarcely a handful of sworn guards as the "
            "smoking spires of Thangorodrim loom right ahead. Out from Angband's recessed lava-gates "
            "pour Gothmog and his Balrogs in a roaring ring of shadow and white flame. Standing upon "
            "the high iron parapet, you watch the greatest craftsman ever born among the Children of "
            "Ilúvatar fight alone against demons of primeval fire — his Valinorean blade carving pale "
            "sparks from shadow until Gothmog's black-flamed axe smites him bleeding to the cinders. "
            "Even as his fierce sons crash in to bear their broken father away, Fëanor curses "
            "Thangorodrim thrice with his dying breath and burns to grey ash from the sheer furnace "
            "of his departing spirit. No body remains to bury — only seven sons chained to ruin."
        ),
        "options": [
            {
                "text": "Hold the garrison's iron discipline on the wall while studying Fëanor's fiery passing — respecting a peerless maker even in death.",
                "reactions": [
                    {
                        "text": "Watching a mortal-housed spirit burn its own flesh to wind-blown ash moves an unexpected chord inside Mairon's austere heart. Fëanor died unbowed by Balrog or Vala — and his seven sons now stand leaderless, proud, and desperately vulnerable to a subtle snare.",
                        "next": "enc_077",
                        "des": ("Craft_Sorcery", 0.50, "pFeanor_Craft", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pFeanor_Craft", 0.14),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "As the silver ash of Fëanor drifts southward on the freezing wind, you note with icy clarity that his house's reckless fire just died with him — while far across the western mist, Fingolfin's colder, far more dangerous banners prepare to march.",
                        "next": "enc_076",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.45, 0.08, ("Domination_Mercy", 0.0, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pFingolfin_Terror", -0.10),
                            ("pFeanor_Craft", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Once Fëanor's grieving sons retreat behind their bristling shield-wall, you step quietly onto the cooling cinder-field and gather three frozen droplets of shattered Valinorean blade-steel — treasuring the rare metallurgical signature of the sole mortal-framed mind in Arda whose craft ever truly rivaled yours.",
                        "next": "enc_077",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.12),
                            ("pFeanor_Craft", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Release fresh wolf-riders to harass the sons' grieving retreat, preventing them from uniting cleanly with Fingolfin's approaching host.",
                "reactions": [
                    {
                        "text": "Your lean shadow-wolves snap relentlessly at the heels of the retreating princes, herding Maedhros and his brothers south of Lake Mithrim in bitter exhaustion — ensuring the House of Fëanor stands isolated and desperate when your smooth parley-heralds arrive.",
                        "next": "enc_077",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Your merciless wolf-pursuit bleeds the grieving sons of Fëanor across the frost without risking a single precious Balrog, winning harsh praise from Morgoth's throne — yet it hardens the grim steel resolve of Fingolfin's newly landed host already marching inexorably toward Angband's iron gate.",
                        "next": "enc_076",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pFingolfin_Terror", -0.12),
                            ("pMelkor_Fealty", -0.08),
                        ],
                    },
                    {
                        "text": "Your blood-flecked wolf-captains trot back through the ash carrying Maedhros's torn silver star-clasp alongside clear intelligence of bitter quarrels erupting among Fëanor's seven surviving sons — priceless psychological leverage that you fold immediately into the velvet wording of your coming diplomatic ambush.",
                        "next": "enc_077",
                        "des": ("Order_Chaos", 0.45, "pMelkor_Order", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Undermine Gothmog's boastful triumph before Morgoth by showing how Fëanor's dying curse already binds the remaining Elves to endless war.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.00, "pGothmog_Order", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "While Gothmog still wipes Elven fire from his blackened axe, you demonstrate coolly before the throne that slaying one mad prince merely forged seven sworn martyrs — persuading Morgoth to shift supreme direction of the coming parley from Gothmog's brawlers to your subtle hands.",
                        "next": "enc_077",
                        "des": ("Guile_Candor", 0.50, "pGothmog_Order", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pGothmog_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.14),
                            ("pMelkor_Order", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog's blazing white mane flares with choking, helpless fury as Morgoth cuts short the Balrog's bloody boasts with a scorched palm and turns straight to you, asking how to break proud Maedhros alive instead of hacking him down — cementing your ascendancy over Angband's war-council.",
                        "next": "enc_077",
                        "des": ("Autonomy_Fealty", 0.45, "p2Melkor_Gothmog_Sauron", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("p2Melkor_Gothmog_Sauron", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Your sharp, unsentimental political warning is vindicated within mere days when tall blue-and-silver banners unfurl like cold lightning across Ard-galen's northern horizon: Gothmog's axe slew the wild, reckless spark of Fëanor, only to leave Angband facing High King Fingolfin's far deadlier iron discipline.",
                        "next": "enc_076",
                        "des": ("Order_Chaos", 0.45, "pFingolfin_Terror", -0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pFingolfin_Terror", -0.10),
                            ("pMelkor_Order", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pGothmog_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Cast a cold necromantic net over the cooling cinders of Fëanor's body to test whether a burning fëa can be snared before fleeing to Mandos.",
                "reactions": [
                    {
                        "text": "Your dark binding-web snaps shut over the glowing ash — and rebounds in a blinding whiplash of defiant white fire! Fëanor's fierce spirit tears straight past your sorcery toward Mandos, yet the singed backlash teaches you critical limits of soul-tethering.",
                        "next": "enc_076",
                        "des": ("Craft_Sorcery", -0.50, "Ring_Anchor", 0.45, 0.12, ("Morgoth_Echo", 0.25, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pFeanor_Craft", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Though Fëanor's fierce departing fire tears clean through your dark net toward Mandos, stinging residual sparks of his terrible Oath cling stubbornly to your black iron gauntlet like magnetized filings — proving that spoken oaths bind proud wills tighter than any chain hammered on an anvil.",
                        "next": "enc_077",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Shaking the smoking silver cinder-dust cleanly from your scorched gauntlets, you distill a vital operational law from the failed snare: slain Elves slip swiftly beyond Angband's reach to Mandos, whereas one captured living prince like Maedhros can hold an entire proud dynasty in iron check.",
                        "next": "enc_077",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_075",
        "title": "The First Dawn of Sun and Moon Over Middle-earth",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.95,
            "FairForm_Terror", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "First climbs Isil, the silver flower of Telperion, steering a cool arc across the dark "
            "heavens and throwing razor-edged geometry across Beleriand's forests; then, with a "
            "shattering golden blast from the far western rim, Anar — the last blazing fruit of "
            "Laurelin — bursts into the sky for the first sunrise in Time's history! Blinding golden "
            "noon strikes the black spires of Thangorodrim like Aulë's own hammer. Below in Angband's "
            "courtyards, Orcs shriek and claw their burning eyes; wolves scramble whining into "
            "subterranean tunnels; even Morgoth recoils down into his deepest sunless vaults, choking "
            "the chimneys with thick black reek to hide from the sky. Stepping out alone onto the "
            "high basalt terrace, you lift your unshielded face straight into the searing golden "
            "blaze — testing whether anything of Mairon still endures the Sun."
        ),
        "options": [
            {
                "text": "Stand motionless in the blinding golden noon, calibrating optical shields and daylight-hardened tactics for Angband's stunned armies.",
                "reactions": [
                    {
                        "text": "While demons and Orcs cower underground, your keen smith's eyes measure the Sun's exact arc, heat-flux, and shadow-angles against Thangorodrim's masonry. Within hours you draft dark-glass visors and smoke-screen timetables — turning Morgoth's panic into your cool operational mastery.",
                        "next": "enc_076",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "The blinding golden clarity of Anar's first noon strips away every mist-shroud and shadow-pocket across the plain of Ard-galen — revealing with razor precision both Fingolfin's fresh blue banners marching out of the northwest and Maedhros's fractured, brooding camp simmering south of Lake Mithrim.",
                        "next": "enc_077",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.08, ("FairForm_Terror", 0.10, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pFingolfin_Terror", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Holding your pale immortal gaze steady against Laurelin's last blazing golden fruit burns away three Ages of subterranean stupor from your mantle, reminding every wide-eyed Orc-captain and shrinking flame-spirit along the rampart that Mairon walks through open sunlight as fearlessly as through volcanic ash.",
                        "next": "enc_076",
                        "des": ("FairForm_Terror", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Retreat swiftly into the smoking vents and unleash choking volcanic smog across Ard-galen to smother Anar's hateful glare.",
                "reactions": [
                    {
                        "text": "Pulling every sulfur-damper wide open, you vomit a rolling black shelf of volcanic reek across fifty leagues of sunlit grass, shielding Morgoth's trembling servants beneath artificial dusk. Yet through the roaring smoke, bright silver trumpets announce Fingolfin's approach unhindered.",
                        "next": "enc_076",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.45, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("pMelkor_Fealty", -0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Order_Chaos", -0.06),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Beneath the dense artificial twilight of your rolling volcanic smog, swift dark-cloaked couriers slip wholly unseen across Ard-galen carrying Morgoth's honeyed offer of parley straight toward Maedhros's sunlit tents — using Angband's old shadow to strike while the High Elves still marvel at the Sun.",
                        "next": "enc_077",
                        "des": ("Guile_Candor", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Ducking back inside smoking basalt vents to hide from Aulë's radiant golden vessel leaves a sharp, sour metallic taste upon your tongue — confirming with chilling clarity how hopelessly Morgoth's diminished empire has tethered its survival to permanent flight from every honest light in Arda.",
                        "next": "enc_076",
                        "des": ("Domination_Mercy", 0.40, "Order_Chaos", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.10),
                            ("pAule_Craft", -0.08),
                            ("pMelkor_Fealty", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Let the warm gold of Aulë's vessel wash over your bare hands in quiet awe — remembering the unmarred Spring of Arda for one unguarded minute.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.05, "Morgoth_Echo", "Less Than or Equal To", 0.45),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.45, "Craft_Sorcery", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Aulë hammered that blazing barque; Varda set its path; you recognize your old master's clean signature in every ray striking your cheekbones. For one aching minute the iron pride inside your breast thaws — before Fingolfin's war-horns summon you back to the steel reality of Angband.",
                        "next": "enc_076",
                        "des": ("Domination_Mercy", -0.50, "pAule_Mercy", -0.45, 0.12, ("Morgoth_Echo", -0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("Morgoth_Echo", -0.14),
                            ("FairForm_Terror", 0.14),
                            ("pAule_Craft", 0.10),
                            ("p2Aule_Manwe_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Basking in that piercing golden light revives your bright, persuasive aspect — reminding you that fair speech and radiant guise conquer realms far cleaner than screaming Orcs ever could. You descend to draft a dazzlingly reasonable parley for Maedhros.",
                        "next": "enc_077",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", -0.08),
                            ("Order_Chaos", 0.08),
                            ("pMelian_Fair", 0.08),
                        ],
                    },
                    {
                        "text": "Even as Anar's fierce golden warmth touches your upturned palms, your far-ranging Maia perception feels something far stranger stirring beyond the eastern mountains beneath that very first sunrise: mortal Men waking in Hildórien, brief-lived and malleable — future clay far softer than stubborn High Elves.",
                        "next": "enc_077",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.45, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_076",
        "title": "Fingolfin Crosses the Helcaraxë — Banners at the Iron Gate",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.95,
            "Autonomy_Fealty", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Before the dust of the first golden sunrise settles across Ard-galen, banners of deep "
            "blue and silver unfurl across the grey ash-plain — impossibly, terribly alive! Betrayed "
            "by Fëanor's arson at Losgar, Fingolfin has marched his entire Noldorin host on foot "
            "across the grinding ice-chasms of the Helcaraxë through freezing night, emerging "
            "tempered by loss into the coldest, cleanest warriors Arda has ever seen. Now their "
            "tall silver trumpets ring clear beneath the smoking walls of Thangorodrim; Fingolfin's "
            "vanguard beats bright swords against the very Iron Gates of Angband, challenging "
            "Morgoth to come forth. Down inside the deepest pit, Morgoth sulks in frightened rage "
            "and refuses to open a single bolt. Looking down through the basalt arrow-slits upon "
            "this steel-willed High King, you see a far graver enemy than reckless Fëanor ever was."
        ),
        "options": [
            {
                "text": "Enforce Morgoth's cold silence at the gate while charting every banner, siege-habit, and supply-train in Fingolfin's column.",
                "reactions": [
                    {
                        "text": "You forbid even a single Orc-arrow from answering the challenge, starving Fingolfin of the decisive battle he craves while your sharp eyes catalog every captain — Turgon, Finrod, and proud Galadriel alike. When his trumpets finally turn south toward Mithrim, you already know where to strike his estranged kinsmen.",
                        "next": "enc_077",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pFingolfin_Terror", -0.08),
                            ("pGaladriel_Guile", 0.10),
                            ("pMelkor_Order", 0.12),
                        ],
                    },
                    {
                        "text": "Watching Fingolfin's silver-helmed ranks hold faultless silence beneath Thangorodrim's towering shadow fills you with chill strategic respect: against steel tempered across the Helcaraxë, crude frontal arrogance will shatter, and only patient political division between the estranged Noldorin houses can ever break their coming siege.",
                        "next": "enc_077",
                        "des": ("Autonomy_Fealty", 0.45, "pFingolfin_Terror", -0.45, 0.08, ("Order_Chaos", 0.30, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pFingolfin_Terror", -0.12),
                            ("pFinrod_Craft", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Even behind forty-foot bolted iron doors, Morgoth's frightened silence leaks like cold fog down every vaulted gallery of the fortress — leaving Angband's hardened captains looking steadily toward your cool, unblinking poise rather than the brooding giant shrinking beneath the scorching weight of his Iron Crown.",
                        "next": "enc_077",
                        "des": ("pMelkor_Fealty", 0.45, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pMelkor_Fealty", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Step onto the high gate-parapet in fair, terrible majesty to answer Fingolfin's trumpets eye to eye before turning him away.",
                "reactions": [
                    {
                        "text": "Cloaked in burning copper-black armor above the spiked lintel, you lift one pale hand until the mocking Orc-jeers fall dead silent, meeting Fingolfin's stern gaze across two hundred paces of ash. Neither speaks a word — yet the High King withdraws knowing a razor mind guards Angband's throne.",
                        "next": "enc_077",
                        "des": ("FairForm_Terror", 0.45, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.14),
                            ("pFingolfin_Terror", -0.14),
                            ("Guile_Candor", -0.08),
                            ("Order_Chaos", 0.08),
                            ("pGaladriel_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Across the glittering blue-and-silver spears below, a tall golden-haired Elf-maid of Finarfin's house — Galadriel — lifts her piercing starlit gaze straight to your solitary silhouette upon the rampart, measuring your proud stance with an uncanny, suspicious scrutiny that will echo centuries ahead into Lindon.",
                        "next": "enc_077",
                        "des": ("pGaladriel_Guile", 0.45, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGaladriel_Guile", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Down inside the sunless basalt chamber, Morgoth fumes in volcanic jealousy that you dared reveal your face above the gate without his explicit leave — yet even he cannot deny your stark, unyielding composure saved Angband from appearing utterly leaderless before the challenging High King.",
                        "next": "enc_077",
                        "des": ("Domination_Mercy", 0.45, "pMelkor_Fealty", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Fealty", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", -0.06),
                            ("p2Melkor_Gothmog_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Exploit Fingolfin's arrival immediately by rushing smooth peace-envoys to Maedhros before the two Noldorin halves can reconcile.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.00, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.25, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "While Fingolfin's horns still echo off the iron doors, your swift riders slip south under white truce-pennants straight to Fëanor's estranged sons — offering a Silmaril in exchange for peace before Fingolfin can claim the High Kingship. Politics cuts cleaner than swords.",
                        "next": "enc_077",
                        "des": ("Guile_Candor", 0.55, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pFeanor_Craft", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Your calculated timing strikes straight into the rawest nerve of the Noldorin schism: haunted equally by Losgar's burning timber and Fingolfin's silent, righteous accusation across the lake, Maedhros grips your smooth offer of parley like a desperate blade — riding directly toward your volcanic basin.",
                        "next": "enc_077",
                        "des": ("Domination_Mercy", 0.45, "Guile_Candor", 0.45, 0.08, ("pFeanor_Craft", 0.15, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Morgoth's scorched, ash-crusted mouth stretches into a rare cruel smile as he grasps your double political stroke: let stern Fingolfin beat his Valinorean sword uselessly against bolted iron doors while Mairon's smooth silver tongue drags Fëanor's eldest heir alive into Angband's waiting chains.",
                        "next": "enc_077",
                        "des": ("Morgoth_Echo", 0.45, "pMelkor_Order", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Fealty", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_077",
        "title": "The Trap of Parley — Capturing Maedhros",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.95,
            "Guile_Candor", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "In a bowl of grey volcanic scree beneath the smoking shoulder of Thangorodrim, the "
            "fateful parley convenes under sullen overcast light. Distrusting Morgoth's whispered "
            "offer to yield one Silmaril for peace, Maedhros — tall, red-haired eldest of Fëanor's "
            "seven sons — has ridden to the meeting-ground with twice the escort agreed; yet your "
            "watchers counted every horse and spear miles out across the plain. Behind the jagged "
            "basalt crags encircling the hollow wait steel-armored Orc-ranks and three veiled "
            "Balrogs ready to snap the snare shut at your signal. Maedhros halts his white stallion "
            "at the basin's center, his hand resting calmly on his bright hilt, eyes searching the "
            "rim for deceit. How you spring this trap closes the war of the Silmarils' return and "
            "sets the iron tempo of the Long Siege to come."
        ),
        "options": [
            {
                "text": "Spring the encirclement with surgical precision — slaying his guards cleanly while taking Maedhros alive and unbroken for strategic leverage.",
                "reactions": [
                    {
                        "text": "Your silver whistle drops like a guillotine. Steel-clad flanks seal every gully in three heartbeats; Maedhros's Noldorin escort falls fighting fiercely while iron nets pin the tall prince alive without a fatal wound. Morgoth hangs him from Thangorodrim's precipice as the Long Siege begins in grim earnest.",
                        "next": "enc_078",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_06_long_siege"],
                        "deactivate_spools": ["spool_05_silmarils"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.14),
                            ("pFeanor_Craft", -0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Binding the proud son of Fëanor in your own forged steel band without letting Gothmog's Balrogs char him dead proves your cold mastery over Angband's methods — turning a treacherous parley into four centuries of calculated geopolitical pressure.",
                        "next": "enc_078",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.45, 0.08, ("Domination_Mercy", 0.25, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_06_long_siege"],
                        "deactivate_spools": ["spool_05_silmarils"],
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pGothmog_Order", 0.10),
                        ],
                    },
                    {
                        "text": "As your tempered iron chains lock cleanly around Maedhros's right wrist, his blazing grey eyes ignore the shrieking Orcs completely and fix solely upon your still, calculating silhouette above the scree — sealing a quiet duel of wills that will shape Beleriand's four-hundred-year Long Siege.",
                        "next": "enc_078",
                        "des": ("pFeanor_Craft", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_06_long_siege"],
                        "deactivate_spools": ["spool_05_silmarils"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pFeanor_Craft", 0.10),
                            ("FairForm_Terror", 0.06),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash the veiled Balrogs into the basin in blinding terror so the slaughter breaks every Noldorin rumor of mercy forever.",
                "reactions": [
                    {
                        "text": "Fire-whips split the grey volcanic bowl like falling lightning, incinerating Maedhros's escort in screaming ash before iron tongs drag the scorched heir back to Angband. Suspended in blazing agony upon Thangorodrim's cliff-face, his torment opens the Long Siege beneath a banner of pure dread.",
                        "next": "enc_078",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.50, 0.12),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_06_long_siege"],
                        "deactivate_spools": ["spool_05_silmarils"],
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("pGothmog_Terror", -0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("pFingolfin_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "The ferocious Balrog ambush delights brooding Morgoth and blood-splattered Gothmog alike, yet even as dark smoke clears over the slaughtered Noldorin escort you note coldly how such stark, unmasked terror will drive Fëanor's remaining sons back toward High King Fingolfin's unforgiving steel discipline.",
                        "next": "enc_078",
                        "des": ("FairForm_Terror", -0.45, "p2Melkor_Gothmog_Sauron", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "activate_spools": ["spool_06_long_siege"],
                        "deactivate_spools": ["spool_05_silmarils"],
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "Shackling proud Maedhros high upon Thangorodrim's sheer precipice with a band of sorcerous steel that turns every mortal blade sends a cold shudder of horror across Hithlum's campfires — launching the four-century Long Siege of Angband in drifting smoke, chained defiance, and merciless patience.",
                        "next": "enc_078",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_06_long_siege"],
                        "deactivate_spools": ["spool_05_silmarils"],
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Step personally into the basin under a fair silver herald's guise to converse with Maedhros before closing the hidden ring.",
                "reactions": [
                    {
                        "text": "Wearing a serene, luminous countenance untouched by Angband's soot, you speak softly of Fëanor's unmatched craft until Maedhros lowers his guard half an inch — and your concealed steel snaps shut around his wrists. Even captured, he marvels at the smooth venom beneath your bright mask.",
                        "next": "enc_078",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.50, 0.12),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_06_long_siege"],
                        "deactivate_spools": ["spool_05_silmarils"],
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.14),
                            ("pFeanor_Craft", 0.10),
                            ("pMelian_Fair", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Five unhurried minutes of courteous, razor-edged duel-by-words lays bare every simmering rift between Maedhros, his rash younger brothers, and Fingolfin's stern camp across the lake — priceless strategic intelligence far sharper than mere iron chains as you escort your captive inside Angband for the Long Siege.",
                        "next": "enc_078",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_06_long_siege"],
                        "deactivate_spools": ["spool_05_silmarils"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Seeing an Ainu of luminous, courtly poise orchestrate such immaculate treachery chills tall Maedhros deeper than any Balrog's blazing whip — sending the earliest quiet warning rippling southward through Beleriand's Elven lords that Morgoth's fair-spoken lieutenant is the true razor mind to fear.",
                        "next": "enc_078",
                        "des": ("Autonomy_Fealty", 0.45, "FairForm_Terror", 0.40, 0.04, ("Guile_Candor", 0.35, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_06_long_siege"],
                        "deactivate_spools": ["spool_05_silmarils"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.12),
                            ("pGaladriel_Guile", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Forge Maedhros's steel wrist-band personally with an unbreakable shackle-lock — yet leave his pride intact and spare his surviving outriders to carry the tale.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.05, "Domination_Mercy", "Less Than or Equal To", 0.45),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Your flawless steel manacle locks around Maedhros's wrist with quiet Aulëan finality while two spared riders gallop south bearing Morgoth's ransom terms. You despise senseless butchery when clean leverage suffices — entering the Long Siege as cold architect rather than butcher.",
                        "next": "enc_078",
                        "des": ("Craft_Sorcery", 0.50, "Domination_Mercy", -0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_06_long_siege"],
                        "deactivate_spools": ["spool_05_silmarils"],
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Domination_Mercy", -0.10),
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Allowing two pale, shaken Noldorin outriders to gallop south back to Mithrim spreads crisp, disciplined dread around every Elven campfire while preserving one subtle thread of measured restraint inside your own iron craft as Angband and Beleriand lock together into the Long Siege.",
                        "next": "enc_078",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_06_long_siege"],
                        "deactivate_spools": ["spool_05_silmarils"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Guile_Candor", 0.10),
                            ("pFingolfin_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Morgoth snarls volcanic venom at allowing even two stunned Noldorin messengers to escape the basin alive, yet your unbreakable tempered steel band holds Maedhros fast upon Thangorodrim's sheer black cliff — turning the opening chapter of the Long Siege into a cold game on your board.",
                        "next": "enc_078",
                        "des": ("Autonomy_Fealty", 0.50, "pMelkor_Fealty", 0.40, 0.04, ("Order_Chaos", 0.35, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_06_long_siege"],
                        "deactivate_spools": ["spool_05_silmarils"],
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pMelkor_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_05_encounters(start_index: int = 62) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_05_silmarils",
        specs=SPOOL_05_SPECS,
        start_creation_index=start_index,
        act_num=5,
    )
