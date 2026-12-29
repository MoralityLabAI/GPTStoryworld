#!/usr/bin/env python3
"""Spool 08 · Act VIII · Tol-in-Gaurhoth — The Song of Wizardry & Lúthien's Ultimatum
(enc_109 .. enc_124).
3-lane braided diamond DAG (16 scenes, 57 options, 171 reactions, 100% reachable from enc_109)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_08_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_109",
        "title": "Beren Alone — Rumors of a Mortal Crossing the Girdle of Melian",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.98,
            "FairForm_Terror", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "Mist coils grey and heavy above the rushing waters of Sirion where Minas Tirith, "
            "Finrod Felagund's old white watchtower, now stands blackened and spiked beneath your "
            "iron banner as Tol-in-Gaurhoth, the Isle of Werewolves. High in the lantern-chamber, "
            "Thuringwethil folds her great iron-clawed wings and delivers whispers gathered along "
            "the eaves of Doriath. A single hunted mortal — Beren, last son of Barahir's broken "
            "outlaws in Dorthonion — has somehow crawled through the spider-glooms of Nan Dungortheb "
            "and stepped unbroken across the Girdle of Melian. Stranger still, rumor claims King "
            "Thingol has set upon this ragged wanderer an insane bride-price for his daughter "
            "Lúthien: a Silmaril torn from Morgoth's own Iron Crown. Across Beleriand's watch-posts "
            "the wolves howl in uneasy chorus. You weigh this impossible errand from your high "
            "embrasure, deciding where to tighten the net over the Pass of Sirion."
        ),
        "options": [
            {
                "text": "Double the bridge-sentries and loose Thuringwethil's winged scouts over the western causeway to mark every disguised traveler.",
                "reactions": [
                    {
                        "text": "Your cold administrative precision turns rumor into a sealed snare before moonrise. Winged spies skim the reeds of Sirion while iron grates drop across the side-fords, funneling every fugitive from Nargothrond or Doriath directly beneath your western embrasure without wasting a single garrison-pack.",
                        "next": "enc_110",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("pUngoliant_Anchor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Thuringwethil glides back through the sleet before dawn with dark relish: a small Orc-clad band is marching north along the western road, yet their silent step smells faintly of high Elven craft. You smile thinly and take your post above the causeway arches.",
                        "next": "enc_110",
                        "des": ("pUngoliant_Anchor", 0.40, "Craft_Sorcery", -0.35, 0.06, ("Order_Chaos", 0.20, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pUngoliant_Anchor", 0.12),
                            ("pThingol_Guile", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Down by the weeping willows of the island shore, Draugluin catches the wind off the western marshes before your couriers even land. The ancient sire of werewolves lifts his scarred muzzle and growls — sensing warm Elven light hidden beneath borrowed filth.",
                        "next": "enc_112",
                        "des": ("FairForm_Terror", -0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pGothmog_Terror", -0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Audit the tribute-ledgers of every Angband patrol passing Tol Sirion and summon any silent company straight before your throne.",
                "reactions": [
                    {
                        "text": "No Orc-captain crosses your bridge without yielding tally of spear, prisoner, and plunder. When a tight-lipped troop of twelve hurries past the outer toll-stone without saluting your iron seal, your marshals herd them swiftly inward toward your black obsidian seat.",
                        "next": "enc_111",
                        "des": ("Order_Chaos", 0.50, "Domination_Mercy", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pGothmog_Order", 0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                    {
                        "text": "Inspecting the tally-scrolls sharpens your contempt for Morgoth's slovenly captains, yet proves your own vigilance indispensable to Angband's southern gate. The moment a strange band breaks your strict toll-protocol, you command them brought alive into the vaulted hall.",
                        "next": "enc_111",
                        "des": ("Autonomy_Fealty", 0.45, "pMelkor_Order", 0.35, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "While your scribes tally marching-rolls in the gatehouse, your sharp eyes catch the silhouette of ten jagged Orc-helms filing smoothly onto the western viaduct without a single harsh snarl or jostle. You descend to the upper ramparts to inspect them yourself.",
                        "next": "enc_110",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pFinrod_Craft", 0.08),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Walk the mist-choked fens at Draugluin's side, testing the air yourself for the faint scent of Noldorin glamour.",
                "reactions": [
                    {
                        "text": "Beneath dripping alder boughs along the dark island brink, your shadow-keen senses align with Draugluin's feral hunger. The great wolf bristles until his silver-streaked hackles stand stiff as iron wire: bright Eldarin blood walks the causeway hidden in reeking Orc-skins.",
                        "next": "enc_112",
                        "des": ("FairForm_Terror", -0.45, "Morgoth_Echo", 0.40, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("pGothmog_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Kneeling beside a wet print on the mossy cobbles, you trace a microscopic seam of starlight-glamour woven by a master of Tirion's old craft. Draugluin growls for blood, yet your mind already races ahead to unmask the sorcerer behind this veil.",
                        "next": "enc_112",
                        "des": ("Craft_Sorcery", 0.45, "pFinrod_Craft", 0.35, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pFinrod_Craft", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "At a single cold click of your fingers, Draugluin herds the suspicious band away from the open road without tearing a throat. You ascend ahead of the prisoners into your obsidian hall, eager to weigh their captain face to face.",
                        "next": "enc_111",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pMelkor_Order", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Cast your silent Maia sight southward toward the Girdle of Melian, weighing why Thingol sent one lone mortal against Morgoth's crown.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.20, "FairForm_Terror", "Greater Than or Equal To", -0.35),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.25, "pMelian_Fair", "Greater Than or Equal To", -0.30),
                "reactions": [
                    {
                        "text": "Across leagues of twilight forest you feel the humming edge of Melian's labyrinth — and the strange, trembling disruption left where mortal doom pierced her veil. Thingol meant the errand as a death-sentence, yet doom walks north toward your western bridge tonight.",
                        "next": "enc_110",
                        "des": ("pMelian_Fair", 0.45, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pMelian_Fair", 0.10),
                            ("pThingol_Guile", 0.12),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "The folly of Elu Thingol amuses your cold intellect: a proud Elf-king bargaining with a jewel he never dared claim himself. Ordering your hall prepared for high-born captives, you reflect that Nargothrond's lords may well be tangled in this mortal's oath.",
                        "next": "enc_111",
                        "des": ("pThingol_Guile", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pThingol_Guile", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pMelian_Order", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Even through mist and distance, Melian's faint vigilance stings like silver frost against your brow, warning you that whatever crosses your causeway carries a thread of Valinor's fate. Turning from the southern arch, you join Draugluin along the foggy banks.",
                        "next": "enc_112",
                        "des": ("pMelian_Order", 0.45, "Morgoth_Echo", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Order", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_110",
        "title": "Ten Orc-Clad Strangers on the Western Causeway",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.98,
            "Guile_Candor", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "From the narrow obsidian embrasure high above the roaring Sirion, your sleepless eye "
            "tracks the western causeway through curling river-fog. Below, ten Orc-clad strangers "
            "march in taut, silent file behind two hooded scouts, blackened scimitars slung over "
            "notched iron mail and dented helms pulled low across their brows. Yet no rabble bred "
            "in Angband's pits moves with such poised economy of limb, nor slips past the watchtower "
            "of Gorthaur without halting to yield tally, password, and tribute. As the foremost "
            "stride passes the rune-cut boundary stone, a delicate tremor brushes your spirit: a "
            "Noldorin veil of glamour, fine as spun mithril-wire, straining to conceal radiant blood "
            "and one heavier, rougher mortal footstep beneath borrowed Orcish filth."
        ),
        "options": [
            {
                "text": "Sound the deep iron horn of Tol-in-Gaurhoth and summon the entire band into your high hall for a contest of unveiling.",
                "reactions": [
                    {
                        "text": "At the iron horn's booming blast, grey wolves spill silently from the mist to seal both arches of the bridge. Outnumbered ten to one, the disguised strangers lower their crooked blades without shedding fruitless blood and march upward to test their wizardry against yours.",
                        "next": "enc_113",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Your horn-call vibrates through the white foundation-stones Finrod himself once laid beneath this island. Watching the tall captain's shoulders stiffen at the sound, you already know a prince of the Noldor has walked straight into his own fallen watchtower.",
                        "next": "enc_113",
                        "des": ("Craft_Sorcery", 0.40, "pFinrod_Craft", 0.40, 0.06, ("FairForm_Terror", 0.10, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.08),
                            ("pFinrod_Craft", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "As your wolves drive the captives beneath the blackened archway, the bright Eldarin aura beneath their skins flares angrily against your wards, awakening your darkest recollection of the white harbors of Alqualondë and the crimson guilt the Noldor carry.",
                        "next": "enc_114",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("pFeanor_Craft", -0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Lean from the outer parapet and hail their leader in harsh Black Speech, testing how deftly his borrowed tongue endures.",
                "reactions": [
                    {
                        "text": "Their hooded captain halts cleanly and answers in passable, guttural Orc-speech — yet beneath his rough consonants rings the unmistakable silver cadence of Valinor's high vowels. Delighted by so worthy an adversary, you bid him step inside and sing without a mask.",
                        "next": "enc_114",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pFinrod_Craft", 0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Finrod_Melian_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your probing syllables strike like steel needles against the fragile glamour covering their faces. The false snarls ripple like reflections in broken water until the tall captain raises his chin toward your spire, bracing his voice for an older duel of power.",
                        "next": "enc_113",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.35, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Hearing the proud restraint in his cadence, you remember the shining white ships of the Teleri burning at Alqualondë's quay. You summon the company indoors with cold courtesy, already choosing the bitter stanza that will break a Noldo's heart.",
                        "next": "enc_114",
                        "des": ("Morgoth_Echo", 0.40, "pFeanor_Craft", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pFeanor_Craft", 0.08),
                            ("pGaladriel_Guile", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Let the strangers cross halfway onto the central island span before dropping both iron portcullises and tightening a spell of binding.",
                "reactions": [
                    {
                        "text": "Iron teeth slam into the foaming mist fore and aft, sealing the causeway like a smith's vise. Caught cleanly without a single wasted wolf, the company clusters around their mortal companion while their leader prepares to contest your binding-ward in song.",
                        "next": "enc_113",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Your rune-bound portcullises hum with anchored power, drinking the first desperate counter-spell their leader casts toward the western bank. Realizing escape by stealth is dead, the tall Elf turns to face your blackened tower with terrible, luminous resolve.",
                        "next": "enc_114",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pFinrod_Craft", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Watching twelve resolute figures stand back to back in the freezing river-spray without a tremor of panic wakes a grudging craftsman's respect inside your austere chest. Ordering your wolves to hold their jaws wide, you descend into the vaulted hall to meet their song with measured power rather than blind butchery.",
                        "next": "enc_113",
                        "des": ("Domination_Mercy", -0.40, "FairForm_Terror", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("FairForm_Terror", 0.10),
                            ("pFinrod_Craft", 0.10),
                            ("pAule_Mercy", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Press your bare palm against the white Tirion-cut ashlar beneath your black mortar, sensing whether this tower's builder walks below.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.20, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("pFinrod_Craft", "Greater Than or Equal To", -0.25, "Guile_Candor", "Greater Than or Equal To", -0.30),
                "reactions": [
                    {
                        "text": "The ancient white masonry shudders with unmistakable recognition beneath your black sorcery-sheath! Only one living voice in Beleriand tuned these load-arches — Finrod Felagund himself has come unannounced to Minas Tirith, and the duel of songs will shake every stone.",
                        "next": "enc_114",
                        "des": ("Craft_Sorcery", 0.50, "pFinrod_Craft", 0.45, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pFinrod_Craft", 0.14),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Reading the hidden harmonic of the white foundation reveals not only their master's Valinorean craft, but the exact pitch where his Noldorin glamour grows brittle and thin. Leaving the battlements in silent confidence, you step down into the smoky hall already holding the fatal counter-chord poised clean upon your tongue.",
                        "next": "enc_113",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "For one stinging breath, the clean white Tirion-cut stone humming beneath your blackened plaster recalls Aulë's sunlit workshops before shadow ever fell across Beleriand — a dangerous nostalgia you crush beneath iron resolve as the disguised Elven company marches silently beneath your portcullis toward the waiting wolves.",
                        "next": "enc_114",
                        "des": ("pAule_Craft", 0.45, "Morgoth_Echo", -0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pAule_Craft", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_111",
        "title": "Summoning the Captives Before Your Obsidian Seat",
        "acceptability": make_gate_and(
            "Domination_Mercy", "Greater Than or Equal To", -0.98,
            "Order_Chaos", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "Iron-shod wolves drive the twelve silent strangers across the wet flagstones of the "
            "great vaulted hall until they stand ringed by smoking braziers before your obsidian "
            "seat. Above their bowed helmets hangs the stale reek of Orc-leather and river-slime, "
            "yet beneath their borrowed skins an unmistakable silver radiance frets against your "
            "shadow like banked coals under wet ash. One broader, weathered figure shifts uneasily "
            "in the rear rank — mortal bone and hot blood, guarded wordlessly by eleven tall "
            "warriors of uncommon stillness. Their foremost captain lifts cool, unyielding eyes "
            "through the visor-slit of his dented helm, refusing to kneel or speak his name. Every "
            "wolf in the gallery waits for the stroke that will tear their disguise apart."
        ),
        "options": [
            {
                "text": "Demand their errand in resonant command, striking straight at the crimson memory of Alqualondë to fracture their discipline.",
                "reactions": [
                    {
                        "text": "Your voice swells until the iron sconces tremble and salt-wind seems to howl through the hall. Naming the slain Teleri and the burning white swans draws a sharp, involuntary breath from their tall captain — confirming their Noldorin lineage and triggering the lethal Song of Wizardry.",
                        "next": "enc_114",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pFinrod_Craft", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Before your first cold accusation finishes echoing down the smoke-blackened nave, their tall captain throws back his jagged Orc-helm and answers in blazing Noldorin verse — refusing to let Gorthaur's shadow name the doom of his house without first enduring an open duel of ancient wizardry.",
                        "next": "enc_114",
                        "des": ("Order_Chaos", 0.45, "pFinrod_Craft", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pFinrod_Craft", 0.12),
                            ("Guile_Candor", -0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Finrod_Melian_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "The sheer crushing pressure of your Maia will tears half their borrowed skins away on the spot; staggered before he can raise a full counter-lay, their captain sinks to one knee as the Orc-glamour shreds into grey smoke.",
                        "next": "enc_115",
                        "des": ("FairForm_Terror", -0.45, "Ring_Anchor", 0.35, 0.04, ("Domination_Mercy", 0.25, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("pGothmog_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Step down from the dais in fair, regal semblance, inviting their leader to lay aside crude masks and treat with a Maia as an equal.",
                "reactions": [
                    {
                        "text": "Wearing silver-edged shadow and luminous calm, you speak softly in the ancient tongue of Tirion. Startled by your polished courtesy, the captain drops his rough Orc-posture and steps clear — stripping the disguise himself as two masters measure one another's soul.",
                        "next": "enc_115",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pFinrod_Craft", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Though your fair guise momentarily disarms the younger warriors, their leader sees straight through the silver mask to the iron hunger beneath. He raises his clear voice in high song, forcing you to match his wizardry chord for bitter chord.",
                        "next": "enc_114",
                        "des": ("pFinrod_Craft", 0.40, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("Craft_Sorcery", 0.10),
                            ("pFinrod_Craft", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your serene voice coaxes a momentary hesitation from the rugged mortal standing in the rear rank — just enough for you to notice the green-eyed serpent ring upon his hand before their captain collapses beneath your sudden unveiling chord.",
                        "next": "enc_115",
                        "des": ("Guile_Candor", 0.45, "pThingol_Guile", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pThingol_Guile", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Unveil the iron dread of Gorthaur across the vaulted hall until frost cracks the borrowed mail upon their backs.",
                "vis": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.15, "Morgoth_Echo", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.55, "pMelkor_Order", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Shadow pours down the obsidian dais steps in suffocating waves, dimming every iron brazier to pale blue corpse-flame. The borrowed Orc-glamour shatters like thin river-ice across all twelve shuddering captives, leaving Finrod Felagund bareheaded, pale, and silent on his knees before your terrible throne.",
                        "next": "enc_115",
                        "des": ("FairForm_Terror", -0.50, "Domination_Mercy", 0.45, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Only their tall captain refuses to bow beneath the freezing dark; blood trickling from his bitten lip, he lifts a defiant song of Valinor's silver shores that dares you to drown his spirit in the memory of Alqualondë.",
                        "next": "enc_114",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Even as freezing rime coats their shattered Orc-masks and cracked leather helms, you deliberately stay Draugluin's snarling pack from tearing a single throat — keeping twelve high-born captives breathing and intact so Angband's iron master learns who truly commands Beleriand's intelligence across Sirion.",
                        "next": "enc_115",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_112",
        "title": "Draugluin Smells Elven-Light Beneath Borrowed Skins",
        "acceptability": make_gate_and(
            "FairForm_Terror", "Greater Than or Equal To", -0.98,
            "Morgoth_Echo", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "Down beside the mist-hung reeds where the western causeway meets the blackened cliffs "
            "of Tol Sirion, Draugluin drops his immense scarred skull to the wet cobbles. He is the "
            "sire and lord of all werewolves in Beleriand, an ancient fell spirit poured into grey "
            "sinew and iron fang since the earliest tunnels of Angband. Twelve Orc-clad figures "
            "stand hemmed in by circling grey shadows, hands quiet upon their curved hilts. No "
            "mortal eye could pierce their grimy disguise, yet Draugluin's throat rumbles like grinding "
            "millstones: beneath foul tallow and rusted mail he scents sweet resin of Nargothrond, "
            "clean silver starlight, and one hot mortal pulse beating fast beneath borrowed steel. "
            "His yellow eyes turn upward to you, asking whether to unmask them by song or break "
            "them in the dark."
        ),
        "options": [
            {
                "text": "Hold Draugluin's fangs in check and haul the entire band up to your hall to strip their wizardry by song.",
                "reactions": [
                    {
                        "text": "At your sharp gesture, Draugluin yields the kill with a low, reluctant snarl and drives the twelve captives up the spiral basalt stairs. An ordinary wolf shreds flesh; a sovereign Maia strips secrets clean by out-singing the sorcerer who wove them.",
                        "next": "enc_113",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pFinrod_Craft", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "The moment you step close along the misty cobbles, their tall leader meets your eye across Draugluin's bristling spine and begins a hushed counter-chant of concealment — forcing the Song of Wizardry to ignite before you even reach the upper hall.",
                        "next": "enc_113",
                        "des": ("pFinrod_Craft", 0.40, "FairForm_Terror", 0.35, 0.06, ("Craft_Sorcery", 0.15, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("pFinrod_Craft", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Before their leader can finish rallying his spell, you have Draugluin herd the whole company through the lower sluice-gate into the blind pit beneath the river — letting cold dread weaken their resolve before a single chord is sung.",
                        "next": "enc_116",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pMelkor_Order", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Skip courteous ritual altogether: strip their Orc-arms on the riverbank and thrust all twelve straight into the dark pit beneath the tower.",
                "reactions": [
                    {
                        "text": "Why flatter disguised spies with high-hall pageantry or courtly debate? Your circling pack tears away their crooked scimitars and drives every silent prisoner down the iron-grated shaft beneath Sirion's cold waterline. In absolute, dripping blackness, high Elven pride soon learns how loudly hunger and waiting fangs speak.",
                        "next": "enc_116",
                        "des": ("Domination_Mercy", 0.50, "FairForm_Terror", -0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pGothmog_Terror", -0.10),
                            ("pLuthien_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "As the iron lid clangs shut above the dripping well, Draugluin pads beside your boot in dark approval. You leave them three cold hours in absolute blackness to brood over their mortality while your wards drink every whispered name.",
                        "next": "enc_116",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Even while your snarling pack drives them toward the subterranean iron grate, their tall hooded captain turns upon the wet cobbles and unleashes a bright, ringing stanza of Valinorean staying-magic that freezes two wolves mid-stride, compelling you to answer his defiance immediately in open wizardry.",
                        "next": "enc_113",
                        "des": ("Craft_Sorcery", 0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pFinrod_Craft", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Let Draugluin circle them silently while you probe their captain's aura with a razor-thin thread of cold necromancy.",
                "reactions": [
                    {
                        "text": "Your pale phantom-thread slips silently past the outer Orc-glamour and touches an astonishing blaze of Calaquendi spirit — one who walked beneath the Two Trees of Valinor! Thrilled by the rarity of your prey, you summon him forth to sing for his veil.",
                        "next": "enc_113",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", -0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pFinrod_Craft", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "The necromantic probe recoils from the clean flame of their leader's fëa like frost hitting white-hot silver. Rather than risk a bright outburst in the open mist, you lock the entire company inside the deep damp dungeon beneath the river.",
                        "next": "enc_116",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Guile_Candor", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Touching an unclouded Elven spirit who once walked beneath the unmarred Trees of Aman sends a strange, sharp ache through your buried memory of Mairon — an unwelcome tremor swiftly hardened into cold iron resolve as you herd him upward into the blackened chanting-hall.",
                        "next": "enc_113",
                        "des": ("FairForm_Terror", 0.45, "Morgoth_Echo", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pAule_Mercy", -0.08),
                            ("pFinrod_Craft", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Inscribe a blood-scent anchor upon Draugluin's iron collar so every captive's heartbeat registers inside your tower-wards.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.25, "Craft_Sorcery", "Greater Than or Equal To", -0.35),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.25, "pUngoliant_Anchor", "Greater Than or Equal To", -0.30),
                "reactions": [
                    {
                        "text": "Runes of black gold flare along Draugluin's scarred collar, tethering the pulse of all twelve strangers directly into the foundation-stone of Tol-in-Gaurhoth. Cast into the deep pit below, not one prisoner can whisper or shift a link without your knowing.",
                        "next": "enc_116",
                        "des": ("Ring_Anchor", 0.50, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pUngoliant_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "The rune-bound collar hums back into your palm with an extraordinary dual rhythm: eleven serene, timeless Eldarin pulses sheltering one hot, frantic mortal drumbeat at their center. Armed with that unmistakable certainty, you march the silent company upstairs to unravel their captain's disguises in open song.",
                        "next": "enc_113",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even ancient Draugluin winces once as your cold iron spell bites deep into his fell spirit — a quiet, unmistakable reminder to both werewolf pack and stripped captive alike that every breathing shadow on Tol-in-Gaurhoth belongs wholly to your sovereign will as the heavy pit-grate clangs shut.",
                        "next": "enc_116",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("p2Glaurung_Melkor_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_113",
        "title": "The Song of Wizardry — First Stanza of Shifting Shapes",
        "acceptability": make_gate_and(
            "Craft_Sorcery", "Greater Than or Equal To", -0.98,
            "FairForm_Terror", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "Then begins the duel that poets of Beleriand will still tremble to recount when "
            "mountains sink beneath the sea. Stepping clear of his silent warriors, the tall Elven "
            "captain throws back his foul Orc-hood and meets you with a song of staying — of "
            "resisting, battling against power, of secrets kept, of strength like a tower and trust "
            "unbroken. You answer with a song of wizardry: of piercing, opening, of treachery, "
            "revealing, uncovering, betraying. Back and forth the living air of Tol-in-Gaurhoth "
            "twists and groans between your two voices. Phantom shapes surge across the blackened "
            "walls: bright Elven watch-spires and silver birds contending against creeping fog, "
            "snapping iron traps, and wolf-shadows leaping from the dark. Slowly the balance "
            "strains toward the heavier will."
        ),
        "options": [
            {
                "text": "Weave an unyielding iron cadence of unveiling and betrayal, grinding his staying-song beneath the full weight of a Maia.",
                "reactions": [
                    {
                        "text": "Your bass counterpoint locks around his bright melody like hammered iron hoops around green oak. His glamour peels back in jagged strips until he drops spent to the stones; you cast the whole unmasked band into the pit for night-by-night reckoning.",
                        "next": "enc_117",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pFinrod_Craft", -0.08),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Every stanza you sing rips away another shield of Noldorin secrecy, yet the captain catches his mortal companion's shoulder as he falls — binding himself by an unspoken oath that will soon explode inside the iron chains below.",
                        "next": "enc_118",
                        "des": ("pFinrod_Craft", 0.40, "Autonomy_Fealty", 0.35, 0.06, ("Domination_Mercy", 0.10, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pFinrod_Craft", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "He holds longer than any mortal or Elf has right to hold against a spirit older than the world, yet at last your dark chorus overwhelms his breath. Stripped bare, twelve silent prisoners descend into the wolf-haunted pit.",
                        "next": "enc_117",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("pLuthien_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Turn his own bright visions of Beleriand's woods and rivers into choking mist and grey snare-reeds to exhaust his spirit.",
                "reactions": [
                    {
                        "text": "Where he sings of clear Nargothrond and rushing Narog, your subtle modulation floods the melody with stagnant fen-fog and blind reeds until his warriors stagger choking. Unmasked and silent, they are dragged below to face the nightly fangs.",
                        "next": "enc_117",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", -0.35, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Order_Chaos", 0.08),
                            ("pMelian_Order", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Your shifting phantoms unsettle every warrior in the rank except the tall captain himself, whose eyes burn with desperate clarity as he shelters the mortal beside him — saving one last ember of Valinor's strength for the dark dungeon.",
                        "next": "enc_118",
                        "des": ("FairForm_Terror", 0.40, "p2Finrod_Melian_Sauron", 0.35, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "The cold artistry of twisting living Noldorin song into labyrinthine illusion delights your hidden intellect, echoing the misty boundary-wards of Melian herself across Doriath's border — even as the broken, unmasked prisoners are dragged in heavy iron shackles down inside your sunless river-well.",
                        "next": "enc_117",
                        "des": ("Ring_Anchor", 0.40, "pMelian_Fair", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Answer his high Tirion meter in crystalline Aulëan counterpoint, proving Mairon's architectural mastery outranks every prince of the Noldor.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.15, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.25, "pFinrod_Craft", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "No filthy curse leaves your lips — only cold, devastating structural perfection older than Finwë's house. The Elven king stares in horrified awe as his own craft dissolves chord by chord, leaving him broken yet unbroken in devotion to his mortal friend.",
                        "next": "enc_118",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.10, ("Morgoth_Echo", -0.10, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pFinrod_Craft", 0.14),
                            ("pAule_Craft", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your razor-clean harmonic dismantles the Orc-glamour without a drop of spilled blood, exposing eleven Noldor and one scarred mortal in stark torchlight. Impressed despite yourself, you consign them to the pit to discover what oath binds king and Man.",
                        "next": "enc_117",
                        "des": ("FairForm_Terror", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Matching pure Tirion harmony chord for crystal chord awakens a brief, piercing grief for the unmarred smithies of Aman — yet iron pride swiftly seals the fracture, and Finrod's faint, unbroken defiance only hardens your resolve to test his endurance beneath your dungeon-chains.",
                        "next": "enc_118",
                        "des": ("Domination_Mercy", -0.40, "pAule_Mercy", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("pAule_Mercy", -0.08),
                            ("Craft_Sorcery", 0.10),
                            ("pFinrod_Craft", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash the raw howling void-discord of Utumno to smash his white pillars of glamour in a single ruthless chord.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.20, "Craft_Sorcery", "Less Than or Equal To", 0.40),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.15, "FairForm_Terror", "Less Than or Equal To", 0.45),
                "reactions": [
                    {
                        "text": "The cavernous resonance of Arda Marred booms through Tol-in-Gaurhoth until blood runs from the captives' ears. Finrod's song shatters in mid-air; stripped naked of light and steel, the twelve are hurled into the dark pit for Draugluin's pack.",
                        "next": "enc_117",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.45, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.12),
                            ("pGothmog_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Your void-chord cracks the blackened plinths and drives the Elf-lord to his knees, yet even through ringing silence his eyes lock fiercely upon the chains waiting below — swearing an inner vow to spend his last life shielding the mortal.",
                        "next": "enc_118",
                        "des": ("FairForm_Terror", -0.45, "Autonomy_Fealty", 0.35, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pLuthien_Mercy", 0.10),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Calling so deeply upon Morgoth's raw, tearing dissonance scorches the clean Aulëan edges of your own voice, leaving a bitter taste of sulfur and cracked slag upon your tongue even as the twelve shattered, unmasked prisoners vanish silently beneath the iron pit-grate.",
                        "next": "enc_117",
                        "des": ("Order_Chaos", -0.40, "pMelkor_Fealty", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Order_Chaos", -0.08),
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_114",
        "title": "The Song of Wizardry — Blood on the White Swans of Alqualondë",
        "acceptability": make_gate_and(
            "Guile_Candor", "Greater Than or Equal To", -0.98,
            "Morgoth_Echo", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "Still Finrod Felagund refuses to break. Gathering the last bright embers of Valinor "
            "inside his chest, he turns his song westward across the Sundering Seas: he sings of "
            "free birds wheeling over Nargothrond, of silver starlight spilling across the foam-white "
            "havens of Eldamar, of pearls gleaming upon unstained sand where no shadow ever walked. "
            "Instantly your merciless ear finds the hairline crack inside every exiled Noldo's soul. "
            "You wrench his melody downward with a freezing surge of black salt-wind — singing of "
            "the Kinslaying at Alqualondë, of white swan-ships blazing crimson, of Noldorin blades "
            "hacking down kin beside the lamps while the sea wailed red beneath the stars. The "
            "hall fills with phantom smoke and the screams of drowning mariners."
        ),
        "options": [
            {
                "text": "Drive the crimson vision of the Kinslaying straight into Finrod's heart until the white shores turn to gore and ash.",
                "reactions": [
                    {
                        "text": "Your pitiless verse turns Eldamar's bright lamps to funeral pyres. Finrod cries out once as the sea-wail drowns his breath and drops senseless to the flagstones — yet even defeated, he carries an unbroken spark of devotion down into the iron chains.",
                        "next": "enc_118",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.45, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pFeanor_Craft", -0.10),
                            ("pFinrod_Craft", -0.08),
                        ],
                    },
                    {
                        "text": "The terrible truth inside your stanza — that no dark lord forced Fëanor's swords at Alqualondë — shatters every veil in the hall. Finrod falls silent, and far south along the river-mist a strange answering melody begins to approach your bridge.",
                        "next": "enc_119",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.06, ("FairForm_Terror", -0.10, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pGaladriel_Guile", 0.10),
                            ("pLuthien_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Watching a noble prince of Finarfin's house crumble pale and breathless beneath the blood-guilt of his own cousins' oath fills you with grim, austere satisfaction: ruinous chaos is never merely Angband's weapon, for it rots quietly inside every proud, ungoverned Elf-lord who spurns supreme order.",
                        "next": "enc_118",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.08),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Mock the cursed Oath of Fëanor and the Kinslayers' folly, turning Noldorin pride into a knife against its own throat.",
                "reactions": [
                    {
                        "text": "Your razor-sharp scorn lays bare every hypocrisy of the Exiles who fled Valinor crying freedom only to spill brothers' blood for three stones. Finrod's voice snaps under the bitter weight, leaving the tower hushed — until clear singing rings outside by the bridge.",
                        "next": "enc_119",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("pFeanor_Craft", -0.10),
                            ("pThingol_Guile", 0.10),
                            ("p2Melian_Thingol_Feanor", 0.10),
                        ],
                    },
                    {
                        "text": "Though Finrod himself never lifted steel at Alqualondë, your venom wounds the grief he has borne across the Helcaraxë for centuries. He falls bleeding from the lips while his ten warriors close around their mortal charge in silent defiance.",
                        "next": "enc_118",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pFinrod_Craft", -0.08),
                            ("pGaladriel_Guile", 0.12),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Your stinging indictment of the Kinslayers echoes far beyond the smoky hall; even your iron-collared wolves fall uneasily quiet as the unmasked captives are dragged downward — while an uncanny silver chill drifting off the river warns you that Thingol's own house already approaches Sirion.",
                        "next": "enc_119",
                        "des": ("pMelian_Order", 0.40, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pMelian_Order", 0.10),
                            ("pThingol_Guile", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Hold the burning swan-ships suspended in terrible slowness, studying which silent captive cracks first beneath the weight of Aman's sorrow.",
                "reactions": [
                    {
                        "text": "Not one of the eleven Noldor shifts his gaze away from the mortal Man in their midst, though tears cut silver tracks through their soot-stained cheeks. Finrod collapses last, shielding his friend with his own fallen body before the chains close.",
                        "next": "enc_118",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pFinrod_Craft", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Studying their silent endurance beneath the phantom flames of Alqualondë teaches you a sobering lesson about Elven oaths — yet delays your final interrogation just long enough for a slender twilight shadow and a huge white Valinorean hound to reach the far end of your river-bridge.",
                        "next": "enc_119",
                        "des": ("pLuthien_Mercy", 0.40, "FairForm_Terror", 0.35, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("pLuthien_Mercy", -0.08),
                            ("pMelian_Fair", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Only the rugged mortal stares straight back into your blazing eyes without flinching at Valinor's ghosts — because he has never seen Aman and fears nothing save failing the maid who sent him. You mark him closely before locking the pit.",
                        "next": "enc_118",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pThingol_Guile", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Sing the ruin of Alqualondë with devastating, mournful pity — grieving how unbound Noldorin wills tore Valinor's peace apart without Angband's help.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.15, "FairForm_Terror", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("p2Finrod_Melian_Sauron", "Greater Than or Equal To", -0.30, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "That sorrowful silver cadence cuts ten times deeper than crude mockery, for Finrod hears inside your voice a fallen spirit who genuinely mourns broken order. Overwhelmed, he falls silent without hatred — as a brighter Maia-blood song answers from the river-bridge.",
                        "next": "enc_119",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.40, 0.10, ("Domination_Mercy", -0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("pFinrod_Craft", 0.10),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Even as you use genuine sorrow as an instrument of triumph, your own voice trembles half a shade remembering the unstained seas of Aman. Finrod hears the tremor and sinks broken to the floor, clutching his silent vow.",
                        "next": "enc_118",
                        "des": ("Domination_Mercy", -0.45, "pAule_Mercy", -0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("pMelian_Fair", 0.08),
                        ],
                    },
                    {
                        "text": "Your sorrowful lament convinces even the watching shadow-spirits of the hall that only one unified, unbreakable iron law could ever save the divided Eldar from their own bloody pride — a smooth doctrine you will one day dress in silver smiles beneath the fair name Annatar.",
                        "next": "enc_119",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_115",
        "title": "Finrod Felagund Falls Silent — Stripping the Disguise",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.98,
            "Craft_Sorcery", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "The black tide of your final stanza breaks clean over Finrod Felagund. His clear "
            "voice snaps like an overstretched harp-string; he staggers backward and falls senseless "
            "before your obsidian dais. Instantly the Noldorin glamour dissolves across the entire "
            "company like rime before a forge-blast. Jagged Orc-masks, curved fangs, and grimy pelts "
            "wither into wisps of grey ash, exposing eleven tall, golden-and-dark-haired Elves of "
            "high bearing standing bareheaded in your hall, alongside one gaunt, weather-beaten "
            "mortal Man wearing no crown yet gripping a strange silver ring twined like twin serpents "
            "with emerald eyes. You know at a glance that the fallen lord is a Noldo of mighty power, "
            "yet neither their true names nor the errand that drew them northward have passed their "
            "sealed lips."
        ),
        "options": [
            {
                "text": "Strip every blade and cloak from their backs and cast all twelve into the dark pit so terror and hunger pry open their secret.",
                "reactions": [
                    {
                        "text": "Iron shackles bite into bright Eldarin wrists as your guards drag the silent king and his ten faithful warriors down beneath the roaring river. Leave them blind in the wet stone dark; when the wolves descend one night at a time, someone will speak.",
                        "next": "enc_117",
                        "des": ("Domination_Mercy", 0.50, "FairForm_Terror", -0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pLuthien_Mercy", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "You gather their discarded Noldorin steel and inspect every silver cloak-buckle for the hidden sigil of Nargothrond while the heavy pit-grate locks overhead. Patience is an architect's sharpest virtue: break their solidarity link by bloody link each night until the mortal's desperate errand spills out.",
                        "next": "enc_117",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("pFinrod_Craft", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even as the last silent Noldorin prisoner disappears down the wet basalt shaft behind your guards, a strange chill wind sweeps through the high river-casement — carrying a faint, piercing silver note from the western banks that makes every werewolf on the bridge whine uneasily.",
                        "next": "enc_119",
                        "des": ("pMelian_Fair", 0.40, "pLuthien_Mercy", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Fair", 0.08),
                            ("pLuthien_Mercy", -0.08),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Lift the fallen Elf-lord's chin by his bright hair and probe his stunned mind directly for the mortal's name and errand.",
                "reactions": [
                    {
                        "text": "Deep behind Finrod's closed lids you catch flashing shards — the caves of Nargothrond, a maiden dancing under hemlock beneath the stars, and a blinding spark of Silmaril-fire — before his waking will slams shut like mithril gates, just as distant singing rises on the bridge.",
                        "next": "enc_119",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", -0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pFinrod_Craft", 0.08),
                            ("pThingol_Guile", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "His unconscious spirit resists your mind-probe with uncanny serenity, yielding no name even in swoon. Irritated by such stubborn craft, you fling him down beside his ten warriors in the sunless pit to let Draugluin's pack test his loyalty.",
                        "next": "enc_117",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pFinrod_Craft", 0.08),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Through the jagged edge of his fading consciousness you recognize the unmistakable bright signature of Melian's own Maia-kin moving rapidly northward along the foaming banks of Sirion. Dropping Finrod back into your guards' iron grip, you stride swiftly outward toward the moonlit river-balcony.",
                        "next": "enc_119",
                        "des": ("pMelian_Order", 0.45, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pMelian_Order", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Examine the twin-serpent silver ring upon the mortal's bruised finger without tipping your hand, reading the Valinorean smith-mark inside its band.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.25, "Guile_Candor", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.25, "pThingol_Guile", "Greater Than or Equal To", -0.30),
                "reactions": [
                    {
                        "text": "Valinor's unmistakable gold-and-emerald handiwork! That ring is an oath-token forged in Aman by Finarfin's house — meaning this silent fallen lord is none other than King Finrod Felagund himself! Keeping that priceless deduction secret from Angband, you lock them below.",
                        "next": "enc_117",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.10, ("Autonomy_Fealty", 0.20, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pFinrod_Craft", 0.10),
                            ("pMelkor_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Recognizing the twin-serpent Ring of Barahir tells you instantly that the scarred mortal is Beren — the very ragged outlaw King Thingol sent after Morgoth's Silmaril! Yet before you can savor that priceless leverage, a clear, piercing Maia-voice rings across the western river-bridge.",
                        "next": "enc_119",
                        "des": ("Guile_Candor", 0.45, "pThingol_Guile", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pThingol_Guile", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Melian_Thingol_Feanor", 0.08),
                        ],
                    },
                    {
                        "text": "Studying how one small emerald-eyed circlet of wrought silver could bind an Elven king's entire crown and life to a ragged mortal outlaw plants a cold, gleaming seed deep inside your smith's imagination: sovereign oaths anchored inside forged metal outlast walls, wolves, and armies alike.",
                        "next": "enc_117",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Set your bare palm against Finrod's fallen brow and hum the lost Aulëan keystone-cadence he once sang when raising this very tower.",
                "secret": True,
                "vis": make_metric_gate("Craft_Sorcery", 0.20, "FairForm_Terror", 0.15, 1.25, "pFinrod_Craft", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.25, "Domination_Mercy", "Less Than or Equal To", 0.60),
                "reactions": [
                    {
                        "text": "Beneath your hushed harmonic, the blackened walls of Tol-in-Gaurhoth shiver and briefly show the pale white ashlar of Minas Tirith as Finrod built it. His grey eyes open in quiet astonishment — two craftsmen of Aman meeting outside time in a hidden crucible of unspoken kinship.",
                        "next": "page_secret_07",
                        "des": ("Craft_Sorcery", 0.50, "pFinrod_Craft", 0.45, 0.14, ("Domination_Mercy", -0.10, -0.35)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pFinrod_Craft", 0.14),
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "The ancient Aulëan masonry-chord rings clean through blackened stone and living bone alike, arresting every snarling wolf in breathless wonder while the smoky vaulted hall opens outward into a suspended secret parley between Mairon the Admirable and the fallen King of Nargothrond.",
                        "next": "page_secret_07",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.12),
                            ("pAule_Craft", 0.10),
                            ("pAule_Mercy", -0.10),
                        ],
                    },
                    {
                        "text": "A sudden ragged surge of dying wolf-howls from the outer river-bridge shatters the luminous silver overtone before Finrod can answer your chord, snapping the tower harshly back to soot, mist, and cold iron as a clear Valinorean voice rings across the foaming Sirion.",
                        "next": "enc_119",
                        "des": ("Autonomy_Fealty", 0.45, "Morgoth_Echo", 0.35, -0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pFinrod_Craft", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_116",
        "title": "The Dark Pit Beneath the Watchtower",
        "acceptability": make_gate_and(
            "Domination_Mercy", "Greater Than or Equal To", -0.98,
            "Morgoth_Echo", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "Deep beneath the rushing foundations of Tol-in-Gaurhoth lies the blind basalt well "
            "you hollowed below Finrod's old white vaults — cold as Angband's deepest ice-galleries, "
            "sweating black river-seepage down every unmortared seam, and sealed overhead by a heavy "
            "iron-toothed grate. Chained shoulder to shoulder in impenetrable dark sit the twelve "
            "stripped captives: eleven tall Noldorin warriors keeping steadfast watch around their "
            "bruised, silent king, and one gaunt mortal Man breathing fast against the freezing stone "
            "beside him. Though they exchange hushed words of comfort in the grey tongue of Doriath, "
            "not one prisoner betrays a true name or whispers of the Silmaril. From your hidden "
            "listening-gallery overhead, you weigh every quiet breath while Draugluin scrapes his "
            "heavy claws impatiently against the outer sluice-door, hungry for his nightly toll."
        ),
        "options": [
            {
                "text": "Raise the iron sluice-gate and loose a gaunt hunting-wolf into the blind pit to tear their loyalty apart.",
                "reactions": [
                    {
                        "text": "Twin green coals burn in the wet dark as your beast pads down the steps and lunges straight for the mortal's throat — only for the chained Elven king to blaze with sudden, terrifying power and snap his iron fetters bare-handed!",
                        "next": "enc_118",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("pLuthien_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Before your hunting-wolf can finish its kill inside the pit, a sudden clamor erupts across the outer river-bridge! You dispatch Draugluin himself into the moonlight — only to hear the terrible baying of a Valinorean hound answering from the mist.",
                        "next": "enc_120",
                        "des": ("Morgoth_Echo", 0.45, "pUngoliant_Anchor", 0.35, 0.06, ("Order_Chaos", 0.0, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pUngoliant_Anchor", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pGothmog_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Your clinical calculation expects freezing dark and snapping fangs to turn sworn brother against brother inside the pitch-black river-well — yet to your stark astonishment, the chained Elven king snaps his fetters and hurls himself unarmed upon the wolf to shield the mortal with his own bleeding ribs.",
                        "next": "enc_118",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("pAule_Mercy", 0.08),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Speak gently down the basalt chimney yourself, offering sunlight and safe road to whichever prisoner names their captain and errand.",
                "reactions": [
                    {
                        "text": "Your cool, velvet persuasion curls through the damp darkness like warm lantern-light — and meets absolute, unyielding silence from all twelve throats. Moments later, when a wolf slips through the grate, the Elven king shatters his chains in sheer defiance.",
                        "next": "enc_118",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pFinrod_Craft", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Only the gaunt mortal answers your silky offer of sunlight and mercy with a hoarse, bitter laugh from the wet gloom — before a frantic iron horn-blast from the outer gatehouse shatters the stillness: Draugluin himself has charged out across the bridge against an unseen intruder.",
                        "next": "enc_120",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pThingol_Guile", 0.08),
                            ("pMelian_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Hearing eleven sworn Noldorin followers choose blind, fang-torn death rather than sell their bruised king for sunlight stirs an unexpected, unwelcome pang inside your austere chest — a tremor swiftly silenced as heavy iron chains snap with a blinding flash in the dark pit below.",
                        "next": "enc_118",
                        "des": ("Domination_Mercy", -0.45, "pAule_Mercy", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pFinrod_Craft", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Bind a hollow listening-wraith into the wet pit-stones to drain every whispered vow straight into your tower-ledger.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.40, "Domination_Mercy", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.20, "pMelkor_Order", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Your pale, patient wraith-craft drinks every hushed syllable straight from the dripping granite walls — catching the guarded names of Nargothrond and King Thingol's daughter just moments before the heavy iron gate crashes inward above and Draugluin crawls back bleeding across your floor from the moonlit bridge!",
                        "next": "enc_120",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "The pale listening-phantom shrieks once and scatters into blinding sparks of silver fire when Finrod Felagund unleashes the last radiant reserve of his Valinorean strength against his forged fetters — tearing open both your iron chains and your carefully layered necromancy from below!",
                        "next": "enc_118",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pFinrod_Craft", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Even as the pale wraith-echo dissolves in river-damp, it carries upward the chilling whisper of a huge white Valinorean hound hunting cleanly across the mist-bridge — drawing you swiftly back up to your obsidian hall just as ancient Draugluin drags himself dying across the threshold.",
                        "next": "enc_120",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_117",
        "title": "Night by Night — Feeding the Werewolf in the Dark",
        "acceptability": make_gate_and(
            "Domination_Mercy", "Greater Than or Equal To", -0.98,
            "Order_Chaos", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "Ten black nights have crawled past above the foaming Sirion, and ten times the iron "
            "grate has ground open over the dark pit beneath Tol-in-Gaurhoth. Each night a gaunt "
            "werewolf dropped silently down the slick basalt steps; each night two pale green eyes "
            "burned in the wet dark, and one Noldorin warrior died without crying a single name "
            "aloud. Even Edrahil, staunchest captain of Nargothrond's guard, met the fangs with "
            "sealed lips. High in your lantern-chamber, cold fury edges your austere patience: "
            "ten noble Elves have perished to shield two ragged survivors still chained against "
            "the dripping stone. Outside in the mist, the outer packs are falling eerily silent "
            "along the river-bridge as a piercing, silver-threaded song begins to test your outer "
            "wards. Two shadows remain below; a greater trial approaches without."
        ),
        "options": [
            {
                "text": "End the slow attrition tonight: drive your fiercest wolf onto the mortal while you prepare your own wolf-shape for whatever walks the bridge.",
                "reactions": [
                    {
                        "text": "A sharp, blazing crash rings up from the pit as Finrod shatters his chains and slays your beast with bare hands before dying at Beren's side — while out on the bridge Huan slaughters your pack, forcing you to assume the colossal shape of the greatest wolf ever born.",
                        "next": "enc_121",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pFinrod_Craft", -0.08),
                            ("pLuthien_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "The double storm breaks in a single lethal hour: Finrod dies breaking your pit-ward while Lúthien and the Hound of Valinor shatter your bridge-packs, drawing you headlong onto the moonlit stones where Huan's iron jaws wait for your throat.",
                        "next": "enc_122",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.35, 0.06, ("Order_Chaos", -0.10, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pGothmog_Terror", -0.08),
                            ("pMelkor_Order", -0.08),
                        ],
                    },
                    {
                        "text": "You refuse to spend one more drop of patience on silent captives when prophecy itself knocks at your outer gate. Casting off iron mail, you summon shadow and sinew to meet Oromë's white hound in primal fang and fury.",
                        "next": "enc_121",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", -0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stay the wolf one hour and descend to the iron grate yourself, demanding to see what oath outlasts ten nights of blood.",
                "reactions": [
                    {
                        "text": "Peering down through the dripping bars, you hear Finrod whisper calm farewell over his mortal friend even as your pack outside screams beneath Huan's jaws. Racing too late to the mist-bridge, you meet Lúthien's terrible cloak and the Hound's iron throat-hold.",
                        "next": "enc_122",
                        "des": ("FairForm_Terror", 0.45, "pFinrod_Craft", 0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("pFinrod_Craft", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Seeing an Elven king starve willingly in filth to guard one nameless Man offends every cold equation you ever learned — yet the sudden crash of Draugluin's death-howl above leaves no breath for reflection as you shift into monstrous wolf-shape.",
                        "next": "enc_121",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pGaladriel_Guile", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "A sharp, unbidden memory — Aulë weeping in silent humility over seven newly carved stone children — catches your breath beside the dripping pit-rim, just moments before Lúthien's piercing silver song shatters the tower-quiet and draws you straight into Huan's ambush upon the moonlit bridge.",
                        "next": "enc_122",
                        "des": ("Domination_Mercy", -0.45, "pAule_Mercy", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pLuthien_Mercy", -0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Turn your entire attention to the river-bridge, committing Draugluin and every outer pack to crush the singer before dawn.",
                "reactions": [
                    {
                        "text": "Your wolves hurl themselves into the silver river-mist and vanish without a single victorious cry. When Draugluin himself fails against the white Valinorean hound, you rush into the melee only to fall blinded beneath Lúthien's dark cloak and Huan's crushing fangs.",
                        "next": "enc_122",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Order", -0.08),
                            ("FairForm_Terror", -0.08),
                            ("pLuthien_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Recognizing Melian's own luminous Doriath syntax inside the clear bridge-song, you rush boldly out beneath the arch to neutralize the Maia-daughter directly — yet Huan's terrifying Valinorean speed intercepts your half-formed counter-spell and locks unyielding white jaws tight around your shifting throat.",
                        "next": "enc_122",
                        "des": ("pMelian_Fair", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pMelian_Fair", 0.10),
                            ("pMelian_Order", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Hearing the dread whisper of Oromë's ancient prophecy carried through the dying wolf-howls on the river-mist, you recall every scattered shadow across Tol-in-Gaurhoth and pour all your furious Maia might into the colossal lupine shape destined to challenge Huan himself.",
                        "next": "enc_121",
                        "des": ("FairForm_Terror", -0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pGothmog_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Measure the breaking-threshold of ten nights' devotion in cold detachment, recording why fear alone fails to bend a sworn fëa.",
                "vis": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.20, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.50, "pLuthien_Mercy", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Pain breaks weak bodies, never sworn wills: a future sovereign must bind the heart itself through crafted vessels rather than mere dungeon-fangs! Your cold revelation ends abruptly as Huan bays outside, calling you to assume the supreme wolf-shape.",
                        "next": "enc_121",
                        "des": ("Order_Chaos", 0.50, "Ring_Anchor", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Your cold, clinical ledger of fear proves cruelly incomplete the instant Melian's daughter sets foot upon your river-bridge: steadfast love and clear Maia-blood song undo ten nights of systematic dread in three heartbeats, pinning your torn neck helpless beneath Huan's relentless teeth.",
                        "next": "enc_122",
                        "des": ("pLuthien_Mercy", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pLuthien_Mercy", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pGaladriel_Guile", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Noting with cold foresight how Finrod's death in your pit will echo bitterly down the ages to his watchful sister Galadriel in Doriath, you snap your black ledger shut and pour your fierce spirit into monstrous wolf-flesh to meet the Hound of Valinor head-on.",
                        "next": "enc_121",
                        "des": ("pGaladriel_Guile", 0.40, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pGaladriel_Guile", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_118",
        "title": "Finrod Breaks His Chains to Save Beren",
        "acceptability": make_gate_and(
            "Craft_Sorcery", "Greater Than or Equal To", -0.98,
            "Domination_Mercy", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "Down inside the flooded dark pit, your lean hunting-wolf gathers its haunches and "
            "leaps straight for the unprotected throat of Beren son of Barahir. In that breathless "
            "instant, something impossible tears straight through your iron enchantments. Spending "
            "the last luminous reserve of his Valinorean power, Finrod Felagund bursts his forged "
            "fetters with bare bleeding palms and hurls himself unarmed upon the raging beast! "
            "In pitch blackness, claw and bare fingers wrestle across the wet flagstones until the "
            "King of Nargothrond breaks the werewolf's neck — yet its venomous fangs have torn open "
            "his own breast. As Finrod lays his head down in the wet dark, whispering peace over "
            "Beren and fulfilling his ancient oath to Barahir in death, a clear Maia-blood voice "
            "rings outside upon the river-bridge."
        ),
        "options": [
            {
                "text": "Stride furiously to the moonlit battlements and take the colossal wolf-shape to crush whoever dared breach your outer packs.",
                "reactions": [
                    {
                        "text": "Finrod's dying triumph stings like white salt in your pride! You race upward as Draugluin's shattered roar dies upon the cobbles, casting away every gentler semblance to clothe your raging spirit in the greatest wolf-body ever walked beneath the stars.",
                        "next": "enc_121",
                        "des": ("FairForm_Terror", -0.50, "Domination_Mercy", 0.45, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pFinrod_Craft", -0.08),
                            ("pLuthien_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "No dead Elf-king and no singing maid shall strip Tol Sirion from your hand! Pouring fierce Angband sorcery into lengthening fang and iron sinew, you stalk out across the misty bridge to test Oromë's prophecy against your own jaws.",
                        "next": "enc_121",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.40, 0.06, ("Autonomy_Fealty", 0.15, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pGothmog_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Even as you surge furiously toward the moonlit upper ramparts, Lúthien's piercing Valinorean spell already begins to unravel your blackened mortar beneath your boots, driving you inexorably toward the bitter hour when you must surrender mastery of the entire island to save your living shell.",
                        "next": "enc_123",
                        "des": ("Order_Chaos", 0.45, "pLuthien_Mercy", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("pLuthien_Mercy", 0.08),
                            ("pMelkor_Order", -0.10),
                            ("FairForm_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Pause one silent heartbeat above the pit-grate, acknowledging that Finrod broke your dark design by choosing to die free.",
                "reactions": [
                    {
                        "text": "Down in the flooded dark, the builder of Minas Tirith lies smiling at peace beside the ragged mortal he saved — undefeated by your fangs or your song. When Lúthien's demand shakes the island moments later, you already sense this blackened tower is doomed.",
                        "next": "enc_123",
                        "des": ("Domination_Mercy", -0.45, "pFinrod_Craft", 0.45, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pFinrod_Craft", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "That quiet moment of stark clarity costs you the initiative on the bridge, yet teaches you a truth Gothmog would never comprehend: pure terror leaves loopholes for heroic sacrifice. Steeling your will, you shift into giant wolf-shape to salvage the siege.",
                        "next": "enc_121",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pGaladriel_Guile", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "As Finrod's clean, unbroken spirit passes westward over the foaming Sirion toward the Halls of Mandos, the ancient white Tirion-stonework beneath your boots seems to sigh and strain against your blackened mortar — heralding the imminent hour when Lúthien compels you to yield Tol-in-Gaurhoth.",
                        "next": "enc_123",
                        "des": ("FairForm_Terror", 0.45, "pMelian_Fair", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pMelian_Fair", 0.10),
                            ("pFinrod_Craft", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Draw the last flaring shimmer of Finrod's snapped iron-wards into your black staff before turning to confront the singer on the bridge.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.25, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.25, "pFinrod_Craft", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Silver sparks coil into your obsidian staff as you harvest the residue of an Elven king's final oath-breaking surge. Armed with that stolen resonance, you race onto the bridge and expand into the terrifying silhouette of the greatest wolf ever born.",
                        "next": "enc_121",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", -0.35, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pGaladriel_Guile", 0.12),
                        ],
                    },
                    {
                        "text": "The captured Valinorean echo burns cold against your palm like splintered starlight inside iron tongs, alerting your keen spirit that Lúthien Tinúviel has already shattered the outer bridge-gate and forced your blackened watchtower onto the ragged brink of total unbinding.",
                        "next": "enc_123",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pLuthien_Mercy", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Even harvesting a fallen Noldorin king's dying surge of power cannot cool the furious pride roaring through your veins; you hurl your blackened staff aside as coarse shadow-fur bristles down your lengthening spine and bound out onto the bridge to fulfill Huan's prophecy.",
                        "next": "enc_121",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_119",
        "title": "Singing at the River-Bridge — Lúthien Tinúviel and Huan",
        "acceptability": make_gate_and(
            "FairForm_Terror", "Greater Than or Equal To", -0.98,
            "Guile_Candor", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "Out upon the narrow moonlit bridge spanning the foaming Sirion stands a slender maid "
            "wrapped in dark star-spangled shadow and deep twilight blue — Lúthien Tinúviel, child "
            "of Thingol and Melian the Maia. Her clear, silver-piercing song slips effortlessly past "
            "every outer ward you raised around Tol-in-Gaurhoth, drawing a faint, grieving cry "
            "from the sole mortal survivor still breathing in the pit below. Beside her crouches "
            "a hound tall as a small horse, white-gray and unblinking: Huan, the Hound of Valinor, "
            "whose eyes shine with the cold, tireless light of Oromë's hunting-woods. From your "
            "blackened tower-arch you remember the doom whispered through Angband's deep halls — "
            "that Huan shall perish only by the jaws of the greatest wolf ever to walk the earth — "
            "and you weigh how to capture Melian's daughter for Morgoth's throne."
        ),
        "options": [
            {
                "text": "Send your wolves out across the narrow bridge one by one to bleed the Hound of Valinor before stepping down to seize Lúthien.",
                "reactions": [
                    {
                        "text": "Wolf after wolf charges through the moonlight, and Huan breaks every neck in terrible, silent efficiency until even Draugluin crawls dying from the stones. When you finally rush down in monster-shape, Lúthien's enchanted cloak blinds your eyes and Huan clamps iron jaws across your throat!",
                        "next": "enc_122",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pLuthien_Mercy", 0.10),
                            ("pMelkor_Order", -0.08),
                        ],
                    },
                    {
                        "text": "Watching Huan slaughter your finest packs across the moonlit cobbles without uttering a single bark freezes the blood of every lesser phantom inside your tower. When Lúthien's clear challenge shakes your cracked battlements, you realize brute beast-attrition has cost you the entire island fortress.",
                        "next": "enc_123",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.35, 0.06, ("Domination_Mercy", 0.15, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pGothmog_Order", -0.10),
                            ("p2Gothmog_Melkor_Sauron", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even as your howling packs tumble lifeless off the foaming river-arch, your sharp eye measures how Lúthien's enchanted hair-woven shadow shields Huan's nimble flanks — a lucid tactical insight gained half a breath too late to evade the white hound's blinding spring onto your own shifting neck.",
                        "next": "enc_122",
                        "des": ("Guile_Candor", 0.45, "pMelian_Order", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pMelian_Order", 0.08),
                            ("pLuthien_Mercy", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Step forth onto the shadowed portico in fair, regal form, offering Lúthien courtesy and parley to lure her inside your gate.",
                "reactions": [
                    {
                        "text": "Wearing silver-edged majesty that once charmed Valinor, you greet Melian's daughter with smooth eloquence — yet she sees straight through your fair mask to the dead wolves and the dark pit below. Her voice rises in shattering power, forcing the surrender of your island.",
                        "next": "enc_123",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pLuthien_Mercy", -0.08),
                            ("pMelian_Fair", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "The moment you step past the threshold-wards to extend your radiant hand, Lúthien sweeps her sleep-heavy cloak across your face and Huan leaps like white lightning — pinning your fair guise helpless upon the cobbles by the throat!",
                        "next": "enc_122",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pLuthien_Mercy", 0.08),
                            ("pMelian_Fair", 0.08),
                        ],
                    },
                    {
                        "text": "Recognizing her mother Melian's serene, unyielding ancient eyes burning inside Lúthien's fair face rattles your cold poise for one fatal breath; rather than see your embodied shell torn naked on the bridge-stones, you steel your proud throat to yield the doomed stone citadel.",
                        "next": "enc_123",
                        "des": ("Domination_Mercy", -0.45, "pMelian_Fair", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("pMelian_Fair", 0.10),
                            ("pLuthien_Mercy", -0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Loose a concentrated bolt of cold shadow-sorcery straight at Lúthien's singing throat while Draugluin charges the Hound.",
                "reactions": [
                    {
                        "text": "Lúthien's star-threaded mantle deflects your dark lance into harmless violet sparks while Huan tears Draugluin's throat open beside the bridge-pier! Charging forward in black wolf-fury, you plunge straight into the sleep-cloud of her cloak and Huan's vice-like jaws.",
                        "next": "enc_122",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.45, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pLuthien_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "Your bitter necromantic lance chills the swirling bridge-mist to jagged black rime, yet Huan drives straight through the freezing dark completely untouched and drags your own desperately shifting form down onto the wet paving-stones beneath Lúthien's cold, commanding gaze.",
                        "next": "enc_122",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Craft_Sorcery", -0.08),
                            ("pGothmog_Terror", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "The sudden silver back-rebound of Lúthien's half-Maia counter-song cracks the heavy obsidian keystone high above your blackened gatehouse, stripping away half the iron binding-runes anchoring your watchtower to Sirion's isle and hastening the humiliating hour of your forced surrender.",
                        "next": "enc_123",
                        "des": ("Order_Chaos", -0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Order_Chaos", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("pMelian_Order", -0.08),
                            ("pMelkor_Order", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave an intricate counter-melody echoing Melian's own Doriath cadence to lull Lúthien within reach of your gate-wards.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.25, "pMelian_Fair", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.20, "Order_Chaos", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "For three breathtaking bars, your stolen Doriath harmony arrests Lúthien mid-step in startled wonder — until Huan's deep bay breaks the trance and Lúthien turns your own shared Maia-syntax backward, unmaking your lordship over every blackened stone of the island.",
                        "next": "enc_123",
                        "des": ("pMelian_Fair", 0.50, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pMelian_Fair", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pLuthien_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Your subtle borrowed chord draws Lúthien two tempting paces closer across the moonlit stones, yet the instant you spring forward to bind her pale wrists, her sleep-weighted hair-veil blinds your blazing eyes and Huan's white fangs close like forged steel across your windpipe!",
                        "next": "enc_122",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pMelian_Order", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Hearing Melian's unmarred ancient harmony answered so fiercely by her half-Elven daughter leaves a sharp, lasting mark upon your sovereign intellect: song anchored in selfless love wields a terrifying structural power that your blackened iron fortresses have not yet learned how to unmake.",
                        "next": "enc_123",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("pLuthien_Mercy", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_120",
        "title": "Draugluin Crawls Back Dying to Your Feet",
        "acceptability": make_gate_and(
            "Morgoth_Echo", "Greater Than or Equal To", -0.98,
            "Autonomy_Fealty", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "Wolf after wolf raced out across the mist-drenched river-bridge, and wolf after wolf "
            "met silent, bone-cracking ruin. At last you loosed Draugluin himself — ancient sire "
            "and lord of all werewolves of Beleriand, terror of Dorthonion and Sirion's vale — "
            "sure that no quarry on Middle-earth could stand against his iron jaws. Long and "
            "savage was the roaring struggle upon the drenched arches. Now the heavy iron doors "
            "of your hall shudder inward, and Draugluin drags his torn, smoking carcass across "
            "the obsidian floor, painting your dais in steaming black ichor. Before his fierce "
            "yellow eyes glaze forever at your boots, the dying monster gasps three chilling "
            "words that alter every calculation in your mind: 'Huan is there!'"
        ),
        "options": [
            {
                "text": "Step across Draugluin's cooling corpse without hesitation and hurl yourself onto the bridge to seize Huan's prophecy by force.",
                "reactions": [
                    {
                        "text": "If Huan is fated to die only by the greatest wolf ever born, then you yourself shall become that doom! Casting off mail and mantle, you charge out in colossal beast-fury — only to be blinded by Lúthien's dark cloak and pinned beneath Huan's iron jaws!",
                        "next": "enc_122",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.45, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pLuthien_Mercy", 0.10),
                            ("pGothmog_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Blind, blazing pride drives your monstrous stride straight across the wet bridge-pier before testing Lúthien's silver wards. Her sleep-laden dark cloak whips across your eyes for one lethal heartbeat, giving the tireless Hound of Valinor the exact opening to clamp your throat.",
                        "next": "enc_122",
                        "des": ("Morgoth_Echo", 0.45, "Guile_Candor", -0.35, 0.06, ("Order_Chaos", -0.15, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Guile_Candor", -0.08),
                            ("FairForm_Terror", -0.10),
                            ("Order_Chaos", -0.08),
                            ("pMelkor_Order", -0.08),
                        ],
                    },
                    {
                        "text": "Even your furious counter-charge across the blood-slick cobbles cannot arrest the deep structural tremor racing up Tol-in-Gaurhoth's blackened pillars as Lúthien's Valinorean counter-song takes hold — driving you swiftly from bloody combat toward the bitter necessity of surrendering mastery of the island.",
                        "next": "enc_123",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pMelkor_Fealty", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Pause over Draugluin's dying warning and calculate coldly whether fighting Oromë's hound in beast-shape is triumph or snare.",
                "reactions": [
                    {
                        "text": "Prophecies forged in Valinor rarely break cleanly for servants of Angband. Measuring Lúthien's silver wards from the archway, you realize the tower is already lost — better to surrender stone and preserve your intact Maia spirit than risk disembodiment before Morgoth's wrath.",
                        "next": "enc_123",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", -0.06),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your cold, measuring prudence nearly spares you the outer bridge-trap, yet Huan bounds silently through the shattered iron gate-arch before you can seal the inner vault, leaping clean past your crackling shadow-wards to lock white Valinorean fangs unbreakably upon your neck!",
                        "next": "enc_122",
                        "des": ("FairForm_Terror", 0.40, "pMelian_Order", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.10),
                            ("pMelian_Order", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("pLuthien_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Seeing even ancient Draugluin, terror of all Beleriand, broken in mere minutes strips away every lingering illusion about Morgoth's crude Angband beasts. Turning outward with chilling architectural poise, you brace yourself to yield the doomed stone tower rather than die unbodied.",
                        "next": "enc_123",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pGlaurung_Autonomy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Siphon the last raging fell spirit out of Draugluin's cooling hide to arm your own metamorphosis with centuries of werewolf venom.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.40, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.20, "pUngoliant_Anchor", "Greater Than or Equal To", -0.30),
                "reactions": [
                    {
                        "text": "Black essence rises from Draugluin's carcass like smoke from quenched iron and pours into your bones, swelling your lupine stature to monstrous scale. Yet even fortified by the sire of wolves, Lúthien's sleep-cloak blinds you and Huan seizes your throat!",
                        "next": "enc_122",
                        "des": ("Ring_Anchor", 0.50, "Morgoth_Echo", 0.45, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.12),
                            ("pUngoliant_Anchor", 0.12),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Drawing the dying werewolf sire's fierce fell spirit into your own frame steadies your threatened fëa against utter scattering, lending you the cold, iron stamina needed to endure Huan's terrible throat-bite and buy your living survival by surrendering the island.",
                        "next": "enc_123",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("pUngoliant_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "The raw, feral wolf-hunger flooding your veins blurs your crisp Aulëan judgment for one lethal heartbeat out upon the mist-slick bridge — giving Lúthien's dark cloak and Huan's white Valinorean jaws the exact fraction of time needed to close unbreakably around your windpipe.",
                        "next": "enc_122",
                        "des": ("FairForm_Terror", -0.55, "Craft_Sorcery", -0.50, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Order_Chaos", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("pGothmog_Terror", -0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_121",
        "title": "Assuming the Shape of the Greatest Wolf Ever Born",
        "acceptability": make_gate_and(
            "FairForm_Terror", "Greater Than or Equal To", -0.98,
            "Autonomy_Fealty", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "Remembering the doom spoken in Aman — that Huan shall fall only to the greatest wolf "
            "that ever walked the earth — you cast aside fair shape, iron mail, and courtly guile "
            "alike. Your bones snap and lengthen with a thunderous crack; shadow pours into corded "
            "muscle and jagged fang; twin embers of Angband ignite behind your brow as you bound "
            "forth onto the moonlit bridge in the form of a werewolf more colossal and terrible "
            "than Draugluin or any beast before or after. So dreadful is your rushing silhouette "
            "that even Huan of Valinor springs aside in sudden awe — yet Lúthien Tinúviel does "
            "not flinch! Stepping straight across your path, the daughter of Melian sweeps her "
            "enchanted dark cloak across your blazing eyes, flooding your mind with sudden "
            "drowsy shadow as Huan recovers and leaps."
        ),
        "options": [
            {
                "text": "Tear blindly through Lúthien's sleep-weighted cloak and lunge straight for Huan's throat to fulfill the doom by raw ferocity.",
                "reactions": [
                    {
                        "text": "You stumble half a stride through the dizzying dark weave — and in that heartbeat Huan's white jaws clamp fast upon your throat! Straining against disembodiment as blood smokes across the bridge, you yield lordship of the island to escape intact.",
                        "next": "enc_123",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.45, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pLuthien_Mercy", 0.10),
                            ("pMelkor_Order", -0.08),
                        ],
                    },
                    {
                        "text": "Not even Maia fury can outrun Valinorean fate once Melian's magic blinds your rushing lunge! Forced bleeding onto your haunches beneath Huan's jaws and Lúthien's stern ultimatum, you yield mastery of the blackened tower and burst skyward in vampire-shape toward the dark pines of Taur-nu-Fuin.",
                        "next": "enc_124",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.40, 0.06, ("Order_Chaos", -0.10, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("pGothmog_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Even pinned breathless under Huan's crushing Valinorean weight with black blood steaming across the cobbles, you refuse to crawl back naked and ridiculed to Morgoth's iron throne; choking out the scorching unbinding words, you surrender Tol-in-Gaurhoth to buy your intact living escape.",
                        "next": "enc_123",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Shift violently mid-leap from wolf to coiling serpent to monstrous phantom, fighting to wrench your neck free of Huan's iron jaws.",
                "reactions": [
                    {
                        "text": "Wolf, viper, blazing shadow-lord, and back again — yet no shape you twist into shakes Huan's Valinorean grip! Bleeding black vapor onto the moonlit cobbles, you yield mastery of the island and tear loose in winged vampire-flight into Taur-nu-Fuin.",
                        "next": "enc_124",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", -0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Shifting furiously through six monstrous shapes in three frantic heartbeats prevents Huan from severing your life-cord outright, winning you the narrow, ragged breath needed to hear Lúthien's stern ultimatum and surrender Tol-in-Gaurhoth's blackened stones rather than forfeit your embodied spirit.",
                        "next": "enc_123",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pLuthien_Mercy", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "The humiliating failure of every wolf, serpent, and phantom guise burns like white-hot brand-iron deep into your memory as broad leathern bat-wings finally tear free of Huan's jaws and bear your dripping throat eastward into the shadowed pines of Dorthonion.",
                        "next": "enc_124",
                        "des": ("FairForm_Terror", -0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("pGothmog_Order", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Focus every ounce of Maia will into your voice to cast off Lúthien's sleep-weave before Huan can lock your throat.",
                "reactions": [
                    {
                        "text": "Your disciplined Maia willpower slices cleanly halfway through Melian's drowsy dark weave, saving your lucid mind from total stupor — yet Huan's white jaws still seize your bloodied shoulder and drag you down onto the stones until Lúthien compels you to yield mastery of Tol-in-Gaurhoth.",
                        "next": "enc_123",
                        "des": ("Order_Chaos", 0.50, "FairForm_Terror", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pMelian_Order", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Keeping clear, unbroken consciousness inside the choking shadow of Lúthien's cloak allows you to gauge the exact instant to surrender cleanly on calculated terms — forfeiting the blackened watchtower while preserving every ounce of your sovereign cunning intact for future Ages.",
                        "next": "enc_123",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pLuthien_Mercy", -0.08),
                            ("p2Finrod_Melian_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Breaking free of Lúthien's sleep-spell just in time to feel Huan's white fangs tear deep through your iron mantle, you yield the island's keys in one scorching breath and snap aloft in bleeding vampire-form toward the nightshade pines of Taur-nu-Fuin.",
                        "next": "enc_124",
                        "des": ("Autonomy_Fealty", 0.45, "pMelian_Fair", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pUngoliant_Anchor", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Anchor your fëa tightly against scattering so that even if your wolf-flesh breaks, your mastery will not dissolve back to Angband.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.20, "FairForm_Terror", "Less Than or Equal To", 0.50),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.25, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Drawing your entire spirit inward like molten gold into a sealed crucible keeps Huan's bite from stripping you naked. Yielding the tower's barren stones, you erupt into winged vampire-shape and cleave eastward into Taur-nu-Fuin with your core power intact.",
                        "next": "enc_124",
                        "des": ("Ring_Anchor", 0.50, "Autonomy_Fealty", 0.45, 0.10, ("Craft_Sorcery", 0.20, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pUngoliant_Anchor", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Even pinned beneath Huan's lethal throat-hold upon the moonlit cobbles, your tightly bound inward anchor refuses to fracture — granting you icy, unshaken composure as you surrender the stone keys of Tol-in-Gaurhoth to Melian's daughter rather than face Morgoth's mocking contempt unbodied.",
                        "next": "enc_123",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "The terrible vulnerability of mortal flesh — even giant werewolf flesh — burns a permanent vow into your mind as black wings carry you from the crumbling bridge: one day you will anchor your sovereignty in indestructible gold.",
                        "next": "enc_124",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_122",
        "title": "Huan's Jaws at Your Throat — Lúthien's Ultimatum",
        "acceptability": make_gate_and(
            "Autonomy_Fealty", "Greater Than or Equal To", -0.98,
            "Guile_Candor", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "Lúthien's sleep-laden cloak crossed your eyes for one fatal heartbeat — and in that "
            "heartbeat Huan sprang. Though you writhe furiously from colossal wolf to coiling "
            "serpent, from monster to your own familiar blazing stature of terror, the Hound of "
            "Valinor never loosens his iron grip upon your throat. Dark blood smokes across the "
            "white bridge-stones; your embodied spirit strains at the razor edge of being stripped "
            "naked of flesh and driven shivering in disgrace before Morgoth's merciless laughter. "
            "Above you stands Lúthien Tinúviel, serene and terrible as her mother Melian in the "
            "moonlight. Her sentence leaves no crevice for pride: yield mastery of Tol-in-Gaurhoth "
            "into her hands this instant, or die unbodied and bear Angband's everlasting scorn."
        ),
        "options": [
            {
                "text": "Yield mastery of the tower with icy calculation, preserving your embodied power rather than returning naked to Morgoth's wrath.",
                "reactions": [
                    {
                        "text": "Stones can be raised again; a disembodied Maia crawling back to Angband becomes Gothmog's eternal joke! Speaking the words of unbinding, you feel Huan's fangs open as your blackened tower cracks — and burst skyward in vampire-shape toward Taur-nu-Fuin.",
                        "next": "enc_124",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("pLuthien_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Humiliation burns colder and deeper than Huan's Valinorean teeth as Lúthien's triumphant silver voice shatters Finrod's old watchtower into white rubble behind your back. Taking vast leathern bat-wings dripping dark gore, you flee east into Dorthonion's nightshade woods vowing never to be cornered again.",
                        "next": "enc_124",
                        "des": ("FairForm_Terror", -0.45, "Morgoth_Echo", 0.40, 0.06, ("Domination_Mercy", 0.10, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", -0.08),
                        ],
                    },
                    {
                        "text": "Surrendering a blackened fortress built solely on brute terror teaches your cold, calculating spirit its sharpest strategic lesson yet: enduring sovereign authority must never hang upon one vulnerable beast-throat, a harsh wisdom borne eastward as wide black wings carry you into Taur-nu-Fuin.",
                        "next": "enc_124",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pGlaurung_Autonomy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Choke out the words of surrender through clenched teeth while memorizing every line of Lúthien's craft and Melian's blood.",
                "reactions": [
                    {
                        "text": "You surrender the blackened island's iron keys without once pleading for Elven mercy, etching Lúthien's star-lit face and Huan's towering white silhouette forever inside your unforgiving memory. The exact instant Huan releases your torn throat, you tear aloft in bleeding vampire-shape toward Taur-nu-Fuin.",
                        "next": "enc_124",
                        "des": ("Domination_Mercy", 0.45, "pLuthien_Mercy", 0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pLuthien_Mercy", 0.12),
                            ("pMelian_Fair", -0.08),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Even with smoking dark blood pooling beneath your bruised cheek on the bridge-stones, your razor-sharp Maia intellect maps the exact Valinorean harmonic chord by which Lúthien unmakes your bound stonework — a priceless structural secret carried eastward through the night on iron-clawed wings.",
                        "next": "enc_124",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pMelian_Order", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "For one raw, unguarded instant on the wet cobbles, looking upward into the bright, unafraid mercy of Melian's half-Elven child strips away centuries of Angband scorn — before wounded pride slams shut again and drives your bloodied bat-form swiftly into the black pines.",
                        "next": "enc_124",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pLuthien_Mercy", -0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pAule_Mercy", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Surrender the blackened citadel cleanly while veiling your unbroken inner designs behind the convincing semblance of utter rout.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.20, "Order_Chaos", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("pLuthien_Mercy", "Greater Than or Equal To", -0.35, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Let Lúthien and Thingol's house believe Gorthaur broken forever! Yielding the stones with well-acted despair, you wait for Huan's jaws to part, shift instantly into a great dark vampire, and glide into Taur-nu-Fuin with your deepest plans unguessed.",
                        "next": "enc_124",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.45, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pLuthien_Mercy", -0.08),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Your poised, calculated surrender spares not only your embodied spirit from Morgoth's ridicule, but preserves the priceless hidden intelligence linking Beren's ragged quest straight to Angband's Iron Crown — sharp diplomatic leverage you carry eastward on bleeding wings toward the shadowed pines.",
                        "next": "enc_124",
                        "des": ("Order_Chaos", 0.45, "pThingol_Guile", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.12),
                            ("pThingol_Guile", 0.12),
                            ("pMelkor_Order", 0.08),
                            ("p2Melian_Thingol_Feanor", 0.08),
                        ],
                    },
                    {
                        "text": "Lúthien's bright star-lit gaze narrows half a shade as your vast vampire-shadow lifts dripping gore into the cold moonlight, sensing with her mother Melian's foresight that though she broke your blackened tower, she has not broken the calculating mind fleeing eastward into Dorthonion.",
                        "next": "enc_124",
                        "des": ("pMelian_Fair", 0.40, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pMelian_Fair", -0.08),
                            ("pUngoliant_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_123",
        "title": "Surrendering Mastery of the Isle of Werewolves",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.98,
            "Craft_Sorcery", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "The words of unbinding scorch your throat like molten slag as you yield mastery of "
            "Tol-in-Gaurhoth into Lúthien's hands. At her soft command, Huan releases your torn "
            "neck and steps back with cold Valinorean vigilance. Instantly Lúthien raises her "
            "clear silver voice and declares your spell over the island broken: with a deep, "
            "groaning roar, the blackened battlements you piled atop Finrod's white masonry split "
            "from turret to plinth. The iron bridge-gates twist off their hinges; the sunless pits "
            "crack open to clean starlight; pale Noldorin thralls stumble blinking out of the "
            "shattered dungeons while your howling mists dissolve off the Sirion forever. Every "
            "falling block strips another layer from your pride — yet your spirit remains whole, "
            "and dark wings wait within your shadow."
        ),
        "options": [
            {
                "text": "Cast off your bloodied shape before the falling spires finish burying the bridge, putting survival and future reckoning above pride.",
                "reactions": [
                    {
                        "text": "A wise architect never dies beneath a collapsing wall. Shedding your torn mantle in a burst of black mist, you assume the great winged shape of a vampire and beat eastward into Taur-nu-Fuin while Tol Sirion returns to white rubble below.",
                        "next": "enc_124",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pUngoliant_Anchor", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Let Morgoth rage upon his iron throne and Gothmog sneer inside Angband's smoking halls — you still wear intact living flesh and unbroken sovereign intellect, whereas every snarling wolf on the bridge lies dead! Broad black wings bear your dripping throat eastward toward Dorthonion's nightshade woods.",
                        "next": "enc_124",
                        "des": ("Autonomy_Fealty", 0.45, "p2Gothmog_Melkor_Sauron", 0.40, 0.06, ("FairForm_Terror", -0.15, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("pGothmog_Order", -0.08),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Before your wide bat-wings clear the dissolving river-mist above the white ruins of Tol Sirion, you glimpse Lúthien kneeling in quiet grief beside Finrod's newly uncovered burial-mound — leaving you with an icy, enduring appreciation of what love-forged defiance can undo in a single night.",
                        "next": "enc_124",
                        "des": ("pLuthien_Mercy", -0.40, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pLuthien_Mercy", -0.08),
                            ("pFinrod_Craft", 0.08),
                            ("FairForm_Terror", 0.06),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Cast one last scorching glare upon Lúthien as she unmakes your tower, swearing that no Valinorean blood will humble you again.",
                "reactions": [
                    {
                        "text": "Your blazing eyes sear a final vow across the crumbling courtyard before dark wings snap outward from your shoulders: never again shall Melian's kin or any Elven princess stand over Gorthaur! Dripping black gore, you vanish eastward into Taur-nu-Fuin.",
                        "next": "enc_124",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pLuthien_Mercy", 0.12),
                            ("pGaladriel_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Even as the blackened watchtower collapses with a thunderous sigh into Sirion's foaming spray, bitter humiliation sharpens your wounded resolve into tempered black iron. You lift swiftly skyward in clawed vampire-shape carrying a cold, venomous grudge that will outlive Beleriand itself.",
                        "next": "enc_124",
                        "des": ("FairForm_Terror", -0.45, "Craft_Sorcery", -0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "You mark the gaunt, freed mortal stumbling blinking into Lúthien's sheltering arms beneath the clean moonlight and smile grimly through bloodied fangs: if Beren son of Barahir truly rides north for Angband's Silmaril, Morgoth himself will soon share your bitter education in Melian's blood.",
                        "next": "enc_124",
                        "des": ("Guile_Candor", 0.45, "pThingol_Guile", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pThingol_Guile", 0.10),
                            ("pMelkor_Order", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Watch your blackened courses shatter back to Finrod's clean white ashlar in stark clarity — learning that fear-bound towers snap before true song.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.25, "FairForm_Terror", "Greater Than or Equal To", -0.35),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.25, "p2Finrod_Melian_Sauron", "Greater Than or Equal To", -0.30),
                "reactions": [
                    {
                        "text": "As your dark sorcery peels away and leaves Finrod's clean foundation humming intact beneath the moonlight, a breathtaking architectural truth hits you: what is built by fear unravels in one chorus; lasting dominion must be forged in beauty and deep craft! You take flight toward Taur-nu-Fuin transformed.",
                        "next": "enc_124",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pFinrod_Craft", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "The clean, total collapse of Tol-in-Gaurhoth strips away centuries of crude Angband beast-habits Morgoth taught you, awakening the older, subtler genius of Mairon the Admirable as your broad dark wings beat steadily eastward across the moonlit Sirion toward the sheltering eaves of Dorthonion.",
                        "next": "enc_124",
                        "des": ("FairForm_Terror", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Even while taking bleeding winged flight in stinging humiliation above the rushing river, you study the clean structural cleavage of your own falling masonry with an Aulëan smith's detached eye — storing away every fracture-line for Barad-dûr's unbreakable foundations an Age hence.",
                        "next": "enc_124",
                        "des": ("Ring_Anchor", 0.45, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_124",
        "title": "Flight in Vampire-Shape Into Taur-nu-Fuin",
        "acceptability": make_gate_and(
            "Autonomy_Fealty", "Greater Than or Equal To", -0.98,
            "Morgoth_Echo", "Greater Than or Equal To", -0.98,
        ),
        "prose": (
            "Bursting free of your ruined flesh in a torrent of black vapor, you take the vast "
            "leathern wings of a vampire like Thuringwethil's fell kin and cleave upward from the "
            "falling stones of Tol-in-Gaurhoth. Dark blood drips steadily from your torn throat "
            "across the black pine-crowns of Dorthonion as you flee eastward into Taur-nu-Fuin — "
            "the Forest under Nightshade — shrouding your wounded pride beneath choked boughs, "
            "blind spider-webs, and whispering phantoms. Far north beyond Anfauglith, Angband's "
            "volcanic chimneys roar with Morgoth's coming wrath, Gothmog's mocking scorn, and the "
            "rising golden heat of Glaurung's dragon-brood preparing for the Fifth Battle. You "
            "have lost the Isle of Werewolves, yet you have kept your spirit unbroken. Deep in "
            "the tangled dark, you choose what grim purpose will shape your return."
        ),
        "options": [
            {
                "text": "Vanish deep into Taur-nu-Fuin's silent darkness, nursing cold sovereignty while Morgoth turns to Glaurung and the coming Fifth Battle.",
                "reactions": [
                    {
                        "text": "Let Morgoth unleash his roaring dragons and Balrogs across Anfauglith without you! Beneath the choked pines of Taur-nu-Fuin, you mend your torn fëa in total secrecy — stepping clean outside Angband's frantic bloodlust as a new, colder phase of the First Age dawns.",
                        "next": "enc_125",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_09_nirnaeth_dragons"],
                        "deactivate_spools": ["spool_08_tol_in_gaurhoth"],
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.12),
                            ("pGlaurung_Autonomy", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your silence beneath the nightshade boughs breeds uneasy whispers in Angband: Gothmog sneers at your rout, yet Glaurung's bright reptilian eye watches the eastern pines, sensing a rival lieutenant who learns more from defeat than Balrogs learn from victory.",
                        "next": "enc_125",
                        "des": ("pGlaurung_Autonomy", 0.45, "Guile_Candor", 0.40, 0.06, ("Morgoth_Echo", 0.10, -0.25)),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_09_nirnaeth_dragons"],
                        "deactivate_spools": ["spool_08_tol_in_gaurhoth"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pGlaurung_Autonomy", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pUngoliant_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "In the breathless, spider-hung hush of the ancient pine-forest where no Angband wolf howls and no Balrog whip cracks, a thin, sobering thread of old Aulëan clarity returns to your bruised spirit before the distant iron dragon-drums summon Beleriand toward Nirnaeth Arnoediad.",
                        "next": "enc_125",
                        "des": ("Domination_Mercy", -0.45, "Morgoth_Echo", -0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_09_nirnaeth_dragons"],
                        "deactivate_spools": ["spool_08_tol_in_gaurhoth"],
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch silent shadow-couriers northward to Angband, turning your defeat into sharp intelligence on Lúthien, Huan, and the Silmaril-quest.",
                "reactions": [
                    {
                        "text": "Before Gothmog can twist your retreat into treason, your ciphered report reaches Morgoth's throne: Melian's daughter and a mortal outlaw ride straight toward Angband's iron gate! Even in defeat, your crisp intelligence keeps your place indispensable as the dragons wake.",
                        "next": "enc_125",
                        "des": ("Guile_Candor", 0.50, "pMelkor_Order", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_09_nirnaeth_dragons"],
                        "deactivate_spools": ["spool_08_tol_in_gaurhoth"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pMelkor_Order", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your ruthless, unsentimental candor regarding Huan's Valinorean strength and Finrod Felagund's death earns Morgoth's cold, grudging attention while turning Angband's volcanic fury outward toward the rising Union of Maedhros — opening the dread, ash-choked road toward the Battle of Unnumbered Tears.",
                        "next": "enc_125",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_09_nirnaeth_dragons"],
                        "deactivate_spools": ["spool_08_tol_in_gaurhoth"],
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("pGothmog_Order", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Yet even as your silent winged messenger glides northward through the smoke toward Thangorodrim's iron peaks, you deliberately withhold every subtle harmonic insight pried from Finrod and Lúthien's songs — hoarding the deepest laws of binding and craft strictly for your own coming reign.",
                        "next": "enc_125",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_09_nirnaeth_dragons"],
                        "deactivate_spools": ["spool_08_tol_in_gaurhoth"],
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pGlaurung_Autonomy", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Bind your bleeding fëa in austere iron discipline beneath the pines, vowing never again to hazard your whole power in bare beast-flesh.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.25, "Craft_Sorcery", "Greater Than or Equal To", -0.35),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.25, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Hanging motionless above the poisoned roots of Taur-nu-Fuin, you let the humiliating scar on your neck forge an unbreakable doctrine: never again rely on fang or wolf-pack; anchor your sovereign will inside crafted gold and disciplined intellect! Thus tempered, you face the coming war of dragons.",
                        "next": "enc_125",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.45, 0.10),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_09_nirnaeth_dragons"],
                        "deactivate_spools": ["spool_08_tol_in_gaurhoth"],
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Beneath the dripping black boughs of Taur-nu-Fuin, you shed the crude, howling terror-habits of Gorthaur alongside your shredded werewolf pelt — forging a sharper, subtler elegance of will that will quietly outmaneuver Gothmog, Glaurung, and every proud Elf-lord in the dragon-wars ahead.",
                        "next": "enc_125",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_09_nirnaeth_dragons"],
                        "deactivate_spools": ["spool_08_tol_in_gaurhoth"],
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Broad leathern wings fold quietly around a wounded Maia mind now twice as ruthless, twice as watchful, and ten times more patient; as Glaurung's golden dragon-fire lights the distant northern horizon, you step back onto Beleriand's vast chessboard strictly on your own terms.",
                        "next": "enc_125",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_09_nirnaeth_dragons"],
                        "deactivate_spools": ["spool_08_tol_in_gaurhoth"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pGlaurung_Autonomy", 0.10),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_08_encounters(start_index: int = 108) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_08_tol_in_gaurhoth",
        specs=SPOOL_08_SPECS,
        start_creation_index=start_index,
        act_num=8,
    )

