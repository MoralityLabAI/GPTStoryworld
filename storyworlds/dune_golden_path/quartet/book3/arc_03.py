#!/usr/bin/env python3
"""Book III (Children of Dune) · Arc 03: The Twins' Pact, Laza Tiger Ambush, Grief-Hypnosis & Crossing to Jacurutu."""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b3_a03_e01",
        "title": "The Salusan Gift of Silk and Linen",
        "prose": (
            '"To accept a rival\'s cloth is to invite their tailor to measure your shroud." '
            '—From "Notes on the Corrino Exile" by Harq al-Ada. '
            'In the lamp-lit vestibule of Sietch Tabr, Princess Wensicia\'s courier trunk lies open, spilling two '
            'child-sized desert robes of green-and-gold linen woven on Salusa Secundus. Beside you, Ghanima lifts '
            'a collar seam to her nostrils and catches a hairline trace of chemical predator-musk beneath the '
            'laundered starch. Irulan\'s hand hovers over the trunk latch while Stilgar\'s thumb quietly loosens '
            'the crysknife at his sash.'
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Accept Wensicia's robes with bland royal courtesy so her handlers believe their lure went entirely undetected.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You fold the green linen across your forearm with nine-year-old poise; Stilgar catches the sharp flicker in Ghanima's eyes and seals his lips before the Salusan courier can register suspicion.",
                        "next": "b3_a03_e09",
                    },
                    {
                        "text": "Irulan steps between you and the trunk, insisting the garments undergo poison-snooper testing immediately, forcing you to mask adult annoyance beneath a docile child's sigh while guards crowd the arch.",
                        "next": "b3_a03_e10",
                    },
                    {
                        "text": "The courier bows too low and lingers an extra heartbeat on the green-and-gold embroidery, confirming that Salusa Secundus expects these exact dyes to glint soon against open dune-rock.",
                        "next": "b3_a03_e11",
                    },
                ],
            },
            {
                "text": "Let Stilgar impound the Salusan trunk and interrogate the courier beneath the harsh lamps of Tabr's cisterns.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's troopers strip the trunk lining within minutes and uncover a hair-thin metallic weave along the hem, though the terrified envoy swears he carried only sealed house diplomacy.",
                        "next": "b3_a03_e10",
                    },
                    {
                        "text": "Word of your seizure flashes straight to Alia's clerks in Arrakeen, tightening the Regency's wardens around Tabr and giving Wensicia's distant agents ample warning to shift their ambush elsewhere.",
                        "next": "b3_a03_e11",
                    },
                    {
                        "text": "Irulan quietly withdraws a torn swatch from the discarded packing straw, revealing that whoever ordered the robes cared less about chemical poison than about locking onto a specific wavelength of light.",
                        "next": "b3_a03_e09",
                    },
                ],
            },
            {
                "text": "Ask Irulan to describe the hunting beasts her sister once kept in the damp kennels of Salusa Secundus.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Color drains from Irulan's cheeks as she remembers Laza tigers conditioned to strike paired color-and-scent targets; her whispered confession hands you the exact key to Wensicia's plot.",
                        "next": "b3_a03_e11",
                    },
                    {
                        "text": "Stilgar scoffs at off-world cats surviving ten minutes in the deep erg, reminding you how even veteran Naibs underestimate what desperation and imperial exile can breed behind prison walls.",
                        "next": "b3_a03_e09",
                    },
                    {
                        "text": "Irulan pauses mid-sentence, startled by the eerie precision of a nine-year-old boy's cross-examination, and her glance slides uneasily toward the glowglobe as if fearing Alia's madness has infected you too.",
                        "next": "b3_a03_e10",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Cross-index the faint musk on the collar against ancestral Corrino kennel records stored within your blood.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Centuries of Imperial hunting lore snap into focus without drowning your ego: the ester belongs to Laza tiger conditioning, paired with directional transponders hidden inside the gilded cuffs.",
                        "next": "b3_a03_e09",
                    },
                    {
                        "text": "A greedy Harkonnen chuckle brushes the rim of your awareness while you sift the scent-memory, forcing you to slam an inner bulkhead shut before the predatory glee can color your voice.",
                        "next": "b3_a03_e10",
                    },
                    {
                        "text": "You whisper the Latinate kennel name aloud and watch Irulan's knuckles whiten; Ghanima squeezes your wrist in silent agreement—this very trap will become the door through which you vanish.",
                        "next": "b3_a03_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e02",
        "title": "Jessica's Measure in the Spice-Lamp Dark",
        "prose": (
            "Lady Jessica receives you alone in a stone guest cell stripped of Regency velvet, her back straight "
            "as a Caladan cypress despite the years. A single spice-oil wick throws bronze shadows across her "
            "oval face while she studies every micro-twitch of your eyelids and the rhythm of your breathing. "
            "She has already smelled the Baron's rot creeping inside Alia's court; now the Reverend Mother weighs "
            "whether her nine-year-old grandson remains sovereign over his ancestral legion or hides a cleverer "
            "monster behind a child's thin collarbone."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Meet your grandmother's scrutiny without blinking and speak plainly of the danger devouring Alia's mind.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica's shoulders soften by a fraction of an inch as she hears honest grief rather than manipulative theater; she admits she returned from Caladan precisely because Alia's letters grew hollow.",
                        "next": "b3_a03_e10",
                    },
                    {
                        "text": "Your candor sharpens her Bene Gesserit caution rather than soothing it; Jessica reminds you sharply that an Abomination often denounces a rival Abomination to purchase its own survival.",
                        "next": "b3_a03_e11",
                    },
                    {
                        "text": "Beneath her composed tenderness you detect the cold iron of a Sisterhood contingency already set in motion far beyond Tabr—men waiting in the southern dunes for a boy to test.",
                        "next": "b3_a03_e12",
                    },
                ],
            },
            {
                "text": "Play the restless nine-year-old boy impatient for desert air, deflecting her Truthsayer probes with innocence.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You fidget with your stillsuit cuff and chatter of dune-hawks, persuading Jessica to pause her formal interrogation while leaving her convinced you are merely guarded rather than lost.",
                        "next": "b3_a03_e11",
                    },
                    {
                        "text": "Jessica catches the microscopic mismatch between your boyish cadence and the ancient stillness of your pulse, warning you in crisp tones never to practice amateur mummery on a Reverend Mother.",
                        "next": "b3_a03_e12",
                    },
                    {
                        "text": "Even as she chides your evasion, her gaze drifts sorrowfully to the damp plaster wall—proving she fears the Sisterhood's judgment on her grandchildren almost as deeply as Alia's ruin.",
                        "next": "b3_a03_e10",
                    },
                ],
            },
            {
                "text": "Challenge Jessica on whether the Sisterhood sent her back to save her grandchildren or to cull them.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A flash of old Duke Leto's fierce defiance answers in Jessica's emerald eyes; she swears she wears no leash from Wallach IX, yet refuses to promise mercy if Abomination claims you.",
                        "next": "b3_a03_e12",
                    },
                    {
                        "text": "The room chills instantly as Jessica lifts her chin, replying that a mother who defied the breeding plan for love once must now guard humanity from the monsters her love unloosed.",
                        "next": "b3_a03_e10",
                    },
                    {
                        "text": "Her careful phrasing omits Gurney Halleck's current whereabouts entirely, confirming to your silent satisfaction that her loyal troubadour is already positioned somewhere down the forbidden southern trail.",
                        "next": "b3_a03_e11",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Hold absolute prana-bindu equilibrium through pulse, pupil, and breath so her sensors read undivided sovereignty.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your heartbeat stays steady as dry bedrock under Jessica's trained inspection; startled awe crosses her face as she realizes a nine-year-old holds firmer inner balance than many aged Reverend Mothers.",
                        "next": "b3_a03_e10",
                    },
                    {
                        "text": "Such inhuman nerve control unsettles Jessica even as it impresses her, prompting her to murmur that discipline this crystalline in a child can either save the universe or freeze it solid.",
                        "next": "b3_a03_e11",
                    },
                    {
                        "text": "Because your stillness reveals no fear of death, Jessica quietly slips a small desert compass into your palm—half blessing, half tracking token meant to trace wherever you dare flee next.",
                        "next": "b3_a03_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e03",
        "title": "The Baron's Shadow Behind the Hanging",
        "prose": (
            "Outside the curtained alcove where Regent Alia holds evening audience in Tabr, thick cinnamon incense "
            "fails to disguise the sharper odor of stale sweat and manic spice excess. Through woven goat-hair "
            "hangings you hear your aunt dictating proscription rolls to her priest Javid, her silver soprano "
            "suddenly dipping into an oily, indulgent chuckle that once belonged to Baron Vladimir Harkonnen. "
            "The tapestry stirs in a draft, and Alia's blue-within-blue gaze locks directly onto your silhouette "
            "in the dim rock corridor."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Step calmly into the lamplight and ask Aunt Alia why her laughter sounded so strangely heavy tonight.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia flinches as if splashed with cold cistern water, her true voice surfacing in raw terror for one fragile heartbeat before she snaps her shawl tight and dismisses Javid abruptly.",
                        "next": "b3_a03_e11",
                    },
                    {
                        "text": "A cruel, calculating smile curls Alia's mouth as the unseen passenger leans forward through her eyes, warning you that precocious nephews who eavesdrop on Regency councils seldom reach manhood.",
                        "next": "b3_a03_e12",
                    },
                    {
                        "text": "Javid pretends not to notice the vocal shift, yet his fingers slide lazily across the Regency seal—proving the priest knows precisely which dead grandfather now shares his mistress's pillow.",
                        "next": "b3_a03_e13",
                    },
                ],
            },
            {
                "text": "Fade silently back into the unlit cistern stairwell before Alia's guards can register your presence.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your desert-trained soles make less sound than shifting grit on slate; you slip past two drowsy Qizarate sentries with confirmation that Alia has already crossed past ordinary rescue.",
                        "next": "b3_a03_e12",
                    },
                    {
                        "text": "Alia sweeps the curtain aside moments later and calls your name down the empty passage with honeyed malice, alerting the whole wing that the twins are slipping out of her grasp.",
                        "next": "b3_a03_e13",
                    },
                    {
                        "text": "In retreating you catch Javid's muttered tally of Salusan dispatches—revealing that whoever runs Alia's inner mind is quietly permitting Wensicia's assassins to reach the edge of Tabr.",
                        "next": "b3_a03_e11",
                    },
                ],
            },
            {
                "text": "Drop a formal Atreides salute and request permission for a dawn excursion with Ghanima above Wind Pass.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's eyes gleam with dark, suspicious amusement as she grants leave with suspicious haste, practically ushering you toward the very desert canyon where foreign predators lie coiled.",
                        "next": "b3_a03_e13",
                    },
                    {
                        "text": "She insists on attaching four Temple zealots to your trail until Stilgar's stony reputation forces her to yield, leaving every courier in Tabr whispering about the open rift between aunt and heir.",
                        "next": "b3_a03_e11",
                    },
                    {
                        "text": "As you bow, Alia murmurs a Giedi Prime proverb about little birds leaving the nest—unwittingly confirming that the Baron within her already expects one twin never to return from the dunes.",
                        "next": "b3_a03_e12",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Project the stern ancestral cadence of Duke Leto I across the silence to rattle the Baron within her.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "At the unmistakable hawk-ring of her father's tone, Alia staggers back against the cedar table, clutching her temples while the Baron's phantom hisses in venomous recoil behind her dilated pupils.",
                        "next": "b3_a03_e11",
                    },
                    {
                        "text": "The dead Baron rallies faster than you hoped, hijacking Alia's throat to jeer that your noble grandfather died naked in poison gas—and that his grandson will bleed just as prettily.",
                        "next": "b3_a03_e12",
                    },
                    {
                        "text": "For three breathless seconds Alia weeps silently through the mask and mouths a single warning—run from Tabr—proving your true aunt still claws weakly inside the Harkonnen cage.",
                        "next": "b3_a03_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e04",
        "title": "Stilgar's Knife Between Two Oaths",
        "prose": (
            "At the upper dew-collector gallery of Sietch Tabr, damp night air rolls off the irrigated plains "
            "and beads along basalt louvers that once knew only bone-dry wind. Naib Stilgar stands beside the "
            "condensation troughs wiping unfamiliar rust from a stillsuit buckle, his beard silvered by nine "
            "years of watching Paul's empire soften Fremen sinew. When you join him on the ledge, he gazes "
            "toward the shrouded erg and asks quietly how a tribe survives when its own Regency forgets the "
            "desert law."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Remind Stilgar that Fremen water-discipline outlives every throne and ask him to guard Ghanima above all.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar lays a calloused hand briefly upon your shoulder and swears by Shai-Hulud's teeth that while he draws breath no Regency priest will lay a finger on Chani's daughter.",
                        "next": "b3_a03_e12",
                    },
                    {
                        "text": "A shadow of soldierly alarm crosses Stilgar's weathered face; he asks sharply why you speak only of protecting your sister, as if you already intend to walk beyond his shield.",
                        "next": "b3_a03_e13",
                    },
                    {
                        "text": "Behind his fierce promise lingers the tragic loyalty of a man trapped by habit—even now Stilgar cannot imagine drawing steel against Muad'Dib's sister unless blood stains his own threshold.",
                        "next": "b3_a03_e14",
                    },
                ],
            },
            {
                "text": "Warn Stilgar that the greening qanats are strangling the sandworms and driving melange toward extinction.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar stares out over the moist black fields with sudden dread, admitting that southern scouts now walk three days without sighting a single grandfather worm's sign across the dunes.",
                        "next": "b3_a03_e13",
                    },
                    {
                        "text": "Old Liet-Kynes's dream still burns deep in Stilgar's chest; he bristles and answers that generations of Fremen paid water-tax in blood so their children might finally touch open rain.",
                        "next": "b3_a03_e14",
                    },
                    {
                        "text": "He lowers his voice to mention rumors of rogue water-stealers smashing northern irrigation pipes—unwittingly echoing the forbidden name of Jacurutu before spitting dust to ward off bad luck.",
                        "next": "b3_a03_e12",
                    },
                ],
            },
            {
                "text": "Test Stilgar's allegiance by asking whether he would obey Lady Jessica if she declared Alia lost.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar exhales slowly through his noseplugs and concedes that a Reverend Mother's judgment on Abomination outweighs even a regent's banner, though his hand trembles near his knife hilt.",
                        "next": "b3_a03_e14",
                    },
                    {
                        "text": "His eyes flash with stern Tabr pride as he declares that witches come and go with off-world schemes, whereas Stilgar's bond belongs solely to the blood of Usul and Chani.",
                        "next": "b3_a03_e12",
                    },
                    {
                        "text": "The long pause before he answers confirms what Duncan already fears: only an unbearable shock to Fremen sanctuary law will ever crack Stilgar's paralysis and drive him into open rebellion.",
                        "next": "b3_a03_e13",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Trace the southern wind-shift on the wet rock and read aloud the hidden weather pattern beyond the Shield Wall.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar watches in hushed reverence as your child's fingers read dry coriolis grit beneath the valley damp, whispering that Paul's desert instinct lives undiluted inside your bones.",
                        "next": "b3_a03_e12",
                    },
                    {
                        "text": "Your command of deep-bled lore stirs Stilgar's superstitious unease; he murmurs that a boy of nine should not know the bone-dry scent of southern salt pans he has never walked.",
                        "next": "b3_a03_e13",
                    },
                    {
                        "text": "Inspired by the old trail-craft, Stilgar lets slip the exact patrol cadence along Wind Pass at dawn—handing you the blind window you need to slip past Tabr's sentries unseen.",
                        "next": "b3_a03_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e05",
        "title": "Two Voices in the Chani-Paul Game",
        "prose": (
            '"We played at being our dead parents not out of nostalgia, but to build a sea-wall against '
            'ten billion drowning ghosts." —From "The Stolen Journals of Leto II." '
            'Deep inside the inner sleeping chamber sealed behind heavy felt hangings, you and Ghanima sit '
            'knee-to-knee over a single dim glowglobe. To quiet the clamoring ancestral tide, you slip briefly '
            'into the remembered speech of Paul and Chani—measuring how much fire lies ahead if you spring '
            'Wensicia\'s ambush instead of fleeing it.'
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Hold Chani's warm ferocity close while vowing with Ghanima that neither twin will surrender to Abomination.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima's fingers lock tightly around yours as Chani's remembered steadiness anchors the room; together you push the howling chorus back behind glass and ratify your pact to walk through fire.",
                        "next": "b3_a03_e13",
                    },
                    {
                        "text": "The warmth of your dead mother's memory pulls too tenderly, making Ghanima weep briefly for the mortal childhood you never got before she violently shakes off the persona to remain herself.",
                        "next": "b3_a03_e14",
                    },
                    {
                        "text": "In the hush after the game ends, you catch Paul's unspoken dread echoing inside your own chest—your father saw this very crossroads in spice vision and flinched away from its monstrous cost.",
                        "next": "b3_a03_e15",
                    },
                ],
            },
            {
                "text": "Drop the ancestral masks entirely and lay out the cold tactical necessity of walking straight into Wensicia's jaws.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima nods with stark, unblinking clarity: only by staging one twin's death beneath Salusan claws can you shatter Alia's watch and open an unguarded road south to Jacurutu.",
                        "next": "b3_a03_e14",
                    },
                    {
                        "text": "Your sister challenges your ruthless arithmetic, arguing that a single mistimed lunge in Wind Pass will leave both heirs dead in the sand and hand the Golden Path to empty ash.",
                        "next": "b3_a03_e15",
                    },
                    {
                        "text": "As you sketch escape vectors in dust on the flagstones, both of you realize Lady Jessica's distant scrutiny already anticipates a break—which means even survival leads directly into another snare.",
                        "next": "b3_a03_e13",
                    },
                ],
            },
            {
                "text": "Propose escaping together across the southern bled rather than leaving Ghanima alone inside Alia's reach.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For one luminous minute Ghanima allows herself to picture two fugitives riding free beneath dry stars before pressing her brow to yours and whispering that Tabr still needs an Atreides anchor.",
                        "next": "b3_a03_e15",
                    },
                    {
                        "text": "Ghanima rejects flight outright, reminding you that if both twins vanish together Alia will burn half the sietches searching and Jessica will assume both grandchildren fell to the Baron's taint.",
                        "next": "b3_a03_e13",
                    },
                    {
                        "text": "Testing the gentler path reveals its bitter trap: mercy toward each other now would doom the human universe later, binding your loyalty tighter to the cruel separation ahead.",
                        "next": "b3_a03_e14",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Convene a disciplined silence across the ancestral gallery to test whether a unified inner council can hold.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Out of the swirling voices rises a calm, archaic Pharaoh-cadence older than the Imperium—a steady counterweight hinting at the treaty that will let you survive the spice abyss intact.",
                        "next": "b3_a03_e13",
                    },
                    {
                        "text": "A thousand clamoring forebears surge against your fragile boundary the instant you open the gate, leaving sweat cooling across your collarbone as Ghanima slaps your cheek to pull you back.",
                        "next": "b3_a03_e14",
                    },
                    {
                        "text": "Through the cracked veil you perceive that Alia never lacked strength; she lacked a twin to witness her—and once you separate tomorrow, you too will face the deep dark utterly alone.",
                        "next": "b3_a03_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e06",
        "title": "Drawing the Pebble of the Dead Twin",
        "prose": (
            "Before the soot-darkened shrine where Tabr keeps its ancestral water-rings, you and Ghanima sit "
            "with two smooth jasper pebbles resting on a folded scrap of desert canvas. One of you must return "
            "bloodied and genuinely convinced of the other's slaughter so no Truthsayer or possessed aunt can "
            "break the lie; the other must vanish into forbidden sand to seek Jacurutu and the terrible vision "
            "called Secher Nbiw. The lamp sputters as your sister's fingers hover above the stones."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Claim the dark pebble yourself, accepting the desert exile and leaving Ghanima the harder burden of survival.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima studies your eyes with aching understanding and does not fight you for the stone; she knows the monstrous road waiting past Jacurutu demands a vessel willing to shed humanity.",
                        "next": "b3_a03_e14",
                    },
                    {
                        "text": "Your sister catches your wrist fiercely, insisting you only take the desert because you think her too gentle for the worm-dream, until you prove the political cage in Tabr is deadlier.",
                        "next": "b3_a03_e15",
                    },
                    {
                        "text": "As your fist closes around the cool jasper, a sudden chill crosses your prescient horizon—whichever twin walks south will never again return to Tabr inside wholly human skin.",
                        "next": "b3_a03_e16",
                    },
                ],
            },
            {
                "text": "Rehearse the exact Bene Gesserit hypnotic architecture and plant 'Secher Nbiw' as the sole unlocking key.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You test the phrasing syllable by syllable in archaic Chakobsa until Ghanima's subconscious accepts the contour of the wall—an airtight grief-vault impervious even to Lady Jessica's sharp ear.",
                        "next": "b3_a03_e15",
                    },
                    {
                        "text": "Ghanima shudders as the preliminary suggestion brushes her nerve-endings, realizing how terrifyingly complete the illusion will feel once real tiger blood paints the gravel of Wind Pass.",
                        "next": "b3_a03_e16",
                    },
                    {
                        "text": "You both grasp the unspoken gamble hidden inside the trigger: if you die truly in Jacurutu, no living tongue will ever speak those words to free your sister from her mourning.",
                        "next": "b3_a03_e14",
                    },
                ],
            },
            {
                "text": "Offer to leave a coded desert token for Stilgar so one loyal elder knows you still draw breath.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima gently shakes her head and closes your fingers around the water-ring; Stilgar's honest face would betray any secret within ten minutes under Alia's fevered interrogation.",
                        "next": "b3_a03_e16",
                    },
                    {
                        "text": "You tuck a faint sand-glyph behind the shrine mortar anyway—not a confession, only a riddle whose meaning Stilgar will not decipher until the desert itself comes roaring back to Arrakeen.",
                        "next": "b3_a03_e14",
                    },
                    {
                        "text": "Even considering a confidant reminds you how thoroughly Alia's spies have penetrated Tabr; every whisper inside these rock walls now echoes straight into the Baron's listening skull.",
                        "next": "b3_a03_e15",
                    },
                ],
            },
            {
                "text": "[VOICE] Tune a harmonic pitch-anchor into Ghanima's subconscious now so the final trigger seals in a single breath.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your boyish voice drops into resonant Bene Gesserit harmonics that bypass surface doubt cleanly; Ghanima exhales in stunned calm as the dormant latch settles invisibly behind her memory.",
                        "next": "b3_a03_e14",
                    },
                    {
                        "text": "Ghanima resists instinctively on the first overtone—her own Sisterhood reflexes snapping up like glass blades—before yielding deliberately once she verifies no ancestral intruder rides your pitch.",
                        "next": "b3_a03_e15",
                    },
                    {
                        "text": "The resonance vibrates unexpectedly against a loose stone behind the altar, reminding you that Jessica herself honed this acoustic discipline—and might still recognize its faint signature on Ghanima's grief.",
                        "next": "b3_a03_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e07",
        "title": "Reading the Salusan Collar-Signal",
        "prose": (
            "Two hours before dawn, you crouch inside a narrow sandstone ventilation slit above Tabr's eastern "
            "approach, turning one of Wensicia's gilded hems between thumb and forefinger. Beneath the silk thread "
            "runs a hair-fine copper braid tuned to bounce short-range telemetry toward an aerial spotter. Far "
            "out above the jagged spine of Wind Pass, a tiny matte-grey speck circles the thermal updrafts where "
            "Salusan trainers have already loosed two conditioned killers to wait for twin green-and-gold targets."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Leave the copper telemetry braid untouched so the remote handler steers both beasts cleanly into your chosen bottleneck.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You map wind-shear, shadow-depth, and leap distance in three crisp calculations; by letting Tyekanik's spotter believe it holds surprise, you dictate the exact sandstone cleft where claws meet stone.",
                        "next": "b3_a03_e15",
                    },
                    {
                        "text": "Ghanima eyes the glinting copper filament uneasily, warning that leaving the signal live invites the unseen handler to trigger an early pounce before you reach defensible rock.",
                        "next": "b3_a03_e16",
                    },
                    {
                        "text": "As you trace the orbital relay angle, an icier realization clicks home: no Salusan smuggler could fly that close to Tabr without silent clearance from Alia's own compromised air-wardens.",
                        "next": "b3_a03_e09",
                    },
                ],
            },
            {
                "text": "Cut a strip of the scented green hem to wrap around a weighted decoy stone for the ambush canyon.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your crysknife shears a palm-wide ribbon cleanly without fraying the collar pattern, giving you a throwable lure that will draw at least one tiger's first leap a crucial meter wide.",
                        "next": "b3_a03_e16",
                    },
                    {
                        "text": "Severing the loop alters the hem's faint electrical hum just enough that the distant spotter dips twice across the stars, forcing you to move before the handler aborts the run.",
                        "next": "b3_a03_e09",
                    },
                    {
                        "text": "Duncan's Mentat lectures surface unbidden in memory: a trap altered too cleverly tells the trapper his prey saw the wire—meaning your staged death afterward must look horribly clumsy.",
                        "next": "b3_a03_e15",
                    },
                ],
            },
            {
                "text": "Hide two short poisoned bone-needles inside your stillsuit forearm cuffs to pair with your crysknife.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The desert-viper tips slide flush beneath your wrist-seals where even a wrestling beast cannot dislodge them, evening the odds between nine-year-old limbs and four hundred pounds of muscle.",
                        "next": "b3_a03_e09",
                    },
                    {
                        "text": "Ghanima reminds you curtly that nerve toxin works too slowly on frenzied Salusan predators; if you rely on venom instead of leverage and bone-breaks, the tiger will still snap your spine.",
                        "next": "b3_a03_e15",
                    },
                    {
                        "text": "Handling the antique assassin needles wakes a sly Harkonnen murmur inside your skull, admiring how swiftly Atreides children adapt to dirty tools once the imperial polish cracks.",
                        "next": "b3_a03_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e08",
        "title": "Past the Moisture Seals Before First Light",
        "prose": (
            "False dawn silvers the high basalt teeth above Sietch Tabr as you and Ghanima slip through the "
            "rear service lock, your fitted desert stillsuits hidden beneath Wensicia's bright green-and-gold "
            "robes. Two young Fedaykin sentries lounging near the water-lock grin at the familiar sight of "
            "the royal twins sneaking out for a morning climb above the dunes—unaware that the packs beneath "
            "your cloaks carry two full literjons, a thumper, and the quiet farewell of an entire childhood."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Trade a lighthearted Fremen proverb with the sentries so they log an ordinary dawn outing without calling Stilgar.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The sentries chuckle, salute with casual affection, and wave you onto the scree trail; your cheerful tone guarantees Stilgar's rescue patrol will arrive neither too soon nor too late.",
                        "next": "b3_a03_e16",
                    },
                    {
                        "text": "The older guard frowns at the bulky desert packs bulging beneath your festive silk shoulders, forcing Ghanima to invent a quick tale about collecting fossil spice-glass before he shrugs.",
                        "next": "b3_a03_e09",
                    },
                    {
                        "text": "Looking back once at their laughing faces, you feel the weight of what awaits them—within three hours Stilgar will flog himself with guilt for letting these boys wave you through.",
                        "next": "b3_a03_e10",
                    },
                ],
            },
            {
                "text": "Bypass the main lock entirely by scaling the crumbling wind-chimney above Irulan's shuttered terrace.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hand over hand up dry basalt flutes, you crest the ridge unseen while Tabr sleeps below, buying a clean half-hour head start before anyone notices two empty sleeping mats.",
                        "next": "b3_a03_e09",
                    },
                    {
                        "text": "A loosened flake of shale clatters down beside Irulan's shutter; though no alarm sounds, you glimpse her pale face behind the lattice watching two green-cloaked shadows melt into Wind Pass.",
                        "next": "b3_a03_e10",
                    },
                    {
                        "text": "Slipping out unlogged risks delaying Stilgar's search party until midday heat bakes the pass—meaning Ghanima might stagger twice as far in real shock before friendly arms catch her.",
                        "next": "b3_a03_e16",
                    },
                ],
            },
            {
                "text": "Pause at the ridge crest to scan the distant green belt and swear silent loyalty to the dying desert.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dry southern wind strikes your face tube cleanly, scouring away the damp incense of Tabr; beside you Ghanima nods once, and together you step down into the shadowed jaws of Wind Pass.",
                        "next": "b3_a03_e10",
                    },
                    {
                        "text": "Morning mist rises stubbornly from Alia's new irrigation canals below, mocking old Fremen memory and sharpening your dread that even the erg's last wilderness is shrinking week by week.",
                        "next": "b3_a03_e16",
                    },
                    {
                        "text": "While you linger on the skyline, the faint glint of sun off a distant metallic wing tells you an observer already tracks your green robes from three kilometers north.",
                        "next": "b3_a03_e09",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Break your stride immediately into irregular desert rhythm so neither ground sensors nor distant stalkers time your approach.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your staggered sand-walk turns two children into ghosts gliding across loose gravel; you enter the mouth of Wind Pass ahead of the predators' rhythm with full command of the high ground.",
                        "next": "b3_a03_e09",
                    },
                    {
                        "text": "The erratic cadence protects you from acoustic ground pickups, yet the bright Salusan linen still catches the rising amber sun like a lantern waved straight toward the jagged ledges overhead.",
                        "next": "b3_a03_e10",
                    },
                    {
                        "text": "Matching your mother's ancient desert gait calms Ghanima's racing pulse—though she murmurs softly that after this canyon, you will walk that rhythm alone into places no Tabr Fremen dares name.",
                        "next": "b3_a03_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e09",
        "title": "Golden Eyes on the Basalt Ledge",
        "prose": (
            '"Breed a beast for patience rather than rage, and it will wait out even an Atreides." '
            '—From "Salusa Secundus Kennel Directives," House Corrino. '
            'Halfway through the dry shale throat of Wind Pass, desert finches burst silently from a thornbush '
            "and vanish skyward. Thirty paces ahead, two colossal Laza tigers materialize atop a sun-blasted "
            "basalt overhang, tawny muscles bunched beneath bronze transceiver collars. Their amber pupils lock "
            "straight onto the scented green-and-gold robes clinging to your stillsuits as tail-tips twitch in "
            "synchronized countdown."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_harkonnen",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Split left and right instantly toward the twin boulders to break the tigers' paired flank synchronization.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Both twins break in opposite arcs on a shared silent beat; the twin predators hesitate half a heartbeat dividing their target lock, surrendering the precious elevation advantage of their ledge.",
                        "next": "b3_a03_e17",
                    },
                    {
                        "text": "Loose shale rolls treacherously under Ghanima's heel as she veers right, drawing the heavier male tiger straight down the scree toward her while its mate blocks your lane across the wash.",
                        "next": "b3_a03_e18",
                    },
                    {
                        "text": "Even mid-sprint you notice the smaller tiger pauses for an unnatural fraction of a second—waiting for a pulsed radio correction from a human handler perched somewhere higher along the rim.",
                        "next": "b3_a03_e19",
                    },
                ],
            },
            {
                "text": "Rip free your scented outer sleeve and hurl it downwind into the thorn-crevasse to pull the lead leap off-line.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The bright Salusan cloth snaps open in the hot crosswind; the lead beast's conditioning overrides sight for one fatal instant, sending four hundred pounds of claw crashing into thorny gravel.",
                        "next": "b3_a03_e18",
                    },
                    {
                        "text": "Only the younger beast chases the fluttering rag while its older mate ignores the decoy completely, fixing relentless golden eyes on the larger patch of green linen still draped over your chest.",
                        "next": "b3_a03_e19",
                    },
                    {
                        "text": "Throwing the bloodless scrap early forces a bitter calculation: you must keep the rest of your robe intact long enough to soak it in real gore for Stilgar's eyes later.",
                        "next": "b3_a03_e17",
                    },
                ],
            },
            {
                "text": "Stand rooted shoulder-to-shoulder with crysknives drawn, daring the beasts to drop onto waiting Fremen steel.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unblinking desert stillness unsettles instincts trained on fleeing prey; both tigers flatten along the stone lip, snarling low and buying you precious seconds to study their neck collars.",
                        "next": "b3_a03_e19",
                    },
                    {
                        "text": "A sharp electric whine spits from their bronze collars as the remote handler overrides feline caution, driving both massive shadows off the basalt ledge in a twin wall of outstretched claws.",
                        "next": "b3_a03_e17",
                    },
                    {
                        "text": "Standing fast feels intoxicatingly noble until ancestral memory flashes a cold reminder: heroes who hold fixed ground against heavier mass usually die admired and useless.",
                        "next": "b3_a03_e18",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Drop your center of gravity into prana-bindu combat readiness and sprint straight beneath the predators' blind leaping arc.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You blur forward faster than feline optics can adjust, slipping directly under the rock overhang so the first tiger sails harmlessly over your skull into the jagged rubble behind you.",
                        "next": "b3_a03_e17",
                    },
                    {
                        "text": "Your explosive burst strains nine-year-old tendons to white heat, bruising your ribs against the stone lip even as the beast's hind talons shred the shoulder of your green Corrino robe.",
                        "next": "b3_a03_e18",
                    },
                    {
                        "text": "Passing inches beneath its iron-scented belly, you spot the stamped Guild-smuggler serial etched beneath the collar clasp—proof that Salusa did not build this hunt without off-world complicity.",
                        "next": "b3_a03_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e10",
        "title": "The First Pounce Across Red Gravel",
        "prose": (
            "Dust explodes across the dry wash as the larger Laza tiger hits the canyon floor in a coughing thunder "
            "of impact, its jaws snapping shut a hand's breadth from your cheek. Hot carnivore breath smelling of "
            "copper and Salusan marrow washes across your stillsuit mask. Five paces away Ghanima whips her sand-cloak "
            "like a bullfighter's banner to blind the second stalking beast, leaving you face-to-face with ten feet "
            "of coiled muscle pivoting for a killing rake."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Roll inside the sweeping forepaw and drive your milky crysknife upward behind the beast's shoulder blade.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sandworm tooth parts dense sinew cleanly as you pivot beneath the tiger's weight; crimson floods the red gravel and the giant cat crashes sideways with a wet, choking roar.",
                        "next": "b3_a03_e18",
                    },
                    {
                        "text": "The tiger twists mid-strike with unnatural speed, batting your shoulder against the shale and tearing your grip nearly loose before your blade bites shallowly along its ribs.",
                        "next": "b3_a03_e19",
                    },
                    {
                        "text": "Jessica's prana-bindu lessons guided your roll without a second of panic—yet as hot blood drenches your small hands, you feel the eerie calm of a predator far older than nine.",
                        "next": "b3_a03_e20",
                    },
                ],
            },
            {
                "text": "Fling a fistful of razor-sharp desert grit into the tiger's golden eyes and scramble toward the narrow chimney.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Abrasive quartz blinds the beast instantly, sending it clawing wildly at empty air while you vault onto a shoulder-high ledge where its heavy bulk cannot easily follow.",
                        "next": "b3_a03_e19",
                    },
                    {
                        "text": "The tiger sneezes hard and shakes its massive mane, snapping through your torn tunic hem as you climb and nearly dragging you back down by the Salusan linen.",
                        "next": "b3_a03_e20",
                    },
                    {
                        "text": "Watching the off-world killer gag on Arrakis dust triggers a bitter smile: even Corrino terror-beasts cannot outlast the dry cruelty of the desert unless a handler keeps feeding them orders.",
                        "next": "b3_a03_e18",
                    },
                ],
            },
            {
                "text": "Call out a sharp Bene Gesserit dissonance to jar the predator's conditioned auditory reflex for one beat.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your piercing sub-harmonic mimics the Salusan kennel-whistle closely enough to freeze the beast's haunches for one jagged instant, letting Ghanima slash its trailing hamstring cleanly.",
                        "next": "b3_a03_e20",
                    },
                    {
                        "text": "The beast's bronze collar sparks with an override jolt that drowns your Voice in mechanical pain, driving the wounded cat forward in blind berserk fury across the scree.",
                        "next": "b3_a03_e18",
                    },
                    {
                        "text": "The sudden sound carries cleanly up the canyon walls, warning you that any Tabr shepherd within two kilometers might hear human cries before your staged tragedy is ready.",
                        "next": "b3_a03_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Shift tempo into full Bene Gesserit blur, vaulting off the beast's own spine to sever the bronze collar spine-nerve.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your small boot lands squarely between massive shoulder blades as your blade slices through leather, copper wire, and cervical cord in one seamless strike; the giant tiger drops lifeless instantly.",
                        "next": "b3_a03_e18",
                    },
                    {
                        "text": "The acrobatic snap-strike breaks the beast's neck cleanly, yet the violent landing wrenches your left ankle against sharp flint, reminding you that human bone still limits pre-born mastery.",
                        "next": "b3_a03_e19",
                    },
                    {
                        "text": "Standing breathless over the felled monster, you notice the broken collar transmitter still blinking crimson—broadcasting a sudden telemetry flatline straight back to Wensicia's hidden watcher.",
                        "next": "b3_a03_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e11",
        "title": "The Remote Handler's Pulse in the Sky",
        "prose": (
            "Pinned behind a splintered fang of sandstone while the surviving Laza tiger prowls in tight, snarling "
            "circles, you hear the rhythmic insect-click of a short-band relay echoing off the canyon wall. High "
            "against the bleach-blue sky hovers a tiny dart-shaped Salusan spotter drone, steering the predator's "
            "flanking angles and relaying optical confirmation back toward a relay station. Whoever holds that "
            "console expects two small Atreides heartbeats to stop before noon."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Stage a deliberate stumble under the spotter's lens so the distant handler relaxes his vigilance.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You collapse dramatically beside the dead tiger's flank beneath your shredded green cloak; the spotter dips closer to verify blood, giving Ghanima the clean angle to strike the second beast.",
                        "next": "b3_a03_e19",
                    },
                    {
                        "text": "The handler does not take the bait cheaply—instead he pulses the surviving tiger's collar twice, ordering it straight over your prone form to maul the body beyond doubt.",
                        "next": "b3_a03_e20",
                    },
                    {
                        "text": "Watching the cold lens zoom in on a nine-year-old boy's feigned agony clarifies the ugly politics of the Imperium: even exiled Corrinos prefer verified corpses to honorable warfare.",
                        "next": "b3_a03_e21",
                    },
                ],
            },
            {
                "text": "Sling a flat shale disc upward at the low-hovering drone to blind Wensicia's eyes over the pass.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sharp whip-throw clips the tiny stabilizer vane; the spy-dart spirals smoking into the scree, snapping the remote override and leaving the second tiger sluggish and confused.",
                        "next": "b3_a03_e20",
                    },
                    {
                        "text": "The stone misses by two hand-spans as a sudden thermal lifts the machine higher out of reach, warning the remote operator that his nine-year-old targets know they are being watched.",
                        "next": "b3_a03_e21",
                    },
                    {
                        "text": "Blinding the camera buys immediate survival, yet costs you one priceless asset: without Salusan confirmation of your death, Wensicia's spies may keep hunting your trail south into the erg.",
                        "next": "b3_a03_e19",
                    },
                ],
            },
            {
                "text": "Signal Ghanima by desert hand-code to herd the stalking cat straight beneath the shadowed rock shelf.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Twin silent gestures align your movements like seasoned Fedaykin; Ghanima taunts the beast into the sun-blind overhang where the overhead drone loses visual track completely.",
                        "next": "b3_a03_e21",
                    },
                    {
                        "text": "The predator senses the narrowing rock funnel and refuses the shadow, forcing Ghanima to retreat backward over loose boulders while claws spark furiously against desert flint.",
                        "next": "b3_a03_e19",
                    },
                    {
                        "text": "Beneath the shadow shelf you spot old soot marks from an outlaw smuggler camp—reminding you how close the unspoken smuggling roads of Fondak creep to Sietch Tabr's back door.",
                        "next": "b3_a03_e20",
                    },
                ],
            },
            {
                "text": "[MENTAT] Deduce the relay triangulation vector from the collar click-lag to identify who sheltered Salusa's handler on Arrakis.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Counting milliseconds between drone bank and collar twitch reveals a ground relay tucked toward Arrakeen's Temple ridge—proving someone inside Alia's own priesthood greased the gate for Wensicia's tigers.",
                        "next": "b3_a03_e19",
                    },
                    {
                        "text": "Half a second lost to pure computation lets the stalking tiger close six terrifying feet, snapping your mind back to wet fangs and dry shale before you can verify the exact relay tower.",
                        "next": "b3_a03_e20",
                    },
                    {
                        "text": "The cold Mentat proof hits harder than claws: Alia's inner Baron wanted you dead here almost as keenly as Wensicia did—which makes vanishing from the census your only surviving move.",
                        "next": "b3_a03_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e12",
        "title": "Crysknife Against the Stalking Jaw",
        "prose": (
            "The second Laza tiger corners Ghanima inside a waist-wide sandstone chimney, its scarred muzzle "
            "gleaming with saliva inches from her throat-seal. One forepaw pins the hem of her green robe to "
            "the grit while she braces her short crysknife sideways between its slavering fangs, tendons trembling "
            "against four times her weight. Perched ten feet above on the crumbling rim, you have less than two "
            "heartbeats before bone yields and your twin's blood ends the Golden Path forever."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Drop feet-first onto the tiger's shoulders and sink both crysknife and venom-needle behind its ear.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your weight drives the beast's chin into the stone while twin strikes sever artery and nerve together; the killer convulses once and rolls limply off Ghanima's bruised chest.",
                        "next": "b3_a03_e20",
                    },
                    {
                        "text": "The beast bucks wildly as you land, slamming your forearm against raw basalt before Ghanima twists her own blade upward beneath its ribs to finish the brutal grapple.",
                        "next": "b3_a03_e21",
                    },
                    {
                        "text": "As the huge ribs go still, Ghanima gasps through blood-speckled lips that your reckless plunge looked uncannily like Duncan Idaho throwing himself against impossible steel.",
                        "next": "b3_a03_e22",
                    },
                ],
            },
            {
                "text": "Roll a heavy fractured basalt boulder down the chimney edge to break the beast's spine without risking a miss.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You pry the balanced slab loose with precise leverage; it crashes squarely across the tiger's hindquarters, pinning the beast helpless while Ghanima delivers one clean mercy thrust.",
                        "next": "b3_a03_e21",
                    },
                    {
                        "text": "Rock splinters spray across the narrow cleft, grazing Ghanima's cheek and triggering a miniature scree slide that nearly buries both blades beneath choking yellow dust.",
                        "next": "b3_a03_e22",
                    },
                    {
                        "text": "The echoing boom of falling stone rolls loudly toward Sietch Tabr's northern ridge—guaranteeing Stilgar's desert outriders will reach Wind Pass much sooner than you planned.",
                        "next": "b3_a03_e20",
                    },
                ],
            },
            {
                "text": "Shout a sharp, baiting cry from the ledge and wave your green cloak to drag the predator's jaws off Ghanima.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Conditioned instinct snaps the beast's muzzle upward toward the flapping emerald fabric, exposing its pale throat just long enough for Ghanima to drive her blade straight home.",
                        "next": "b3_a03_e22",
                    },
                    {
                        "text": "The tiger lunges halfway up the chimney rock at your bait, slicing deep across your forearm through stillsuit rubber before losing purchase and tumbling onto Ghanima's waiting steel.",
                        "next": "b3_a03_e20",
                    },
                    {
                        "text": "Looking at the bright red ribbon now seeping down your sleeve, Ghanima whispers grimly that real Atreides blood on the Salusan fabric will make the coming deception terrifyingly convincing.",
                        "next": "b3_a03_e21",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Execute a silent downward blade-drop guided by prana-bindu breath-arrest, striking the exact nerve nexus behind the collar.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Time seems to thicken like warm spice-honey as you fall without a sound; your knife enters a finger-width gap behind the bronze collar and extinguishes the beast before Ghanima blinks.",
                        "next": "b3_a03_e20",
                    },
                    {
                        "text": "Your pinpoint kill saves Ghanima without a scratch, yet the shock of decelerating on bare gravel jolts both knees hard enough to leave a metallic taste of adrenaline in your throat.",
                        "next": "b3_a03_e21",
                    },
                    {
                        "text": "Pulling your blade free, you realize no ordinary nine-year-old could leave a surgical wound this neat—you must immediately hack rough claw-marks across the carcass so Stilgar sees frantic struggle, not mastery.",
                        "next": "b3_a03_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e13",
        "title": "Painting the Shale With False Death",
        "prose": (
            "Hot sun climbs above the rim of Wind Pass while two cooling Laza tigers bleed dark puddles into "
            "the porous shale. You have minutes before Tabr's outriders or Alia's scouts read the dust cloud "
            "from afar. Working beside silent Ghanima, you strip off Wensicia's green-and-gold linen, shred "
            "the seams with a tiger's curved claw, and prepare a savage tableau of drag-marks leading toward a "
            "collapsed sand-sink—a forensic lie meant to fool Naibs, Reverend Mothers, and a dead Baron alike."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_harkonnen",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Soak your torn Salusan sleeve in fresh tiger blood and press a few drops of your own across the collar.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You nick your own forearm cleanly and blend genuine Atreides markers into the feline gore; even a Tleilaxu genetic scanner in Alia's clinic will certify that Leto II bled out here.",
                        "next": "b3_a03_e21",
                    },
                    {
                        "text": "The metallic scent of your own blood draws desert carrion beetles out from the crevices within seconds, forcing you to seal the cut swiftly before precious body water evaporates.",
                        "next": "b3_a03_e22",
                    },
                    {
                        "text": "Ghanima stares at the drenched emerald scrap with sudden revulsion, whispering that you are learning the Baron's theater of corpses far too fluently for a nine-year-old child.",
                        "next": "b3_a03_e23",
                    },
                ],
            },
            {
                "text": "Drag one tiger carcass across the loose slipface to bury its tracks and imply a third beast carried you south.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Heaving the heavy flanks over soft gravel collapses the sink lip cleanly, creating an unmistakable burial groove that will hold Stilgar's trackers digging uselessly until dusk.",
                        "next": "b3_a03_e22",
                    },
                    {
                        "text": "Your small shoulders strain nearly to tearing against the dead cat's weight, leaving faint human heel-skids in the margin that you must frantically brush away with a torn bush.",
                        "next": "b3_a03_e23",
                    },
                    {
                        "text": "While shifting the beast you notice its claws are filed with subtle metallic resin—meaning whoever inspects the bodies closely will trace the grooming back to Salusa Secundus within a day.",
                        "next": "b3_a03_e21",
                    },
                ],
            },
            {
                "text": "Pry loose one bronze sensor collar and smash its battery so Wensicia's spies read only chaotic carnage.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The brass casing cracks under a flint edge, severing the telemetry pulse mid-frame while leaving jagged tooth-marks across the metal so Salusa believes both beasts died atop their quarry.",
                        "next": "b3_a03_e23",
                    },
                    {
                        "text": "A sharp spark leaps from the broken capacitor and scorches your glove tip, leaving an acrid ozone smell that might puzzle a veteran Fremen scout if the wind drops.",
                        "next": "b3_a03_e21",
                    },
                    {
                        "text": "Pocketing the melted micro-prism gives you proof against House Corrino should you ever survive Jacurutu—though carrying metal south adds needless weight against desert thirst.",
                        "next": "b3_a03_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e14",
        "title": "Sealing Ghanima in the Grief-Lock",
        "prose": (
            '"The only lie a Truthsayer cannot pierce is a sorrow the witness herself believes unto death." '
            '—From "Wallach IX Axioms on Self-Hypnosis." '
            "Beneath a cool overhang of wind-carved sandstone, Ghanima kneels with trembling palms pressed to "
            "her ribs. When Tabr's rescuers find her, both Lady Jessica's trained ear and Alia's Baron-sharpened "
            "malice will dissect every tremor of her pulse. Unless you lock her memory now behind genuine "
            "bereavement, neither twin will survive the month."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Speak the solemn hypnotic litany slowly and bind her waking memory strictly to the key phrase 'Secher Nbiw'.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima's pupils widen and then steady as the mental iron door swings shut; tears spill truthfully across her dusty cheeks as she already begins forgetting the living brother kneeling before her.",
                        "next": "b3_a03_e22",
                    },
                    {
                        "text": "Halfway through the phrasing, her fierce Atreides will bucks wildly against the false grief, forcing you to hold her trembling wrists until she chooses once more to surrender her memory.",
                        "next": "b3_a03_e23",
                    },
                    {
                        "text": "Watching authentic horror flood your sister's face scars you deeper than tiger claws—even if you succeed in Jacurutu, you have condemned your twin to months of real mourning.",
                        "next": "b3_a03_e24",
                    },
                ],
            },
            {
                "text": "Weave an instinct of guarded silence around her mourning so Alia's probing priests cannot steer her grief.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You anchor her heartbreak to quiet rage against House Corrino rather than helplessness, ensuring Alia sees a wounded lioness whose defiance looks entirely natural to Fremen eyes.",
                        "next": "b3_a03_e23",
                    },
                    {
                        "text": "Layering secondary directives atop deep hypnosis risks muddying the seam; Ghanima's brow knots with sudden migraine pain as two conflicting suggestions scrape inside her mind.",
                        "next": "b3_a03_e24",
                    },
                    {
                        "text": "The protective anger you plant will guard her from Alia's priests, yet it also sharpens a blade aimed straight at Prince Farad'n—forging a political storm Jessica will struggle to steer.",
                        "next": "b3_a03_e22",
                    },
                ],
            },
            {
                "text": "Let Ghanima hold one tiny unsealed fragment of hope beneath the grief so she never despairs completely.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You bury a whisper of warmth beneath the granite wall where neither conscious thought nor casual questioning can reach it, softening the cruelty of the solitude awaiting her in Tabr.",
                        "next": "b3_a03_e24",
                    },
                    {
                        "text": "Ghanima herself warns you before slipping under that any crack in the vault is a handhold for Jessica's Truthsayer gaze; mercy here could undo everything you both bled for.",
                        "next": "b3_a03_e22",
                    },
                    {
                        "text": "As the curtain drops over her eyes, a lingering half-smile trembles briefly at her lips—fragile enough to make you pray Jessica mistakes it for shock rather than hidden knowledge.",
                        "next": "b3_a03_e23",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Anchor the hypnotic seam directly onto Chani's maternal fortitude inside Ghanima so no ancestral intruder can pry it open.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Chani's fierce desert stillness rises inside Ghanima's blood-memory like a bolted sietch door, locking the truth behind impenetrable grief that not even a thousand Reverend Mothers could crack.",
                        "next": "b3_a03_e22",
                    },
                    {
                        "text": "Touching the deep ancestral seam wakes a surge of shared longing between you both, almost pulling your own composure under before you tear your gaze away into the blinding dry sun.",
                        "next": "b3_a03_e23",
                    },
                    {
                        "text": "Your masterwork leaves no hypnotic residue for Jessica to detect—yet it binds Ghanima's psyche so tightly that only your own living voice speaking Secher Nbiw can ever restore her whole.",
                        "next": "b3_a03_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e15",
        "title": "The Last Touch Before the Silence",
        "prose": (
            "At the shaded bend where Wind Pass opens toward the northern flats and the blazing southern erg, "
            "the hypnotic wall clicks completely shut behind Ghanima's blue-within-blue eyes. Her breath catches "
            "in a jagged sob as she stares at the blood-soaked scrap of green linen clutched in her small fist, "
            "crying your name to the empty rocks. Three paces away in the basalt shadow, every muscle in your "
            "nine-year-old body strains against the cruelty of remaining unseen."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Hold utterly motionless in the rock shadow and let your sister stumble northward toward Tabr alone.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You press your palms flat against burning basalt until her choking footsteps fade beyond the scree; the bond that kept you human snaps cleanly in half, leaving only the southern desert.",
                        "next": "b3_a03_e23",
                    },
                    {
                        "text": "A stray pebble shifts under your heel and Ghanima spins back with wild, desperate hope in her eyes—forcing you to freeze like desert stone until grief drags her north again.",
                        "next": "b3_a03_e24",
                    },
                    {
                        "text": "Inside your chest Chani's quiet memory weeps for both children at once, warning you that whoever walks away from love this cleanly buys power at the price of endless loneliness.",
                        "next": "b3_a03_e17",
                    },
                ],
            },
            {
                "text": "Wait until she rounds the northern boulder, then erase her faint backtracking signs so trackers look only to the sink.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "With brisk strokes of a dry creosote branch you smooth the stone dust around the overhang, leaving a clean desert canvas that directs every rescuing scout away from your southern climb.",
                        "next": "b3_a03_e24",
                    },
                    {
                        "text": "Those extra ninety seconds cost precious cover; dust plumes already rise along the north trail, forcing you to sprint crouched along the low shadow-wall before Stilgar's banners clear the rise.",
                        "next": "b3_a03_e17",
                    },
                    {
                        "text": "Sweeping away your twin's footprints feels eerily prophetic—as though you are already scrubbing human tenderness from the sand to make room for the vast, cold trail ahead.",
                        "next": "b3_a03_e23",
                    },
                ],
            },
            {
                "text": "Whisper a silent Fremen water-blessing after her fleeing silhouette before sealing your stillsuit face-flap tight.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The ancient desert benediction steadies your trembling throat without breaking silence; you give no moisture to the dry air, carrying her tear-streaked image sealed like treasure inside your skull.",
                        "next": "b3_a03_e17",
                    },
                    {
                        "text": "A tear slips past your lashes anyway and disappears instantly into the stillsuit cheek-pad—an un-Fremen waste that shocks your discipline back into hard iron as you turn south.",
                        "next": "b3_a03_e23",
                    },
                    {
                        "text": "Paul's bitter voice echoes briefly across your mind: he too once blessed what he loved before walking blind into the sand, and yet the desert still demanded every ounce of flesh.",
                        "next": "b3_a03_e24",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your inner sight down the branching heat-haze to verify that Ghanima reaches Stilgar alive before you depart.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "A razor-bright flash shows Stilgar catching Ghanima before heatstroke takes her, and beyond that a narrow golden filament twisting straight into the dark rock mouth of forbidden Jacurutu.",
                        "next": "b3_a03_e23",
                    },
                    {
                        "text": "Spice-vision fractures violently around a blind zone near Alia's Temple—reminding you that rival prescience and a hidden hand already cloud the northern roads you are leaving behind.",
                        "next": "b3_a03_e24",
                    },
                    {
                        "text": "The glimpse confirms your sister lives, yet it also flashes a terrible brief mirror of your own future shadow stretching ten times taller than a man across dead green fields.",
                        "next": "b3_a03_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e16",
        "title": "Stilgar's Patrol Finds a Lone Survivor",
        "prose": (
            "From a razor-edged flint spur three hundred meters above the northern throat of Wind Pass, you "
            "watch dust boil beneath running Fremen boots. Naib Stilgar drops to one knee to catch staggering "
            "Ghanima as she collapses weeping with your blood-drenched emerald sleeve pressed against her chest. "
            "Around them Fedaykin troopers raise crysknives toward the sky in raw rage, while high to the "
            "northeast a silver Regency ornithopter banks lazily like a vulture reading the carnage below."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Stay flat behind the flint crest until Stilgar lifts Ghanima onto a litter and heads back to Tabr.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's shoulders bow beneath an old man's sudden heartbreak as he wraps his own cloak around your sister; convinced of your death, he seals the rescue perimeter without sending scouts south.",
                        "next": "b3_a03_e24",
                    },
                    {
                        "text": "Two sharp-eyed Fedaykin trackers linger near the collapsed sand-sink arguing over the depth of the tiger tracks, forcing you to lie motionless under roasting stone for twenty punishing minutes.",
                        "next": "b3_a03_e17",
                    },
                    {
                        "text": "Watching the silver Regency thopter swoop low to film Stilgar's grief confirms Alia will broadcast your funeral across the Imperium by sunset—handing you the purest anonymity alive.",
                        "next": "b3_a03_e18",
                    },
                ],
            },
            {
                "text": "Slip immediately down the southern lee slope while every eye in the pass focuses on Ghanima's rescue.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Using the bright commotion as your screen, you drop swiftly down the shaded gully and gain three clean kilometers of deep dune before the Regency ornithopter pivots south.",
                        "next": "b3_a03_e17",
                    },
                    {
                        "text": "A ribbon of loose scree slides beneath your boots on the steep descent, kicking up a small pale puff that briefly catches the sunlit glint of a distant binocular lens.",
                        "next": "b3_a03_e18",
                    },
                    {
                        "text": "Leaving without watching Stilgar carry her off spares your heart, yet leaves an unanswered question gnawing behind your ribs: how long can one aging Naib hold Tabr against Alia's madness?",
                        "next": "b3_a03_e24",
                    },
                ],
            },
            {
                "text": "Study the flight vector of Alia's silver ornithopter to gauge how swiftly the Baron's court will move on Tabr.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The pilot never lands to offer aid—he merely confirms one child missing and banks hard toward Arrakeen, revealing that Alia plans a lightning political strike against House Corrino before midnight.",
                        "next": "b3_a03_e18",
                    },
                    {
                        "text": "Lingering atop the ridge exposes your silhouette against bright slate just long enough to raise the faint chance the aircraft's tail-camera logged a fleeting desert shadow.",
                        "next": "b3_a03_e24",
                    },
                    {
                        "text": "You read the coming chessboard clearly: with Leto presumed dead, Alia will soon press Ghanima toward a Corrino dynastic snare while Stilgar's divided oath stretches toward its snapping point.",
                        "next": "b3_a03_e17",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Blend your desert cloak against the lichen-streaked flint and read every scout's search vector from dust and wind.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invisible as a horned sand-viper against red stone, you trace every patrol sweep and slide cleanly through the blind corridor between Stilgar's scouts and Alia's hovering air-watcher.",
                        "next": "b3_a03_e24",
                    },
                    {
                        "text": "Even hidden in total desert stillness, you notice how clumsily the younger Tabr troopers read loose gravel—proof that nine years of soft empire have already dulled Fremen eyes.",
                        "next": "b3_a03_e17",
                    },
                    {
                        "text": "A hot southern gust rolls off the erg bearing sharp, unmixed cinnamon—calling you away from Stilgar's weeping troop toward the taboo rock where old Arrakis still hides its teeth.",
                        "next": "b3_a03_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e17",
        "title": "Beyond the Greened Perimeter",
        "prose": (
            '"Where the water-canal ends, the old desert waits like an unpaid creditor." '
            '—From "Fragments of the Cast-Out Sietches." '
            "Two leagues south of Wind Pass, the Imperial boundary pipe breaks off in a crust of alkali salt "
            "and stunted tamarisk bushes. Beyond that brittle green fringe lies open, unwatered erg shimmering "
            "white under an unforgiving noon sun. Alone at nine years old with two literjons, a thumper, and "
            "a milky crysknife, you face the forbidden southern horizon where tribal law curses the very name "
            "of Jacurutu."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Step across the dry salt crust without looking back and set your compass bearing straight for ancient Jacurutu.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The damp smell of Imperial grass vanishes within fifty paces as clean, scouring heat wraps your stillsuit; every ancestral desert instinct wakes razor-sharp along your spine.",
                        "next": "b3_a04_e01",
                    },
                    {
                        "text": "Midday glare beats brutally off bleached dunes far harsher than Tabr's shaded corridors, forcing you to throttle your breath and ration every sip from your catchtube.",
                        "next": "b3_a04_e02",
                    },
                    {
                        "text": "Half-buried beside the last dry pipe lies a freshly shattered moisture gauge—proving clandestine desert raiders have already begun sabotaging Alia's greening project from the south.",
                        "next": "b3_a08_e01",
                    },
                ],
            },
            {
                "text": "Sabotage the perimeter qanat valve before leaving so dry wind reclaims another strip of fragile sand.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You jam basalt wedges into the brass sluice gears and watch precious canal water spill uselessly into an alkali sink; the desert will swallow this outpost before the next moon turns.",
                        "next": "b3_a04_e02",
                    },
                    {
                        "text": "A corroded pressure pin snaps under your heel, venting an alarm-whistle across the empty flats that could draw maintenance patrols out from the northern settlement by sunset.",
                        "next": "b3_a08_e01",
                    },
                    {
                        "text": "Smashing Liet-Kynes's green dream feels strangely liberating—a small rehearsal for the day when your own hands will shatter every water-barrier choking Shai-Hulud across Arrakis.",
                        "next": "b3_a04_e01",
                    },
                ],
            },
            {
                "text": "Pause beneath the last tamarisk root to check Jessica's parting compass and test your water-seals for leaks.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Careful inspection catches a hairline tear near your left heel-pump left by a Laza tiger's claw; patching it with resin now saves half a liter of body water before midnight.",
                        "next": "b3_a08_e01",
                    },
                    {
                        "text": "Turning Jessica's polished compass in your palm exposes a microscopic harmonic tracer beneath the dial glass—confirming your grandmother never gives a gift without a hidden Bene Gesserit string.",
                        "next": "b3_a04_e01",
                    },
                    {
                        "text": "Whether you leave the beacon buried in tamarisk roots or carry it south, you recognize the grim symmetry: Jessica wants you tested in Fondak almost as badly as you need to go there.",
                        "next": "b3_a04_e02",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Taste the shifting spice-dust on your tongue to locate the nearest dry drum-sand corridor toward deep erg.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Old sietch lore guides your nose to a bone-dry wind corridor completely untouched by northern moisture, where wild sandtrout still pulse beneath the crust and Makers still answer a thumper.",
                        "next": "b3_a04_e01",
                    },
                    {
                        "text": "The scent confirms how desperately narrow the surviving worm habitat has grown—a shrinking ring of genuine desert surrounded on all sides by Alia's suffocating green plains.",
                        "next": "b3_a04_e02",
                    },
                    {
                        "text": "Far down the dry trough you catch faint burnt-oil notes mixed with cinnamon: smuggler wing-wash skimming low between Fondak and the Guild landing flats under cover of heat haze.",
                        "next": "b3_a08_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e18",
        "title": "Summoning a Shrinking Shai-Hulud",
        "prose": (
            "On a high ochre slipface twenty kilometers past the last qanat, you drive your plastic thumper "
            "deep into packed grit and release its spring latch. Thump. Thump. Thump. Minutes stretch painfully "
            "longer than Paul's memories promise; when dust finally boils on the southern horizon, the Shai-Hulud "
            "that surges toward you is scarcely two hundred meters long—a stunted, scarred worm driven south "
            "by damp winds, yet still terrible enough to carry a nine-year-old boy across the forbidden waste."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Sprint alongside the roaring ring-segments and sink both maker hooks cleanly beneath a mid-body scale.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Static lightning snaps across your hood as you haul yourself up the sulfur-scented flank; the Maker rolls its tender ring skyward, carrying you swiftly toward Jacurutu's jagged cliffs.",
                        "next": "b3_a04_e02",
                    },
                    {
                        "text": "The shrunken worm thrashes unpredictably in shallow dunes, bruising your knees against crystalline scale-edges before your leverage forces its massive snout onto a steady southern heading.",
                        "next": "b3_a04_e03",
                    },
                    {
                        "text": "Even riding Shai-Hulud reveals ecological tragedy: flaky pale blotches scar the beast's damp-burned rings, silently screaming that within two generations Arrakis will hold no wild worms at all.",
                        "next": "b3_a08_e02",
                    },
                ],
            },
            {
                "text": "Plant your hooks gently near the upper crown so the weakened worm expends less strength over the long run.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The creature responds with surprising steadiness, gliding smoothly over undulating erg crests without burning out early, letting you dismount fresh within sight of Fondak's rock needles.",
                        "next": "b3_a04_e03",
                    },
                    {
                        "text": "Too light a bite lets the worm veer stubbornly westward toward deeper salt flats, costing you an extra hour of blazing sun before you muscle the ring back toward your course.",
                        "next": "b3_a08_e02",
                    },
                    {
                        "text": "Feeling the ancient pulse vibrate up your slender shins awakens a strange, fierce kinship—not a rider conquering a beast, but a future host listening to its living kin.",
                        "next": "b3_a04_e02",
                    },
                ],
            },
            {
                "text": "Let the small Maker swallow the thumper untouched and cross the last dunes on foot to avoid announcing your arrival.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The worm dives silently with your bait while you slip unobserved down a shadowed trough, ensuring Fondak's perimeter watchers spot no towering sand-plume rolling toward their hidden canyon.",
                        "next": "b3_a08_e02",
                    },
                    {
                        "text": "Walking forty kilometers of dry slipface drains half your literjon and blisters your soles inside your desert boots, testing every ounce of water-discipline Chani's memory ever taught you.",
                        "next": "b3_a04_e02",
                    },
                    {
                        "text": "Without the rush of worm-riding, the silent erg stretches endlessly around your small figure—giving the ancestral chorus far too much quiet room to whisper about your sister's lonely room in Tabr.",
                        "next": "b3_a04_e03",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Ride high on the curling cinnamon wake and steer the Maker right to the edge of Jacurutu's forbidden rock shelf.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Balanced like a master Naib despite your nine-year-old frame, you release your hooks at the exact rock break and roll cleanly onto shaded sandstone as Shai-Hulud dives beneath glowing dust.",
                        "next": "b3_a04_e02",
                    },
                    {
                        "text": "The dramatic dismount covers fifty leagues in an afternoon, yet the lingering plume of cinnamon sand draws binoculars instantly from camouflaged crevices high along Fondak's escarpment.",
                        "next": "b3_a04_e03",
                    },
                    {
                        "text": "As the last tremor fades beneath your palms, you sense dormant sandtrout clustering around an unseen moisture pocket beneath the rocks—whispers of the living armor that will soon remake your flesh.",
                        "next": "b3_a08_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e19",
        "title": "Whispers of the Water-Stealers' Curse",
        "prose": (
            "In a wind-scoured salt pan half a day from the southern ridges, your boot strikes the sun-bleached "
            "collar valve of an ancient stillsuit pierced cleanly through the neck ring. Here, generations ago, "
            "the other sietches slaughtered the water-stealers of Jacurutu and struck their name from oral law. "
            "Instantly ten thousand Fremen ancestors roar inside your skull in horror at the cursed ground, while "
            "from the dark rim of blood-memory Baron Harkonnen's ghostly laughter applauds your trespass."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Silence the panicked tribal ghosts firmly and remind them that survival outweighs every ancient taboo.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear, sovereign will presses the clamor back behind calm walls; the ancestral Fremen subside into wary silence, acknowledging that a greater crisis now threatens all desert blood.",
                        "next": "b3_a04_e03",
                    },
                    {
                        "text": "Ancient Naibs hiss curses across your nerves for mocking water-law, giving you a blinding spike of vertigo that forces you to kneel on the salty crust until your vision clears.",
                        "next": "b3_a04_e04",
                    },
                    {
                        "text": "Even as you quell the Fremen chorus, the Baron's phantom purrs admiringly at your ruthlessness—a chilling reminder that breaking taboos cleanly is how monsters begin.",
                        "next": "b3_a08_e03",
                    },
                ],
            },
            {
                "text": "Kneel beside the bleached valve and murmur the old desert water-ritual for the forgotten slain of Jacurutu.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Honoring the dead without shedding wasteful moisture calms the storm inside your mind; even the sternest ancestral voices bow quietly as desert dignity restores your equilibrium.",
                        "next": "b3_a04_e04",
                    },
                    {
                        "text": "A sharp, cynical ancestor mutters that praying over water-thieves will not soften the blades waiting ahead in Fondak's caverns—where Cast-Out Fremen still remember who drove them underground.",
                        "next": "b3_a08_e03",
                    },
                    {
                        "text": "Examining the antique stillsuit fastener reveals fresh scratches beside old rust: someone from the supposedly vanished sietch still patrols this bone-yard regularly to strip lost travelers.",
                        "next": "b3_a04_e03",
                    },
                ],
            },
            {
                "text": "Listen deliberately to the Baron's taunting whisper to measure how he seduced Alia's mind.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Holding the vile voice at strict Mentat distance reveals its simple trick: Baron Vladimir never conquers by brute force—he offers terrified children relief from loneliness in exchange for the steering wheel.",
                        "next": "b3_a08_e03",
                    },
                    {
                        "text": "Leaving the inner latch cracked even a hair invites a flood of gluttonous glee and sadistic memory that leaves you retching dry bile into the chalky salt pan.",
                        "next": "b3_a04_e03",
                    },
                    {
                        "text": "You slam the mental gate shut with trembling sweat, realizing how razor-thin the line stands between studying Alia's disease and inviting it into your own solitary bones.",
                        "next": "b3_a04_e04",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Call forth the calm ancient voice of Harum to stand sentinel between your ego and the Harkonnen shadow.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "An ancient king's measured stillness rises like sun-warmed granite inside your skull, walling off both Fremen panic and Harkonnen venom under a quiet covenant of shared survival.",
                        "next": "b3_a04_e03",
                    },
                    {
                        "text": "Harum's presence steadies the storm, yet demands a terrifying bargain in return: you must cease thinking as one frightened boy and accept becoming a living parliament of millennia.",
                        "next": "b3_a04_e04",
                    },
                    {
                        "text": "With the inner council newly ordered, you rise and stride straight across the cursed bone-field—knowing Alia will never comprehend how you walked through the same furnace unburned.",
                        "next": "b3_a08_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e20",
        "title": "The Mirage Walls of Fondak",
        "prose": (
            "As bruised twilight falls across the southern escarpment, heat-shimmer peels away from a ragged "
            "canyon rim to reveal the smuggler station known on Spacing Guild manifests as Fondak. Camouflaged "
            "cargo baffles and stacked spice drums disguise deeper, older chisel-work carved straight into the "
            "cliff—the legendary hidden rock of Jacurutu itself. High in the dark wind-slots above the scree, "
            "matte-black rifle barrels pivot quietly to track a lone nine-year-old walking out of the dusk."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Walk openly up the gravel ramp with empty hands raised, letting the smugglers' greed spare your throat.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Outlaws who traffic with the Guild know a ransom prize when they see royal stillsuit fittings; the safeties stay locked while hooded sentries scramble down to inspect their strange guest.",
                        "next": "b3_a04_e04",
                    },
                    {
                        "text": "A sharp warning dart ricochets off basalt inches from your boot, and a harsh voice barks in smuggler Galach ordering you face-down in the grit before you reach the cargo screen.",
                        "next": "b3_a04_e05",
                    },
                    {
                        "text": "As you approach the canvas baffles, you notice fresh off-world crate seals stamped from Caladan—confirming Lady Jessica's money quietly subsidizes this very smuggling outpost.",
                        "next": "b3_a08_e04",
                    },
                ],
            },
            {
                "text": "Circle along the dry windtrap ridge above the depot to count guards, exits, and spice stores first.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "From the dark ledges you count twelve armed Cast-Out Fremen, two muffled carryall pads, and an interior shaft plunging deep beneath the smuggler yard into true Jacurutu's water-vaults.",
                        "next": "b3_a04_e05",
                    },
                    {
                        "text": "A trip-wire strung across the upper ventilation chimney chimes softly against your shin-guard, bringing three lean knife-fighters leaping silently across the rock terraces toward your perch.",
                        "next": "b3_a08_e04",
                    },
                    {
                        "text": "Peering down through an unshielded grating, you glimpse raw, unrefined spice essence cooling in glass carboys—vastly stronger than anything brewed for ordinary Fremen orgies.",
                        "next": "b3_a04_e04",
                    },
                ],
            },
            {
                "text": "Hail the shadowed ledges in archaic Cast-Out Chakobsa, claiming sanctuary under ancient desert traveler law.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Startled whispers ripple along the canyon rim at hearing forgotten pre-Tabr dialect from a child's throat; curiosity overrides murder long enough to buy you safe passage inside the baffle.",
                        "next": "b3_a08_e04",
                    },
                    {
                        "text": "A bitter laugh answers from the rocks—reminding you sharply that men cursed as water-stealers for seven generations have little patience left for pious Fremen sanctuary customs.",
                        "next": "b3_a04_e04",
                    },
                    {
                        "text": "Your archaic phrasing jolts the eldest lookout into dropping his hood; his eyes gleam with sudden superstitious fear that the desert has sent Muad'Dib's ghost to collect an ancient debt.",
                        "next": "b3_a04_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e21",
        "title": "Assan Tariq and the Watchers in the Cleft",
        "prose": (
            "Inside the narrow sandstone funnel guarding Fondak's lower gate, four lean Cast-Out Fremen step out "
            "of recessed crevices with Maula rifles and bone-tipped stunners leveled at your sternum. Their "
            "scarred leader, Assan Tariq, reaches forward with rough fingers to tug back your desert hood—and "
            "freezes when the starlight catches your unmistakable blue-within-blue Atreides gaze and Tabr knot. "
            "Behind his stunned troopers, dry canvas snaps in the hot gorge wind."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Name Assan Tariq's lineage calmly and announce that you walked across the erg to find Jacurutu.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Assan Tariq's rifle dips two inches in sheer shock at hearing his forbidden tribe named aloud without curse or spit; he waves his watchers back and escorts you deeper under tight guard.",
                        "next": "b3_a04_e05",
                    },
                    {
                        "text": "The word Jacurutu turns the gorge icy; two troopers snap their safeties off in sudden panic, snarling that anyone who knows their true rock must leave his water in their deathstill.",
                        "next": "b3_a04_e06",
                    },
                    {
                        "text": "Tariq's wary eyes flicker sideways toward an inner door where someone higher up the chain waits—revealing that these fierce desert outcasts no longer answer solely to their own Naib.",
                        "next": "b3_a08_e05",
                    },
                ],
            },
            {
                "text": "Offer your crysknife hilt-first as voluntary pledge so they bring you intact before Muriz and Namri.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Respect for the milky Maker-tooth softens the guards' trigger fingers; Tariq wraps the blade solemnly in his own scarf and leads you downward without binding your wrists.",
                        "next": "b3_a04_e06",
                    },
                    {
                        "text": "A younger smuggler grabs your knife greedily and shoves your shoulder hard against the sandstone wall, jeering that imperial blood bleeds just as wetly as any lost desert peddler.",
                        "next": "b3_a08_e05",
                    },
                    {
                        "text": "Surrendering your steel leaves you outwardly helpless—which is precisely the illusion needed to uncover who inside Fondak really holds the ledger on your survival.",
                        "next": "b3_a04_e05",
                    },
                ],
            },
            {
                "text": "Warn Tariq that Alia's Regency searches the northern dunes and only alliance with you shields Fondak from fire.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mentioning Alia's spies hits a live nerve; Tariq curses the Temple priests under his breath and hustles you swiftly past the cargo locks before any orbital sweep passes overhead.",
                        "next": "b3_a08_e05",
                    },
                    {
                        "text": "Tariq laughs harshly and taps his Maula barrel, replying that Fondak outlived Harkonnens, Corrinos, and Muad'Dib alike—and will scarcely tremble at a nine-year-old fugitive's threats.",
                        "next": "b3_a04_e05",
                    },
                    {
                        "text": "His boast rings subtly hollow; one glance at the fresh spice-bales stacked near the chute tells you Fondak has grown too rich on off-world smugglers to remain truly invisible much longer.",
                        "next": "b3_a04_e06",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Disarm the closest stunner-guard in a blur of prana-bindu motion, then calmly return his weapon unbroken to prove your measure.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Before a single watcher can exhale, the stunner rests reversed in your small hand and slides smoothly back into the stunned man's palm; Tariq whispers a prayer to Shai-Hulud and bows you forward.",
                        "next": "b3_a04_e05",
                    },
                    {
                        "text": "Your lightning display earns instant awe—and instant lethal paranoia; four rifle muzzles lock tightly onto your chest from ten paces back as Tariq realizes a child this fast can kill them all.",
                        "next": "b3_a04_e06",
                    },
                    {
                        "text": "From the dark gallery above the cargo yard, a familiar gruff voice chuckles softly at the textbook Weirding wrist-turn—betraying Gurney Halleck's hidden presence before you even cross the door.",
                        "next": "b3_a08_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e22",
        "title": "Gurney's Shadow Behind the Smuggler Curtain",
        "prose": (
            "In Fondak's oil-scented spice bunker, heavy canvas baffles divide smuggler crates from the carved "
            "stone passages of deeper Jacurutu. As your escorts pause to report, a draft parts the inner curtain "
            "by two hand-spans—revealing an inkvine-scarred jaw, a stubby calloused hand resting on a baliset "
            "neck, and fierce eyes that once taught Paul Atreides how to stay alive. Gurney Halleck is here, "
            "waiting on Lady Jessica's secret commission to judge whether you are human or Abomination."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Quote one of Gurney's own obscure Caladan drinking ballads aloud so he knows his cover is blown.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The curtain snaps aside and Gurney steps into the lamplight with sorrowful amazement across his scarred cheeks—hearing Paul's cherished tavern verse spoken cleanly by a boy who never saw Caladan.",
                        "next": "b3_a04_e06",
                    },
                    {
                        "text": "Gurney's jaw tightens in grim unease rather than warmth; to a veteran schooled by Jessica's warnings, dead memories tumbling from a child's lips sound perilously like Abomination's first sign.",
                        "next": "b3_a04_e07",
                    },
                    {
                        "text": "Namri's sharp eyes flick between you and the scarred troubadour, noticing instantly that Gurney's loyalty to Paul's blood may fracture the moment the spice ordeal turns lethal.",
                        "next": "b3_a08_e06",
                    },
                ],
            },
            {
                "text": "Pretend not to notice Gurney behind the canvas and keep your attention locked solely on Fondak's outlaws.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "By letting Gurney believe he observes unseen, you watch him quietly signal Namri to prepare testing drugs rather than an immediate blade—buying yourself entry to the inner chamber alive.",
                        "next": "b3_a04_e07",
                    },
                    {
                        "text": "Keeping your own counsel leaves Gurney free to accept Jessica's starkest briefing without hearing your voice, stiffening his resolve to kill you at the first tremor of ancestral possession.",
                        "next": "b3_a08_e06",
                    },
                    {
                        "text": "You catch the faint, sad droop of Gurney's shoulders before the baffle settles—proving Duncan was right: even old Atreides lions now hunt in the dark on Bene Gesserit orders.",
                        "next": "b3_a04_e06",
                    },
                ],
            },
            {
                "text": "Demand plainly whether Lady Jessica sent her old warrior-troubadour to protect Paul's son or execute him.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gurney steps forth squarely, refusing to lie to Paul's child: he swears he came to test your soul by Jessica's plea, praying to every saint in heaven that you pass clean.",
                        "next": "b3_a08_e06",
                    },
                    {
                        "text": "Your blunt challenge embarrasses Namri's carefully staged secrecy; the Cast-Out warden barks orders for guards to hustle you toward the subterranean steps before Gurney can finish speaking.",
                        "next": "b3_a04_e06",
                    },
                    {
                        "text": "Seeing honest agony twist Gurney's inkvine scar tells you a crucial truth: Jessica did not tell him everything—she kept silent about her own dread that Alia's sickness runs in all Atreides blood.",
                        "next": "b3_a04_e07",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch your greeting into Duke Leto's quiet command register to steady Gurney's torn conscience without alarming his hosts.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The unmistakable Atreides cadence bypasses Gurney's suspicion and hits thirty years of sworn devotion; his hand drops away from his weapon hilt as he whispers that he will watch Namri's hand closely.",
                        "next": "b3_a04_e06",
                    },
                    {
                        "text": "Gurney recognizes the Bene Gesserit vocal tool instantly and stiffens with wounded pride, warning you sharply never to turn witch-tricks on a man who carried your grandfather's banner.",
                        "next": "b3_a04_e07",
                    },
                    {
                        "text": "Even the brief harmonic note steadies your own nerves—proving you can wield Jessica's own weapon cleanly against her finest servant without surrendering your humanity to manipulation.",
                        "next": "b3_a08_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e23",
        "title": "Namri's Cup and the Scent of Raw Essence",
        "prose": (
            '"No man enters the spice abyss by choice until every gentler corridor has collapsed in fire." '
            '—From "The Preacher\'s Steps, Arrakeen." '
            "Beneath Fondak's false floor, a spiral stair carved by ancient water-stealers descends into air "
            "heavy with raw, violet-blue melange vapor. At the bottom waits lean, cold-eyed Namri beside his "
            "white-bearded father Muriz, holding a blackened clay vessel brimming with concentrated spice "
            "essence—the ordeal designed to shatter Abomination or open the blinding gate of the Golden Path."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Accept Namri's clay vessel with steady nine-year-old hands and inhale the raw blue spice vapor without flinching.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cinnamon fire scorches your lungs before a single drop touches your lips; Muriz exhales in grim reverence while Namri notes with cold surprise that you show none of Alia's craving tremble.",
                        "next": "b3_a04_e07",
                    },
                    {
                        "text": "The raw concentration hits faster than you braced for, sending luminous violet static crackling across your optic nerves while Namri's sharp voice demands whether dead ghosts speak behind your eyes.",
                        "next": "b3_a04_e08",
                    },
                    {
                        "text": "Touching the wet rim reveals an oily metallic undertone beneath pure melange—someone laced this test dose heavily enough to kill an ordinary boy even if his mind holds true.",
                        "next": "b3_a08_e07",
                    },
                ],
            },
            {
                "text": "Question Muriz openly about why proud Cast-Out Fremen now brew Bene Gesserit witch-tests for off-world coin.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Old Muriz bristles at the barb and snaps back that Jacurutu serves only the survival of the desert—revealing a deep ideological crack between the father's tribal pride and Namri's mercenary pact.",
                        "next": "b3_a04_e08",
                    },
                    {
                        "text": "Namri cuts his father off curtly and shoves the cup closer to your mouth, warning that clever political speeches will not spare Paul's heir from the crucible waiting inside.",
                        "next": "b3_a08_e07",
                    },
                    {
                        "text": "Watching Namri's quick, guarded glance up the spiral stair confirms he answers to a hidden directive even Muriz does not wholly know—orders carried straight from Lady Jessica's hand.",
                        "next": "b3_a04_e07",
                    },
                ],
            },
            {
                "text": "Inspect the violet sheen carefully with Mentat precision to measure the exact spice saturation before entering.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "From the viscosity and pungent mineral tang you calculate a threefold spice-trance overdose—lethal to an unguarded mind, yet survivable if you pace your metabolic transmutation by prana-bindu rhythm.",
                        "next": "b3_a08_e07",
                    },
                    {
                        "text": "Your clinical scrutiny unsettles Muriz, who mutters darkly that no true Fremen child gauges melange like an Ixian chemist unless an ancient stranger already steers his tongue.",
                        "next": "b3_a04_e07",
                    },
                    {
                        "text": "Measuring the cup exposes a quiet irony: Jessica meant this poison to detect a Baron inside you, yet its sheer strength is the exact key you need to awaken the Golden Path.",
                        "next": "b3_a04_e08",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Draw your inner ancestral council into rigid formation before the fumes rise so no Baron-echo can ambush the trance.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Paul, Chani, and ancient Harum lock shields around your core consciousness like seasoned Fedaykin forming a hollow square; you step toward the essence cup wholly unafraid of the abyss.",
                        "next": "b3_a04_e07",
                    },
                    {
                        "text": "Summoning that iron discipline drains warmth from your child's voice until your eyes shine eerie and ancient in the torchlight—making Namri's knuckles whiten nervously around his hidden dagger.",
                        "next": "b3_a04_e08",
                    },
                    {
                        "text": "As the blue vapor coils past your brow, you feel the faint distant pulse of Alia struggling against Baron Harkonnen in Arrakeen—two pre-born Atreides caught on opposite sides of the same precipice.",
                        "next": "b3_a08_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a03_e24",
        "title": "Across the Forbidden Moisture Seal",
        "prose": (
            "With a heavy hydraulic sigh, the ancient plastic moisture-seal of true Jacurutu closes behind your "
            "shoulders, severing the last whisper of dry erg wind. In the vaulted darkness ahead wait Namri's "
            "spice-trance cells, Sabiha's cautious eyes, and the living sandtrout waiting in the deep rock; "
            "far to the north in Sietch Tabr, Ghanima lies locked in true bereavement while Alia's Baron-haunted "
            "Regency tightens around Stilgar's aching loyalty. You take one calm breath and step forward."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Embrace the dark descent wholeheartedly, accepting whatever transformation the Golden Path requires of your flesh.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The cold rock air settles over your skin like an unmade promise; you release the last hope of an ordinary boyhood and walk calmly toward the furnace that will remake Arrakis.",
                        "next": "b3_a04_e08",
                    },
                    {
                        "text": "A sudden tremor ripples through your nine-year-old chest—mortal terror flaring one last bright time before iron necessity seals it beneath three and a half millennia of coming silence.",
                        "next": "b3_a04_e01",
                    },
                    {
                        "text": "Far away in Tabr's dim halls, Stilgar sharpens his crysknife beside Ghanima's weeping bed—unaware that the dead boy he mourns has just crossed the point of no return.",
                        "next": "b3_a08_e08",
                    },
                ],
            },
            {
                "text": "Vow silently to endure Jacurutu's ordeal without surrendering the mortal love that binds you to Ghanima.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Holding your sister's remembered laugh close beneath the stone arch keeps your voice unmistakably human as Namri's lamps flare ahead, anchoring your sanity against the coming spice storm.",
                        "next": "b3_a04_e01",
                    },
                    {
                        "text": "Ancestral elders whisper sternly that clinging to tenderness will only double the agony once the desert demands your human skin—yet you refuse to drop the compass of your heart.",
                        "next": "b3_a08_e08",
                    },
                    {
                        "text": "At the end of the lamp-lit tunnel stands a young Fremen woman carrying a tray of water-cups, reminding you softly that even inside forbidden Jacurutu human mercy has not wholly died.",
                        "next": "b3_a04_e08",
                    },
                ],
            },
            {
                "text": "Map every lock, air-shaft, and guard cadence inside the seal so Jacurutu becomes your forge rather than your tomb.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Within twenty paces you know the airflow direction, the thickness of the moisture lock, and the blind turns behind Namri's guard post; your captors have unknowingly admitted a lion into their den.",
                        "next": "b3_a08_e08",
                    },
                    {
                        "text": "Namri catches your scanning eyes along the ceiling vents and smiles without warmth, doubling the watch outside your chamber before bolting the heavy bronze bar across the frame.",
                        "next": "b3_a04_e08",
                    },
                    {
                        "text": "Behind the bolted door you hear Gurney's distant baliset strike a single minor chord—a quiet signal that Jessica's watchers will judge everything you endure here, though none can save you.",
                        "next": "b3_a04_e01",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Pierce the blinding spice haze ahead to align your ordeal in Jacurutu with the storm breaking over Tabr.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Two tangled futures snap into crystalline focus: Duncan's desperate provocation driving Stilgar into rebellion in the north, and your own terrible metamorphosis rising from these stones to answer it.",
                        "next": "b3_a04_e08",
                    },
                    {
                        "text": "Oracular glare nearly drops you to one knee against the damp wall as millions of extinct human worlds flicker at the edge of vision—demanding you walk forward regardless of the cost.",
                        "next": "b3_a04_e01",
                    },
                    {
                        "text": "Even through the blazing sight you perceive one blessed shadow where prescience fails—the faint promise that if you survive this dark chamber, humanity may one day escape every oracle's cage.",
                        "next": "b3_a08_e08",
                    },
                ],
            },
        ],
    },
]
