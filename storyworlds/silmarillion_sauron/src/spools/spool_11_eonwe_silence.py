#!/usr/bin/env python3
"""Spool 11 · Act XI · Before Eönwë & The Five Silent Centuries (enc_155 .. enc_169).
3-lane braided diamond DAG (15 scenes, 100% reachable from enc_155; moral hinge at enc_160)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_11_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_155",
        "title": "Beleriand Drowning — Walking Alone to the White Pavilions",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "Thangorodrim lies broken beneath the shattered wings of Ancalagon, and the western sea roars "
            "eastward across Hithlum and Doriath in blinding sheets of salt foam. Far behind you in the "
            "smoking pits of Angband, Morgoth has been dragged forth in the chain Angainor, his iron crown "
            "beaten into a collar around his neck. You walk alone along the last dry ridge of Dorthonion "
            "while rivers reverse their beds and drowned pines tumble past flooded stone towers. Casting "
            "off the scorched wolf-pelt and black iron harness of Gorthaur, you weave once more the tall, "
            "copper-bright raiment of Aulë's house — grave, luminous, and wholly unarmed. Below in the "
            "salt-mist stand the white pavilions of the Host of Aman beside Sirion's ruined estuary, "
            "where Eönwë holds judgment beneath silver banners."
        ),
        "options": [
            {
                "text": "Walk openly down the flooded causeway into the silver banners to surrender yourself before Eönwë.",
                "reactions": [
                    {
                        "text": "You descend the rain-slicked slate with empty hands raised at your sides, letting the salt wind stir your bright hair. Vanyar outriders lower their white spears in stunned silence as Morgoth's chief lieutenant approaches unarmed, escorting you directly into the hushed square before Eönwë's pavilion.",
                        "next": "enc_156",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.40, 0.14),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.12),
                            ("pEonwe_Echo", -0.12),
                            ("pEonwe_Mercy", -0.10),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Every stride toward the white tents burns like walking across cooling iron, yet your posture never wavers. The watching heralds see neither groveling beast nor snarling thrall, only a fallen architect of Aulë choosing order over senseless annihilation amid Beleriand's roaring collapse.",
                        "next": "enc_156",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", -0.35, 0.08, ("Domination_Mercy", -0.10, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", -0.10),
                            ("pEonwe_Echo", -0.08),
                            ("p2Eonwe_Aule_Sauron", 0.12),
                            ("Autonomy_Fealty", -0.08),
                        ],
                    },
                    {
                        "text": "Before you reach the inner cordon, a column of returning Noldor cuts across the muddy shingle, their sea-stained cloaks snapping in the gale. Pausing beside a broken milestone to yield them passage, you catch the unmistakable tension between Aman's serene vanguard and the scarred Exiles.",
                        "next": "enc_157",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("pGaladriel_Guile", 0.08),
                            ("pCelebrimbor_Fair", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Circle the western bluffs first to gauge the strength of the Vanyar spears and the mood of the returning Noldor.",
                "reactions": [
                    {
                        "text": "From a shelf of wet heather above the roaring inlet, you count every silver standard and white swan-prow anchored off Balar. The Vanyar shine with clean, unearthly discipline, yet beneath their radiant haste to sail homeward you read an utter lack of appetite for governing Middle-earth.",
                        "next": "enc_157",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pEonwe_Echo", 0.08),
                            ("pCelebrimbor_Fair", 0.08),
                        ],
                    },
                    {
                        "text": "Watching tired Noldor smiths argue bitterly beside the supply wains sharpens your surveyor's instinct. Many refuse to kneel before Valinor's pardon, clinging fiercely to broken Middle-earth — a proud hunger for mastery that mirrors your own craft far more closely than Manwë's patience ever could.",
                        "next": "enc_157",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("pFeanor_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "As dusk thickens across the bluff, two gaunt figures in tarnished scarlet cloaks slip through the rain-veiled gorse toward the jewel-pavilion below. Recognizing the desperate stride of Fëanor's last surviving sons, you glide down the scree in silence to witness what their Oath still demands.",
                        "next": "enc_158",
                        "des": ("Morgoth_Echo", 0.40, "pFeanor_Craft", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("pFeanor_Craft", 0.10),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Follow the sudden scarlet glare flaring from the eastern edge of the camp where two sons of Fëanor approach.",
                "reactions": [
                    {
                        "text": "Cold steel rings out through the mist beside the eastern watch-fires before a single trumpet can sound. You arrive at the rim of the wet pinewood in time to see Maedhros and Maglor break the sentry cordon, their eyes hollow with an Oath older than the Sun.",
                        "next": "enc_158",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.35, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pFeanor_Craft", 0.12),
                            ("Guile_Candor", 0.08),
                            ("pEonwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "You keep your fair aura veiled beneath grey rain-mist, fascinated by how Fëanor's genius curdled into self-consuming ruin. Watching two royal Noldor slaughter Aman's guards for two stones pried from Morgoth's crown confirms your suspicion that unbound passion destroys every kingdom it touches.",
                        "next": "enc_158",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pFeanor_Craft", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "A sharp horn from the central square turns the Vanyar guard inward, cutting off the eastern path before you can cross the ditch. Rather than fight Aman's vanguard in the mud, you step cleanly into the torchlight and ask to be brought before Eönwë.",
                        "next": "enc_156",
                        "des": ("FairForm_Terror", 0.40, "pEonwe_Echo", -0.35, 0.02),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pEonwe_Echo", -0.08),
                            ("Guile_Candor", 0.06),
                            ("pAule_Mercy", -0.06),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Pause at a drowned shrine of Aulë's stonework, stripping every thread of Angband's sorcery from your fëa before crossing.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.25, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.20, "Morgoth_Echo", "Less Than or Equal To", 0.35),
                "reactions": [
                    {
                        "text": "Laying bare palms against the half-submerged granite pillar, you exhale centuries of werewolf-sorcery and black ash into the rising tide. For the first time since Almaren's lamps fell, your spirit rings with clean Aulëan proportion as you rise and walk unarmed into Eönwë's square.",
                        "next": "enc_156",
                        "des": ("Craft_Sorcery", 0.45, "pAule_Mercy", -0.45, 0.14, ("Morgoth_Echo", -0.15, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Morgoth_Echo", -0.14),
                            ("Domination_Mercy", -0.12),
                            ("FairForm_Terror", 0.12),
                            ("pEonwe_Echo", -0.14),
                            ("pAule_Mercy", -0.12),
                        ],
                    },
                    {
                        "text": "The cleansing hurts more fiercely than Huan's teeth, peeling old pride from your mind like blistered slag. Standing clear-eyed beside the drowned stone, you remember Aulë's patient hands and turn straight toward the white banners, ready at last to hear what Aman demands.",
                        "next": "enc_156",
                        "des": ("pEonwe_Mercy", -0.40, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pAule_Mercy", -0.12),
                            ("pEonwe_Mercy", -0.12),
                            ("p2Eonwe_Aule_Sauron", 0.14),
                            ("p2Manwe_Eonwe_Sauron", -0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.10),
                        ],
                    },
                    {
                        "text": "Though your outer form clears to spotless silver, a stubborn core of independence refuses to dissolve beneath the tide. Rising from the ruined shrine with quiet dignity, you skirt the western embarkation terraces first to see whether Valinor truly intends to heal Middle-earth.",
                        "next": "enc_157",
                        "des": ("Autonomy_Fealty", 0.45, "FairForm_Terror", 0.35, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_156",
        "title": "Abjuring Evil in Fair Form Before the Host of Aman",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "pEonwe_Echo", "Less Than or Equal To", 0.95),
        "prose": (
            "Inside the broad gravel square before the white pavilion, ranks of golden-haired Vanyar hold "
            "silver-bladed spears that smell faintly of Taniquetil's clear snow. Eönwë, Herald of Manwë "
            "and mightiest in arms in Arda, stands bareheaded in mail of woven light, his blue-grey gaze "
            "reading your fair guise as a master smith tests bright steel for hidden fractures. You kneel "
            "upon the wet shingle — the first time in an entire Age you have bent your knee to any power "
            "not named Melkor — and speak the formal abjuration of all evil deeds. Beyond the flapping "
            "pennants, salt wind carries the creak of white swan-ships riding at anchor in the drowned "
            "Bay of Balar, and every word you utter weighs upon the scales of Eönwë's memory."
        ),
        "options": [
            {
                "text": "Speak an unembellished confession of your works in Utumno, Tol-in-Gaurhoth, and Angband, hiding neither craft nor guilt.",
                "reactions": [
                    {
                        "text": "You name Tol Sirion, Finrod's dungeon, and the dark foundries without a single florid excuse. A sharp hush settles across the Vanyar ranks; Eönwë's stern brow softens by a shade as he hears neither Morgothian sneer nor honeyed evasion in your steady voice.",
                        "next": "enc_160",
                        "des": ("Guile_Candor", -0.45, "Domination_Mercy", -0.40, 0.14, ("pEonwe_Echo", -0.20, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", -0.14),
                            ("Domination_Mercy", -0.12),
                            ("pEonwe_Echo", -0.14),
                            ("pEonwe_Mercy", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("p2Manwe_Eonwe_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Your stark honesty cuts cleanly through the camp's suspicion, though naming your own cruelties aloud leaves a metallic chill behind your ribs. Eönwë raises you to your feet with grave courtesy and bids you wait until dawn while he weighs the law of Taniquetil.",
                        "next": "enc_159",
                        "des": ("Order_Chaos", 0.40, "pAule_Mercy", -0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", -0.10),
                            ("Order_Chaos", 0.10),
                            ("pEonwe_Echo", -0.10),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Even as you confess your deeds in cool, precise syllables, Eönwë catches the cold pride still coiled beneath your candor — the sorrow of a master whose ledger went crooked rather than a penitent weeping for the slain. His eyes narrow before he summons his council.",
                        "next": "enc_159",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", -0.08),
                            ("pEonwe_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Frame your service under Morgoth as desperate containment — claiming you alone checked Gothmog's blind slaughter.",
                "reactions": [
                    {
                        "text": "Your argument is silky, coherent, and half-true: without your ledgers and discipline, Angband's ruin would have devoured even more of Beleriand. Several younger heralds lean forward swayed by your fair eloquence, yet Eönwë listens with his hand resting quietly on his sword-hilt.",
                        "next": "enc_159",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pEonwe_Echo", 0.08),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Eönwë interrupts softly, his silver spear grounded in the wet gravel: 'An orderly dungeon is still a dungeon, Mairon.' The quiet rebuke stings worse than any spear-point, confirming your bitter certainty that Aman's serene judges will never understand the price of ruling broken matter in the dark.",
                        "next": "enc_159",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pEonwe_Mercy", 0.12),
                            ("p2Manwe_Eonwe_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Seeing your skillful defense draw only solemn sorrow from Eönwë, you soften your tone and ask to walk beside the quiet pier while he considers your plea — half hoping your fair poise will still win a clean reprieve.",
                        "next": "enc_160",
                        "des": ("FairForm_Terror", 0.45, "pEonwe_Echo", -0.30, 0.02),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pEonwe_Echo", -0.06),
                            ("pAule_Mercy", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Appeal to the shared memory of Aulë's forge and the First Theme, asking Eönwë to walk with you by the ships.",
                "reactions": [
                    {
                        "text": "At the name of Aulë's bright halls before the Lamps fell, a quiet grief crosses Eönwë's luminous face. He dismisses the surrounding spears with a single gesture and walks beside you down the wet timber jetty toward the waiting swan-ships, speaking as one Maia to another.",
                        "next": "enc_160",
                        "des": ("p2Eonwe_Aule_Sauron", 0.45, "FairForm_Terror", 0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("p2Eonwe_Aule_Sauron", 0.14),
                            ("pEonwe_Echo", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "You speak of the copper chords Aulë taught you in the Timeless Halls, and for a startling instant your own voice trembles with unfeigned longing. Eönwë listens closely, noting how cleanly the First Theme still vibrates beneath centuries of Angband soot.",
                        "next": "enc_160",
                        "des": ("Craft_Sorcery", 0.45, "Domination_Mercy", -0.40, 0.08, ("Order_Chaos", 0.25, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("pAule_Craft", 0.10),
                            ("pEonwe_Mercy", -0.10),
                            ("pEonwe_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Though your invocation of Aulë moves the Herald deeply, Eönwë refuses to blur fellowship with authority. He escorts you back into the stark morning silence of his command tent so the formal mandate of Manwë may be spoken without sentiment.",
                        "next": "enc_159",
                        "des": ("pEonwe_Echo", 0.40, "Morgoth_Echo", 0.35, 0.02),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pEonwe_Echo", -0.06),
                            ("p2Aule_Manwe_Sauron", -0.08),
                            ("Autonomy_Fealty", -0.06),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave subtle flattery into your penitence, measuring how deeply Aman truly trusts its own bloodless victory.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.10, "FairForm_Terror", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.20, "Order_Chaos", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Behind downcast eyes and faultless Quenya cadence, you read every tell across the Vanyar captains: they are weary of mud, horror-struck by Beleriand's sinking, and desperate to sail back to Valinor's peace. You realize no Valarin garrison will ever remain east of the sea.",
                        "next": "enc_159",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pEonwe_Echo", 0.06),
                            ("p2Aule_Manwe_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your luminous poise charms the outer ring of Vanyar heralds so completely that Eönwë grants you unguarded freedom along the misty shoreline until dusk — a fatal, generous courtesy born of Aman's lifelong inability to imagine cool deceit inside an abjured spirit.",
                        "next": "enc_160",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("pEonwe_Echo", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "A sharp-eyed Noldo captain standing beside the white tent's braided ropes catches the cold calculation flickering behind your humble smile and whispers swiftly to Eönwë's lieutenant. The Herald's luminous gaze hardens immediately across the wet gravel, shutting the door on easy clemency.",
                        "next": "enc_159",
                        "des": ("pGaladriel_Guile", 0.45, "Morgoth_Echo", 0.35, 0.02),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pGaladriel_Guile", 0.12),
                            ("pEonwe_Echo", 0.12),
                            ("pEonwe_Mercy", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_157",
        "title": "Measuring the Vanyar and Noldor Returning West",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "Along the terraced shingle overlooking the roaring grey surf of the new coastline, the "
            "victorious hosts prepare to embark. The Vanyar march onto the swan-ships with serene "
            "indifference to the drowned earth beneath their boots, eager only to regain the undying "
            "peace beneath Taniquetil. Beside them, scarred Noldor and Sindar linger beside the cedar "
            "gangplanks in fierce debate: many weep for ruined Gondolin and Doriath as they accept "
            "Manwë's pardon, yet a proud remnant — Gil-galad, grey Círdan, luminous Galadriel, and "
            "Fëanor's silver-handed grandson Celebrimbor — gaze stubbornly eastward toward the blue "
            "shadow of the Ered Luin. Standing unrecognized in a surveyor's grey cloak at the rim of the "
            "torchlit shingle, you tally who departs and whose ambition remains behind."
        ),
        "options": [
            {
                "text": "Walk closer to the lantern-lit quay where Eönwë supervises the boarding, letting Aman's mercy test your resolve.",
                "reactions": [
                    {
                        "text": "Watching tired Sindarin captives weep with relief as Vanyar healers wrap them in bright cloaks strikes an unguarded chord inside you. For one stark hour, Angband's iron grandeur looks hollow beside this quiet grace, drawing your footsteps straight toward Eönwë beside the waiting swan-ships.",
                        "next": "enc_160",
                        "des": ("Domination_Mercy", -0.45, "pAule_Mercy", -0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("pEonwe_Echo", -0.12),
                            ("pEonwe_Mercy", -0.10),
                            ("FairForm_Terror", 0.12),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "You step into the warm glow of the pearl-oil pier-lanterns with fair bearing and calm voice, greeting Eönwë's heralds without flinching. Word of your quiet presence reaches the Herald at once, and he summons you to speak alone beside the white swan-prows.",
                        "next": "enc_160",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.40, 0.08, ("p2Eonwe_Aule_Sauron", 0.25, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pEonwe_Echo", -0.10),
                            ("p2Eonwe_Aule_Sauron", 0.12),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Yet as an armored Vanya captain turns his bright gaze across the crowd, cold dread of Manwë's chains freezes your breath at the edge of the jetty. Turning quietly into the sea-fog, you slip inland toward the dark pass of the Blue Mountains instead.",
                        "next": "enc_161",
                        "des": ("Autonomy_Fealty", 0.45, "Morgoth_Echo", 0.35, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pEonwe_Echo", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Track the proud Noldor who refuse Manwë's pardon — noting Celebrimbor's craft-hunger and Galadriel's sovereign gaze.",
                "reactions": [
                    {
                        "text": "Standing downwind of the smiths' campfires, you hear Celebrimbor swear softly that he will match his grandfather's craft without his grandfather's blood-oath. A slow, luminous thrill runs through your fingers: here stands a Noldo of genius hungry for Aulëan lore, waiting east of the mountains.",
                        "next": "enc_161",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("pCelebrimbor_Fair", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Galadriel stands apart upon a wet basalt boulder, her golden hair catching starlight as she declines Aman's grace in order to rule a realm of her own. When her piercing eyes sweep past your shadow, you recognize the sole Elven mind in Middle-earth sharp enough to trouble your masks.",
                        "next": "enc_161",
                        "des": ("pGaladriel_Guile", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGaladriel_Guile", 0.12),
                            ("p2Cel_Galadriel_Sauron", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Seeing even the proudest Noldor grieve silently as their kin depart reminds you how lonely immortal exile can become. Before committing to flight beyond the Ered Luin, you detour down to the pier for one last glance at Eönwë's waiting swan-ships.",
                        "next": "enc_160",
                        "des": ("FairForm_Terror", 0.40, "Domination_Mercy", -0.35, 0.02),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Mercy", -0.08),
                            ("pEonwe_Echo", -0.08),
                            ("pCelebrimbor_Fair", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Study the logistics of the Valar's withdrawal — counting how completely Aman intends to abandon ruined Middle-earth.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.20, "Craft_Sorcery", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Every last forge-bellow, seed-chest, and banner-pole is loaded onto the western decks; not a single Valarin surveyor remains to rebuild a harbor or drain a poisoned marsh. Cold indignation hardens inside your chest: the Powers break a continent and sail home to feast while you are expected to kneel.",
                        "next": "enc_161",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Domination_Mercy", 0.08),
                            ("pManwe_Echo", 0.10),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "You record the exact tonnage of supplies, the shrinking count of Elven spears left ashore, and the vast unguarded emptiness east of the Blue Mountains. Slipping away at dusk, you carry an architect's blueprint of a continent left entirely without a master.",
                        "next": "enc_161",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pElendil_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Struck by the tragic waste of a shattered shore left without builder or warden, you walk directly down the wet timber pier to Eönwë's gangplank determined to challenge him on Aman's desertion — or discover whether any lawful stewardship remains open to a penitent Maia.",
                        "next": "enc_160",
                        "des": ("pEonwe_Echo", -0.40, "Order_Chaos", 0.40, 0.04, ("Domination_Mercy", -0.15, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pEonwe_Echo", -0.10),
                            ("pAule_Mercy", -0.08),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_158",
        "title": "The Two Remaining Silmarils Burn Maedhros and Maglor",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "Midnight falls in cold ash and salt-rain over the eastern perimeter when bright steel cries "
            "out beside Eönwë's guarded jewel-pavilion. Maedhros the one-handed and Maglor the minstrel "
            "— last gaunt heirs of Fëanor — cut through the stunned sentries in mad fidelity to their "
            "ancient Oath and snatch the two Silmarils pried from Morgoth's iron crown. Eönwë stays his "
            "archers and lets the bloodstained brothers flee into the dark, yet you glide behind them "
            "across the roaring sea-cliffs and witness their victory turn to searing torment. Varda's "
            "hallowed light blisters their mortal-stained hands to white bone: Maedhros hurls himself "
            "with his blazing jewel into a fiery chasm of the riven earth, while Maglor staggers weeping "
            "toward the crashing surf."
        ),
        "options": [
            {
                "text": "Return to Eönwë's camp with grave clarity, having seen that hallowed light rejects every bloodstained hand.",
                "reactions": [
                    {
                        "text": "Watching Fëanor's fiercest son scream beneath the pure radiance of his own father's jewel shakes even your immortal nerve. No craft, however sublime, survives a soul poisoned by oath and slaughter. You return through the salt-rain to Eönwë's pavilion chastened and strangely quiet.",
                        "next": "enc_159",
                        "des": ("Domination_Mercy", -0.45, "Morgoth_Echo", -0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("pEonwe_Echo", -0.12),
                            ("pAule_Mercy", -0.10),
                            ("pFeanor_Craft", -0.08),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "You report quietly to Eönwë's startled outriders where the smoking chasm closed over Maedhros, claiming no merit yet showing clean, unmistakable restraint. The Herald weighs your unexpected forbearance in thoughtful silence before summoning you inside at sunrise to pronounce Taniquetil's formal verdict.",
                        "next": "enc_159",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", -0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", -0.10),
                            ("pEonwe_Mercy", -0.10),
                            ("p2Eonwe_Aule_Sauron", 0.12),
                            ("p2Manwe_Eonwe_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Yet the terrible mercy Eönwë showed by letting the two killers walk free irritates your geometric sense of law. If Aman refuses to enforce order even inside its own camp, you doubt Manwë's court holds any wisdom worth obeying — and turn eastward toward the mountains.",
                        "next": "enc_161",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pEonwe_Mercy", 0.08),
                            ("pManwe_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Creep down to the steaming chasm's lip to measure the resonance of the Silmaril sinking into Arda's mantle.",
                "reactions": [
                    {
                        "text": "Kneeling amid blistered sulfur above the cleft where Maedhros fell, you feel Varda's captured starfire sink down through black basalt into the deep volcanic arteries of Middle-earth. A chilling inspiration flashes across your mind: jewels tethered to living fire never lose their potency — they wait for a smith.",
                        "next": "enc_161",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.45, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pFeanor_Craft", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "You trace the exact tectonic chord ringing eastward from the closing fissure, realizing the Silmaril's light now mingles forever with Melkor's ancient fire beneath the earth's crust. Carrying that secret equation, you vanish into the twilight slopes of the Ered Luin.",
                        "next": "enc_161",
                        "des": ("Morgoth_Echo", 0.45, "Order_Chaos", 0.35, 0.08, ("Ring_Anchor", 0.20, -0.30)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "The heat of the sinking jewel sears your knuckles before you pull back, warning you that even Morgoth's lieutenant cannot safely handle Varda's hallowing unpurged. Sober and wary, you walk back across the flooded heath to hear Eönwë's sentence.",
                        "next": "enc_159",
                        "des": ("pAule_Craft", 0.40, "FairForm_Terror", 0.35, 0.02),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.08),
                            ("pAule_Craft", 0.08),
                            ("Ring_Anchor", 0.06),
                            ("pEonwe_Echo", -0.06),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Shadow Maglor's staggering footprints toward the black surf, studying how unbearable grief unravels a mighty Noldo's will.",
                "reactions": [
                    {
                        "text": "You watch from a pillar of sea-carved basalt as Maglor hurls his burning Silmaril into the foaming abyss and collapses upon the wet sand, singing a broken lament that will never end. Pride, oath, and regret shatter even the Noldor when pressed at the right angle — a lesson you file away cleanly.",
                        "next": "enc_161",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pFeanor_Craft", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Hearing the sweet, ruined voice of Fëanor's son mingle with the drowning tide stirs an unexpected pity beneath your iron composure. If immortal grief can hollow out a prince of Tirion like dry reed, what might unrepented exile do to Mairon?",
                        "next": "enc_159",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.35, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.10),
                            ("pEonwe_Mercy", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "When the white wave swallows the second Silmaril forever, you turn away from the empty western horizon with cool finality. The great heirlooms of the First Age are gone; whatever luminous artifacts govern the coming Age will be forged by your hand alone.",
                        "next": "enc_161",
                        "des": ("Autonomy_Fealty", 0.50, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pCelebrimbor_Craft", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Reach briefly toward the fallen glare of Fëanor's craft, testing whether an Aulëan smith can bear hallowed light without burning.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.00, "Morgoth_Echo", "Less Than or Equal To", 0.25),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.05, "Ring_Anchor", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "For half a heartbeat before the fissure swallows Maedhros, the Silmaril's white beam washes across your outstretched palm — and does not blister your flesh, only warms it like Aulë's clean hearth. Astonished by how much unmarred light still survives inside you, you stride back toward Eönwë's pavilion.",
                        "next": "enc_159",
                        "des": ("Craft_Sorcery", 0.45, "Morgoth_Echo", -0.45, 0.14, ("Domination_Mercy", -0.15, -0.35)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Morgoth_Echo", -0.14),
                            ("Craft_Sorcery", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("pAule_Craft", 0.12),
                            ("pAule_Mercy", -0.12),
                            ("pEonwe_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "The blazing refraction burns a crisp geometric blueprint into your sight before vanishing into magma: how Fëanor trapped living spirit-light inside crystal without draining his own fëa. Your skin reddens sharply, yet you flee east beyond the Ered Luin clutching the secret of ring-craft.",
                        "next": "enc_161",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pFeanor_Craft", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "A sharp hiss of scorched air forces your hand back as the Silmaril's hallowing recoils from the residual soot of Angband on your spirit. Humbled and stung alike, you retreat through the cold dawn rain toward Eönwë's judgment tent.",
                        "next": "enc_159",
                        "des": ("pEonwe_Echo", 0.40, "Domination_Mercy", 0.35, 0.02),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pAule_Mercy", 0.06),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_159",
        "title": "Eönwë's Verdict — Only Manwë May Pardon a Maia",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "At sunrise the rain thins to silver mist above the white pavilion, and Eönwë pronounces the "
            "verdict that cleaves your eternity in two. His voice carries neither cruelty nor gloating "
            "— only the crystalline, unyielding law of Taniquetil. 'It is not permitted to me,' the "
            "Herald declares, 'to pardon one of mine own order. You must return with us across the "
            "Sundering Seas to Valinor, and there receive the sentence of Manwë in the Ring of Doom.' "
            "In the stillness that follows, you picture ages of quiet humiliation in Mandos's grey halls, "
            "stripped of title and craft while lesser spirits look down in cool pity. Far out beyond the "
            "bay, golden thunder rolls across the western waves where the Valar begin raising a new "
            "island reward for the faithful Edain."
        ),
        "options": [
            {
                "text": "Bow with inscrutable courtesy and ask for one quiet dusk to gather your resolve — already planning your flight east.",
                "reactions": [
                    {
                        "text": "Eönwë grants your request without chains or guards, trusting the honor of a fellow Maia. Before moonrise you slip past the last wet pines and vanish beyond the Blue Mountains, trading Valinor's humiliating penance for five silent centuries in the unmapped East.",
                        "next": "enc_162",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("pEonwe_Echo", 0.12),
                            ("pEonwe_Mercy", 0.10),
                            ("p2Manwe_Eonwe_Sauron", 0.12),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Your flawless bow deceives even the sharp-eyed Vanyar sentries, leaving Eönwë certain you will board at high tide. Yet as you turn southward along the flooded headland to evade pursuit, the blinding western glare reveals a star-shaped island rising for mortal Men.",
                        "next": "enc_163",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.35, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pPharazon_Guile", 0.08),
                            ("pManwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Slipping out past the quiet Vanyar watch-fires through the cold coastal rain feels less like sly victory than the clean, final snapping of an ancient silver cord. Once across the eastern ridge, you vow never again to kneel before Vala or Dark Lord alike.",
                        "next": "enc_162",
                        "des": ("Morgoth_Echo", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pAule_Mercy", 0.10),
                            ("pEonwe_Echo", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Question Eönwë sharply on who will tend the broken coasts and waking Men of Middle-earth once Aman sails away.",
                "reactions": [
                    {
                        "text": "Eönwë points solemnly westward toward the rising golden mist: 'The faithful Edain receive Elenna across the sea; the rest belong to Ilúvatar's long patience.' His answer confirms your sharpest scorn — Aman rewards its pets on an isle while abandoning half a world to mud and famine.",
                        "next": "enc_163",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", -0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", -0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pPharazon_Dom", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("pManwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Your candid concern for the ruined lands briefly unsettles the Herald, reminding him of the luminous architect Aulë once prized above all apprentices. Yet when he repeats Manwë's summons unchanged, you turn away down the coastal cliffs to watch the Star-Isle rise.",
                        "next": "enc_163",
                        "des": ("p2Eonwe_Aule_Sauron", 0.45, "Craft_Sorcery", 0.40, 0.06, ("Order_Chaos", 0.30, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("p2Eonwe_Aule_Sauron", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Seeing that Taniquetil regards Middle-earth's eastern tribes as an afterthought cools the last flicker of repentance in your breast. Leaving the camp before noon, you vanish into the wild lands beyond Rhûn to build the order Manwë refuses to provide.",
                        "next": "enc_162",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Autonomy", 0.10),
                            ("pEonwe_Mercy", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Refuse the humiliation of public judgment outright, declaring that a master of Aulë was never built to kneel in Mandos.",
                "reactions": [
                    {
                        "text": "Heat flashes beneath your copper cloak as you reject the Ring of Doom to Eönwë's face. Though the Vanyar spears snap upright in a silver ring, Eönwë holds them back in sorrowful restraint — letting you stride unbroken into the eastern mist to brood through five silent centuries.",
                        "next": "enc_162",
                        "des": ("Autonomy_Fealty", 0.50, "FairForm_Terror", -0.40, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Guile_Candor", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pEonwe_Echo", 0.12),
                            ("pEonwe_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "The old terrifying grandeur of Gorthaur flares for one stark second across the gravel square before you rein it in, reminding Aman's heralds that Morgoth's fall did not extinguish every great spirit east of the Sea. By nightfall you are leagues into the wild East.",
                        "next": "enc_162",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pAule_Mercy", 0.12),
                            ("p2Manwe_Eonwe_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Striding south along the storm-lashed coast after your stark refusal, you witness the distant star-lit upheaval of Númenor breaking the waves — realizing at once that your defiant freedom has just earned an immortal rival upon the western ocean.",
                        "next": "enc_163",
                        "des": ("Order_Chaos", 0.40, "pManwe_Echo", 0.40, 0.02),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pManwe_Echo", 0.10),
                            ("Guile_Candor", -0.08),
                            ("pElendil_Terror", -0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Probe Eönwë's mandate quietly — testing whether Aulë still argues for your rehabilitation upon Taniquetil.",
                "vis": make_gate_and("p2Eonwe_Aule_Sauron", "Greater Than or Equal To", -0.10, "FairForm_Terror", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.35, "pAule_Mercy", "Less Than or Equal To", 0.30),
                "reactions": [
                    {
                        "text": "Eönwë's grave eyes soften just enough to confirm the truth: Aulë still grieves for his foremost apprentice, yet even the Smith will not bend Manwë's tribunal to spare your pride. Haunted by that severe love, you slip southward along the cliffs where Númenor's white star rises.",
                        "next": "enc_163",
                        "des": ("pAule_Mercy", -0.45, "p2Eonwe_Aule_Sauron", 0.45, 0.12, ("Domination_Mercy", -0.15, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("p2Eonwe_Aule_Sauron", 0.12),
                            ("pAule_Mercy", -0.10),
                            ("p2Aule_Manwe_Sauron", -0.10),
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Reading between Eönwë's measured syllables, you gauge the exact balance of Taniquetil: Manwë's mercy is slow, Aulë's discipline is stern, and neither will pursue a quiet Maia who disappears eastward without challenging Aman. You withdraw silently into the five-century wilderness.",
                        "next": "enc_162",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("p2Aule_Manwe_Sauron", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pEonwe_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Hearing that Aulë refuses to offer easy absolution without years of humble toil beside the outer bellows wounds your oldest vanity. Leaving the pavilion in cool silence, you watch the western sea lift Elenna and swear to surpass both Vala and Edain in craft.",
                        "next": "enc_163",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pAule_Craft", 0.08),
                            ("Ring_Anchor", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_160",
        "title": "Beside the Waiting Swan-Ships — The Moral Hinge of Arda",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "Twilight settles in violet and hammered gold across the drowned bay where Teleri swan-ships "
            "rise gently on the evening swell, their ivory prows gleaming and their pearl-oil lanterns "
            "scenting the damp air with memories of Alqualondë. Eönwë waits alone at the foot of the "
            "broad cedar gangplank, his silver banner furled, offering neither fetters nor armed escort "
            "— only an open passage West and the severe honesty of Manwë's Ring of Doom. Behind you "
            "stretch the torn, smoking coasts of Middle-earth, emptied of Valar and begging for a steady "
            "hand; ahead lies the blinding stillness of Valinor, where every fair mask and proud ambition "
            "must burn away. In this single quiet breath hangs the entire fate of the Second and Third Ages."
        ),
        "options": [
            {
                "text": "Turn from the lantern-lit gangplank and flee into the East in cold dread of Manwë's chains and humiliation.",
                "reactions": [
                    {
                        "text": "At the last step, horror of Mandos's grey servitude seizes your throat like frost. You spin cleanly out of the lantern-glow before Eönwë can call your name, plunging southeast across the broken rivers until the smoking volcanic ring of Mordor answers your dark heartbeat.",
                        "next": "enc_164",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.45, 0.14),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pEonwe_Echo", 0.14),
                            ("pAule_Mercy", 0.12),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "You cannot bear to stand stripped of sovereignty beneath the eyes of lesser Maiar who never survived Utumno. Slipping into the sea-fog with swift, calculating strides, you skirt the southern capes just as golden lightning announces the lifting of Númenor for the Edain.",
                        "next": "enc_163",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pEonwe_Mercy", 0.10),
                            ("p2Manwe_Eonwe_Sauron", 0.12),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Eönwë neither pursues nor shouts — his silent sorrow follows you farther into the dusk than any arrow could fly. Running until the smell of pearl-oil fades into volcanic sulfur, you set your compass toward the ringed black ash-plateau beyond the Anduin.",
                        "next": "enc_164",
                        "des": ("Domination_Mercy", 0.45, "pEonwe_Echo", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pEonwe_Echo", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Remain in fair form upon Middle-earth's shore, vowing to heal the ruined continent by your own disciplined order.",
                "reactions": [
                    {
                        "text": "You tell Eönwë calmly that penance locked away in Aman mends not one collapsed harbor or starving tribe east of the Sea. Stepping back from the pier in radiant resolve, you turn southeast toward Mordor's volcanic hearth to forge the disciplined citadel Middle-earth lacks.",
                        "next": "enc_164",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.12, ("Autonomy_Fealty", 0.25, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Your promise to bring clean law, straight roads, and lasting craft to the abandoned continent sounds almost noble in the violet dusk — even to your own ears. Watching the white fleet sail away toward the new Star-Isle of the Edain, you swear to outbuild them all.",
                        "next": "enc_163",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Eönwë warns softly that good intentions crowned by pride grow straight back into tyranny, yet you smile with courtly stillness and turn inland. Already your surveyor's mind maps the ringed ash-plain beyond the Anduin where raw fire awaits an architect.",
                        "next": "enc_164",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pEonwe_Mercy", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Unclasp your pride completely, step onto the white swan-ship beside Eönwë, and submit genuinely to Manwë's judgment in Valinor.",
                "vis": make_gate_and("pEonwe_Echo", "Less Than or Equal To", -0.22, "Domination_Mercy", "Less Than or Equal To", -0.25),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.10, "pAule_Mercy", "Less Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "You exhale ten thousand years of iron calculation and set your boot cleanly upon the cedar plank. Eönwë clasps your forearm with quiet awe as the white sails fill with west-bound wind; behind you, Middle-earth recedes unshadowed while Mairon sails home to face the Ring of Doom.",
                        "next": "page_end_penitent_of_valinor",
                        "des": ("Domination_Mercy", -0.50, "pAule_Mercy", -0.45, 0.16, ("pEonwe_Echo", -0.25, -0.35)),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_11_eonwe_silence"],
                        "effects": [
                            ("Domination_Mercy", -0.14),
                            ("pAule_Mercy", -0.14),
                            ("pEonwe_Echo", -0.14),
                            ("pEonwe_Mercy", -0.14),
                            ("Morgoth_Echo", -0.14),
                            ("Autonomy_Fealty", -0.14),
                        ],
                    },
                    {
                        "text": "One foot rests upon the rocking cedar deck when the blinding silver light of Tol Eressëa flashes across the western horizon — and sudden panic at losing your sovereign self wrenches you backward onto the wet stones. Shaken by how close you came, you flee southeast toward Mordor's ash.",
                        "next": "enc_164",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.35, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pEonwe_Echo", 0.10),
                            ("pAule_Mercy", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Halfway up the gangplank, a Teleri mariner recoils instinctively from the faint scent of Angband smoke clinging to your hem. Pride flares white-hot inside your chest; refusing to cross an ocean as a reviled specimen, you vault back to the shore and vanish into the darkening East.",
                        "next": "enc_164",
                        "des": ("Guile_Candor", 0.45, "Morgoth_Echo", 0.45, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pEonwe_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Ask Eönwë privately whether Ilúvatar's Music holds an unvoiced reconciliation beyond judgment and exile.",
                "secret": True,
                "vis": make_metric_gate("Order_Chaos", 0.25, "Domination_Mercy", -0.20, 0.62, "p2Eonwe_Aule_Sauron", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.05, "pAule_Mercy", "Less Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "Your hushed question strikes the exact silver interval neither Manwë's throne nor Melkor's unison ever named. The surf freezes into glass around the swan-prow; Eönwë lowers his eyes in sudden wonder and steps aside as a veiled threshold of golden mist opens beyond the pier.",
                        "next": "page_secret_09",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", -0.45, 0.16, ("p2Eonwe_Aule_Sauron", 0.30, -0.35)),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_19_secrets"],
                        "deactivate_spools": ["spool_11_eonwe_silence"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("p2Eonwe_Aule_Sauron", 0.14),
                            ("pEonwe_Echo", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "Standing shoulder to shoulder in the quiet dusk, you and the Herald of Manwë hear the faint, unmistakable resonance of Aulë's unmarred chord trembling across the drowning sea — drawing you both beyond the ordinary timeline into a hidden crucible of reconciliation.",
                        "next": "page_secret_09",
                        "des": ("FairForm_Terror", 0.45, "pAule_Mercy", -0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_19_secrets"],
                        "deactivate_spools": ["spool_11_eonwe_silence"],
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pAule_Mercy", -0.12),
                            ("p2Manwe_Eonwe_Sauron", -0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "A harsh gust off the bay snaps the furled banner overhead and shatters the fragile harmony before Eönwë can answer. The threshold closes like dark water; left alone upon the wet stone as the swan-ships slip their cables, you turn reluctantly southeast toward Mordor's smoking basin.",
                        "next": "enc_164",
                        "des": ("Autonomy_Fealty", 0.45, "Morgoth_Echo", 0.40, -0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pEonwe_Echo", 0.06),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_161",
        "title": "Slipping Beyond the Blue Mountains at Dusk",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "As the last white sails of the Host of Aman dwindle into golden mist across the Western Sea, "
            "you ascend the fractured granite spine of the Ered Luin — the Blue Mountains — where the "
            "roaring Gulf of Lhûn now cleaves the ancient range in two. Behind you, Beleriand sinks "
            "forever beneath cold emerald surf; before you unrolls the immense, unmapped interior of "
            "Eriador, empty save for scattered woodsmen, bewildered Orc-stragglers, and the broken trade "
            "road leading east from ruined Nogrod and Belegost. Moving at dusk without retinue or iron "
            "standard, clad in an ash-grey traveler's cloak over luminous limbs, you choose whether to "
            "bury yourself deep in the silent East or follow a deep volcanic pulse toward the southern rim."
        ),
        "options": [
            {
                "text": "Strike deep into the unmapped eastern wilderness beyond the Misty Mountains, vanishing for five quiet centuries.",
                "reactions": [
                    {
                        "text": "You cross the empty downs and cold highland passes without leaving a scorched footprint or whispered rumor behind. By the time Gil-galad raises his first watchtower in Lindon, Sauron has dissolved completely from western memory — safe in the vast, unhurried silence beyond the Sea of Rhûn.",
                        "next": "enc_162",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pGaladriel_Guile", -0.06),
                            ("Ring_Anchor", -0.08),
                        ],
                    },
                    {
                        "text": "Letting five centuries of Angband's bitter smoke and fury drain away beneath wide, cold eastern stars restores the vast patient scale of an immortal Aulëan mind. While mortal Men measure power in brief seasons, you prepare to outwait the Eldar's triumph in unbroken quiet.",
                        "next": "enc_162",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", -0.35, 0.06, ("Morgoth_Echo", 0.0, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Craft_Sorcery", 0.08),
                            ("pKhamul_Autonomy", 0.08),
                        ],
                    },
                    {
                        "text": "Yet halfway across the wind-scoured plains south of the Great River, an unmistakable tremor of trapped volcanic fire pulls your Aulëan senses southward. Diverting from the northern caravan trails, you climb toward the smoking rim of a black, wall-ringed plateau.",
                        "next": "enc_164",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Turn southeast along the barren river-valleys, following a faint volcanic pulse toward a ringed basin beyond Anduin.",
                "reactions": [
                    {
                        "text": "Following the deep geothermal seam through empty river-gorges where no Elf patrols, you reach a stark natural fortress fenced on three sides by black jagged mountains. A lone smoking cone dominates the ash-plain — Orodruin, humming with raw primordial heat waiting for a master smith.",
                        "next": "enc_164",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "The dense residue of Melkor's ancient fire pooled beneath that southern plateau calls cleanly to the darker iron inside your spirit. Unlike Angband's frozen pit, this citadel sits far from the Western Sea — shielded by mountain fences and flanked by endless eastern populations.",
                        "next": "enc_164",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pMelkor_Order", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Finding the southern approaches still choked with flooded marshes and wandering Edain stragglers, you refuse to betray your presence prematurely. Sweeping wider eastward across the dry steppes, you vanish into deep Rhûn for five centuries of silent preparation.",
                        "next": "enc_162",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.02),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Pause upon the fractured Blue Mountains to salvage dwarven waymarks and mithril-dust, testing what craft survived.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.15, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.25, "Ring_Anchor", "Greater Than or Equal To", -0.40),
                "reactions": [
                    {
                        "text": "Amid the collapsed vaults of Nogrod you recover bronze assay-scales and bright traces of true-silver carried from Khazad-dûm's eastern trade. Dwarven work endures floods that drown Elven courts — a lesson you carry eastward as you sink into five quiet centuries of study.",
                        "next": "enc_162",
                        "des": ("Craft_Sorcery", 0.50, "pAule_Craft", 0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pAule_Craft", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Measuring the exact metallurgical hardness of the salvaged alloys sparks a fierce vision of a furnace far hotter than any Elven charcoal-pit. Following the deep tectonic line straight southeast, you cross the Anduin toward the smoking ash-plateau of Mordor.",
                        "next": "enc_164",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.40, 0.08, ("Craft_Sorcery", 0.25, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Passing refugees from Belegost mistake your tall fair silhouette for a wandering emissary of Aulë and bow in quiet gratitude when you steady a broken retaining wall. Stepping east into silence, you savor how effortlessly craft commands reverence.",
                        "next": "enc_162",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Mercy", -0.08),
                            ("Guile_Candor", 0.08),
                            ("Craft_Sorcery", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_162",
        "title": "Five Hundred Years of Silence in the Wild East",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "Five hundred slow years turn over Middle-earth while the West imagines Sauron scattered into "
            "harmless vapor. Beyond the broad salt-basin of the Sea of Rhûn, inside dry ochre canyons "
            "where the names of the Valar are scarcely whispered, you dwell still as weathered granite "
            "while the frantic noise of Angband drains out of your marrow. Around your high ledge, "
            "mortal tribes scratch flint furrows into thin dust, starve through iron winters, and raid "
            "one another's granaries over bitter wells. No eagle of Manwë circles this sky; no Balrog "
            "howls for pointless slaughter. In the immense, unhurried quiet, your oldest Aulëan instincts "
            "reawaken — colder, cleaner, and terrifyingly patient as you decide how your long silence ends."
        ),
        "options": [
            {
                "text": "Meditate upon stone, heat, and fortress-geometry until the volcanic ring of Mordor calls your hand back to heavy masonry.",
                "reactions": [
                    {
                        "text": "Five centuries of unbroken geometry burn away every chaotic habit learned under Morgoth. Rising at last from your red canyon, you walk straight southwest to the black mountain-wall of Mordor, ready to drive the first survey-pins into the Ephel Dúath and Orodruin's hearth.",
                        "next": "enc_165",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your diagrams require raw tectonic fire to temper black stone stronger than Angband's rusted grates. Descending from the dry hills toward the smoking cone of Orodruin, you measure how cleanly a single fortified plateau can anchor an empire across three millennia.",
                        "next": "enc_165",
                        "des": ("Ring_Anchor", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Yet passing a starving barley village on your road south arrests your stride: even the strongest basalt fortress needs ordered farmers and loyal kings behind its eastern gate. Turning first toward Rhûn's river-tribes, you test your luminous grace upon mortal eyes.",
                        "next": "enc_166",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.35, 0.02),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Autonomy", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Step quietly out of your hermitage into the starving river-settlements of Rhûn, testing how craft wins mortal devotion.",
                "reactions": [
                    {
                        "text": "Unveiling a serene, sun-warmed guise of bronze and linen, you descend from the sandstone cliffs carrying neither sword nor iron whip. Where chieftains expected a desert spirit demanding blood, you offer clean irrigation levels and tempered plow-iron — watching awe bloom swiftly across Rhûn.",
                        "next": "enc_166",
                        "des": ("FairForm_Terror", 0.50, "Order_Chaos", 0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pKhamul_Autonomy", 0.10),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "You quickly discover a truth Melkor never grasped in his clumsy spite: frightened slaves work half-heartedly and pray for ruin, whereas grateful mortals who mistake order for divine grace build palaces twice as fast and defend their benefactor with fanatical pride.",
                        "next": "enc_166",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.35, 0.08, ("FairForm_Terror", 0.25, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pKhamul_Anchor", 0.12),
                            ("p2Khamul_Elendil_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Before you settle among the river-towns, a caravan from the southern salt-flats brings word of ash-storms rising from Orodruin. Sensing the volcanic forge waking to full heat, you stride directly toward the Ephel Dúath to claim the mountain before any rival eyes it.",
                        "next": "enc_165",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.40, 0.02),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Gather the scattered, leaderless Orc-clans hiding in the eastern caves and bend their savagery into disciplined work-gangs.",
                "reactions": [
                    {
                        "text": "Deep beneath the red escarpments, feral Orc-tribes snarl over rusted Angband knives until your cold shadow fills the cave mouth. You break three rebel chieftains without raising a blade, imposing stark rations, shift-tallies, and silence — forging an obedient labor host to raise Mordor's western walls.",
                        "next": "enc_165",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.45, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Order_Chaos", 0.10),
                            ("pGothmog_Order", 0.10),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "You detest their filth and clumsy speech, yet their endurance in volcanic smoke makes them irreplaceable for cutting granite roads. Marching twelve silent columns westward by night, you begin laying the first foundational courses along the Ephel Dúath.",
                        "next": "enc_165",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", -0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Ordering the disciplined Orc-bands to remain buried inside the northern ravines unseen by mortal scouts, you cleanse your own luminous silhouette and walk south into Rhûn's sunlit river-towns — letting grateful Men praise your gentle mercy while your iron reserve waits quietly beneath the hills.",
                        "next": "enc_166",
                        "des": ("Guile_Candor", 0.50, "pKhamul_Anchor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pKhamul_Anchor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Spend a full century conserving your unbound fëa in austere stillness, studying how Morgoth squandered himself into matter.",
                "vis": make_gate_and("Ring_Anchor", "Less Than or Equal To", 0.35, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.20, "Craft_Sorcery", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Motionless through a hundred winters, you dissect Melkor's fatal blunder: he poured his limitless spirit haphazardly into all Arda until he shrank into a frightened, scarred tyrant chained to flesh. If you ever bind power into matter, it will be concentrated into one precise, focused vessel — never spilled.",
                        "next": "enc_165",
                        "des": ("Ring_Anchor", -0.45, "Order_Chaos", 0.45, 0.14, ("Morgoth_Echo", -0.10, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Ring_Anchor", -0.10),
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Morgoth_Echo", -0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "A century of strict restraint leaves your spirit brighter, keener, and cleaner than at any hour since Almaren. Descending gently into Rhûn's river valleys, you find mortals drawn instinctively to your luminous calm without needing a whisper of sorcery.",
                        "next": "enc_166",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.45, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.08),
                            ("pKhamul_Autonomy", 0.08),
                            ("Ring_Anchor", -0.08),
                        ],
                    },
                    {
                        "text": "Understanding how deeply the Morgoth-element saturates Arda's rock gives you chilling leverage without forcing you to imitate Melkor's madness. Rising from the canyon floor, you set out for Mount Doom's hearth to test controlled resonance inside pure basalt.",
                        "next": "enc_165",
                        "des": ("Craft_Sorcery", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Invite a grey-cloaked wanderer — Olórin, called Gandalf by eastern herdsmen — to share your canyon hearth and hear your case for Middle-earth.",
                "reactions": [
                    {
                        "text": "Across a quiet thornwood fire, you lay aside every iron mask and speak with raw candor of the ruins Melkor left behind. Gandalf watches the embers long into the night, then clasps your forearm: 'Walk without chains, Mairon, and my grey staff shall walk beside you.'",
                        "next": "enc_166",
                        "des": ("Domination_Mercy", -0.45, "Guile_Candor", -0.40, 0.12, ("pGandalf_Mercy", -0.15, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pGandalf_Mercy", -0.14),
                            ("pGandalf_Guile", -0.14),
                            ("pGandalf_Order", 0.14),
                            ("p2Gandalf_Aule_Sauron", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Guile_Candor", -0.10),
                        ],
                    },
                    {
                        "text": "You offer Gandalf an unsentimental grey compact: the Valar will never mend these wild steppes, so let your masonry raise granaries while his mercy checks your hand. Gandalf frowns deeply — troubled yet fascinated by a fallen smith arguing for stewardship rather than slaughter.",
                        "next": "enc_166",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pGandalf_Order", 0.14),
                            ("pGandalf_Mercy", -0.06),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Gandalf_Manwe_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Gandalf leans upon his ash-staff and hears you out with patient sorrow, warning that any architect who recruits pity as an ornament ends by chaining it. Yet he leaves a silver-grey ember in your hearth before slipping back into the dawn mist.",
                        "next": "enc_165",
                        "des": ("Guile_Candor", 0.45, "pGandalf_Guile", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGandalf_Guile", 0.08),
                            ("pGandalf_Order", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_163",
        "title": "The Star-Isle of Númenor Rises Out of the Sea for the Edain",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far out across the Western Sea, beyond the sight of any dark shore, the Valar lift a vast "
            "five-pointed star of white limestone and fertile green downs out of the deep abyss — Elenna, "
            "Númenor, the Land of Gift — and guide the faithful Edain across the waves beneath Eärendil's "
            "bright star to Elros's silver crown. Standing upon a wind-scoured chalk headland above the "
            "Bay of Belfalas, you watch their white-winged ships vanish into the western radiance and feel "
            "a chill sharper than sea-spray. Aman has left the eastern tribes of Men to mud, famine, and "
            "short brutal years while crowning one favored kindred with threefold lifespan, tall hulls, "
            "and Eldarin lore — a rival maritime power destined one day to contest every shoreline of "
            "Middle-earth."
        ),
        "options": [
            {
                "text": "Turn inland toward the neglected eastern tribes of Rhûn, vowing to raise a rival order from Men the Valar ignored.",
                "reactions": [
                    {
                        "text": "If the Lords of the West play favorites with mortal blood, you will answer them with the vast, forgotten peoples beyond the Sea of Rhûn. Striding eastward in serene golden raiment, you prepare to bring clean law, bronze, and grain to tribes Aman never bothered to name.",
                        "next": "enc_166",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pKhamul_Autonomy", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Bitter indignation gives your immortal ambition a terrifying, crystal clarity: Númenor will grow rich, insular, and proud upon its isolated star-island, while your patient patronage builds an unbroken eastern continent behind its back. Turning away from the sea-mist, you head straight for Rhûn's river-kings.",
                        "next": "enc_166",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.40, 0.08, ("pKhamul_Anchor", 0.15, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pKhamul_Anchor", 0.12),
                            ("pPharazon_Dom", 0.08),
                            ("pManwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Before vanishing eastward beyond the inland steppes, you pause atop a wind-bent ridge along the northern coast road to count the bright Elven beacons winking from Lindon's hills. Understanding how Gil-galad greets these rising sea-kings will matter just as deeply as mobilizing Rhûn.",
                        "next": "enc_167",
                        "des": ("pGaladriel_Guile", 0.40, "Craft_Sorcery", 0.35, 0.02),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Journey north toward Lindon and Eriador to watch how the remaining Eldar treat this rising sea-kingdom.",
                "reactions": [
                    {
                        "text": "Skirting the green hills above the Brandywine, you observe Elven heralds already trading star-charts and cedar timber with Elros's first mariners. Yet even amid the warmth, you notice the Eldar's subtle sadness: Men grow taller and bolder while the Firstborn feel Time pulling at their sleeves.",
                        "next": "enc_167",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("pElendil_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Your survey of the northern leagues shows Gil-galad guarding the Grey Havens while Celebrimbor's smiths eye the mithril veins of Khazad-dûm. If the Eldar unite seamlessly with Númenor's fleets, no eastern citadel could stand — unless you win the Elven jewel-smiths first.",
                        "next": "enc_167",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Craft", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Finding the western river-crossings sharply patrolled by Círdan's silver-cloaked scouts, you refuse to risk premature discovery and circle wide beyond the Misty Mountains instead — choosing to cultivate quiet strength among the wild river-tribes of Rhûn before approaching the High King's realm.",
                        "next": "enc_166",
                        "des": ("Autonomy_Fealty", 0.45, "pKhamul_Autonomy", 0.35, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pKhamul_Autonomy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Study the mortal flaw hidden inside the Valar's gift — realizing threefold life will only sharpen Men's terror of Death.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.10, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "Morgoth_Echo", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "A slow, chilling smile touches your lips above the roaring surf. Give a mortal three hundred years in sight of undying Tol Eressëa while forbidding him to touch its shore, and his gratitude will inevitably curdle into envy and terror of the grave. Carrying that future weapon, you head north to study the Eldar.",
                        "next": "enc_167",
                        "des": ("Guile_Candor", 0.50, "pPharazon_Guile", 0.40, 0.14, ("Domination_Mercy", 0.15, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pPharazon_Guile", 0.12),
                            ("pPharazon_Dom", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("pAmandil_Guile", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Understanding mortal fear of mortality reveals the exact lever that will one day break both eastern warlords and western sea-kings alike. Turning east toward Rhûn's sun-baked river towns, you prepare to test how eagerly Men bow to an undying benefactor.",
                        "next": "enc_166",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pKhamul_Anchor", 0.12),
                            ("p2Khamul_Elendil_Sauron", 0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Even as you map the tragic flaw coiled inside Númenor's golden charter, you feel a faint, sharp awe at the quiet nobility of Elros's people — warning you that the Faithful among the Edain will never yield cheaply to shadow, fear, or sorcery.",
                        "next": "enc_167",
                        "des": ("pElendil_Terror", -0.40, "FairForm_Terror", 0.40, 0.02),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pAmandil_Guile", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_164",
        "title": "Surveying the Ringed Ash-Plateau of Mordor",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Craft_Sorcery", "Greater Than or Equal To", -0.95),
        "prose": (
            "South and east of the Great River Anduin lies a stark natural citadel no Elf-king has ever "
            "bothered to claim: a rectangular plateau of black volcanic grit walled on three sides by "
            "razor-backed mountain fences, with the solitary cone of Orodruin venting pale sulfur against "
            "the copper sky. Walking its rim alone in your dust-stained cloak, you feel Aulë's deep "
            "tectonic pulse humming beneath the pumice — and something older, hotter, and far darker: "
            "a concentrated vein of Melkor's primordial fire pooled inside the mountain's chimney. Three "
            "sheer walls turn back western armies; the broad eastern plain opens straight onto fertile "
            "Núrnen and the vast manpower of Rhûn. Before your eyes sits the architectural keystone of "
            "an entire continent."
        ),
        "options": [
            {
                "text": "Descend directly into the scorched plateau to stake out the passes of the Ephel Dúath and inspect Orodruin's vent.",
                "reactions": [
                    {
                        "text": "Striding down the obsidian scree, you drive your bronze surveyor's staff into the mouth of Cirith Gorgor and sight clean geometric lines toward Orodruin's smoking crest. Here no Valarin flood can easily reach, and every lava-conduit answers your smith's compass with effortless resonance.",
                        "next": "enc_165",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "The scorching draft pouring out of Mount Doom's throat sings with the unmistakable bass chord of Arda Marred. Standing in the warm sulfur haze, you realize you have found a foundry whose native heat surpasses every furnace ever built in Angband.",
                        "next": "enc_165",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Before breaking a single stone, a sharp caution halts your hand: raising black walls too early might draw Gil-galad's watchmen southward before you understand Eriador. Memorizing every ridge-line, you range northwest toward Lindon to take the measure of the remaining Eldar first.",
                        "next": "enc_167",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.35, 0.02),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pGaladriel_Guile", -0.06),
                            ("pCelebrimbor_Craft", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Leave Mordor unmarked for now and range northwest toward Lindon and Eriador to map the Elven realms first.",
                "reactions": [
                    {
                        "text": "You leave not even a boot-print upon Gorgoroth's ash, slipping north across the green sweeps of Calenardhon and Eriador in pale scholar's cloth. Seeing how thinly the surviving Eldar hold the western shores confirms that persuasion and craft will breach Lindon far cleaner than siege-towers.",
                        "next": "enc_167",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.45, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pCelebrimbor_Fair", 0.10),
                            ("pGaladriel_Guile", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Crossing the silent holly-hills east of the Brandywine, you sense the clear hammer-ring of Noldorin jewel-smiths echoing near Khazad-dûm's West-gate. Mordor's volcanic stone can wait a century; first you must examine the restless heirs of Fëanor up close.",
                        "next": "enc_167",
                        "des": ("Craft_Sorcery", 0.45, "pCelebrimbor_Craft", 0.40, 0.08, ("Order_Chaos", 0.20, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Yet even after three days' march northward, the magnetic pull of Orodruin's deep magma draws your thoughts backward like a weighted plumb-line. Turning back to the dark passes of the Ephel Dúath, you lay down your first silent markers in the volcanic stone.",
                        "next": "enc_165",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.40, 0.02),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Walk the bitter salt-shore of Lake Núrnen first, designing terraced grain-lands capable of feeding legions across an Age.",
                "reactions": [
                    {
                        "text": "Where Morgoth left Anfauglith a sterile dust-bowl that starved his own host whenever supply trains failed, you map volcanic silt terraces and canal locks around Lake Núrnen's broad inland sea. Secure food means permanent dominion — and with logistics solved, you climb north to fortify the Ephel Dúath.",
                        "next": "enc_165",
                        "des": ("Order_Chaos", 0.50, "Domination_Mercy", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pKhamul_Autonomy", 0.08),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Even your austere eye admires how lushly volcanic ash feeds deep grain once brackish runoff is channeled cleanly southward. For a fleeting afternoon you imagine Mordor as an ordered granary rather than a slaughter-house — before turning up toward Orodruin's smoking ridge.",
                        "next": "enc_165",
                        "des": ("Domination_Mercy", -0.40, "Order_Chaos", 0.45, 0.06, ("FairForm_Terror", 0.20, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Seeing the sheer fertility of eastern Mordor convinces you that a vast, well-fed realm here could outlast every fading kingdom in the West — prompting you to head northwest immediately to learn what alliances Gil-galad and Galadriel are weaving.",
                        "next": "enc_167",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("pElendil_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Lay bare palms against Orodruin's obsidian flank to sound the deep Morgoth-element pooled within its chimney.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.25, "Craft_Sorcery", "Greater Than or Equal To", -0.30),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.30, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Beneath six hundred fathoms of basalt, Melkor's ancient dissipated power still coils like liquid gold inside white-hot rock. Your Aulëan calipers tremble in your grip as the staggering realization strikes home: an artifact forged inside this hearth could link straight into the hidden marrow of Arda itself.",
                        "next": "enc_165",
                        "des": ("Ring_Anchor", 0.50, "Morgoth_Echo", 0.45, 0.14, ("Craft_Sorcery", 0.20, -0.35)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "The mountain's black fire answers your touch not with wild chaos, as it answered Melkor, but with a disciplined, singing octave — recognizing a master smith who intends to channel flame rather than waste it. You climb straight into the crater-wall to cut Sammath Naur's threshold.",
                        "next": "enc_165",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pAule_Craft", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "To harness this volcanic fire for rings of preservation or mastery, you will need the finest Elven lore-craft left east of Valinor — Noldorin subtlety married to Aulëan fire. Wiping black soot cleanly from your palms, you set out northwest toward Lindon and Eriador.",
                        "next": "enc_167",
                        "des": ("Guile_Candor", 0.45, "pCelebrimbor_Craft", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_165",
        "title": "First Stones of the Ephel Dúath and Mount Doom's Hearth",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Ring_Anchor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Beneath a bruised copper sky streaked with pale volcanic ash, you drive the first black "
            "survey-pins into the western passes of the Ephel Dúath and hew a narrow basalt stairway "
            "straight into the roaring flank of Orodruin. This citadel will never resemble the sprawling, "
            "chaotic slaughter-pit of Angband; every drainage sluice, deep cistern, and bastion-angle "
            "obeys austere Aulëan geometry measured to the span of a hair. Inside the mountain's fiery "
            "heart — the vaulted chamber you privately name Sammath Naur — molten basalt turns clear "
            "white under your shaping voice, fierce enough to fuse Valinorean alloy without bruising its "
            "inner harmonic grain. Yet black towers and silent watch-spurs alone cannot bring the proud "
            "Noldor beyond the Misty Mountains to heel without a ruinous war; a far subtler instrument "
            "must unlock their gates first."
        ),
        "options": [
            {
                "text": "Seal the inner forge of Sammath Naur beneath silent wards and begin composing a fair persona to open Eregion's gates.",
                "reactions": [
                    {
                        "text": "You draw an obsidian slab seamlessly across Sammath Naur's cleft so no wandering eagle or eagle-eyed Elf can catch its glow. Turning northwest toward the cold mountain tarns of the Hithaeglir, you begin weaving the radiant scholar's face that will disarm the proudest smiths of Middle-earth.",
                        "next": "enc_168",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                        ],
                    },
                    {
                        "text": "Before sealing the hearth, you bind the deepest foundation-stone of Barad-dûr's chosen spur to the exact frequency of Orodruin's fire — ensuring that whatever edifice rises here in ages to come will stand unshaken so long as your will endures. Then you depart to craft Annatar's mask.",
                        "next": "enc_168",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.45, 0.08, ("Craft_Sorcery", 0.25, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Impatient to test your newfound mastery directly against the proud surviving Noldor, you skip lengthy disguise rituals at the tarns and stride straight toward the snow-swept passes of the Misty Mountains, carrying bronze calipers and cool confidence toward Lindon.",
                        "next": "enc_169",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", -0.35, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", -0.08),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Leave trusted captains to raise the lower watch-spurs of Barad-dûr's ridge while you march straight toward the Misty Mountains.",
                "reactions": [
                    {
                        "text": "You leave sealed slate plans with your quietest eastern engineers — exact wall-batters, cistern capacities, and silent supply depots — and depart Mordor before the first watchtower breaks the skyline. Within weeks your boots crunch across the snow-drifts of the Redhorn Pass toward Eriador.",
                        "next": "enc_169",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pKhamul_Autonomy", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Watching disciplined labor gangs carve straight basalt stairs out of raw cliffside without a single wasted blow fills you with cool pride. Leaving Mordor's iron heart quietly beating behind you, you cross the Anduin and climb toward the western passes.",
                        "next": "enc_169",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.35, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Yet as you glimpse your soot-streaked reflection in a cold mountain stream along the northern marches, you realize Lindon's watchful Eldar will smell volcanic smoke on you in three breaths. Pausing beside a black alpine tarn, you stop to weave an immaculate fair guise first.",
                        "next": "enc_168",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pGaladriel_Guile", -0.06),
                            ("pCelebrimbor_Fair", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Cast a single experimental plain gold band inside Orodruin's white hearth, testing how cleanly fëa resonates through metal.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.10, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Pouring unalloyed gold into a graphite circle beside the glowing fissure, you breathe a whisper of pure Aulëan will into the cooling band. The plain ring hums with crystalline, terrifying clarity — proving a small circle of gold can focus spirit far more cleanly than an entire fortress. You leave to fashion Annatar's persona.",
                        "next": "enc_168",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.45, 0.14, ("Order_Chaos", 0.30, -0.35)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Craft", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "The trial band glows briefly with pale silver fire rather than red wrath before cooling smooth and unscarred upon your palm. Stowed inside your tunic as a quiet proof of principle, it guides your steps straight toward the high tarns where you will name yourself Lord of Gifts.",
                        "next": "enc_168",
                        "des": ("FairForm_Terror", 0.45, "pAule_Craft", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "When the raw volcanic heat warps the first prototype slightly out of round, you grin sharply and pocket the slag: you have the fire and the geometry, and now you know precisely which missing Elven annealing secrets you must cross the Misty Mountains to learn.",
                        "next": "enc_169",
                        "des": ("Guile_Candor", 0.45, "Morgoth_Echo", 0.35, 0.02),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_166",
        "title": "Walking Among Wild Men of Rhûn as a Quiet Benefactor",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Along the sun-baked ochre shores of the inland Sea of Rhûn, where nomads and river-clans "
            "wage endless blood-feuds over muddy grazing lands and brackish wells, you walk unveiled in "
            "luminous bronze-and-white raiment, claiming neither the grim name of Dark Lord nor any "
            "tattered banner of Morgoth. You teach village potters to glaze clean amphorae, show scarred "
            "smiths how to temper high-carbon plowshares, and cut straight limestone irrigation canals "
            "that double the golden barley harvest within three seasons. Grey tribal elders kneel beside "
            "the humming sluice-gates calling you an Undying Lawgiver sent from the dawn; among their "
            "keenest young war-chiefs, dark-eyed Khamûl watches your effortless mastery with fierce, "
            "hungry devotion. For the first time since the Spring of Arda, you savor how intoxicating "
            "willing obedience can feel."
        ),
        "options": [
            {
                "text": "Codify their grain-tithes and bronze laws under Khamûl's rising house, refining this benefactor's grace into Annatar's mask.",
                "reactions": [
                    {
                        "text": "Every river-town adopts your weights, calendar, and temple-storehouses without a single drawn sword, while Khamûl swears his banner to your silent return. Having perfected the gentle cadence of a divine teacher among mortal kings, you turn westward to weave the dazzling mask of Annatar for the Eldar.",
                        "next": "enc_168",
                        "des": ("Order_Chaos", 0.50, "FairForm_Terror", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pKhamul_Autonomy", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Behind the generous bronze charters you tuck subtle clauses binding every local granary and forge-guild to a central ledger only your appointed stewards hold. Khamûl admires the steel inside your benevolence as you depart toward the Misty Mountains to craft your Eldarin persona.",
                        "next": "enc_168",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.40, 0.08, ("pKhamul_Anchor", 0.20, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("pKhamul_Anchor", 0.14),
                            ("p2Khamul_Elendil_Sauron", 0.12),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Watching Khamûl's proud armored riders thunder past your new limestone aqueducts gives you quiet, cold confidence that the entire East is already yours whenever war comes. Without pausing for elaborate masks, you ride straight west toward the mountain passes overlooking Eriador.",
                        "next": "enc_169",
                        "des": ("Autonomy_Fealty", 0.45, "pKhamul_Autonomy", 0.40, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pKhamul_Autonomy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Leave the eastern cities prosperous and quietly bound to your standard, turning westward toward the Misty Mountains.",
                "reactions": [
                    {
                        "text": "You vanish from the river-palaces overnight, leaving behind clean masonry, golden wheat-fields, and a longing legend that keeps every eastern chieftain loyal to your eventual summons. Crossing the wide plains of Wilderland, you ascend the cold passes of the Hithaeglir toward Lindon.",
                        "next": "enc_169",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "As the lush terraced valleys of Rhûn recede behind you, a stark certainty settles into your stride: if mortal nomads rose from mud to marble in one decade under your hand, imagine what Middle-earth will become once the Eldar's ancient craft joins your design.",
                        "next": "enc_169",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Yet remembering how razor-sharp Noldorin eyes proved during Beleriand's long wars, you halt beside a clear snow-fed lake beneath the mountains before crossing west — deciding to refine your austere eastern lawgiver's bearing into the luminous grace of Annatar.",
                        "next": "enc_168",
                        "des": ("FairForm_Terror", 0.45, "pGaladriel_Guile", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pGaladriel_Guile", -0.08),
                            ("pCelebrimbor_Fair", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Grant Khamûl clean Aulëan metallurgy without taint of shadow — testing whether sincere stewardship builds a realm without fear.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.25, "Craft_Sorcery", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.00, "Morgoth_Echo", "Less Than or Equal To", 0.30),
                "reactions": [
                    {
                        "text": "At the open riverside hearth you teach Khamûl and twelve young smiths honest smelting, quenching, and bridge-arching with not a single binding rune hidden in the bronze. Seeing genuine joy shine in mortal faces warms an ancient, forgotten corner of Mairon as you turn westward to shape Annatar's guise.",
                        "next": "enc_168",
                        "des": ("Domination_Mercy", -0.45, "Craft_Sorcery", 0.45, 0.14, ("pAule_Mercy", -0.15, -0.35)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("Craft_Sorcery", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pAule_Mercy", -0.10),
                            ("pAule_Craft", 0.12),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "Even without a single shadow-spell, Khamûl's fierce gratitude binds his entire kindred to your banner more tightly than iron collars ever could. Striding thoughtfully toward the Hithaeglir tarns, you marvel at how cleanly real craft outstrips brute terror.",
                        "next": "enc_168",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pKhamul_Autonomy", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Craft_Sorcery", 0.10),
                        ],
                    },
                    {
                        "text": "A sharp pang of warning crosses you as Khamûl eagerly asks whether your art can also lengthen his brief mortal years. Leaving his forge unanswered, you turn straight across the Misty Mountains knowing that mortality's ache waits on every road ahead.",
                        "next": "enc_169",
                        "des": ("Ring_Anchor", 0.40, "pKhamul_Anchor", 0.40, 0.02),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Recognize Gandalf the Grey watching quietly beside the limestone sluice-gates and formally recruit him as your co-counselor and moral check.",
                "reactions": [
                    {
                        "text": "Seeing clean water reach starving barley terraces without a single whip or chain, Gandalf steps out from the willow shade. 'If you mean to rebuild Arda without enslaving its heart,' the Grey Pilgrim says gravely, 'then let us walk west together and prove it to the Eldar.'",
                        "next": "enc_168",
                        "des": ("Domination_Mercy", -0.45, "pGandalf_Mercy", -0.40, 0.12, ("Order_Chaos", 0.25, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pGandalf_Mercy", -0.14),
                            ("pGandalf_Order", 0.14),
                            ("pGandalf_Guile", -0.12),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("p2Gandalf_Aule_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "You offer Gandalf full veto over every grain-charter and highway decree in exchange for his counsel against the rising pride of Númenor and Lindon. He does not swear fealty — yet he agrees to a vigilant grey partnership as you both turn toward the Misty Mountains.",
                        "next": "enc_169",
                        "des": ("Order_Chaos", 0.50, "pGandalf_Order", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pGandalf_Order", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pGandalf_Mercy", -0.08),
                            ("p2Gandalf_Manwe_Sauron", -0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Gandalf studies Khamûl's fiercely devoted horsemen and whispers a sober warning that grateful men surrender liberty almost as swiftly as terrified ones. Though he declines to ride beneath your banner, his grey shadow keeps pace along the western road.",
                        "next": "enc_169",
                        "des": ("Guile_Candor", 0.45, "pKhamul_Autonomy", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGandalf_Guile", 0.08),
                            ("pGandalf_Order", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_167",
        "title": "Observing the Remaining Eldar in Lindon and Eriador",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "Veiled in pale autumn mist atop the birch-crowned ridges east of the Lhûn, you gaze down "
            "upon the surviving realms of the Firstborn in the second millennium of the Sun. Beside the "
            "white piers of the Grey Havens, High King Gil-galad and silver-bearded Círdan govern with "
            "steady vigilance, watching the western sea-lanes for Númenórean sails; farther inland, by "
            "the clear mirror of Lake Evendim and the bright holly-groves nigh Khazad-dûm, Galadriel's "
            "keen mind guards her people while Celebrimbor — grandson of Fëanor — kindles jewel-forges "
            "burning with restless nostalgia for Valinor's lost splendor. They love Middle-earth fiercely, "
            "yet every falling golden leaf whispers quietly to them of the Fading. That single mortal "
            "terror — the ache of time and slow diminishment — is an ornate lock awaiting an Aulëan key."
        ),
        "options": [
            {
                "text": "Fix your study upon Celebrimbor's restless jewel-smiths, designing Annatar's persona to answer their dread of the Fading.",
                "reactions": [
                    {
                        "text": "Listening unseen outside the holly-country workshops, you hear Celebrimbor lament that even the finest Noldorin silver dims beneath Middle-earth's hurried seasons. You smile in the autumn mist: offer them rings that halt decay and preserve beauty untouched by Time, and Fëanor's heir will open every vault to Lord Annatar.",
                        "next": "enc_168",
                        "des": ("Craft_Sorcery", 0.50, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("pCelebrimbor_Fair", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "You mark how sharply Celebrimbor's creative hunger diverges from Gil-galad's cautious statecraft and Galadriel's cold suspicion. Turning back toward a high tarn of the Misty Mountains, you begin shaping a radiant teacher's mask tailored expressly to win Eregion's guild.",
                        "next": "enc_168",
                        "des": ("pCelebrimbor_Fair", 0.45, "FairForm_Terror", 0.45, 0.08, ("Guile_Candor", 0.25, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("p2Cel_Galadriel_Sauron", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Knowing Celebrimbor's restless craft-hunger is already ripe for harvest, you decide first to test the High King's own gates directly — crossing the high mountain road toward Mithlond to establish your spotless open credentials before ever stepping into Eregion's jewel-forges.",
                        "next": "enc_169",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.02),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("pElendil_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Map Gil-galad's border patrols and Galadriel's watchful scouts first, preparing a direct diplomatic entry toward the Havens.",
                "reactions": [
                    {
                        "text": "From Evendim's northern shore you trace every messenger-relay between Gil-galad's white towers and Galadriel's bright court. Neither ruler has forgotten Angband, and Galadriel's light probes masks like a cold silver needle — warning you to approach Mithlond with spotless, unhurried candor.",
                        "next": "enc_169",
                        "des": ("pGaladriel_Guile", 0.45, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pGaladriel_Guile", 0.10),
                            ("p2Cel_Galadriel_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Studying Gil-galad's sea-watch convinces you that open hostility would only unite Lindon, Eregion, and Númenor overnight. Stepping onto the high mountain road above Eriador, you plan an arrival so serene and helpful that rejecting you will look like provincial paranoia.",
                        "next": "enc_169",
                        "des": ("FairForm_Terror", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pElendil_Terror", 0.08),
                            ("pCelebrimbor_Fair", 0.08),
                        ],
                    },
                    {
                        "text": "One fleeting instant when Galadriel turns her gaze straight toward your birch-ridge sends an icy thrill down your spine. Withdrawing quietly to the high tarns, you spend a full season perfecting Annatar's fair disguise before risking her scrutiny face to face.",
                        "next": "enc_168",
                        "des": ("pGaladriel_Guile", 0.50, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pGaladriel_Guile", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Observe the thriving dwarven trade-road between Khazad-dûm and the holly-lands, calculating how mithril and Elven lore join.",
                "reactions": [
                    {
                        "text": "Long caravans of Durin's Folk pass peacefully through the West-gate bearing ingots of gleaming mithril to trade for Noldorin glass and crystal. An alliance of Aulë's adopted Dwarves and Fëanor's heirs could remake all Middle-earth — and you resolve to step squarely into the center of that bridge as Annatar.",
                        "next": "enc_168",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pAule_Craft", 0.10),
                            ("pCelebrimbor_Craft", 0.12),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Watching stubborn Dwarves bargain fiercely over true-silver weight reminds you of Aulë's secret cavern ages ago: their rock-hard wills bend to greed and craft far easier than to fear. Carrying that exact insight, you climb to the tarns to compose your Lord of Gifts.",
                        "next": "enc_168",
                        "des": ("Ring_Anchor", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Slipping quietly along the dwarven merchants' highway toward the western sea, you note every stone bridge, shallow ford, and timber supply storehouse between the Misty Mountains and Lindon — preparing both your diplomatic entrance and, should diplomacy fail, an effortless campaign road.",
                        "next": "enc_169",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Feel a genuine pang of Aulëan kinship watching Celebrimbor hammer silver filigree — wondering if healing the Fading could redeem exile.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.00, "Domination_Mercy", "Less Than or Equal To", 0.25),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.00, "pAule_Mercy", "Less Than or Equal To", 0.25),
                "reactions": [
                    {
                        "text": "Watching Fëanor's grandson temper silver wire with patient, unhurried love wakes an ache older than the Two Trees. What if your gifts to Eregion were truly gifts — an honest sharing of Aulëan mastery that healed Middle-earth without a single hidden chain? Shaken by that bright hope, you withdraw to shape Annatar.",
                        "next": "enc_168",
                        "des": ("Domination_Mercy", -0.45, "Craft_Sorcery", 0.50, 0.14, ("pCelebrimbor_Craft", 0.30, -0.35)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("Craft_Sorcery", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("pAule_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "The warmth of shared craft lingers beside your ribs as you step down from the birch hills toward the mountain road. Even if pride still forbids kneeling in Valinor, perhaps raising a silver renaissance beside Celebrimbor will prove Aulë's pupil never truly died.",
                        "next": "enc_169",
                        "des": ("FairForm_Terror", 0.45, "pAule_Craft", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pAule_Craft", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Yet even as you admire Celebrimbor's delicate hammer-work, your architect's eye spots three structural flaws his Noldorin lore cannot solve alone — reminding you that mentorship swiftly becomes mastery. You climb toward the tarns to polish Annatar's bright mask.",
                        "next": "enc_168",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_168",
        "title": "Weaving the Fair Mask — Naming Yourself Annatar, Lord of Gifts",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Beside a cold alpine tarn beneath the western eaves of the Hithaeglir, you gaze down into "
            "the black mirror of snowmelt and complete the subtlest masterpiece of your immortality. "
            "Every old scar of Huan's fangs, every soot-stain of Tol-in-Gaurhoth, and every jagged shadow "
            "of Angband is folded cleanly away beneath layered silver poise. The tall figure gazing back "
            "from the still ripples appears grave, luminous, and unhurried as a high loremaster of "
            "Aulë's own house, robed in pale gold and hammered copper — neither haughty nor servile, "
            "bearing the quiet gravity of an envoy sent from the Undying Lands to heal a weary world. "
            "You speak the new name aloud into the crisp mountain air: Annatar — Lord of Gifts."
        ),
        "options": [
            {
                "text": "Seal the luminous fair mask with polished diplomatic warmth, ready to win Lindon and Eregion through generosity.",
                "reactions": [
                    {
                        "text": "Your smile in the black water holds effortless Valinorean grace, free of a single sharp edge or boast. Every gesture speaks of open hands and patient mentorship; rising from the tarn, you take the western snow-pass knowing few mortal or Elven eyes could resist such bright courtesy.",
                        "next": "enc_169",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.45, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pCelebrimbor_Fair", 0.14),
                            ("pGaladriel_Guile", -0.08),
                            ("Order_Chaos", 0.10),
                            ("p2Cel_Galadriel_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "You test three archaic Valinorean greetings against the silent crags until your accent carries the exact cadence of Tirion before the darkening of the Trees. Even should Gil-galad doubt your title, the sheer beauty of your bearing will sow fertile division among the Eldar.",
                        "next": "enc_169",
                        "des": ("Guile_Candor", 0.50, "pCelebrimbor_Fair", 0.40, 0.08, ("FairForm_Terror", 0.30, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Wearing fair form again after centuries of iron dread feels strangely intoxicating — almost like stepping back into Mairon's bright skin before Melkor ever sang. Still smiling faintly at the water, you turn your feet onto the high pass toward the Grey Havens.",
                        "next": "enc_169",
                        "des": ("Domination_Mercy", -0.40, "FairForm_Terror", 0.45, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Anchor the fair guise over a core of cold Aulëan precision — promising real craft while keeping every hidden harmonic yours.",
                "reactions": [
                    {
                        "text": "You refuse to arrive empty-handed like a cheap flatterer: the lore you will offer Celebrimbor is genuine, dazzling, and mathematically profound — and every harmonic ratio inside it will quietly point toward one master key held solely by your hand. Rising coolly, you march for the western passes.",
                        "next": "enc_169",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Beneath Annatar's pale gold sleeves your mind ticks like bronze gearwork, separating truth from trap by hairline margins no Noldo apprentice can measure. Stepping onto the Redhorn trail, you carry the blueprint of the Great Rings folded invisibly inside your calm gaze.",
                        "next": "enc_169",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.08, ("Ring_Anchor", 0.25, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "A sharp ripple of cold darkness briefly clouds your still reflection when you picture chaining the entire Eldarin race to one sovereign circle of gold — swiftly banished beneath immaculate copper light before you descend the western flank of the mountains.",
                        "next": "enc_169",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Ring_Anchor", 0.12),
                            ("FairForm_Terror", 0.06),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Weave a trace of unfeigned remorse into Annatar's eyes — letting your true longing for the First Theme shield the disguise.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.25, "FairForm_Terror", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Morgoth_Echo", "Less Than or Equal To", 0.30, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Instead of burying Mairon's grief beneath clever lies, you let your real sorrow for broken Beleriand and your genuine love of unmarred craft shine openly through Annatar's bright eyes. The resulting aura is so startlingly honest that even Galadriel's piercing sight will struggle to separate truth from mask.",
                        "next": "enc_169",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.45, 0.14, ("Morgoth_Echo", -0.15, -0.35)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Domination_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("pGaladriel_Guile", -0.12),
                            ("pAule_Mercy", -0.10),
                            ("pCelebrimbor_Fair", 0.12),
                        ],
                    },
                    {
                        "text": "Looking into the freezing black mountain water, you can scarcely tell anymore where cool strategic persuasion ends and Mairon's sincere ancient wish to heal a scarred world begins. Carrying that dangerous, luminous ambiguity, you step cleanly onto the snow-pass toward Lindon.",
                        "next": "enc_169",
                        "des": ("Order_Chaos", 0.45, "pAule_Mercy", -0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pAule_Mercy", -0.10),
                            ("FairForm_Terror", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "A sharp whisper of immortal pride reminds you that half-sincere emissaries make the deadliest conquerors in history — because their own disciplined hearts truly believe every bright promise they whisper. Smiling gravely into the cold mist, you begin the descent toward Eriador.",
                        "next": "enc_169",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pGaladriel_Guile", -0.08),
                            ("p2Cel_Galadriel_Sauron", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_169",
        "title": "Crossing the Misty Mountains Toward the Grey Havens",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Dry snow whirls gently across the Redhorn Pass as you descend the western flank of the "
            "Misty Mountains into the wide emerald sweep of Eriador. Behind you lie five silent "
            "centuries, the smoking black foundation-stones of Mordor, and the obedient river-towns of "
            "Rhûn; ahead glint the silver waters running down toward Mithlond, the Grey Havens, where "
            "Gil-galad, Elrond, and Galadriel hold council beneath tall white sails. At your belt hang "
            "no iron mace and no sorcerer's rod — only bronze calipers, a cylinder of geometric "
            "star-charts, and three flawless crystal lenses ground in Aulë's ancient ratio. One clean "
            "gust of western sea-wind strikes your luminous face as you step onto the great East-West "
            "Road toward Lindon."
        ),
        "options": [
            {
                "text": "Stride boldly onto the royal road toward the Grey Havens, announcing yourself openly as Annatar, emissary of Aulë's craft.",
                "reactions": [
                    {
                        "text": "Passing Noldorin outriders lower their silver lances in startled wonder at your radiant bearing and spotless Valinorean Quenya. Escorted briskly toward Mithlond's white marble quays, you enter the Second Age's great arena of minds wearing the unchallenged grace of the Lord of Gifts.",
                        "next": "enc_170",
                        "des": ("FairForm_Terror", 0.50, "Order_Chaos", 0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_12_annatar_lindon"],
                        "deactivate_spools": ["spool_11_eonwe_silence"],
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", -0.08),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pElendil_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "Your open proclamation catches Gil-galad's border wardens completely off balance: no servant of Morgoth ever arrived smiling in bright daylight bearing gifts of pure craft. With serene dignity, you step beneath the white arches of Lindon as Galadriel's keen eyes lock onto yours.",
                        "next": "enc_170",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", -0.35, 0.08, ("FairForm_Terror", 0.25, -0.30)),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_12_annatar_lindon"],
                        "deactivate_spools": ["spool_11_eonwe_silence"],
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", -0.08),
                            ("pGaladriel_Guile", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("p2Cel_Galadriel_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Even before the salt scent of Mithlond's harbor fills your cloak, word of the golden lore-master races ahead of your footsteps from the Baranduin to the Gulf of Lhûn — ensuring both skeptical kings and eager smiths await your arrival.",
                        "next": "enc_170",
                        "des": ("Craft_Sorcery", 0.45, "pCelebrimbor_Craft", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_12_annatar_lindon"],
                        "deactivate_spools": ["spool_11_eonwe_silence"],
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Travel first through Eriador's quiet border-markets, letting rumors of a Valinorean lore-master precede you to Lindon.",
                "reactions": [
                    {
                        "text": "Mending a cracked Sindarin astrolabe here and teaching a village smelter clean bronze ratios there, you let grateful whispers build a luminous legend ahead of your cloak. By the time you reach Lindon's eastern marches, half the jewel-smiths of Eriador are already begging to hear Annatar speak.",
                        "next": "enc_170",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_12_annatar_lindon"],
                        "deactivate_spools": ["spool_11_eonwe_silence"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "Your unhurried progress across the green plains reveals every fracture between cautious Mithlond and ambitious Eregion before you ever bow to Gil-galad. Stepping cleanly onto the Havens road at last, you hold the conversational initiative before a single word is spoken.",
                        "next": "enc_170",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_12_annatar_lindon"],
                        "deactivate_spools": ["spool_11_eonwe_silence"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("p2Cel_Galadriel_Sauron", 0.12),
                            ("pGaladriel_Guile", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Yet Elrond's sharp-eyed riders trace your trail from the Brandywine bridge back toward the eastern passes, delivering a polite but guarded summons straight to the Grey Havens — signaling that Lindon's high court will test every syllable of your credentials.",
                        "next": "enc_170",
                        "des": ("pGaladriel_Guile", 0.45, "Morgoth_Echo", 0.35, 0.02),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_12_annatar_lindon"],
                        "deactivate_spools": ["spool_11_eonwe_silence"],
                        "effects": [
                            ("pGaladriel_Guile", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pElendil_Terror", -0.06),
                            ("FairForm_Terror", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Pause upon the final ridge overlooking the Western Sea, taking calm measure of Galadriel's watchful light before entering Lindon.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.05, "Guile_Candor", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "pGaladriel_Guile", "Greater Than or Equal To", -0.40),
                "reactions": [
                    {
                        "text": "Across fifty leagues of clear western air you feel the cool, unblinking star-probe of Galadriel's mind — Finarfin's daughter, older than the Sun and never fooled by sweet speech alone. Rather than flinch, you steady your own luminous center to flawless calm and descend straight toward Lindon's council.",
                        "next": "enc_170",
                        "des": ("pGaladriel_Guile", 0.45, "FairForm_Terror", 0.45, 0.14, ("Order_Chaos", 0.25, -0.35)),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_12_annatar_lindon"],
                        "deactivate_spools": ["spool_11_eonwe_silence"],
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pGaladriel_Guile", -0.10),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Measuring her suspicion from afar lets you prepare an airtight counter-move: do not fight Galadriel for Gil-galad's throne-room when Celebrimbor's open-hearted smiths wait just east of the ridge. Smiling gently into the sea-breeze, you cross into Lindon ready for the duel of minds.",
                        "next": "enc_170",
                        "des": ("Guile_Candor", 0.50, "pCelebrimbor_Craft", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_12_annatar_lindon"],
                        "deactivate_spools": ["spool_11_eonwe_silence"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pCelebrimbor_Craft", 0.12),
                            ("p2Cel_Galadriel_Sauron", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "For one quiet moment, tasting clean western wind off the Undying Sea recalls Eönwë's swan-ships and Aulë's bright forge before the shadow fell — stiffening your resolve to win Middle-earth through luminous craft rather than crude ruin as you step down toward the Grey Havens.",
                        "next": "enc_170",
                        "des": ("Domination_Mercy", -0.45, "Craft_Sorcery", 0.45, 0.04),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_12_annatar_lindon"],
                        "deactivate_spools": ["spool_11_eonwe_silence"],
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("Craft_Sorcery", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.08),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_11_encounters(start_index: int = 154) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_11_eonwe_silence",
        specs=SPOOL_11_SPECS,
        start_creation_index=start_index,
        act_num=11,
    )
