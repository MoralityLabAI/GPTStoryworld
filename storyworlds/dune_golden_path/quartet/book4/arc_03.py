#!/usr/bin/env python3
"""Book IV (God Emperor of Dune) · Arc 03: Siona's Defiance, The Blazing Sareer & Raw Spice Essence."""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b4_a03_e01",
        "title": "Saliva on the Ixian Cowl",
        "prose": (
            '"The rebel who spits at the throne still confesses how desperately she needs the throne to notice her." '
            '—From "The Stolen Journals," Citadel Vault VII. '
            "Beneath the Citadel's high ramp, Siona stands bruised and unbound between Fish Speaker spears, her tunic "
            "still torn from the D-wolf hunt in the Forbidden Forest. Moneo stiffens beside your suspensor-cradled "
            "royal cart as his daughter gathers dry dust-phlegm and spits squarely onto the armored bronze cowl "
            "inches below your hooded face."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Let the spit dry untouched on the bronze cowl and commend Siona for spending water on honesty.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona flinches as your calm remark transforms her insult into an archaic Fremen gesture of respect, leaving her breathless while Moneo exhales a trembling lungful of relief beside the stanchion.",
                        "next": "b4_a03_e09",
                    },
                    {
                        "text": "Your serene irony infuriates the young rebel further; she wipes her mouth with a dirt-streaked wrist and snaps that ancient desert proverbs mean nothing coming from a four-ton parasite.",
                        "next": "b4_a03_e10",
                    },
                    {
                        "text": "Moneo's eyes widen as he realizes you welcomed the provocation—his daughter's reckless fire is not an affront to punish, but the exact metallic temper your breeding ledgers awaited.",
                        "next": "b4_a03_e11",
                    },
                ],
            },
            {
                "text": "Roll the royal cart forward until your shadow swallows her boots, letting the Worm's dry ozone silence the courtyard.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The suspensor hum deepens into sub-audible menace; Fish Speakers drop to one knee along the flagstones, yet Siona locks her heels against the stone and refuses to yield half a finger's ground.",
                        "next": "b4_a03_e10",
                    },
                    {
                        "text": "A ripple of pre-worm fury twitches along your lower folds, forcing Moneo to interpose his thin forearm with practiced terror before the primal predator inside you can crush his child.",
                        "next": "b4_a03_e11",
                    },
                    {
                        "text": "Even under your overwhelming mass, Siona watches your small human eyes rather than the monstrous flanks—sensing that fearlessness is the one coin capable of purchasing your genuine attention.",
                        "next": "b4_a03_e09",
                    },
                ],
            },
            {
                "text": "Order Moneo to wipe the cowl calmly and announce that his daughter walks with you into the Sareer today.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo obeys with stiff courtly grace, his kerchief concealing trembling knuckles, while Siona's triumphant sneer cracks at the unexpected sentence of an unescorted march into the waterless dunes.",
                        "next": "b4_a03_e11",
                    },
                    {
                        "text": "Siona mocks her father aloud for scrubbing a tyrant's bronze like a scullery servant, driving a blade of humiliation through Moneo's composure that makes every watching Fish Speaker bristle.",
                        "next": "b4_a03_e09",
                    },
                    {
                        "text": "Behind Moneo's stricken bow you perceive a flicker of terrible pride: he knew this morning would come, and secretly prayed Siona's defiance might survive the test that broke his own youth.",
                        "next": "b4_a03_e10",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the dry salt crust on Siona's cheek and tell her the Sareer already demands back that moisture.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sandrider diagnosis strips away her courtyard theater in a single breath; Siona touches her sunburned cheek as if suddenly hearing the vast dry silence waiting past the perimeter wall.",
                        "next": "b4_a03_e09",
                    },
                    {
                        "text": "She bristles at your desert cadence and spits a second time onto the paving slabs, swearing she would sooner bleach to bone in the erg than drink a single thimble from your hand.",
                        "next": "b4_a03_e10",
                    },
                    {
                        "text": "The old Stilgar memory inside you stirs with wry approval—she wastes water like a green-world child, yet the fierce stubborn chin beneath her dust is unmistakably Sietch Tabr's true seed.",
                        "next": "b4_a03_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e02",
        "title": "A Father Between Worm and Daughter",
        "prose": (
            "Moneo steps half a pace between Siona and the royal cart, his thin hands hovering in the old, "
            "automatic posture of a Majordomo quieting an imminent tremor in your flanks. His daughter's lip curls "
            "at his servility, calling him the Worm's trained dog before the assembled Fish Speaker guard. The "
            "cinnamon-sharp scent of your brewing impatience thickens the courtyard air while Moneo's gray eyes plead "
            "silently for mercy without daring to break imperial protocol."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Speak softly to Moneo alone, thanking him for thirty years of discipline while ignoring Siona's taunts completely.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Color returns slowly to Moneo's weathered cheeks as he bows over his sash, while Siona's outrage flares sharper at being treated like an unruly child excluded from an adult council.",
                        "next": "b4_a03_e10",
                    },
                    {
                        "text": "Siona steps around her father's shoulder to block your sightline, insisting that Moneo's loyalty is merely fear dressed in ceremonial linen and demanding you judge her without his mediation.",
                        "next": "b4_a03_e11",
                    },
                    {
                        "text": "Moneo's shoulders relax half a millimeter, yet his guarded glance toward Siona betrays a deeper dread: your gentleness toward him always precedes a far harsher crucible for someone he loves.",
                        "next": "b4_a03_e12",
                    },
                ],
            },
            {
                "text": "Remind Siona bluntly that her father endured the same desert test she now sneers at from safety.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona freezes mid-scowl, her gaze snapping back to Moneo's lined throat and sun-scarred temples as she confronts for the first time a buried past her father never dared recount.",
                        "next": "b4_a03_e11",
                    },
                    {
                        "text": "Moneo flinches as though struck across the collarbone, whispering that some burdens belong only to the silence of the Golden Path, while Siona scoffs that survival made him a slave.",
                        "next": "b4_a03_e12",
                    },
                    {
                        "text": "The revelation fractures Siona's tidy rebel mythology—if her servile father once fought you with equal venom and bowed afterward, then something waited in the Sareer far deadlier than mere chains.",
                        "next": "b4_a03_e10",
                    },
                ],
            },
            {
                "text": "Dismiss Moneo from the courtyard immediately so father and daughter cannot shield each other with old grief.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo turns on his heel without looking back, honoring the harsh mercy of obedience, leaving Siona starkly alone beside your immense gray length as the courtyard doors boom shut.",
                        "next": "b4_a03_e12",
                    },
                    {
                        "text": "Siona calls after her departing father in sudden raw bitterness, angry both that he obeyed your syllable and that her own chest tightens at watching his bent back disappear.",
                        "next": "b4_a03_e10",
                    },
                    {
                        "text": "Before clearing the archway, Moneo slips a discreet hand-sign to the Fish Speaker watch-commander—quietly ensuring no overzealous acolyte interferes while you take his daughter toward the sand.",
                        "next": "b4_a03_e11",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Arrest the Worm's muscular tremor in mid-spasm so Moneo sees absolute human sovereignty still rules your flesh.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "With prana-bindu precision honed across thirty-five centuries, you lock every sandtrout fold into glassy stillness; Moneo's terror melts into awed devotion while Siona stares uneasily at your sudden human calm.",
                        "next": "b4_a03_e10",
                    },
                    {
                        "text": "Suppressing the predator reflex costs a sharp internal burn beneath your ribs, and Siona catches the tiny twitch of your nostril—deducing correctly that your self-control is never quite effortless.",
                        "next": "b4_a03_e11",
                    },
                    {
                        "text": "Moneo recognizes the rare stillness as a warning greater than rage: when the Worm sleeps so cleanly inside the man, Leto II has already decided to stake his own bloodline on the desert.",
                        "next": "b4_a03_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e03",
        "title": "The Names of the Dead Rebels",
        "prose": (
            "Siona thrusts her stained forearm toward your royal cart, refusing to wash away the dried blood "
            "of Topri and Ulot torn down by D-wolves in the Forbidden Forest. She recites every fallen rebel's "
            "name like a liturgical curse against your three-millennia Peace. Beside the bronze parapet, Moneo "
            "lowers his gaze in silent mourning, knowing his daughter holds those deaths as armor against ever "
            "hearing a single truth from your lips."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Recite their full lineages and secret childhood nicknames yourself, proving no rebel dies unseen by the Tyrant.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every intimate detail strikes Siona like cold iron; her bravado drains into horrified vertigo as she realizes her clandestine cell operated inside a glass bowl since its first whispered oath.",
                        "next": "b4_a03_e11",
                    },
                    {
                        "text": "She covers her ears with blood-smudged palms and shouts that memorizing your victims' names makes you an even viler butcher, spitting her defiance back against the Citadel's echoing vaults.",
                        "next": "b4_a03_e12",
                    },
                    {
                        "text": "Wait—one name lingers faintly blurry at the edge of your recitation where Siona stood closest to Topri, hinting that her proximity already muddies the sharp edges of your oracle memory.",
                        "next": "b4_a03_e13",
                    },
                ],
            },
            {
                "text": "Ask Siona coldly why she led water-softened tavern dreamers against wolf-beasts built to cull the slow.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your harsh tactical question pierces straight past her slogans to the survivor's guilt gnawing beneath her ribs; her jaw clenches shut as tears of fury shine against her gritty lashes.",
                        "next": "b4_a03_e12",
                    },
                    {
                        "text": "Siona lunges a step forward until Fish Speaker pikes cross before her throat, screaming that dying free in the dark outweighs ten thousand cowardly years crawling beneath your stagnant Peace.",
                        "next": "b4_a03_e13",
                    },
                    {
                        "text": "Moneo shifts his weight uneasily—he hears in your cruelty the exact tone of an ancient Fremen Naib weeding weak water-discipline before a raid, and dreads what Siona's anger will hatch.",
                        "next": "b4_a03_e11",
                    },
                ],
            },
            {
                "text": "Acknowledge their courage without apology and offer Siona the chance to learn whether their blood bought anything.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The absence of mockery disarms Siona more than threats ever could; her raised forearm drops an inch as fierce curiosity wrestles with hatred inside her dark Atreides eyes.",
                        "next": "b4_a03_e13",
                    },
                    {
                        "text": "She rejects your solemnity as priests' theater, insisting that no cosmic sermon from a monster's mouth can balance the ledger for friends shredded in the night mud for stolen parchment.",
                        "next": "b4_a03_e11",
                    },
                    {
                        "text": "Moneo glances sharply at your face, sensing the ancient grief of Paul and Chani leaking through your voice—you mourn those dead youths far more genuinely than Siona could ever believe.",
                        "next": "b4_a03_e12",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the thin golden thread running from Topri's fallen satchel straight to Siona's unbowed pulse.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You follow the shimmering probability web from the bloodied forest to this terrace and discover a faint silver fog pooling around Siona's ribcage—proof her survival matters beyond every rebellion.",
                        "next": "b4_a03_e11",
                    },
                    {
                        "text": "Reaching too fiercely into the recent slaughter unleashes a dizzying surge of alternate deaths where Siona fell beside Topri, tightening your throat until Moneo notices your sudden ragged inhalation.",
                        "next": "b4_a03_e12",
                    },
                    {
                        "text": "You whisper that she survived because the forest needed a witness rather than a martyr, and Siona recoils—unsettled by the eerie conviction that you allowed her theft on purpose.",
                        "next": "b4_a03_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e04",
        "title": "Stripping the Museum Silk",
        "prose": (
            "Inside the sandstone preparation lock above the Sareer escarpment, you command Siona to surrender "
            "her rebel cloak, soft off-world boots, and chased silver water-flasks. On the stone bench lies a "
            "genuine old-pattern Fremen stillsuit—gray, creosote-scented, patched with authentic micro-sandwich "
            "fabrics from Sietch Tabr's forgotten looms. Siona eyes the ugly desert skin with contempt, accustomed "
            "only to the embroidered ceremonial costumes worn by Museum Fremen on festival days."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Leave her to buckle the ancient stillsuit unaided so every blunder teaches her its own salt price.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona yanks the unfamiliar shoulder catches shut with stubborn pride, refusing to ask a single question even while her left thigh-valve sits dangerously loose beneath the stiff desert weave.",
                        "next": "b4_a03_e12",
                    },
                    {
                        "text": "Her fingers fumble over the antique heel-pump straps until embarrassment darkens her cheekbones, prompting her to hurl her discarded Museum scarf angrily against the stone wall.",
                        "next": "b4_a03_e13",
                    },
                    {
                        "text": "Inside your ancestral chorus, Stilgar's stern voice grumbles that letting an untaught girl misfit her seals borders on murder—yet her fierce self-reliance already echoes the old sietch spirit.",
                        "next": "b4_a03_e14",
                    },
                ],
            },
            {
                "text": "Instruct her sharply in each catchpocket seal and noseplug tube using the harsh clipped cadences of Sietch Tabr.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Surprised by the unadorned utility of your desert instructions, Siona sets aside sarcasm long enough to snap the forehead seal tight and test the dry draw of the catchtube.",
                        "next": "b4_a03_e13",
                    },
                    {
                        "text": "She bristles at your antique Chakobsa terms, mocking you for playing museum curator over a dead culture you drowned beneath irrigated rivers three thousand harvests ago.",
                        "next": "b4_a03_e14",
                    },
                    {
                        "text": "As her thumbs find the rhythm of the waist-locks, her muscle memory clicks with startling speed—proving how deeply Atreides-Fremen instincts still sleep beneath three millennia of green comfort.",
                        "next": "b4_a03_e12",
                    },
                ],
            },
            {
                "text": "Toss her ornamental silver flasks into the waste chute and remind her that real Fremen distrusted decoration.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The clatter of silver vanishing down the stone shaft snaps Siona's gaze back to the drab gray suit; without her romantic rebel props, she looks suddenly smaller and far more honest.",
                        "next": "b4_a03_e14",
                    },
                    {
                        "text": "She protests fiercely that one flask belonged to her dead comrade Ulot, accusing you of desecrating memory simply to prove your petty mastery over trivial possessions.",
                        "next": "b4_a03_e12",
                    },
                    {
                        "text": "Watching the silver disappear awakens a sharp flicker in Siona's eyes: she begins suspecting that this entire expedition was engineered to strip away her illusions before killing or remaking her.",
                        "next": "b4_a03_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e05",
        "title": "Moneo's Quiet Plea at the Perimeter Gate",
        "prose": (
            '"To love a child under the Golden Path is to watch her walk into fire while your own hands hold the tinder." '
            '—From "Moneo\'s Private Marginalia," sealed in Dar-es-Balat. '
            "Where Rakis's eucalyptus shelterbelts end abruptly at a razor line of bleached sand, Moneo kneels beside "
            "your cart's control stanchion. His voice drops below Fish Speaker hearing as he begs you to grant Siona "
            "at least two emergency liters of water or a hidden ornithopter shadow above the dunes."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Refuse every drop of hidden water and tell Moneo that mercy here would ruin three millennia of breeding.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo bows his graying head until his forehead nearly touches the warm bronze rail, accepting your verdict with the dry, terrible dignity of a man who already gave everything to the Path.",
                        "next": "b4_a03_e13",
                    },
                    {
                        "text": "A rare spark of paternal rebellion flashes in Moneo's pale eyes as he whispers that even the Golden Path can bleed dry if its gardener kills his finest sprout out of impatience.",
                        "next": "b4_a03_e14",
                    },
                    {
                        "text": "Standing ten paces ahead in her gray stillsuit, Siona catches Moneo's kneeling silhouette and misreads his agony completely—convinced he is begging for his own favor rather than her survival.",
                        "next": "b4_a03_e15",
                    },
                ],
            },
            {
                "text": "Permit Moneo to station one silent rescue thopter beyond the northern ridge, strictly forbidden to cross until dawn.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Grateful tears briefly rim Moneo's eyes before courtly iron locks them back; he dispatches the coded hand-order at once, securing a slender margin without tainting the desert's solitude.",
                        "next": "b4_a03_e14",
                    },
                    {
                        "text": "Your concession unsettles your own ancestral voices—old desert warriors hiss that a safety net within flying distance subtly softens the predator's edge required to wake Siona's hidden gift.",
                        "next": "b4_a03_e15",
                    },
                    {
                        "text": "Moneo nods solemnly, yet as he rises you sense his quiet calculation: should Siona emerge transformed tomorrow, that very aircraft could become the instrument of her escape from your grasp.",
                        "next": "b4_a03_e13",
                    },
                ],
            },
            {
                "text": "Ask Moneo softly whether he truly wants Siona rescued, or whether he fears seeing her pass his own test.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Truth pierces Moneo cleanly; he admits in a cracked whisper that he dreads watching her break as he broke, yet dreads even more watching her grow hard enough to slay you.",
                        "next": "b4_a03_e15",
                    },
                    {
                        "text": "Moneo stiffens at the psychological scalpel, replying formally that a Majordomo's private fears are irrelevant beside his oath to guard the Lord Leto's flesh and design.",
                        "next": "b4_a03_e13",
                    },
                    {
                        "text": "The question lingers in Moneo's chest long after you turn toward the dunes—planting the first quiet seed of acceptance for the distant day his daughter will finally ambush your bridge.",
                        "next": "b4_a03_e14",
                    },
                ],
            },
            {
                "text": "[VOICE] Bind Moneo's grief with one warm bass harmonic so he holds the Citadel steady through the coming night.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your resonant pitch settles like heavy velvet over Moneo's frayed nerves; his breathing evens out, and he rises with calm, unshakable certainty to guard the perimeter gates until dawn.",
                        "next": "b4_a03_e13",
                    },
                    {
                        "text": "Moneo obeys the compulsion instantly, yet a fleeting shadow of resentment crosses his brow—hating how effortlessly three millennia of Bene Gesserit mastery can rearrange a father's sorrow.",
                        "next": "b4_a03_e14",
                    },
                    {
                        "text": "Siona hears the strange sub-harmonic vibrate across the sand and shivers involuntarily, realizing for the first time how fragile human will becomes when caught inside your vocal architecture.",
                        "next": "b4_a03_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e06",
        "title": "Abandoning the Royal Cart",
        "prose": (
            "Beyond the dry-gate threshold, you cut power to the Ixian suspensor cradles and pour four tons of "
            "segmented sandtrout flesh over the bronze lip directly onto scorching desert gravel. The Fish Speaker "
            "escort averts its eyes from the unarmored vulnerability of their God meeting naked earth. Siona "
            "watches your immense gray rings uncoil across the grit with dry-mouthed shock, stripped suddenly of "
            "the comfortable caricature of an immobile cripple trapped inside a gilded machine."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Surge swiftly across the loose gravel in a sudden sandworm ripple so Siona grasps your terrible desert speed.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dust roars beneath your ribbed segments as you carve a clean arc around Siona faster than a sprinting man; her hand flies instinctively to an empty belt where no knife hangs.",
                        "next": "b4_a03_e14",
                    },
                    {
                        "text": "The burst of speed wakes the hungry heat of the Worm within your spine, forcing you to brake violently in a plume of silica before predatory instinct overrides pedagogical intent.",
                        "next": "b4_a03_e15",
                    },
                    {
                        "text": "Siona recovers her balance with impressive quickness, noting how sand clings unevenly to your forward joints—already cataloging anatomical weaknesses even while her heart pounds in terror.",
                        "next": "b4_a03_e16",
                    },
                ],
            },
            {
                "text": "Ease onto the hot stone slowly and invite Siona to walk beside you without guards, machines, or titles.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stripped of bronze panoply and priestly banners, your unadorned gray body looks hauntingly ancient; Siona hesitates, then steps onto the gravel beside your cowl with grim, silent curiosity.",
                        "next": "b4_a03_e15",
                    },
                    {
                        "text": "Siona sneers that discarding a royal carriage does not make a four-ton tyrant an equal, striding ten paces ahead to refuse even the illusion of shared companionship across the dust.",
                        "next": "b4_a03_e16",
                    },
                    {
                        "text": "Watching from the abandoned cart, Moneo feels a chill down his ribs: whenever Leto sheds Ixian iron for raw Arrakeen grit, history is preparing to shed another old skin.",
                        "next": "b4_a03_e14",
                    },
                ],
            },
            {
                "text": "Command the Fish Speakers to haul the empty cart back inside the Citadel so neither of you has a retreat.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The suspensor deck glides away behind the bronze gates with a hollow chime, leaving absolute quiet over the Sareer; Siona's gaze tracks the closing seam with sudden, sobering clarity.",
                        "next": "b4_a03_e16",
                    },
                    {
                        "text": "The senior Fish Speaker officer dares a breathless objection about sudden rain squalls from the northern canals, earning a blistering glare from Moneo before she reluctantly obeys your order.",
                        "next": "b4_a03_e14",
                    },
                    {
                        "text": "Siona catches the officer's muttered dread of rain and files that precious fragment away behind stony eyes—water can hurt the God Emperor far more swiftly than any rebel lasgun.",
                        "next": "b4_a03_e15",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Taste the dry silica beneath your ventral rings and draw Siona onto the firm wind-packed crest line.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Dry sand welcomes your living skin like an old lover after centuries of damp stone; you guide Siona onto packed wind-crust where her footsteps stop wasting half her strength in loose scree.",
                        "next": "b4_a03_e14",
                    },
                    {
                        "text": "Siona stubbornly swerves down into soft drift-sand solely to reject your guidance, exhausting her calves within two hundred paces while glaring sideways at your effortless gliding wake.",
                        "next": "b4_a03_e15",
                    },
                    {
                        "text": "Beneath her hostility, Siona cannot suppress a brief flash of wonder at seeing the last Maker move upon its true element—a living memory older than every empire on Rakis.",
                        "next": "b4_a03_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e07",
        "title": "The Empty Canteens of the Qanat Line",
        "prose": (
            "Beside the final stone qanat murmuring with green-Rakis canal water, you take Siona's confiscated "
            "canteen in your small human fingers and upend it until every bright drop hisses away into bleached "
            "caliche dust. Behind you drifts the damp scent of wet clover and poplar leaves; ahead shimmers a "
            "bone-dry furnace of gypsum dunes. Siona's eyes burn with incredulous fury as the last puddle vanishes "
            "without leaving even a dark stain."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_chani",
        "options": [
            {
                "text": "Tell Siona that anyone carrying canal water into the Sareer carries the soft cowardice of green Rakis inside her.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The harsh desert creed strikes a chord older than her politics; Siona kicks the empty canteen across the gravel and turns her face squarely toward the shimmering southern dunes.",
                        "next": "b4_a03_e15",
                    },
                    {
                        "text": "She laughs bitterly at your hypocrisy, reminding you that you alone engineered the green rivers and fat orchards that turned Fremen descendants into Museum tourists in the first place.",
                        "next": "b4_a03_e16",
                    },
                    {
                        "text": "Inside your memory Chani murmurs wryly that Siona is half right—you starved the desert to breed longing for freedom, yet only thirst can reveal who still remembers how to live.",
                        "next": "b4_a03_e09",
                    },
                ],
            },
            {
                "text": "Allow Siona one final unhurried drink straight from the cold qanat stones before crossing the dry threshold.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pride wrestles briefly with instinct before Siona drops to one knee, cups a single measured palmful without greed, and rises with cold determination glistening on her chin.",
                        "next": "b4_a03_e16",
                    },
                    {
                        "text": "Siona refuses to touch the canal water out of spite, spitting once toward the stone sluice and swearing she will not accept charity timed by her jailer's stopwatch.",
                        "next": "b4_a03_e09",
                    },
                    {
                        "text": "Her restraint when offered abundance reveals a disciplined streak beneath the noisy rebel posture—she drinks neither like a pampered courtier nor like a broken captive.",
                        "next": "b4_a03_e15",
                    },
                ],
            },
            {
                "text": "Crush the empty metal canteen flat between your forearms and remind her that your own flesh carries no water either.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The screech of folding alloy silences Siona's retort; staring at your dry, water-hating scales, she realizes this ordeal cuts closer to your own trapped biology than she ever imagined.",
                        "next": "b4_a03_e09",
                    },
                    {
                        "text": "She scoffs that a four-ton sandworm boasting about skipping water is like a stone boasting it never bleeds, marching away from the sluice with furious white knuckles.",
                        "next": "b4_a03_e15",
                    },
                    {
                        "text": "Beneath her mockery, Siona notices how swiftly you jerked your flank back from a stray spray of canal mist—confirming the whispered rebel rumor that pure water burns your skin.",
                        "next": "b4_a03_e16",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Measure the exact hydration threshold where Siona's rebel armor dissolves without snapping her heart.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your oracle calculus maps her electrolyte curve across nine blistering hours, fixing the razor-narrow path where pride burns away cleanly while leaving enough blood pressure for tonight's spice dose.",
                        "next": "b4_a03_e15",
                    },
                    {
                        "text": "Halfway through the projection, the bright timeline blurs into milky static around midnight—a disturbing blind shimmer reminding you that Siona refuses to remain an obedient equation.",
                        "next": "b4_a03_e16",
                    },
                    {
                        "text": "You pause beside the vanishing wet patch on the caliche, struck by sudden exhilaration: for the first time since Paul walked blind into the erg, you genuinely cannot predict whether she lives.",
                        "next": "b4_a03_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e08",
        "title": "No Witness Beyond the Wall",
        "prose": (
            "The colossal bronze blast-doors of the Sareer perimeter boom shut behind you, sealing away the Fish "
            "Speaker cohorts, the humming weather-baffles, and even Duncan Idaho's distant brooding stare from the "
            "high ramparts. Siona stands with clenched fists upon the first wind-rippled slipface. For the first "
            "time since her capture, the fierce theatrical certainty leaves her shoulders as she understands there "
            "is no crowd out here to applaud a martyr."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Point across the empty dune sea and ask who Siona becomes once nobody watches her rebel speeches.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silence answers before Siona can; her chin dips a fraction as the vast glare strips away tavern applause, forcing her to confront whether her hatred stands upright on its own bone.",
                        "next": "b4_a03_e16",
                    },
                    {
                        "text": "She whirls back with blazing eyes and declares that she does not need an audience to despise a tyrant—only memory, breath, and the first sharp stone she can reach.",
                        "next": "b4_a03_e09",
                    },
                    {
                        "text": "The emptiness stirs an ironic parallel with Duncan Idaho back at the Citadel: both rebels dream of heroic duels, yet only desert solitude teaches what survives after glory rots.",
                        "next": "b4_a03_e10",
                    },
                ],
            },
            {
                "text": "Offer Siona a bare sporting chance: outrun you to the far gypsum crest and you will open the gate.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Suspicion narrows her eyes before competitive Atreides fire wins out; she breaks into a hard diagonal sprint up the slipface, forcing her lungs immediately into honest desert labor.",
                        "next": "b4_a03_e09",
                    },
                    {
                        "text": "Siona folds her arms and refuses to run like a hound chasing a bone, informing you icily that she will walk your desert at her own pace rather than perform for your amusement.",
                        "next": "b4_a03_e10",
                    },
                    {
                        "text": "Though she knows the wager is rigged by your sheer stride, the dare awakens her keen predator's eye—she begins scanning wind-scoured outcrops for cover instead of cursing the sky.",
                        "next": "b4_a03_e16",
                    },
                ],
            },
            {
                "text": "Say nothing at all and glide silently southward, leaving Siona to choose between following or dying alone.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your refusal to argue robs her defiance of friction; after twenty agonizing heartbeats of staring at the locked bronze gate, Siona curses softly and stalks into your broad dust wake.",
                        "next": "b4_a03_e10",
                    },
                    {
                        "text": "Siona strikes off thirty degrees eastward from your track out of sheer bloody-mindedness, forcing you to angle across two steep wind-ridges before heat-stroke claims her prematurely.",
                        "next": "b4_a03_e16",
                    },
                    {
                        "text": "Without words between you, the desert itself assumes the role of interrogator—already whispering to Siona's bones that every comfort back behind that wall was borrowed from your will.",
                        "next": "b4_a03_e09",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Read the subtle tremor in Siona's calf muscles and pace her exactly to the edge of athletic exhaustion.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your prana-bindu eye tracks every tendon flick through the gray stillsuit fabric, calibrating your gliding tempo until Siona's breathing strips down to clean, rhythmic endurance without collapse.",
                        "next": "b4_a03_e16",
                    },
                    {
                        "text": "Sensing herself paced like a prized hunting beast inflames Siona's pride; she surges recklessly ahead onto loose scree until a twisted ankle nearly drops her face-first into hot gravel.",
                        "next": "b4_a03_e09",
                    },
                    {
                        "text": "Watching her recover mid-fall with uncanny reflexive balance confirms an extraordinary secret: her Bene Gesserit-Atreides nerves are already faster than Moneo's ever were at her age.",
                        "next": "b4_a03_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e09",
        "title": "Walking Without Rhythm in a Dead Erg",
        "prose": (
            '"The city rebel marches like a soldier on parade; the desert eats soldiers before midday." '
            '—From "Oral History of the Sareer," recorded by the Fish Speakers. '
            "Two hours deep into the blazing erg, sunlight slams back off ribbed silica like hammered brass. "
            "Siona plods in rigid urban strides that sink calf-deep at every step, burning precious water with "
            "each clumsy wrench of her knees, while your huge gray flank glides effortlessly beside her, casting "
            "a narrow band of moving shadow she stubbornly refuses to enter."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Mock her urban parade-march softly and tell her how Stilgar's children walked sand before they could talk.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stung by the ghost of true Fremen craft, Siona watches the collapse of each footprint and begins breaking her stride—drag, step, pause—saving half her breath before the next dune crest.",
                        "next": "b4_a03_e17",
                    },
                    {
                        "text": "She snaps back through dry teeth that there are no wild sandworms left in this dead zoo to fear anyway, plunging stubbornly straight through the softest trough in defiant waste.",
                        "next": "b4_a03_e18",
                    },
                    {
                        "text": "Hearing Stilgar's name stripped of Museum reverence shifts something behind Siona's sun-squinting eyes; she realizes you remember real Fremen not as saints, but as unforgiving survivalists.",
                        "next": "b4_a03_e19",
                    },
                ],
            },
            {
                "text": "Angle your broad dorsal ridge toward the sun so your moving shadow falls uninvited across her burning shoulders.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For ten defiant paces Siona tries to step outside your cool strip of shade, until dizzy heat forces her to yield grudgingly and walk within arm's reach of your cinnamon-scented flank.",
                        "next": "b4_a03_e18",
                    },
                    {
                        "text": "Your unsolicited shelter outrages her; she halts dead in the blistering glare and dares you to drag her bodily rather than pretend a jailer's shadow counts as kindness.",
                        "next": "b4_a03_e19",
                    },
                    {
                        "text": "Walking close enough to feel the dry furnace-radiance of your living scales teaches Siona a startling physical truth—beneath the godlike myth, you are a creature of raw chemistry and weight.",
                        "next": "b4_a03_e17",
                    },
                ],
            },
            {
                "text": "Leave her strictly in full sun while challenging her to find the firm wind-crust hidden beneath the loose drift.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Thirst sharpens her observation where lectures failed; Siona spots the paler ripple-grain along the lee ridge and cuts across onto packed sand with a grunt of fierce self-discovery.",
                        "next": "b4_a03_e19",
                    },
                    {
                        "text": "Blinded by sweat stinging beneath her brow-band, she misreads a wind-hollow for firm crust and plunges thigh-deep into scalding powder, cursing your name until her voice cracks dry.",
                        "next": "b4_a03_e17",
                    },
                    {
                        "text": "As Siona learns to read wind-grain with her own soles, the desert begins teaching her an older lesson than rebellion—competence pays immediately, while posturing collects death.",
                        "next": "b4_a03_e18",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Sing the ancient three-beat sandwalk cadence in a dry whisper that steadies her erratic lungs.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Before her mind can reject the Tyrant's voice, her exhausted feet obey the old broken meter—gliding cleanly across the slipface while her chest stops heaving in panicky gasps.",
                        "next": "b4_a03_e17",
                    },
                    {
                        "text": "Catching herself matching your antique chant makes Siona flush beneath her grime; she breaks stride violently just to prove her nervous system still belongs to her alone.",
                        "next": "b4_a03_e18",
                    },
                    {
                        "text": "Stilgar's ghost laughs quietly inside your Other Memory: the girl hates every syllable you utter, yet her body remembers the old Dune as swiftly as blood remembers salt.",
                        "next": "b4_a03_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e10",
        "title": "Salt Crust on a Rebel Tongue",
        "prose": (
            "Noon pins the Sareer flat beneath a white-hot sky stripped of clouds. Salt crusts the corners of "
            "Siona's cracked lips around her stillsuit noseplugs, yet she wastes precious moisture spitting out "
            "rehearsed manifestos about liberty, stolen parliaments, and ancient Atreides honor. Every passionate "
            "sentence evaporates uselessly into shimmering heat-waves while you glide alongside in quiet patience, "
            "watching rhetoric shrivel down toward bare thirst."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Count aloud every milliliter of moisture her speech just threw to the dry wind until silence claims her.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clinical tally dries the manifesto right inside her throat; Siona snaps her jaw shut, swallows painfully on a thick tongue, and locks her eyes on the horizon instead of wasting breath.",
                        "next": "b4_a03_e18",
                    },
                    {
                        "text": "Reduced to hoarse croaking, she forces out one more defiant oath about human freedom, proving her stubborn spirit will burn down to raw cinder before conceding an argument.",
                        "next": "b4_a03_e19",
                    },
                    {
                        "text": "The silence that finally settles feels less like surrender than compression—stripped of noisy pamphlets, Siona's anger condenses into cold, lethal clarity aimed squarely at your throat.",
                        "next": "b4_a03_e20",
                    },
                ],
            },
            {
                "text": "Dismantle her borrowed slogans calmly, asking which forgotten century of feudal bloodshed she actually hopes to restore.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your devastating historical recall tears apart her romantic textbook myths of the Landsraad; Siona falters mid-step, realizing her rebel tract glossed over ten thousand years of noble cruelty.",
                        "next": "b4_a03_e19",
                    },
                    {
                        "text": "She rasps that any chaotic mess chosen by living mortals beats a sterile museum cage presided over by an immortal worm, turning your own historical lecture cleanly back against you.",
                        "next": "b4_a03_e20",
                    },
                    {
                        "text": "Behind her hoarse defiance you recognize the exact philosophical hunger you have cultivated for three millennia: she does not truly want the past—she wants an unmapped future.",
                        "next": "b4_a03_e18",
                    },
                ],
            },
            {
                "text": "Listen without interrupting so Siona hears for herself how hollow tavern oratory sounds beneath empty desert sky.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Deprived of a tyrant arguing back, her voice thins into a papery rasp and dies between two dunes; embarrassment and honest exhaustion finally strip away the street-corner orator.",
                        "next": "b4_a03_e20",
                    },
                    {
                        "text": "Your quiet attention provokes her into harder, uglier accusations—naming every Fish Speaker purge and silenced scholar until even the dry heat seems to vibrate with three millennia of debt.",
                        "next": "b4_a03_e18",
                    },
                    {
                        "text": "Moneo once warned you that Siona's noise hid a terrifying quiet underneath; as her voice finally gives out, you glimpse the cool, calculating assassin emerging behind the shouting student.",
                        "next": "b4_a03_e19",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Speak back the unspoken doubt beneath her manifesto—that her own rebels would turn tyrants within three generations.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your pinpoint insight freezes Siona mid-stride; she remembers petty factional knives already drawn in Onn's cellars, and realizes with bitter clarity that toppling a throne never cures the hunger for one.",
                        "next": "b4_a03_e18",
                    },
                    {
                        "text": "Siona glares through bloodshot lashes and croaks that using future visions to excuse present murder is the oldest coward's trick in human history, refusing to yield an inch of moral ground.",
                        "next": "b4_a03_e19",
                    },
                    {
                        "text": "Even as you name the cycle of empires, your oracle sight recoils from a strange blank patch around her tomorrow—perhaps this girl will break the pattern neither you nor she can imagine.",
                        "next": "b4_a03_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e11",
        "title": "The Broken Stillsuit Seal",
        "prose": (
            "Halfway up an iron-red sandstone scree, a faint hiss betrays Siona's poorly tightened thigh-seal, "
            "venting warm recycled vapor straight into the blistering Sareer air. Within an hour that leak will "
            "drain her dry. When you gesture with a small pale hand toward the faulty buckle, Siona slaps the air "
            "away in furious humiliation, preferring heat-stroke to accepting desert instruction from the God Emperor."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_siona",
        "ally": "char_chani",
        "options": [
            {
                "text": "Pin her wrist gently without bruising and force her own fingers onto the hissing valve so she feels the loss.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Warm vapor ghosts against her dry palm; shock overrides stubborn pride as Siona yanks her hand free and snaps the stubborn flange shut properly before another drop escapes.",
                        "next": "b4_a03_e19",
                    },
                    {
                        "text": "The touch of your pale, cool fingers triggers blind revulsion; Siona wrenches back across loose stone, scraping her elbow raw while screaming that she would rather desiccate than be handled.",
                        "next": "b4_a03_e20",
                    },
                    {
                        "text": "In that brief contact your nerves read her racing pulse and fierce muscular density—Chani's ancestral memory whispers that this proud, spitting girl carries genuine sietch fire in her veins.",
                        "next": "b4_a03_e21",
                    },
                ],
            },
            {
                "text": "Withdraw without touching her and tell her evenly that her catchpocket will be empty before the sun dips.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Left solely to her own judgment, Siona glares at you for five defiant heartbeats, then squats behind a boulder out of your sightline and furiously re-seals the leaking thigh-latch herself.",
                        "next": "b4_a03_e20",
                    },
                    {
                        "text": "She marches another quarter-hour with the seal whistling softly out of pure spite, until dizziness forces her to one knee in the grit before fumbling the clasp shut with shaking fingers.",
                        "next": "b4_a03_e21",
                    },
                    {
                        "text": "Respecting her bodily autonomy shifts the unspoken rules of the march: Siona realizes you do not seek an obedient puppet, but a survivor capable of correcting her own fatal errors.",
                        "next": "b4_a03_e19",
                    },
                ],
            },
            {
                "text": "Shame her with the old Fremen law that a person who wastes water in the erg steals breath from the whole troop.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The ancient communal ethic pierces her solitary rebel arrogance; flushing dark beneath her sunburn, Siona drops to one knee and checks every buckle from ankle-pump to collar.",
                        "next": "b4_a03_e21",
                    },
                    {
                        "text": "Siona spits back that she belongs to no troop of yours, accusing you of hiding behind dead Fremen ghosts whenever your own naked tyranny runs out of justifications.",
                        "next": "b4_a03_e19",
                    },
                    {
                        "text": "Even while rejecting your sermon, her eyes flicker back to the catchtube at her collar—she now understands viscerally why old Arrakis forged people too hard for imperial chains.",
                        "next": "b4_a03_e20",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Flick the jammed micro-flange shut in a blur too fast for her eye, demonstrating the discipline her blood ignores.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your small hand moves like a striking viper and returns to your cowl before Siona's defensive swing even starts; the sudden silence of the sealed valve leaves her staring in chilled awe.",
                        "next": "b4_a03_e19",
                    },
                    {
                        "text": "Humiliated by your blinding speed, Siona stumbles back with clenched fists, realizing every street-fighting trick she practiced with rebel comrades would fail in half a heartbeat against real Weirding control.",
                        "next": "b4_a03_e20",
                    },
                    {
                        "text": "Yet her eyes narrow rather than despair: instead of surrendering to your speed, Siona immediately begins measuring your turning radius on scree—learning how to fight what she cannot outrun.",
                        "next": "b4_a03_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e12",
        "title": "Ghosts of the Stolen Journals",
        "prose": (
            "Bent over her knees in the meager shade of a wind-carved sandstone tooth, Siona gasps fragments "
            "she decoded from the Stolen Journals raided from your Citadel crypts. She hurls your own private "
            "confessions back in your face—mocking you as a sentimental monster weeping in dead languages about "
            "love, memory, and humanity while starving ten thousand worlds of motion. The hot wind rattles dry "
            "grit across your scales as she waits for rage."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Ask Siona quietly why she stayed up three nights translating a monster's diaries instead of burning them.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Color surges across her sun-baked cheekbones; she cannot deny that the aching human voice inside those ridulian crystals haunted her far more deeply than any Fish Speaker bayonet.",
                        "next": "b4_a03_e20",
                    },
                    {
                        "text": "Siona snarls that you study a plague's diary to locate its weakest vein, refusing to admit that a single paragraph of your lonely grief ever penetrated her hatred.",
                        "next": "b4_a03_e21",
                    },
                    {
                        "text": "Wait—her quotation came from a private entry Moneo never knew existed, revealing that her raid penetrated deeper into your Dar-es-Balat cipher layers than your own security reports claimed.",
                        "next": "b4_a03_e22",
                    },
                ],
            },
            {
                "text": "Admit openly that you still remember being a nine-year-old boy who loved sand and feared losing his skin.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unguarded confession strips away the stony mask between you; Siona stares at your small human face framed inside monstrous gray hooding, unsettled by sudden, unwelcome pity.",
                        "next": "b4_a03_e21",
                    },
                    {
                        "text": "She rejects the vulnerability fiercely, snapping that self-pity after thirty-five centuries of dictatorship is obscener than open cruelty, and pushes herself upright to resume the march.",
                        "next": "b4_a03_e22",
                    },
                    {
                        "text": "Speaking of the boy you were stirs dangerous nostalgia inside your ancestral chorus, reminding you why Hwi Noree's gentle eyes wait back at the Citadel like a blade wrapped in silk.",
                        "next": "b4_a03_e20",
                    },
                ],
            },
            {
                "text": "Tell her coldly that those journals were written for people not yet born—people who will finally understand necessity.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The icy scale of your horizon dwarfs her immediate anger; Siona swallows dryly, grasping dimly that you measure justice across millennia rather than single rebel lifetimes.",
                        "next": "b4_a03_e22",
                    },
                    {
                        "text": "Siona laughs hoarsely against the sandstone wall, declaring that every butcher in history appeals to unborn judges because the living know too much to acquit him.",
                        "next": "b4_a03_e20",
                    },
                    {
                        "text": "Beneath her dry laughter, a fierce ambition ignites in Siona's stare: if you intend to lecture the future through buried crystals, she intends to outlive you and write the rebuttal.",
                        "next": "b4_a03_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e13",
        "title": "The Seduction of Soft Green Worlds",
        "prose": (
            '"Humanity begs for a green garden until the garden fence locks around its throat." '
            '—From "Leto\'s Sareer Dictations," Ixian Crystal IX. '
            "From a wind-honed gypsum hogback, a thin emerald smudge still trembles on the far northern "
            "horizon—the irrigated orchards and broad wheat fields of Rakis. Siona stares toward those "
            "distant canals with cracked, salt-rimmed lips while you coil beside the ridge and ask whether "
            "her rebels ever truly missed the old Dune or simply coveted softer velvet cushions."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Promise her that when your body finally returns to sand, those green rivers will die and worms will rise.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona turns sharply from the green smear, stunned by the terrifying beauty of your promise—discovering that even your death is designed as an ecological hammer rather than an ending.",
                        "next": "b4_a03_e21",
                    },
                    {
                        "text": "She rasps in horrified disgust that you would burn down a whole green world out of nostalgic vanity, vowing to fight your desert madness alongside every water-rich city on Rakis.",
                        "next": "b4_a03_e22",
                    },
                    {
                        "text": "Even as you speak of returning Rakis to drought, the gentle memory of Hwi Noree's garden smile cuts through your ribs—reminding you how dearly mortal tenderness resists the dry necessity.",
                        "next": "b4_a03_e23",
                    },
                ],
            },
            {
                "text": "Point at the fertile plains and ask why none of her comrades ever risked sailing beyond imperial borders.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your indictment strikes home; Siona recalls how fiercely her rebel council clung to Arrakeen politics instead of dreaming outward toward uncharted stars, and her shoulders slump under sudden clarity.",
                        "next": "b4_a03_e22",
                    },
                    {
                        "text": "She snaps back that Guild spice monopolies and your Fish Speaker blockades chained every hull in drydock, accusing you of mocking prisoners for forgetting how open space smells.",
                        "next": "b4_a03_e23",
                    },
                    {
                        "text": "The fury in her answer delights your deepest calculation: when the dam finally bursts after your death, this banked claustrophobia will hurl humanity outward faster than any crusade.",
                        "next": "b4_a03_e21",
                    },
                ],
            },
            {
                "text": "Force her to turn her back on the emerald horizon and step straight into the glare where no tree lives.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona pivots southward with grinding teeth, shutting the illusion of cool water out of her mind until only the honest grit under her heels remains real.",
                        "next": "b4_a03_e23",
                    },
                    {
                        "text": "She lingers five stubborn heartbeats staring northward toward the green canals, testing whether you will physically shove her—forcing you to match her silent willpower breath for breath.",
                        "next": "b4_a03_e21",
                    },
                    {
                        "text": "As the last green stripe drops behind the ridge, Siona's breathing steadies; she realizes dimly that yearning for distant water kills faster in the Sareer than actual drought.",
                        "next": "b4_a03_e22",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Show her the buried calcite crust beneath this ridge where ancient sandtrout once sealed living moisture.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your great gray keel shears away loose gypsum to uncover fossilized pale leathery rings; Siona kneels involuntarily, touching a desert history far older and fiercer than every courtly rebellion.",
                        "next": "b4_a03_e21",
                    },
                    {
                        "text": "She pulls her fingers back from the dry crust as if burned, refusing to admire the biology that swallowed humanity's ancient desert hero and left a monster squatting on the throne.",
                        "next": "b4_a03_e22",
                    },
                    {
                        "text": "Looking from the ancient crust to your living plated segments, Siona grasps an unsettling truth: your sandtrout hide is not armor worn over a man, but a dormant planet waiting to hatch.",
                        "next": "b4_a03_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e14",
        "title": "Blisters Beneath the Rebel Boots",
        "prose": (
            "Siona skids down a loose shale chute, cries out softly, and wrenches off her stiff desert boot to "
            "expose raw, sand-packed blisters oozing dark crimson across hot stone. Her theatrical defiance "
            "finally breaks into shaking, dry-eyed rage as she confronts the brutal truth that her pampered "
            "feet cannot carry the heroic legend she rehearsed in Onn's wine cellars. Heat shimmers off the "
            "boulders while she tries vainly to knock grit from torn skin."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Order her sternly to pull the boot back on over the torn skin before swelling traps her barefoot in the erg.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Practical terror overrides self-pity; Siona bites her knuckle until it whitens, forces her swollen heel back inside the stillsuit boot-pump, and stands trembling on her own two feet.",
                        "next": "b4_a03_e22",
                    },
                    {
                        "text": "She hurls the heavy desert boot straight at your hooded brow in a flash of blind agony, shouting that she will crawl over glass before obeying another syllable of your cruelty.",
                        "next": "b4_a03_e23",
                    },
                    {
                        "text": "That fierce refusal to beg for rescue reminds you sharply of Duncan Idaho's bloodied pride—a stubbornness that frustrates rulers precisely because it survives everything they break.",
                        "next": "b4_a03_e24",
                    },
                ],
            },
            {
                "text": "Halt beside the shale scree for ten silent minutes so she can bind the torn heel with a strip from her liner.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Unwatched and unhurried, Siona strips a clean fiber band from her under-cuff, wraps the raw arch tightly, and discovers a quieter, harder endurance once the theatrical hysteria ebbs.",
                        "next": "b4_a03_e23",
                    },
                    {
                        "text": "She eyes your sudden stillness with bitter suspicion, convinced that ten minutes of mercy is merely a calculated experiment to see whether small kindnesses soften her resolve to kill you.",
                        "next": "b4_a03_e24",
                    },
                    {
                        "text": "While her fingers knot the cloth, she steals a swift sidelong glance at your motionless eyes—realizing for the first time that your patience has no bottom and cannot be waited out.",
                        "next": "b4_a03_e22",
                    },
                ],
            },
            {
                "text": "Ask quietly whether the pain in her heel finally feels more honest than the slogans she shouted before breakfast.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A sharp, ragged laugh escapes Siona's cracked throat; staring at the bright blood drying on gray shale, she admits silently that every tavern speech she ever gave feels like children's paper now.",
                        "next": "b4_a03_e24",
                    },
                    {
                        "text": "She glares upward with tearless venom and whispers that pain does not erase injustice—it merely burns her hatred clean of excuses so nothing soft survives inside her.",
                        "next": "b4_a03_e22",
                    },
                    {
                        "text": "You hear the steel clicking into lock inside her answer: the screaming student who spat on your cart this morning is gone, replaced by a lean desert predator.",
                        "next": "b4_a03_e23",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Teach her the Bene Gesserit nerve-dampening breath so she walls off foot-pain without dulling her reflexes.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Following your clipped cadence despite herself, Siona slows her diaphragm into four-count prana control; the blinding spike in her heel shrinks to a manageable ember as she rises sharply.",
                        "next": "b4_a03_e22",
                    },
                    {
                        "text": "She cuts off the breath-exercise halfway through, terrified by how easily Sisterhood discipline clicks into her blood—fearing you are activating hidden conditioning wired into her genes.",
                        "next": "b4_a03_e23",
                    },
                    {
                        "text": "Her instant grasp of neural gating confirms what Wallach IX would kill to learn: three millennia of your quiet breeding surpassed the Sisterhood's own carefully guarded prana-bindu stock.",
                        "next": "b4_a03_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e15",
        "title": "Measuring the Worm's Blind Edge",
        "prose": (
            "Through the liquid heat-mirage of late afternoon, Siona suddenly feints sideways behind a splintered "
            "basalt spire, testing whether four tons of segmented bulk can pivot quickly enough to cut off her "
            "flight. For one dizzying heartbeat her darting shadow crosses a faint, milky wrinkle at the outer "
            "margin of your prescient field. Your human heart hammers inside its armored ribcage—not in anger, "
            "but in fierce, trembling wonder at a tiny crack in eternity."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Hold utterly still without pursuing her so she learns how swiftly the desert itself turns escape into suicide.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona sprints fifty paces past the spire before confronting twenty kilometers of featureless dunes with no water, halting chest-heaving as she realizes the Sareer is a wider cage than iron.",
                        "next": "b4_a03_e23",
                    },
                    {
                        "text": "Refusing to crawl back meekly, she climbs the jagged basalt tooth to look down upon your motionless rings, savoring the tiny victory of choosing her own ground.",
                        "next": "b4_a03_e24",
                    },
                    {
                        "text": "During those ten seconds behind the stone, your oracle sight lost her completely—a miraculous velvet void proving Lady Jessica's ancient breeding gambit has finally inverted itself.",
                        "next": "b4_a03_e17",
                    },
                ],
            },
            {
                "text": "Whip your long tail across the sand chute in a thunderous plume to block the southern basin instantly.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A wall of stinging grit drops Siona onto one knee beneath the spire; staring at your coiled strength, she absorbs the sobering lesson that raw speed alone will never beat the Worm.",
                        "next": "b4_a03_e24",
                    },
                    {
                        "text": "The violent reflex costs you the subtle shimmer of her hidden trail, snapping your oracle back into rigid predictive habits while Siona spits dust and curses your brute power.",
                        "next": "b4_a03_e17",
                    },
                    {
                        "text": "Even knocked flat in the scree, Siona's dark eyes gleam with fierce tactical focus—she just measured the exact two-second lag before your heavier rear segments follow a sharp turn.",
                        "next": "b4_a03_e23",
                    },
                ],
            },
            {
                "text": "Call out calmly behind the basalt rock and ask why her heartbeat suddenly sounded free of your gaze.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona edges back into view with wide, startled suspicion, clutching her ribcage as if your strange delight exposed a hidden weapon inside her own blood she had never known existed.",
                        "next": "b4_a03_e17",
                    },
                    {
                        "text": "She accuses you immediately of playing oracle riddles to unbalance her mind, stepping warily along the rock wall while refusing to trust a single syllable of your sudden praise.",
                        "next": "b4_a03_e23",
                    },
                    {
                        "text": "Your unguarded joy lingers in the dry air—planting the first dangerous seed of realization that the invincible God Emperor actually longs for someone capable of surprising him.",
                        "next": "b4_a03_e24",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Probe the smoky blur where Siona vanished and verify whether her blood already bends oracle light.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Every surrounding dune stays razor-sharp in your time-vision, yet Siona's silhouette dissolves into pure unmappable dusk—the exact genetic shield humanity requires to escape prescient hunters forever.",
                        "next": "b4_a03_e23",
                    },
                    {
                        "text": "Pushing too hard against the dark blind spot triggers a blinding migraine behind your eyes, proving your ancient oracle senses will fracture rather than pierce what her chromosomes are becoming.",
                        "next": "b4_a03_e24",
                    },
                    {
                        "text": "Inside Other Memory, Lady Jessica's astonished whisper trembles beside Paul's weary sigh: after ten thousand years of Sisterhood schemes, the true Kwisatz Haderach's heir is an unseeable woman.",
                        "next": "b4_a03_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e16",
        "title": "The Weight of Three Thousand Dry Years",
        "prose": (
            "As the sun sinks toward copper-red dust banks, Siona drops onto her heels against a warm boulder "
            "and asks in a papery croak why you bother dragging her alive through endless sand when one whip "
            "of your tail could end her rebellion in silence. The dying daylight turns your sandtrout scales "
            "bronze-gray. Stripped of court ritual, Fish Speakers, and rebel flags, only two exhausted Atreides "
            "remain breathing in the cooling waste."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Answer plainly that you need her alive because only someone who truly hates you can survive your work.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The stark honesty hits Siona harder than cruelty; her parched shoulders sag slightly as she contemplates a Tyrant who deliberately cultivates his own fiercest enemies instead of obedient priests.",
                        "next": "b4_a03_e24",
                    },
                    {
                        "text": "She shakes her dust-caked head and whispers fiercely that you are merely mad from three millennia alone, refusing to become an instrument in your labyrinthine self-justification.",
                        "next": "b4_a03_e17",
                    },
                    {
                        "text": "Yet even as she rejects your logic, Siona notices how quietly you spoke of Moneo's devotion—understanding why obedient love could never break the cage you built around humanity.",
                        "next": "b4_a03_e18",
                    },
                ],
            },
            {
                "text": "Tell her softly how lonely it is to carry ten million dead voices while unable to feel rain or human skin.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For an unguarded instant the three-millennia gulf closes between you; Siona's dry fingers stop clenching on the grit as she sees the imprisoned mortal boy still looking through blue-within-blue eyes.",
                        "next": "b4_a03_e17",
                    },
                    {
                        "text": "She recoils from the intimacy as from a viper's hood, rasping that your self-inflicted metamorphosis never gave you permission to hold the entire human species hostage for your grief.",
                        "next": "b4_a03_e18",
                    },
                    {
                        "text": "Letting that ancient sorrow breathe aloud warns your inner council: if you lean too close to mortal sympathy tonight, you may hesitate when Siona must endure the raw spice dark.",
                        "next": "b4_a03_e24",
                    },
                ],
            },
            {
                "text": "Remind her coolly that both of you share the same unforgiving Atreides spine, forged to choose survival over comfort.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona flinches at the claimed kinship, yet cannot deny the uncanny mirror between her own iron stubbornness and the relentless patience gleaming beneath your hooded brow.",
                        "next": "b4_a03_e18",
                    },
                    {
                        "text": "She spits dry dust toward your scales and vows that when she finishes the old House Atreides, not one drop of its tyrannical myth will survive to poison another child.",
                        "next": "b4_a03_e24",
                    },
                    {
                        "text": "Her ferocious disavowal warms your ancestral heart—only an Atreides fierce enough to burn her own dynasty's altar can carry the Golden Path beyond your bones.",
                        "next": "b4_a03_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e17",
        "title": "Plummeting Frost on the Sareer",
        "prose": (
            '"The desert strips vanity by noon and strips speech by midnight; only bone and truth survive the frost." '
            '—From "The Coda of Dar-es-Balat," Final Inscription. '
            "Night slams down over the Sareer like a basalt lid. Within minutes heat bleeds out of the sand "
            "while razor-sharp stars pierce the black vault. Siona curls violently shivering inside her sweat-salted "
            "stillsuit, too parched to curse, watching faint pale mineral vapors curl from your breathing vents "
            "into the freezing wind."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Coil your immense warm rings around her windward side so your spice-furnace body shields her from lethal frost.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dry cinnamon warmth radiates off your living hide against the biting wind; too exhausted for pride, Siona stops shuddering violently and rests her bruised spine inches from your steady breathing.",
                        "next": "b4_a04_e01",
                    },
                    {
                        "text": "Even through chattering teeth, Siona scrabbles two palms back across the freezing gravel, terrified that accepting bodily warmth from the Worm will leave an indelible mark upon her soul.",
                        "next": "b4_a04_e02",
                    },
                    {
                        "text": "Shielding Moneo's daughter against desert frost stirs a bittersweet quiet in your mind—far north at the Citadel, her father is already rehearsing his own final walk down the Royal Road.",
                        "next": "b4_a08_e01",
                    },
                ],
            },
            {
                "text": "Direct her curtly to scoop a shallow sand-trench and pull her stillsuit hood tight using old sietch bivouac craft.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moving her stiff arms forces blood back into numb fingers; Siona digs into the residual daytime warmth six inches down and discovers how desert craft defeats panic without begging favors.",
                        "next": "b4_a04_e02",
                    },
                    {
                        "text": "Her raw knuckles bleed against sharp frozen pebbles as she digs clumsily, muttering bitter curses at the cruel cold until exhaustion nearly tumbles her sideways into the pit.",
                        "next": "b4_a08_e01",
                    },
                    {
                        "text": "Curled inside the sand-hollow she carved herself, Siona looks upward at the blazing constellations and hears the desert night finally speak louder than her own fevered thoughts.",
                        "next": "b4_a04_e01",
                    },
                ],
            },
            {
                "text": "Tell her quietly in the dark that midnight is the hour when thirst becomes the doorway to what waits ahead.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your low midnight voice vibrates across the dry basin; Siona stops trembling long enough to meet your faint glowing gaze, realizing the march was only preparation for tonight's true crucible.",
                        "next": "b4_a08_e01",
                    },
                    {
                        "text": "Dread tightens her parched throat as she presses backward against the dune face, suspecting you brought her out beyond every witness to break her mind with ancient Bene Gesserit drugs.",
                        "next": "b4_a04_e01",
                    },
                    {
                        "text": "She swallows hard on dry saliva and lifts her chin anyway—stripped of every illusion since sunrise, all that remains in Siona is fierce, clean defiance ready for the dark.",
                        "next": "b4_a04_e02",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Vent dry metabolic warmth evenly along your ventral pleats to keep Siona's core steady for the spice ordeal.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Drawing upon your sandtrout furnace, you turn the wind-scoured hollow into a pocket of dry, cinnamon-scented stillness; Siona's violent shivers ease into deep, steady heartbeats ready for melange.",
                        "next": "b4_a04_e01",
                    },
                    {
                        "text": "The sudden wave of spicy furnace heat overwhelms her starved senses, leaving Siona dizzy and clinging to the rim of her sand-hollow while fighting waves of nauseated terror.",
                        "next": "b4_a04_e02",
                    },
                    {
                        "text": "As her shivering subsides beside your ancient heat, you feel the weight of centuries tilting forward—Moneo's era at Dar-es-Balat is ending, and Siona's star-lit desert night has begun.",
                        "next": "b4_a08_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e18",
        "title": "Tears of Melange from the Living Fold",
        "prose": (
            "Beneath the frigid starlight, a seam along the armored folds below your collarbone beads with "
            "pure, unrefined spice essence—thick, indigo-dark, smelling of fierce raw cinnamon and lightning. "
            "Three drops would strike an unconditioned off-worlder dead before his knees touched sand. Siona "
            "scrambles backward across the freezing dune as the intoxicating sharpness hits her starved nostrils "
            "and she realizes what you are offering in the dark."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_chani",
        "options": [
            {
                "text": "Hold the gleaming dark drop steady on your fingertip and tell her plainly that this is the only water tonight.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Starlight flashes on the dark melange bead while Siona weighs death by drought against the terrible unknown; slowly, fiercely, she edges forward on her knees toward your open palm.",
                        "next": "b4_a04_e02",
                    },
                    {
                        "text": "Revulsion wrenches a dry sob from her chest as she slaps the sand away from your hand, swearing she will not drink venom wept straight from a four-ton worm's hide.",
                        "next": "b4_a04_e03",
                    },
                    {
                        "text": "Chani's old desert voice murmurs gently within you: this is the same terrifying brink every Reverend Mother and sandrider faced—yet once Siona crosses it, Moneo's watch over your journals ends.",
                        "next": "b4_a08_e02",
                    },
                ],
            },
            {
                "text": "Explain calmly that raw spice essence does not enslave the mind—it burns away everything too weak to face tomorrow.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet refusal to promise comfort rings painfully true; Siona stops retreating, studying the glowing dark droplet as if recognizing the fire that will finally prove her mettle.",
                        "next": "b4_a04_e03",
                    },
                    {
                        "text": "She calls your explanation a priest's snare, insisting that every empire feeds poison to its enemies and calls the delirium enlightenment when their wills finally collapse.",
                        "next": "b4_a08_e02",
                    },
                    {
                        "text": "Even through her fierce skepticism, the sharp cinnamon scent wakes a primal Atreides hunger inside her blood—her nostrils flare involuntarily as ancient genetic memory answers the call.",
                        "next": "b4_a04_e02",
                    },
                ],
            },
            {
                "text": "Draw your hand back slightly and invite her to refuse, warning that walking out untested means dying ignorant.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The offer of safe, ignorant retreat wounds Siona's pride deeper than any threat; she catches your wrist with dry, trembling fingers so you cannot withdraw the bitter essence.",
                        "next": "b4_a08_e02",
                    },
                    {
                        "text": "Siona pauses motionless between two freezing dunes, torn between hatred of your manipulation and burning curiosity over the secret hidden inside the Stolen Journals.",
                        "next": "b4_a04_e02",
                    },
                    {
                        "text": "Her deliberate reach toward the essence proves the decisive truth—nobody forced the spice down Siona's throat; she chose the abyss with open eyes.",
                        "next": "b4_a04_e03",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Calibrate the exact micro-dose of raw essence that triggers genetic awakening without drowning her ego.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your metabolic awareness measures the indigo concentrate down to the fraction of a milligram—pure enough to open Kralizec's storm before her eyes without shattering her young mind into Abomination.",
                        "next": "b4_a04_e02",
                    },
                    {
                        "text": "Even as you measure the dose, your prescient scales shudder around her fingers—forcing you to trust mortal biology rather than flawless oracle certainty for the first time in millennia.",
                        "next": "b4_a04_e03",
                    },
                    {
                        "text": "That tiny gleaming drop feels heavier than every ridulian crystal sealed beneath Dar-es-Balat: if she transmutes it, the Golden Path finally outgrows its lonely keeper.",
                        "next": "b4_a08_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e19",
        "title": "The Pact of Thirst and Poison",
        "prose": (
            "Siona's cracked throat can scarcely swallow dust, yet she stares at the small indigo vial of "
            "unrefined spice concentrate cupped in your pale fingers with ferocious distrust. In a hoarse "
            "whisper she demands to know whether this exact dark liquor broke her father Moneo thirty years "
            "ago—turning a proud young Atreides rebel into the trembling Majordomo who bows beside your "
            "armored cart every morning."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Tell her honestly that Moneo saw the horror of human extinction and chose to serve so others might live.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For the first time in her life Siona hears her father's obedience framed as terrible courage rather than cowardice; her clenched jaw trembles before she reaches steadily for the vial.",
                        "next": "b4_a04_e03",
                    },
                    {
                        "text": "She shakes her head violently in the dark, insisting that terror dressed up as noble sacrifice is still terror, and vows she will survive whatever vision broke her father without kneeling.",
                        "next": "b4_a04_e04",
                    },
                    {
                        "text": "That quiet vindication of Moneo lingers across the dark erg—echoing forward to the day he will seal your final records at Dar-es-Balat knowing his daughter finally understood his heart.",
                        "next": "b4_a08_e03",
                    },
                ],
            },
            {
                "text": "Challenge her starkly: if she thinks herself stronger than Moneo, let her drink and prove she can stay free.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your barbed dare cuts straight to her fierce pride; Siona snatches the cold vial out of your palm with both gritty hands and uncorks the fierce cinnamon fire without blinking.",
                        "next": "b4_a04_e04",
                    },
                    {
                        "text": "Siona glares at the dark concentrate with boiling resentment, furious at how neatly your challenge turns her own hatred of subservience into the lever that opens her mouth.",
                        "next": "b4_a08_e03",
                    },
                    {
                        "text": "As her knuckles whiten around the stopper, you sense the decisive difference between father and daughter: Moneo wept under the vision, whereas Siona intends to strike back against it.",
                        "next": "b4_a04_e03",
                    },
                ],
            },
            {
                "text": "Swear on your ancient human name that if she endures tonight's spice dark, you will never demand her obedience.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The startling vow silences the night wind between you; Siona searches your shadowed eyes for trickery, finds only heavy solemnity, and slowly raises the essence toward her cracked lips.",
                        "next": "b4_a08_e03",
                    },
                    {
                        "text": "She laughs dryly into the starlight, saying a god's promises rot faster than dead weeds, yet lifts the bitter dose anyway because thirst leaves no road back to Onn.",
                        "next": "b4_a04_e03",
                    },
                    {
                        "text": "Binding yourself to leave her unbound completes the paradox of the Golden Path—to save humanity from eternal obedience, the Tyrant himself must consecrate his own assassin's freedom.",
                        "next": "b4_a04_e04",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Let a brief ancestral echo of young Moneo's desert terror sound through your throat without vanity.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Hearing the haunting ghost of her father's youthful voice break cleanly inside your chest strips away Siona's cynical armor; tears cut bright lines through desert dust as she lifts the vial.",
                        "next": "b4_a04_e03",
                    },
                    {
                        "text": "The eerie vocal mimicry horrifies her; Siona recoils from the ancestral chorus crowded inside your skull, drinking the raw essence in furious haste just to drown your ghosts with her own truth.",
                        "next": "b4_a04_e04",
                    },
                    {
                        "text": "Even the old voices inside you fall respectfully quiet—recognizing that Moneo's lonely service at the Citadel and Siona's fiery ordeal tonight are two halves of one unbroken Atreides oath.",
                        "next": "b4_a08_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e20",
        "title": "Drinking Fire in the Black Dunes",
        "prose": (
            "Siona tilts her chin back beneath the razor-bright zenith stars and lets the raw, unrefined spice "
            "essence slide over her blistered tongue. Instantly her jaw locks tight, liquid cinnamon fire detonates "
            "behind her ribs, and she drops onto both knees clawing the frigid grit as her pulse doubles into a "
            "frantic desert drum. The air around her shimmers with ozone while ancient Bene Gesserit chemistry "
            "collides with untrained Atreides blood."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_Weirding",
        "npc": "char_siona",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Anchor her thrashing shoulders lightly and guide her breath through the first choking surge of spice-heat.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your steady touch keeps her from swallowing her own tongue during the violent spasm; her lungs catch air in a ragged gasp as the raw toxin yields to scorching indigo vision.",
                        "next": "b4_a04_e04",
                    },
                    {
                        "text": "Even half-blind with agony, Siona thrashes violently against your pale hands, her fingernails scoring dry furrows across your armored cowl as she refuses to let you steer her mind.",
                        "next": "b4_a04_e05",
                    },
                    {
                        "text": "Lady Jessica's memory steadies your own nerves across three thousand years—remembering Sietch Tabr's Water of Life chamber, while ahead the Royal Road already darkens toward its final bridge.",
                        "next": "b4_a08_e04",
                    },
                ],
            },
            {
                "text": "Stay strictly out of reach so her body transmutes the lethal essence solely by its own fierce will.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Left completely alone inside the blaze, Siona digs her elbows into freezing sand and forces her trembling diaphragm flat—converting sheer animal refusal to die into startling metabolic mastery.",
                        "next": "b4_a04_e05",
                    },
                    {
                        "text": "Her breathing stops for nine agonizing heartbeats that turn your ancient guts to ice before a violent coughing heave clears her throat and blue-black sparks ignite across her irises.",
                        "next": "b4_a08_e04",
                    },
                    {
                        "text": "Because no Reverend Mother whispered beside her ear, the transformation belongs wholly to Siona—unclaimed by Wallach IX, unbent by priests, and terrifyingly sovereign.",
                        "next": "b4_a04_e04",
                    },
                ],
            },
            {
                "text": "Speak a single low command into the roaring static of her trance: look straight into the fire without blinking.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sparse words cut like bronze bells through her nausea; Siona forces her streaming eyes wide open toward the freezing constellations as the terrifying geometry of human futures tears open.",
                        "next": "b4_a08_e04",
                    },
                    {
                        "text": "Siona screams a hoarse, wordless defiance into the black sky, rejecting your voice even while the spice flood hurls her consciousness headlong into blinding visions of metallic slaughter.",
                        "next": "b4_a04_e04",
                    },
                    {
                        "text": "Her refusal to blink under the furnace blast tells you everything: where lesser heirs curl inward to hide, Siona stares straight down the throat of Kralizec.",
                        "next": "b4_a04_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e21",
        "title": "The Convulsion Beneath the Stars",
        "prose": (
            '"I saw silver locusts hunting every human heartbeat across dead galaxies, and the Worm holding the door shut." '
            '—From "Siona\'s Fragmented Testimony," whispered after the Sareer. '
            "Raw melange tears open Siona's nervous system in the pitch-black basin. Her spine arches off the "
            "frozen sand while indigo sparks swim across her dilated pupils. You coil your colossal mass into "
            "a silent windbreak around her thrashing frame, feeling the ancient erg hold its breath against an "
            "unborn threshold."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Keep absolute silence as her spasms peak so her own terrified courage writes the meaning of the vision.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Unmediated by sermons, the nightmare of prescient extinction brands itself straight into Siona's marrow; her sobbing gasps harden into grim, lucid resolve beneath the desert stars.",
                        "next": "b4_a04_e05",
                    },
                    {
                        "text": "Alone inside the blinding storm, she flails blindly across the basin until a sharp outcrop cuts her cheekbone, weeping furious tears against the sheer scale of the coming abyss.",
                        "next": "b4_a04_e06",
                    },
                    {
                        "text": "Far away on the Citadel wall, Duncan Idaho gazes south toward the dark dunes—sensing by soldier's instinct that something born in tonight's silence will soon unite them in blood.",
                        "next": "b4_a08_e05",
                    },
                ],
            },
            {
                "text": "Murmur softly into the dark that the hunter-machines she sees are the price humanity pays if it stays caged.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet framing snaps the chaotic nightmare into agonizing focus; Siona understands at last why your three-millennia stillness was a bowstring pulled back against universal slaughter.",
                        "next": "b4_a04_e06",
                    },
                    {
                        "text": "Even writhing in spice-fire, she spits blood-flecked foam and groans that understanding your terror does not make her forgive a single murdered rebel or broken life.",
                        "next": "b4_a08_e05",
                    },
                    {
                        "text": "Both hatred and comprehension fuse inside her chest into a single cold blade: she now knows the Golden Path is real, and knows equally well that you must eventually fall.",
                        "next": "b4_a04_e05",
                    },
                ],
            },
            {
                "text": "Place your small palm briefly over her racing sternum to check whether her mortal heart can carry the shock.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Beneath the coarse gray fabric her heart slams like a trapped desert hawk before steadying into a deep, powerful rhythm—surviving the critical peak where weaker Atreides lineages perished.",
                        "next": "b4_a08_e05",
                    },
                    {
                        "text": "Your touch sends a violent galvanic jolt through her fevered skin; she twists away choking, convinced you are reaching inside her ribs to steal the secret burning behind her eyes.",
                        "next": "b4_a04_e05",
                    },
                    {
                        "text": "For three heartbeats your cool human fingers feel a living mortal pulse without courtly glass between you—an agonizing reminder of everything you surrendered to become the bridge.",
                        "next": "b4_a04_e06",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Press the vagal pressure point beneath her collarbone for one precise heartbeat to halt lethal arrhythmia.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your exact prana-bindu touch breaks the runaway cardiac flutter in half a breath; Siona's arched back drops cleanly onto the sand as clear, terrifying lucidity floods her blue-ringed eyes.",
                        "next": "b4_a04_e05",
                    },
                    {
                        "text": "Saving her pulse leaves a faint bruise beneath her collar that she will discover at dawn—fueling her cold fury that even her survival carries the Tyrant's fingerprint.",
                        "next": "b4_a04_e06",
                    },
                    {
                        "text": "As her breath stabilizes into steady starlit fog, you feel the silent calendar of your reign click forward—Dar-es-Balat's final seals and the Royal Road now stand clearly ahead.",
                        "next": "b4_a08_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e22",
        "title": "Distant Lamps on the Citadel Parapet",
        "prose": (
            "Far across twenty kilometers of night-frozen erg, a single amber signal lamp winks atop the high "
            "Citadel parapet—Moneo keeping sleepless solitary watch above the Sareer wall. Beside your coils, "
            "Siona lies spent and glistening with cold sweat as the raw spice essence finishes remaking her "
            "synapses. You know every muscle in her father's hunched shoulders is straining southward, dreading "
            "the silent dawn that returns without his only child."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Leave Moneo's distant lamp unanswered until morning so neither father nor Court interferes before Siona wakes.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Darkness keeps its austere seal across the erg; Moneo endures one more sleepless vigil on the stone balustrade, while beside you Siona's quiet breathing deepens into clear, unbroken strength.",
                        "next": "b4_a04_e06",
                    },
                    {
                        "text": "Your cold silence stretches Moneo's aging heart near its limit—when dawn breaks, his bow will stay flawless, yet a deeper frost will settle behind his gray eyes forever.",
                        "next": "b4_a08_e06",
                    },
                    {
                        "text": "Opening her glazed eyes toward the tiny northern spark, Siona recognizes her father's vigil lamp and whispers his name softly—no longer with contempt, but with aching sorrow.",
                        "next": "b4_a04_e07",
                    },
                ],
            },
            {
                "text": "Reflect a faint dry-heat shimmer off your polished Ixian signet cuff—one brief pulse telling Moneo she lives.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Twenty kilometers north, the amber parapet lamp dips once in trembling acknowledgment before going dark—releasing an old loyal servant from the sharpest torture a father can endure.",
                        "next": "b4_a08_e06",
                    },
                    {
                        "text": "Siona catches the brief metallic flash through half-open lashes and murmurs dryly that even in the desert dark you keep your Majordomo tethered to invisible strings.",
                        "next": "b4_a04_e06",
                    },
                    {
                        "text": "That tiny mercy secures Moneo's peace for the final chapters ahead: knowing Siona survived the Sareer lets him prepare Dar-es-Balat's crypts with quiet, unbroken gratitude.",
                        "next": "b4_a04_e07",
                    },
                ],
            },
            {
                "text": "Speak softly to Siona about the lamp on the wall and let her see the price Moneo paid to guard her.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Still raw from the spice vision, Siona gazes northward at the solitary amber pinpoint; bitterness ebbs from her bruised mouth as she grasps how fiercely her silent father loved her.",
                        "next": "b4_a04_e07",
                    },
                    {
                        "text": "She turns her face sharply away from the Citadel's light, whispering through dry teeth that love trapped inside a tyrant's cage only teaches new generations how to wear chains.",
                        "next": "b4_a04_e06",
                    },
                    {
                        "text": "Yet that northern ember burns into her memory—even when she later plots your ambush above the river gorge, the shadow of Moneo's lamp will weigh heavily upon her trigger finger.",
                        "next": "b4_a08_e06",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Read the faint convergence linking Moneo's sleepless parapet watch to the coming rainclouds over Tuono.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your oracle sight bridges the cold erg cleanly: Moneo's faithfulness will carry your ridulian archives beneath Dar-es-Balat, while Siona's unseeable shadow breaks the future open past Tuono.",
                        "next": "b4_a08_e06",
                    },
                    {
                        "text": "Where Siona's silhouette crosses Moneo's bright timeline near a high suspension span, your vision tears into sparkling white foam—confirming the end you longed for draws close.",
                        "next": "b4_a04_e06",
                    },
                    {
                        "text": "You lower your hood toward the sleeping girl beside your coils, feeling rare, luminous peace: Moneo guarded the past well, and Siona has finally taken the dark torch.",
                        "next": "b4_a04_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e23",
        "title": "Holding the Rebel Through the Spice Abyss",
        "prose": (
            "Siona's delirium pours fractured whispers into the freezing night—screaming cities, metallic "
            "hunter-seekers locking onto human breath, and scorched dead stars. Sweat freezes pale at her "
            "temples while her scraped fingers dig harmlessly into your dry sandtrout hide. Every ancient "
            "voice inside your skull argues at once: Bene Gesserit matrons urge deeper conditioning, while "
            "Hwi Noree's gentle memory begs you simply to let the girl breathe free."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Silence every Bene Gesserit voice inside your skull and guard Siona's trance without planting a single compulsion.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You slam the inner iron bulkhead shut against ancestral manipulators; Siona's delirious gripping loosens into clean exhaustion as her transformed mind settles untouched by any Sisterhood leash.",
                        "next": "b4_a04_e07",
                    },
                    {
                        "text": "Refusing to shape her vision leaves her waking hatred completely intact—when her blue-shadowed eyes clear, she yanks her torn fingers off your hide with shuddering, lucid loathing.",
                        "next": "b4_a04_e08",
                    },
                    {
                        "text": "Leaving Siona completely unconditioned honors Hwi's quiet ethic of mercy, even as you know that very unconditioned will brings the rain-dark Royal Road closer with every sunrise.",
                        "next": "b4_a08_e07",
                    },
                ],
            },
            {
                "text": "Whisper softly of the quiet green garden back at the Citadel so one warm anchor holds her sane through Kralizec.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The gentle cadence pulls Siona back from the brink of psychotic fracture; her jaw unclenches, and her panting steadies into rhythmic desert sleep beneath the cold vault of stars.",
                        "next": "b4_a04_e08",
                    },
                    {
                        "text": "Hearing you speak softly of peace while nightmares of metal beasts shred her mind only sharpens her outrage—she mutters hoarsely that gardens mean nothing while hunters wait in the dark.",
                        "next": "b4_a08_e07",
                    },
                    {
                        "text": "Spoken in the dead Sareer, your tenderness reveals how deeply Hwi Noree's warmth has already softened your own three-millennia armor—a vulnerability no ancient sandworm ever risked.",
                        "next": "b4_a04_e07",
                    },
                ],
            },
            {
                "text": "Let her claws dig into your unfeeling scales while telling her evenly to remember every metallic scream she hears.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona anchors herself against your immovable gray bulk like a swimmer gripping dark basalt; when the spice storm ebbs, the terrible clarity of Kralizec shines unbroken inside her memory.",
                        "next": "b4_a08_e07",
                    },
                    {
                        "text": "The brutal immersion nearly snaps her fragile equilibrium—she curls tightly inward against the cold sand, swearing through chattering teeth that she will destroy every oracle engine ever built.",
                        "next": "b4_a04_e07",
                    },
                    {
                        "text": "That fierce vow is worth thirty-five centuries of solitude: she will carry the terror of prescient hunters into every bloodline that scatters beyond the known stars.",
                        "next": "b4_a04_e08",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Press two dry drops of clean condensed stillsuit dew to her split lips once the spice peak recedes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Measured with ancient sietch restraint, the tiny cool trickle breaks her dry-throat spasm without shocking her system; Siona blinks up at the stars, newly baptized into true desert survival.",
                        "next": "b4_a04_e07",
                    },
                    {
                        "text": "Even half-conscious, her proud mouth tries to spit out the life-saving drops before raw thirst forces her throat to swallow, leaving fierce humiliation mixed with newfound clarity.",
                        "next": "b4_a04_e08",
                    },
                    {
                        "text": "That austere water-gift seals an unspoken desert bond older than politics—marking the exact night the Tyrant handed the future of Rakis over to his sternest heir.",
                        "next": "b4_a08_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a03_e24",
        "title": "The First Fracture in the Oracle's Mirror",
        "prose": (
            "In the deepest watch before false dawn, Siona's ragged panting flattens into crystalline calm. "
            "Her dark eyes open wide and unblinking toward the fading zenith stars, ringed with deep spice-indigo. "
            "When your inner sight reaches instinctively to map her next breath, it strikes an exquisite, "
            "terrifying wall of cool black velvet. For the first time in three thousand five hundred years, "
            "you cannot see an Atreides standing three feet from your face."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Laugh softly into the freezing dawn and tell Siona she has just set the entire human race free.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet, joyful laughter astonishes Siona far more than wrath ever did; rising stiffly on bruised boots, she feels the thrilling cool blankness wrapping her mind like invisible desert night.",
                        "next": "b4_a04_e08",
                    },
                    {
                        "text": "Siona narrows her indigo-shadowed eyes and warns you hoarsely not to celebrate too soon—if you truly cannot see her anymore, then you will never see the hour she ends you.",
                        "next": "b4_a04_e01",
                    },
                    {
                        "text": "Her threat sounds like sweet rain over dry dust; as pale light rims the eastern erg, you already see Moneo waiting at Dar-es-Balat to lock away your final chronicles.",
                        "next": "b4_a08_e08",
                    },
                ],
            },
            {
                "text": "Hide your exhilaration behind stony silence so Siona discovers her own prescient invisibility through sheer vigilance.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You offer no triumphant lecture as silver dawn touches the dunes; Siona watches your puzzled stillness closely, piecing together on her own that the all-seeing God has suddenly gone blind.",
                        "next": "b4_a04_e01",
                    },
                    {
                        "text": "Mistaking your silence for cold dismissal, Siona brushes frost from her knees and vows silently that whatever terror she beheld tonight will never bend her spine toward your throne.",
                        "next": "b4_a08_e08",
                    },
                    {
                        "text": "Allowing her to claim the discovery unguided completes her transformation from loud urban rebel into a silent, unmappable force ready to remake the Imperium.",
                        "next": "b4_a04_e08",
                    },
                ],
            },
            {
                "text": "Turn your colossal length northward toward the Citadel and ask Siona plainly whether she still intends to kill you.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona meets your ancient gaze without flinching, no longer spitting slogans—only answering in a quiet, steady desert voice that yes, she will kill you, and now she understands why.",
                        "next": "b4_a08_e08",
                    },
                    {
                        "text": "She hesitates one fierce heartbeat, haunted by the vision of silver hunter-machines sweeping empty galaxies, before hardening her chin and swearing she will save humanity without a god.",
                        "next": "b4_a04_e08",
                    },
                    {
                        "text": "Walking back toward the bronze Sareer gates beside your unseeable heir, you taste the sweetest spice of thirty-five centuries—the genuine, intoxicating scent of surprise.",
                        "next": "b4_a04_e01",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your full three-millennia oracle sight across Siona's path and savor the glorious, total blindness.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Every luminous thread of imperial necessity ends cleanly at the hem of Siona's gray stillsuit; beyond her stands an open, unscripted universe where no tyrant or machine can ever hunt humanity whole.",
                        "next": "b4_a04_e08",
                    },
                    {
                        "text": "For one dizzying instant the loss of omniscience feels like falling off a cliff in total dark—yet you laugh through ancient tears, welcoming mortal uncertainty back into the cosmos.",
                        "next": "b4_a04_e01",
                    },
                    {
                        "text": "As the desert horizon brightens from indigo to fierce amber, your final work stands sealed: Siona holds the invisible shield, and the Royal Road waits beneath gathering clouds.",
                        "next": "b4_a08_e08",
                    },
                ],
            },
        ],
    },
]

