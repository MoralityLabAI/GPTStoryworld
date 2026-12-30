"""Book I (Dune) · Arc 01: Castle Caladan, the Gom Jabbar, Mentat & Voice Lessons, and Heighliner Crossing.

24 bespoke SweepWeave 0.1.9 encounters (b1_a01_e01 .. b1_a01_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b1_a01_e01",
        "title": "Storm Lanterns of Castle Caladan",
        "prose": (
            "\"Every great house mistakes the hush before departure for peace, forgetting that an imperial seal weighs heaviest on the night before ships lift.\" "
            "—from Caladan Reflections by the Princess Irulan. "
            "Warm rain lashes the leaded glass of Castle Caladan while transport crates crowd the ancestral galleries. "
            "Fifteen years of sea-mist, olive groves, and Atreides stone end this week by Imperial decree: Arrakis is now your father's fief. "
            "Before dawn, Lady Jessica waits outside your chamber beside a hooded stranger whose shadow smells of old incense and dry parchment."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Feign heavy sleep until you map the old woman's breathing rhythm and cadence.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through half-closed lashes you catalogue the visitor's stiff knee and dry whisper before rising calm, noting Jessica's flicker of quiet pride as she draws the door wide.",
                        "next": "b1_a01_e02",
                    },
                    {
                        "text": "The old woman's sharp chuckle pierces your feigned slumber instantly, calling you out for playing sly games while Jessica tightens her jaw against a cold Bene Gesserit rebuke.",
                        "next": "b1_a01_e03",
                    },
                    {
                        "text": "Pretending sleep buys three seconds to overhear Jessica's guarded murmur about a breeding schedule, revealing that tonight's test measures her obedience as much as your own spine.",
                        "next": "b1_a01_e04",
                    },
                ],
            },
            {
                "text": "Rise in Atreides dress tunic and greet the Imperial visitor with ducal formality.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your steady posture and measured bow honor House Atreides before a Truthsayer of the Emperor, earning a grudging nod from the hooded crone and an approving glance from Jessica.",
                        "next": "b1_a01_e02",
                    },
                    {
                        "text": "The Reverend Mother dismisses courtly polish with a dry rasp, warning that Landsraad manners will not keep a boy alive once the arid wind of Dune strips away decorum.",
                        "next": "b1_a01_e04",
                    },
                    {
                        "text": "While your formal greeting satisfies protocol, Jessica's fingers twitch a hidden signet code against her robe, silently cautioning that politeness masks the poison hidden in this room.",
                        "next": "b1_a01_e03",
                    },
                ],
            },
            {
                "text": "Question Jessica directly about why a Bene Gesserit elder arrives under night rain.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica answers in taut, stripped phrases that acknowledge your right to know, preparing your nerves for the coming trial rather than shielding you like an untested child.",
                        "next": "b1_a01_e04",
                    },
                    {
                        "text": "Before Jessica can finish, the Reverend Mother snaps a curt silence across the threshold, reminding you that an heir who demands explanations too early shows dangerous impatience.",
                        "next": "b1_a01_e03",
                    },
                    {
                        "text": "Your blunt question uncovers the hairline tremor beneath Jessica's calm exterior, proving she fears the Reverend Mother's judgment even more than she fears Harkonnen assassins waiting on Dune.",
                        "next": "b1_a01_e02",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-index the crone's Guild arrival seal, spice-tainted breath, and Jessica's stance before speaking.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "In two heartbeats you deduce she is Emperor Shaddam's own Truthsayer arriving on secret Sisterhood business, startling the Reverend Mother into appraising you as a genuine Mentat prospect.",
                        "next": "b1_a01_e02",
                    },
                    {
                        "text": "Your rapid deduction narrows her eyes to flint; she warns that cold computation without prana-bindu discipline creates clever animals rather than humans fit to govern an empire.",
                        "next": "b1_a01_e03",
                    },
                    {
                        "text": "The Mentat projection locks onto a chilling omission: your father was deliberately left uninformed tonight, confirming that the Sisterhood claims jurisdiction over your bloodline above the Duke.",
                        "next": "b1_a01_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e02",
        "title": "The Box of Green Metal",
        "prose": (
            "\"The animal flees the snare by gnawing its limb; the human endures fire to study the hunter.\" "
            "—from Wallach IX Novitiate Maxims. "
            "Inside the firelit morning room, Reverend Mother Gaius Helen Mohiam holds a dull green cube and raises a meta-cyanide needle to your neck. "
            "She commands your right hand into the dark aperture while Jessica retreats past the cedar door, face pale as surf. "
            "First the box yields tingling cold; then charring heat blooms across your knuckles and climbs toward bone."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Anchor your mind in the Litany Against Fear and endure the nerve-induction blaze.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Syllable by measured syllable you let the white agony pass over your mind like wind over stone, forcing Mohiam to withdraw the gom jabbar in shaken wonder.",
                        "next": "b1_a01_e05",
                    },
                    {
                        "text": "Sweat beads cold along your temples as the heat peaks toward imagined ash; you keep your hand inside, though Mohiam mutters that pride nearly cracked your breathing rhythm.",
                        "next": "b1_a01_e06",
                    },
                    {
                        "text": "When you draw your unscathed hand back into the firelight, you realize the Sisterhood never tests merely for humanity—they measure how much agony a future tool can bear.",
                        "next": "b1_a01_e07",
                    },
                ],
            },
            {
                "text": "Stare straight into Mohiam's shadowed eyes and turn hatred into an iron shield.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold fury steadies your wrist inside the dark slot until the Reverend Mother blinks first, recognizing an Atreides will too stubborn to bend before Wallach IX decrees.",
                        "next": "b1_a01_e06",
                    },
                    {
                        "text": "Mohiam twists the induction dial a fraction higher, mocking your hot-blooded glare and lecturing that wrath is merely fear wearing a ducal hawk crest over its mouth.",
                        "next": "b1_a01_e07",
                    },
                    {
                        "text": "Survival through rage earns your reprieve, yet Jessica's pale recoil when she re-enters tells you that an angry Kwisatz Haderach terrifies the Sisterhood far more than a dead one.",
                        "next": "b1_a01_e05",
                    },
                ],
            },
            {
                "text": "Partition your awareness like a Mentat, treating the searing nerves as faulty telemetry.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "By reducing the phantom roasting flesh to calibrated nerve impulses, you hold perfectly still until Mohiam lifts the poisoned needle and admits no boy has endured more.",
                        "next": "b1_a01_e05",
                    },
                    {
                        "text": "Detachment dulls the first crescendo, yet a sudden spike jolts your collarbone toward the needle before sheer stubbornness locks your shoulder back into rigid immobility.",
                        "next": "b1_a01_e07",
                    },
                    {
                        "text": "Treating pain as data leaves you chillingly numb once the box powers down, making you wonder how much human warmth a ruler can amputate before becoming a machine.",
                        "next": "b1_a01_e06",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Slow your pulse via prana-bindu control and redirect the nerve storm through breath.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your carotid pulse drops beneath Mohiam's watching thumb as prana-bindu mastery turns screaming fire into distant static; she lowers the needle whispering that Jessica taught you forbidden arts.",
                        "next": "b1_a01_e05",
                    },
                    {
                        "text": "Mohiam detects your metabolic shift and snaps the needle closer, furious that a male heir wields Sisterhood nerve discipline before he has even left his nursery battlements.",
                        "next": "b1_a01_e06",
                    },
                    {
                        "text": "Holding sovereign mastery over your own sympathetic nerves breaks the test's hidden spell: you feel how close the Reverend Mother came to killing you out of ancient fear.",
                        "next": "b1_a01_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e03",
        "title": "Caverns Behind Waking Eyes",
        "prose": (
            "Rain drumming on the slate roof fades as Mohiam leans forward, her ancient rings clicking against the carved chair arm. "
            "She probes the waking dreams that have haunted you since winter: a cavern lit by blue glowglobes, a dark-eyed desert girl offering quiet water, and voices chanting a name you have never borne. "
            "Jessica stands rigid beside the hearth, torn between maternal loyalty and the Sisterhood's dread of an unbridled oracle."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Describe the cavern and the desert girl honestly, testing Mohiam's reaction to truth.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "At your mention of blue-within-blue eyes and underground water, Mohiam's breath catches audibly, confirming your fragments touch real currents waiting beneath the dunes of Arrakis.",
                        "next": "b1_a01_e07",
                    },
                    {
                        "text": "The Reverend Mother dismisses prophetic fever as dangerous vanity, scolding Jessica for feeding a boy's imagination with romantic legends before the desert teaches him thirst.",
                        "next": "b1_a01_e06",
                    },
                    {
                        "text": "Speaking the vision aloud reveals a subtle deceit: Mohiam pretends skepticism while memorizing every detail of the cavern, clearly weighing whether to claim or erase your sight.",
                        "next": "b1_a01_e08",
                    },
                ],
            },
            {
                "text": "Downplay the visions as ordinary nightmares brought on by fever and upheaval.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "You keep your vocal register flat enough to pass a Truthsayer's ear by stating only partial truth, buying precious room to understand your dreams without Sisterhood handlers.",
                        "next": "b1_a01_e08",
                    },
                    {
                        "text": "Mohiam hears the withheld edge in your cadence and warns sharply that half-truths spoken to a Truthsayer only advertise what a young lord is desperate to hide.",
                        "next": "b1_a01_e06",
                    },
                    {
                        "text": "Shielding your dreams from Mohiam succeeds, yet Jessica's troubled frown shows she now doubts whether you will confide in her once Arrakis strips away Caladan's certainties.",
                        "next": "b1_a01_e07",
                    },
                ],
            },
            {
                "text": "Ask Mohiam directly about the Kwisatz Haderach and the place women cannot look.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Startled by your audacity, the Reverend Mother reluctantly speaks of the male memory-abyss that kills every aspirant who tries to bridge both bloodlines without preparation.",
                        "next": "b1_a01_e08",
                    },
                    {
                        "text": "Mohiam snaps her knuckles on the armrest and refuses to indulge boyish myth-making, reminding you that House Atreides faces knives in the dark long before cosmic destiny.",
                        "next": "b1_a01_e06",
                    },
                    {
                        "text": "Her tight silence around the word 'breeding' exposes the truth beneath the philosophy: the Bene Gesserit do not seek a savior, only a controllable key to the Imperial throne.",
                        "next": "b1_a01_e07",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the cold thread of the dream right now and name a detail Mohiam conceals.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "For one vertiginous heartbeat you see the red-dusted stone of Arrakeen and name the Duke's peril aloud; Mohiam goes rigid, whispering that the waters of time already stir.",
                        "next": "b1_a01_e07",
                    },
                    {
                        "text": "The glimpse shears past like blown grit, leaving your skull throbbing while Mohiam seizes your wrist to warn that ungrounded oracle sight devours the mind that chases it.",
                        "next": "b1_a01_e08",
                    },
                    {
                        "text": "In the split-second flash you catch not only Arrakis's heat, but Mohiam's own private bargain with the Emperor—proving the Sisterhood already writes your father off as dead.",
                        "next": "b1_a01_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e04",
        "title": "A Concubine's Defiance",
        "prose": (
            "Once Reverend Mother Mohiam's cloak vanishes down the rain-slick gallery, the torchlight narrows around Jessica. "
            "Her knuckles are pale where she grips the stone sill overlooking the dark Caladan sea. "
            "She confesses what the Sisterhood forbade her to speak: she was ordered to bear Duke Leto only daughters to close a ninety-generation genetic weave, yet love for your father moved her to defy Wallach IX and give him a son."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Golden_Path",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Stand beside her choice and swear House Atreides will never become a Sisterhood ledger.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Warmth returns to Jessica's eyes as she clasps your shoulder, promising to arm you with every secret discipline of the Sisterhood before the Heighliner lifts from orbit.",
                        "next": "b1_a01_e08",
                    },
                    {
                        "text": "Jessica appreciates your fierceness yet shakes her head somberly, warning that swearing defiance in a warm castle is easy before Landsraad politics and Baron Harkonnen test your oath.",
                        "next": "b1_a01_e07",
                    },
                    {
                        "text": "Her grateful embrace conceals a deeper arithmetic: even in rebelling against Wallach IX, she still harbors secret pride that her son might prove to be their promised Kwisatz Haderach.",
                        "next": "b1_a01_e09",
                    },
                ],
            },
            {
                "text": "Ask what hidden bloodlines were meant to join if she had borne a daughter.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica hesitates before whispering that an Atreides daughter was earmarked to wed a Harkonnen heir, illuminating the chilling ruthlessness of Bene Gesserit peace-making through blood.",
                        "next": "b1_a01_e09",
                    },
                    {
                        "text": "She cuts off the inquiry with a practiced Bene Gesserit mask, insisting some genealogies are safer buried beneath Caladan stone while your father prepares for war.",
                        "next": "b1_a01_e08",
                    },
                    {
                        "text": "Watching her gaze slide away from your eyes tells you more than any answer—some portion of her own ancestry remains a sealed wound she dares not name aloud.",
                        "next": "b1_a01_e07",
                    },
                ],
            },
            {
                "text": "Remind her that whatever Mohiam decrees, survival on Arrakis demands steel before prophecy.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica nods with crisp respect, acknowledging that Duncan Idaho's scouts and Gurney's blades must anchor any mystic heritage if your father's household is to weather Dune.",
                        "next": "b1_a01_e07",
                    },
                    {
                        "text": "She warns that mere swordsmen die blind in the Imperium; without the subtle arts of Voice and observation, Atreides valor will shatter against Harkonnen treachery.",
                        "next": "b1_a01_e08",
                    },
                    {
                        "text": "Your pragmatism calms her openly, yet you catch her glancing toward the packed filmbooks of Dr. Yueh, quietly calculating which allies inside the castle she truly trusts.",
                        "next": "b1_a01_e09",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch gentle steadiness beneath your words to release the grief knotted in Jessica's throat.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Her shoulders drop a full inch before she realizes you used Voice on her; astonished rather than angry, she whispers that you are ready for advanced resonance lessons.",
                        "next": "b1_a01_e08",
                    },
                    {
                        "text": "Instantly recognizing the harmonic nudge, Jessica snaps her own training counter-tone into place and chides you never to aim the Voice carelessly at one who shaped your breath.",
                        "next": "b1_a01_e09",
                    },
                    {
                        "text": "The brief vocal opening exposes a painful truth behind her composed smile: she loves your father fiercely, yet still mourns the unbroken sisterhood she surrendered for his house.",
                        "next": "b1_a01_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e05",
        "title": "Sapho Stains and Broken Quotas",
        "prose": (
            "\"Calculation never invents courage, yet courage without calculation merely buys an enemy cleaner steel.\" "
            "—from War-Room Ledgers of Thufir Hawat. "
            "Thufir Hawat's cranberry-stained lips move silently as he lays out CHOAM spice manifests across the slate map table. "
            "Three generations of Atreides Master of Assassins stand behind his weathered eyes, yet the Arrakis ledger makes even his iron fingers drum. "
            "Equipment maintenance records vanish in Harkonnen fires, Guild transport rates triple overnight, and imperial tax tallies leave no margin for honest survival."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Trace the CHOAM harvest shortfalls to expose the Emperor's silent collusion with Baron Harkonnen.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Hawat's eyes gleam beneath his white brows as your inference matches his own bleak tree: Shaddam IV fears Leto's popularity in the Landsraad and hands him a poisoned throne.",
                        "next": "b1_a01_e10",
                    },
                    {
                        "text": "The old Mentat taps the parchment impatiently, warning that accusing the Padishah Emperor without proof invites Sardaukar blades long before a single harvester touches sand.",
                        "next": "b1_a01_e11",
                    },
                    {
                        "text": "As Hawat praises your geopolitical reach, you notice he leaves one cipher column folded under his elbow—an internal security doubt he has not yet shared with the Duke.",
                        "next": "b1_a01_e12",
                    },
                ],
            },
            {
                "text": "Focus the briefing on desert manpower and how Fremen fighters could offset Sardaukar legions.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Hawat nods slowly, conceding that desert survival breeds warriors far tougher than city garrisons if Duncan Idaho can win their naibs before Harkonnen agents poison the wells.",
                        "next": "b1_a01_e10",
                    },
                    {
                        "text": "Skepticism creases the Mentat's leather cheeks; he reminds you that Imperial census estimates count the Fremen as scattered nomads too fractured to swing a Great House war.",
                        "next": "b1_a01_e12",
                    },
                    {
                        "text": "Mentioning Fremen numbers triggers a sudden flicker in Hawat's calculations—he realizes Harkonnen census figures were deliberately falsified, though even he underestimates how deeply.",
                        "next": "b1_a01_e11",
                    },
                ],
            },
            {
                "text": "Challenge Hawat to build a counter-trap that turns Baron Harkonnen's greed against Giedi Prime.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "A wolfish grin cracks Hawat's stern mask as he sketches a daring raid on Harkonnen spice reserves stored off-world, eager to teach the Baron that hawks still have talons.",
                        "next": "b1_a01_e11",
                    },
                    {
                        "text": "Hawat checks your zeal with dry realism, stressing that reckless raids exhaust Guild credit faster than melange flows when House Atreides barely controls its own landing pads.",
                        "next": "b1_a01_e10",
                    },
                    {
                        "text": "Watching Hawat relish offensive Kanly plans reveals his blind spot: a veteran of old feuds expects open daggers and sabotage, not betrayal disguised as domestic mercy.",
                        "next": "b1_a01_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Recompute the Guild freight surcharge against spice stockpiles to pinpoint the exact trap window.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your triple-variable projection nails the Harkonnen strike window within ninety days of landfall; Hawat stares in hushed awe, declaring Duke Leto's secret Mentat training is already bearing fruit.",
                        "next": "b1_a01_e10",
                    },
                    {
                        "text": "Hawat tests your projection with three ruthless edge cases, forcing you to refine the spice-bribe variable while praising the iron speed of your emerging analytic discipline.",
                        "next": "b1_a01_e11",
                    },
                    {
                        "text": "Completing the computation exposes a terrifying asymmetry: the Spacing Guild is charging Baron Harkonnen fifty times standard troop-lift tariffs, meaning Corrino gold quietly underwrites your house's murder.",
                        "next": "b1_a01_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e06",
        "title": "The Slow Blade of Gurney Halleck",
        "prose": (
            "The practice room smells of oiled hardwood, salt air, and the sharp ozone tang of activated Holtzman body shields. "
            "Gurney Halleck's inkvine scar pulses purple as he tosses you a live kindjal instead of a blunted training foil, his lumpish face grinning like a troubadour at a hanging. "
            "\"Not in the mood?\" he barks, lunging straight inside your guard with dazzling control. "
            "\"Mood is a thing for cattle and loveplay, young master—not fighting Harkonnens!\""
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Feint fast to trigger his shield wall, then drop speed to slip the blade through.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your decelerated point kisses Halleck's collar beneath the shimmering barrier; he laughs aloud and quotes the Orange Catholic Bible, declaring your wrist almost ready for Dune.",
                        "next": "b1_a01_e12",
                    },
                    {
                        "text": "Gurney's left forearm catches your wrist half a hair past the barrier, bruising your thumb to prove that knowing the slow-blade rule never replaces split-second footwork.",
                        "next": "b1_a01_e11",
                    },
                    {
                        "text": "Slipping past his guard earns his grin, yet you sense the subtle lag in his left knee—a reminder that even House Atreides's fiercest lion carries old Harkonnen slave-pit scars.",
                        "next": "b1_a01_e13",
                    },
                ],
            },
            {
                "text": "Press a relentless offensive flurry to test whether fury can break a veteran's rhythm.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You force Halleck back three paces along the scarred planks before his shield flashes white, winning a gruff nod for ferocity that no court fencer ever dares unleash.",
                        "next": "b1_a01_e11",
                    },
                    {
                        "text": "Every rapid slash bounces harmlessly off his Holtzman field until Gurney sweeps your boots into the matting, growling that blind heat gets boys gutted by calmer men.",
                        "next": "b1_a01_e12",
                    },
                    {
                        "text": "Your wild assault sparks a cold shadow across Gurney's scar; for one instant you see how desperately he craves Harkonnen blood—an appetite that could blind his judgment later.",
                        "next": "b1_a01_e13",
                    },
                ],
            },
            {
                "text": "Lower your point after the parry and ask what shields mean in open Arrakeen desert.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Gurney pauses thoughtfully, admitting that shield harmonics drive giant sandworms into killing frenzy—meaning every Atreides soldier must unlearn half his reflex speed in the open erg.",
                        "next": "b1_a01_e13",
                    },
                    {
                        "text": "He raps your guard back up with the flat of his blade, snarling that philosophy belongs beside the baliset while live steel is still hovering two inches from your ribs.",
                        "next": "b1_a01_e12",
                    },
                    {
                        "text": "Your question catches Halleck off guard: he realizes nobody in Caladan's command staff has yet retrained the legions for unshielded combat, leaving a lethal gap in Atreides doctrine.",
                        "next": "b1_a01_e11",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Shift into prana-bindu micro-acceleration and slide inside Halleck's blind arc untouched.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You seem to vanish across two paces and tap the nape of Halleck's neck with slowed steel; Gurney blinks in stunned delight, asking what phantom speed Lady Jessica taught you.",
                        "next": "b1_a01_e12",
                    },
                    {
                        "text": "Startled by your unnatural burst, Halleck throws himself into a desperate defensive roll and snaps that witch-speed will make Atreides guards uneasy if they do not understand its source.",
                        "next": "b1_a01_e11",
                    },
                    {
                        "text": "Defeating your own weapons master cleanly leaves a strange chill between you: Gurney laughs it off, yet realizes his young duke is already outgrowing mortal swordplay.",
                        "next": "b1_a01_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e07",
        "title": "Ginaz Steel for the Deep Bled",
        "prose": (
            "Duncan Idaho kneels beside an open travel chest in the east courtyard, checking water-seal clips and polishing a black-hilted Ginaz sword while sea-gulls wheel overhead. "
            "Duke Leto has chosen him to fly ahead of the main household to Arrakis, slip past Harkonnen spies, and seek parley with the mysterious Fremen of the deep desert. "
            "His dark curls glisten with Caladan mist, and his grin holds the quiet fire of a man riding willingly into legend."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Urge Duncan to approach the Fremen as equals in honor rather than imperial subjects.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan clasps your forearm warmly, swearing he will drink whatever bitter water the desert folk offer and judge them by their courage rather than Imperial tax maps.",
                        "next": "b1_a01_e14",
                    },
                    {
                        "text": "He nods with loyal amusement, reminding you that proud desert tribes may answer courtesy with a blade first until an off-worlder proves he can bleed without whining.",
                        "next": "b1_a01_e12",
                    },
                    {
                        "text": "Your counsel strikes deeper than expected: Duncan's quiet stare reveals he already feels half-estranged from soft Landsraad courts and hungers for a harsher, cleaner measure of loyalty.",
                        "next": "b1_a01_e13",
                    },
                ],
            },
            {
                "text": "Ask Duncan to map hidden smuggling routes and weak points around Arrakeen's shield wall.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan tucks a blank ridulian cipher strip into his boot, promising to deliver clean terrain sketches and garrison counts the moment your father's shuttle touches down.",
                        "next": "b1_a01_e13",
                    },
                    {
                        "text": "He frowns slightly at the strictly tactical focus, noting that maps mean nothing without desert guides who know where storms bury rock escarpments overnight.",
                        "next": "b1_a01_e14",
                    },
                    {
                        "text": "Discussing Arrakeen's defenses makes Duncan mention Harkonnen payoffs to Guild weather agents—confirming nobody above Arrakis is permitted to keep orbital eyes on the south.",
                        "next": "b1_a01_e12",
                    },
                ],
            },
            {
                "text": "Spar one last unshielded exchange with Duncan to commit his Ginaz footwork to memory.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Steel rings crisp across the wet flagstones until you match his pivot beat for beat; Duncan salutes with laughing eyes and bids you keep your guard high on Dune.",
                        "next": "b1_a01_e12",
                    },
                    {
                        "text": "His blistering Swordmaster riposte sends your practice blade clattering against a stone planter, driving home how much ground separates royal talent from true Ginaz lethality.",
                        "next": "b1_a01_e13",
                    },
                    {
                        "text": "As your blades lock, a sudden cold tremor crosses your chest—an unbidden certainty that Duncan's devotion to House Atreides will outlast your own lifetime by millennia.",
                        "next": "b1_a01_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e08",
        "title": "Register of the Commanded Heart",
        "prose": (
            "Glass conservatory domes catch the gray Atlantic light while rain blurs the palm fronds outside. "
            "Lady Jessica sets a porcelain carafe between you and bids you study the minute tremor in a steward's jaw before issuing a single word. "
            "The Bene Gesserit Voice is not brute volume, she reminds you, but acoustic surgery—striking the precise resonant frequency where a listener's own hidden fear or vanity compels immediate obedience."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Practice the calm, low-register pitch on a summoned castle guard without crossing ethical bounds.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The guard sets down his halberd and pours water before blinking in mild surprise, while Jessica commends your clean modulation and disciplined refusal to humiliate a loyal servant.",
                        "next": "b1_a01_e14",
                    },
                    {
                        "text": "Your tone grazes half a semitone too high, leaving the sentry stiffly confused rather than compelled; Jessica instructs you to listen longer before ever striking a human chord.",
                        "next": "b1_a01_e13",
                    },
                    {
                        "text": "Even a mild command leaves the guard looking faintly unsettled as he departs, exposing how easily an Atreides ruler could turn loyal devotion into hollow puppetry.",
                        "next": "b1_a01_e15",
                    },
                ],
            },
            {
                "text": "Ask Jessica how to resist another master's Voice before learning to compel others.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Jessica smiles with sharp approval and drills you in inner-ear detachment and breath anchors, arming your mind against Imperial Truthsayers and hidden Sisterhood envoys alike.",
                        "next": "b1_a01_e15",
                    },
                    {
                        "text": "She fires a sudden whip-crack command that jerks your hand halfway to your belt before you catch yourself, proving defense demands vigilance even against your own mother.",
                        "next": "b1_a01_e14",
                    },
                    {
                        "text": "Learning counter-resonance makes you hear the subtle velvet conditioning Jessica herself uses at court—forcing you to wonder how often your father's household moved to her hidden music.",
                        "next": "b1_a01_e13",
                    },
                ],
            },
            {
                "text": "Question whether governing through vocal compulsion degrades the honor Duke Leto represents.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Jessica folds her hands gravely, answering that honor preserves a house in peacetime while unseen leverage preserves a bloodline when empires conspire to smother it in dust.",
                        "next": "b1_a01_e13",
                    },
                    {
                        "text": "Her expression cools into Bene Gesserit granite as she warns that squeamish princes make tidy martyrs for Baron Harkonnen's tax collectors and Imperial historians.",
                        "next": "b1_a01_e15",
                    },
                    {
                        "text": "Your moral challenge lingers unspoken in the humid glasshouse: Jessica's glance at the sea betrays her own longing for a life where survival did not require manipulating every heartbeat.",
                        "next": "b1_a01_e14",
                    },
                ],
            },
            {
                "text": "[VOICE] Lock onto Jessica's guarded cadence and command her to hand you the sealed Bene Gesserit primer.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Jessica's fingers actually lift the silver-bound primer an inch from the slate before her own training breaks the spell; breathless, she yields the book with fierce, unsettled respect.",
                        "next": "b1_a01_e14",
                    },
                    {
                        "text": "She parries your pitch mid-syllable with an icy counter-chord that freezes your chest, warning that testing an adept without mastery invites shattering backlash.",
                        "next": "b1_a01_e15",
                    },
                    {
                        "text": "Breaking past her reflex even for a half-second reveals a startling crack in the Sisterhood's hierarchy—Jessica realizes she is no longer tutoring a boy, but a potential sovereign.",
                        "next": "b1_a01_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e09",
        "title": "Filmbooks of Sand and Diamond",
        "prose": (
            "In the quiet library above the cloister, Dr. Wellington Yueh threads luminous filmbooks into a brass projector, his slender hands steady beneath the black Imperial Conditioning diamond tattooed on his forehead. "
            "Golden dunes flicker across the wall: stillsuits reclaiming sweat and breath, hundred-meter sandworms surging through spice blows, and stunted creosote clinging to rock. "
            "Yet whenever Yueh speaks of Harkonnen cruelty, his mouth compresses around a private, hollow grief."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Study the desert flora and water-reclamation plates intently, asking how life endures there.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Yueh brightens subtly as he projects botanical plates of saguaro, desert hawk, and sand-trout moisture sacs, feeding your hunger to understand Dune as a living system rather than a mine.",
                        "next": "b1_a01_e14",
                    },
                    {
                        "text": "He gently steers the lens back toward Imperial medical cautions—heatstroke, wind-scour, and spice-allergy shock—reminding you that poetry about ecology will not cool a blistered lung.",
                        "next": "b1_a01_e16",
                    },
                    {
                        "text": "While reviewing the water tables, Yueh slips a pocket Orange Catholic Bible into your palm, his eyes glistening with a sorrow far too raw for mere scholar's farewell.",
                        "next": "b1_a01_e15",
                    },
                ],
            },
            {
                "text": "Ask Yueh gently about his Bene Gesserit wife Wanna and what the Harkonnens did to her.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your compassion lowers the physician's guard for one fragile instant; he speaks softly of Wanna's laughter and slips you a coded survival note about stillsuit fittings before recovering.",
                        "next": "b1_a01_e15",
                    },
                    {
                        "text": "Yueh recoils as though touched by a bare blade, snapping the filmbook shutter closed and begging you never to dredge up wounds that Suk conditioning cannot medicate.",
                        "next": "b1_a01_e16",
                    },
                    {
                        "text": "Hearing Wanna's name makes his thumb trace the diamond on his brow twice—an involuntary tic that plants the first faint seed of doubt about whether Imperial Conditioning is truly unbreakable.",
                        "next": "b1_a01_e14",
                    },
                ],
            },
            {
                "text": "Interrogate the sandworm schematics to calculate how worms disrupt Harkonnen spice harvesting.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Yueh lays out carryall lift times and crawler vibration signatures cleanly, confirming that spice extraction hinges entirely on air discipline and lightning recovery before a maker strikes.",
                        "next": "b1_a01_e16",
                    },
                    {
                        "text": "The doctor warns that Imperial field manuals omit half the truth about deep-erg worms because no Harkonnen surveyor ever survived long enough to measure the largest specimens.",
                        "next": "b1_a01_e14",
                    },
                    {
                        "text": "Watching Yueh recite carryall failure rates with mechanical detachment leaves an uneasy echo: he speaks of House Atreides's spice future in the past tense before you have even boarded.",
                        "next": "b1_a01_e15",
                    },
                ],
            },
            {
                "text": "[MENTAT] Measure Yueh's micro-sweat, pulse cadence, and clipped syntax around the Harkonnen film plates.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every physiological marker screams acute coercive dread rather than ordinary hatred; you log the anomaly in silent Mentat memory, vowing to watch the physician closely once Arrakeen's shields go up.",
                        "next": "b1_a01_e15",
                    },
                    {
                        "text": "Your relentless clinical gaze rattles Yueh enough that he cuts the briefing short, leaving you with jagged suspicion but zero concrete proof that would survive Thufir Hawat's scorn.",
                        "next": "b1_a01_e14",
                    },
                    {
                        "text": "The deduction strikes an ironic wall: your own Mentat logic flags Suk Conditioning as inviolable, blinding even sharp computation to how Baron Harkonnen twisted love into a lever.",
                        "next": "b1_a01_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e10",
        "title": "Beneath the Salusan Bull",
        "prose": (
            "\"Nobility is tested not when landsraad banners cheer, but when a father hands his son an empire already mined with powder.\" "
            "—from Atreides House Chronicles by the Princess Irulan. "
            "In the stripped great hall, the black head of the Salusan bull that gored your grandfather still lowers over the hearth beside your father's oil portrait. "
            "Duke Leto looks older than his olive-skinned calm usually admits. "
            "He places both hands on your shoulders, confesses openly that Arrakis is a calculated Imperial trap, and speaks softly of forging 'desert power' before Baron Harkonnen closes the jaws."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Accept your father's secret Mentat-Duke path and swear to shoulder the strategic burden beside him.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Relief softens the etched lines beside Leto's hawk nose as he admits you to the senior strategy council, entrusting you with the contingency ciphers meant for his heir.",
                        "next": "b1_a01_e17",
                    },
                    {
                        "text": "Leto grips your arm firmly and cautions that accepting a Mentat's cold crown carries a heavy solitude—one that nearly broke your grandfather under Landsraad applause.",
                        "next": "b1_a01_e18",
                    },
                    {
                        "text": "Your pledge steadies the Duke, yet his quiet glance up at the dead bull's horns betrays a sobering premonition: he already suspects his son will have to survive him.",
                        "next": "b1_a01_e19",
                    },
                ],
            },
            {
                "text": "Ask why he will not simply flee into renegade exile beyond the Imperium with House Atreides intact.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Leto answers without anger, explaining that a Duke belongs to his people and that running to Tupile would abandon every Atreides family and Fremen tribe to Harkonnen whips.",
                        "next": "b1_a01_e19",
                    },
                    {
                        "text": "Pride flashes briefly in his gray eyes as he rejects exile beneath the ancestral bull, reminding you that House Atreides never surrenders its Landsraad banner without answering the challenge.",
                        "next": "b1_a01_e17",
                    },
                    {
                        "text": "Asking the forbidden question reveals Leto's hidden exhaustion: for half a breath he actually weighs the peace of an unnamed sanctuary before duty locks his spine upright again.",
                        "next": "b1_a01_e18",
                    },
                ],
            },
            {
                "text": "Promise to learn the ways of Dune's people until desert power surpasses any Imperial legion.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Leto's tired smile breaks genuine and warm; he cites Duncan's early dispatches and vows that on Arrakis, House Atreides will rule through earned loyalty rather than water-sellers' extortion.",
                        "next": "b1_a01_e18",
                    },
                    {
                        "text": "He nods cautiously, warning that courting desert fanatics too boldly may trigger Emperor Shaddam's panic faster than Atreides shields can lock around Arrakeen.",
                        "next": "b1_a01_e19",
                    },
                    {
                        "text": "Your vow echoes strangely beneath the cavernous rafters, leaving you with a sudden cold insight: desert power is not a sword a Duke merely lifts—it reshapes the hand that holds it.",
                        "next": "b1_a01_e17",
                    },
                ],
            },
            {
                "text": "[MENTAT] Map the exact three-way balance between Emperor, Guild, and CHOAM to propose a survival lever.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "When you prove that whoever can threaten spice production controls both Guild and Throne, Leto freezes in stunned silence—realizing his fifteen-year-old son just saw the true fulcrum of the Imperium.",
                        "next": "b1_a01_e17",
                    },
                    {
                        "text": "Leto admires your razor-sharp synthesis yet warns fiercely against breathing a word of spice-hostage leverage where Guild ears or CHOAM auditors might detect the threat.",
                        "next": "b1_a01_e18",
                    },
                    {
                        "text": "Laying bare the naked spice lever chills even your father's gaze: you suddenly grasp that winning this game requires becoming something far more terrible than an honorable Duke.",
                        "next": "b1_a01_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e11",
        "title": "The Baron's Ledger of Rust",
        "prose": (
            "A courier capsule bearing the ram's-head wax of House Harkonnen lies cracked open on the slate council table beside an insulting formal inventory. "
            "Baron Vladimir Harkonnen has formally invoked Kanly—vendetta under the Great Convention—while legally stripping Arrakis of every serviceable carryall, spice crawler, and repair part. "
            "His attached diplomatic envoy waits in the lower rotunda, reeking of Giedi Prime musk and veiled laughter."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Voice",
        "npc": "char_harkonnen",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Send back a terse, ironbound Atreides acceptance of Kanly witnessed by the Judge of the Change.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The formal Landsraad seal turns Harkonnen spite into documented legal default, stripping the envoy's smirk and forcing the Imperial Change Judge to record the missing harvesters.",
                        "next": "b1_a01_e18",
                    },
                    {
                        "text": "The Harkonnen herald bows with oily theatricality, reminding the court that legal records never repaired a burnt turbine when CHOAM penalties come due at month's end.",
                        "next": "b1_a01_e20",
                    },
                    {
                        "text": "While your formal answer upholds Great Convention forms, you notice the envoy's gaze lingers on the castle's domestic corridors—confirming his real errand was activating a sleeper asset.",
                        "next": "b1_a01_e19",
                    },
                ],
            },
            {
                "text": "Inspect the sabotaged Harkonnen equipment manifest closely to strip salvageable schematics before departure.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Cross-checking serial codes exposes three hidden Ixian compressor caches the Harkonnens forgot to scrub from old freight logs, giving Atreides engineers a vital margin on Arrakis.",
                        "next": "b1_a01_e19",
                    },
                    {
                        "text": "Hours of dry audit reveal mostly rusted husks and forged maintenance stamps, leaving your temper raw over how thoroughly Baron Harkonnen bled the planet dry.",
                        "next": "b1_a01_e18",
                    },
                    {
                        "text": "Buried in the fuel-transfer receipts lies an anomaly no clerk caught: Harkonnen crews quietly abandoned a suspiciously intact stock of underground cistern gear near the southern shield wall.",
                        "next": "b1_a01_e20",
                    },
                ],
            },
            {
                "text": "Confront the Harkonnen envoy face-to-face in the rotunda to read his fear and bluster.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your silent, unblinking scrutiny dries the glib arrogance right off the envoy's lips until he retreats toward his shuttle muttering prayers to Giedi Prime's dark sun.",
                        "next": "b1_a01_e20",
                    },
                    {
                        "text": "He recovers behind bloated court flattery, dropping barbed hints about 'delicate Caladan heirs' dehydrating quickly under twin moons while Atreides guards grip their hilts.",
                        "next": "b1_a01_e18",
                    },
                    {
                        "text": "Standing inches from the courier reveals a subtle spice-dust trace inside his cuffs—evidence that he flew straight from Carthag with fresh orders from Piter de Vries.",
                        "next": "b1_a01_e19",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop a razor-edged low chord into your dismissal to force the envoy to betray his secret drop.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Struck squarely in his cowardice, the envoy's eyes dart involuntarily toward the infirmary wing and he stammers a garbled cipher before clamping both trembling hands over his mouth.",
                        "next": "b1_a01_e18",
                    },
                    {
                        "text": "The courier flinches violently and knocks over an oil brazier, drawing Imperial witnesses into the hall before you can press a second question without breaching truce law.",
                        "next": "b1_a01_e20",
                    },
                    {
                        "text": "Compelling him works cleanly, yet the raw terror in his face leaves an acidic aftertaste: Baron Harkonnen's servants fear their master's cruelty even more than death by Atreides steel.",
                        "next": "b1_a01_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e12",
        "title": "Prana-Bindu Above the Surf",
        "prose": (
            "Dawn breaks pearlescent over the basalt sea cliffs below Castle Caladan, where salt spray mists the wet stone terrace. "
            "Jessica stands barefoot in a gray practice tunic, her balance rooted like ancient timber while gulls scream through the fog. "
            "Today's drill binds nervous impulse to muscle fiber—the Weirding Way of instant acceleration, slowed metabolic poison-checks, and total stillness inside violence."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Drill the blink-step striking kata until motion begins without a single telegraphing twitch.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your foot leaves the wet stone silently as a hawk's shadow, drawing a crisp nod from Jessica as your palm stops a hairbreadth above her collarbone.",
                        "next": "b1_a01_e19",
                    },
                    {
                        "text": "Wet moss betrays a rushed pivot and Jessica sweeps you neatly onto the flagstones, insisting that speed divorced from breath control only accelerates an heir toward his grave.",
                        "next": "b1_a01_e20",
                    },
                    {
                        "text": "Executing the strike cleanly reveals a disquieting truth: once your body moves faster than ordinary sight, common men stop looking like equals and begin moving like slow clay.",
                        "next": "b1_a01_e21",
                    },
                ],
            },
            {
                "text": "Focus on internal prana-bindu biochemistry to sharpen cellular vigilance against Harkonnen poisons.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Sitting cross-legged in the salt wind, you learn to sense trace bitterness on the palate and slow bloodstream absorption long enough to survive a covert banquet dose.",
                        "next": "b1_a01_e21",
                    },
                    {
                        "text": "Jessica warns that true internal poison transmutation requires Reverend Mother agony far beyond your years; overconfidence in half-learned chemistry will kill you quicker than ignorance.",
                        "next": "b1_a01_e19",
                    },
                    {
                        "text": "Sinking inward toward cellular silence brushes against an unexpected dark resonance deep in your blood—the faint murmur of ancestral echoes waiting for melange to wake them.",
                        "next": "b1_a01_e20",
                    },
                ],
            },
            {
                "text": "Blend Jessica's fluid Weirding balance with Duncan Idaho's aggressive Ginaz swordmaster footwork.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Fusing Sisterhood nerve precision with Swordmaster angles produces an uncanny hybrid stance that makes Jessica smile in genuine surprise as she blocks two fresh vectors.",
                        "next": "b1_a01_e20",
                    },
                    {
                        "text": "Switching weight between two philosophies tangles your stance mid-turn; Jessica taps your ribs sharply, reminding you to master each root before grafting new branches.",
                        "next": "b1_a01_e21",
                    },
                    {
                        "text": "The hybrid kata works so seamlessly that Jessica pauses, privately recognizing that if such fighting discipline reaches desert warriors, even the Emperor's Sardaukar will bleed.",
                        "next": "b1_a01_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Synchronize heartbeat, wind-gust, and stride to cross the cliff terrace unseen between blinks.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You bridge twenty feet of slick basalt in a single silent blur and catch the falling sea-spray before it touches stone; Jessica exhales softly, whispering that you have crossed the threshold.",
                        "next": "b1_a01_e19",
                    },
                    {
                        "text": "Your burst lands cleanly behind her shoulder, yet lactic burn floods your calves instantly—Jessica's dry reminder that human flesh still pays a metabolic tax for miracles.",
                        "next": "b1_a01_e20",
                    },
                    {
                        "text": "Mastering the cliff-edge blur triggers a chilling clarity: your mother is no longer simply protecting her son—she is forging an apex weapon capable of shattering the Imperium.",
                        "next": "b1_a01_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e13",
        "title": "Pundi Rice and Wet Timber",
        "prose": (
            "Down along the tide-slick harbor wharves, Caladan fishermen haul glistening nets past stacked barges of wet pundi rice while rain gutters through mossy cedar pilings. "
            "House Atreides troopers stand quietly at the pierhead loading heirloom tapestries into cargo lighters bound for orbit. "
            "Old boatwrights bare their heads in silent tribute to the hawk banner, their weather-lined faces asking without words what fate awaits their green shores once new stewards arrive."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Walk among the harbor elders and guarantee Caladan's irrigation charters remain sealed under Landsraad law.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear, unhurried promise calms the muttering docks as gray-bearded captains clasp your sleeve, swearing Caladan's harbors will hold faith with the hawk crest across light-years.",
                        "next": "b1_a01_e20",
                    },
                    {
                        "text": "One gaunt net-mender spits quietly into the surf and remarks that sealed Landsraad parchment dries fast when a planet's duke sails beyond the horizon forever.",
                        "next": "b1_a01_e21",
                    },
                    {
                        "text": "Reassuring the fishermen succeeds openly, yet you feel the bitter irony of pledging stewardship over abundant rainwaters just days before claiming a world dying of thirst.",
                        "next": "b1_a01_e22",
                    },
                ],
            },
            {
                "text": "Watch silently from the sea-wall to burn the scent of salt rain into memory before exile.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Standing quiet in the wet gust lets you memorize the rhythm of tides and gulls, anchoring a humble human measure you vow never to forfeit to imperial majesty.",
                        "next": "b1_a01_e22",
                    },
                    {
                        "text": "A passing sergeant murmurs that aloof lords look cold to men leaving their homesteads behind; silence saves your composure while costing a flicker of common warmth.",
                        "next": "b1_a01_e20",
                    },
                    {
                        "text": "Gazing across the green surf triggers a sudden, inexplicable sensation of dry grit between your teeth, as though your memory already mourns oceans it has not yet left.",
                        "next": "b1_a01_e21",
                    },
                ],
            },
            {
                "text": "Inspect the cargo manifest with dock quartermasters to ensure water-purification gear ships ahead of silver.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sharp priority shift bumps ornamental banquet chests off the shuttle in favor of extra condensers, earning appreciative grunts from grizzled Atreides logisticians.",
                        "next": "b1_a01_e21",
                    },
                    {
                        "text": "The palace steward protests that stripping ducal silver undermines Atreides prestige before Arrakeen's water-traders, forcing a tense compromise at the loading ramp.",
                        "next": "b1_a01_e22",
                    },
                    {
                        "text": "Auditing the manifest turns up two unlabeled crates routed through Guild brokers—quiet evidence that outside merchants are already smuggling private cargo aboard your house's lift.",
                        "next": "b1_a01_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e14",
        "title": "Seed of the Missionaria Protectiva",
        "prose": (
            "By candlelight inside Jessica's travel study, silk codex scrolls lie unrolled across cedar trunks packed for departure. "
            "She translates arcane desert chants planted on Arrakis centuries earlier by the Bene Gesserit Missionaria Protectiva—emergency superstitions woven into harsh worlds so stranded sisters might survive. "
            "Names like Lisan al-Gaib and the Voice from the Outer World wait like dry tinder among the dunes, ready for anyone bold or desperate enough to strike a spark."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Study every desert ritual phrase so you can recognize when engineered prophecy is being triggered.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Memorizing the desert phonetic keys and liturgical answers arms your discernment cleanly, letting you distinguish genuine Fremen wisdom from manufactured Bene Gesserit survival triggers.",
                        "next": "b1_a01_e22",
                    },
                    {
                        "text": "Jessica frowns at your clinical skepticism, cautioning that refusing a survival tool out of moral pride can get both mother and son bled dry inside an hour.",
                        "next": "b1_a01_e21",
                    },
                    {
                        "text": "As you dissect the planted legends, an unsettling resonance clicks into place: the Fremen altered the Sisterhood's script over centuries into something far wilder than Wallach IX planned.",
                        "next": "b1_a01_e23",
                    },
                ],
            },
            {
                "text": "Condemn the Sisterhood's myth-planting and vow never to exploit Fremen faith as a weapon.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your fierce integrity draws a reluctant sigh of admiration from Jessica, who agrees that honest alliance with desert tribes would always outlast cynical stagecraft if time allowed.",
                        "next": "b1_a01_e23",
                    },
                    {
                        "text": "Jessica snaps the scroll shut with cold realism, insisting that Baron Harkonnen will not pause to applaud your conscience while Sardaukar boots march through Arrakeen.",
                        "next": "b1_a01_e22",
                    },
                    {
                        "text": "Rejecting engineered prophecy openly feels righteous, yet you catch Jessica slipping the encrypted key-scroll into her travel sleeve anyway—proof she refuses to leave survival to scruples.",
                        "next": "b1_a01_e21",
                    },
                ],
            },
            {
                "text": "Ask how deeply the desert tribes themselves believe these off-world savior prophecies today.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Jessica reports that imperial scouts heard whispered hymns across the erg, suggesting generations of Harkonnen brutality have compressed Fremen hope into incandescent religious longing.",
                        "next": "b1_a01_e21",
                    },
                    {
                        "text": "She warns that reading a people solely through old dossiers is fatal; only standing face to face with their naibs will prove whether myth rules them or iron pragmatism.",
                        "next": "b1_a01_e23",
                    },
                    {
                        "text": "Her answer sends a shiver down your spine: if desperate tribes attach a messianic mantle to an Atreides survivor, no duke on earth may have the strength to unfasten it.",
                        "next": "b1_a01_e22",
                    },
                ],
            },
            {
                "text": "[VOICE] Intone a high liturgical cadence from the codex to test how deeply it bends Jessica's posture.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The desert vowels roll off your tongue with effortless harmonic authority; Jessica bows her chin half an inch in reflexive awe before catching herself with widened, startled eyes.",
                        "next": "b1_a01_e21",
                    },
                    {
                        "text": "She cuts across your final syllable with a sharp corrective chime, warning that parroting sacred cadences recklessly turns a subtle shield into an uncontrollable wildfire.",
                        "next": "b1_a01_e22",
                    },
                    {
                        "text": "Hearing your own voice carry ancient prophetic gravity reveals a dangerous seduction—commanding belief feels terrifyingly easy, and once tasted, humility becomes the hardest discipline of all.",
                        "next": "b1_a01_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e15",
        "title": "Cipher of the Inner Household",
        "prose": (
            "Inside a windowless cryptograph alcove chilled by stone walls, Thufir Hawat spreads three intercepted Harkonnen message slips beneath a narrow glowglobe. "
            "Every coded reference points not to outer walls or starport spies, but to someone trusted inside Duke Leto's immediate circle—someone who shares bread at the Atreides table. "
            "Hawat's bloodshot gaze lingers with grim suspicion on the line mentioning a Bene Gesserit shadow."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Defend Lady Jessica forcefully and demand Hawat examine whether the Harkonnens planted false bait.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your steady reasoning forces the veteran Mentat to reopen his assumption tree, acknowledging that Baron Harkonnen delights in poisoning trust between a Duke and his closest allies.",
                        "next": "b1_a01_e22",
                    },
                    {
                        "text": "Hawat bows stiffly yet leaves his jaw locked, muttering that a son's devotion is noble while a Master of Assassins survives by never exempting anyone from scrutiny.",
                        "next": "b1_a01_e23",
                    },
                    {
                        "text": "Standing up for Jessica steadies household loyalty for now, yet Hawat's silent withdrawal of one folded dispatch proves he intends to keep watching your mother behind closed doors.",
                        "next": "b1_a01_e24",
                    },
                ],
            },
            {
                "text": "Audit every household retainer equally—from physicians and stewards to comms clerks—without exceptions.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Hawat approves the disciplined sweep, tightening courier clearances and rotating cipher keys before embarkation so no casual leak can survive the crossing to Arrakeen.",
                        "next": "b1_a01_e23",
                    },
                    {
                        "text": "Broadening the security audit spreads Hawat's depleted counter-intelligence staff dangerously thin during final packing, leaving anxious whispers of betrayal rippling through loyal Atreides guardsmen.",
                        "next": "b1_a01_e24",
                    },
                    {
                        "text": "Checking every roster reveals a subtle blind spot baked into Imperial custom: Suk medical seals are automatically waved past every security screen without a single secondary check.",
                        "next": "b1_a01_e22",
                    },
                ],
            },
            {
                "text": "Urge Hawat to feed deceptive counter-intelligence through the suspected leak to flush the traitor.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A brief gleam of veteran cunning crosses Hawat's face as he drafts staggered freight departure times, designing a clean snare to trace which whisper reaches Giedi Prime first.",
                        "next": "b1_a01_e24",
                    },
                    {
                        "text": "He shakes his head curtly, warning that running double-blind snares inside a moving household risks confusing Atreides officers more than Baron Harkonnen's twisted Mentat.",
                        "next": "b1_a01_e22",
                    },
                    {
                        "text": "Planting false trails feels clever in a stone cellar, yet you realize a traitor driven by blackmail rather than gold may never touch ordinary logistics—only the final mortal hour.",
                        "next": "b1_a01_e23",
                    },
                ],
            },
            {
                "text": "[MENTAT] Deconstruct the syntax of the intercepted note to isolate Piter de Vries's deliberate misdirection.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You isolate three uncharacteristic grammatical flourishes that match Harkonnen disinformation style, jolting Hawat into recognizing the note was crafted specifically to fracture Atreides command from within.",
                        "next": "b1_a01_e22",
                    },
                    {
                        "text": "Hawat tests your linguistic trace against his archive and concedes a sixty-percent probability of bait—still leaving forty percent of his flinty distrust aimed squarely at Jessica.",
                        "next": "b1_a01_e23",
                    },
                    {
                        "text": "Proving the note is bait solves one puzzle only to open a darker door: if Jessica is the decoy, then the true dagger inside your father's castle remains completely invisible.",
                        "next": "b1_a01_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e16",
        "title": "Last Wind Over the Ramparts",
        "prose": (
            "Dusk settles violet across the wet battlements of Castle Caladan as blue drive-plumes ignite along the coastal landing field. "
            "Every standard has been struck except the green-and-black hawk banner snapping above the keep's high tower. "
            "Your father's heavy silver signet catches the last rain-washed gleam on the parapet where generations of Atreides heirs watched sea-squalls roll in from the western ocean—knowing none of you will ever stand here again."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Salute the lowered hawk banner with crisp military restraint and march briskly toward the shuttle.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Troopers along the rain-slick walkway straighten their backs at your composed stride, drawing quiet courage from an heir stepping forward into exile without dread.",
                        "next": "b1_a01_e17",
                    },
                    {
                        "text": "Marching briskly seals away your own sorrow, though Jessica's gloved fingers briefly brush your wrist as if worried you are locking your heart behind armor too young.",
                        "next": "b1_a01_e23",
                    },
                    {
                        "text": "As the castle gate shuts behind your heel, a strange detachment washes over you—not grief for lost stone, but the sober certainty that Caladan belonged to a boy who is already gone.",
                        "next": "b1_a01_e24",
                    },
                ],
            },
            {
                "text": "Pause with Jessica beside the sea parapet to honor what House Atreides leaves behind.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sharing three unguarded heartbeats in the salt wind steadies you both, knitting mother and son together before the cold steel hulls of the Spacing Guild swallow the sky.",
                        "next": "b1_a01_e23",
                    },
                    {
                        "text": "The launch siren cuts your farewell short as rain turns to sleet, forcing a hurried scramble down the slick stairs while frigate hatches whine shut.",
                        "next": "b1_a01_e17",
                    },
                    {
                        "text": "Looking down at the black surf, Jessica murmurs softly about water wasted into endless sea—echoing a desert thought neither of you has yet lived long enough to earn.",
                        "next": "b1_a01_e24",
                    },
                ],
            },
            {
                "text": "Pocket a smooth wet basalt pebble from the wall as an unyielding token of Caladan.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The cool stone sits heavy inside your tunic pocket like an anchor, reminding you amid arid politics what living rain and unbought fidelity feel like.",
                        "next": "b1_a01_e24",
                    },
                    {
                        "text": "A quartermaster chuckles softly at the boyish keepsake as you board the lighter, warning that on Arrakis every extra ounce of weight pays its toll in sweat.",
                        "next": "b1_a01_e23",
                    },
                    {
                        "text": "Rolling the sea-worn pebble between your fingers makes you realize how fragile planetary roots truly are—an entire twenty-generation heritage packed into a handful of frigates in one dusk.",
                        "next": "b1_a01_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e17",
        "title": "Cavern of the Guild Leviathan",
        "prose": (
            "\"Power over the stars belongs to whoever holds the ferryman's oar without ever setting foot upon the shore.\" "
            "—from Imperial Chronicles of the Guild Compact by the Princess Irulan. "
            "Inside the cavernous belly of the Spacing Guild Heighliner, House Atreides frigates hang clamped like iron beetles across abyssal steel scaffolding. "
            "Three bays away in the cavern's amber gloom gleam matte-black Harkonnen troopships bound outward from Arrakis, sealed under absolute Guild neutrality where a single drawn blade invites planetary banishment."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Enforce strict frigate lockdown and obey every Guild transit protocol down to the last millimeter.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your crisp discipline keeps hotheaded Atreides troopers clear of airlock provocations, winning a rare terse clearance chime from the Guild factor monitoring your bay.",
                        "next": "b1_a02_e01",
                    },
                    {
                        "text": "Locking down the decks frustrates veteran guards who watch Harkonnen banners across the abyss, muttering that obeying Guild neutrality feels uncomfortably close to wearing a leash.",
                        "next": "b1_a02_e02",
                    },
                    {
                        "text": "Studying the Guild's austere peace protocols exposes the hidden skeleton of the Imperium: neither Duke nor Emperor truly rules space so long as the Guild prices every passage.",
                        "next": "b1_a02_e03",
                    },
                ],
            },
            {
                "text": "Order concealed optical sweeps of the black Harkonnen hulls moored across the cavernous hold.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Passive lens readings log heavy ballast wear and fresh sand-scouring on the departing Harkonnen frigates, revealing how much stripped harvesting hardware Baron Harkonnen smuggled off-world.",
                        "next": "b1_a02_e02",
                    },
                    {
                        "text": "A silent Guild dampening field fogs your optics within seconds and triggers a frosty diplomatic warning against unauthorized scanning inside chartered Heighliner space.",
                        "next": "b1_a02_e03",
                    },
                    {
                        "text": "Before the Guild veil drops, one lens frame catches troop-carrier markings far too large for ordinary garrison rotation—confirming a massive concealed strike force is already staging off-world.",
                        "next": "b1_a02_e01",
                    },
                ],
            },
            {
                "text": "Summon the Guild embarkation factor to negotiate guaranteed courier cadence once Arrakeen opens.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Speaking with measured ducal courtesy wins a provisional mail-packet schedule from the gray-robed factor, ensuring Landsraad dispatches will not stall entirely in orbit.",
                        "next": "b1_a02_e03",
                    },
                    {
                        "text": "The factor answers in sterile bureaucratic riddles, reminding you that schedules follow spice delivery rather than Atreides wishes and quoting ruinous hazard rates.",
                        "next": "b1_a02_e01",
                    },
                    {
                        "text": "Notice how quickly the factor's dark contact lenses twitch when you mention southern weather satellites—exposing an unspoken Guild ban over Arrakis's skies bought by unseen hands.",
                        "next": "b1_a02_e02",
                    },
                ],
            },
            {
                "text": "[MENTAT] Deduce the Heighliner's cargo mass distribution to uncover who else rides silently in the dark.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Calculating deck-clamp harmonics reveals an unlogged Imperial frigate berthed in the blind upper quadrant, warning your father before landfall that Corrino observers are already tracking every move.",
                        "next": "b1_a02_e01",
                    },
                    {
                        "text": "Your harmonic model flags anomalous mass shifts across the hold, though Guild vibration dampeners blur the exact tonnage before you can identify the hidden pennant.",
                        "next": "b1_a02_e02",
                    },
                    {
                        "text": "Mapping the silent stowaway fleet strips away every comforting illusion: the Spacing Guild is not a neutral bridge—it is a terrified parasite guarding its melange vein at any price.",
                        "next": "b1_a02_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e18",
        "title": "Amber Vapor Behind Black Glass",
        "prose": (
            "During a rare hull-inspection passage along the upper catwalk, the polarized baffle of a Guild control gallery flickers translucent for three heartbeats. "
            "Inside floats a luminous tank dense with swirling orange melange vapor, and suspended within the cinnamon haze drifts a lengthened, webbed silhouette that was once human. "
            "A faint, sweet spice-scent seeps through the pressure seals, carrying the dizzying vertigo of a mind peering slightly ahead down a narrow corridor of time."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Hold your breath and study the Steersman's dependence on spice as a strategic vulnerability.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Seeing a Navigator immersed body and soul in melange gas seals an unforgettable calculation: whoever commands the source of spice holds the Spacing Guild by its throat.",
                        "next": "b1_a02_e02",
                    },
                    {
                        "text": "A Guild sentinel steps smoothly between you and the darkened glass, ordering Atreides passengers back to their berthed frigate before your scrutiny invites diplomatic reprisal.",
                        "next": "b1_a02_e03",
                    },
                    {
                        "text": "Recognizing the Navigator's addiction fills you with cold clarity—and a sudden dread that anyone who drinks deeply enough of prescience trades human freedom for a gilded tank.",
                        "next": "b1_a02_e04",
                    },
                ],
            },
            {
                "text": "Avert your gaze in quiet respect for the terrible sacrifice required to steer humanity between stars.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Your restraint pleases the watchful Guild escort, who inclines his gray hood slightly and grants your party unhurried passage back to the Atreides deck.",
                        "next": "b1_a02_e04",
                    },
                    {
                        "text": "Turning away preserves courtesy yet leaves your mind nagged by unanswered questions about what hidden terrors the Steersman sees waiting ahead on Dune.",
                        "next": "b1_a02_e02",
                    },
                    {
                        "text": "Even with eyes lowered, the sweet cinnamon fume lingers on your tongue, awakening a strange kinship with the lonely mutant drifting behind armored glass.",
                        "next": "b1_a02_e03",
                    },
                ],
            },
            {
                "text": "Inhale the faint melange trace deliberately to test how your Bene Gesserit nerves respond.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Warm cinnamon heat blooms cleanly behind your eyes without a hint of nausea, sharpening every distant clang and breath along the steel catwalk into crystalline detail.",
                        "next": "b1_a02_e03",
                    },
                    {
                        "text": "A sharp wave of dizziness forces your hand onto the cold handrail while Jessica catches your elbow, rebuking you for sampling raw vapor without metabolic preparation.",
                        "next": "b1_a02_e04",
                    },
                    {
                        "text": "The trace scent tastes oddly familiar—like something your blood has been waiting fifteen years to recognize, hinting that Dune's spice will never leave you unchanged.",
                        "next": "b1_a02_e02",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Meet the Steersman's dim temporal gaze across the glass and sense the safe foldspace thread.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Inside the orange haze, the Navigator recoils violently as your nascent awareness brushes his narrow horizon; the baffle slams black instantly, proving he glimpsed a storm in your future.",
                        "next": "b1_a02_e02",
                    },
                    {
                        "text": "The temporal glare slices across your temples like desert glare off brass, throwing you backward a step before you sever contact and steady your breathing.",
                        "next": "b1_a02_e03",
                    },
                    {
                        "text": "Touching the Steersman's sight reveals the Guild's deepest terror: they see only safe paths and never dare risk ruin—which means they are blind to any soul willing to risk everything.",
                        "next": "b1_a02_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e19",
        "title": "Moving Without Moving",
        "prose": (
            "No engines thunder when a Heighliner folds space; instead, deckplates sigh with a sub-audible hum and gravity briefly forgets its direction. "
            "Inside your darkened frigate cabin, the bulkheads seem thin as sun-bleached paper while Caladan vanishes light-years astern in an instant. "
            "Across the threshold of that impossible stillness sweeps a scorching waking flash—green hawk banners soaked in dust, ten thousand roaring throats chanting your name, and a crysknife gleaming white."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Ground your breathing in prana-bindu rhythm and push the burning battlefield vision aside.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Slow, disciplined exhalations dissolve the phantom smoke back into cool frigate air, restoring your grip on the present moment before panic can root in your bones.",
                        "next": "b1_a02_e03",
                    },
                    {
                        "text": "The chant recedes reluctantly like an outgoing tide, leaving bitter salt on your lips and the uneasy certainty that shutting your eyes will not erase what comes.",
                        "next": "b1_a02_e04",
                    },
                    {
                        "text": "Rejecting the fiery glimpse steadies your pulse, yet you realize the faces shouting beneath the green banner wore Fremen robes—meaning mercy and survival may soon stand at war.",
                        "next": "b1_a02_e05",
                    },
                ],
            },
            {
                "text": "Lean into the foldspace stillness to memorize every face and terrain contour in the vision.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You hold steady amid the blinding flare long enough to fix a jagged ridge, a dark-eyed woman's steady hand, and a hidden cavern doorway inside indelible memory.",
                        "next": "b1_a02_e05",
                    },
                    {
                        "text": "Chasing the flash drags your lungs into shallow gasps until the bulkhead hum subsides, leaving a dull migraine hammering behind your optic nerves.",
                        "next": "b1_a02_e03",
                    },
                    {
                        "text": "Studying the roaring crowd reveals an appalling paradox: the warriors raising your banner look liberated and monstrous at once, turning victory into an avalanche no single ruler can halt.",
                        "next": "b1_a02_e04",
                    },
                ],
            },
            {
                "text": "Record the raw details in your encrypted Mentat slate immediately before emotion distorts them.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Reducing the terror to crisp timestamps and geographic markers reasserts rational command over your mind, turning a haunting nightmare into testable intelligence.",
                        "next": "b1_a02_e04",
                    },
                    {
                        "text": "Your stylus snaps across the slate as the foldspace tremor peaks, leaving jagged illegible marks that mock any attempt to cage prophecy inside tidy columns.",
                        "next": "b1_a02_e05",
                    },
                    {
                        "text": "Reading back your own sparse notes triggers a chill: half the place-names you wrote down without thinking appear nowhere in any Imperial atlas of Arrakis.",
                        "next": "b1_a02_e03",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Lock every sensory nerve into crystalline equilibrium so foldspace vertigo leaves you untouched.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "While half the frigate crew clutches bulkheads against transit nausea, you stand balanced on the deck like tempered steel, dissecting the vision without surrendering your will to its heat.",
                        "next": "b1_a02_e03",
                    },
                    {
                        "text": "Your nervous equilibrium endures the foldspace shear cleanly, though the effort drains color from your cheeks and makes Jessica search your eyes in sharp alarm when she enters.",
                        "next": "b1_a02_e04",
                    },
                    {
                        "text": "Holding total physical sovereignty inside non-Euclidean transit teaches a profound lesson: even when futures scream for blood, the human body remains the final boundary of refusal.",
                        "next": "b1_a02_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e20",
        "title": "Nine-String Elegy in the Hold",
        "prose": (
            "Below decks inside the Atreides troop frigate, two hundred soldiers sit on ammo lockers wiping shield belts and fitting unfamiliar gray stillsuits that smell of synthetic rubber. "
            "At the center of the humming mess bay, Gurney Halleck cradles his nine-string baliset and plucks a slow Caladan harbor ballad that makes battle-hardened sergeants stare down at their boots. "
            "When he spots you in the hatchway, his scarred mouth quirks into a challenge."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Sit beside the troopers on an ammunition crate and join the final chorus of Caladan's sea-song.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear baritone lifts the heavy bay until rough voices swell around Gurney's strings, knitting noble heir and common rifleman into one unbreakable household before planetfall.",
                        "next": "b1_a02_e04",
                    },
                    {
                        "text": "A few old veterans clear their throats awkwardly at a young lord sharing their bench, yet Halleck's approving wink eases the tension before the chorus ends.",
                        "next": "b1_a02_e05",
                    },
                    {
                        "text": "Singing beside men who would die at a nod from your father brings a sober weight into your chest—true loyalty is terrifyingly precious when you already know a trap waits below.",
                        "next": "b1_a02_e06",
                    },
                ],
            },
            {
                "text": "Call for a brisk, fiery march instead to harden the company's edge against Harkonnen cruelty.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gurney shifts tempo without missing a pluck, driving boots to stamp along the deckplates as nervous gloom transforms into sharp, hungry Atreides defiance.",
                        "next": "b1_a02_e05",
                    },
                    {
                        "text": "Halleck plays the fierce cadence cleanly, yet murmurs afterward that men hyped on battle-hymns before seeing the desert often burn out their vigilance in the first hot noon.",
                        "next": "b1_a02_e06",
                    },
                    {
                        "text": "Watching tired soldiers roar for vengeance at a single gesture shows how dangerously effortless it is to ignite martial fervor—a spark that rarely obeys once loosed.",
                        "next": "b1_a02_e04",
                    },
                ],
            },
            {
                "text": "Inspect the troopers' unfamiliar stillsuit seals with them so every squad lands prepared for dehydration.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Demonstrating proper heel-pump straps and catchpocket valves from Dr. Yueh's manuals turns anxious fumbling into crisp competence, earning quiet nods across three platoons.",
                        "next": "b1_a02_e06",
                    },
                    {
                        "text": "Several soldiers grumble that imperial-issue stillsuits chafe worse than wet wool, reminding you how deeply off-world habits resist the unforgiving rules of Dune.",
                        "next": "b1_a02_e04",
                    },
                    {
                        "text": "Checking the seals reveals two cracked nose-plug valves straight out of factory crates—proof that Harkonnen sabotage already reached off-world supply contractors before launch.",
                        "next": "b1_a02_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e21",
        "title": "Neutral Deck, Blood Enemies",
        "prose": (
            "On the narrow neutral gantry linking Heighliner transit lifts, your escort rounds a steel bulkhead straight into four officers wearing the dark blue-and-orange livery of House Harkonnen. "
            "Their captain's pale face glistens with stimulant sweat, his hand resting lazily on an ornate knife pommel while Guild peace-monitors hum overhead. "
            "He sneers loud enough for both squads to hear, mocking Duke Leto's 'little water-birds' flocking down to feed the sandworms."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_harkonnen",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Signal your guards to hold still and pass in icy silence without gifting him a reaction.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your serene contempt makes the Harkonnen's jeer echo hollow down the steel tunnel; his own junior lieutenants glance away embarrassed as your disciplined file sweeps past.",
                        "next": "b1_a02_e05",
                    },
                    {
                        "text": "Walking away preserves Guild law, though your youngest escort trooper trembles with humiliation and mutters bitterly that Atreides blood shouldn't swallow insults from Giedi Prime scum.",
                        "next": "b1_a02_e06",
                    },
                    {
                        "text": "As you pass within arm's reach, you notice the Harkonnen captain's sleeve smells faintly of Arrakeen cedar polish—evidence their officers lingered inside your palace far past the legal handover.",
                        "next": "b1_a02_e07",
                    },
                ],
            },
            {
                "text": "Deliver a razor-sharp Landsraad retort challenging his Baron's competence with CHOAM spice quotas.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Citing exact Harkonnen waste percentages strips the swagger off the captain's jaw while nearby Guild clerks listen attentively, turning his cheap taunt into public disgrace.",
                        "next": "b1_a02_e06",
                    },
                    {
                        "text": "The captain barks a harsh laugh and steps half a pace closer until Guild security drones descend with warning strobes, forcing both detachments to back apart under fine threat.",
                        "next": "b1_a02_e07",
                    },
                    {
                        "text": "Your taunt lands squarely, yet his sudden malicious grin gives away too much: Baron Harkonnen doesn't care about CHOAM quotas because he expects your house to fall before audit season.",
                        "next": "b1_a02_e05",
                    },
                ],
            },
            {
                "text": "Quietly note every officer's rank insignia and facial scar for Thufir Hawat's assassination dossier.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You catalogue four command badges, a poisoned-ring callous, and a hidden boot-holster cleanly, gifting Hawat's intelligence wall fresh identifications before your boots touch sand.",
                        "next": "b1_a02_e07",
                    },
                    {
                        "text": "The Harkonnen captain catches your deliberate inventory stare and salutes with mocking venom, promising to remember your young face when the night shields go dark.",
                        "next": "b1_a02_e05",
                    },
                    {
                        "text": "One silent trooper at the rear of the Harkonnen detail stands with rigid, unsmiling precision utterly unlike Giedi Prime thugs—an unmistakable chill of disguised Sardaukar training.",
                        "next": "b1_a02_e06",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop an ice-cold imperative straight through the captain's chest, ordering him to step aside now.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Before his sneer finishes forming, the Harkonnen captain's boots snap backward against the bulkhead in stunned involuntary obedience, his face whitening as your squad glides silently past.",
                        "next": "b1_a02_e05",
                    },
                    {
                        "text": "The officer stumbles half a pace aside before fury breaks his daze; his shout draws Guild peacekeepers immediately, earning a stern reprimand for deploying occult pressure on neutral ground.",
                        "next": "b1_a02_e06",
                    },
                    {
                        "text": "Bending a hardened enemy officer like dry reed brings a heady rush of supremacy—yet watching his eyes widen with superstitious dread warns you never to reveal your deepest weapon cheaply.",
                        "next": "b1_a02_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e22",
        "title": "Stillness Before Atmospheric Fire",
        "prose": (
            "Clamps release with a deep metallic chime as the Atreides flagship undocks from the Heighliner's black maw into Arrakis's high orbit. "
            "Inside the quiet briefing stateroom, Jessica sets her palm lightly against your sternum to check your resting heartbeat before planetary entry. "
            "She reminds you that from the moment your boot strikes Arrakeen stone, every smile, gift, and servant's bow must be weighed like poison on a jeweler's scale."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Run a full silent prana-bindu breath cycle with Jessica to align focus before descent.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your pulse slows to fifty steady beats while every auditory and tactile nerve snaps crisp; Jessica steps back satisfied that her son enters the lion's den awake.",
                        "next": "b1_a02_e06",
                    },
                    {
                        "text": "Deck-thruster vibration rattles your concentration twice before you reclaim stillness, earning a quiet reminder from Jessica that Dune grants no silent temples for composure.",
                        "next": "b1_a02_e07",
                    },
                    {
                        "text": "Sharing the Sisterhood meditation shows how completely Jessica has staked her own survival on your discipline—if you falter below, Wallach IX will grant neither of you mercy.",
                        "next": "b1_a02_e08",
                    },
                ],
            },
            {
                "text": "Press Jessica to drop every remaining Sisterhood secret now while you still have private walls.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Caught off balance by your calm maturity, Jessica discloses the Sisterhood's secret hand-signals and recognition codes for Arrakeen, placing real leverage directly into your keeping.",
                        "next": "b1_a02_e07",
                    },
                    {
                        "text": "Her emerald eyes harden briefly as she refuses to unpack ninety generations of Sisterhood mysteries in ten minutes before touchdown, urging patience until the citadel is secured.",
                        "next": "b1_a02_e08",
                    },
                    {
                        "text": "Watching what she gives freely versus what she keeps locked behind her teeth confirms a sobering boundary: she is your mother, yet part of her forever remains Bene Gesserit.",
                        "next": "b1_a02_e06",
                    },
                ],
            },
            {
                "text": "Ask Jessica to check on Duke Leto instead, promising you will guard the landing perimeter yourself.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Tenderness flashes through Jessica's austere poise as she touches your cheek and goes to steady your father, trusting you to review the spaceport security perimeter alone.",
                        "next": "b1_a02_e08",
                    },
                    {
                        "text": "She pauses at the hatchway to remind you that noble self-reliance cannot replace coordinated vigilance when Harkonnen hunter-seekers wait behind palace paneling.",
                        "next": "b1_a02_e06",
                    },
                    {
                        "text": "Sending her toward the Duke reveals how solitary your father truly is inside his own command—carrying a doomed fief with only a concubine's counsel and a boy's growing shadow.",
                        "next": "b1_a02_e07",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Demonstrate flawless blindfold nerve-awareness by catching the ceremonial dagger Jessica tests you with.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Reading only the displacement of cabin air, your fingers close gently around the hilt an inch from your ribs; Jessica exhales a quiet prayer of gratitude and pride.",
                        "next": "b1_a02_e06",
                    },
                    {
                        "text": "Your palm intercepts the flat of the blade cleanly yet grazes the edge enough to draw one bright drop—Jessica's crisp warning that near-perfection still bleeds on Arrakis.",
                        "next": "b1_a02_e07",
                    },
                    {
                        "text": "Catching her test without opening your eyes settles a strange quiet over the stateroom: Jessica realizes the boy she bore in defiance now possesses reflexes sharper than her own.",
                        "next": "b1_a02_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e23",
        "title": "Canopus Over the Ochre Sphere",
        "prose": (
            "Through the curved bridge viewport, the third planet of Canopus turns slowly beneath blinding silver sunlight—an uninterrupted expanse of rust-gold erg, bone-white polar caps, and jagged basalt scars without a single ocean or cloud bank. "
            "Far along the northern hemisphere curls the thin gray rampart of the Shield Wall protecting Arrakeen's dusty basin. "
            "Even sealed behind triple-glazed plasteel, every officer on the bridge unconsciously swallows against sudden imaginary thirst."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Study the polar ice-cap contours and wind-scoured basins to envision how water might transform Dune.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tracing ancient dried riverbeds across the orbital holo ignites a fierce ecological vision—imagining windtraps, grass roots, and living shade reclaiming this parched world over generations.",
                        "next": "b1_a02_e07",
                    },
                    {
                        "text": "The navigation officer chuckles dryly, remarking that Imperial planetologists wasted decades dreaming of rain while CHOAM only cares how quickly yellow melange fills its vaults.",
                        "next": "b1_a02_e08",
                    },
                    {
                        "text": "Staring at the bone-white polar caps raises an unexpected paradox: if someone truly turned Dune green, what would become of the giant worms and the spice they birth?",
                        "next": "b1_a02_e01",
                    },
                ],
            },
            {
                "text": "Zoom the tactical optics onto the Shield Wall approaches and Arrakeen's exposed landing basin.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mapping natural mountain chokepoints and high-wind passes gives you a sharp grasp of the defensive box—both its towering stone shelter and its lethal vulnerability to encirclement.",
                        "next": "b1_a02_e01",
                    },
                    {
                        "text": "High-altitude dust haze swallows half your optical resolution before the frigate drops lower, reminding you that orbital superiority vanishes quickly inside a Coriolis tempest.",
                        "next": "b1_a02_e07",
                    },
                    {
                        "text": "Inspecting the pale ridge line sparks an eerie flash of recognition: your fingers hover over one narrow rock notch as though remembering an explosion that has not yet happened.",
                        "next": "b1_a02_e08",
                    },
                ],
            },
            {
                "text": "Question the bridge Guild liaison why the southern hemisphere remains blank on every orbital chart.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The liaison's evasive stiffness confirms that empty southern maps conceal something monumental—someone down in the deep erg pays a king's ransom in spice to keep satellites blinded.",
                        "next": "b1_a02_e08",
                    },
                    {
                        "text": "He brushes off your inquiry with rehearsed contempt, claiming nothing survives south of the sixtieth parallel except killer storms and mad sandworms.",
                        "next": "b1_a02_e01",
                    },
                    {
                        "text": "Probing the blank hemisphere makes Duncan's earlier advance note click sharply in your mind: the desert isn't empty at all—it is hiding an entire nation beneath the sand.",
                        "next": "b1_a02_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a01_e24",
        "title": "Descent Through Dry Thunder",
        "prose": (
            "\"Never judge a house by the height of its walls on a green world; judge it by the first dry wind that strikes its banner.\" "
            "—from Arrakeen Remembrances by the Princess Irulan. "
            "Retro-thrusters roar as the Atreides flagship plunges through scorching silver air toward Arrakeen's baked landing tarmac. "
            "Heat-shimmer dances across dun-colored ramparts while green palm trees stand impossibly beside the governor's residency—each trunk drinking enough daily water to sustain five desert families. "
            "Below, an honor guard waits beside swirling ochre dust."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Step down the hot boarding ramp directly behind Duke Leto, projecting unwavering Atreides sovereignty.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Furnace wind whips your cape across the tarmac as assembled townsfolk catch their breath at the hawk standard, feeling a steel quiet replace eighty years of Harkonnen terror.",
                        "next": "b1_a02_e01",
                    },
                    {
                        "text": "The blistering desert glare strikes like an open palm across your eyes; you hold your spine erect while realizing how exposed every royal figure stands on this open apron.",
                        "next": "b1_a02_e02",
                    },
                    {
                        "text": "Marching past the twenty watered date palms fills you with sudden comprehension: what Imperial nobles call gracious ornament looks like obscene waste to every parched citizen watching.",
                        "next": "b1_a02_e08",
                    },
                ],
            },
            {
                "text": "Scan the ragged crowd lining the spaceport fence for the whispered word 'Mahdi' and hidden watchers.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your sharp eyes isolate three hooded figures with deep blue-within-blue gazes observing calmly from the shadows, confirming Duncan's desert contacts already measure House Atreides.",
                        "next": "b1_a02_e08",
                    },
                    {
                        "text": "Rising dust devils and roaring ornithopter blades drown the crowd's murmur before you can trace who shouted the prophetic title, leaving only prickling unease down your neck.",
                        "next": "b1_a02_e01",
                    },
                    {
                        "text": "Catching a gaunt beggar's tearless stare across the cordon chills your chest—their reverence feels less like loyalty to a Duke and more like hunger for a tempest.",
                        "next": "b1_a02_e02",
                    },
                ],
            },
            {
                "text": "Drop into immediate tactical readiness beside Gurney's vanguard to sweep the residency approaches.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Moving low alongside Halleck's flankers lets you verify shield-generator clearances and rooftop sightlines personally, delighting the weapons master with your zero-nonsense arrival.",
                        "next": "b1_a02_e02",
                    },
                    {
                        "text": "Court heralds scramble awkwardly to keep ceremonial formation around your brisk stride, whispering that the young lord enters his father's palace like a soldier storming a breach.",
                        "next": "b1_a02_e08",
                    },
                    {
                        "text": "Sweeping the portico walls uncovers freshly plastered mortar beside an upper ventilator shaft—a tiny scar warning that unseen traps already sleep inside the Residency stone.",
                        "next": "b1_a02_e01",
                    },
                ],
            },
            {
                "text": "[VOICE] Steady a panicked baggage-handler bolting near an idling carryall with one resonant syllable.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your crisp pitched command halts the terrified worker inches from spinning turbine intake; stunned silence ripples across the tarmac as desert onlookers murmur that the Voice has arrived.",
                        "next": "b1_a02_e01",
                    },
                    {
                        "text": "Saving the man works instantly, yet Jessica's subtle tightened gaze beside the ramp warns that unleashing Bene Gesserit Voice in open daylight feeds dangerous legends far too early.",
                        "next": "b1_a02_e02",
                    },
                    {
                        "text": "As the trembling laborer drops to his knees calling you Lisan al-Gaib, a cold shiver cuts through Arrakeen's furnace heat—the ancient Missionaria trap has snapped shut around your own boots.",
                        "next": "b1_a02_e08",
                    },
                ],
            },
        ],
    },
]
