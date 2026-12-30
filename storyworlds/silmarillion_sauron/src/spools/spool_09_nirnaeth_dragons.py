#!/usr/bin/env python3
"""Spool 09 · Act IX · Nirnaeth Arnoediad & Shadow of Glaurung (enc_125 .. enc_139).
3-lane braided diamond DAG (depth 5-6, 15 scenes, 100% reachable from enc_125)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_09_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_125",
        "title": "Wounded Pride in the Pine-Dark of Taur-nu-Fuin",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "High amid the twisted black pines of Taur-nu-Fuin, you perch upon a frost-split crag "
            "wrapped in ragged vampire-wings, listening to dark ichor drip slowly onto grey highland "
            "lichen. The phantom burn of Huan's jaws still aches along your throat, and Lúthien's "
            "unbearable starlight lingers behind your eyes like ash. You yielded Tol-in-Gaurhoth "
            "rather than be cast naked before Morgoth's mocking court, and now pride and cold "
            "calculation alike forbid crawling northward before your hröa knits whole again. Yet "
            "even in exile, Beleriand's winds carry three urgent tremors through the pine-dark: "
            "rumors that Beren and Lúthien dared Angband's deepest throne, iron-banded ravens "
            "reporting Maedhros's rising war-league across the marches, and dust-clouds eastward "
            "where swarthy Easterling tribes cross the Blue Mountains seeking war or gold. From "
            "this shadowed eyrie, you choose where to cast your first restored thread."
        ),
        "options": [
            {
                "text": "Mend your torn hröa in cold Aulëan stillness and send ghost-moths northward to gauge Morgoth's fury over his vaults.",
                "reactions": [
                    {
                        "text": "Channeling disciplined smith-will through every severed sinew, you rebuild your tall silhouette without wasting a spark on self-pity. Your pale moths slip through Angband's ash-vents and return carrying astonishing tidings: Morgoth himself has bled beneath Lúthien's song, leaving his iron majesty far more vulnerable than your own.",
                        "next": "enc_126",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pMelkor_Order", 0.08),
                            ("pLuthien_Mercy", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "As the torn shadow heals beneath your ribs, your silence hardens into calculating detachment. Watching Angband's smoke columns surge in disordered wrath reassures you that Gothmog's bluster cannot conceal Morgoth's own sudden humiliation—giving you clean leverage when you next choose to speak north.",
                        "next": "enc_126",
                        "des": ("Guile_Candor", 0.45, "pMelkor_Fealty", 0.35, 0.06, ("Morgoth_Echo", 0.15, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Your scouts skirting Angband's outer pits catch sight of Maedhros's riders probing the northern plains long before Morgoth's watchmen wake. Sensing a wider war gathering across every valley of Beleriand, you turn your iron-ringed ravens toward the banners mustering along Himring's cold ridge.",
                        "next": "enc_127",
                        "des": ("pFeanor_Craft", 0.40, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("pFeanor_Craft", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pMelkor_Order", 0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Loose your iron-ringed spy-ravens over Himring and Hithlum to count the banners of Maedhros's gathering Union.",
                "reactions": [
                    {
                        "text": "Black wings scatter across the mist-choked peaks of Dorthonion, returning night after night with scratched brass tallies of spears, smithies, and supply-trains. While Angband broods over its bruised vanity, you quietly assemble the most exact strategic map of Beleriand's combined Elven armies ever drawn.",
                        "next": "enc_127",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pFeanor_Craft", 0.08),
                            ("pFingolfin_Terror", -0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Your ravens mark not merely spear-counts, but the bitter cracks beneath Elven heraldry: Menegroth's stony silence, Nargothrond's lingering grief for Finrod, and the fierce distrust trailing Fëanor's oath. A coalition stitched from wounded pride, you note coldly, breaks cleanly at a single pulled thread.",
                        "next": "enc_127",
                        "des": ("pThingol_Guile", 0.40, "p2Melian_Thingol_Feanor", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pThingol_Guile", 0.10),
                            ("p2Melian_Thingol_Feanor", 0.12),
                            ("pFinrod_Craft", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Tracing Maedhros's eastern flank reveals fresh wagon-ruts winding out of the Blue Mountains: swarthy, short-statured Men riding sturdy ponies under Bór and Ulfang. Recognizing mortal hunger far more pliant than Noldorin stubbornness, you glide eastward through the pine-mist toward their smoking campfires.",
                        "next": "enc_128",
                        "des": ("Domination_Mercy", 0.40, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pKhamul_Autonomy", 0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Descend in fair mortal guise toward the eastern passes to inspect the newly arrived Easterling chieftains firsthand.",
                "reactions": [
                    {
                        "text": "Shedding charred bat-wings for a travel-stained wool cloak and silver merchant's pin, you walk unhindered among the horse-herds of the newcomers. Unlike Edain sworn to Elven lords, Ulfang's sons measure every glittering Noldorin banner with jealous eyes—already dreaming of estates won without gratitude.",
                        "next": "enc_128",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pKhamul_Autonomy", 0.10),
                            ("Domination_Mercy", 0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Walking among brief-lived Men heals the sting of Tol-in-Gaurhoth faster than any balm. Where Huan and Lúthien wielded ancient Valarin grace, these rough chieftains hunger for salt, iron, and petty crowns—reminding you how effortlessly mortal ambition bends beneath a patient whisper.",
                        "next": "enc_128",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.35, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("pLuthien_Mercy", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Before you reach Ulfang's horse-lines, a panicked Orc-courier stumbles across the pass whispering that a mortal thief and an Elven maiden breached Angband's iron vault itself. Turning sharply back toward the northern haze, you decide to verify Morgoth's humiliation before negotiating a single bribe.",
                        "next": "enc_126",
                        "des": ("Morgoth_Echo", 0.40, "pMelkor_Order", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("pMelkor_Order", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pLuthien_Mercy", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Saturate the pine-roots of Taur-nu-Fuin with dark sorcery, binding Dorthonion's mist into a private listening-web.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.35, "Ring_Anchor", "Greater Than or Equal To", -0.35),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.25, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Black sap thickens beneath a hundred miles of pine bark, turning every sigh of wind into an echo inside your skull. Through that living web you feel Angband shudder under Morgoth's sudden roar of loss—proving that even without Tol-in-Gaurhoth, your sorcery still owns the shadows.",
                        "next": "enc_126",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pUngoliant_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "No ranger of Barahir's remnant and no scout of Maedhros crosses Dorthonion's southern ridge without brushing your trembling needle-webs. Their whispered passwords and supply tallies flow straight into your ear, turning exile in the pine-dark into an unmatched watchtower overlooking the whole Union.",
                        "next": "enc_127",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pMelian_Order", -0.08),
                        ],
                    },
                    {
                        "text": "Your creeping forest-dread drives every nervous Easterling sentry straight onto the southern trade-track where your silver-tongued emissaries wait beside warm braziers. Fear pushes the restless tribesmen out of the woods; courtesy awaits them in the valley—your favorite twin instruments working in clean concert.",
                        "next": "enc_128",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.35, 0.04, ("Order_Chaos", 0.20, -0.28)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("pGothmog_Terror", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_126",
        "title": "The Silmaril Cut From Morgoth's Iron Crown",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Through the glass-bright eyes of a pale bat clinging high beneath Angband's vaulted "
            "soot, you behold a spectacle none of Morgoth's captains dare speak aloud. The Great "
            "Enemy lies half-risen beside his shattered black throne, clawing at an empty smoking "
            "socket in his Iron Crown where Beren's knife pried loose a Silmaril while Lúthien's "
            "spell held the entire fortress asleep. The two remaining jewels scorch his bowed "
            "brow with merciless white fire. Out beyond the broken gate, Carcharoth's crazed "
            "howling fades southward with the swallowed star tearing his belly, while Gothmog "
            "whips terrified Orc-battalions into frantic disorder. A cold, dangerous clarity warms "
            "your chest: Morgoth is no invincible god—and Thingol of Doriath is about to clasp "
            "the very jewel that will poison the Noldor's fragile unity."
        ),
        "options": [
            {
                "text": "Send Morgoth a cool intelligence dispatch showing how Thingol's claim to the Silmaril will fracture the Elven lords.",
                "reactions": [
                    {
                        "text": "Your raven-borne slate reaches Angband without apology or plea, laying out with mathematical precision how Fëanor's Oath will turn Doriath and Nargothrond cold toward Maedhros's banners. Even through his blinding pain, Morgoth recognizes the sole strategist in his realm who still thinks clearly.",
                        "next": "enc_129",
                        "des": ("Order_Chaos", 0.45, "pMelkor_Order", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pMelkor_Fealty", -0.06),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Morgoth snarls at your detached tone—resenting that his whipped lieutenant dares lecture him from afar—yet still adopts your exact timetable for baiting the fractured Elven hosts onto Anfauglith. You recover strategic influence without once stepping inside reach of his iron grip.",
                        "next": "enc_129",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.35, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Reading your cold tally of Noldorin fractures, Gothmog furiously demands sole vanguard command to prove that Balrog iron settles wars faster than ink. Morgoth indulges his fire-captain's boast—setting Gothmog directly on a collision course with High King Fingon's bright western shields.",
                        "next": "enc_130",
                        "des": ("pGothmog_Order", 0.40, "p2Melkor_Gothmog_Sauron", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pGothmog_Order", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pFingolfin_Terror", -0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Whisper through shadowed vents into Gothmog's war-tents, goading the Balrog-lord to avenge Angband's shame in open duel.",
                "reactions": [
                    {
                        "text": "Your barbed rumors—hinting that Fingon's heralds already mock Angband's sleeping guards—ignite Gothmog's volcanic pride overnight. Roaring for his black axe and flame-host, the Lord of Balrogs vows to split the High King's helm on Anfauglith, spending his own demons while your assets stay untouched.",
                        "next": "enc_130",
                        "des": ("Guile_Candor", 0.50, "pGothmog_Terror", -0.35, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog suspects your unseen hand behind the goading whispers and swears aloud to drag you back in chains once Beleriand burns. Yet his very fury forces him straight onto the western killing-field against Fingon—exactly where an expendable rival belongs.",
                        "next": "enc_130",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.06, ("Autonomy_Fealty", 0.25, -0.30)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pGothmog_Terror", -0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Morgoth catches wind of the feud simmering between his two chief servants and coldly redirects Gothmog's rage into the wider ambush planned across Anfauglith. Even so, your nudge guarantees the coming battle opens with savage, unmeasured ferocity on every flank.",
                        "next": "enc_129",
                        "des": ("Morgoth_Echo", 0.45, "pMelkor_Fealty", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Fealty", -0.08),
                            ("pMelkor_Order", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Study the scorched socket in Morgoth's Iron Crown to understand why stolen light resists even a Vala's grasp.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.25, "Ring_Anchor", "Greater Than or Equal To", -0.30),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.25, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Observing how Fëanor's Silmarils blister Morgoth's palms crystallizes a golden theorem in your smith's mind: stolen light rebels forever against its jailer, whereas power forged from one's own native will into obedient metal will answer only its maker's finger.",
                        "next": "enc_129",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.45, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pFeanor_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Measuring the exact fault-line where Beren's knife slipped between Morgoth's blackened prongs fills you with sobering respect for Noldorin steel and mortal audacity. You resolve never to grow bloated and blind upon a distant throne as your master has done.",
                        "next": "enc_130",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", -0.08),
                            ("pAule_Craft", 0.08),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even through bat-eyes, the pale radiance of the two remaining Silmarils stabs an old unhealed nerve from the Timeless Halls. Turning sharply back toward the iron war-fields below, you bury that flicker of nostalgia beneath fresh maps of Fingon's approaching banners.",
                        "next": "enc_130",
                        "des": ("FairForm_Terror", 0.40, "Morgoth_Echo", -0.35, 0.04, ("Domination_Mercy", 0.0, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", -0.08),
                            ("pLuthien_Mercy", -0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_127",
        "title": "The Union of Maedhros — Spy-Ravens Count the Banners",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Upon a wind-scoured spur overlooking Anfauglith's grey plain, your iron-clawed spy-ravens "
            "alight one by one upon your black gauntlet, dropping notched lead tallies gathered from "
            "every muster-camp in Beleriand. Maedhros has wrought a harder league than Angband "
            "believed possible: gleaming Noldor along Himring's eastern wall, Fingon's blue-and-silver "
            "host massing in Hithlum, the grim Dwarf-legions of Belegost masked in heavy steel against "
            "fire, Men of Dor-lómin under Húrin and Huor, and a quiet whisper that even hidden "
            "Gondolin sharpens white spears behind the Encircling Mountains. Yet Thingol sends only "
            "two lone captains from Doriath, and Nargothrond withholds its main strength in lingering "
            "distrust. Below Thangorodrim, sulfur rises thicker from the deep pits where Glaurung "
            "stretches his armored bulk for the first full campaign of his monstrous maturity."
        ),
        "options": [
            {
                "text": "Transmit Fingon's exact western signal-beacons to Angband's vanguard so Morgoth can bait Hithlum into premature fury.",
                "reactions": [
                    {
                        "text": "Your clear cipher gives Morgoth's heralds the exact horn-calls and beacon-towers linking Barad Eithel to Himring. By dragging a single captive Elf from Nargothrond before the western lines, Angband will shatter Maedhros's painstaking synchronization before the eastern wing even clears the hills.",
                        "next": "enc_130",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pFingolfin_Terror", -0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog snatches your western deployment chart without a word of thanks and marshals his Balrogs straight opposite Fingon's royal standard. Let the flame-captain claim the loud glory; you have already ensured the High King's flank steps straight into an anvil of iron.",
                        "next": "enc_130",
                        "des": ("pGothmog_Order", 0.45, "Domination_Mercy", 0.35, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pMelkor_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "Even as you deliver Fingon's western beacon-code north to Angband's gate, you quietly route your eastern spy-ravens down toward Glaurung's warm ash-tunnels — curious whether the newly grown Father of Dragons reads battlefield geometry more shrewdly than Gothmog's howling, vainglorious demons.",
                        "next": "enc_131",
                        "des": ("pGlaurung_Autonomy", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pGlaurung_Autonomy", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Carry your exact tallies of Belegost's fire-masked Dwarves straight to Glaurung's ash-vault before the iron gates open.",
                "reactions": [
                    {
                        "text": "Glaurung's yellow eyes slit wide in molten amusement as you recite the thickness of Dwarf mail and the curve of Belegost's great mattocks. Though dragon-pride scorns gratitude, the Great Worm registers at once that you speak to him as an equal strategist rather than a leashed beast.",
                        "next": "enc_131",
                        "des": ("pGlaurung_Autonomy", 0.45, "Craft_Sorcery", 0.35, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pGlaurung_Autonomy", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Warning Glaurung of Aulë's stubborn stone-children stirs a cold satisfaction inside you: knowing Dwarven alloys from the First Age's dawn gives you unique currency in Angband's dragon-pits, binding the Worm's attention to your craft rather than Gothmog's whips.",
                        "next": "enc_131",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.35, 0.06, ("Morgoth_Echo", 0.20, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pAule_Craft", 0.08),
                            ("pGlaurung_Autonomy", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Glaurung laughs a blistering gout of black soot straight across your notched parchment, boasting that no masked Belegost smith can check his furnace — yet Morgoth's sharp-eared spies overhear your briefing in the smoke and summon you westward to inspect Fingon's outer picket lines instead.",
                        "next": "enc_130",
                        "des": ("Morgoth_Echo", 0.40, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pGlaurung_Autonomy", -0.08),
                            ("pMelkor_Order", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch forged heralds between Himring, Menegroth, and Nargothrond to deepen Elven mistrust before the march begins.",
                "reactions": [
                    {
                        "text": "A whispered quote from Celegorm here, a fabricated boast of Thingol's greed there—your quiet venom works faster than poison. Nargothrond locks its doors tight behind Orodreth, and Melian's Girdle holds Doriath motionless, robbing the Union of ten thousand spears before a single bow bends.",
                        "next": "enc_131",
                        "des": ("Guile_Candor", 0.50, "pThingol_Guile", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pThingol_Guile", 0.12),
                            ("p2Melian_Thingol_Feanor", 0.12),
                            ("pMelian_Fair", -0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Even as your forged whispers chill Menegroth's halls, Melian senses the distant architecture of a fellow Maia's craft behind the discord. Though she cannot undo Thingol's pride, her watchful eyes turn briefly northward—marking that Mairon has not perished in Dorthonion's dark.",
                        "next": "enc_130",
                        "des": ("pMelian_Order", 0.40, "FairForm_Terror", 0.35, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Order", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Starved of Doriath and Nargothrond's promised reinforcements by your poisoned whispers, Maedhros leans far heavier upon his untrustworthy eastern allies and the iron-masked Dwarves of Belegost — forcing the decisive eastern clash straight onto the charred dust-plain where Glaurung coils beneath volcanic ash.",
                        "next": "enc_131",
                        "des": ("Domination_Mercy", 0.40, "pFeanor_Craft", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", 0.08),
                            ("pFeanor_Craft", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pGlaurung_Autonomy", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Reserve every whispered clue about hidden Gondolin's white banners strictly for your own cipher, withholding it from Morgoth.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "Guile_Candor", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "pMelkor_Fealty", "Greater Than or Equal To", -0.45),
                "reactions": [
                    {
                        "text": "Your ravens spotted white eagle-plumes flashing near the Pass of Sirion—the secret Turgon guards above life itself! Sealing that lead tally inside your own cloak rather than sending it to Angband, you smile coldly: whoever survives Morgoth's wars will need treasures Morgoth never knew.",
                        "next": "enc_131",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("pGlaurung_Autonomy", 0.08),
                        ],
                    },
                    {
                        "text": "Because Angband remains utterly blind to Turgon's sudden white emergence from the southern passes, Gothmog's western trap nearly snaps backward under ten thousand gleaming Gondolindrim spears — forcing the roaring Balrog-lord to bleed twice as hard before his black axe reaches Fingon's helm.",
                        "next": "enc_130",
                        "des": ("Order_Chaos", 0.45, "p2Gothmog_Melkor_Sauron", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Hoarding Gondolin's faint mountain trace teaches you a far sweeter discipline than open conquest: secret knowledge kept unspoken compounds in power across ages while loud victories rot swiftly in the sun. Carrying that hidden lever, you descend quietly toward the smoking valley where Glaurung coils.",
                        "next": "enc_131",
                        "des": ("Ring_Anchor", 0.40, "p2Glaurung_Melkor_Sauron", 0.35, 0.04, ("Autonomy_Fealty", 0.35, -0.32)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_128",
        "title": "Subverting Uldor the Accursed Among the Easterlings",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "Down in the rain-streaked horse-camps east of Himring, swarthy chieftains of the newly "
            "arrived Easterlings whet broad curved blades beside turf fires. Bór and his tall sons "
            "hold stubbornly to their oath with Maedhros, unmoved by gold or murmur; yet Ulfang's "
            "eldest son, Uldor, nurses a bruised, hungry pride whenever luminous Noldorin captains "
            "speak across his head as though Men were hired drovers. Entering his leather pavilion "
            "at dusk in the fair guise of a silver-tongued salt-factor from the eastern marches, you "
            "offer neither Angband's crude iron whip nor hollow boasts. Instead you unroll a clean "
            "parchment map of Hithlum's rich green pastures and ask softly why Ulfang's house should "
            "bleed on Anfauglith's dust merely to keep Fëanor's proud heirs upon their towers."
        ),
        "options": [
            {
                "text": "Bind Uldor to strict military timing—ordering him to delay Maedhros's eastern advance with false alarms until Fingon commits alone.",
                "reactions": [
                    {
                        "text": "Uldor's dark eyes brighten at a plan that pays him kingship in Hithlum for merely arriving late and striking from behind. Drilling his couriers in crisp false dispatches, you turn one greedy chieftain into the exact linchpin that will crack the Union of Maedhros clean in two.",
                        "next": "enc_129",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.45, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pKhamul_Autonomy", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Your flawless mortal disguise and patient logic leave Uldor convinced he is outsmarting both Elves and Angband alike. Watching his swollen pride swell inside your palm, you taste the quiet delight of a master craftsman fitting a brass gear straight into his enemy's clockwork.",
                        "next": "enc_129",
                        "des": ("FairForm_Terror", 0.45, "Craft_Sorcery", 0.35, 0.06, ("Domination_Mercy", 0.25, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pFeanor_Craft", -0.08),
                        ],
                    },
                    {
                        "text": "Before parting in the cold eastern rain, Uldor nervously pulls your sleeve and asks whether Angband's fire-drakes will distinguish his swarthy riders from Maedhros's bright knights. Promising smoothly to secure his clan's signal-banner directly with Glaurung himself, you slip northward toward the smoking sulfur clefts.",
                        "next": "enc_131",
                        "des": ("pGlaurung_Autonomy", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pGlaurung_Autonomy", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Seal Uldor's treachery with a chilled copper signet-ring that whispers dark resolve into his blood when courage falters.",
                "reactions": [
                    {
                        "text": "As Uldor slides the dull copper band onto his thumb, a hairline thread of your will locks neatly behind his ribs. No sudden spasm of conscience will stay his blade on Anfauglith—and the quiet obedience of that crude band excites a deeper hunger for far nobler rings.",
                        "next": "enc_131",
                        "des": ("Ring_Anchor", 0.50, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("Craft_Sorcery", -0.06),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Testing how cleanly a cold metal token anchors mortal avarice prompts you to compare your subtle sorcery against Glaurung's boasted dragon-spell. Leaving Uldor staring greedily at his ringed hand, you walk northward toward the dragon's ash-ridge to measure the rival art firsthand.",
                        "next": "enc_131",
                        "des": ("Craft_Sorcery", -0.40, "pGlaurung_Autonomy", 0.40, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("pGlaurung_Autonomy", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "When Uldor's brothers hesitate beside the turf fire, the chilled glow along his thumb stills every doubt and turns Ulfang's whole tribe into a loaded dagger behind Maedhros's back—ready to plunge the moment the Nirnaeth's horns wake Anfauglith.",
                        "next": "enc_129",
                        "des": ("Morgoth_Echo", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pKhamul_Anchor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Sound out Bór's loyal camp in courteous disguise first, testing what weight mortal honor holds against calculated self-interest.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.20, "Domination_Mercy", "Less Than or Equal To", 0.40),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.25, "Order_Chaos", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Bór shares sour ale beside his hearth and rejects your veiled hints of western land with blunt, unbribable dignity. Stepping back into the rain to clinch your pact with Uldor instead, you file away a chilling datum: mortal faith dies hard, and Bór's sons will have to be butchered.",
                        "next": "enc_129",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.35, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pKhamul_Autonomy", -0.06),
                        ],
                    },
                    {
                        "text": "Watching Bór's quiet loyalty beside Uldor's venomous envy teaches you more about the hearts of Men than a century of Angband's torture-pits. Returning north toward Glaurung's sulfur-ridge, you already plan how to separate noble Men from hungry ones across ages yet unborn.",
                        "next": "enc_131",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.06, ("FairForm_Terror", 0.25, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pMelian_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Bór's youngest son notices that your wool boots leave no print upon the wet mud and reaches swiftly for his bronze dagger. Vanishing smoothly into the drizzle before alarm spreads, you signal Uldor to strike hard at Bór's own tent the instant battle joins.",
                        "next": "enc_129",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("pKhamul_Autonomy", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_129",
        "title": "Nirnaeth Arnoediad — The Battle of Unnumbered Tears",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "Midsummer dawns like hammered copper over the blistered sands of Anfauglith. From a "
            "shrouded ledge on Dorthonion's rim you watch the great iron snare close with dreadful "
            "symmetry: Morgoth's heralds hack captive Gelmir limb from limb before the western "
            "ranks, snapping Gwindor's knights into a maddened charge straight onto Angband's iron "
            "stairs. Then the hidden vents beneath Thangorodrim belch fire, wolves, Balrogs, and "
            "black spears in a roaring ocean of smoke! Yet for one breathless afternoon victory "
            "hangs on a razor's edge as Turgon's ten thousand silver banners surge unexpectedly "
            "from the south — until Uldor's brass horns shriek treachery behind Maedhros's back, "
            "unleashing hidden Easterling reserves into the Elven rear and turning the whole "
            "plain into unnumbered tears."
        ),
        "options": [
            {
                "text": "Send your lean shadow-wargs down the southern reed-fens to pin Húrin's mortal rearguard before Turgon slips into Sirion's pass.",
                "reactions": [
                    {
                        "text": "Your swift black packs close the wet reeds behind Rivil's brook just as Húrin and Huor wheel their Dor-lómin axes to shield Turgon's vanishing host. While Orc-mobs howl blindly over corpses, your disciplined flank-lock ensures the proudest mortal lords of Beleriand cannot escape the field.",
                        "next": "enc_132",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("pGothmog_Order", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Bór's loyal sons cut Uldor down in the eastern smoke, yet your warg-screen still drives the broken mortal remnant southward toward the marsh. Watching mortal valor die cleanly for an Elven king's secret city gives you sharp respect—and colder resolve—as you close upon the Fen of Serech.",
                        "next": "enc_132",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.35, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pFingolfin_Terror", -0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Gothmog's heavy trolls shoulder straight past your wargs into the collapsing center, roaring for a grand pile of Elven trophies across Anfauglith's dust. Yielding the noisy slaughter to his vanity, you drift toward the central plain where the dead are already stacking sky-high.",
                        "next": "enc_133",
                        "des": ("pGothmog_Terror", -0.40, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pGothmog_Terror", -0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Coordinate the converging Orc and Easterling flanks to crush the encircled Noldor into a single ruinous heap across the plain.",
                "reactions": [
                    {
                        "text": "By drum-signal and black smoke-flare from the ridge, you herd five tangled Angband divisions into a clean iron vise. Maedhros's surviving brothers cut free only by abandoning dead kinsmen across miles of burning sand—giving Morgoth the monstrous triumph his vanity craves.",
                        "next": "enc_133",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pFeanor_Craft", -0.10),
                        ],
                    },
                    {
                        "text": "Your ruthless encirclement proves even from afar that no Balrog matches your theater-wide command. Morgoth's heralds whisper your true name again in grudging relief as the broken banners of Hithlum and Himring sink beneath a grey tide of iron.",
                        "next": "enc_133",
                        "des": ("pMelkor_Order", 0.45, "Morgoth_Echo", 0.40, 0.06, ("FairForm_Terror", -0.25, -0.28)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pMelkor_Fealty", -0.08),
                            ("FairForm_Terror", -0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "While your central vise closes, Turgon's sudden silver wedge breaks out southward under the fierce shield-wall of Húrin's Men. Leaving the cleanup of the plain to Orc-captains, you follow the smoke toward Serech to watch the Edain make their last stand.",
                        "next": "enc_132",
                        "des": ("Autonomy_Fealty", 0.40, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.06),
                            ("pFingolfin_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Remain aloof upon Dorthonion's drifting ash-rim, cataloging how cleanly betrayal breaks brave armies without expending your own strength.",
                "reactions": [
                    {
                        "text": "Not one drop of your restored Maia fire is spent upon Anfauglith's dust. Watching Uldor's single betrayal unravel four hundred years of Noldorin siegecraft confirms your coolest conviction: an architect of shadow achieves more with one bent oath than ten thousand Orcs achieve with hammers.",
                        "next": "enc_132",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", -0.08),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "From your quiet aerie you note with chilling pleasure how swiftly Morgoth's mindless Orc-waves waste their own lives against retreating Elven spears. As evening lowers over the mounded slain, you step down into the cooling ash to inspect what remains of Beleriand's strength.",
                        "next": "enc_133",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", -0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("pGothmog_Order", 0.08),
                        ],
                    },
                    {
                        "text": "A strange, austere silence settles over your spirit as thousands of bright Elven banners sink into the burning grit. Not pity—never pity—yet a quiet craftsman's distaste at seeing such magnificent vessels shattered into useless slag when they might have been governed intact.",
                        "next": "enc_132",
                        "des": ("Domination_Mercy", -0.40, "Craft_Sorcery", 0.40, 0.04, ("Order_Chaos", 0.35, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave a pale necromantic mist across the retreat-roads to test how battlefield terror anchors departing spirits to cursed ground.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.30, "Morgoth_Echo", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.25, "Domination_Mercy", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Cold grey vapor curls around the ankles of broken regiments, catching unhoused fëar in translucent webs of dread before Mandos can summon them west. The crude experiment chills even nearby Orcs—yet proves that terror and sorcery can tether unwilling spirits onto Middle-earth's stone.",
                        "next": "enc_133",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.45, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pUngoliant_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Driven southward out of your phantom-choked fog in blind panic, shattered Edain and Noldor stumble straight into the crimson reeds of the Fen of Serech—where Húrin plants his banner beside Rivil's stream to buy hidden Gondolin's retreat with grim, stubborn blood.",
                        "next": "enc_132",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("pFingolfin_Terror", -0.10),
                            ("pMelian_Fair", -0.08),
                        ],
                    },
                    {
                        "text": "Only a handful of bitter, pride-stung spirits cling to your cold mist while the greater Elven souls slip clean beyond your fingers. Frustrated yet wiser, you walk toward the rising Hill of Slain determined to bind wills while flesh still breathes.",
                        "next": "enc_133",
                        "des": ("Order_Chaos", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("pEonwe_Echo", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_130",
        "title": "Fingon's Fall Beneath Gothmog's Black Axe",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "Across the western plain, soot blots out the midsummer noon as High King Fingon's "
            "blue-and-silver banners shrink to a fierce, bleeding circle in the churned dust. "
            "Gothmog strides through the broken shields like a walking furnace, his black axe "
            "cleaving Noldorin mail and ash-wood spears until the King stands utterly alone amid "
            "his fallen guard. Even then Fingon fights like pale lightning—until a second Balrog "
            "casts a braided thong of living fire around his shoulders from behind. Gothmog's "
            "great axe descends; white flame leaps from Fingon's cloven helm, and his royal "
            "standard is trampled into blood-darkened mire. Watching from a cool basalt ridge, "
            "you hear the Lord of Balrogs roar across the plain while Angband's iron captors "
            "already turn their eyes toward living mortal lords worth more than any slain king."
        ),
        "options": [
            {
                "text": "Exploit the sudden collapse of western morale by herding the routing Elf-ranks straight onto Angband's central killing-ground.",
                "reactions": [
                    {
                        "text": "The moment Fingon's bright crest vanishes beneath black boots, panic snaps across the western lines like frost cracking glass. Your shadow-riders seal every escape track toward Ered Wethrin, driving thousands of dazed spears straight into the iron jaws stacking corpses across Anfauglith.",
                        "next": "enc_133",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pFingolfin_Terror", -0.12),
                            ("pMelkor_Order", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Gothmog bellows triumph atop Fingon's shattered shield while your silent logistics actually finish the western wing without losing a single captain of your own. Even Morgoth's heralds cannot miss how cleanly your pincer turns a noisy duel into total annihilation.",
                        "next": "enc_133",
                        "des": ("pGothmog_Order", 0.45, "p2Melkor_Gothmog_Sauron", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "While the broken Noldor scatter toward Hithlum, a detachment of black-iron captors breaks southward screaming Morgoth's explicit decree to take Húrin alive. Curious why the Dark Lord prizes one mortal tongue above Fingon's crown, you shadow their heavy march back toward Thangorodrim.",
                        "next": "enc_134",
                        "des": ("Guile_Candor", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pMelkor_Fealty", 0.06),
                            ("Domination_Mercy", 0.08),
                            ("pFingolfin_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Intercept Morgoth's iron-chainers and steer them straight onto Húrin of Dor-lómin so Angband secures its living prize.",
                "reactions": [
                    {
                        "text": "Dead kings inspire ballads; a broken champion dragged alive beneath Thangorodrim poisons his whole lineage for generations. Your swift guidance brings Gothmog's chain-bearers down upon Húrin's exhausted flank, earning Morgoth's grim satisfaction as his proudest mortal prisoner is hauled toward the high peaks.",
                        "next": "enc_134",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Fealty", -0.10),
                            ("pMelkor_Order", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Handing Húrin over to Morgoth's personal malice buys you another quiet season out of the Dark Lord's crosshairs. While Morgoth pours his obsessive rage into tormenting one chained Man on a mountain shelf, your own hidden workshops in Dorthonion proceed completely unwatched.",
                        "next": "enc_134",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.06, ("Morgoth_Echo", 0.15, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", -0.06),
                            ("Order_Chaos", 0.08),
                            ("p2Gothmog_Melkor_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Gothmog jealously snatches all public credit for Húrin's bloody capture himself, dragging the bound mortal champion past rising heaps of shattered Noldorin helms before commanding his howling Orc-packs to pile every corpse into one monstrous memorial of Angband's spite across the central plain.",
                        "next": "enc_133",
                        "des": ("pGothmog_Terror", -0.40, "p2Gothmog_Melkor_Sauron", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pGothmog_Terror", -0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Study Gothmog's wild expenditure of Balrog fire with icy detachment, recording the fatal blind spots in his battle-rage.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.25, "pGothmog_Order", "Greater Than or Equal To", -0.40),
                "reactions": [
                    {
                        "text": "Notice how two Balrogs nearly burned each other's flanks to strike one mortal-paced Elf-king, and how Gothmog leaves his throat open every time he swings high! You etch every mechanical flaw into memory—quietly convinced that brute demons will eventually spend themselves before real architects inherit Arda.",
                        "next": "enc_134",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Walking silently across the scorched ash-crater where Fingon's bright white flame burst upward from his sundered helm, you kneel and inspect the melted silver crown-shards in cold craftsman's fascination — noting how Noldorin smithcraft holds radiant spirit-fire even inside shattered, blood-stained metal.",
                        "next": "enc_133",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.06, ("FairForm_Terror", 0.15, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pFingolfin_Terror", -0.08),
                            ("pAule_Craft", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Gothmog catches sight of your still, measuring figure watching untouched from the basalt ridge and spits white sparks in silent hatred. Turning smoothly away toward Thangorodrim's stone ledges, you let his bruised ego simmer until the day Angband learns which servant endures.",
                        "next": "enc_134",
                        "des": ("FairForm_Terror", 0.40, "pGothmog_Order", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pGothmog_Order", 0.10),
                            ("pGothmog_Terror", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_131",
        "title": "Glaurung Grown Full — Dragon-Fire vs Iron Command",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "pGlaurung_Autonomy", "Greater Than or Equal To", -0.95),
        "prose": (
            "Two long centuries have transformed the half-grown worm of the Dagor Bragollach into "
            "a crawling volcano of bronze scales and cold, glittering guile. Across the eastern "
            "sands Glaurung sweeps between Maedhros's knights and the iron-masked Dwarves of "
            "Belegost—until dying Lord Azaghâl plunges a long curved knife straight up into the "
            "dragon's pale belly and sends the Father of Dragons roaring back toward Angband in "
            "steaming rage. Inside a sulfurous canyon where Glaurung coils to lick his blistering "
            "gash, you step quietly out of the blowing ash. His lidded golden eyes narrow with "
            "intelligence far sharper and prouder than any Balrog's: here lies a living vessel "
            "of Morgoth's own malice that already chafes beneath iron command and dreams of hoards "
            "answering no master save itself."
        ),
        "options": [
            {
                "text": "Assert austere iron hierarchy over the wounded Worm, ordering him to seal the southern marshes against Húrin's Men.",
                "reactions": [
                    {
                        "text": "Your voice drops to the cold iron cadence of Angband's old regent, reminding Glaurung that every scale upon his spine belongs to a larger war-plan. Hissing steam through broken teeth, the dragon yields grudgingly and bends his fire southward toward Serech's trembling reeds.",
                        "next": "enc_132",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pGlaurung_Autonomy", -0.10),
                            ("pMelkor_Order", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Glaurung snarls smoke across your cloak, mocking the wolf-lord who fled Lúthien's hound—yet still pulls his burning coils down the southern gully rather than face Morgoth's fury over Azaghâl's wound. You win compliance, though the Worm's contempt lingers like sulfur in the air.",
                        "next": "enc_132",
                        "des": ("FairForm_Terror", -0.40, "pLuthien_Mercy", 0.35, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pGlaurung_Autonomy", -0.08),
                            ("pLuthien_Mercy", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Refusing with furious pride to crawl back onto Anfauglith's dust while Azaghâl's belly-gash still steams and bleeds, Glaurung drags his vast bronze frame straight toward Thangorodrim's hot volcanic vents — leaving you to follow his smoking trail upward to where Morgoth binds Húrin in black stone.",
                        "next": "enc_134",
                        "des": ("Morgoth_Echo", 0.40, "p2Glaurung_Melkor_Sauron", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", -0.06),
                            ("pMelkor_Fealty", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Feed Glaurung's wounded pride with subtle flattery, aiming his thirst for subtle cruelty toward Húrin's kin rather than your marches.",
                "reactions": [
                    {
                        "text": "Praising his cunning above Gothmog's clumsy axe-work makes the Father of Dragons purr like grinding millstones. When you mention Morgoth's newly captured mortal lord Húrin—and the proud children still walking free in Beleriand—Glaurung's golden eyes ignite with slow, delighted venom.",
                        "next": "enc_134",
                        "des": ("Guile_Candor", 0.50, "pGlaurung_Autonomy", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pGlaurung_Autonomy", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "You seal an unspoken truce in the sulfurous cleft: Glaurung keeps western Beleriand's treasure-halls for his own glory, while your pines in Taur-nu-Fuin remain wholly untouched by dragon-flame. Watching Morgoth's deadliest beast accept your counsel feels sweeter than any iron crown.",
                        "next": "enc_134",
                        "des": ("Autonomy_Fealty", 0.45, "FairForm_Terror", 0.35, 0.06, ("Order_Chaos", 0.20, -0.30)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pGlaurung_Autonomy", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Flattered yet instinctively suspicious of every silver tongue, Glaurung tests your sincerity by demanding fresh live prey from Dor-lómin's stubborn rearguard before sundown — sending you gliding southward through drifting ash toward the crimson smoke curling above the choked reeds of the Fen of Serech.",
                        "next": "enc_132",
                        "des": ("Domination_Mercy", 0.40, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pGlaurung_Autonomy", 0.08),
                            ("p2Melkor_Gothmog_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Kneel beside the dropped Dwarf-blade of Azaghâl and inspect how Belegost's steel sheared through Glaurung's smoking scales.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.20, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.25, "Ring_Anchor", "Greater Than or Equal To", -0.30),
                "reactions": [
                    {
                        "text": "Glaurung hisses in irritation as you lift the smoking Dwarf-steel without flinching from his heat. Studying the folded grain of Belegost iron confirms Aulë's deepest lesson: brute hide and monstrous size always lose to superior metallurgy—a truth you carry southward toward Serech.",
                        "next": "enc_132",
                        "des": ("Craft_Sorcery", 0.50, "pAule_Craft", 0.40, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pGlaurung_Autonomy", 0.08),
                        ],
                    },
                    {
                        "text": "Scraping a drop of cooling dragon-ichor onto the broken steel reveals how Morgoth bound living spirit-fire directly into scaly flesh—and how catastrophically that power bleeds out once pierced. Walking toward Thangorodrim, you vow never to trap your own spirit in brittle monster-flesh.",
                        "next": "enc_134",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.40, 0.06, ("Craft_Sorcery", 0.25, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Admiring Belegost's stubborn craft awakens a brief, austere kinship with the Dwarf-smiths who stood unshaken against dragon-fire while Elves broke. Tucked inside your sleeve, the notched shard reminds you that Aulë's children will demand subtler chains than open flame.",
                        "next": "enc_132",
                        "des": ("Domination_Mercy", -0.35, "Order_Chaos", 0.45, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.10),
                            ("pAule_Mercy", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Meet Glaurung's golden gaze unarmored and silent, sounding the hidden octave between dragon-spell and Maia craft beyond Morgoth's iron leash.",
                "secret": True,
                "vis": make_metric_gate("Morgoth_Echo", 0.20, "Autonomy_Fealty", 0.15, 0.72, "pGlaurung_Autonomy", "Greater Than or Equal To", -0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "Ring_Anchor", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Glaurung's furnace-breath stills completely as your quiet Maia resonance meets his golden glare without bluster or command. Between two proud minds bound inside Morgoth's shadow, the canyon smoke splits open upon an unwritten crucible—revealing how pure will bends living spirits without a single iron chain.",
                        "next": "page_secret_08",
                        "des": ("pGlaurung_Autonomy", 0.45, "Autonomy_Fealty", 0.45, 0.14, ("Morgoth_Echo", 0.20, -0.35)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("pGlaurung_Autonomy", 0.14),
                            ("p2Glaurung_Melkor_Sauron", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "For one breathless octave, Aulëan proportion and dragon-glamour lock into eerie harmony across the cooling ash. Glaurung lowers his horned brow a fraction of an inch—granting you entry into a secret dark communion neither Morgoth nor Gothmog ever conceived.",
                        "next": "page_secret_08",
                        "des": ("Ring_Anchor", 0.45, "Order_Chaos", 0.40, 0.08, ("Autonomy_Fealty", 0.20, -0.30)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pGlaurung_Autonomy", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Dragon-pride flares too fiercely to share an unspoken chord for long: Glaurung snaps white fire across the gravel and drags his smoking coils back toward Thangorodrim, leaving you alone with a half-formed insight as you turn upward toward Húrin's stone prison.",
                        "next": "enc_134",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, -0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pGlaurung_Autonomy", 0.06),
                            ("Autonomy_Fealty", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_132",
        "title": "Húrin's Last Stand — 'Aurë Entuluva!'",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Behind the silver bend of Rivil's stream at the Fen of Serech, the last seventy "
            "warriors of Dor-lómin lock shields across the muddy causeway so Turgon's white host "
            "can slip unseen into the Pass of Sirion. Arrow-storms darken the twilight; Huor falls "
            "with a venom-tipped shaft through his eye, yet his brother Húrin casts aside his "
            "cloven shield and hefts a black two-handed troll-captain's axe. Seventy times his "
            "fierce mortal cry splits the dusk—'Aurë entuluva! Day shall come again!'—each stroke "
            "hewing through Gothmog's howling guard until severed limbs pin him upright and iron "
            "nets drag him down alive. Watching from the misty alders, you feel a cold, unwelcome "
            "jolt: iron kills mortal flesh swiftly, yet naked terror cannot break a stubborn mortal heart."
        ),
        "options": [
            {
                "text": "Send fast raiders racing down Sirion's coast before tidings of Húrin's stand hearten Círdan's mariners in the Falas.",
                "reactions": [
                    {
                        "text": "You refuse to let a single defiant slogan blossom into fresh coastal resistance. Your black-sailed corsairs and wolf-packs sweep southward before the marsh-fires even cool, carrying the terror of Anfauglith straight to the white harbor-walls of Brithombar and Eglarest.",
                        "next": "enc_135",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pMelkor_Order", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Pinning Círdan's western shipwrights down behind their harbor walls before winter seals the northern mountain passes earns brisk, grudging approval from Angband's iron war-scribes — yet even as your black raiders march seaward, Húrin's unbroken shout of dawn rings strangely clear inside your austere memory.",
                        "next": "enc_135",
                        "des": ("Morgoth_Echo", 0.40, "FairForm_Terror", -0.35, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pMelkor_Fealty", -0.08),
                            ("pFingolfin_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Along the mist-hung bends of the lower Sirion your swift outriders intercept exhausted Noldorin stragglers staggering westward toward Nargothrond rather than the salt coast — unwittingly betraying the secret forest deer-tracks that wind straight toward King Orodreth's proud underground river-halls.",
                        "next": "enc_136",
                        "des": ("Guile_Candor", 0.45, "pFinrod_Craft", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Finrod_Melian_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Follow the surviving Noldorin fugitives slipping southwest toward Nargothrond, marking how guilt and pride split Orodreth's realm.",
                "reactions": [
                    {
                        "text": "Guilt over withholding their full strength from the Nirnaeth festers inside Nargothrond's carved halls like slow gangrene. Watching Gwindor's broken survivors limp home past Finrod's silent statues, you already foresee how easily one hot-blooded champion will goad Orodreth into fatal folly.",
                        "next": "enc_136",
                        "des": ("Guile_Candor", 0.45, "pFinrod_Craft", -0.35, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pFinrod_Craft", -0.10),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Leaving the blood-churned mud of Serech to Gothmog's howling trolls and iron chain-gangs, you track the wounded Elven fugitives all the way down to the foaming gorge of the Narog — where Orodreth's eager masons are already quarrying white stone for a monumentally foolish river-span.",
                        "next": "enc_136",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.06, ("Autonomy_Fealty", 0.25, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Halfway down the shadowed western track, fleeing Noldorin survivors splinter southward toward the grey salt-mist of the Falas seeking Círdan's swift swan-prowed ships — reminding you sharply that while even one western Elven port endures intact, the wrath of Valinor remains only one voyage away.",
                        "next": "enc_135",
                        "des": ("pEonwe_Echo", 0.40, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("pEonwe_Echo", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Stand motionless in the reed-mist weighing Húrin's unbroken shout—recognizing that proud Men must be conquered through gifts, not chains.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.20, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.45, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Húrin stood knee-deep in dead trolls and still believed dawn would break! Watching Gothmog crush him with sheer meat-grinder weight strikes you as pathetic craftsmanship. One day, you swear silently beneath the alders, you will bind mortal kings with shining rings so they beg for your yoke.",
                        "next": "enc_135",
                        "des": ("Ring_Anchor", 0.45, "FairForm_Terror", 0.40, 0.10, ("Domination_Mercy", 0.10, -0.32)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "A strange, cold respect chills your anger as the mists swallow Húrin's chains. Turning southwest toward Nargothrond, you already understand why Morgoth's endless iron hammers never finish his war: terror hardens noble hearts faster than fire hardens steel.",
                        "next": "enc_136",
                        "des": ("Domination_Mercy", -0.40, "Order_Chaos", 0.45, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Recording with cold precision how effortlessly Húrin's fierce devotion to Turgon sacrificed seventy stalwart mortal warriors merely to shield a hidden Elven king, you glide silently toward the smoking western coast calculating how to sever mortal loyalty from Elven kingship for good.",
                        "next": "enc_135",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pKhamul_Autonomy", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_133",
        "title": "The Hill of Slain — Haudh-en-Ndengin",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "By Morgoth's mocking decree, Orc-gangs labor three bleak days across the blackened grit "
            "of Anfauglith, dragging every broken spear, cloven helm, and fallen Elf, Man, and Dwarf "
            "into one towering barrow — Haudh-en-Ndengin, the Hill of Slain. Yet even Angband's "
            "bitter malice cannot wholly poison the heap: clean green grass breaks uncannily through "
            "the dead ash along its slopes, and no Orc or wolf dares set paw upon the quiet turf "
            "while the night wind sings softly through shattered mail. While Gothmog carouses below "
            "over bruised conquest, you pace the silent rim of the mound alone. The Long Siege of "
            "Angband is dust forever; only hidden Gondolin, Melian's veiled Doriath, and the deep "
            "cavernous halls of Nargothrond still stand across the darkening west."
        ),
        "options": [
            {
                "text": "Post silent listening-wards along the Narog to watch how Orodreth's fierce new mortal captain Mormegil alters Nargothrond's tactics.",
                "reactions": [
                    {
                        "text": "Your raven-spies return from the Narog with rich ironies: Húrin's own exiled son Túrin now commands Orodreth's guard in Nargothrond, despising stealth and demanding open war! You need neither siege-tower nor treason—merely patience while mortal pride dismantles Finrod's secrecy stone by stone.",
                        "next": "enc_136",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pFinrod_Craft", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Studying how swiftly grief turns Nargothrond's prudent lords toward rash pride teaches you a cold political maxim: surviving kingdoms destroy themselves faster after a near-miss than under direct siege. You turn southwest toward the Narog to watch Orodreth build his fatal bridge.",
                        "next": "enc_136",
                        "des": ("Autonomy_Fealty", 0.45, "FairForm_Terror", 0.35, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Even while your veiled spies map Nargothrond's proud outward sorties across the forested plains, Glaurung's vast bronze scales already stir along the northern river-head — smelling Finrod's golden hoards and mortal vengeance alike as he coils to break the cavern doors wide open.",
                        "next": "enc_137",
                        "des": ("pGlaurung_Autonomy", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pGlaurung_Autonomy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                            ("p2Glaurung_Melkor_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Press Angband's war-scribes to unleash Glaurung directly against Nargothrond the instant its pride abandons secrecy.",
                "reactions": [
                    {
                        "text": "Why waste entire Orc-legions battering blindly against Melian's impenetrable Girdle when Nargothrond's proud new highway invites dragon-fire? Your cold strategic memorandum seals Orodreth's doom: Morgoth unleashes the newly healed Father of Dragons straight down the Vale of Sirion toward the Narog's exposed bronze vaults.",
                        "next": "enc_137",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pGlaurung_Autonomy", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Sending Glaurung after Finrod's golden halls serves two subtle ends at once: it shatters the last great open realm of the western Noldor, and it keeps the proud, ambitious Father of Dragons far away from Angband's internal hierarchy.",
                        "next": "enc_137",
                        "des": ("Guile_Candor", 0.45, "p2Glaurung_Melkor_Sauron", 0.40, 0.06, ("Autonomy_Fealty", 0.25, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pGlaurung_Autonomy", 0.10),
                            ("pMelkor_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "Before Glaurung's sulfurous fire-host crosses the frost-rimed pools of Eithel Ivrin, you ride down into the Narog mist yourself to inspect the brazen white stone bridge Orodreth threw across his river — verifying with your own eyes that the proud Elves truly unbolted their own fortress.",
                        "next": "enc_136",
                        "des": ("Craft_Sorcery", 0.40, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pFinrod_Craft", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Catalog the shattered Noldorin helms and Dwarf-masks along the barrow's edge, salvaging smithcraft while Angband boasts.",
                "reactions": [
                    {
                        "text": "Ignoring the superstition that keeps trembling Orcs off the green turf, you lift broken Gondolin spear-tips and Belegost visor-plates with bare, measuring fingers. Every quench-line and silver inlay enters your private codex—turning Morgoth's graveyard into your silent foundry.",
                        "next": "enc_137",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Touching the stubborn green grass blooming straight out of dead ash provokes a quiet frown beneath your brows. Even here, Yavanna's resilient life mocks Morgoth's scorched monuments—confirming your distrust of crude destruction as you head southwest toward the Narog.",
                        "next": "enc_136",
                        "des": ("Domination_Mercy", -0.40, "Morgoth_Echo", -0.35, 0.06, ("Craft_Sorcery", 0.30, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pMelian_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Among the salvaged blades you recognize a gleaming hallmark from Nargothrond's finest young smith—Celebrimbor son of Curufin. Tucking that curved silver stamp beside your heart, you follow Glaurung's smoke southward curious what other masterworks lie inside Finrod's vaults.",
                        "next": "enc_137",
                        "des": ("pCelebrimbor_Craft", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("pCelebrimbor_Craft", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Bind a cold film of phantom-dread over the barrow's western approach to chill every ranger scouting north from Nargothrond.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.35, "FairForm_Terror", "Less Than or Equal To", 0.35),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.25, "Domination_Mercy", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Your whispered curse cannot wither the stubborn grass, yet it wraps the northern sky above the mound in choking optical mirage and cold despair. Nargothrond's northern outriders flee blind before they ever glimpse Glaurung's bronze vanguard rolling southward across the plains.",
                        "next": "enc_137",
                        "des": ("Craft_Sorcery", -0.45, "FairForm_Terror", -0.40, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pGothmog_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Blinded by your creeping dread-haze along Anfauglith's western rim, King Orodreth's bold outriders completely misread the true mass of Angband's gathering patrols — fatally encouraging Nargothrond's proud lords to stake their survival on open cavalry charges across their freshly completed limestone bridge.",
                        "next": "enc_136",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pFinrod_Craft", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Pouring cold phantom shadow across the Hill of Slain deepens the iron frost inside your own veiled spirit; yet watching how smoothly calculated psychological blight accomplishes the bloodless work of three howling Orc-legions deeply satisfies your austere thirst for clean economy.",
                        "next": "enc_137",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pMelian_Fair", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_134",
        "title": "Húrin Chained Upon Thangorodrim — The Curse on His House",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "High upon a frost-sheared ledge of Thangorodrim, Morgoth sets a chair of black "
            "stone and binds Húrin Thalion within it by power colder and heavier than iron chains. "
            "Standing beneath drifting volcanic ash, the Dark Lord mocks his battered prisoner—"
            "only for Húrin to spit blood at his feet and call Melkor a mere thrall whose doom "
            "waits beyond the Circles of the World. Blind with wounded vanity, Morgoth lays a "
            "living cloud of malice upon Húrin's wife and children, compelling the father to watch "
            "through Morgoth's own far-seeing sight as misfortune devours his house. Observing "
            "unseen from a basalt flue above the shelf, you admire the piercing precision of the "
            "snare—yet wonder coldly why an immortal Vala spends his own substance on spiteful "
            "vengeance against one mortal family."
        ),
        "options": [
            {
                "text": "Turn Angband's lingering fury toward concrete conquest—pressing an immediate winter assault upon Círdan's coastal havens.",
                "reactions": [
                    {
                        "text": "While Morgoth broods over Húrin's defiance, you lay a brisk coastal campaign across the war-table: smash Brithombar and Eglarest before a single ship carries news of the Nirnaeth west to Valinor. Practical strategy overrides personal vendetta, and the siege-engines roll toward the Falas.",
                        "next": "enc_135",
                        "des": ("Order_Chaos", 0.50, "pMelkor_Order", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pEonwe_Echo", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Redirecting Angband's heavy siege-trains westward toward the Falas proves your cold strategic worth to Morgoth's war-scribes while quietly highlighting how sterile your master's private curse looks beside tearing down Círdan's western shipyards before any white keel can cry across the sea.",
                        "next": "enc_135",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.35, 0.06, ("Order_Chaos", 0.30, -0.30)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Morgoth grudgingly dispatches his black siege-engines westward toward the sea-walls of Brithombar, yet his obsessive personal malice still pulls half his thought south toward Húrin's exiled son Túrin — drawing Glaurung's furnace-breath straight into the unfolding ruin of Nargothrond's golden caverns.",
                        "next": "enc_137",
                        "des": ("Morgoth_Echo", 0.45, "pGlaurung_Autonomy", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pGlaurung_Autonomy", 0.08),
                            ("pMelkor_Fealty", -0.06),
                            ("Domination_Mercy", 0.08),
                            ("p2Glaurung_Melkor_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Trace the dark weave of Morgoth's far-seeing curse from Húrin's stone chair southward toward Túrin in Nargothrond.",
                "reactions": [
                    {
                        "text": "Following that cold psychic tether across three hundred miles of broken woods reveals an astounding marvel of malice: Morgoth's curse does not force Túrin's hand directly—it merely amplifies his own fierce pride until every noble instinct wrecks what he loves, culminating at Nargothrond's shattered gates.",
                        "next": "enc_137",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                    {
                        "text": "Tracking Morgoth's far-seeing curse straight down into Nargothrond's plundered vaults lets you witness Glaurung weave his own subtle, venomous artistry atop the Dark Lord's doom — teaching you how layered illusion bends proud mortal champions far more thoroughly than iron torture ever could.",
                        "next": "enc_137",
                        "des": ("pGlaurung_Autonomy", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pGlaurung_Autonomy", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Yet even as you trace that dark thread, you feel how draining it is for Morgoth to sustain such personal spite across leagues—turning southward toward the Falas convinced your own designs will bind worlds through compact vessels, never scattered obsession.",
                        "next": "enc_135",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave a subtle optical filter into Morgoth's far-seeing stone so Húrin perceives only skewed betrayal—perfecting malice into craft.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.15, "Craft_Sorcery", "Less Than or Equal To", 0.35),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.15, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "A hairline twist of illusion laid onto Húrin's stone brow turns every act of distant mercy into apparent treason before his eyes. Years hence, when Morgoth releases the broken father to wander Beleriand, your quiet refinement will ensure Húrin poisons Doriath and Gondolin alike.",
                        "next": "enc_137",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Testing how cleanly a cold stone prism edits a mortal witness's perception gives you the earliest germ of how a Seeing-stone might one day be bent against proud kings. Leaving Húrin staring blindly south, you depart toward the falling havens of the Falas.",
                        "next": "enc_135",
                        "des": ("Ring_Anchor", 0.45, "Order_Chaos", 0.40, 0.06, ("Guile_Candor", 0.35, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelian_Fair", -0.08),
                        ],
                    },
                    {
                        "text": "Even through your twisted glass, Húrin refuses to beg or bow his grey head by an inch—stiffening your cold respect for Edain stubbornness as you turn southward to see whether Glaurung's golden gaze fares any better against his son.",
                        "next": "enc_137",
                        "des": ("Autonomy_Fealty", 0.40, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pGlaurung_Autonomy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_135",
        "title": "The Sack of the Falas — Círdan Flees to the Isle of Balar",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "One harsh winter after the Nirnaeth, Morgoth's iron rams and sulfurous siege-engines "
            "batter down the white sea-walls of Brithombar and Eglarest, laying waste the ancient "
            "harbors of the Falas. Greasy black smoke stains the winter surf while stone quays, "
            "rope-walks, and silver ship-slips crash into steaming salt-water. Yet your swift coastal "
            "watchers bring a stinging report from the foaming breakwater: Círdan the Shipwright "
            "and young Gil-galad have slipped clean past Angband's fire-barges in swan-prowed "
            "keels, carrying the surviving mariners outward to the mist-cloaked Isle of Balar. "
            "Standing upon a blackened lighthouse wall where cold spray hisses over melted bronze, "
            "you watch white sails vanish into Ulmo's grey horizon—knowing full well that as long "
            "as one Elven shipwright breathes upon salt water, Valinor is never wholly closed."
        ),
        "options": [
            {
                "text": "Salvage Círdan's abandoned sea-charts and harbor-ledgers from the charred scriptoria before Angband's Orcs burn them.",
                "reactions": [
                    {
                        "text": "While Morgoth's rabble hack apart gilded figureheads for firewood, you quietly lift damp vellum sea-charts detailing currents, shoals, and western star-bearings out of the ash. One day you will sail or break fleets across the Great Sea yourself—and Círdan's own ink will guide your compass.",
                        "next": "enc_139",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pElendil_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Locking Círdan's painstaking tide-tables and western star-bearings safely inside your private iron-bound slate chest leaves Angband's loud captains completely ignorant of Balar's hidden rocky anchorages — granting you exclusive maritime intelligence that neither Gothmog nor Morgoth ever troubles himself to read.",
                        "next": "enc_139",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pEonwe_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Even as you carefully dry the salt-damp vellum charts above a smoky driftwood brazier, northern spy-ravens drop urgent notched tallies straight across the embers: Glaurung has crawled forth from plundered Nargothrond toward Brethil's forest gorges, hunting the last free heirs of Húrin.",
                        "next": "enc_138",
                        "des": ("pGlaurung_Autonomy", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pGlaurung_Autonomy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("p2Glaurung_Melkor_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Leave the salted wreckage to Angband's looters and follow Glaurung's smoking trail inland toward the forest ravines of Brethil.",
                "reactions": [
                    {
                        "text": "Why linger over empty sea-walls when Morgoth's deadliest living weapon is growing bloated and careless upon Nargothrond's looted gold? Turning inland through rain-lashed woods, you reach the limestone cliffs of the Taeglin just in time to witness dragon-hubris meet mortal iron.",
                        "next": "enc_138",
                        "des": ("Autonomy_Fealty", 0.45, "pGlaurung_Autonomy", 0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pGlaurung_Autonomy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Tracing the scorched swathe Glaurung left across the western vales reveals how recklessly Morgoth's fire-drake wastes forests and arable pastures alike—feeding your cold conviction that you must keep your own strength intact while your master's beasts burn themselves down.",
                        "next": "enc_138",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", -0.35, 0.06, ("Domination_Mercy", 0.20, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", -0.08),
                            ("Craft_Sorcery", 0.08),
                            ("pMelkor_Order", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Before your swift steps even reach the roaring limestone gorges of the Taeglin, black signal-plumes rising behind Dorthonion call you back to your pine-dark eyrie — where every ciphered ledger already confirms that Morgoth is burning through his finest captains faster than Beleriand falls.",
                        "next": "enc_139",
                        "des": ("pMelkor_Fealty", 0.40, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pMelkor_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Raise disciplined black watch-beacons along the shattered headlands so no vessel slips from Balar toward Valinor unseen.",
                "reactions": [
                    {
                        "text": "Under your brisk geometry, salvaged harbor-masonry rises into a neat chain of obsidian signal-towers sweeping the western horizon. Ulmo's fog still shields Círdan's isle, yet every white sail testing the outer sea now triggers your silent watchers before it clears the bay.",
                        "next": "enc_138",
                        "des": ("Order_Chaos", 0.50, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pEonwe_Echo", 0.08),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Morgoth coldly applauds your obsidian coastal watch-chain without once noticing that every tower-captain reports first to your private cypher-house in Taur-nu-Fuin. Step by patient, silent step, you are building an unseen apparatus of sovereign rule straight inside your master's crumbling empire.",
                        "next": "enc_139",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.45, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.08),
                            ("pMelkor_Fealty", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Gazing westward past your black beacons at the relentless silver swell of Belegaer chills even your steadied pulse: Ulmo's waters refuse iron chains, and one lone mariner slipping past these towers could summon all Valinor down upon Angband.",
                        "next": "enc_138",
                        "des": ("pManwe_Echo", 0.40, "Morgoth_Echo", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pManwe_Echo", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Order_Chaos", 0.08),
                            ("pEonwe_Echo", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Inspect the cracked pearl-vaults of Eglarest alone, weighing why sea-born freedom slips cleanly past brute iron sieges.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.25, "Craft_Sorcery", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Lifting a scorched silver astrolabe from the flooded cellar floor, you admire the clean balance of Círdan's sea-craft even in ruin. Brute battering-rams shatter stone quays, yet only a subtler, fairer authority could ever convince proud mariners to lay down their oars willingly.",
                        "next": "enc_138",
                        "des": ("Craft_Sorcery", 0.45, "FairForm_Terror", 0.40, 0.10, ("Domination_Mercy", -0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "You pocket three unmarred sea-pearls from the tidal rubble—quiet reminders that wealth melted down by Orcs builds nothing, whereas intact craft and preserved beauty can one day buy kings without spilling a single drop of your own fire.",
                        "next": "enc_139",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pMelian_Fair", 0.08),
                        ],
                    },
                    {
                        "text": "A sharp winter coastal gale lashes icy brine across the shattered white quays, driving you inland toward Taur-nu-Fuin with one stark, unshakable calculation settled: whenever the outraged West eventually strikes back across Belegaer, you intend to survive the coming wreckage of Angband.",
                        "next": "enc_139",
                        "des": ("Autonomy_Fealty", 0.50, "pEonwe_Echo", -0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pEonwe_Echo", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pMelkor_Fealty", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_136",
        "title": "The Bridge of Nargothrond — Orodreth's Folly",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Cloaked in pale valley-mist atop the wooded cliffs above the foaming Narog, you behold "
            "a piece of Elven folly so breathtaking that your austere lips curve in genuine delight. "
            "For four centuries Finrod Felagund's deep subterranean citadel endured solely because "
            "no broad road crossed the rushing gorge to betray its hidden bronze doors. Now, swayed "
            "by the proud mortal war-captain Túrin Mormegil, King Orodreth has thrown a wide, "
            "gleaming stone bridge straight across the torrent so his silver-armored cavalry may "
            "ride out to open battle! Even Ulmo's own grave messengers, Gelmir and Arminas, have "
            "pleaded in vain for Orodreth to cast the span down. You need scarcely lift a shadow: "
            "vanity has paved a smooth limestone highway straight to Finrod's threshold for Glaurung."
        ),
        "options": [
            {
                "text": "Keep every agent of yours strictly out of the Field of Tumhalad, letting Orodreth's charge and Glaurung's fire spend one another.",
                "reactions": [
                    {
                        "text": "Watching Orodreth's bright knights ride straight across their own fatal bridge into Glaurung's furnace on Tumhalad requires zero expenditure from your vaults. Nargothrond's king falls in the mud, Glaurung swells drunken on victory, and your hidden reserves remain utterly untouched.",
                        "next": "enc_138",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pFinrod_Craft", -0.08),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your cold refusal to waste a single wolf-pack upon the muddy Field of Tumhalad irritates Angband's frantic war-messengers — yet when Orodreth's proud cavalry breaks cleanly under dragon-flame without your help, even Morgoth concedes that watching vanity hang itself needs no noisy escort.",
                        "next": "enc_138",
                        "des": ("Guile_Candor", 0.45, "pGlaurung_Autonomy", 0.40, 0.06, ("Morgoth_Echo", 0.15, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pGlaurung_Autonomy", 0.10),
                            ("pMelkor_Order", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "As thick yellow smoke curls outward from Finrod's shattered bronze doors across the unguarded limestone bridge, you slip silently northward toward Taur-nu-Fuin before Angband's howling looters arrive — grimly satisfied that Beleriand's second-greatest Noldorin fortress just fell to naked arrogance alone.",
                        "next": "enc_139",
                        "des": ("Morgoth_Echo", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("p2Finrod_Melian_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Track the dissenting young smith Celebrimbor departing Orodreth's proud court—cataloging Fëanor's grandson for a far distant Age.",
                "reactions": [
                    {
                        "text": "Alone among Nargothrond's nobles, Celebrimbor argued quietly against both Curufin's treachery and Orodreth's showy stone bridge, longing only for pure, unmarred smithcraft. Watching his bright, restless profile slip southward from the doomed gorge, you file away his exact hunger for craft—a seed for the Second Age.",
                        "next": "enc_139",
                        "des": ("Craft_Sorcery", 0.50, "pCelebrimbor_Craft", 0.40, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("pCelebrimbor_Fair", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Observing how cleanly Celebrimbor rejects crude war-bluster while aching to surpass his grandfather Fëanor's lost masterpieces makes your golden mind hum. A smith who worships perfection will never kneel to a Balrog—yet he will gladly welcome a luminous Lord of Gifts.",
                        "next": "enc_139",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.45, 0.06, ("Ring_Anchor", 0.25, -0.32)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pCelebrimbor_Fair", 0.12),
                            ("p2Cel_Galadriel_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Before you lose sight of the fleeing Elven smiths vanishing into the silver birch-woods, Glaurung's immense bronze tail sweeps past the bridge's scorched white arches — pulling your sharp gaze onward toward Brethil's ravines where the dragon's swollen arrogance meets its abrupt reckoning.",
                        "next": "enc_138",
                        "des": ("pGlaurung_Autonomy", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.08),
                            ("pGlaurung_Autonomy", 0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Study the gleaming load-arches of Orodreth's bridge as an architect's parable: glorious masonry married to strategic blindness.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.20, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.30, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Every dressed limestone keystone in that span shows Finrod's high craft—yet by turning a hidden moat into an open highway, Orodreth converted masterpiece engineering into a dagger aimed at his own throat. You memorize the lesson: every future bastion of yours shall guard its single gate with iron.",
                        "next": "enc_138",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.45, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("pFinrod_Craft", 0.08),
                            ("pAule_Craft", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "A sharp flash of disgust crosses your mind as Glaurung's fiery belly scorches the carved white arches black. Neither Orodreth's vanity nor Morgoth's vandal-beast deserves fine stonework—steel hardening your vow to raise an empire where beauty and power reinforce one another.",
                        "next": "enc_139",
                        "des": ("Morgoth_Echo", -0.40, "Order_Chaos", 0.45, 0.06, ("Craft_Sorcery", 0.35, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Morgoth_Echo", -0.10),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Measuring with cold structural precision how swiftly Glaurung's colossal weight cracks the outer limestone balustrade tells you the Father of Dragons has grown too heavy and slow for narrow forest gorges — an engineering vulnerability that already hints at his doom along the Taeglin.",
                        "next": "enc_138",
                        "des": ("pGlaurung_Autonomy", 0.40, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pGlaurung_Autonomy", -0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.08),
                            ("p2Glaurung_Melkor_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_137",
        "title": "Glaurung Breaks Nargothrond and Binds Túrin Turambar",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "Over the shattered limestone bridge of Narog, Glaurung rolls like an avalanche of "
            "molten brass, bursting Finrod's great bronze doors inward and choking the pillared "
            "halls with sulfurous gloom. Standing cloaked in shadow beside a broken statue of "
            "Varda, you witness the purest act of psychological domination yet wrought in Arda. "
            "At the smoking threshold, the Father of Dragons locks his lidded golden eyes onto "
            "Túrin son of Húrin—freezing the fiercest mortal swordsman in Beleriand into living "
            "stone while weeping captives, fair Finduilas among them, are dragged past in chains. "
            "No iron touches Túrin's wrists, yet Glaurung's honeyed, poisoned half-truths turn "
            "the warrior's own pride into the deadliest weapon against his kin. Your breath stills "
            "in awe: here is mastery far cleaner than Balrog whips."
        ),
        "options": [
            {
                "text": "Dissect every cadence of Glaurung's hypnotic voice, distilling raw dragon-glamour into principles of domination you will forge in gold.",
                "reactions": [
                    {
                        "text": "Listen closely: Glaurung never wastes breath arguing with Túrin's courage—he merely redirects his pride onto the wrong road and lets self-deception forge the chains! Translating that hypnotic cadence into crisp structural axioms, you depart into the dark holding the true blueprint of the Nine Rings.",
                        "next": "enc_139",
                        "des": ("Ring_Anchor", 0.50, "Guile_Candor", 0.45, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pGlaurung_Autonomy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Studying how smoothly eye-lock and half-truth shatter a hero who would laugh at twenty Orc-blades transforms your entire doctrine of rule. Why wrestle mortal wills with iron armies when one resonant vessel can make pride enforce its own enslavement?",
                        "next": "enc_139",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.06, ("Ring_Anchor", 0.30, -0.32)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pKhamul_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Yet even while marveling at his voice, you note Glaurung's fatal flaw: drunk on his own clever cruelty, he lets Túrin walk away alive to suffer longer—a theatrical vanity you follow northward into Brethil expecting blood to answer blood.",
                        "next": "enc_138",
                        "des": ("Autonomy_Fealty", 0.45, "pGlaurung_Autonomy", -0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pGlaurung_Autonomy", -0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Plant silent shadow-watchers around Nargothrond's looted treasury to watch how gold-lust rots Glaurung's discipline.",
                "reactions": [
                    {
                        "text": "Within weeks the Father of Dragons dismisses his Orc-guards and coils naked over Finrod's golden hoards like a jealous miser, proclaiming himself Dragon-king of Nargothrond. Seeing Morgoth's deadliest lieutenant succumb to hoarding greed convinces you his reign will end abruptly in the woods.",
                        "next": "enc_138",
                        "des": ("Order_Chaos", 0.45, "pGlaurung_Autonomy", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pGlaurung_Autonomy", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Your hidden forest watchers report swiftly that Glaurung has woven a second spell of pure golden fog over Túrin's wandering sister Nienor upon Amon Ethir — steering the doomed mortal siblings straight toward a tangled clash above the narrow limestone ravine of Cabed-en-Aras.",
                        "next": "enc_138",
                        "des": ("Guile_Candor", 0.45, "Morgoth_Echo", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pGlaurung_Autonomy", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Watching a creature of pure malice sleep atop heaps of useless gold cures you forever of petty avarice: treasure is not a mattress for monsters, but raw alloy and leverage to be hoarded silently against the fall of empires.",
                        "next": "enc_139",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch honeyed reports to Angband praising Glaurung's victory while subtly hinting that the Worm hoards Finrod's gold for himself.",
                "reactions": [
                    {
                        "text": "Your velvet dispatches sow instant frost between Angband's iron throne and Nargothrond's smoking caves. Morgoth begins distrusting his own dragon's soaring pride—ensuring that when Glaurung eventually marches into Brethil's ravines, no Balrog escort rides behind him to guard his belly.",
                        "next": "enc_138",
                        "des": ("Guile_Candor", 0.50, "p2Glaurung_Melkor_Sauron", 0.45, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Glaurung_Melkor_Sauron", 0.14),
                            ("pGlaurung_Autonomy", 0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Morgoth coldly rewards your sharp northern vigilance with restored iron cipher-keys to Angband's eastern supply-vaults — never once realizing you have just neutralized his proudest rival captain without drawing a single blade or risking one spark of your own restored strength.",
                        "next": "enc_139",
                        "des": ("pMelkor_Order", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pMelkor_Order", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Gothmog_Melkor_Sauron", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Glaurung catches scent of your ink-stained ravens wheeling above the Narog and bellows a plume of furious fire across the valley—confirming that your quiet rivalry with the Father of Dragons will end only when one of you outlives the other.",
                        "next": "enc_138",
                        "des": ("Domination_Mercy", 0.40, "FairForm_Terror", -0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pGlaurung_Autonomy", -0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Slip unseen into Finrod's cooling side-forges while Glaurung slumbers atop the main vault, claiming Noldorin ring-molds from the ash.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.20, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.20, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Silent as falling soot, you gather unbroken crucibles of Valinorean silver-alloy and Finrod's subtle gem-setting chisels right beneath the snoring dragon's nose. Centuries before Ost-in-Edhil's hammers ring, the exact Noldorin techniques of Finrod and Celebrimbor rest safely in your sleeve.",
                        "next": "enc_138",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.45, 0.10, ("Guile_Candor", 0.30, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("pFinrod_Craft", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Standing inside the scorched smithy where Finrod once hammered clean star-silver awakens a brief, austere ache for the pure craft you knew in Aulë's house—before you seal the salvaged molds in black cloth and glide back toward Taur-nu-Fuin.",
                        "next": "enc_139",
                        "des": ("pAule_Craft", 0.45, "Domination_Mercy", -0.35, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pAule_Craft", 0.10),
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "A loose silver ingot clinks faintly upon cracked marble; Glaurung's great yellow eye-slit opens half an inch through drifting gold-dust, watching your cloaked figure slip away with cold, knowing amusement — as though the proud dragon enjoys sharing a secret theft from Morgoth's coffers.",
                        "next": "enc_138",
                        "des": ("pGlaurung_Autonomy", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pGlaurung_Autonomy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_138",
        "title": "Death of the Father of Dragons at Cabed-en-Aras",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Above the roaring white gorge of Cabed-en-Aras, where the Taeglin plunges between "
            "moss-hung limestone shelves, the impossible erupts in scalding blood and black steam. "
            "Dragging his immense armored bulk across the narrow ravine in swollen pride, Glaurung "
            "exposes his pale underside for three fatal heartbeats—and from beneath the cliff's "
            "lip, Túrin Turambar drives the black meteor-blade Gurthang straight to the hilt into "
            "the Father of Dragons! Boiling venom chars the riverside ferns as the monster thrashes "
            "across the ridge; yet with his dying gasp, Glaurung lifts the spell of amnesia from "
            "Nienor's eyes, shattering brother and sister alike in mutual horror before his yellow "
            "glare films grey in death. Morgoth's grandest living terror lies cooling in a woodland "
            "gorge—undone by one hidden mortal sword."
        ),
        "options": [
            {
                "text": "Pace the smoking cliff-rim after the mortals perish, drawing the stark engineering lesson of Glaurung's unguarded belly.",
                "reactions": [
                    {
                        "text": "Here lies fifty tons of Morgoth's proudest malice, gutted by four feet of black iron because pride made him sprawl across an unmapped ditch! Walking back toward Taur-nu-Fuin, you etch the law into iron: true sovereignty never bets its survival on monstrous bulk or unguarded flanks.",
                        "next": "enc_139",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pGlaurung_Autonomy", -0.08),
                        ],
                    },
                    {
                        "text": "Stooping beside the cooling cliff where Gurthang drank both dragon-blood and Túrin's own life, you weigh the terrifying potency of star-iron shaped by spiteful smiths. Even a fallen Vala's masterpiece dies when hubris forgets the sharpness of desperate mortal hands.",
                        "next": "enc_139",
                        "des": ("Craft_Sorcery", 0.45, "Domination_Mercy", -0.35, 0.06, ("Order_Chaos", 0.30, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "With Glaurung dead on the Taeglin's stones and Gothmog's Balrogs thinning in every siege, the long tally in your head clicks cleanly into place: one by one, Morgoth's rivals for second place are erasing themselves, leaving the chessboard empty for Mairon alone.",
                        "next": "enc_139",
                        "des": ("Guile_Candor", 0.45, "p2Gothmog_Melkor_Sauron", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("pMelkor_Order", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Seal a vial of Glaurung's cooling dark venom and scorched scale-ash to study how Morgoth bound spirit into flesh.",
                "reactions": [
                    {
                        "text": "As the black ichor hisses inside your lead flask, you feel a dying tremor of Melkor's own poured-out power evaporating back into marred rock. Living monsters leak their maker's strength when pierced—whereas pure gold hammered in volcanic fire will hold spirit tight through ages without rotting.",
                        "next": "enc_139",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "The acrid dragon-ash stains your fingertips obsidian-black, waking dark necromantic harmonies that whisper of binding terror directly into weapons and cold rings of power. Tucking the heavy vial inside your mantle, you glide back toward Taur-nu-Fuin's listening dark.",
                        "next": "enc_139",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.45, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pUngoliant_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Even in cooling death, Glaurung's black sizzling venom recoils faintly from your ungloved fingertips as if recognizing a colder, far more patient predator stepping calmly over his smoking carcass. You pour the last drop onto the moss and turn north — finished with dragons forever.",
                        "next": "enc_139",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pGlaurung_Autonomy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Contemplate the terrible symmetry of Túrin and Nienor's ruin—marveling how cleanly a single placed lie outlived the dragon who spoke it.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.20, "Domination_Mercy", "Greater Than or Equal To", -0.35),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.25, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Glaurung died with a sword in his ribs, yet his last whispered truth killed both the dragon-slayer and his unborn child without lifting another claw! Standing in chilling awe above the rushing gorge, you swear never to underestimate the surgical force of timed revelation.",
                        "next": "enc_139",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.40, 0.10, ("FairForm_Terror", 0.0, -0.28)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pThingol_Guile", 0.10),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Yet looking down at the quiet foam where Nienor threw herself away, an unexpected flicker of ancient Mairon recoils from the sterile ugliness of Morgoth's curse: ruin for ruin's sake builds no tower, tills no field, and governs nothing.",
                        "next": "enc_139",
                        "des": ("Domination_Mercy", -0.45, "Morgoth_Echo", -0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("Order_Chaos", 0.10),
                            ("pAule_Mercy", -0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "With Húrin's children dead and the father soon to be loosed in bitter madness upon Doriath, the entire western half of Beleriand is poised to rot from inside. You return to Taur-nu-Fuin ready to tally the final collapse.",
                        "next": "enc_139",
                        "des": ("Morgoth_Echo", 0.40, "pMelian_Order", -0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pMelian_Order", -0.08),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_139",
        "title": "Watching Morgoth Spend His Captains — Hoarding Strength in the Dark",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Back inside your hidden basalt eyrie above the poisoned pines of Taur-nu-Fuin, you "
            "spread a single black slate ledger beneath a steady oil-lamp. Across Beleriand the "
            "Eldar bleed from every broken artery: Fingon dead beneath the Hill of Slain, the "
            "Falas burned to salted ash, Nargothrond gutted, and Húrin's tragic house shattered. "
            "Yet your cool eyes read deeper than the wreckage. To purchase these spiteful "
            "victories, Morgoth has burned through Orc-hosts, bled his Balrogs, lost Glaurung "
            "to one mortal blade, and dispersed his own native Valarin majesty outward into "
            "stone, curse, and beast until he can scarcely leave his subterranean iron throne. "
            "Meanwhile your wolf-wound has knitted spotless, and your fëa stands wholly unspent. "
            "As Doriath and hidden Gondolin enter their final dusk, you decide how to poise your "
            "hoarded power for the coming ruin of Beleriand."
        ),
        "options": [
            {
                "text": "Hoard your unspent Maia fire behind disciplined silence, letting Morgoth exhaust himself against Doriath and Gondolin.",
                "reactions": [
                    {
                        "text": "Let Gothmog trade his remaining Balrogs for Gondolin's towers, and let Morgoth drain his last radiance cursing broken kingdoms! Locking your slate ledger shut, you conserve every spark of your restored power—patiently preparing to outlast your master and inherit Middle-earth intact.",
                        "next": "enc_140",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.45, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_10_ruin_beleriand"],
                        "deactivate_spools": ["spool_09_nirnaeth_dragons"],
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", -0.08),
                            ("pMelkor_Fealty", 0.12),
                            ("Morgoth_Echo", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Austere silence inside the pine-dark of Dorthonion becomes your sharpest unassailable fortress. Neither Angband's frantic iron heralds nor Beleriand's dying Elven kings guess how completely your strength has returned — positioning you cleanly above the approaching storm as the First Age lurches toward its end.",
                        "next": "enc_140",
                        "des": ("Guile_Candor", 0.45, "pMelkor_Fealty", 0.40, 0.06, ("Autonomy_Fealty", 0.35, -0.30)),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_10_ruin_beleriand"],
                        "deactivate_spools": ["spool_09_nirnaeth_dragons"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Even while holding your restored fire wholly apart from Morgoth's wasteful campaigns, you keep one sharp invisible tether upon Angband's northern roads — ready to step cleanly out of shadow the instant Doriath's Girdle cracks or Gondolin's secret mountain gate finally betrays itself.",
                        "next": "enc_140",
                        "des": ("Order_Chaos", 0.45, "pMelian_Order", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_10_ruin_beleriand"],
                        "deactivate_spools": ["spool_09_nirnaeth_dragons"],
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pMelian_Order", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Re-enter Angband's outer councils behind a spotless mask of dutiful loyalty, quietly binding orphaned captains to your own seal.",
                "reactions": [
                    {
                        "text": "With Glaurung dead and Gothmog consumed by pride, Angband's quartermasters and spy-masters welcome back the cool voice of order with desperate relief. Bowing smoothly before Morgoth's shadowed throne, you quietly rewire the entire eastern logistics network to answer your private cipher first.",
                        "next": "enc_140",
                        "des": ("Guile_Candor", 0.50, "pMelkor_Order", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_10_ruin_beleriand"],
                        "deactivate_spools": ["spool_09_nirnaeth_dragons"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pMelkor_Order", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Standing once more beside Angband's iron maps reminds you how deeply Morgoth's malice still resonates inside your bones. Yet even as you lend your cold genius to his closing wars, every lieutenant you promote owes loyalty strictly to Gorthaur.",
                        "next": "enc_140",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_10_ruin_beleriand"],
                        "deactivate_spools": ["spool_09_nirnaeth_dragons"],
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Gothmog glowers across the obsidian table as you quietly reclaim authority over intelligence and supply without asking his leave. Let the Balrog break his black axe on Gondolin's white walls; when the dust clears, Angband's true heir will still stand unbroken.",
                        "next": "enc_140",
                        "des": ("pGothmog_Order", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_10_ruin_beleriand"],
                        "deactivate_spools": ["spool_09_nirnaeth_dragons"],
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Synthesize Finrod's metallurgy, Glaurung's will-binding, and Aulëan geometry into your first private blueprints of sovereign rings.",
                "reactions": [
                    {
                        "text": "Beneath the oil-lamp's amber circle, charcoal lines resolve into something never conceived in Utumno or Angband: instead of dispersing one's spirit into clumsy monsters or whole continents as Morgoth does, concentrate sovereign will inside a single incorruptible hoop of gold—and link lesser bands beneath it!",
                        "next": "enc_140",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.45, 0.10, ("Order_Chaos", 0.30, -0.32)),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_10_ruin_beleriand"],
                        "deactivate_spools": ["spool_09_nirnaeth_dragons"],
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Your sketched geometry marries dragon-hypnosis to Aulëan alloy so cleanly that your fingers tremble with pure architectural rapture. Let Beleriand sink beneath Morgoth's final tantrums; you now hold the design that will govern the coming Age of Men and Elves.",
                        "next": "enc_140",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.45, 0.06),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_10_ruin_beleriand"],
                        "deactivate_spools": ["spool_09_nirnaeth_dragons"],
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Folding the dark architectural blueprint safely inside a sealed obsidian tube, you feel a cold thrill of sorcery braiding neatly alongside smithcraft: sovereign rings forged in secret fire will bind proud mortal kings without ever needing a single Balrog whip or bloated dragon's belly.",
                        "next": "enc_140",
                        "des": ("Domination_Mercy", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_10_ruin_beleriand"],
                        "deactivate_spools": ["spool_09_nirnaeth_dragons"],
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("Morgoth_Echo", 0.08),
                            ("pKhamul_Anchor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Gaze southwest toward Melian's trembling Girdle, weighing whether any unmarred order can survive Morgoth's closing madness.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.25, "Morgoth_Echo", "Less Than or Equal To", 0.35),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "Domination_Mercy", "Less Than or Equal To", 0.40),
                "reactions": [
                    {
                        "text": "Far beyond the blackened pines, Doriath's silver mist still shimmers like an echo of the First Theme before Melkor broke the music. Watching your master consume every living thing in Beleriand fills you with cold revulsion—stirring a quiet resolve to build, not merely burn, when his throne falls.",
                        "next": "enc_140",
                        "des": ("pMelian_Fair", 0.45, "Domination_Mercy", -0.40, 0.10, ("Morgoth_Echo", -0.15, -0.32)),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_10_ruin_beleriand"],
                        "deactivate_spools": ["spool_09_nirnaeth_dragons"],
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.12),
                            ("pMelian_Fair", 0.12),
                            ("pMelian_Order", 0.10),
                        ],
                    },
                    {
                        "text": "You mark how Melian's single unbroken song shielded an entire kingdom longer than Fingon's armies or Finrod's stone vaults—until Thingol's greed for the Silmaril invited doom inside. Stepping into Beleriand's final dusk, you resolve to study her craft before Doriath falls.",
                        "next": "enc_140",
                        "des": ("pMelian_Order", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_10_ruin_beleriand"],
                        "deactivate_spools": ["spool_09_nirnaeth_dragons"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pMelian_Order", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even as faint remorse tugs at the memory of Mairon, cold pragmatism seals your cloak against the mountain wind: Doriath and Gondolin are already marked for ash, and only an architect with eyes wide open will survive the coming wrath of the West.",
                        "next": "enc_140",
                        "des": ("Autonomy_Fealty", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_10_ruin_beleriand"],
                        "deactivate_spools": ["spool_09_nirnaeth_dragons"],
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pEonwe_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_09_encounters(start_index: int = 124) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_09_nirnaeth_dragons",
        specs=SPOOL_09_SPECS,
        start_creation_index=start_index,
        act_num=9,
    )


