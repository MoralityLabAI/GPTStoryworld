"""Book I (Dune) — Arc 05: Sietch Tabr, Water of Life, Pre-Born Alia & Sandrider Trials.

24 bespoke SweepWeave 0.1.9 encounters (b1_a05_e01 .. b1_a05_e24).
"""

from __future__ import annotations

ARC_SPECS: list[dict] = [
    {
        "id": "b1_a05_e01",
        "title": "The Moisture Seals of Tabr",
        "prose": (
            '"A man\'s flesh is his own; the water belongs to the tribe." — From the Manual of Muad\'Dib. '
            "Five weighted plas-seals groan shut behind Stilgar's returning troop, locking out the scouring night wind of the northern bled. "
            "Inside Sietch Tabr, the air strikes Paul with a dense, living warmth: roasted melange coffee, oiled stillsuit leather, recycled breath, and the humid musk of ten thousand desert people sealed inside hollowed stone. "
            "Glowglobes drift down vaulted corridors where children stare in fierce silence at the pale off-worlders."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Keep your stillsuit face-flap tightly sealed until Stilgar gives the indoor water-discipline sign.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar notices your sealed cheek-valve before his own men unfasten theirs, nodding once in quiet approval as Chani lets a fierce, approving smile flicker beneath her hood.",
                        "next": "b1_a05_e09",
                    },
                    {
                        "text": "Several young guards mutter that an off-world duke mimics desert habit like a trained parrot, forcing Stilgar to silence their mockery with a sharp tap of his crysknife.",
                        "next": "b1_a05_e10",
                    },
                    {
                        "text": "Your strict stillness reassures the elders that you honor Tabr's moisture laws, yet Chani quietly senses you are already measuring the sietch's hidden exits like a garrison commander.",
                        "next": "b1_a05_e11",
                    },
                ],
            },
            {
                "text": "Unclasp your hood openly to let the gathered tribespeople study an Atreides heir.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A sharp intake of breath sweeps the torchlit gallery as women whisper the Lisan al-Gaib prophecies, while Stilgar steadies his grip on your shoulder with solemn gravity.",
                        "next": "b1_a05_e10",
                    },
                    {
                        "text": "Two water-masters hiss at the uncovered skin releasing precious vapor into the entry lock, reminding you harshly that noble rank buys no moisture beneath Tabr's basalt roof.",
                        "next": "b1_a05_e11",
                    },
                    {
                        "text": "The crowd sees the mythic off-world prophet their legends promised, though Stilgar privately worries your theatrical poise will turn hardened desert fighters into unthinking zealots.",
                        "next": "b1_a05_e09",
                    },
                ],
            },
            {
                "text": "Inspect the condensation ribs along the basalt walls to map Tabr's hidden ventilation.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani catches your eye following the brass dew-channels overhead and murmurs that Liet-Kynes taught Tabr's artisans to harvest every sighed breath for the buried reservoirs below.",
                        "next": "b1_a05_e11",
                    },
                    {
                        "text": "A sentry blocks your sightline toward the upper windtrap ducts, warning that no outsider inspects Sietch Tabr's breathing shafts before earning water-bond standing among the tribe.",
                        "next": "b1_a05_e09",
                    },
                    {
                        "text": "Stilgar praises your respect for desert craft, never guessing your Mentat mind has just computed the exact population and water endurance of his entire subterranean fortress.",
                        "next": "b1_a05_e10",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Check the outer seal gaskets for dry silt and bleed your catchpocket clean.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your gloved fingers clear a grain of quartz from the third rubber lip before the door locks, drawing low murmurs of astonished respect from Stilgar's veteran lock-wardens.",
                        "next": "b1_a05_e09",
                    },
                    {
                        "text": "The chief seal-tender bristles at a boy correcting his lock maintenance, snatching the scraping horn from your palm even as he secretly tightens the faulty latch afterward.",
                        "next": "b1_a05_e10",
                    },
                    {
                        "text": "Tabr's watchers accept your desert instinct as prophecy fulfilled, blinding themselves to how much of your precision came from Caladan engineering manuals rather than Fremen birthright.",
                        "next": "b1_a05_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e02",
        "title": "Rings of Jamis's Water",
        "prose": (
            "In the quiet hush of the great assembly cavern, Stilgar extends a thong strung with stamped metal water rings—thirty-three liters and seven drams reclaimed from Jamis at the deathstill. "
            "Harah stands beside a carved rock pillar, her dark eyes dry and watchful while her two small boys press silently against her robe. "
            "Every warrior in Sietch Tabr weighs how the killer of Jamis will bear both his enemy's measured water and the living duty bound to his hearth."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Accept the water rings solemnly and return half immediately to Harah's household ledger.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Harah's stiff shoulders soften by a fraction as she accepts the stamped alloy rings, and Stilgar proclaims aloud that Usul honors both the dead and the living.",
                        "next": "b1_a05_e10",
                    },
                    {
                        "text": "Old warriors grumble that giving back won water softens the bitter clarity of the tahaddi rite, warning that mercy on Arrakis can invite ten fresh challengers.",
                        "next": "b1_a05_e11",
                    },
                    {
                        "text": "The cavern praises your generosity toward Jamis's widow, while Lady Jessica quietly notes that you just purchased Harah's fierce loyalty for less than a barrel of water.",
                        "next": "b1_a05_e12",
                    },
                ],
            },
            {
                "text": "Bind all thirty-three liters to your own belt to signal unyielding Fremen authority.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The metal rings chime coldly against your stillsuit waist, and the younger duelists step back a pace, recognizing a victor who will not apologize for survival.",
                        "next": "b1_a05_e11",
                    },
                    {
                        "text": "Harah lifts her chin with bitter pride, reminding the council that a victor who hoards every drop still owes roof, food, and protection to Jamis's sons.",
                        "next": "b1_a05_e12",
                    },
                    {
                        "text": "Stilgar approves your rigid obedience to desert custom, yet Jessica catches the cold tightening around your mouth and wonders how quickly Arrakis is hardening her son.",
                        "next": "b1_a05_e10",
                    },
                ],
            },
            {
                "text": "Dedicate the rings to Tabr's communal cisterns in memory of Jamis's blade craft.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Water-counters strike their bronze bowls in chorus as Jamis's measure joins the tribe's deep pool, turning private bloodshed into a shared pledge for Dune's distant greenery.",
                        "next": "b1_a05_e12",
                    },
                    {
                        "text": "A cousin of Jamis sneers that only a rich off-worlder throws away thirty liters for applause, muttering that hunger teaches thrift faster than noble speeches ever will.",
                        "next": "b1_a05_e10",
                    },
                    {
                        "text": "The tribe hails your devotion to the common pool, though Stilgar realizes with quiet unease that placing yourself above personal water ownership already lifts you above every Naib.",
                        "next": "b1_a05_e11",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Place the rings cleanly into Harah's palm without a tremor of lingering guilt.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your prana-bindu calm erases every flicker of hesitation; Harah meets your steady eyes and swears aloud that Jamis died cleanly to a greater master of the knife.",
                        "next": "b1_a05_e10",
                    },
                    {
                        "text": "Stilgar frowns at the uncanny stillness in your hands, uneasy that a youth so young can hold the metal weight of a killed friend without shaking.",
                        "next": "b1_a05_e11",
                    },
                    {
                        "text": "Jessica recognizes the Bene Gesserit nerve-mastery concealing your grief, grieving privately that your composure lets the tribe imagine you as something colder than a mourning boy.",
                        "next": "b1_a05_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e03",
        "title": "The Secret Name: Usul",
        "prose": (
            "Beneath the low basalt vault of the Naibs' hearth, Stilgar draws Paul forward into the circle of bearded troop leaders and presses a dry thumb to the boy's brow. "
            "\"Among us inside the rock, your secret name shall be Usul,\" Stilgar declares, his voice echoing like falling gravel. "
            "\"The strength of the base of the pillar.\" "
            "He steps back, blue-within-blue eyes glinting in the amber glowglobe light, waiting for Paul to claim his open manhood name before the sietch."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Bow your head in silence and receive Usul as a pledge to Tabr's pillar.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's weathered hand clasps the back of your neck in fierce brotherhood, while Chani whispers your new hearth-name softly so it binds into Tabr's living air.",
                        "next": "b1_a05_e11",
                    },
                    {
                        "text": "An elder Naib mutters that a pillar's base must endure grinding weight without cracking, challenging whether a Duke's son truly knows how to serve beneath another's roof.",
                        "next": "b1_a05_e12",
                    },
                    {
                        "text": "Stilgar believes he has adopted a loyal ward into his sietch, missing how your quiet humility already bends the council's eyes toward you instead of their Naib.",
                        "next": "b1_a05_e13",
                    },
                ],
            },
            {
                "text": "Ask Stilgar whether the base of the pillar endures to hold the roof or raise it.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A ripple of sharp laughter breaks the council's tension, and Stilgar admits that a stone which never learns to bear weight can never lift a sietch skyward.",
                        "next": "b1_a05_e12",
                    },
                    {
                        "text": "Several gray-bearded fighters bristle at an initiate trading riddles with their Naib, reminding you that Tabr honors swift obedience above clever Caladan court-talk.",
                        "next": "b1_a05_e13",
                    },
                    {
                        "text": "Chani watches the startled gleam in Stilgar's eyes and realizes you are gently teaching the Naib to imagine a future far larger than a hidden cave.",
                        "next": "b1_a05_e11",
                    },
                ],
            },
            {
                "text": "Swear your father's Atreides oath beside the Fremen rite so neither lineage vanishes.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear baritone carries Duke Leto's cadence through the stone hall, winning grave nods from warriors who prize fierce fidelity to a slain father's blood.",
                        "next": "b1_a05_e13",
                    },
                    {
                        "text": "Stilgar warns sharply that off-world titles mean nothing where sand buries every banner, urging you to shed House Atreides before its pride gets your troop killed.",
                        "next": "b1_a05_e11",
                    },
                    {
                        "text": "The fighters respect your loyalty to a dead Duke, yet Chani hears the subtle boundary you just drew between the boy who loves Tabr and the heir who commands it.",
                        "next": "b1_a05_e12",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Touch the carved cavern pillar and swear to guard Tabr's moisture as your own.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every veteran in the vault echoes the ancient hearth-vow in unison, sealing Usul into Tabr's brotherhood with the rough solemnity reserved for native-born sandrunners.",
                        "next": "b1_a05_e11",
                    },
                    {
                        "text": "One scarred scout tests your grip against the basalt edge, warning that oaths spoken in warm caverns are weighed only when the stillsuit fails in high noon.",
                        "next": "b1_a05_e12",
                    },
                    {
                        "text": "Stilgar smiles beneath his beard thinking the desert has wholly claimed you, unaware that you have simultaneously bound the fiercest sietch on Arrakis to House Atreides.",
                        "next": "b1_a05_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e04",
        "title": "Shadow in the Second Moon",
        "prose": (
            '"Muad\'Dib is wise in the ways of the desert. Muad\'Dib creates his own water." — Sayings of Muad\'Dib. '
            "Paul looks across the ring of blue-eyed warriors and remembers the small leaping creature whose silhouette rides the second moon overhead. "
            "\"How do you call among you the little mouse, the mouse that jumps?\" he asks. "
            "\"We call that one Muad'Dib,\" Stilgar answers, and an electric hush floods the chamber as Paul claims the name—suddenly feeling the weight of a hundred million voices waiting behind the syllables."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Embrace Muad'Dib humbly as a small survivor who hides from hawks and sun.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani laughs softly, delighting in a prince who chooses a desert mouse over a lion, and the tense reverence in the room warms into affectionate belonging.",
                        "next": "b1_a05_e12",
                    },
                    {
                        "text": "Stilgar shakes his head gravely, telling you that humility cannot diminish the omen: the desert mouse instructs the wise, and already the women chant your title.",
                        "next": "b1_a05_e13",
                    },
                    {
                        "text": "Your modest tone softens Chani's fear of prophecy, yet even as you smile, prescient echoes show green banners bearing the silhouette of that tiny mouse across burning stars.",
                        "next": "b1_a05_e14",
                    },
                ],
            },
            {
                "text": "Name yourself Paul-Muad'Dib so the Fremen hear both desert legend and ducal blood.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The double name rolls through Tabr like distant thunder; Stilgar salutes with raised crysknife as warriors chant the paired syllables that unite Dune with the Imperium.",
                        "next": "b1_a05_e13",
                    },
                    {
                        "text": "Chani's brow tightens at the imperial flourish, whispering afterward that Paul belongs to the off-world past while Muad'Dib must survive the living sand beside her.",
                        "next": "b1_a05_e14",
                    },
                    {
                        "text": "Stilgar welcomes the fusion of two worlds as strategic strength, never imagining how swiftly the paired name will become a battle cry no Naib can restrain.",
                        "next": "b1_a05_e12",
                    },
                ],
            },
            {
                "text": "Warn the council sharply that names are only breath and never substitute for discipline.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The older Fedaykin-to-be nod grimly at your cool realism, recognizing a strategist who measures water, knives, and ambush angles rather than basking in blind adoration.",
                        "next": "b1_a05_e14",
                    },
                    {
                        "text": "A Sayyadina murmurs bitterly from the doorway that only the promised Mahdi would deny his own omen, turning your very skepticism into fresh proof of prophecy.",
                        "next": "b1_a05_e12",
                    },
                    {
                        "text": "Chani admires your refusal to play a god, yet Stilgar quietly confides to his lieutenants that such restraint marks the wisest war-leader since Liet-Kynes.",
                        "next": "b1_a05_e13",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Listen beneath the echoing syllables for the timeline where the Jihad stays chained.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For a dizzying instant the future branches cleanly; you catch one narrow thread of restraint and temper your cadence so the chamber stills instead of roaring.",
                        "next": "b1_a05_e12",
                    },
                    {
                        "text": "The vision recoils like hot iron across your temples, showing billions dead regardless of your caution until Chani grips your wrist to steady your swaying stance.",
                        "next": "b1_a05_e13",
                    },
                    {
                        "text": "Your haunted gaze convinces Stilgar that Shai-Hulud himself spoke through your silence, deepening the exact messianic awe you were trying desperately to defuse.",
                        "next": "b1_a05_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e05",
        "title": "Windtraps and the Qanat Ledger",
        "prose": (
            "Chani guides Paul down a cool, spice-scented rock stair behind locked bronze grilles to Sietch Tabr's hidden heart: a dark subterranean cistern holding millions of decaliters of cold, crystal water. "
            "Above them, windtraps hum softly as desert air yields invisible moisture into stone troughs. "
            "\"My father, Liet, taught us to measure every drop against three hundred years of patience,\" Chani says quietly, lifting a glowglobe over the black mirror. "
            "\"One careless war could drink this lake dry.\""
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Swear solemnly to protect Liet-Kynes's planetary greening plan above every feudal House vendetta.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani lowers the glowglobe until the dark water reflects both your faces, breathing a fierce quiet promise that her father's dream has finally found a guardian.",
                        "next": "b1_a05_e13",
                    },
                    {
                        "text": "She warns you candidly that Harkonnen ornithopters still scour the northern erg, and no tree can sprout until the off-world oppressors bleed out of Arrakis.",
                        "next": "b1_a05_e14",
                    },
                    {
                        "text": "Your vow binds Chani's heart to your cause, even as a sudden ecological chill tells you that drowning the dunes in water will one day kill the sandworms.",
                        "next": "b1_a05_e15",
                    },
                ],
            },
            {
                "text": "Calculate how swiftly Harkonnen destruction could liberate the water caches for open canals.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your rapid Mentat breakdown of orbital weather satellites and Guild bribes astonishes Chani, turning three centuries of patient toil into a daring single-generation conquest.",
                        "next": "b1_a05_e14",
                    },
                    {
                        "text": "Chani pulls back beside the bronze rail, uneasy that you treat her father's sacred ecological balance like a military supply depot awaiting an emperor's requisition.",
                        "next": "b1_a05_e15",
                    },
                    {
                        "text": "Stilgar later hears your water projections and glows with pride, unaware that hastening the greening will shatter the ancient desert austerity that made Fremen invincible.",
                        "next": "b1_a05_e13",
                    },
                ],
            },
            {
                "text": "Question whether turning Dune green will destroy the sandtrout and the spice itself.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani stares into the black reservoir with startled respect, admitting that Liet always insisted a true desert must remain alive beside every planted southern oasis.",
                        "next": "b1_a05_e15",
                    },
                    {
                        "text": "She bristles at what sounds like off-world fear for melange profits, reminding you that Fremen would gladly starve the Landsraad to hear rain strike rock.",
                        "next": "b1_a05_e13",
                    },
                    {
                        "text": "Your question plants a subtle riddle in Stilgar's council: whoever controls both the water and the worm-cycle holds the Spacing Guild's throat in one closed fist.",
                        "next": "b1_a05_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e06",
        "title": "Old Ramallo's Dying Call",
        "prose": (
            "In a stifling inner sanctum thick with burned spice-wax, Reverend Mother Ramallo sits shrunken to bone and dry parchment, her white-veiled eyes blind yet piercing. "
            "She beckons Lady Jessica close, gripping Jessica's wrist with talon-light fingers that tremble with approaching death. "
            "\"You are Bene Gesserit, and I have waited too long to pass the lives within me,\" Ramallo rasps, before her gnarled hand pauses inches above Jessica's waist. "
            "\"Wait—something unspoken breathes beneath your sash, Sayyadina.\""
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Urge Jessica to conceal the pregnancy so Tabr accepts her as Reverend Mother tonight.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica steels her breathing with fierce Atreides resolve, accepting survival for you both at any hidden price while Ramallo seals the sanctuary curtains for the rite.",
                        "next": "b1_a05_e14",
                    },
                    {
                        "text": "Jessica whispers furiously that the Sisterhood's oldest taboo forbids exposing an unborn child to the spice agony, accusing you of gambling your sister's sanity for shelter.",
                        "next": "b1_a05_e15",
                    },
                    {
                        "text": "Ramallo pretends not to hear the secret heartbeat inside Jessica's womb, desperate to unload ten millennia of stranded ancestral voices before death scatters them forever.",
                        "next": "b1_a05_e16",
                    },
                ],
            },
            {
                "text": "Confess the unborn child openly to Ramallo and ask for a delay until birth.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica's face floods with quiet gratitude at your honesty, though Ramallo coughs thinly and warns that her dying breath will not wait seven moons for a birth.",
                        "next": "b1_a05_e15",
                    },
                    {
                        "text": "The aged Reverend Mother refuses outright, declaring that Sietch Tabr cannot ride south without a living Reverend Mother to bless its water and hold its ancestral past.",
                        "next": "b1_a05_e16",
                    },
                    {
                        "text": "Even as you speak of mercy, Jessica feels the unborn girl stir with eerie attentiveness, as though some threshold inside the dark had already leaned open to listen.",
                        "next": "b1_a05_e14",
                    },
                ],
            },
            {
                "text": "Challenge the Missionaria Protectiva legend directly and refuse the Sisterhood's ancient trap.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica marvels at your clarity, admitting that Wallach IX planted these Fremen prophecies as an emergency bolt-hole never meant to birth a desert messiah.",
                        "next": "b1_a05_e16",
                    },
                    {
                        "text": "Ramallo strikes her staff sharply against the stone, warning that rejecting Tabr's sacred office tonight leaves both Atreides fugitives unprotected against the tribe's knife-law.",
                        "next": "b1_a05_e14",
                    },
                    {
                        "text": "Your defiance thrills Jessica's rebel heart, yet both of you know Stilgar's warriors wait beyond the hangings expecting a Reverend Mother—not a philosophical debate.",
                        "next": "b1_a05_e15",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Steady Jessica's pulse and trace the ancestral cadence trembling in Ramallo's breath.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your tuned stillness harmonizes Jessica's nerves before the ordeal; Ramallo gasps in awe, recognizing the shadowed resonance of a male mind brushing the forbidden ancestral veil.",
                        "next": "b1_a05_e14",
                    },
                    {
                        "text": "A cold gust of nameless voices whips back from Ramallo's touch, making Jessica wrench your hand away before the ancient swarm can drag you down alongside her.",
                        "next": "b1_a05_e15",
                    },
                    {
                        "text": "Across the blood-barrier of Jessica's body, your unborn sister catches the echo of your voice and imprints your cadence before she has ever drawn desert air.",
                        "next": "b1_a05_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e07",
        "title": "The Coffee Service of Harah",
        "prose": (
            "Behind heavy woven hangings scented with cinnamon and dried sage, Harah kneels over a low brass brazier, decanting dark spice-coffee from a long-beaked ibrik into tiny stoneware cups. "
            "Jamis's inheritance makes her Paul's servant or wife for one year under Fremen custom, yet her gaze holds zero servility. "
            "Chani sits cross-legged near the entrance curtain, sharpening a bone needle while watching closely to see how an off-world lord handles desert pride inside four walls."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Accept Harah strictly as a respected sister of your hearth, never as property.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Harah's stern mouth tilts into genuine warmth as she serves you first by hearth honor, while Chani lowers her bone needle with unmistakable relief shining in her eyes.",
                        "next": "b1_a05_e15",
                    },
                    {
                        "text": "Harah snaps back proudly that she needs no off-world pity, insisting she knows her full worth as a Fremen woman and will hold you strictly to sietch duty.",
                        "next": "b1_a05_e16",
                    },
                    {
                        "text": "Chani cherishes your gentleness inside the curtained alcove, though Lady Jessica quietly observes that refusing a customary tribal marriage subtly sets you apart from ordinary Fremen.",
                        "next": "b1_a05_e09",
                    },
                ],
            },
            {
                "text": "Drink the bitter coffee without flinching and ask Harah to teach you Tabr's hearth laws.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pleased to command a pupil who listens, Harah lays out the intricate web of blood-bonds, water shares, and family feuds governing every cave from Tabr to the erg.",
                        "next": "b1_a05_e16",
                    },
                    {
                        "text": "Chani teases that you interrogate a coffee-pourer like an Imperial census clerk, laughing when Harah immediately quizzes you on three moisture penalties you still got wrong.",
                        "next": "b1_a05_e09",
                    },
                    {
                        "text": "Harah thinks she is domesticating a lonely boy into Fremen manners, never guessing your Mentat memory is archiving every clan rivalry for future unification across Arrakis.",
                        "next": "b1_a05_e15",
                    },
                ],
            },
            {
                "text": "Invite Lady Jessica into the hearth circle so Bene Gesserit counsel tempers tribal custom.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica enters with effortless stillness, praising Harah's coffee roast in flawless Chakobsa and weaving an immediate alliance between your mother's sharp wisdom and Tabr's women.",
                        "next": "b1_a05_e09",
                    },
                    {
                        "text": "Chani stiffens subtly as Jessica's keen gaze measures every gesture in the room, reminding you quietly afterward that a Reverend Mother rarely lets a son choose his own heart.",
                        "next": "b1_a05_e15",
                    },
                    {
                        "text": "Harah serves the off-world noblewoman with flawless desert courtesy while privately whispering to Chani that the pale Sayyadina watches Tabr like a hawk eyeing nesting doves.",
                        "next": "b1_a05_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e08",
        "title": "Drowning the Stunted Maker",
        "prose": (
            "Below Tabr's spice-mill caverns, stone walls sweat cold condensation beside a sunken trough filled with precious clear water. "
            "Six veiled attendants guide a nine-meter stunted sandworm—caught young in the deep erg—into the basin. "
            "With an agonized, metallic hiss, the Maker convulses against the drowning liquid, vomiting a luminous blue-violet bile into a raised silver chalice. "
            "The air reeks of ozone and concentrated cinnamon as Jessica steps forward to inspect the raw Water of Life."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Study the drowning worm's lethal violet chemistry closely to prepare Jessica's metabolic defenses.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica inhales the sharp cinnamon vapor beside you, noting its violent alkaline spectrum and narrowing her eyes in fierce concentration as she maps her cellular counter-catalyst.",
                        "next": "b1_a05_e16",
                    },
                    {
                        "text": "Chani tugs your sleeve back from the silver rim, warning sharply that even inhaling the un-changed mist can blister the lungs of an untried novice.",
                        "next": "b1_a05_e09",
                    },
                    {
                        "text": "Watching the drowning worm spasm reveals a terrifying biological truth to your mind: water, spice, sandtrout, and Maker are one interlocking creature waiting to be broken or harnessed.",
                        "next": "b1_a05_e10",
                    },
                ],
            },
            {
                "text": "Question why the tribe tortures a sacred Maker to feed a single night's ritual.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani answers softly that Shai-Hulud gives both death and enlightenment, and only by paying water to take the bile does the sietch remember its sacred debt.",
                        "next": "b1_a05_e09",
                    },
                    {
                        "text": "The eldest water-bearer glares through the violet haze, declaring that an outsider who has never ridden a Maker has no standing to judge the mysteries of tau.",
                        "next": "b1_a05_e10",
                    },
                    {
                        "text": "Jessica murmurs in private Chakobsa that the Sisterhood once used Rossak drug for the same agony—confirming that Dune's holiest mystery is also its deadliest weapon.",
                        "next": "b1_a05_e16",
                    },
                ],
            },
            {
                "text": "Stand silently beside Jessica as a witness so she enters the ordeal anchored in love.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica touches your elbow for a single heartbeat, drawing mortal courage from her son's warmth before turning her calm gaze toward the glowing silver vessel.",
                        "next": "b1_a05_e10",
                    },
                    {
                        "text": "Two Sayyadina step cleanly between you and your mother, reciting the ancient exclusion verse that no male may linger near the chalice of the dying Maker.",
                        "next": "b1_a05_e16",
                    },
                    {
                        "text": "Chani observes your quiet devotion to Jessica with tenderness, yet privately fears how deeply a mother's sacrifice can shackle a son to Bene Gesserit designs.",
                        "next": "b1_a05_e09",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Sense the deep ancestral resonance humming inside the blue-violet bile.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A dizzying chord vibrates behind your sternum as the bile flashes—telling you without words that this poison opens not only female memory, but the dark male chasm too.",
                        "next": "b1_a05_e16",
                    },
                    {
                        "text": "Jessica feels your sudden shiver and grips your wrist in silent terror, warning you never to touch the raw blue liquid that kills every man who dares drink.",
                        "next": "b1_a05_e09",
                    },
                    {
                        "text": "Chani mistakes your pale awe for reverent fear of Shai-Hulud, unaware that you just glimpsed the terrible future afternoon when you will drink this very poison yourself.",
                        "next": "b1_a05_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e09",
        "title": "The Bitter Draft",
        "prose": (
            '"The Water of Life is the bile of the newborn Makers, drowned in water; it is the poison that gives awareness." — Arrakis Awakening. '
            "Torchlight trembles across hundreds of hooded Fremen swaying inside Tabr's great cavern. "
            "Lady Jessica kneels before dying Ramallo, takes the cold silver goblet in steady hands, and drinks. "
            "Instantly the concentrated melange-bile detonates along her nerves like liquid needles and molten copper; her throat locks, her pupils blow wide, and the tribe holds its collective breath waiting for either a Reverend Mother or a corpse."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Hold back the panicking guards so Jessica's prana-bindu trance remains completely undisturbed.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You step smoothly across the stone threshold with raised palm; Stilgar halts his attendants at once, granting Jessica the knife-edge silence required to outrace cellular death.",
                        "next": "b1_a05_e17",
                    },
                    {
                        "text": "A zealous Sayyadina shoves against your shoulder, crying that if the off-worlder lacks true grace she must die cleanly without a son's interference.",
                        "next": "b1_a05_e18",
                    },
                    {
                        "text": "Your rigid restraint protects Jessica's body, yet as sweat beads across her brow, a faint second tremor pulses beneath her robe where unborn Alia wakes in screaming light.",
                        "next": "b1_a05_e19",
                    },
                ],
            },
            {
                "text": "Speak the Litany Against Fear in a low, steady murmur toward Jessica's kneeling form.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The familiar cadence cuts through the choking cinnamon roar; Jessica's rigid fingers unclench by a hair as she turns directly into the blazing poison instead of fleeing it.",
                        "next": "b1_a05_e18",
                    },
                    {
                        "text": "Old Ramallo hisses weakly through cracked, parchment lips that Bene Gesserit school-prayers mean nothing against Shai-Hulud's burning bile, demanding absolute silence from the swaying circle.",
                        "next": "b1_a05_e19",
                    },
                    {
                        "text": "Jessica anchors herself to your voice, never realizing that the unborn infant inside her also memorizes every syllable of the Litany with terrifying adult comprehension.",
                        "next": "b1_a05_e17",
                    },
                ],
            },
            {
                "text": "Observe the crowd's mounting ecstasy to read who doubts Jessica and who kneels in awe.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "While the cavern sways in hypnotic chanting, you catalog every rival Naib's stance and every Sayyadina's whisper, charting the exact fractures of power inside Tabr.",
                        "next": "b1_a05_e19",
                    },
                    {
                        "text": "Chani catches your cool, calculating stare while your own mother writhes on the stone, frowning deeply at the cold detachment rising beneath your boyish face.",
                        "next": "b1_a05_e17",
                    },
                    {
                        "text": "Even as Jessica conquers the first wave of agony, you realize the tribe no longer watches a grieving mother—they watch the living fuse of a religious storm.",
                        "next": "b1_a05_e18",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Match Jessica's exact prana-bindu breath cadence from three paces away to steady her pulse.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your measured breathing sets an unspoken metronome across the hush; Jessica locks onto the rhythm and turns the burning bile inward with surgical metabolic grace.",
                        "next": "b1_a05_e17",
                    },
                    {
                        "text": "The sheer sympathetic strain leaves your own lungs aching with phantom fire as Jessica battles the toxin, forcing Chani to brace your shoulders before you stumble.",
                        "next": "b1_a05_e18",
                    },
                    {
                        "text": "Stilgar watches mother and son breathe as one organism through lethal poison, privately concluding that these off-worlders wield sorcery far older than any imperial academy.",
                        "next": "b1_a05_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e10",
        "title": "Molecular Transmutation",
        "prose": (
            "Inside the crimson dark of her own bloodstream, Lady Jessica shrinks her consciousness down to the dancing geometry of molecules. "
            "The raw Water of Life strikes like jagged shards of glass—far wilder than the refined poisons of Wallach IX—tearing toward heart and brain. "
            "Sweat pours down her rigid cheeks in the silent cavern while Paul watches every micro-spasm of her throat, knowing a single misread carbon bond means instant death for mother and unborn child alike."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Trust Jessica's Bene Gesserit nerve-mastery completely and signal Stilgar to prepare the communal urn.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar raises the ceremonial bronze bowl on your quiet nod; seconds later Jessica exhales a changed, sweet blue drop that sparks wild triumph across the vaulted rock.",
                        "next": "b1_a05_e18",
                    },
                    {
                        "text": "Chani hisses in alarm at your premature confidence while Jessica's lips still quiver pale blue, reminding you that even Reverend Mothers die on that cold floor.",
                        "next": "b1_a05_e19",
                    },
                    {
                        "text": "Your poise convinces Tabr that you foresaw Jessica's victory, concealing how fiercely your knuckles had whitened around the hilt of your hidden crysknife.",
                        "next": "b1_a05_e20",
                    },
                ],
            },
            {
                "text": "Kneel close enough to catch Jessica if her metabolism fails before the catalyst locks.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani lets you cross the woven boundary mat without protest, touched by a son who refuses to watch his mother risk death from a safe political distance.",
                        "next": "b1_a05_e19",
                    },
                    {
                        "text": "Two elders drag you back by your stillsuit straps, warning harshly that a male shadow touching the chalice ruins the changed water for the entire sietch.",
                        "next": "b1_a05_e20",
                    },
                    {
                        "text": "As Jessica snaps the poison molecule into harmless luminous nectar, her opening eyes burn with new ancient distance—showing you the woman who stood up is no longer solely your mother.",
                        "next": "b1_a05_e18",
                    },
                ],
            },
            {
                "text": "Trace the exact moment the poison turns sweet by scent alone across the warm air.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Before Jessica even lifts her head, the acrid metallic tang shifts to warm honeyed cinnamon; your whispered confirmation draws stunned glances from Tabr's oldest spice-tenders.",
                        "next": "b1_a05_e20",
                    },
                    {
                        "text": "The heavy incense of the brazier masks the shift longer than expected, humbling your Mentat pride until Jessica's sudden clear gasp announces the triumph herself.",
                        "next": "b1_a05_e18",
                    },
                    {
                        "text": "Mapping the exact chemical transformation sparks a perilous realization in your mind: if human nerve-will can rewrite spice bile, then melange itself obeys trained consciousness.",
                        "next": "b1_a05_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Visualize the shifting molecular lattice alongside Jessica as her heartbeat slows to stillness.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Through shared prana-bindu discipline you sense the exact instant she strips the lethal valence away; the cavern erupts in ecstatic ululation as the changed essence flows.",
                        "next": "b1_a05_e18",
                    },
                    {
                        "text": "Matching her near-death pulse drops your own blood pressure dangerously low, leaving dark halos swimming across your sight until Chani presses cool spice-water to your lips.",
                        "next": "b1_a05_e19",
                    },
                    {
                        "text": "You master the theory of cellular transmutation in silence—unaware you have just armed yourself with the terrible nerve-skill that will one day tempt you to drink the raw poison.",
                        "next": "b1_a05_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e11",
        "title": "The Torrent of Reverend Mothers",
        "prose": (
            "The moment the poison turns harmless inside Jessica's veins, blind Ramallo leans forward and presses her parchment brow against Jessica's forehead. "
            "No audible word passes between them, yet the air in the cavern seems to groan beneath an invisible weight. "
            "Ten thousand years of female desert memory—Zensunni slave-ships fleeing Nilotic al-Ourouba, blood-soaked Poritrin, Bela Tegeuse, and Rossak—roar out of the dying crone into Jessica's mind before Ramallo sighs once and slumps empty onto the rugs."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Pay silent water-respect to Ramallo's fallen husk while Jessica anchors the ancient chorus.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "As the deathstill bearers wrap Ramallo's dry frame in woven linen, Jessica raises a gaze suddenly heavy with centuries and nods her quiet thanks for your restraint.",
                        "next": "b1_a05_e19",
                    },
                    {
                        "text": "A mourning Sayyadina sobs bitterly that an off-world witch has swallowed their tribe's mother whole, glaring darkly as Jessica speaks her first command in archaic Chakobsa.",
                        "next": "b1_a05_e20",
                    },
                    {
                        "text": "The sietch believes Ramallo's wisdom now safeguards Tabr unchanged, missing how Jessica's Bene Gesserit intellect is already cross-referencing Zensunni exile legends against Wallach IX records.",
                        "next": "b1_a05_e21",
                    },
                ],
            },
            {
                "text": "Ask Jessica softly what the Zensunni ancestors remembered of the worlds before Dune.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica's voice layers with ghostly harmonies as she describes green Rossak jungles and slave galleys—explaining why Fremen will burn empires rather than kneel again.",
                        "next": "b1_a05_e20",
                    },
                    {
                        "text": "Jessica clutches her temples and bids you stop, warning that stirring the fresh torrent too quickly threatens to drown her own Caladan self beneath ancient grief.",
                        "next": "b1_a05_e21",
                    },
                    {
                        "text": "Hearing the long chain of Fremen persecution wakes a fierce ache inside you, yet within Jessica's womb another consciousness eagerly catalogs every grievance and battle hymn.",
                        "next": "b1_a05_e19",
                    },
                ],
            },
            {
                "text": "Remind Jessica firmly that she remains Duke Leto's consort, not merely Tabr's vessel.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A flash of warm mortal grief breaks across Jessica's stone-still mask; she whispers Leto's name once like a talisman, fencing off a quiet sanctuary inside the roaring crowd.",
                        "next": "b1_a05_e21",
                    },
                    {
                        "text": "Jessica answers with startling chill that Leto's memories belong only to one fleeting lifetime beside five thousand mothers who carried the desert across the stars.",
                        "next": "b1_a05_e19",
                    },
                    {
                        "text": "Your reminder saves Jessica's sovereign ego from dissolving, yet it also sharpens her sudden horror as she realizes her unborn daughter possessed no prior life to anchor against.",
                        "next": "b1_a05_e20",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Reach gently toward the rim of Jessica's awakening to gauge the ancestral surge.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "For three heartbeats you feel the luminous lattice of generations humming across Jessica's silence, learning the discipline required to hear the dead without surrendering the helm.",
                        "next": "b1_a05_e19",
                    },
                    {
                        "text": "A howling black void slams shut where the male ancestral line stands barred, pitching you backward with blood on your lip as Jessica gasps your name in dread.",
                        "next": "b1_a05_e20",
                    },
                    {
                        "text": "In that fleeting psychic bridge, you sense neither Jessica nor Ramallo answering your pulse—but a tiny, terrified third intelligence weeping amidst ten thousand ruthless ghosts.",
                        "next": "b1_a05_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e12",
        "title": "Terror in the Womb",
        "prose": (
            '"Beware the womb that drinks the blue fire; the child who remembers before her first breath walks with the dead as equals." — The Sayyadina Litanies of Tabr. '
            "Too late, Lady Jessica feels the luminous avalanche of Other Memory tear straight through the placental veil. "
            "Inside her body, the unborn daughter snaps awake with zero mortal shelter—no childhood, no ego-wall, no mother's lullaby before the roar of ten thousand ancestral lives crashes over her. "
            "Jessica's hands fly to her belly, her face draining white as an eerie, ancient panic floods silently back toward Paul."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Press your palm lightly over Jessica's trembling hand to offer Alia a calm brotherly anchor.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica shudders in stunned relief as the frantic inner clamor quiets; across the veil, unborn Alia clings fiercely to the warm, singular cadence of her living brother.",
                        "next": "b1_a05_e20",
                    },
                    {
                        "text": "Jessica tears your hand away in raw Bene Gesserit terror, whispering that what just woke inside her has no innocent childhood left to comfort or save.",
                        "next": "b1_a05_e21",
                    },
                    {
                        "text": "Your gentle touch steadies Alia's newborn consciousness, yet deep in the ancestral dark a ruthless Harkonnen shadow already takes note of the brother she will one day idolize.",
                        "next": "b1_a05_e22",
                    },
                ],
            },
            {
                "text": "Command Jessica to erect immediate Bene Gesserit barriers between her memories and the child.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica locks down every mental gate with desperate precision, stemming fresh leakage so Alia receives at least a thin margin of quiet before her birth.",
                        "next": "b1_a05_e21",
                    },
                    {
                        "text": "Jessica laughs bitterly through unshed tears, admitting the dam broke in the first microsecond—her daughter already remembers the founding of the Sisterhood and the stink of slave holds.",
                        "next": "b1_a05_e22",
                    },
                    {
                        "text": "Alia feels her mother slam a wall of frightened disgust against her waking mind, nursing a cold wound of rejection that will ache across decades of regency.",
                        "next": "b1_a05_e20",
                    },
                ],
            },
            {
                "text": "Swear solemnly never to let the Sisterhood or Tabr condemn your sister as a monster.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fierce tears brighten Jessica's eyes as she clasps your wrist, vowing alongside you that Alia will be raised with Atreides honor rather than Sisterhood execution.",
                        "next": "b1_a05_e22",
                    },
                    {
                        "text": "Jessica warns in a shaken whisper that love alone has never cured an Abomination, and mercy without steel could let a dead ancestor wear Alia's face.",
                        "next": "b1_a05_e20",
                    },
                    {
                        "text": "Your protective vow resonates through the spiced cavern air, though a chill vision flashes past your sight: Alia standing on a high Arrakeen ledge weeping to an inner voice.",
                        "next": "b1_a05_e21",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Speak a quiet single name—Alia—into the ancestral storm so she claims herself.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Like a bronze bell ringing through a blinding sandstorm, the name carves a sovereign center inside the child's chaos; Jessica gasps as Alia's frantic terror crystallizes into fierce lucidity.",
                        "next": "b1_a05_e20",
                    },
                    {
                        "text": "A hundred jealous ancestral voices hiss against your intrusion, mocking a half-awakened boy who dares name a vessel they already claim as their shared throne.",
                        "next": "b1_a05_e21",
                    },
                    {
                        "text": "Alia seizes the name you forged for her like a crysknife in the dark, swearing silently to become her brother's deadliest blade before she has even opened her eyes.",
                        "next": "b1_a05_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e13",
        "title": "The Tau of the Sietch",
        "prose": (
            "As Jessica bleeds the transmuted essence back into the broad ceremonial urn, Chani moves through the swaying throng ladling glowing blue water into cupped hands. "
            "Sietch Tabr dissolves into tau—the ancient spice-orgy where private walls thin until grief, hunger, and battle-memories pulse as a single tribal organism beneath the basalt dome. "
            "Standing beside Stilgar's shoulder, Paul feels ten thousand rough Fremen minds brush his own like hot desert wind demanding to know whether this boy is truly theirs."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Open your guard gently to the communal tau and share Tabr's desert longing.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Warm cinnamon brotherhood rushes through your veins as Stilgar's troop feels your genuine love for Arrakis, sealing you into Sietch Tabr far deeper than any written compact.",
                        "next": "b1_a05_e21",
                    },
                    {
                        "text": "The sudden flood of centuries-old blood-feuds and burning Harkonnen hatred hammers against your skull until Chani grips both your temples to pull you back from drowning.",
                        "next": "b1_a05_e22",
                    },
                    {
                        "text": "Tabr rejoices that Muad'Dib breathes one spirit with the sietch, yet sharing their collective dream quietly infects your own pulse with their unspoken hunger for holy vengeance.",
                        "next": "b1_a05_e23",
                    },
                ],
            },
            {
                "text": "Hold a disciplined Mentat shield so the tribe's frenzy never swallows your judgment.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "While drums throb through the rock floor, your walled clarity lets you steer Chani safely clear of overheated zealots and observe Stilgar's quiet leadership without intoxication.",
                        "next": "b1_a05_e22",
                    },
                    {
                        "text": "Several entranced fighters recoil from your cool mental boundary, whispering through spice-blurred lips that an Atreides lord still holds himself apart from Fremen sweat.",
                        "next": "b1_a05_e23",
                    },
                    {
                        "text": "Stilgar secretly respects your unshaken vigilance during the sacred night, yet Chani senses the lonely fortress around your thoughts and wonders if you ever dare surrender.",
                        "next": "b1_a05_e21",
                    },
                ],
            },
            {
                "text": "Channel the rising choral tide toward quiet endurance rather than bloodthirsty triumph.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your low hum catches the rhythm of the drums and eases the frantic chanting into an older Zensunni lament for peace, calming blades that trembled in their sheaths.",
                        "next": "b1_a05_e23",
                    },
                    {
                        "text": "Younger warriors raised under Beast Rabban's lash reject the gentler cadence, beating their shields louder to drown out patience with fierce cries for immediate Harkonnen blood.",
                        "next": "b1_a05_e21",
                    },
                    {
                        "text": "Chani looks up in quiet awe as the cavern softens around your tone, realizing with sudden chill how effortlessly a single voice can bend ten thousand hearts.",
                        "next": "b1_a05_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e14",
        "title": "Spiced Breath in the Private Alcove",
        "prose": (
            "Away from the swaying torchlit cavern, Chani draws Paul behind heavy woven tapestries into a dim spice-hung niche where a single cup of changed water rests on hammered brass. "
            "As their lips share the warm blue elixir, their awareness snaps wide—not merely into tenderness, but into a roaring corridor of prescient time where green Atreides banners burn across nameless oceans and weeping worlds. "
            "Chani trembles against Paul's chest, seeing for one blinding heartbeat the terrible storm locked inside the boy she loves."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Confess the burning Jihad visions honestly to Chani so no prophecy divides your love.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani presses her forehead stubbornly against yours, swearing that whatever terrible future waits beyond Dune's horizon, Usul will face it beside a living woman rather than alone.",
                        "next": "b1_a05_e22",
                    },
                    {
                        "text": "Shock flickers across her dark eyes as she glimpses burning cities bearing your name, pulling back a hand's breadth to ask whether you still want to stop it.",
                        "next": "b1_a05_e23",
                    },
                    {
                        "text": "Sharing the terror eases the crushing weight on your chest, yet outside the tapestry Lady Jessica overhears your muffled oath and quietly calculates how Chani anchors your destiny.",
                        "next": "b1_a05_e24",
                    },
                ],
            },
            {
                "text": "Shut out the roaring future altogether and anchor yourself wholly inside this mortal night.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The blazing corridors recede behind Chani's warm heartbeat and the scent of sage and stillsuit leather, granting you one fiercely human sanctuary untouched by imperial necessity.",
                        "next": "b1_a05_e23",
                    },
                    {
                        "text": "Even with eyes squeezed shut, the heightened spice-trance bleeds golden afterimages across the dark, reminding you brutally that prescience never truly releases what it has seized.",
                        "next": "b1_a05_e24",
                    },
                    {
                        "text": "Chani believes you have chosen simple desert life beside her over every crown in the Imperium, never knowing how fiercely the locked timelines still strain outside the curtain.",
                        "next": "b1_a05_e22",
                    },
                ],
            },
            {
                "text": "Follow the bright prescient thread deeper together to search for a bloodless victory over Shaddam.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's desert clarity steadies your racing sight long enough to map narrow diplomatic chokepoints around the Guild, revealing leverage stronger than blind slaughter.",
                        "next": "b1_a05_e24",
                    },
                    {
                        "text": "The blazing glare of compressed centuries overwhelms Chani's untrained nerves, leaving her gasping in tears as you hastily pull back from the searing oracle flame.",
                        "next": "b1_a05_e22",
                    },
                    {
                        "text": "Together you uncover a dazzling path to the Lion Throne, yet in the hidden margin of that vision stands a cold, loveless imperial marriage Chani cannot yet bear to see.",
                        "next": "b1_a05_e23",
                    },
                ],
            },
            {
                "text": "[VOICE] Soothe the tremor in Chani's breath with a feather-soft resonance stripped of compulsion.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Instead of commanding her will, your tender harmonic dissolves the spice-fever panic; Chani exhales against your palm, trusting your gentleness even knowing the terrifying power inside your throat.",
                        "next": "b1_a05_e22",
                    },
                    {
                        "text": "Chani catches the faint Bene Gesserit ring beneath your whisper and stiffens sharply, warning you never again to aim a witch's cadence at the woman who shares your mat.",
                        "next": "b1_a05_e23",
                    },
                    {
                        "text": "Your restraint proves you will not bend Chani with the Voice, though Jessica later marvels that even your purest affection now carries the precision of an imperial instrument.",
                        "next": "b1_a05_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e15",
        "title": "Whispers of the Pre-Born",
        "prose": (
            "In the pale mineral quiet after the tau subsides, Lady Jessica sits alone beside an extinguished brazier with one trembling hand pressed gently over her swelling waist. "
            "She does not speak aloud, yet her eyes flicker in startled pain as a dry, impossibly ancient amusement answers from inside her own body. "
            "\"She is asking me why I mourn a Duke who brought water-ships to a desert,\" Jessica tells Paul hoarsely. "
            "\"My unborn daughter already speaks with the wit of a hundred cynical Reverend Mothers.\""
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Speak gently to unborn Alia about Caladan's green seas so she inherits one living memory.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica's strained shoulders drop as you describe salt spray and rain-slick slate roofs; Alia stills in rapt quiet, drinking in a brother's fresh memory untouched by dead elders.",
                        "next": "b1_a05_e23",
                    },
                    {
                        "text": "Jessica murmurs painfully that Alia already remembers oceans from twenty vanished planets before humanity ever named Caladan, mocking your tender bedtime story with polite ancient pity.",
                        "next": "b1_a05_e24",
                    },
                    {
                        "text": "Your stories build a fragile bridge of mortal affection toward Alia, yet Jessica quietly realizes your sister loves you less as a brother than as her sole intellectual equal.",
                        "next": "b1_a05_e17",
                    },
                ],
            },
            {
                "text": "Warn Jessica to conceal Alia's uncanny lucidity from Tabr's superstitious elders at all costs.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica agrees with crisp Sisterhood pragmatism, resolving to isolate Alia's nursery behind loyal Sayyadina attendants before fearful whispers can turn the sietch against an infant.",
                        "next": "b1_a05_e24",
                    },
                    {
                        "text": "Jessica shakes her head grimly, reminding you that no curtain in a Fremen cave stays secret once a two-year-old starts correcting water-masters in flawless ancient Chakobsa.",
                        "next": "b1_a05_e17",
                    },
                    {
                        "text": "Teaching Alia to hide her nature protects her body from panic, yet forces a lonely child to wear false masks before she ever learns who lives behind them.",
                        "next": "b1_a05_e23",
                    },
                ],
            },
            {
                "text": "Ask Alia through Jessica what the ancient memories warn about House Harkonnen's bloodline.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica flinches at the cold surgical honesty bubbling from her womb: Alia already knows Baron Vladimir is her grandfather and urges ruthless unsentimental strategy against Giedi Prime.",
                        "next": "b1_a05_e17",
                    },
                    {
                        "text": "Jessica sharply refuses to summon that hated bloodline into the room, warning you never to invite the Baron's phantom closer to a child with no inner walls.",
                        "next": "b1_a05_e23",
                    },
                    {
                        "text": "Merely naming the Harkonnen blood makes a low, amused resonance curl deep inside the dark of Other Memory—a predator patiently waiting years for Alia's loneliness to grow.",
                        "next": "b1_a05_e24",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Offer Alia an inner treaty: honor the ancestors' counsel while silencing their command.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your clear psychic geometry sketches a parliament inside the darkness rather than a mob; Jessica breathes out in wonder as Alia claims the speaker's chair with fierce poise.",
                        "next": "b1_a05_e23",
                    },
                    {
                        "text": "The ancient swarm lashes back against your boundary like wind-driven sand, leaving both you and Jessica shivering with the knowledge that no treaty holds forever without constant vigilance.",
                        "next": "b1_a05_e24",
                    },
                    {
                        "text": "Alia accepts your blueprint for self-sovereignty with grateful hunger, unknowingly preserving the very mental discipline your future twin children will one day need to survive Abomination.",
                        "next": "b1_a05_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e16",
        "title": "The Shadow of Abomination",
        "prose": (
            "Along the vaulted spice-drying corridor, three elder Sayyadina pause as Lady Jessica glides past in her dark Reverend Mother robe. "
            "They bow with formal desert reverence, yet their veiled eyes linger with unspoken dread upon the faint curve beneath her sash. "
            "Inside Sietch Tabr, whispered fragments of ancient Bene Gesserit law have already leaked through the tau: the forbidden word Abomination, a child awakened inside the womb, carrying ten thousand dead mouths before learning to cry."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Confront the whispering Sayyadina openly beside Stilgar to crush superstitious panic early.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar stands solidly at your elbow as you declare Jessica's child blessed by Shai-Hulud's own water; the elders bow low, swallowing their dread beneath tribal loyalty.",
                        "next": "b1_a05_e24",
                    },
                    {
                        "text": "The eldest Sayyadina refuses to drop her gaze, reminding Stilgar softly that even a Naib cannot command away an evil omen once the blood remembers too much.",
                        "next": "b1_a05_e17",
                    },
                    {
                        "text": "Your decisive defense silences Tabr's gossiping tongues, yet Jessica quietly notices that the women now fear her unborn daughter even more because Muad'Dib felt forced to shield her.",
                        "next": "b1_a05_e18",
                    },
                ],
            },
            {
                "text": "Counsel Jessica to bind the Sayyadina through indispensable medical and tactical wisdom.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica immediately reorganizes Tabr's herbal stores and poison-antidote ledgers using millennia of merged skill, making herself so vital that no whisperer dares question her household.",
                        "next": "b1_a05_e17",
                    },
                    {
                        "text": "Several proud Fremen healers resent an off-world Reverend Mother rewriting Ramallo's traditions, obeying Jessica's remedies outwardly while nursing cold suspicion behind closed hangings.",
                        "next": "b1_a05_e18",
                    },
                    {
                        "text": "Stilgar praises Jessica's brisk efficiency in the clinic, unaware that her quiet mastery is gently remaking Sietch Tabr's spiritual hierarchy along Wallach IX lines.",
                        "next": "b1_a05_e24",
                    },
                ],
            },
            {
                "text": "Acknowledge the real danger of Abomination privately with Jessica and prepare strict safeguards.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stripped of comforting illusions, Jessica shares the Sisterhood's secret dossiers on fallen pre-born, designing a daily discipline of quiet solitude to guard Alia's young mind.",
                        "next": "b1_a05_e18",
                    },
                    {
                        "text": "Jessica's fierce maternal guilt flares defensively, snapping that you sound like Reverend Mother Mohiam judging a daughter before she has even taken a first breath.",
                        "next": "b1_a05_e24",
                    },
                    {
                        "text": "Your candid realism honors the true peril inside Alia's blood, yet Stilgar catches fragments of your grave tone and quietly orders double guards outside Jessica's chambers.",
                        "next": "b1_a05_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e17",
        "title": "Classroom of the Weirding Way",
        "prose": (
            '"The mind commands the body and it obeys. The mind orders itself and meets resistance." — Collected Sayings of Muad\'Dib. '
            "Inside Tabr's wide training vault, glowglobes cast crisp shadows across packed basalt dust. "
            "Paul and Jessica demonstrate the Bene Gesserit prana-bindu strike: a sudden, weightless blur that puts a dulled training blade across a veteran fighter's throat before his wrist even twitches. "
            "Stilgar stares in hungry silence—realizing these off-worlders hold a weapon capable of shattering Sardaukar legions."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Teach the full lethal Weirding combat kata to forge Tabr's fighters into Fedaykin.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A fierce roar shakes the dust from the vault arches as Stilgar's veterans throw themselves into nerve-drills, transforming desert guerrillas into the deadliest infantry in the known universe.",
                        "next": "b1_a06_e01",
                    },
                    {
                        "text": "Several proud duelists bruise badly trying to match your relaxed speed, grumbling that a witch's unnatural footwork insults honest crysknife courage until Jessica drops two challengers effortlessly.",
                        "next": "b1_a06_e02",
                    },
                    {
                        "text": "Stilgar beams at the unstoppable army taking shape beneath his stone ceiling, never noticing how Jessica watches your eager young commandos with silent horror at the coming storm.",
                        "next": "b1_a11_e01",
                    },
                ],
            },
            {
                "text": "Emphasize defensive nerve-discipline and restraint so the Weirding Way tempers reckless fury.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your insistence on breath stillness before every strike cools hot tempers in the ring; Stilgar nods with grave respect, recognizing that mastery over impulse saves Fremen water.",
                        "next": "b1_a06_e02",
                    },
                    {
                        "text": "Young hotbloods hungry to raid Harkonnen spice crawlers complain bitterly that you are turning desert wolves into meditative monks while Rabban's patrols burn northern villages.",
                        "next": "b1_a11_e01",
                    },
                    {
                        "text": "Jessica applauds your effort to bind lethal skill to ethical control, yet even disciplined blades remain blades waiting for a single spark at the Shield Wall.",
                        "next": "b1_a06_e01",
                    },
                ],
            },
            {
                "text": "Withhold the deepest Bene Gesserit nerve-secrets so Tabr still depends on Atreides leadership.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You impart dazzling footwork and timing while reserving the highest reflex drills for trusted inner-circle lieutenants, preserving a crisp tactical edge across the sietch.",
                        "next": "b1_a11_e01",
                    },
                    {
                        "text": "Stilgar's sharp desert eye catches the subtle hesitation in your instruction, pulling you aside afterward to remind you that water-brothers do not hoard weapons from the troop.",
                        "next": "b1_a06_e01",
                    },
                    {
                        "text": "Jessica approves your cautious statecraft in private Chakobsa, though guarding secrets inside Sietch Tabr subtly begins the gulf separating Emperor Muad'Dib from his old companions.",
                        "next": "b1_a06_e02",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Spar blindfolded against three veteran knife-fighters simultaneously to prove prana-bindu mastery.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Listening solely to stillsuit leather creaks and displaced breath, you disarm all three veterans inside four heartbeats; the entire vault erupts into thunderous chants of Muad'Dib.",
                        "next": "b1_a06_e01",
                    },
                    {
                        "text": "One wily elder feints low with silent sand-step and scores a shallow chalk streak across your ribs, drawing fierce approving laughter that even a prophet bleeds if careless.",
                        "next": "b1_a06_e02",
                    },
                    {
                        "text": "Stilgar realizes in one chilling heartbeat that you could already kill him for Naib's leadership any night you chose—shifting his rugged mentor's love into troubled reverence.",
                        "next": "b1_a11_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e18",
        "title": "Birth of the Knife-Child",
        "prose": (
            "Alia enters the dim sandstone alcove of Sietch Tabr without a newborn's helpless wail. "
            "Within months, her dark Atreides eyes track every stillsuit buckle and water-ring ledger with unsettling adult gravity; before her second desert summer, she sits cross-legged beside Jessica's spice loom murmuring archaic Chakobsa corrections to stunned midwives. "
            "Tabr's children scatter in silent dread whenever the tiny solemn girl approaches, whispering of Saint Alia—the child who looks at elders as though remembering their grandmothers' sins."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Kneel to Alia's eye level and play a simple desert pebble game to give her childhood.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's eerie solemnity melts for one fleeting afternoon into genuine childish laughter as she flicks quartz pebbles across the rug, warming Jessica's haunted eyes with sudden hope.",
                        "next": "b1_a06_e02",
                    },
                    {
                        "text": "Alia stacks the pebbles into an exact Sardaukar siege formation and looks up wryly, asking her brother not to condescend when she remembers ten empires falling.",
                        "next": "b1_a06_e03",
                    },
                    {
                        "text": "Your tenderness becomes Alia's dearest refuge inside an unfriendly sietch, yet the watching Sayyadina shiver at how sharply the toddler's wit mirrors your own imperial mind.",
                        "next": "b1_a11_e02",
                    },
                ],
            },
            {
                "text": "Enlist Alia's uncanny memory to cross-check Bene Gesserit politics and Corrino court histories.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Delighted to be treated as an equal strategist, tiny Alia recites House Corrino's hidden CHOAM debts and Mohiam's breeding schemes with chilling, crystalline precision.",
                        "next": "b1_a06_e03",
                    },
                    {
                        "text": "Jessica sweeps Alia firmly into her arms and reprimands you sharply, refusing to let you turn her pre-born daughter into a living spyglass for your vengeance.",
                        "next": "b1_a11_e02",
                    },
                    {
                        "text": "Feeding Alia's taste for grand intrigue sharpens your battle intelligence, while quietly starving the fragile human childhood that might have shielded her from ancestral hunger.",
                        "next": "b1_a06_e02",
                    },
                ],
            },
            {
                "text": "Teach Alia the desert mercy-knife rites so she respects every living breath around her.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia listens with fierce concentration as you explain why a Fremen draws steel only in necessity, laying her miniature practice blade flat across her small palms in solemn oath.",
                        "next": "b1_a11_e02",
                    },
                    {
                        "text": "One watching nurse gasps aloud at seeing a crysknife sheath near a toddler's fingers, hastening down the passage to spread fresh tales of the Knife-Child of Tabr.",
                        "next": "b1_a06_e02",
                    },
                    {
                        "text": "Jessica honors your care for Alia's moral compass, yet a cold iron shiver lingers when the little girl remarks calmly that a needle works faster than any long blade.",
                        "next": "b1_a06_e03",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Quiet the crowding voices behind Alia's gaze with a calm, shared silent meditation.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "For twenty unbroken minutes the clamor of ten millennia fades to distant surf; Alia leans her small head peacefully against your shoulder and sleeps without dreaming of dead queens.",
                        "next": "b1_a06_e02",
                    },
                    {
                        "text": "A mocking male laugh ripples unexpectedly beneath the female chorus inside Alia's mind, making her eyes snap wide before you can identify the lurking Harkonnen cadence.",
                        "next": "b1_a06_e03",
                    },
                    {
                        "text": "Jessica watches brother and sister commune without a single spoken word, realizing with awe and terror that her two children already inhabit a plane closed even to a Reverend Mother.",
                        "next": "b1_a11_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e19",
        "title": "Forging the Maker Hooks",
        "prose": (
            "Before false dawn cools the rocky apron above the southern erg, Stilgar lays two long plasti-steel maker hooks and a spring-wound thumper across a flat basalt slab. "
            "Chani checks the tension cords of Paul's desert boots while the troop waits silently in hooded silhouette against the fading stars. "
            "\"Today you cease to be a protected boy inside our caves,\" Stilgar says softly, testing the hooked tips against his calloused thumb. "
            "\"Call Shai-Hulud, mount his flank, and bring him where you will—or yield your water to the sand.\""
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Inspect every weld on the hooks yourself and ask Stilgar for his hardest riding warning.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar grins fiercely behind his face-flap and demonstrates the exact wrist-roll that pries a scale without snapping the shaft, praising your craftsman's patience before stepping onto open sand.",
                        "next": "b1_a06_e03",
                    },
                    {
                        "text": "An impatient scout mutters that inspecting hooks at dawn smells of cold feet, earning a stinging rebuke from Chani before Stilgar waves the troop down the ridge.",
                        "next": "b1_a06_e04",
                    },
                    {
                        "text": "Your humble attention to desert iron delights Stilgar's heart, concealing the quiet prescient tremor telling you that the worm coming today will dwarf any ordinary trial Maker.",
                        "next": "b1_a11_e03",
                    },
                ],
            },
            {
                "text": "Calculate dune wind-shear and approach angles aloud to plan a clean intercept vector.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your crisp geometry of slipface speed and static downdraft intrigues Chani, aligning Mentat precision with centuries of empirical sandrider lore before your boots touch the erg.",
                        "next": "b1_a06_e04",
                    },
                    {
                        "text": "Stilgar snorts dryly and taps your chest with a gloved knuckle, telling you that Shai-Hulud does not read Caladan charts and eats clever calculators who hesitate half a beat.",
                        "next": "b1_a11_e03",
                    },
                    {
                        "text": "Your analytical poise steadies your nerves, yet Stilgar wonders quietly whether the desert can truly break and reforge a youth who measures even the Maker as an equation.",
                        "next": "b1_a06_e03",
                    },
                ],
            },
            {
                "text": "Touch Chani's gloved hand briefly and swear to return upright atop the Maker's back.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani locks your gaze fiercely and whispers Usul behind her filter mask, giving you a fierce private talisman to carry down into the blinding expanse of open dunes.",
                        "next": "b1_a11_e03",
                    },
                    {
                        "text": "She pulls her fingers gently free in front of the watching warriors, reminding you softly that a sandrider steps onto the erg carrying neither distraction nor sentimental fear.",
                        "next": "b1_a06_e03",
                    },
                    {
                        "text": "Stilgar pretends to check his fremkit buckles while smiling beneath his beard—well pleased that Chani's fierce devotion keeps Muad'Dib anchored to flesh-and-blood desert soil.",
                        "next": "b1_a06_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e20",
        "title": "The Thumper's Cadence",
        "prose": (
            "Far out on the golden windward slipface, heat already shimmers off knife-edged crests while Stilgar's troop shrinks to dark specks along the distant basalt outcrop. "
            "Paul kneels on singing silica, plants the meter-long wooden stake deep into the firm windward shoulder, and unlatches the spring-loaded hammer. "
            "Thump... pause... thump... hollow rhythmic vibrations radiate across kilometers of breathless emptiness, summoning the ancient territorial lord sleeping beneath the deep erg."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Plant yourself steady fifty paces downrange and listen for the shifting whisper of sand-mounds.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sand grains begin dancing around your boot soles in sharp static prickles; far to the southwest a silver plume rises cleanly on the exact wind-line you braced for.",
                        "next": "b1_a06_e04",
                    },
                    {
                        "text": "A sudden crosswind gusts grit across your goggles, masking the first tremor until the distant ridge-watchers flash a frantic warning mirror toward your exposed left flank.",
                        "next": "b1_a06_e05",
                    },
                    {
                        "text": "From the outcrop Stilgar admires your textbook stillness beside the drumming stake, unaware that every beat of the thumper sounds inside your chest like the war-drums of Arrakeen.",
                        "next": "b1_a11_e04",
                    },
                ],
            },
            {
                "text": "Open your prescient sight wide to measure the approaching worm's exact velocity and curve.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Time stretches like pale amber glass, letting you trace the underground wake three seconds before the first dune crest collapses into swirling cinnamon dust.",
                        "next": "b1_a06_e05",
                    },
                    {
                        "text": "A sudden nexus-storm blinds your oracle vision in searing white static, hurling you violently back into raw mortal reflexes just as the desert floor begins to heave.",
                        "next": "b1_a11_e04",
                    },
                    {
                        "text": "Seeing the intercept before it happens guarantees your footing, yet a bitter whisper inside your mind asks whether a prophet can ever truly pass a mortal courage test.",
                        "next": "b1_a06_e04",
                    },
                ],
            },
            {
                "text": "Recite the Bene Gesserit Litany silently to strip away awe before the Maker breaches.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fear drains cleanly down into the hot silica beneath your boots, leaving your muscles oiled, loose, and primed to explode into a sprint on the exact necessary breath.",
                        "next": "b1_a11_e04",
                    },
                    {
                        "text": "For one dangerous heartbeat the detached Sisterhood chant feels alien against Arrakis's raw roar, forcing you to abandon theory and grip your maker hooks by pure desert grit.",
                        "next": "b1_a06_e04",
                    },
                    {
                        "text": "You stand calm like a stone pillar before the rising plume, proving to Chani's distant binoculars that Caladan's secret training blends seamlessly into Fremen sand-discipline.",
                        "next": "b1_a06_e05",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the singing harmonics through your boot-soles to judge the Maker's depth and girth.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Deep sub-bass tremors climb your ankles, revealing a colossal grandfather worm twice the size Stilgar anticipated; you adjust your sprint mark twenty meters wide with serene certainty.",
                        "next": "b1_a06_e04",
                    },
                    {
                        "text": "The sheer seismic mass vibrating beneath the slipface knocks loose sand into your ankle seals, staggering your stance briefly as the horizon splits in an avalanche of gold.",
                        "next": "b1_a06_e05",
                    },
                    {
                        "text": "When Stilgar later learns you shifted twenty meters before the worm ever broke cover, he swears softly that Shai-Hulud now whispers his own approach directly into Muad'Dib's bones.",
                        "next": "b1_a11_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e21",
        "title": "Arrival of a Grandfather Maker",
        "prose": (
            '"He who can destroy a thing controls a thing—yet before you strike Shai-Hulud, remember first how to ride the storm." — A Child\'s History of Muad\'Dib. '
            "Blue static lightning dances along the dune crest as a half-league mountain of displaced sand barrels straight toward the drumming thumper. "
            "Far larger than any apprentice worm Stilgar dared expect, a grandfather Maker surges into view: its circular furnace-mouth glows deep cinnamon-orange behind crystalline teeth while a choking curtain of airborne grit swallows the desert sky."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Hold your intercept line against the colossal bow-wave instead of retreating to the ridge.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You lean hard into the blinding cinnamon gale as the towering head clears your shoulder by six paces, catching the clean lateral slipstream along its roaring armored flank.",
                        "next": "b1_a06_e05",
                    },
                    {
                        "text": "Flying quartz shards scour your face-mask and knock your left knee crooked in the loose eddy, forcing a desperate acrobatic roll to stay clear of the grinding wake.",
                        "next": "b1_a06_e06",
                    },
                    {
                        "text": "From the dark rocks above, Stilgar whispers a stunned prayer to Shai-Hulud—convinced only a legend could summon a half-league grandfather on his very first thumper.",
                        "next": "b1_a11_e05",
                    },
                ],
            },
            {
                "text": "Sprint fast down the steep lee slope to cut inside the giant's massive turning radius.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Weirding burst-speed carries you down the collapsing sand face like a desert hawk, planting both boots squarely beside the Maker's mid-body segments as its roar splits the air.",
                        "next": "b1_a06_e06",
                    },
                    {
                        "text": "The soft lee silica gives way waist-deep beneath your stride, stealing precious seconds while the thumper splinters to dust inside the giant's blazing furnace throat.",
                        "next": "b1_a11_e05",
                    },
                    {
                        "text": "Chani catches her breath watching you outrun a dune-avalanche, realizing that no Fremen warrior born on Arrakis moves with the eerie coiled velocity inside your limbs.",
                        "next": "b1_a06_e05",
                    },
                ],
            },
            {
                "text": "Pause one heartbeat in silent reverence before the living god of Arrakis before you leap.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Acknowledging the wild majesty of the creature strips away imperial arrogance; you move not to conquer Shai-Hulud, but to join its ancient tidal pulse across the erg.",
                        "next": "b1_a11_e05",
                    },
                    {
                        "text": "That reverent heartbeat costs two meters of clearance; the scorching ozone wash slams your chest backward, leaving you scrambling frantically for handholds along the rushing scales.",
                        "next": "b1_a06_e05",
                    },
                    {
                        "text": "In that breathless second staring into the glowing spice-furnace, you dimly feel the colossal evolutionary memory sleeping inside the worms—a distant premonition of your son's metamorphosis.",
                        "next": "b1_a06_e06",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Ride the roaring static bow-wave cleanly into the dead-air pocket beside the lead rings.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You slip effortlessly into the calm aerodynamic trough behind the flaring brow-plates, running stride for stride beside the eighty-meter titan with both maker hooks raised high.",
                        "next": "b1_a06_e05",
                    },
                    {
                        "text": "A jagged bolt of dry sand-lightning cracks off your plasti-steel shaft and numbs your forearm, forcing you to shift grip mid-sprint while grit hammers your goggles blind.",
                        "next": "b1_a06_e06",
                    },
                    {
                        "text": "Stilgar's watching veterans gasp in unison—having seen seasoned forty-year riders die attempting the bow-wave entry a seventeen-year-old off-worlder just turned into effortless poetry.",
                        "next": "b1_a11_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e22",
        "title": "Setting the Hooks in Lightning",
        "prose": (
            "Sprinting shoulder-to-shoulder against a roaring wall of gray-brown scales hot with desert friction, Paul drives his first maker hook straight into the overlapping seam of a scarred ring-segment. "
            "With all his weight he wrenches the shaft backward, prying the armor plate wide to expose the glistening, sand-tender pink flesh beneath. "
            "Instantly the colossal Maker flinches away from the stinging silica, rolling its vast curving flank skyward like a breaching mountain to lift the tender crease clear of the abrasive dunes."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Whip your second hook upward hand-over-hand to climb cleanly to the top crest.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Each hook bites with a sharp metallic ring as the curving wall tilts beneath your boots; seconds later you stand upright eighty meters above the racing golden swells.",
                        "next": "b1_a06_e06",
                    },
                    {
                        "text": "The first ring-plate shudders violently and nearly tears the shaft from your blistered gloves, leaving you dangling sideways over grinding grit before your boot catches a ridge.",
                        "next": "b1_a06_e07",
                    },
                    {
                        "text": "Climbing the rolling titan turns your terror into heady exultation, while Chani watching from the outcrop sees the boy she kissed on a cave mat vanish into mythic silhouette.",
                        "next": "b1_a11_e06",
                    },
                ],
            },
            {
                "text": "Use explosive Weirding leg-power to vault three ring-segments in a single impossible leap.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Prana-bindu sinew fires like coiled spring steel, launching you cleanly above the whipping dust plume straight onto the sunlit crown while your robe cracks like a banner.",
                        "next": "b1_a06_e07",
                    },
                    {
                        "text": "You overshoot the slick crest slightly as the worm rolls harder than calculated, slamming your shoulder painfully against flint-hard chitin before locking your second hook home.",
                        "next": "b1_a11_e06",
                    },
                    {
                        "text": "Stilgar blinks hard against the glare, swearing aloud to Chani that no mortal legs without desert magic could cross twelve meters of climbing worm-wall in one stride.",
                        "next": "b1_a06_e06",
                    },
                ],
            },
            {
                "text": "Ease the torque slightly once the segment lifts so you guide the Maker without tearing flesh.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The giant answers your lighter touch with surprising smoothness, leveling its armored back cleanly onto the surface instead of thrashing wildly across the dunes.",
                        "next": "b1_a11_e06",
                    },
                    {
                        "text": "Too gentle a pry lets the colossal ring snap nearly shut again, threatening to drop the Maker back into deep sand until you throw your full weight sharply backward.",
                        "next": "b1_a06_e06",
                    },
                    {
                        "text": "Chani recognizes the patient ecological empathy her father Liet preached in your measured hand—showing you can command Arrakis's greatest force without mutilating it.",
                        "next": "b1_a06_e07",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Lock both hooks in opposing leverage to arrest the roll at exact vertical zenith.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Twin plasti-steel shafts brace like ship's tillers; the grandfather Maker settles dead-level along the sunlit crest, carrying you straight toward the cheering rock ridge like a living dreadnought.",
                        "next": "b1_a06_e06",
                    },
                    {
                        "text": "The opposing strain sings up both arms like red-hot wire, testing every tendon in your shoulders before the vast beast grudgingly yields to the balanced pressure.",
                        "next": "b1_a06_e07",
                    },
                    {
                        "text": "Riding the balanced zenith proves to Stilgar that Muad'Dib holds the desert's reins effortlessly—foreshadowing the storm-day when you will steer a full worm-armada through the Shield Wall.",
                        "next": "b1_a11_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e23",
        "title": "Commanding Shai-Hulud",
        "prose": (
            "Standing eighty meters above the roaring river of golden dunes, Paul feels the hot cinnamon gale lash his flapping aba while a half-league of armored muscle surges beneath his planted boots. "
            "Ahead, Stilgar's troop pours off the dark basalt ridge onto the flat sand, maker hooks gleaming as they sprint to board the monster their young war-leader has turned toward them. "
            "One pull on the port hook bends Shai-Hulud southward into open erg—and bends forty fierce desert warriors completely to Muad'Dib's will."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Hold the Maker steady at moderate pace so Stilgar's entire troop mounts cleanly behind you.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar and Chani vault effortlessly up the rhythmic flank beside you, clasping your forearms in roaring laughter as forty hooded riders settle along the titan's sunlit spine.",
                        "next": "b1_a06_e07",
                    },
                    {
                        "text": "Slowing the grandfather briefly invites its massive head to nose back toward deep sand, forcing Stilgar to bark crisp trim-orders beside you until you haul the curve tight again.",
                        "next": "b1_a06_e08",
                    },
                    {
                        "text": "Your selfless steadiness earns the troop's unshakable devotion—turning Stilgar from a proud independent Naib into a loyal lieutenant content to ride behind your back.",
                        "next": "b1_a11_e07",
                    },
                ],
            },
            {
                "text": "Drive the grandfather hard southward across the deep bled to prove your troop's battle range.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Wind shrieks past your goggles as kilometers blur into molten gold beneath forty roaring Fedaykin, proving that no Harkonnen spice-harvester anywhere on Arrakis lies beyond Tabr's strike.",
                        "next": "b1_a06_e08",
                    },
                    {
                        "text": "Two younger riders lose footing in the savage cross-shear and must be hauled back onto the scales by Chani, earning you a terse warning about reckless speed.",
                        "next": "b1_a11_e07",
                    },
                    {
                        "text": "The exhilarating charge electrifies the warriors' bloodlust, yet you feel the same wild momentum surging inside history itself—a steed far harder to rein than Shai-Hulud.",
                        "next": "b1_a06_e07",
                    },
                ],
            },
            {
                "text": "Relinquish the lead hooks briefly to Stilgar once aboard to honor his standing as Naib.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar blinks in quiet gratitude as he takes the lead tension beside you, honoring a youth who knows how to wield unmatched strength without shaming his mentor.",
                        "next": "b1_a11_e07",
                    },
                    {
                        "text": "Stilgar refuses flatly with a proud grin, shouting over the cinnamon roar that whoever summons a grandfather Maker holds its reins until the sand claims it back.",
                        "next": "b1_a06_e07",
                    },
                    {
                        "text": "Chani treasures your generosity toward her uncle, yet every warrior clinging to the ridge behind you notices that Stilgar now waits for your glance before turning the worm.",
                        "next": "b1_a06_e08",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Turn the half-league giant in a sweeping desert arc using subtle heel-pressure and single-hook trim.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "The titan carves a breathtaking league-wide crescent across pristine dunes without spilling a single rider; Stilgar raises his crysknife to the blazing sky and roars Muad'Dib's title.",
                        "next": "b1_a06_e07",
                    },
                    {
                        "text": "A sudden hidden rock-reef scrapes beneath the worm's belly mid-arc, jolting the entire troop hard sideways until you slam your second hook down to stabilize the turn.",
                        "next": "b1_a06_e08",
                    },
                    {
                        "text": "Mastering the grandfather with effortless economy seals your legend across every southern sietch—ensuring that when you summon the Naibs against the Emperor, no chief will dare refuse.",
                        "next": "b1_a11_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a05_e24",
        "title": "The Name Spoken in the Erg",
        "prose": (
            "As violet twilight cools the southern bled and the second moon lifts its pale mouse-shadow over the horizon, Paul releases the hooks in clean sequence. "
            "With a long, shuddering sigh of displaced sand, the exhausted grandfather Maker burrows back into the dark abyss, leaving silence and rich melange-scent across the flat. "
            "Stilgar strikes his drawn crysknife to his brow before forty kneeling Fremen: \"You are a Sandrider, Muad'Dib!\"—while Chani and Jessica watch a boy cross an invisible threshold into war."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Accept full Sandrider standing and turn the troop's eyes toward Harkonnen spice-harvesters.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A fierce chorus of drawn crysknives rings beneath the rising stars as Stilgar pledges Tabr's raiders to choke Baron Harkonnen's melange quotas across every northern basin.",
                        "next": "b1_a06_e08",
                    },
                    {
                        "text": "Jessica whispers darkly at the edge of the camp that striking the harvesters too boldly will draw Imperial Sardaukar down upon the southern sietches before Tabr is ready.",
                        "next": "b1_a06_e01",
                    },
                    {
                        "text": "The desert welcomes its new war-chief with open arms, while far above the silent horizon you already see the smoke of Arrakeen rising through the cracked Shield Wall.",
                        "next": "b1_a11_e08",
                    },
                ],
            },
            {
                "text": "Hold the silence beneath the second moon and swear to fight only for Dune's liberation.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani clasps your gritty hand beneath the pale moonlight as Stilgar bows gravely, embracing a war-leader who vows to free Arrakis rather than enslave off-world stars.",
                        "next": "b1_a06_e01",
                    },
                    {
                        "text": "Hot-blooded raiders mutter among the dunes that the Padishah Emperor sent Sardaukar to butcher Fremen, and peace cannot live while Corrino banners still fly in space.",
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": "Your vow calms Jessica's deepest dread for one twilight hour, even as prescient shadows warn that the legend of Muad'Dib now runs faster than any single oath.",
                        "next": "b1_a06_e08",
                    },
                ],
            },
            {
                "text": "Send word across all southern sietches that Reverend Mother Jessica and Muad'Dib summon a united front.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar dispatches distrans-bearing couriers across the dark erg at once, linking scattered water-tribes into a single disciplined desert nation answering Sietch Tabr's call.",
                        "next": "b1_a11_e08",
                    },
                    {
                        "text": "Stilgar cautions that proud southern Naibs will test both your blade and Jessica's Reverend Mother authority before kneeling to any unified command under Tabr's banner.",
                        "next": "b1_a06_e08",
                    },
                    {
                        "text": "Jessica meets your eyes across the flickering camp-glow and recognizes the final birth of a Kwisatz Haderach state—far beyond the Sisterhood's leash and beyond mortal return.",
                        "next": "b1_a06_e01",
                    },
                ],
            },
        ],
    },
]
