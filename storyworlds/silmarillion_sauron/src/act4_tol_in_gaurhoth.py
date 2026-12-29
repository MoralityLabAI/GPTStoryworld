#!/usr/bin/env python3
"""Act IV · Tol-in-Gaurhoth and the War of Wrath (enc_042 .. enc_055).
From the disguised company of Finrod Felagund on the Sirion causeway,
the Song of Wizardry, Lúthien and Huan at the bridge, vampire flight to
Taur-nu-Fuin, and the shattering of Thangorodrim to Eönwë's judgment."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


ACT4_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_042",
        "title": "Ten Orc-Clad Strangers on the Causeway",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.95,
            "FairForm_Terror", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Mist coils thick over the foaming waters of Sirion where Finrod's old white tower "
            "Minas Tirith now frowns in blackened stone as Tol-in-Gaurhoth, the Isle of Werewolves. "
            "From the high narrow embrasure you watch the western causeway with sleepless clarity, "
            "weighing every patrol that passes between Dorthonion and the shadowed vale. Below, ten "
            "Orc-clad strangers march in close, silent file behind two veiled scouts — jagged iron "
            "helms pulled low, battered bucklers slung across dark mail. Yet no Orc-company from "
            "Angband walks with such measured balance, nor hastens past your watchtower without "
            "halting to render tally and tribute. Through the fog a fine tremor brushes your spirit: "
            "an Noldorin veil of glamour, subtle as spun silver, straining to hide bright blood and "
            "an urgent northern errand beneath borrowed filth."
        ),
        "options": [
            {
                "text": "Loose your hunting-packs across both ends of the bridge and drag the whole company before your throne in chains.",
                "reactions": [
                    {
                        "text": "Snarling shadow-wolves close the causeway before the strangers can clear the northern arch. Iron spears ring briefly against fang and claw before sheer numbers pin every mail-clad wrist; stripped of their jagged helms in your hall, Elven faces blaze with cold defiance, and one tall captain steps silently forward.",
                        "next": "enc_043",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", 0.08),
                            ("pAwe_Sauron", 0.10),
                            ("pTrust_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Your hounds drive the disguised band onto the wet basalt courtyard without shedding a drop of their blood prematurely. You note the discipline with which they shield one rougher, broader companion — not an Elf at all, you suspect, but a mortal Man walking on a king's errand.",
                        "next": "enc_043",
                        "des": ("Order_Chaos", 0.45, "pRead_Melkor", 0.30, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.06),
                            ("pAwe_Sauron", 0.08),
                            ("Guile_Candor", 0.06),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                    {
                        "text": "As the werewolves tear away their blackened cloaks, a sudden burst of Elven light singes your nearest pack-leader. Beneath the tattered Orc-gear gleams the proud bearing of the House of Finarfin, stirring an ancient dark relish in your memory of Alqualondë's unpaid blood-debt.",
                        "next": "enc_044",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.35, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("pAwe_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Sound the iron horn of inspection and challenge their captain in Black Speech, testing how deftly his glamour holds.",
                "reactions": [
                    {
                        "text": "The company halts as one, and their leader answers your guttural challenge in passable Orc-tongue — yet the cadence beneath his voice betrays the high vowels of Valinor. Amused by his poise, you summon them into the great hall to measure your wizardry against his.",
                        "next": "enc_043",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pAwe_Sauron", 0.08),
                            ("FairForm_Terror", 0.06),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                    {
                        "text": "Your cold interrogation probes every crack in their borrowed skins until the false Orc-masks shudder like reflections on broken water. Rather than draw steel in vain, the tall captain lifts his gaze to your spire and prepares his voice for an older duel of power.",
                        "next": "enc_044",
                        "des": ("pAwe_Sauron", 0.40, "Domination_Mercy", 0.35, 0.05, ("Guile_Candor", 0.25, -0.25)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pAwe_Sauron", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("p2Melkor_Fealty_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Their captain answers without flinching, and even through the filthy Orc-helm you sense a noble craftsman's calm that recalls better ages before the Darkening. You order your guards to hold their blades and bring the intruders intact before your black dais.",
                        "next": "enc_043",
                        "des": ("FairForm_Terror", 0.40, "pRemorse_Sauron", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pRemorse_Sauron", 0.06),
                            ("pResonance_Sauron", 0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Descend in fair, veiled guise to the gatehouse yourself, reading the harmonic weave of their disguise before striking.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.00, "Guile_Candor", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.25, "pRead_Melkor", "Greater Than or Equal To", 0.10),
                "reactions": [
                    {
                        "text": "Before you lift a finger, your disciplined ear reads every overtone in the Noldorin illusion — the silver signature of Nargothrond's king, Finrod Felagund himself! Stepping from the archway in cool authority, you close the portcullis behind them and trap a monarch without losing a single hound.",
                        "next": "enc_043",
                        "des": ("Order_Chaos", 0.50, "FairForm_Terror", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pAwe_Sauron", 0.12),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Walking among the bewildered captives like a tall pale prince of forgotten days, you pluck the false Orc-glamour apart thread by thread. The Noldor recoil in chilled amazement, recognizing no brute captain of Angband, but a fallen Maia who remembers the light of Aman.",
                        "next": "enc_044",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.35, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pAwe_Sauron", 0.10),
                            ("pResonance_Sauron", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "You study the mortal Man hidden amidst the Elven shields and note the glint of a strange green-eyed ring beneath his gauntlet. Though you hold your hand for now, you seal the river-gates and summon their leader into the vaulted throne-chamber.",
                        "next": "enc_044",
                        "des": ("Ring_Anchor", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pAwe_Sauron", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Weave a sudden fog of dread and shadow-phantoms around the bridge so terror cracks their illusion before they reach your doors.",
                "reactions": [
                    {
                        "text": "Chill wraith-mist pours from the tower's arrow-slits, turning Sirion's roar to muffled weeping. The disguised warriors stagger as phantoms claw at their sight; only their tall captain stands unbowed, raising a clear answering melody that cuts straight into your dark hall.",
                        "next": "enc_044",
                        "des": ("Craft_Sorcery", -0.45, "FairForm_Terror", -0.35, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pAwe_Sauron", 0.12),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Your sorcery rips the Orc-masks from their faces like wet parchment, hurling the travelers onto their knees amidst the howling wolves. Yet the bright Noldorin fire in their leader's eyes refuses to blink, turning capture into a formal duel of wills.",
                        "next": "enc_043",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("pTrust_Sauron", 0.08),
                            ("pAwe_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Even through the choking dread-mist, the tall captain's steady voice shields his mortal companion from utter madness upon the wet causeway. Impressed despite your cold scorn, you call off the wailing phantoms and beckon the veiled Elf-lord upward to test whose song commands this ruined tower.",
                        "next": "enc_043",
                        "des": ("Autonomy_Fealty", 0.40, "pAwe_Sauron", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.08),
                            ("Craft_Sorcery", -0.06),
                            ("pAwe_Sauron", 0.10),
                            ("pRemorse_Sauron", -0.04),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_043",
        "title": "The Song of Wizardry — Shifting Shapes of Power",
        "acceptability": make_gate_and(
            "Craft_Sorcery", "Greater Than or Equal To", -0.95,
            "Order_Chaos", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Before your black throne in the vaulted heart of Tol-in-Gaurhoth, the disguised Noldorin "
            "captain steps forward alone while his silent companions form a tight ring around the "
            "hooded mortal behind him. You need no iron blade to strip away a secret; you raise your "
            "voice in the ancient Song of Wizardry — cold chords of piercing, opening, uncovering, "
            "and betrayal, resonant with the dark dissonance learned beneath Utumno's vaults. Instantly "
            "Finrod Felagund sways and answers with a bright, fierce counter-song of staying and "
            "resistance: strength like a tower, secrets kept unbroken, trust unshaken, shifting shape "
            "and snapping chains. Backward and forward rocks the great stone hall as Elven light "
            "clashes against Maia will; torches flatten sideways, wolves whimper against the walls, "
            "and for one trembling measure the distant songbirds of Nargothrond echo through the gloom."
        ),
        "options": [
            {
                "text": "Press the duel with cold architectural precision, weaving a tightening lattice of uncovering chords around every cadence he sings.",
                "reactions": [
                    {
                        "text": "You refuse to roar like Morgoth; instead you lock each bright Noldorin phrase inside an unforgiving mathematical counterpoint. Finrod's voice strains until blood beads upon his lip, and his shimmering tower of song fractures into jagged shards before your steady iron cadence.",
                        "next": "enc_045",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pAwe_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Your tight harmonic vise tears away every ragged Orc-illusion at once, leaving twelve proud, bright-eyed captives blinking in the red torchlight. Finrod drops to one knee upon the basalt flagstones, gasping yet unbroken, his stubborn courage burning an uneasy imprint into your cool triumph.",
                        "next": "enc_046",
                        "des": ("pAwe_Sauron", 0.45, "FairForm_Terror", 0.30, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pAwe_Sauron", 0.10),
                            ("FairForm_Terror", 0.06),
                            ("pRemorse_Sauron", 0.04),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Sensing the mortal Man's pounding pulse behind Finrod's shield, you bend one sharp harmonic sideways to shatter the Elf's guard. Finrod collapses to the black slate, spending his last breath of power to keep his companions' true names sealed from your probe.",
                        "next": "enc_045",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pAwe_Sauron", 0.10),
                            ("pTrust_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash the raw shadow-thunder of Angband, drowning Nargothrond's birdsong beneath the howling of wolves and rending iron.",
                "reactions": [
                    {
                        "text": "Darkness pours from your throat like molten slag, crushing the remembered scent of pearl-shores and western winds beneath the shriek of Angband's chains. Finrod reels backward and falls upon the flagstones, his silver aura guttered to embers as your wolves close around the beaten company.",
                        "next": "enc_045",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.12),
                            ("pTrust_Sauron", 0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Your monstrous crescendo cracks two granite columns and batters Finrod to the floor, yet even as darkness swallows his song, his fierce loyalty to the nameless mortal beneath his cloak defies your terror and leaves you hungry to break them slowly.",
                        "next": "enc_046",
                        "des": ("Domination_Mercy", 0.45, "Craft_Sorcery", -0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("pAwe_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "The abyssal note costs far more of your hard-won calm than you expected; when the dark echo finally dies and the beaten captives lie stripped upon the black stones, you taste the bitter copper smoke of Morgoth's own bottomless malice lingering heavily upon your tongue.",
                        "next": "enc_045",
                        "des": ("p2Melkor_Fealty_Sauron", 0.40, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("Order_Chaos", -0.06),
                            ("FairForm_Terror", -0.08),
                            ("pAwe_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Twist his own imagery of shifting shape against him, luring his song into a mirror-labyrinth of doubt and self-betrayal.",
                "reactions": [
                    {
                        "text": "Every shape Finrod sings — hawk, stag, swift river, snapping chain — you mirror in sleek silver mockery until his own melody turns inward and binds his breath. He sinks to the stone unmarked by whip or fang, defeated by pure subtlety.",
                        "next": "enc_045",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pAwe_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "As your mirror-song peels back his wardings, Finrod glimpses not a mindless fiend of Morgoth, but a gleaming fallen peer of Aman. That sudden recognition rattles his focus just long enough for your dark chord to topple his defense.",
                        "next": "enc_046",
                        "des": ("pResonance_Sauron", 0.40, "Guile_Candor", 0.35, 0.05, ("FairForm_Terror", 0.30, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pResonance_Sauron", 0.08),
                            ("pAwe_Sauron", 0.08),
                            ("Domination_Mercy", 0.04),
                        ],
                    },
                    {
                        "text": "Though your glittering labyrinth breaks his disguise and reveals high Noldorin princes gathered around a fierce, weathered mortal ranger, the sheer strength of Finrod's oath-bound will snaps your final probe clean off — keeping their true names and secret errand sealed even in bitter defeat.",
                        "next": "enc_046",
                        "des": ("Autonomy_Fealty", 0.40, "pAwe_Sauron", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pAwe_Sauron", 0.10),
                            ("Domination_Mercy", 0.06),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Sing an older chord remembered from Aulë's halls — reminding Finrod that you once shaped the very stones of Eldamar.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.05, "Order_Chaos", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("pRemorse_Sauron", "Greater Than or Equal To", -0.10, "FairForm_Terror", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "At the deep brass resonance of Aulë's anvil, Finrod freezes in stunned grief — for he knows the house from which you fell. His defense falters not from terror, but from sorrow, and he falls silent before your dais without curse or hatred.",
                        "next": "enc_046",
                        "des": ("Craft_Sorcery", 0.45, "pRemorse_Sauron", 0.45, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pRemorse_Sauron", 0.10),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "The ancient Valarin harmonic overwhelms Finrod's Elven mastery by sheer weight of origin, collapsing his tower of song into ringing quiet. Yet hearing your own forgotten voice fills you with cold, sharp regret that you quickly lock behind iron doors.",
                        "next": "enc_045",
                        "des": ("Order_Chaos", 0.45, "p2Aule_Hope_Mairon", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("pAwe_Sauron", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Finrod catches the uncorrupted Valarin brilliance humming inside your ancient chord and whispers a single stunned, heartbreaking question in high Quenya before your Orc-guards seize his arms — reminding you sharply of everything you surrendered merely to rule a wet isle of howling wolves.",
                        "next": "enc_046",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pRemorse_Sauron", 0.10),
                            ("pResonance_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pRepentance_Sauron", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_044",
        "title": "The Song of Wizardry — Blood on White Swans",
        "acceptability": make_gate_and(
            "Morgoth_Echo", "Greater Than or Equal To", -0.95,
            "Guile_Candor", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "The duel of song reaches its breaking crest. Finrod Felagund pours all the grace of "
            "Elvenesse into his melody until even your blackened vaults seem to open upon starlit "
            "Nargothrond and the pearl-pale beaches of Aman beyond the western foam. Brute thunder "
            "will not crack such purity — so you reach deeper, into the secret wound every exiled "
            "Noldo carries across the Grinding Ice. Your voice drops to a cold, searing whisper of "
            "gathering gloom in Valinor: of lamplit havens turned red, of white swan-ships seized by "
            "kindred hands, of sea-birds shrieking above slaughtered Teleri while the bitter wind "
            "wails and the ice mutters in the mouths of the Sea. Finrod's golden eyes widen in "
            "unspeakable anguish as his bright tower of song cracks from keystone to base."
        ),
        "options": [
            {
                "text": "Drive the knife of Alqualondë home until Finrod collapses senseless before your throne, stripping every vestige of his disguise.",
                "reactions": [
                    {
                        "text": "Thunder rolls beneath your final chord as the memory of the Kinslaying breaks Finrod's shield clean apart. He falls face-down before the black dais; stripped of Orc-mail and glamour, twelve proud prisoners stand naked in the torchlight — Noldor of high blood and one grim mortal Man.",
                        "next": "enc_045",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pAwe_Sauron", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Finrod hits the basalt floor with blood upon his lips, yet even in agony his hand drags his mortal comrade behind his fallen shoulder. You realize with cold exhilaration that their secret errand north must strike at Angband itself.",
                        "next": "enc_045",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pAwe_Sauron", 0.10),
                            ("pTrust_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "The sheer relentless cruelty of your song leaves the vaulted hall hushed in cold horror; even your snarling wolves flatten their ears as Finrod rises shakily upon trembling knees to meet your gaze, his spirit deeply wounded yet strangely purified by owning his people's grief.",
                        "next": "enc_046",
                        "des": ("pAwe_Sauron", 0.40, "pRemorse_Sauron", 0.35, 0.04, ("Morgoth_Echo", 0.20, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pAwe_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.06),
                            ("pRemorse_Sauron", 0.04),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Halt your curse at the edge of ruin and mock the Valar's hypocrisy — arguing that Morgoth merely exposed the rot already inside Aman.",
                "reactions": [
                    {
                        "text": "Your bitter logic cuts almost as sharply as your sorcery. Finrod's chant falters under the weight of unanswerable history, and your guards bind him smoothly before he can rally — though his eyes still burn with refusal to equate exile with tyranny.",
                        "next": "enc_045",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pAwe_Sauron", 0.08),
                            ("pRead_Melkor", 0.06),
                        ],
                    },
                    {
                        "text": "'We fell through pride, and we pay in blood,' Finrod breathes upon his knees, 'yet we did not kneel to the destroyer of the Light.' His quiet answer lingers uncomfortably in your ears long after the iron dungeon-doors slam shut.",
                        "next": "enc_046",
                        "des": ("pRemorse_Sauron", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pAwe_Sauron", 0.08),
                            ("pRepentance_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Debating theology with a fallen prince satisfies your cold intellect while breaking the cohesion of his followers. Bound and silent, the Noldor and their mortal companion are marched down the spiral steps into the dark beneath the tower.",
                        "next": "enc_045",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.30, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.06),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Fold the grief of Alqualondë into a silent mental snare, fishing quietly through Finrod's stunned memory for their destination.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "pAwe_Sauron", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "pResonance_Sauron", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Your silver probe slips past Finrod's trembling guard just far enough to catch a blinding flash of three jewels and an oath sworn beneath green trees — then his will snaps shut like iron shutters, leaving you certain their quest touches Morgoth's Crown.",
                        "next": "enc_046",
                        "des": ("Guile_Candor", 0.50, "Ring_Anchor", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pAwe_Sauron", 0.10),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                    {
                        "text": "Touching the raw depth of Finrod's selfless love for a mortal friend jolts your own cold spirit like sudden lightning. You pull back sharply, shaken by how fiercely loyalty can endure inside a defeated mind, and consign them to the lower pit.",
                        "next": "enc_046",
                        "des": ("pResonance_Sauron", 0.45, "pRemorse_Sauron", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("FairForm_Terror", 0.08),
                            ("pRepentance_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "You harvest fragments of Nargothrond's secret layout even as Finrod slams the gate of his mind in your face. Richer in intelligence yet denied their names, you order the dungeon-pit unsealed to break their stubbornness by slower means.",
                        "next": "enc_045",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pTrust_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_045",
        "title": "The Pit Beneath the Watchtower",
        "acceptability": make_gate_and(
            "Domination_Mercy", "Greater Than or Equal To", -0.95,
            "Order_Chaos", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Far beneath the dark spire of Tol-in-Gaurhoth lies a sunken pit hollowed from wet river-"
            "rock, where Sirion's muffled rush beats like a distant heart through the damp stone. "
            "Twelve prisoners sit chained along the black wall — eleven high Noldor and one weathered "
            "mortal Man — yet neither lash nor cold interrogation has drawn a single name or errand "
            "from their lips. You know by the fallen prince's bearing that he is great among Nargothrond's "
            "lords, and that Morgoth would reward his secrets richly; yet if you kill them all at once, "
            "their silence dies unbroken. Night by night the iron grate stands ready above the dark. "
            "A single werewolf loosed into the pitch-black pit can measure what terror cannot buy in "
            "daylight — or reveal an unexpected steel inside the dark."
        ),
        "options": [
            {
                "text": "Send a werewolf down into the pitch-black pit each midnight to devour one captive until the survivors confess.",
                "reactions": [
                    {
                        "text": "Night after dreadful night, red eyes glide through the dungeon-grate and wet jaws close in the dark. Ten faithful Elf-lords die without betraying either king or mortal companion, until only Finrod and the ragged Man remain chained beside cold bones — and then a sudden thunder of snapping iron shakes the shaft.",
                        "next": "enc_048",
                        "des": ("Domination_Mercy", 0.50, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("pRemorse_Sauron", -0.12),
                            ("pTrust_Sauron", 0.08),
                            ("pAwe_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your methodical cruelty empties the wall one chain at a time, yet their unbroken silence grates against your pride like rust on steel. When at last the wolf leaps for the mortal Man, an agonizing howl erupts from the dark — followed by a distant woman's voice singing upon the bridge above.",
                        "next": "enc_047",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("pDefiance_Sauron", 0.10),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Draugluin's brood feast beneath the tower while you pace the high stair listening for a single broken whisper that never comes. Before dawn on the eleventh night, the wolf sent into the pit falls silent forever — slain bare-handed by a dying king.",
                        "next": "enc_048",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pAwe_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Separate the mortal Man from the Elves and question each by cold psychological leverage rather than feeding them to beasts.",
                "reactions": [
                    {
                        "text": "Your wardens try to drag the mortal apart, yet Finrod strains against his shackles with terrifying luminance, swearing an ancient oath of blood to Barahir's son. Before your wolves can force them apart, a sudden silver melody rings across the river-bridge outside.",
                        "next": "enc_047",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", -0.04),
                            ("pAwe_Sauron", 0.08),
                            ("pDefiance_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "You offer the starving Elves clean bread and swift parley in exchange for the mortal's true errand — yet not one bends. Furious at the wasted patience, Draugluin's kennel-master slips a lone wolf down the grate, triggering a desperate, fatal clash in the dark.",
                        "next": "enc_048",
                        "des": ("FairForm_Terror", 0.40, "Domination_Mercy", -0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pRemorse_Sauron", 0.08),
                            ("pAwe_Sauron", 0.06),
                            ("pRepentance_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Observing the fierce, unbreakable bond between immortal Elven prince and ragged mortal Man teaches you far more about Men's strange, reckless fire than any Angband torture-rack ever could — a sobering lesson abruptly interrupted as sentinel-wolves bay in sudden panic along the misty western span.",
                        "next": "enc_047",
                        "des": ("pRead_Melkor", 0.35, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pRemorse_Sauron", 0.04),
                            ("pDefiance_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch a swift vampire-messenger to Angband announcing the capture of a high Noldorin lord, awaiting Morgoth's own inquisitors.",
                "reactions": [
                    {
                        "text": "Thuringwethil's great bat-wings vanish northward over Ard-galen, yet while you await Morgoth's seal, your restless packs grow hungry beneath the waxing moon. Blood is already spilled in the pit before Draugluin limps upward bearing far darker tidings from the outer bridge.",
                        "next": "enc_048",
                        "des": ("pTrust_Sauron", 0.45, "p2Melkor_Fealty_Sauron", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pTrust_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Autonomy_Fealty", -0.08),
                            ("Order_Chaos", 0.06),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Keeping strict protocol wins Morgoth's distant approval while buying no quiet inside your own fortress. Before any escort from Thangorodrim can cross the passes, a piercing Elven song floats across the misty Sirion and stops every wolf's breath.",
                        "next": "enc_047",
                        "des": ("Order_Chaos", 0.40, "Autonomy_Fealty", -0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", -0.06),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("pDefiance_Sauron", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "Gothmog's agents in Angband sneer that the Sorcerer of Sirion cannot even wring a name from twelve bound Elves without crying to his master. Stung by the report, you tighten the siege on the pit — just as an impossible song breaks over the bridge.",
                        "next": "enc_047",
                        "des": ("pRivalry_Sauron", 0.45, "Autonomy_Fealty", 0.30, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pRivalry_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pTrust_Sauron", 0.06),
                            ("pAwe_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Descend to the pit alone in luminous fair form and offer Finrod an honorable bargain: surrender the mortal's quest and save his loyal ten.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.15, "Guile_Candor", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.00, "pAwe_Sauron", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Finrod lifts his bruised face toward your serene radiance and sees straight through the velvet offer. 'A king who trades his oath for breath is already a thrall,' he replies gently. Before you can answer, a crystal voice rings out across the causeway above.",
                        "next": "enc_047",
                        "des": ("FairForm_Terror", 0.45, "pRemorse_Sauron", 0.40, 0.08, ("Domination_Mercy", -0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pRemorse_Sauron", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pAwe_Sauron", 0.08),
                            ("pRepentance_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your honeyed logic fails to turn Finrod, yet it sows a momentary tremor among his weary companions before his calm eyes steady them again. Leaving them to the darkness, you ascend the tower — only to meet Draugluin staggering through the upper doors.",
                        "next": "enc_048",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("pAwe_Sauron", 0.06),
                            ("pDefiance_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Standing face to face with Finrod's quiet nobility reminds you uncomfortably of the uncorrupted Elves you once envied in Aman. You climb back into the cold night air determined to prove your will stronger — just as Lúthien's song shatters the river-mist.",
                        "next": "enc_047",
                        "des": ("pResonance_Sauron", 0.40, "p2Aule_Hope_Mairon", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.08),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("pRemorse_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_046",
        "title": "Finrod's Broken Chains",
        "acceptability": make_gate_and(
            "pAwe_Sauron", "Greater Than or Equal To", -0.95,
            "Domination_Mercy", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "A sound you never believed possible shatters the dead silence beneath Tol-in-Gaurhoth: "
            "the sharp metallic crack of Angband-forged shackles snapping like brittle reeds, "
            "followed by the furious snarl and strangled death-cry of one of Draugluin's greatest "
            "werewolves. Descending to the iron grate with a pale lantern, you peer into the bloody "
            "dark. The ten companions lie still along the wall, their silence carried to Mandos. "
            "Beside the torn carcass of the great wolf lies Finrod Felagund — mortal fang-wounds "
            "opening his chest, his bare hands reddened from wrestling the beast to save the ragged "
            "Man weeping over his shoulder. Even in dying, the King of Nargothrond has kept his "
            "oath to the end, robbing your dungeons of both confession and triumph."
        ),
        "options": [
            {
                "text": "Seal the iron grate coldly over the dead prince and double the wolf-watches along the bridge, refusing to let sentiment cloud your guard.",
                "reactions": [
                    {
                        "text": "You leave the weeping Man alone with his dead king in the cold dark, posting Draugluin's fiercest pack along every arch of the causeway. Yet no iron bar can keep out the sudden, piercing silver song that rises beyond the mist-wrapped river minutes later.",
                        "next": "enc_047",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pRemorse_Sauron", -0.06),
                            ("pAwe_Sauron", 0.08),
                            ("pDefiance_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your watch-captains haul the slain werewolf from the pit and whisper in dread at the strength required to break Angband's iron bare-handed. Before you can purge their fear, Draugluin himself races onto the bridge to meet an unseen challenger in the moonlight.",
                        "next": "enc_048",
                        "des": ("FairForm_Terror", -0.40, "Morgoth_Echo", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pTrust_Sauron", 0.06),
                            ("pAwe_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "You file Finrod's defiance away as a hard lesson in Elven psychology: pain breaks the weak, yet oaths forged in love harden like quenched steel. Minutes later, that very truth arrives at your gate wearing a cloak of woven night.",
                        "next": "enc_047",
                        "des": ("Guile_Candor", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pAwe_Sauron", 0.08),
                            ("pResonance_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Bind Finrod's lingering fëa with dark necromancy, attempting to trap the fallen king's memory before it flies west to Mandos.",
                "reactions": [
                    {
                        "text": "Black runes flare along the wet stone as you reach for the departing spirit — yet Finrod's bright soul slips effortlessly past your shadow-net like sunlight through iron bars, leaving only a chill dread-echo in the tower as Draugluin rushes outward toward sudden battle.",
                        "next": "enc_048",
                        "des": ("Craft_Sorcery", -0.50, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.08),
                            ("pRemorse_Sauron", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Though Finrod escapes your necromantic snare wholly unstained, the failed working teaches you a grim new craft of spirit-binding — dark knowledge that will haunt Middle-earth ages later in nine silent riders, even as a sweeter voice now challenges your gates.",
                        "next": "enc_047",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", -0.35, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("pDefiance_Sauron", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "The bright recoil of Finrod's unstained spirit blisters your outstretched palms and leaves a cold, ringing silence echoing down the wet dungeon vault. Above you, Draugluin growls sharply from the upper archway, sensing a power far older than Nargothrond gathering upon the moonlit bridge.",
                        "next": "enc_048",
                        "des": ("Domination_Mercy", 0.40, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.08),
                            ("Craft_Sorcery", -0.08),
                            ("pAwe_Sauron", 0.10),
                            ("pDefiance_Sauron", 0.08),
                            ("pRemorse_Sauron", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Stand a silent moment above the grate in austere respect for the fallen builder of Minas Tirith, lowering your iron lantern.",
                "vis": make_gate_and("pRemorse_Sauron", "Greater Than or Equal To", 0.00, "Domination_Mercy", "Less Than or Equal To", 0.45),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "pAwe_Sauron", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "You once walked beside the fathers of this Elf beneath the light of the Two Trees, and his bare-handed sacrifice cuts through centuries of iron habit. You forbid your wolves to touch his body — just as a clear, heartbreaking voice begins to sing upon the bridge.",
                        "next": "enc_047",
                        "des": ("pRemorse_Sauron", 0.50, "Domination_Mercy", -0.40, 0.10, ("Order_Chaos", 0.30, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("pRepentance_Sauron", 0.08),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "For one quiet heartbeat you marvel at the sheer elegance of a will that breaks iron without bitterness. Your stern pause puzzles the Orc-wardens — until howling erupts outside the causeway and Draugluin bounds past you into the mist.",
                        "next": "enc_048",
                        "des": ("Order_Chaos", 0.40, "p2Aule_Hope_Mairon", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRemorse_Sauron", 0.08),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even your reluctant homage cannot undo the blood upon the pit's floor. As you turn back toward the spiral stair, a silver voice echoes down the shaft and draws a startled, desperate answering cry from the lone surviving Man below.",
                        "next": "enc_047",
                        "des": ("pResonance_Sauron", 0.40, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pDefiance_Sauron", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_047",
        "title": "Singing at the Bridge — Lúthien and Huan",
        "acceptability": make_gate_and(
            "pDefiance_Sauron", "Greater Than or Equal To", -0.95,
            "FairForm_Terror", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Under the cold silver horn of the waning moon, a song pierces the thick basalt walls of "
            "Tol-in-Gaurhoth — no battle-chant of the Noldor, but a melody woven of starlight, "
            "nightingales, and Melian's ancient power, so pure that the dark stones shiver and the "
            "lone mortal captive in your pit shouts an answering verse from the deep. Stepping onto "
            "the high balcony, you look down upon the narrow stone bridge. There stands Lúthien "
            "Tinúviel, daughter of Thingol and Melian, wrapped in a dark flowing cloak spun from her "
            "own enchanted hair. Beside her sits a silent hound vast as a small warhorse, white-coat "
            "gleaming like frost, eyes bright with Valinor's immortal fire. You know Morgoth's vast "
            "bounty on Thingol's fair child — yet every wolf you have loosed across the span has "
            "vanished into silence."
        ),
        "options": [
            {
                "text": "Send your packs across the bridge one by one in escalating strength to wear down the white hound and seize Lúthien alive.",
                "reactions": [
                    {
                        "text": "Wolf after iron-fanged wolf bounds into the moonlight, and each time the great silver hound strikes once with terrifying, soundless grace, breaking spine and throat before the beast can howl. Rage boils coldly behind your ribs as you decide to answer the bridge in monstrous flesh yourself.",
                        "next": "enc_049",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pDefiance_Sauron", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("pTrust_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Seven of your fiercest hunt-lords fall in rapid succession while Lúthien never once steps backward from the stones. Recognizing the Valarin speed in that silent hound, you step down to the bridge yourself — only to meet jaws that refuse to let go.",
                        "next": "enc_050",
                        "des": ("Morgoth_Echo", 0.45, "pDefiance_Sauron", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pDefiance_Sauron", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", -0.06),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                    {
                        "text": "Watching your best packs slaughtered without a sound forces a chilling realization: that is no mortal hunting-dog of Beleriand. Pride and fury surge together as you draw the dark shapeshifting power of the First Age tight around your limbs.",
                        "next": "enc_049",
                        "des": ("Autonomy_Fealty", 0.40, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.08),
                            ("pDefiance_Sauron", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("pRead_Melkor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Cast a counter-spell of shadow and drowsiness from the high battlement to snare Lúthien before setting foot on the span.",
                "reactions": [
                    {
                        "text": "Your dark enchantment rolls down the tower-face like black ink, yet Lúthien shakes out her woven hair-cloak and turns the glamour back in a wave of blinding starlight. Your outer wards hiss and crack, forcing you to confront the hound directly in beast-shape.",
                        "next": "enc_049",
                        "des": ("Craft_Sorcery", -0.45, "Guile_Candor", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Guile_Candor", 0.08),
                            ("pDefiance_Sauron", 0.12),
                            ("pResonance_Sauron", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Her mother Melian's craft sings unmistakably through every knot of Lúthien's cloak, shrugging off your sorcery with quiet scorn. Stung before your trembling garrison, you sweep down the stone stairs into the mist and collide straight with the white hound's wrath.",
                        "next": "enc_050",
                        "des": ("pResonance_Sauron", 0.40, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pResonance_Sauron", 0.10),
                            ("pDefiance_Sauron", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                    {
                        "text": "While your counter-spell fails to bind her, it confirms what your wolves could not: the beast beside her bears the unmarred blessing of Oromë's kennels. Knowing the ancient prophecy of his doom, you prepare a monstrous transformation to claim him yourself.",
                        "next": "enc_049",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.30, 0.04, ("pDefiance_Sauron", 0.30, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pDefiance_Sauron", 0.08),
                            ("pResonance_Sauron", 0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Command your garrison to hold fire and hail Lúthien from the gate in cold, courtly mockery, stalling while your best hunters flank the river.",
                "reactions": [
                    {
                        "text": "You speak smoothly of Morgoth's gilded cage awaiting Thingol's jewel, buying breath for six shadow-wolves to swim Sirion's current behind her. Yet the hound wheels in a flash of silver, tearing through the ambush effortlessly and leaving only one champion left to face him — you.",
                        "next": "enc_049",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pDefiance_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Lúthien ignores your taunts completely, stepping past the ruined corpses of your flankers until her clear gaze nails you inside the archway. When your own form shifts to strike her down, the white hound intercepts your lunge mid-air.",
                        "next": "enc_050",
                        "des": ("pDefiance_Sauron", 0.45, "Guile_Candor", 0.30, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Guile_Candor", 0.08),
                            ("pDefiance_Sauron", 0.12),
                            ("FairForm_Terror", -0.06),
                            ("pResonance_Sauron", 0.06),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                    {
                        "text": "Your flanking ruse buys just enough time to measure the hound's stride and notice his unblinking devotion to the maiden. Realizing brute numbers are useless, you dismiss your cowering Orcs and invoke the dread silhouette of the supreme wolf.",
                        "next": "enc_049",
                        "des": ("Autonomy_Fealty", 0.45, "FairForm_Terror", -0.30, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pDefiance_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Address Melian's daughter openly in the old tongue of the Ainur, demanding why a child of Doriath throws her life away for one mortal Man.",
                "vis": make_gate_and("pResonance_Sauron", "Greater Than or Equal To", 0.05, "FairForm_Terror", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.15, "pDefiance_Sauron", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "'Because one mortal heart unbroken by fear outweighs all your iron towers, Mairon,' Lúthien answers, using your forgotten Valinorean name like a drawn blade. The sheer truth of her voice stings you into reckless pride, driving you down to the bridge in wrath.",
                        "next": "enc_050",
                        "des": ("pResonance_Sauron", 0.50, "FairForm_Terror", 0.35, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.12),
                            ("pDefiance_Sauron", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Hearing Melian's cadence reborn in her daughter awakens a sharp, bewildered envy inside your chest — she wields beauty without chains, and even Oromë's hound bows freely beside her. Refusing to yield your tower to a song, you prepare your mightiest beast-form.",
                        "next": "enc_049",
                        "des": ("pRemorse_Sauron", 0.40, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pResonance_Sauron", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pRepentance_Sauron", 0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even through mutual enmity, Lúthien senses the buried craftsman beneath the sorcerer's mantle and warns you cleanly to surrender the tower before blood seals your shame. Pride refuses, and your limbs already begin to lengthen into black shadow-fur.",
                        "next": "enc_049",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.30, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pResonance_Sauron", 0.10),
                            ("pRepentance_Sauron", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("pDefiance_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_048",
        "title": "Draugluin's Dying Warning",
        "acceptability": make_gate_and(
            "Morgoth_Echo", "Greater Than or Equal To", -0.95,
            "Autonomy_Fealty", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Out of the fog-choked portal staggers Draugluin — sire and ancient lord of all the "
            "werewolves of Angband, bred from dreadful spirits in the First Age's dawn. Tonight his "
            "iron-grey pelt hangs torn to ribbons, dark steaming blood slicking your obsidian floor "
            "as he drags his broken ribs to the steps of your dais. Moments ago you loosed him across "
            "the bridge to scatter the singer and her white hound; long and bitter was the clamor of "
            "fang and paw echoing off Sirion's cliffs. Now the eldest monster of your kennels collapses "
            "at your boots. His furnace-red eyes gutter toward grey ash, and with his final rattling "
            "exhalation he gasps three words that turn your blood to winter frost: 'Huan is there.' "
            "Instantly an old Valinorean doom flashes through your mind: Oromë's hound can die only "
            "by the greatest wolf ever to walk the world."
        ),
        "options": [
            {
                "text": "Seize the prophecy with fierce arrogance: if only the greatest wolf in Arda can slay Huan, then you will become that wolf tonight.",
                "reactions": [
                    {
                        "text": "No servile beast of Angband can fulfill a Valinorean doom — only a Maia's own fire clothed in terrible flesh! Stepping over Draugluin's cooling body, you feel bone, shadow, and furnace-heat swell around your spirit as you stride toward the moonlight.",
                        "next": "enc_049",
                        "des": ("Autonomy_Fealty", 0.50, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pDefiance_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Pride blinds you to the subtle trap inside every prophecy of the Valar. Consumed with the thrill of breaking Oromë's sacred hound before Thingol's daughter, you cast aside your fair mantle and transform into a black titan of fang and terror.",
                        "next": "enc_049",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("FairForm_Terror", -0.10),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "As you surge outward across the trembling stone arch in monstrous wolf-shape, drunk on dark certainty, you fatalistically underestimate how swiftly Lúthien's starlit hair-cloak can blind even Maia eyes — leaping straight from blind arrogance into the immovable iron snap of Huan's waiting jaws.",
                        "next": "enc_050",
                        "des": ("pDefiance_Sauron", 0.45, "Order_Chaos", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pDefiance_Sauron", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Order_Chaos", -0.06),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Lay a brief dark hand upon Draugluin's cooling brow, harvesting the dread-spirit's dying fury to temper your own wolf-guise.",
                "reactions": [
                    {
                        "text": "The sire of werewolves exhales his last ember of malice directly into your shadow-veins. Your silhouette doubles beneath the vaulted ceiling until even the black basalt sweats frost; thus armored in stolen savagery, you bound down toward the bridge.",
                        "next": "enc_049",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Ring_Anchor", 0.08),
                            ("pTrust_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Binding Draugluin's dying wrath into your own veins gives your black claws horrifying weight upon the stone, yet makes your mind noticeably clumsier and far more feral — a deadly imbalance that costs you dearly moments later when Huan slips cleanly beneath your raking guard.",
                        "next": "enc_050",
                        "des": ("Ring_Anchor", 0.40, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Order_Chaos", -0.06),
                            ("pDefiance_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Even as you absorb the dead wolf-lord's savage ferocity into your sinews, a cold seam of calculation remains wholly awake behind your blazing furnace-eyes: take Lúthien alive, break Oromë's hound on the river-stones, and Morgoth will never again question your supremacy over Gothmog.",
                        "next": "enc_049",
                        "des": ("pRivalry_Sauron", 0.40, "p2Melkor_Fealty_Sauron", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pRivalry_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weigh the prophecy skeptically: suspecting Valinor's doom is a snare, layer rapid shape-shifting contingencies beneath your wolf-form before engaging.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.15, "Order_Chaos", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "pRead_Melkor", "Greater Than or Equal To", 0.10),
                "reactions": [
                    {
                        "text": "You remember too well how Ilúvatar's prophecies twist against the proud. Rather than trust raw beast-fury alone, you weave serpent-joints, smoke-veins, and rapid morphic escapes into your flesh before stepping onto the moonlit bridge to test Huan's doom.",
                        "next": "enc_049",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.08, ("Craft_Sorcery", 0.30, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Melkor", 0.06),
                        ],
                    },
                    {
                        "text": "Your cool, layered caution saves your embodied life minutes later, though never your proud watchtower: even armored with swift shifts from black wolf to coiling serpent and smoke, the hound of Valinor matches every desperate twist until your throat meets his immovable iron grip.",
                        "next": "enc_050",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pDefiance_Sauron", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Studying Draugluin's clean throat-wound convinces you that brute Angband monsters are relics of a failing war; order demands subtler instruments than fangs. Yet tonight your tower still stands on the edge of the knife, and you leap forth to defend it.",
                        "next": "enc_049",
                        "des": ("Craft_Sorcery", 0.45, "pRead_Melkor", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_049",
        "title": "The Shape of the Greatest Wolf",
        "acceptability": make_gate_and(
            "FairForm_Terror", "Greater Than or Equal To", -0.95,
            "Autonomy_Fealty", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "You burst through the iron gate of Tol-in-Gaurhoth clothed in the most terrible form "
            "ever worn by wolf beneath sun or moon. Black muscle bunches like braided iron cables; "
            "white steam hisses between fangs longer than Elven daggers; your gaze blazes with the "
            "undiluted dread of an ancient Maia unleashed in flesh. The bridge-stones groan beneath "
            "your paws. So vast is the horror of your onset that even Huan leaps aside for one "
            "breathless instant, clearing the path straight toward Lúthien Tinúviel! You spring for "
            "Thingol's daughter — yet she does not flee. With fearless, starlit calm she sweeps the "
            "folds of her enchanted dark cloak straight across your eyes, flooding your sight with "
            "sudden heavy sleep, and as your forepaws stumble upon the wet granite, Huan wheels "
            "back through the moonlight like a silver thunderbolt."
        ),
        "options": [
            {
                "text": "Snap your jaws through the blinding enchantment and lunge straight into Huan's chest, betting everything on sheer Maia strength.",
                "reactions": [
                    {
                        "text": "Flesh, fang, and immortal fire collide with a crash that shakes the river-cliffs. Yet Lúthien's drowsy veil has cost you half a heartbeat; Huan ducks beneath your raking claws, locks his jaws around your throat, and pins you bleeding upon the stones — forcing your humiliating flight in bat-shape before dawn.",
                        "next": "enc_051",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("pDefiance_Sauron", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("pTrust_Sauron", -0.10),
                            ("pRivalry_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your furious counter-bite scores silver blood across Huan's shoulder before his grip seals your windpipe like forged iron. Yielding the tower's keys to save your body, you flee eastward into exile — where dark ravens soon bring far bitterer news of Beleriand's ruin.",
                        "next": "enc_052",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pDefiance_Sauron", 0.10),
                            ("pTrust_Sauron", -0.08),
                            ("p2Melkor_Fealty_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Even pinned beneath Valinor's hound, your blazing spirit refuses to shatter; you surrender mastery of the watchtower solely to keep flesh around your will, escaping across the mist as a vast bleeding bat to nurse decades of cold vengeance.",
                        "next": "enc_051",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pRivalry_Sauron", 0.10),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Shift instantaneously from wolf to black horned serpent, attempting to slip out of Lúthien's drowsy cloak and coil around Huan's throat.",
                "reactions": [
                    {
                        "text": "Your bones melt and lengthen into glistening obsidian scales, tearing free of the enchanted hair-folds — yet Huan's teeth never release your neck as form ripples into form. Broken by endurance rather than terror, you cede Tol-in-Gaurhoth and burst skyward on torn vampire wings.",
                        "next": "enc_051",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", -0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pDefiance_Sauron", 0.10),
                            ("pTrust_Sauron", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Through wolf, viper, phantom, and tall dark lord your body shifts in frantic desperation while blood beads black along the bridge. At last you accept Lúthien's bitter terms and vanish into Taur-nu-Fuin's haunted woods, watching Beleriand burn from afar.",
                        "next": "enc_052",
                        "des": ("Order_Chaos", 0.40, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("pTrust_Sauron", -0.08),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                    {
                        "text": "Every forced metamorphosis tears away another sliver of your proud illusion of invincibility. When Lúthien commands Huan to unclamp his jaws, you spring aloft in bat-shape carrying a bitter vow never again to let raw combat decide what craft can master.",
                        "next": "enc_051",
                        "des": ("Ring_Anchor", 0.40, "Order_Chaos", 0.35, 0.04, ("Craft_Sorcery", 0.25, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("pDefiance_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Pour a scorching blast of volcanic heat and blinding terror-fire from your jaws to drive both maiden and hound off the bridge.",
                "reactions": [
                    {
                        "text": "Searing brimstone turns the river-mist to scalding steam, blistering Lúthien's sleeve — yet Huan leaps straight through the flame unblinking and drags you down by the gullet. Forced to yield the isle's spells, you flee scorched and bleeding into the pines of Dorthonion.",
                        "next": "enc_051",
                        "des": ("Morgoth_Echo", 0.50, "Craft_Sorcery", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("pDefiance_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Your furnace-breath cracks the bridge parapet and sends sparks spiraling across Sirion, only to leave you spent when Huan closes his iron vice. Humiliated before Morgoth's spies, you vanish eastward into Taur-nu-Fuin while the great wars of Beleriand rage without you.",
                        "next": "enc_052",
                        "des": ("FairForm_Terror", -0.45, "pRivalry_Sauron", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("pRivalry_Sauron", 0.12),
                            ("pTrust_Sauron", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Fire cannot burn Valinor's doom nor melt Melian's blood. Stripped of triumph, you buy your bodily escape with the keys of Minas Tirith and vanish over the dark ridges, leaving Lúthien to sing your fortress down to clean stone.",
                        "next": "enc_051",
                        "des": ("pResonance_Sauron", 0.35, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.08),
                            ("pResonance_Sauron", 0.08),
                            ("pDefiance_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", -0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Drop the wolf-mask mid-stride into your own radiant fair form, trying to shatter Lúthien's resolve with the sudden shock of an unfallen Maia's gaze.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "FairForm_Terror", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.20, "pResonance_Sauron", "Greater Than or Equal To", -0.05),
                "reactions": [
                    {
                        "text": "For half a breath Lúthien hesitates before the luminous, sorrowful face of Mairon — recognizing a spirit of her mother's own ancient order. Yet Huan knows no illusion; his jaws take your throat cleanly, and you yield the isle with strangely quiet dignity before fleeing east.",
                        "next": "enc_052",
                        "des": ("FairForm_Terror", 0.50, "pResonance_Sauron", 0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pResonance_Sauron", 0.12),
                            ("pRemorse_Sauron", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("pTrust_Sauron", -0.08),
                            ("pRepentance_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "The sudden flash of gilded beauty fails to halt Huan's strike, yet leaves Lúthien offering mercy rather than destruction when she claims the tower. You beat away across the night sky on wide wings, haunted by the pity in Melian's daughter's eyes.",
                        "next": "enc_051",
                        "des": ("pRemorse_Sauron", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pRemorse_Sauron", 0.10),
                            ("pResonance_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even defeated and bleeding upon Sirion's moonlit bridge, you preserve enough lucid grace to see what Angband's brute monsters never could: luminous beauty disarms faster than iron claws. That cold lesson endures throughout your long exile in Taur-nu-Fuin while ravens recount Morgoth's clumsy triumphs.",
                        "next": "enc_052",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pTrust_Annatar", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_050",
        "title": "Huan's Jaws and Lúthien's Terms",
        "acceptability": make_gate_and(
            "pDefiance_Sauron", "Greater Than or Equal To", -0.95,
            "Domination_Mercy", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Huan's iron jaws have closed around your throat, and neither strength nor wizardry can "
            "prize them loose. In frantic succession you shift from black werewolf to coiling serpent, "
            "from horned terror to blazing smoke, and back at last into your own familiar tall shape "
            "— yet still the Hound of Valinor holds fast, white coat matted with your dark blood as "
            "his immortal gaze pins your spirit to the stones. If your body dies here, your naked "
            "fëa must drift shivering northward to endure Morgoth's savage derision and Gothmog's "
            "laughter. Calm amidst the carnage, Lúthien Tinúviel steps forward through the silver "
            "mist and sets her terms: yield the mastery of Tol-in-Gaurhoth and its dark spells into "
            "her hands tonight, or be stripped of flesh upon this bridge."
        ),
        "options": [
            {
                "text": "Yield the mastery of the tower's spells to preserve your embodied power, then tear free in vampire-shape the instant Huan's grip loosens.",
                "reactions": [
                    {
                        "text": "Cold calculation conquers pride: a tower can be rebuilt, while a bodiless exile before Morgoth is ruin. You breathe the unbinding words into Lúthien's hand; the instant Huan releases your bleeding throat, you explode into a vast black bat and beat away toward Taur-nu-Fuin.",
                        "next": "enc_051",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pTrust_Sauron", -0.10),
                            ("p2Melkor_Fealty_Sauron", -0.10),
                            ("pRivalry_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Swallowing bitter humiliation, you surrender the dark keystones of Tol Sirion. Behind your fleeing wings, Lúthien's song shatters the black walls to dust — and in the silent decades that follow, you hide in Dorthonion while Morgoth's ravens darken the sky.",
                        "next": "enc_052",
                        "des": ("Guile_Candor", 0.45, "pRead_Melkor", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pTrust_Sauron", -0.08),
                            ("pDefiance_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Blood drips from your slashed neck onto the moonlit bridge as you speak the word of release. You escape with your Maia flesh intact, yet the memory of kneeling before an Elf-maiden and a hound burns like acid for the rest of the First Age.",
                        "next": "enc_051",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pDefiance_Sauron", 0.10),
                            ("pRivalry_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Surrender the outer words of mastery while secretly burying a cold curse of despair deep inside the watchtower's stones.",
                "reactions": [
                    {
                        "text": "Lúthien's keen, unclouded ear catches the poisoned undertone even as you gasp the surrender-words out; her luminous counter-chord burns your covert curse straight back into sterile ash, driving you shrieking skyward on ragged bat-wings before your ruined tower crashes down behind you.",
                        "next": "enc_051",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", -0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pDefiance_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Your covert venom fails to hold Tol Sirion, yet a single sliver of dark resonance clings to your own fleeing shadow — turning the forests of Taur-nu-Fuin into a haunted labyrinth where neither Elf nor Orc dares walk during your long exile.",
                        "next": "enc_052",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pTrust_Sauron", -0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Even as Huan finally frees your torn throat with a low, resonant warning growl, you carry away a far sharper understanding of how enchantment anchors itself into shaped stone — bitter tuition paid in dark blood as you wing swiftly eastward through the night.",
                        "next": "enc_051",
                        "des": ("Ring_Anchor", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", -0.06),
                            ("Autonomy_Fealty", 0.08),
                            ("pDefiance_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Try to wrench free by tearing your own throat from Huan's fangs — preferring bloody ruin to speaking any word of submission.",
                "reactions": [
                    {
                        "text": "Agony blinds you as your own desperate wrench nearly severs flesh from spirit. Only the terrifying flash of Morgoth's contempt waiting in Angband stays your madness; gasping out the tower's surrender at the last instant, you flee eastward bleeding onto the dark treetops.",
                        "next": "enc_051",
                        "des": ("FairForm_Terror", -0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.12),
                            ("pRemorse_Sauron", -0.10),
                            ("pTrust_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Huan's weight crushes you flat until darkness rings your sight, forcing the unbinding oath past torn lips anyway. That savage lesson breaks the last illusion that Morgoth's servants love one another — driving you into solitary hiding in Dorthonion.",
                        "next": "enc_052",
                        "des": ("Autonomy_Fealty", 0.45, "pRead_Melkor", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.10),
                            ("p2Melkor_Fealty_Sauron", -0.10),
                            ("FairForm_Terror", -0.08),
                            ("pRivalry_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Lúthien steps back in quiet, pale revulsion at your willingness to mutilate your own flesh for stubborn pride, claiming the fortress cleanly once your choking breath finally fails. Torn and furious beneath the waning moon, you rise on leathern wings toward the black highlands of Taur-nu-Fuin.",
                        "next": "enc_051",
                        "des": ("pDefiance_Sauron", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pDefiance_Sauron", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pResonance_Sauron", -0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Yield the watchtower cleanly without curse or venom, warning Lúthien softly that even her triumph cannot halt the coming ruin of Beleriand.",
                "vis": make_gate_and("pResonance_Sauron", "Greater Than or Equal To", 0.05, "Domination_Mercy", "Less Than or Equal To", 0.45),
                "perf": make_gate_and("pRemorse_Sauron", "Greater Than or Equal To", 0.00, "FairForm_Terror", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Lúthien pauses, startled by the sudden calm sorrow in your eyes as you unseal the dungeons cleanly. 'Yet hope outlives every tower,' she answers gently before bidding Huan release you. Winged with dark feathers, you glide east carrying a strange, unquenched ache of conscience.",
                        "next": "enc_052",
                        "des": ("pResonance_Sauron", 0.50, "pRemorse_Sauron", 0.45, 0.10, ("Domination_Mercy", -0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.12),
                            ("pRemorse_Sauron", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("pRepentance_Sauron", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Surrendering with austere composure deprives even defeat of squalor. Huan releases your throat cleanly, and as you take flight over the dark pines, you wonder whether Melian's daughter has just unlocked a door back toward something older than Morgoth's war.",
                        "next": "enc_051",
                        "des": ("FairForm_Terror", 0.45, "pRepentance_Sauron", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pRepentance_Sauron", 0.08),
                            ("pRemorse_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your quiet warning proves grimly prophetic across the dark ensuing decades of Beleriand's downfall. Safe within Taur-nu-Fuin's brooding, fog-choked silence, you watch black ravens carry grim news of shattered kingdoms — remembering the lone Elven maiden whose luminous grace once humbled you upon Sirion's bridge.",
                        "next": "enc_052",
                        "des": ("Order_Chaos", 0.45, "p2Aule_Hope_Mairon", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("pResonance_Sauron", 0.08),
                            ("pRemorse_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_051",
        "title": "Flight in Vampire-Shape to Taur-nu-Fuin",
        "acceptability": make_gate_and(
            "Autonomy_Fealty", "Greater Than or Equal To", -0.95,
            "Morgoth_Echo", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Vast leathern wings beat furiously through the starless air as you flee Tol-in-Gaurhoth "
            "in the monstrous guise of a great vampire, dark blood dripping from your torn throat "
            "across the black pine-needles below. Behind your flight a silver rumble rolls down the "
            "Sirion valley: Lúthien Tinúviel has sung the watchtower's foundations into dust, laying "
            "bare the dungeons, freeing every surviving thrall, and cleansing the green mound where "
            "she and Beren lay Finrod Felagund to rest. Ahead rise the haunted highlands of "
            "Dorthonion — now Taur-nu-Fuin, the Forest under Nightshade, choked with choking fog and "
            "twisted pines. You dare not return empty-handed to Angband's mocking court while "
            "Morgoth's fury burns hot; in these dreadful woods, you must decide what your exile builds."
        ),
        "options": [
            {
                "text": "Brood in solitary mastery beneath Taur-nu-Fuin's dead pines, turning the forest into your own shadowed sanctuary apart from Morgoth's court.",
                "reactions": [
                    {
                        "text": "You fill the highland forest with creeping horror so dense that neither Elf-scout nor Balrog patrol trespasses your borders. Across decades of silent exile your wounds knit and your independence hardens — until a blinding western star pierces the canopy above the pines.",
                        "next": "enc_053",
                        "des": ("Autonomy_Fealty", 0.50, "Craft_Sorcery", -0.35, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("pTrust_Sauron", -0.08),
                            ("pRead_Melkor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Alone in the choking nightshade, you nurse cold plans for a fortress far south of Thangorodrim's chaos — a realm ruled by your compass alone. Years pass in brooding quiet until the earth begins to tremble under the Host of the West.",
                        "next": "enc_054",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Melkor_Fealty_Sauron", -0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "The creeping horror you pour into Taur-nu-Fuin feeds darkly upon your own wounded pride, deepening the shadow coiled around your immortal spirit. When great silver horns from across Belegaer finally shatter the highland forest's gloom, you look northward toward Thangorodrim's doomed volcanic spires.",
                        "next": "enc_053",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Shed the bloodied bat-skin beside a hidden mountain tarn and reconstruct your fair craft-lore in quiet, disciplined study.",
                "reactions": [
                    {
                        "text": "Washing Huan's blood from your throat in ice-cold water, you vow never again to let beast-fury govern your mind. Decades of austere study refine your mastery of metal, glamour, and persuasion — until Eärendil's radiant star heralds the reckoning of the First Age.",
                        "next": "enc_053",
                        "des": ("Craft_Sorcery", 0.45, "FairForm_Terror", 0.40, 0.08, ("Order_Chaos", 0.35, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pRemorse_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "In the long stillness of exile, without Morgoth's roaring court or Gothmog's whips beside you, half-forgotten harmonies of Aulë's forge return to your fingers. When Thangorodrim's peaks begin to crack in the north, you watch with unexpectedly clear eyes.",
                        "next": "enc_054",
                        "des": ("pRemorse_Sauron", 0.45, "p2Aule_Hope_Mairon", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.10),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pRepentance_Sauron", 0.08),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "You spend those long shadowed years in Dorthonion sketching delicate, intricate designs of rings and subtle covenants — ways to bind proud minds willingly where brute werewolf jaws failed on Sirion's bridge. Only the sudden brass trumpets of Valinor interrupt your secret notebooks.",
                        "next": "enc_053",
                        "des": ("Ring_Anchor", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send cautious intelligence-ravens back to Angband's eastern marches, rebuilding covert utility to Morgoth without kneeling beneath his whip.",
                "reactions": [
                    {
                        "text": "Your timely dispatches on Elven troop movements quiet Gothmog's sneers without ever placing your neck within Angband's iron gates. By the time the Valar's white sails darken the western horizon, you hold both Morgoth's secrets and your own escape route.",
                        "next": "enc_053",
                        "des": ("Guile_Candor", 0.50, "p2Melkor_Fealty_Sauron", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("pTrust_Sauron", 0.08),
                            ("pRead_Melkor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Watching Angband's campaigns from a safe ridge confirms your darkest assessment: Morgoth pours his vast strength away into dragons, volcanic ash, and spite until he can no longer even heal his own scarred hands. When the peaks fall, you are already prepared.",
                        "next": "enc_054",
                        "des": ("pRead_Melkor", 0.45, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Melkor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRivalry_Sauron", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your silent shadow-spies earn back a grudging measure of iron respect among Angband's lesser captains, even as you keep your own true person veiled deep within Dorthonion's choking mists until the western sky ignites with the coming of the Host of the West.",
                        "next": "enc_053",
                        "des": ("pTrust_Sauron", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pTrust_Sauron", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_052",
        "title": "Ravens From Nirnaeth, Nargothrond, and Gondolin",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.95,
            "pRead_Melkor", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Long, bitter decades roll over Taur-nu-Fuin while you keep your own counsel beneath the "
            "black pines, half-estranged from Angband's triumphal frenzy. Night after night your "
            "carrion-ravens alight upon dead boughs to croak the chronicle of Beleriand's ruin: the "
            "Nirnaeth Arnoediad, Battle of Unnumbered Tears, where Gothmog hews down High King Fingon "
            "and Húrin is bound to Thangorodrim's stone chair; Glaurung the Golden Worm burning "
            "Finrod's proud caverns of Nargothrond to slag; the curse-driven sack of Menegroth after "
            "Thingol falls; Maeglin's treason opening hidden Gondolin to Balrog fire; and even the "
            "Noldor slaughtering their own kin over the Silmaril Lúthien's blood tore from Morgoth's "
            "Iron Crown. Morgoth has conquered every realm of Beleriand — and turned every prize "
            "into smoking ash, leaving nothing whole left to govern."
        ),
        "options": [
            {
                "text": "Study every ruined kingdom coldly as a map of strategic flaws — recording how betrayal, pride, and unguarded borders felled the Eldar.",
                "reactions": [
                    {
                        "text": "Nargothrond fell to vanity and a stone bridge; Gondolin fell to a jealous smith; Doriath fell to greed for a single jewel. You commit every weakness of Elves and Men to exact memory — until an unfamiliar, piercing star rises above the western sea.",
                        "next": "enc_053",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pRead_Celebrimbor", 0.06),
                        ],
                    },
                    {
                        "text": "Seeing Morgoth smash masterpieces he could have ruled seals your private contempt for his blind nihilism. You begin surveying the distant eastern lands beyond the Blue Mountains as a cleaner canvas — just as Thangorodrim's foundations shudder under Valarin wrath.",
                        "next": "enc_054",
                        "des": ("Autonomy_Fealty", 0.45, "pRead_Melkor", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("p2Melkor_Fealty_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "The dark tale of how a single stolen Silmaril set Noldo against Noldo awakens a dazzling, terrible realization inside your craftsman's mind: one radiant artifact of supreme craft can bend proud dynasties to ruin more swiftly than ten thousand fire-breathing Balrogs.",
                        "next": "enc_053",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.40, 0.04, ("Order_Chaos", 0.40, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send silent emissaries to gather scattered Men from the wreckage of the wars, experimenting with disciplined governance rather than slaughter.",
                "reactions": [
                    {
                        "text": "Where Morgoth's Orcs merely burn and devour, your veiled servants bring strict rations, iron laws, and ruthless peace to broken eastern tribes. You discover how readily terrified mortals worship an orderly master — until white banners land along the western coasts.",
                        "next": "enc_053",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Governing broken mortal camps without Angband's frenzy teaches you the intoxicating sweetness of benevolent tyranny. Even as the West's mighty horns shake the northern peaks to rubble, you already envision an Age where your discipline replaces Morgoth's madness.",
                        "next": "enc_054",
                        "des": ("FairForm_Terror", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pRepentance_Sauron", 0.04),
                        ],
                    },
                    {
                        "text": "To your own quiet astonishment, lifting a starving highland valley out of ash and famine without iron whips or torture awakens a faint, clean echo of Aulë's earliest pride — swiftly tested when Beleriand's shores split beneath the silver trumpets of the Valar.",
                        "next": "enc_053",
                        "des": ("pRemorse_Sauron", 0.45, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRemorse_Sauron", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.10),
                            ("pRepentance_Sauron", 0.08),
                            ("p2Eonwe_Mercy_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Rejoice darkly over the fall of Nargothrond and Gondolin, letting the ravens' bloody chorus harden your resolve for total dominion.",
                "reactions": [
                    {
                        "text": "Every proud Elven city that mocked Angband now lies in cinder and bone; even Gothmog perished beneath Gondolin's fountain, leaving no rival beside Morgoth's throne! Yet before you can reclaim your high seat, a blazing Silmaril-star climbs the western sky.",
                        "next": "enc_053",
                        "des": ("Morgoth_Echo", 0.50, "pRivalry_Sauron", 0.35, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pRivalry_Sauron", -0.10),
                            ("FairForm_Terror", -0.08),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "With your old rival Gothmog drowned in Ecthelion's silver fountain and every Elven realm of Beleriand laid prostrate, you march back toward Angband's outer marches expecting an eternal empire — only to witness Thangorodrim itself torn apart beneath the blinding lightning of the West.",
                        "next": "enc_054",
                        "des": ("Domination_Mercy", 0.45, "pTrust_Sauron", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("pRepentance_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "The acrid scent of distant Elven ash briefly warms your iron pride beneath the dead pines, yet even you cannot ignore how sterile and empty Beleriand has grown under Morgoth's heel — a desolate silence soon answered by radiant white sails rising beyond the western horizon.",
                        "next": "enc_053",
                        "des": ("FairForm_Terror", -0.40, "Order_Chaos", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", -0.06),
                            ("Domination_Mercy", 0.08),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Confront the truth in bitter silence: Morgoth's victory has proven beyond doubt that he despises creation itself, and his fall is inevitable.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.05, "pRead_Melkor", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "p2Melkor_Fealty_Sauron", "Less Than or Equal To", 0.65),
                "reactions": [
                    {
                        "text": "Looking upon the charred husks of Nargothrond, Doriath, and Gondolin, the last veil falls from your eyes. Melkor never sought an ordered Arda; he sought only the silence of the Void. You sever your inner fealty forever before Eärendil's star even clears the western mist.",
                        "next": "enc_053",
                        "des": ("pRead_Melkor", 0.50, "pRemorse_Sauron", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Melkor", 0.12),
                            ("Morgoth_Echo", -0.12),
                            ("pRemorse_Sauron", 0.10),
                            ("pRepentance_Sauron", 0.10),
                            ("p2Eonwe_Mercy_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "You burn every Angband cipher in your camp and look westward across the darkened hills with a sudden, aching lucidity. When the Valar's armies shatter the Iron Mountains, they will find not Morgoth's creature, but a spirit standing at its own crossroads.",
                        "next": "enc_054",
                        "des": ("Order_Chaos", 0.45, "pRepentance_Sauron", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pRepentance_Sauron", 0.10),
                            ("p2Eonwe_Mercy_Sauron", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("p2Melkor_Fealty_Sauron", -0.12),
                        ],
                    },
                    {
                        "text": "Recognizing Morgoth's inevitable doom frees your disciplined intellect completely: whether you humble yourself to seek Manwë's pardon or step forth to inherit Middle-earth's empty throne after the coming storm passes, you swear never again to bind your craft to a madman's blind hammer.",
                        "next": "enc_053",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("p2Melkor_Fealty_Sauron", -0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_053",
        "title": "The Star of Eärendil and the Host of the West",
        "acceptability": make_gate_and(
            "FairForm_Terror", "Greater Than or Equal To", -0.95,
            "pRemorse_Sauron", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "At dusk a new star pierces the western heavens — bright, white, and terrifyingly clear "
            "above the smoke of Beleriand. Instantly you recognize the unmistakable blaze of a "
            "Silmaril borne across the sky upon a silver ship: Eärendil the Mariner has passed the "
            "Shadowy Seas and moved the pity of the Valar. Soon the very sea-cliffs groan beneath "
            "the landing of the Host of the West. Ten thousand silver trumpets ring across Ard-galen "
            "as the Vanyar march in radiant white beneath gold-woven banners, led by Eönwë, Herald "
            "of Manwë, whose might in arms none in Arda can withstand. For forty apocalyptic years "
            "Beleriand splits under lightning and dragon-fire; at last Ancalagon the Black plunges "
            "broken from the sky, smashing the triple peaks of Thangorodrim into ruin."
        ),
        "options": [
            {
                "text": "Stand aside from Morgoth's crumbling front lines, preserving your own strength and watching how Eönwë wages war.",
                "reactions": [
                    {
                        "text": "From a high shale ridge you watch Eönwë's bright host cut cleanly through Balrogs and fire-drakes without descending into cruelty or disorder. Their disciplined majesty shakes your proudest assumptions as the final assault closes around Angband's smoking gates.",
                        "next": "enc_054",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRepentance_Sauron", 0.08),
                            ("p2Eonwe_Mercy_Sauron", 0.08),
                            ("pTrust_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Keeping clear of Ancalagon's falling ruin saves your embodied form while every lesser captain of Angband is pulverized beneath stone. As the smoke parts over the drowned plain, you put on fair raiment and step directly toward Eönwë's blazing standard.",
                        "next": "enc_055",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Eonwe_Mercy_Sauron", 0.08),
                            ("p2Melkor_Fealty_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Seeing Eärendil's radiant star outshine all the volcanic furnaces of Thangorodrim chills even your stubborn craftsman's pride to the bone. Laying aside all vain defiance, you slip quietly through the fractured northern hills to witness the final dragging of your former master from the shattered abyss.",
                        "next": "enc_054",
                        "des": ("pRemorse_Sauron", 0.40, "Morgoth_Echo", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.08),
                            ("Morgoth_Echo", -0.10),
                            ("pRepentance_Sauron", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Attempt one disciplined rearguard defense in the northern passes to salvage Angband's surviving smiths, vaults, and lore-scrolls.",
                "reactions": [
                    {
                        "text": "You hold an iron gorge just long enough to smuggle three chests of deep metallurgical ciphers and ring-lore eastward before Vanyar spears shatter your lines. Leaving Angband's madness behind, you look back once as Thangorodrim collapses in fire.",
                        "next": "enc_054",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pRepentance_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Even your cleanest tactical stratagems dissolve like dry autumn grass before Eönwë's blinding silver banner; the sheer, unmarred majesty of Aman strikes cold terror straight to your marrow. Dropping your black iron staff, you retreat through the falling ash to behold Morgoth's final humiliation.",
                        "next": "enc_054",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pRepentance_Sauron", 0.06),
                            ("FairForm_Terror", -0.08),
                            ("pTrust_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Your desperate stand costs the last of your shadow-garrison and proves beyond argument that no force in Middle-earth can match the West in open war. Shaken and humbled, you cast off dark armor and walk under flag of parley toward Eönwë's white camp.",
                        "next": "enc_055",
                        "des": ("FairForm_Terror", -0.35, "pRepentance_Sauron", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRepentance_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", -0.06),
                            ("p2Eonwe_Mercy_Sauron", 0.06),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Lay down your weapons early beneath Eärendil's starlight, opening your spirit to the blinding grief of everything ruined since Almaren.",
                "vis": make_gate_and("pRemorse_Sauron", "Greater Than or Equal To", 0.00, "FairForm_Terror", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("p2Aule_Hope_Mairon", "Greater Than or Equal To", 0.05, "Morgoth_Echo", "Less Than or Equal To", 0.55),
                "reactions": [
                    {
                        "text": "The white ray of the Silmaril pierces four ages of hardened calculation until your knees fold upon the trembling hillside. For the first time since the Music broke, you do not want to rule — you want the smoke to end. You walk unarmed toward Eönwë's camp.",
                        "next": "enc_055",
                        "des": ("pRemorse_Sauron", 0.50, "pRepentance_Sauron", 0.45, 0.12, ("Domination_Mercy", -0.15, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.14),
                            ("pRepentance_Sauron", 0.14),
                            ("p2Eonwe_Mercy_Sauron", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "You lower your helm as the Vanyar trumpets echo over the drowned valleys, remembering the clean light of the Two Lamps you once helped raise. Before seeking Eönwë's grace, you watch one last time as Angband's black towers crash into the dust.",
                        "next": "enc_054",
                        "des": ("p2Aule_Hope_Mairon", 0.45, "FairForm_Terror", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("p2Aule_Hope_Mairon", 0.12),
                            ("pRemorse_Sauron", 0.10),
                            ("pRepentance_Sauron", 0.10),
                            ("p2Eonwe_Mercy_Sauron", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "A strange hush falls across your thoughts beneath Eärendil's star — half true penitence, half sheer awe at a beauty your darkest craft could never counterfeit. Clad once more in fair white and silver, you approach the Herald's shining pavilion.",
                        "next": "enc_055",
                        "des": ("FairForm_Terror", 0.45, "p2Eonwe_Mercy_Sauron", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("p2Eonwe_Mercy_Sauron", 0.10),
                            ("pRepentance_Sauron", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pResonance_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_054",
        "title": "Thangorodrim Shattered — The Chain Again",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.95,
            "pRepentance_Sauron", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "The three smoking spires of Thangorodrim lie shattered in fire and drowned rubble. "
            "From a fissured ridge overlooking the cracked plain of Anfauglith, you watch the final "
            "unmaking of the First Age. Out of Angband's deepest blasted pit the Host of the West "
            "drags Morgoth Bauglir — once the mightiest spirit in Eä, now cowering and pleading "
            "hollowly for peace. His legs are hewn from beneath him; his Iron Crown is beaten into "
            "a heavy collar riveted around his neck; and once more the ancient chain Angainor, forged "
            "long ago by your own first master Aulë, clasps his scarred wrists before he is thrust "
            "through the Door of Night into the Timeless Void. Around your boots Beleriand itself "
            "breaks apart and slides beneath the surging sea. No dark master remains above you — only "
            "Eönwë's white camp shining beside the rising tide."
        ),
        "options": [
            {
                "text": "Watch Angainor lock upon Morgoth in terrible awe, shedding your blackened battle-flesh to walk humbled toward Eönwë's banner.",
                "reactions": [
                    {
                        "text": "Seeing Aulë's unbreakable chain close around the Lord of the Dark shatters the last tremor of Melkor's fascination inside you. Trembling between honest shame and dread of Manwë's wrath, you clothe yourself in fair form and descend toward the Herald's shining camp.",
                        "next": "enc_055",
                        "des": ("pRemorse_Sauron", 0.45, "pRepentance_Sauron", 0.45, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRepentance_Sauron", 0.12),
                            ("pRemorse_Sauron", 0.10),
                            ("p2Eonwe_Mercy_Sauron", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.12),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "The sight of the greatest Vala groveling in his own beaten crown fills you with cold nausea — not for his suffering, but for having ever served so small a coward. Stepping into luminous grace, you walk down to face Eönwë on your own feet.",
                        "next": "enc_055",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("p2Melkor_Fealty_Sauron", -0.12),
                        ],
                    },
                    {
                        "text": "Even as genuine shock humbles your stride across the trembling plain, an old craftsman's keen eyes cannot help studying the flawless forged links of Angainor — Aulë's supreme work of binding. You approach the Herald's silver pavilions with your heart divided cleanly down the middle.",
                        "next": "enc_055",
                        "des": ("Craft_Sorcery", 0.40, "p2Aule_Hope_Mairon", 0.35, 0.04, ("pRepentance_Sauron", 0.25, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("pRepentance_Sauron", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Mask your unbroken ambition beneath a flawless guise of contrition, entering Eönwë's camp to gauge whether the Valar intend to stay or depart.",
                "reactions": [
                    {
                        "text": "You wipe every trace of Angband's smoke from your brow, weaving the radiant, grieving aspect of Mairon returning from a long nightmare. If the Host of the West means to sail home and leave Middle-earth unguarded, one smooth bow today will purchase an entire Age.",
                        "next": "enc_055",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pRepentance_Sauron", 0.06),
                            ("pTrust_Annatar", 0.08),
                        ],
                    },
                    {
                        "text": "Morgoth's downfall clears the board as cleanly as a swept table. Wearing courteous sorrow like a silver cloak, you step down toward Eönwë's lines — alert to every phrase of his verdict and every ship moored along the breaking shore.",
                        "next": "enc_055",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pRead_Melkor", 0.08),
                            ("p2Eonwe_Mercy_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Yet as you walk slowly past weeping liberated thralls and serene white-clad Vanyar lifting the broken stone from the ruins, your carefully rehearsed mask feels strangely close to unadorned truth — making the coming audience with Manwë's Herald far more perilous than you planned.",
                        "next": "enc_055",
                        "des": ("pRepentance_Sauron", 0.40, "p2Eonwe_Mercy_Sauron", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Guile_Candor", 0.06),
                            ("pRepentance_Sauron", 0.08),
                            ("p2Eonwe_Mercy_Sauron", 0.08),
                            ("pRemorse_Sauron", 0.06),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Cast away the last hidden cipher of Angband into the rising sea and walk empty-handed to Eönwë, prepared to hear whatever sentence Aman decrees.",
                "vis": make_gate_and("pRepentance_Sauron", "Greater Than or Equal To", 0.05, "p2Eonwe_Mercy_Sauron", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "pRemorse_Sauron", "Greater Than or Equal To", -0.05),
                "reactions": [
                    {
                        "text": "Your iron signet and hidden ring-charts sink forever beneath the rushing surf of Belegaer. Unarmed and unveiled in the luminous form of Aulë's lost apprentice, you walk straight across the salt-flats toward Eönwë's standard, lighter than you have felt since the Lamps fell.",
                        "next": "enc_055",
                        "des": ("pRepentance_Sauron", 0.50, "pRemorse_Sauron", 0.45, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRepentance_Sauron", 0.14),
                            ("pRemorse_Sauron", 0.12),
                            ("p2Eonwe_Mercy_Sauron", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "You surrender every hidden weapon, keeping no secret fallback cache buried among the eastern hills — staking your entire fate upon the frail hope that Aulë's bright house still remembers the spirit once named Mairon before he ever learned the dreadful name Sauron.",
                        "next": "enc_055",
                        "des": ("p2Aule_Hope_Mairon", 0.45, "Domination_Mercy", -0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("p2Aule_Hope_Mairon", 0.12),
                            ("pRepentance_Sauron", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("p2Eonwe_Mercy_Sauron", 0.10),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "The cold western salt wind strips away four millennia of bitter furnace-soot and wolf-blood as you approach the shining camp of the white host. Whether your ancient pride survives the coming judgment remains uncertain, yet for this suspended breath your repentance is wholly unfeigned.",
                        "next": "enc_055",
                        "des": ("FairForm_Terror", 0.40, "p2Eonwe_Mercy_Sauron", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("p2Eonwe_Mercy_Sauron", 0.10),
                            ("pRepentance_Sauron", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_055",
        "title": "Before Eönwë, Herald of Manwë",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -0.95,
            "FairForm_Terror", "Greater Than or Equal To", -0.95,
        ),
        "prose": (
            "Amid white pavilions stitched with silver stars, where the breaking surf of the new "
            "western coastline laps against drowned hills, you kneel in luminous fair form before "
            "Eönwë, Herald of Manwë. No iron crown rests upon your brow; your voice trembles only "
            "slightly as you abjure all your evil deeds, shaken by the ruin of Morgoth and the clear "
            "majesty of the Host of the West. Eönwë gazes down from beneath his blinding silver "
            "banner — neither mocking nor hasty, his eyes bright with the memory of your shared "
            "kinship among the Maiar. Yet his answer is unyielding: he has not the authority to "
            "pardon one of his own order. You must return with him across the Sundering Seas to "
            "Aman and abide the sentence of Manwë upon Taniquetil. Beside the waiting swan-ships, "
            "humiliation, ambition, and true penitence divide the Second Age."
        ),
        "options": [
            {
                "text": "Shrink back in dread of Manwë's chains and flee unseen into the shadowed East as soon as Eönwë's host turns toward the ships.",
                "reactions": [
                    {
                        "text": "The thought of kneeling in grey penance beneath Tulkas's stare and centuries of humbling labor turns your blood to ice. When twilight settles over the shore, you slip away from the bright pavilions and vanish eastward beyond the Blue Mountains — free, unpardoned, and already plotting survival.",
                        "next": "enc_056",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pRepentance_Sauron", -0.14),
                            ("p2Eonwe_Mercy_Sauron", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Dread of long servitude smothers your brief remorse before the swan-ships weigh anchor. Slipping under cloak of shadow into the broken lands of Eriador, you swear never again to place your neck within reach of either Vala or hound.",
                        "next": "enc_056",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pRepentance_Sauron", -0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "You bow low until Eönwë's banner passes down the strand, then melt silently into the rising mist toward the East. Even in flight you preserve a fair, courteous mask — already weighing which Elven smiths chose to remain east of the Sea.",
                        "next": "enc_056",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pRepentance_Sauron", -0.10),
                            ("pTrust_Annatar", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Remain in fair form across Middle-earth after the Host departs, vowing to heal this ruined continent by your own disciplined order.",
                "reactions": [
                    {
                        "text": "Why submit to sterile penance in Aman when the Valar once again abandon a shattered continent to drift into ruin? Remaining east in radiant grace, you walk inland determined to rebuild Middle-earth's broken realms under clean architecture — starting with the proud Noldorin smiths who lingered behind.",
                        "next": "enc_056",
                        "des": ("Order_Chaos", 0.50, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pTrust_Annatar", 0.10),
                            ("pRepentance_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "At first your motives are not wholly foul: you genuinely despise the waste and squalor left behind by the War of Wrath. Yet as the last white sail fades westward, your vision of healing already narrows into a quiet certainty that only your will can order the East.",
                        "next": "enc_056",
                        "des": ("Craft_Sorcery", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", 0.10),
                            ("pTrust_Annatar", 0.08),
                        ],
                    },
                    {
                        "text": "You watch Eönwë's fleet vanish behind the horizon with cool, sovereign composure. Let Manwë keep his western garden; wearing the bright guise of a bringer of gifts, you turn toward Eriador and the waiting forges of the Second Age.",
                        "next": "enc_056",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pTrust_Annatar", 0.10),
                            ("pSuspicion_Annatar", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Submit genuinely to Eönwë's word without reservation and walk down to the white pier to board the swan-ship for Valinor.",
                "vis": make_gate_and("pRepentance_Sauron", "Greater Than or Equal To", 0.25, "Domination_Mercy", "Less Than or Equal To", 0.05),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.05, "pRemorse_Sauron", "Greater Than or Equal To", 0.25),
                "reactions": [
                    {
                        "text": "Pride breaks cleanly at last, without bitterness or hidden cipher. You lay your bare hands upon the white rail of Eönwë's swan-ship and step aboard as the silver sails fill with western wind — consenting wholly to Manwë's judgment and the long, quiet mending of Mairon.",
                        "next": "page_end_penitent_of_valinor",
                        "des": ("pRepentance_Sauron", 0.55, "Domination_Mercy", -0.50, 0.12, ("pRemorse_Sauron", 0.45, -0.25)),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "effects": [
                            ("pRepentance_Sauron", 0.14),
                            ("pRemorse_Sauron", 0.14),
                            ("Domination_Mercy", -0.14),
                            ("p2Aule_Hope_Mairon", 0.14),
                            ("Morgoth_Echo", -0.14),
                            ("Autonomy_Fealty", -0.12),
                        ],
                    },
                    {
                        "text": "At the very gangplank of the white ship, the stern gazes of the Vanyar mariners strike your old pride like cold iron. Unable to endure centuries of silent subordination, you turn sharply back along the wet sand and stride eastward into the rising Second Age.",
                        "next": "enc_056",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.35, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pRepentance_Sauron", -0.10),
                            ("FairForm_Terror", 0.08),
                            ("pTrust_Annatar", 0.06),
                        ],
                    },
                    {
                        "text": "One foot upon the timber, a sudden choking dread of Mandos's silent halls and Aulë's sorrowful eyes freezes your spirit. Pulling your silver cloak tight, you step backward off the pier before the hawser casts off and disappear into Middle-earth's dusk.",
                        "next": "enc_056",
                        "des": ("Guile_Candor", 0.45, "Morgoth_Echo", 0.40, 0.00),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pRepentance_Sauron", -0.10),
                            ("p2Eonwe_Mercy_Sauron", -0.06),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Ask Eönwë privately whether Ilúvatar's Music holds an unvoiced reconciliation for a fallen smith who loved order too fiercely.",
                "secret": True,
                "vis": make_metric_gate("Order_Chaos", 0.35, "Domination_Mercy", -0.20, 0.55, "p2Eonwe_Mercy_Sauron", "Greater Than or Equal To", 0.16),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.10, "pRemorse_Sauron", "Greater Than or Equal To", 0.20),
                "reactions": [
                    {
                        "text": "Eönwë's hand stills upon his sheathed hilt, and a luminous hush falls between the two of you as the Host marches toward the shore. He bids you meet him alone at dusk beside one unmoored swan-ship where the final unwritten chord of the Music awaits your answer.",
                        "next": "page_secret_06",
                        "des": ("p2Eonwe_Mercy_Sauron", 0.50, "pRemorse_Sauron", 0.45, 0.12, ("Order_Chaos", 0.35, -0.30)),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_secrets_apocrypha"],
                        "deactivate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "effects": [
                            ("p2Eonwe_Mercy_Sauron", 0.14),
                            ("pRepentance_Sauron", 0.12),
                            ("pRemorse_Sauron", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Your unadorned question pierces past war and heraldry to the First Theme you once sang together before time began. Saying nothing aloud before the captains, Eönwë lowers his silver banner by a hand's breadth and leaves a single white pavilion standing for you by the tide.",
                        "next": "page_secret_06",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_secrets_apocrypha"],
                        "deactivate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "effects": [
                            ("p2Eonwe_Mercy_Sauron", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Eönwë listens with grave sorrow, yet sees the stubborn spark of self-justification still hiding behind your philosophy. He repeats Manwë's summons cleanly, and as evening cools the shore you turn away eastward — carrying his unanswered question into the forges of the Second Age.",
                        "next": "enc_056",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.35, 0.00),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Eonwe_Mercy_Sauron", 0.06),
                            ("FairForm_Terror", 0.08),
                            ("pTrust_Annatar", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_act4_encounters(start_index: int = 41) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_act4_tol_in_gaurhoth",
        specs=ACT4_SPECS,
        start_creation_index=start_index,
        act_num=4,
    )
