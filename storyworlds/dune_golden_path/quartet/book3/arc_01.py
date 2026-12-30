"""Book III (Children of Dune) · Arc 01: The Pre-Born Twins in Sietch Tabr, Anxious Guardianship & Rainclouds Over the Dying Erg.

24 bespoke SweepWeave 0.1.9 encounters (b3_a01_e01 .. b3_a01_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b3_a01_e01",
        "title": "The Play of Dead Parents",
        "prose": (
            "\"To be born awake is to inherit a courtroom where every ancestor screams for the gavel.\" "
            "—from The Stolen Journals of Leto II. "
            "Inside Sietch Tabr's curtained nursery, the dry smell of spice-fiber rugs mingles with a strange new dampness drifting down the airshafts. "
            "Across the woven mat, nine-year-old Ghanima slips effortlessly into Chani's fierce cadence while you answer in Paul Muad'Dib's weary baritone, using your dead parents as living ramparts against the surging horde behind your eyes. "
            "Outside the heavy hangings, Naib Stilgar waits in taut silence while Princess Irulan watches from the doorway."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Hold Paul's dry cadence a moment longer so Ghanima can steady the older voices pressing behind her temple.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima's taut shoulders drop as Chani's calm desert rhythm anchors you both, turning the clamoring ancestral tide into a hushed gallery while Stilgar silently respects the discipline of the game.",
                        "next": "b3_a01_e02",
                    },
                    {
                        "text": "Stilgar parts the hanging with a sharp intake of breath, rebuking the eerie theatre in rough Chakobsa and demanding why nine-year-old children speak with the worn grief of dead lovers.",
                        "next": "b3_a01_e03",
                    },
                    {
                        "text": "Irulan records the exact tremor in your cadence without blinking, realizing your impersonation is no childish grief at all but a desperate seawall erected against the terror of Abomination.",
                        "next": "b3_a01_e04",
                    },
                ],
            },
            {
                "text": "Drop the parental voices at once and greet Stilgar in the brisk water-salute of an obedient desert boy.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Relief softens the flint around Stilgar's eyes as he returns your desert clasp, eager to believe that beneath the strange pre-born eyes his Naib's ward still walks like true Fremen.",
                        "next": "b3_a01_e02",
                    },
                    {
                        "text": "Ghanima flicks a sharp warning glance across the carpet, knowing your abrupt childlike mask leaves the back corridor of memory unlatched where hungry imperial ghosts wait for an opening.",
                        "next": "b3_a01_e04",
                    },
                    {
                        "text": "Irulan notices how deliberately you mimic a child's slouch before the old Naib, concluding privately that you manage your guardians with the cold tact of seasoned palace courtiers.",
                        "next": "b3_a01_e03",
                    },
                ],
            },
            {
                "text": "Invite Irulan across the threshold and ask bluntly what storm reports reached Tabr from the northern weather stations.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan steps inside with quiet gratitude, unfolding a crisp ridulian weather chart that confirms moist air masses now creep far past the Shield Wall toward Sietch Tabr's old hunting dunes.",
                        "next": "b3_a01_e03",
                    },
                    {
                        "text": "Stilgar bristles at being bypassed for a Corrino tutor, muttering that parchment charts tell a Fremen nothing his own nose cannot read from the wet stink rising through the windtraps.",
                        "next": "b3_a01_e02",
                    },
                    {
                        "text": "While Irulan speaks of barometric shifts, you catch her thumb rubbing a concealed Bene Gesserit cipher ring, betraying that Arrakeen's weather is not the only report she withheld today.",
                        "next": "b3_a01_e04",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Weave Paul's steadiness and Chani's fierce humor into a deliberate twin barrier before opening the curtain.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every clamoring forebear recedes behind a clean obsidian boundary as you and Ghanima lock gazes, presenting Stilgar with a serene clarity that quiets even his deepest Fremen superstition.",
                        "next": "b3_a01_e02",
                    },
                    {
                        "text": "The double barrier holds back the roaring crowd, yet a brief chill ripples through your fingers as a single sly baritone laughs from the unmapped darkness behind your grandmother's bloodline.",
                        "next": "b3_a01_e04",
                    },
                    {
                        "text": "Irulan catches the exact second your pupils contract in synchronized twin resonance, recognizing with sudden dread that neither Alia nor the Sisterhood possesses a defense as formidable as yours.",
                        "next": "b3_a01_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e02",
        "title": "Moisture Seals and Rainclouds",
        "prose": (
            "Above Sietch Tabr's concealed rock cleft, a wind that should carry blistering silica instead smells of crushed clover and wet clay. "
            "Bruised gray cloud-banks roll out of the north, swallowing the pale rim of the horizon where grandfather sandworms once patrolled within sight of the watch-ledges. "
            "Stilgar stands beside the open moisture seal with his stillsuit face-flap unhooked, jaw clenched as he watches young Fremen boys stare upward at the swollen sky without terror. "
            "Beside you, Ghanima rubs dry dune-grit between her fingers like a fading relic."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Fasten your nose-plugs despite the damp breeze and remind Stilgar that wet air kills the Makers slowly.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar slowly refastens his own stillsuit flap with grim respect, confessing in a gravel whisper that Liet-Kynes's green paradise feels increasingly like a slow strangling of the desert soul.",
                        "next": "b3_a01_e05",
                    },
                    {
                        "text": "Stilgar shakes his head stubbornly, insisting that Muad'Dib himself promised flowing water to the faithful and that questioning the dream borders on heresy against your own dead father.",
                        "next": "b3_a01_e06",
                    },
                    {
                        "text": "A passing Qizarate steward overhears your stark ecological warning and slips back into the tunnel, carrying word toward Arrakeen that the twins speak against St. Alia's greening triumph.",
                        "next": "b3_a01_e07",
                    },
                ],
            },
            {
                "text": "Point toward the newly irrigated groves below and ask whether Alia's ministers still honor the old water-rights.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's expression darkens as he traces the silver canal lines cutting across ancient tribal pasture, admitting that Arrakeen's clerks now measure honor in cubic deciliters rather than stillsuit discipline.",
                        "next": "b3_a01_e07",
                    },
                    {
                        "text": "Stilgar rebukes your sharp tone toward your aunt, reminding you that Alia carries the full weight of an unruly Imperium while Tabr remains merely one aging stone hollow in the rock.",
                        "next": "b3_a01_e05",
                    },
                    {
                        "text": "Naming Alia makes Stilgar's knuckles whiten around the ledge rim, revealing he has already received secret decrees from the Temple that violate every water-oath sworn under Paul's banner.",
                        "next": "b3_a01_e06",
                    },
                ],
            },
            {
                "text": "Scoop a handful of cooling dune-sand and ask Ghanima aloud how many generations remain before the spice dies.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima lets the pale grains trickle through her fingers in cold calculation, naming a horizon so near that Stilgar stares at you both as though ghosts had entered the sunlight.",
                        "next": "b3_a01_e05",
                    },
                    {
                        "text": "Stilgar brusquely orders you both back behind the seal, refusing to hear boys and girls pronounce the death of Shai-Hulud while pilgrim banners still fly from every ridge.",
                        "next": "b3_a01_e06",
                    },
                    {
                        "text": "Your stark arithmetic rattles an Arrakeen spice-assessor waiting by the rock steps, proving the Regency has been hiding plunging melange yields behind celebratory harvest edicts from the palace.",
                        "next": "b3_a01_e07",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Taste the wind's salt-vapor and trace the exact subterranean line where sandtrout flee the wet soil.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Reading dew-point and subterranean vibration like an old Maker-herder, you show Stilgar where the little makers retreat southward, binding the Naib's loyalty to your uncanny desert sight.",
                        "next": "b3_a01_e05",
                    },
                    {
                        "text": "Your preternatural ecological certainty chills Stilgar instead of reassuring him, reviving dark whispers that pre-born children see through eyes too old and inhuman for any sietch cradle.",
                        "next": "b3_a01_e06",
                    },
                    {
                        "text": "Tracing the damp contour exposes a fresh unmapped qanat branch feeding an off-world estate below the ridge, confirming someone inside Alia's council deliberately accelerates the desert's drowning.",
                        "next": "b3_a01_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e03",
        "title": "Irulan's Ink and Penitence",
        "prose": (
            "Princess Irulan's study off Tabr's upper gallery smells of crushed gall-ink, old shigawire spools, and cold desert stone. "
            "Nine years of self-imposed exile from imperial pomp have etched quiet lines beside her golden eyes; the plotting Corrino princess who once poisoned Chani now guards Chani's twins with fierce, sleepless remorse. "
            "Spread across her low table lie drafts of her Arrakeen histories beside sealed Bene Gesserit primers. "
            "When you enter with Ghanima, her hand pauses above a line concerning the danger of the pre-born."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_irulan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Read the unfinished passage aloud and tell Irulan openly that Abomination comes from surrender, not mere birth.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan exhales a long breath and sets down her stylus, grateful for your candor as she admits the Sisterhood's ancient manuals offer horror where they should offer practical discipline.",
                        "next": "b3_a01_e08",
                    },
                    {
                        "text": "Irulan's posture stiffens into chilly Bene Gesserit caution, warning that every pre-born child in Wallach IX's secret annals boasted of self-mastery right up until a dead tyrant took the reins.",
                        "next": "b3_a01_e07",
                    },
                    {
                        "text": "Hearing your measured distinction makes Irulan glance involuntarily toward an unopened pouch from Arrakeen, betraying that Alia's latest letters already display the exact slippage you just described.",
                        "next": "b3_a01_e06",
                    },
                ],
            },
            {
                "text": "Ask why she still writes polite imperial histories when real power now fractures between Tabr and Alia's priests.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A tired, wry smile touches Irulan's lips as she replies that honest chronicles are the last poison-snooper left to an empire drowning in Qizarate hagiography and selective amnesia.",
                        "next": "b3_a01_e07",
                    },
                    {
                        "text": "Irulan bridles slightly at your bluntness, reminding you that a princess stripped of throne and consort still keeps House Corrino's enemies guessing through every word she chooses to publish.",
                        "next": "b3_a01_e06",
                    },
                    {
                        "text": "As she stacks the shigawire reels, you spot a micro-inscribed margin written in secret Sisterhood shorthand, proving her harmless histories double as coded intelligence briefings for distant eyes.",
                        "next": "b3_a01_e08",
                    },
                ],
            },
            {
                "text": "Let Ghanima tease her about old Corrino court etiquette to test whether Irulan's warmth survives pressure.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan laughs softly and counters Ghanima with a razor-sharp Landsraad anecdote, momentarily restoring the rare, unguarded tenderness that keeps your nine-year-old minds tethered to the living present.",
                        "next": "b3_a01_e08",
                    },
                    {
                        "text": "A shadow of old guilt crosses Irulan's brow as Ghanima mimics Chani's wry smirk, turning the teasing brittle until the princess excuses herself to fetch fresh spice-tea.",
                        "next": "b3_a01_e06",
                    },
                    {
                        "text": "Beneath her poised chuckle, Irulan's pulse spikes when Ghanima mentions Salusa Secundus, exposing unspoken fear that her sister Wensicia will not leave the Atreides heirs unmolested much longer.",
                        "next": "b3_a01_e07",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Speak a forgotten line from Irulan's mother Anirul to prove you know both her penance and her lineage.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears spring unbidden to Irulan's eyes at the echo of a long-dead Kwisatz Mother, forging an unspoken bond of absolute trust that binds her to protect you against every faction.",
                        "next": "b3_a01_e08",
                    },
                    {
                        "text": "Irulan recoils half a step from the table, whispering in shaken Bene Gesserit dread that no child has any right to wear the private voice of a dead Reverend Mother.",
                        "next": "b3_a01_e06",
                    },
                    {
                        "text": "In the stunned hush following your quote, Irulan lets slip that Wallach IX already ordered her to assess your fitness for elimination, an order she silently burned three seasons ago.",
                        "next": "b3_a01_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e04",
        "title": "The Whisper Behind the Curtains",
        "prose": (
            "Late into the sietch night, after the spice-coffee bowls are scrubbed clean with sand, Tabr's great hall hums with low voices that hush whenever small footsteps approach. "
            "Older Fedaykin veterans huddle around blue glowglobes, clutching water-rings and whispering old desert proverbs about children born with adult eyes. "
            "Across the stone alcove, Stilgar listens with folded arms as a scarred elder recalls the Fremen law of the womb-awakened—that Abomination brings drought to the spirit even faster than rain ruins the dunes."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Step calmly into the glowglobe circle and quote desert hospitality law before fear turns into tribal verdict.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear citation of Tabr's ancient law shames the muttering elders into stiff bows, giving Stilgar the opening he needs to disperse the rumor-mongers without drawing steel.",
                        "next": "b3_a01_e08",
                    },
                    {
                        "text": "The scarred veteran spits beside the hearthstone, muttering that a nine-year-old boy citing blood-law like a greybeard Sayyadina only proves the elders' darkest suspicion about pre-born spirits.",
                        "next": "b3_a01_e07",
                    },
                    {
                        "text": "While the crowd scatters, you notice two younger Fremen wearing Arrakeen priest-amulets beneath their robes, confirming Alia's Qizarate informants actively stoke Tabr's dread against the twins.",
                        "next": "b3_a01_e09",
                    },
                ],
            },
            {
                "text": "Remain hidden in the shadow gallery and listen until every faction's true grievance surfaces unguarded.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "From the dark archway you map every voice cleanly, learning which old Fedaykin remain loyal to Stilgar's honor and which ones quietly accept silver stipends from off-world spice brokers.",
                        "next": "b3_a01_e09",
                    },
                    {
                        "text": "Stilgar catches your silhouette above the stone balustrade and mounts the stairs with angry strides, accusing you of spying on your own tribe like palace secret police.",
                        "next": "b3_a01_e07",
                    },
                    {
                        "text": "Before the elders part, one whisper names the vanished water-stealers of Jacurutu as an omen returning from myth, striking an unexpected chord inside your waking ancestral memory.",
                        "next": "b3_a01_e08",
                    },
                ],
            },
            {
                "text": "Send Ghanima to fetch Stilgar alone so you can confront his private doubts away from tribal ears.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alone in the quiet corridor, Stilgar lowers his proud guard long enough to swear by Chani's water that no superstitious elder will touch a hair on either twin while he holds Tabr.",
                        "next": "b3_a01_e08",
                    },
                    {
                        "text": "Stilgar resents being summoned by children like a household servant, reminding you sharply that a Naib answers to the entire tribe and to the Regent's law before private whims.",
                        "next": "b3_a01_e07",
                    },
                    {
                        "text": "Even as Stilgar offers gruff reassurance, his left hand unconsciously checks the clasp of his crysknife, proving the old law of Abomination already claws at his sleepless conscience.",
                        "next": "b3_a01_e09",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast a narrow spice-trance glance across the seated elders to spot whose fear turns lethal first.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Time parts like blowing grit around the glowglobes, isolating one soft-voiced fanatic whose hand would reach for poison next moon unless Stilgar transfers him to the southern watch.",
                        "next": "b3_a01_e07",
                    },
                    {
                        "text": "The prescient flash snaps backward like a whip, flooding your skull with your father's agonizing dread of locked futures while Ghanima grips your sleeve to pull you back into stone.",
                        "next": "b3_a01_e08",
                    },
                    {
                        "text": "Through the golden haze you glimpse not a Fremen blade at all, but twin green-eyed cats pacing a cold Corrino kennel far beyond Tabr's quiet political quarrels.",
                        "next": "b3_a01_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e05",
        "title": "The Water-Meters of Qanat Seven",
        "prose": (
            "\"When water runs uncovered under open sky, the desert forgets its discipline and the worm forgets its kingdom.\" "
            "—from the Private Field Notes of Liet-Kynes, suppressed by the Qizarate. "
            "Below Tabr's planted tamarisk belt, Qanat Seven glitters like liquid silver between concrete lips where young city-born Fremen splash bare forearms without shame. "
            "Along the damp alkali silt, Stilgar kneels beside a pale, curling crust of dead sandtrout—the little makers drowned by runaway irrigation—while off-world water surveyors measure flow rates nearby."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Lift a dead sandtrout husk before the surveyors and warn that open canals will extinguish melange altogether.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar stares at the brittle leather skin in your small palm as sudden understanding strikes him, ordering the off-world surveyors off Tabr's terrace before they can log another reading.",
                        "next": "b3_a01_e10",
                    },
                    {
                        "text": "The senior Guild-backed surveyor chuckles patronizingly at a child lecturing engineers, insisting imperial agronomists have already factored a controlled ecological balance into Arrakis's ten-year quotas.",
                        "next": "b3_a01_e11",
                    },
                    {
                        "text": "Your gesture makes one pale Tleilaxu-accented clerk scribble frantically onto a concealed slate, confirming foreign houses eagerly monitor the exact pace of Arrakis's spice-cycle collapse.",
                        "next": "b3_a01_e12",
                    },
                ],
            },
            {
                "text": "Order the canal sluice throttled back to sietch reserve standards under your authority as Paul's heir.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Veteran Fremen gatekeepers snap to obey your quiet command over the clerks' protests, lowering the bronze baffle until the wasteful roar narrows back into a disciplined desert trickle.",
                        "next": "b3_a01_e10",
                    },
                    {
                        "text": "Stilgar halts the gatekeeper with a tight gesture, reminding you grimly that Alia holds the Regency seal and unilateral decrees from a nine-year-old heir invite palace retaliation.",
                        "next": "b3_a01_e12",
                    },
                    {
                        "text": "The shutoff exposes a hidden copper siphon drilled illegally beneath the canal floor, revealing local water-barons already bleed Tabr's reserve to sell lush ornamental lawns in Arrakeen.",
                        "next": "b3_a01_e11",
                    },
                ],
            },
            {
                "text": "Question the off-world surveyors smoothly to learn who profits when spice scarcity drives CHOAM prices upward.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Underestimating a child's polite curiosity, the lead factor boasts of stockpiled melange reserves off-world, unwittingly mapping the syndicate waiting to corner the throne once Arrakis turns green.",
                        "next": "b3_a01_e11",
                    },
                    {
                        "text": "The surveyors close their brass cases at once and retreat toward their ornithopter, rattled by interrogation skills far too sharp for a boy standing barefoot in wet silt.",
                        "next": "b3_a01_e12",
                    },
                    {
                        "text": "Stilgar catches the smug exchange of glances between the factors and realizes with bitter clarity that Arrakeen's Temple priests signed the very irrigation contracts starving the southern erg.",
                        "next": "b3_a01_e10",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Press your bare palm into the wet silt to coax a surviving sandtrout toward your skin.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "A translucent sliver of living desert curls instinctively against your wrist without recoiling, sending a cool electric thrill up your arm that makes Stilgar whisper a prayer to Shai-Hulud.",
                        "next": "b3_a01_e10",
                    },
                    {
                        "text": "The frightened creature thrashes against the damp mud and burrows deep out of reach, leaving an aching sting on your palm as Ghanima pulls you sharply back from the brink.",
                        "next": "b3_a01_e11",
                    },
                    {
                        "text": "In the split second the sandtrout touches your skin, an impossible blueprint flashes across your nerves—living armor enduring millennia—while Alia's watching spy drops his stylus in stunned silence.",
                        "next": "b3_a01_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e06",
        "title": "Stilgar's Crysknife in the Dark",
        "prose": (
            "In the blue-dim third watch of the night, footsteps halt outside the heavy woven rug guarding your sleeping alcove. "
            "No ordinary Fremen breathes so heavily without walking a dune-crest; you recognize Stilgar by the faint scent of creosote, leather oil, and cold spice-tea. "
            "Through the narrow seam of the curtain, lamplight glints softly along the milky curve of an unsheathed crysknife held motionless beside his knee. "
            "The Naib who loved Paul and Chani like his own blood stands wrestling with an older law than mercy."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Part the curtain unarmed and ask Stilgar softly what dream of Chani brought him to your door.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shame breaks across Stilgar's weathered face as he slams the blade home, dropping to one knee to confess that ghosts of the old desert torment his sleep with fears of Abomination.",
                        "next": "b3_a01_e11",
                    },
                    {
                        "text": "Stilgar steps back into the dark corridor with stiff pride, insisting he was merely checking the inner watch locks and ordering you harshly back beneath your sleeping blanket.",
                        "next": "b3_a01_e12",
                    },
                    {
                        "text": "Meeting his eyes unafraid, you see he has not come solely from tribal fear; a coded whisper from Arrakeen warned him that Alia intends to seize the twins by force.",
                        "next": "b3_a01_e13",
                    },
                ],
            },
            {
                "text": "Remind him in flat, steady Fremen law that an unsheathed crysknife must draw blood before returning home.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Without hesitation Stilgar nicks the heel of his own scarred thumb to honor the Maker's tooth, swearing a blood-sealed oath that his blade will guard you rather than judge you.",
                        "next": "b3_a01_e13",
                    },
                    {
                        "text": "Stilgar's jaw locks as he glares down at your small frame, rasping that no nine-year-old boy teaches a forty-year Naib the sacred etiquette of Shai-Hulud's tooth.",
                        "next": "b3_a01_e12",
                    },
                    {
                        "text": "Before he can sheathe the blade, Ghanima steps silently from the shadow behind him with a practice dagger at his belt, proving how easily the twins could outmaneuver Tabr's finest guards.",
                        "next": "b3_a01_e11",
                    },
                ],
            },
            {
                "text": "Stay silent beneath your blanket and let Stilgar conquer his own conscience without witnessing his weakness.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "After ten agonizing heartbeats the blade clicks softly back into its sheath, and Stilgar's retreating tread carries the settled weight of a guardian who chose faith over dread.",
                        "next": "b3_a01_e11",
                    },
                    {
                        "text": "Your stillness spares his pride tonight, yet Ghanima whispers bitterly in the dark that leaving a loyal man trapped between oath and superstition invites fatal hesitation later.",
                        "next": "b3_a01_e13",
                    },
                    {
                        "text": "Listening through the stone wall, you hear Stilgar mutter Alia's name in anguished confusion down the gallery, revealing he fears the Regent's madness far more than yours.",
                        "next": "b3_a01_e12",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Speak the exact teasing nickname Chani used for Stilgar after his first water-ring council.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The crysknife slips into Stilgar's belt as grief and devotion overwhelm suspicion; he touches your brow in the old desert blessing, seeing Chani's fierce integrity living unbroken inside you.",
                        "next": "b3_a01_e13",
                    },
                    {
                        "text": "Stilgar staggers back against the rock wall as though struck by lightning, horrified that a dead woman's secret jest spills from a boy's mouth in the dead of night.",
                        "next": "b3_a01_e12",
                    },
                    {
                        "text": "Through the resonant memory of Chani's affection, you feel Stilgar's loyalty lock permanently to your survival—yet you also taste the bittersweet price of wielding a mother's ghost as armor.",
                        "next": "b3_a01_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e07",
        "title": "Dispatches from Alia's Silver Throne",
        "prose": (
            "Morning brings a courier in the black-and-emerald vestments of St. Alia's Temple, reeking of city perfume rather than clean stillsuit musk. "
            "On Tabr's council table he unrolls a spice-paper decree sealed in red wax with the Atreides hawk: Regent Alia invites—nearly commands—her beloved niece and nephew to attend the seasonal pilgrimage rites in Arrakeen's Keep. "
            "Irulan traces the flourishes of the calligraphy with narrowed Bene Gesserit eyes, noting a harsh downward slant that never belonged to young Alia's hand."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_alia",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Dictate a courteous refusal invoking Tabr's spring water-fast to buy time while you study Alia's shift.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan approves your deft blend of Fremen piety and courtly delay, sealing the reply so smoothly that Alia's priests cannot protest without publicly insulting Tabr's sacred customs.",
                        "next": "b3_a01_e12",
                    },
                    {
                        "text": "The Qizarate courier stiffens and hints darkly that refusing St. Alia of the Knife invites ecclesiastical inquiry into whether rebellious tutors are turning the heirs against the Regency.",
                        "next": "b3_a01_e13",
                    },
                    {
                        "text": "Watching the courier's eyes dart toward Irulan's writing desk, you realize the summons was bait designed to test who truly commands Sietch Tabr's political spine.",
                        "next": "b3_a01_e14",
                    },
                ],
            },
            {
                "text": "Accept the summons conditionally, demanding Duncan Idaho escort your party across the open erg personally.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan nods at the shrewd maneuver, knowing that naming Duncan forces Alia to reveal whether her Mentat-ghola husband still holds trusted authority inside the Keep.",
                        "next": "b3_a01_e13",
                    },
                    {
                        "text": "Ghanima argues fiercely against walking into Arrakeen's gilded snare under any escort, warning that Alia's Temple halls swarm with fanatics who would separate you the moment you cross the doors.",
                        "next": "b3_a01_e12",
                    },
                    {
                        "text": "At Duncan's name the courier's smooth smile cracks for half a breath, exposing a growing frost between the Regent and the loyal swordmaster she married.",
                        "next": "b3_a01_e14",
                    },
                ],
            },
            {
                "text": "Write a terse personal margin note asking Aunt Alia directly which voice dictated her new palace edicts.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan inhales sharply at the blade-edged provocation, yet acknowledges that jarring the real Alia inside the Regency may be the last mercy left before the shadow consumes her completely.",
                        "next": "b3_a01_e12",
                    },
                    {
                        "text": "Irulan stays your stylus firmly, warning that cornering a wounded pre-born Regent by letter will only accelerate her strike before you possess allies or strength to survive it.",
                        "next": "b3_a01_e14",
                    },
                    {
                        "text": "Even before the ink dries, Ghanima catches the faint scent of rancid Giedi Prime musk clinging to the red wax—a grotesque echo neither of you can yet explain.",
                        "next": "b3_a01_e13",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-check the courier's seal, ink pressure, and travel timings to reconstruct the hidden faction behind the summons.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your rapid projection strips away the ceremonial phrasing, exposing a coordinated Temple-priesthood timetable engineered to seize guardianship of Tabr before Lady Jessica can return from Caladan.",
                        "next": "b3_a01_e12",
                    },
                    {
                        "text": "Irulan blinks in stunned apprehension at your machine-cold deduction, quietly reminding you that pure Mentat logic cannot predict the erratic appetites of a fractured mind.",
                        "next": "b3_a01_e13",
                    },
                    {
                        "text": "One anomalous line in the ledger reveals an unrecorded spice payment routed toward a forgotten southern sietch, pointing toward a conspiracy far older than Alia's current madness.",
                        "next": "b3_a01_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e08",
        "title": "Ghanima's Mirror Game",
        "prose": (
            "Deep beneath Tabr's living quarters lies the ancient water-catchment gallery, where cool stone pillars breathe quiet mist over dark, priceless reservoirs. "
            "Here no priest or guard dares intrude without a Naib's seal. "
            "Ghanima sits cross-legged across from you, knees drawn tight, her eyes flickering as a thousand ancestral memories jostle beneath her nine-year-old brow. "
            "When a sudden surge of ancient imperial fury swells behind your own skull, she raises one palm in the twin ritual you invented to keep from drowning."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Anchor yourself in Chani's memory of simple desert sun and let Ghanima call you back by your own true name.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima's voice rings clean across the dark water, peeling away centuries of borrowed rage until only two living children remain breathing beside Tabr's quiet reservoir.",
                        "next": "b3_a01_e14",
                    },
                    {
                        "text": "The calm anchor holds for a heartbeat before an older warrior-king batters the gate, forcing Ghanima to slap your wrist sharply to snap you back into the damp stone cold.",
                        "next": "b3_a01_e13",
                    },
                    {
                        "text": "When the echoes recede, Ghanima confesses softly that she fears what will happen on the day necessity drives you apart and neither twin holds the mirror for the other.",
                        "next": "b3_a01_e15",
                    },
                ],
            },
            {
                "text": "Test the surging ancestor instead of banishing it, studying how ancient conquerors seize weak-willed hosts.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Holding the fierce phantom at sword's length inside your mind, you map its exact lures of vanity and grievance, gaining cold immunity against the very trap devouring Aunt Alia.",
                        "next": "b3_a01_e14",
                    },
                    {
                        "text": "Ghanima hisses in genuine alarm as your voice deepens half an octave, grabbing both your shoulders and shaking you hard until your own green-flecked humor returns.",
                        "next": "b3_a01_e15",
                    },
                    {
                        "text": "Peering briefly through that antique tyrant's eyes reveals a chilling truth: every lone ego eventually cracks unless a lawful inner council governs the multitude.",
                        "next": "b3_a01_e13",
                    },
                ],
            },
            {
                "text": "Break the trance completely and race Ghanima along the dry cistern ledge to reclaim your young, mortal bodies.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Laughter echoes off the vaulted rock as breathless motion burns away stale millennia, reminding you both that sweat, skinned knuckles, and shared trust remain stronger than dead emperors.",
                        "next": "b3_a01_e13",
                    },
                    {
                        "text": "Even mid-sprint your prana-bindu footwork falls with eerie, silent precision, leaving Ghanima panting by the archway with the sobering realization that ordinary childhood was never truly yours.",
                        "next": "b3_a01_e15",
                    },
                    {
                        "text": "At the top of the cistern steps you almost collide with Irulan holding a warm cloak, whose watchful relief shows she counts every minute you stay away from her sight.",
                        "next": "b3_a01_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e09",
        "title": "The Guild's Dry-Sand Tithe",
        "prose": (
            "On Sietch Tabr's shaded trade apron, wooden crates of damp valley dates crowd beside dwindling spice-fiber sacks of raw melange. "
            "A Spacing Guild liaison in pale gray robes negotiates smoothly with Tabr's quartermasters while his Ixian companion taps a concealed brass hygrometer tucked beneath his cuff. "
            "Stilgar watches from the rock parapet with undisguised disgust; every season the off-worlders pay steeper silver for lighter sacks while whispering nervously about cloud cover over the southern erg."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Confront the Ixian factor openly about his hidden hygrometer and demand why the Guild fears rain.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Caught red-handed by a nine-year-old heir, the Guild envoy bows low and admits in tight whispers that rising humidity threatens the entire interstellar navigation monopoly within two generations.",
                        "next": "b3_a01_e16",
                    },
                    {
                        "text": "The liaison masks his shock behind icy bureaucratic politeness, deflecting your charge while complaining to Stilgar that imperial wards should not interfere in chartered CHOAM commerce.",
                        "next": "b3_a01_e15",
                    },
                    {
                        "text": "As the Ixian hides his gauge, you catch him trading a rapid finger-sign with an Arrakeen customs agent, proving off-world syndicates already fund secret alternatives to Arrakis's spice.",
                        "next": "b3_a01_e14",
                    },
                ],
            },
            {
                "text": "Offer the Guild quiet access to Tabr's honest dune surveys in exchange for unredacted off-world shipping manifests.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Intrigued by an heir who bargains like a Landsraad sovereign, the Guildsman slides a micro-film reel into your sleeve listing every Great House quietly hoarding spice off-world.",
                        "next": "b3_a01_e15",
                    },
                    {
                        "text": "Stilgar strides down the apron and cuts the trade short, snarling that Fremen desert lore is never sold to spice-addicted off-worlders who never wore a stillsuit in their lives.",
                        "next": "b3_a01_e16",
                    },
                    {
                        "text": "Checking the shipping dates on the Guildsman's manifest reveals a sudden spike in private Heighliner charters bound for Salusa Secundus and Caladan inside the same fortnight.",
                        "next": "b3_a01_e14",
                    },
                ],
            },
            {
                "text": "Stand silently beside Stilgar in full desert stillness until the off-worlders grow unnerved and overplay their hand.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unblinking spice-blue stare breaks the Guild envoy's rehearsed banter, pushing him to double Tabr's water-equipment credit just to escape the rock apron ahead of dusk.",
                        "next": "b3_a01_e16",
                    },
                    {
                        "text": "Unmoved by silent theater, the merchants seal their melange casks at the low Regency rate and leave Stilgar brooding bitterly over how swiftly imperial coin cheapened Fremen pride.",
                        "next": "b3_a01_e15",
                    },
                    {
                        "text": "In the quiet before liftoff, the Ixian mutters a Tleilaxu proverb under his breath, warning you that multiple foreign laboratories are already gambling on the fall of Alia's Regency.",
                        "next": "b3_a01_e14",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the spice-scented nexus around the Guild envoy to glimpse where melange scarcity drives humanity.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "A dizzying silver corridor opens above the trade apron, showing star-lanes freezing shut and stagnant worlds dying quietly unless an unbearable shock scatters humanity beyond every leash.",
                        "next": "b3_a01_e14",
                    },
                    {
                        "text": "The Guild envoy's own faint spice-haze clouds the edge of your vision, jarring you backward with a metallic taste while Stilgar steadies your elbow against the stone parapet.",
                        "next": "b3_a01_e16",
                    },
                    {
                        "text": "Before the trance dissolves, you sense the Guildsman recoil in sudden terror—proof his distant Navigators just felt a new, brighter oracle flare into view on Arrakis.",
                        "next": "b3_a01_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e10",
        "title": "The First Rain on Tabr's Cliff",
        "prose": (
            "\"They cheered the first drops that blackened the dust, never guessing they applauded the funeral of the god who made them strong.\" "
            "—from Harq al-Ada, Chronicles of the Greening. "
            "Thunder cracks like artillery over the Shield Wall, and cold, heavy rain strikes Sietch Tabr's entrance cleft for the first time in Fremen memory. "
            "Bare-headed youths run laughing onto the wet stone ledge to catch water on their tongues, while grizzled Fedaykin recoil inside the moisture seals as though acid fell from the heavens. "
            "Stilgar stands frozen on the threshold while Irulan pulls her shawl tight."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Step beside Stilgar in the doorway and grieve openly for the dying dunes that forged the Fremen spirit.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A single forbidden tear cuts through the dust on Stilgar's cheek as he grips your shoulder, recognizing that Paul's son remembers the sacred harshness the younger generation gladly trades away.",
                        "next": "b3_a01_e18",
                    },
                    {
                        "text": "Irulan lays a gentle hand on your sleeve, arguing softly that no people can remain trapped in thirst forever merely to preserve the grim virtues of their grandfathers.",
                        "next": "b3_a01_e19",
                    },
                    {
                        "text": "Listening to the drumming rain inside the darkened cleft, your ancestral memories surge with a fierce warning: water without discipline breeds softness, and softness invites the predator.",
                        "next": "b3_a01_e17",
                    },
                ],
            },
            {
                "text": "Walk out into the cold downpour beside Ghanima to feel firsthand the element that turns desert myths mortal.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Water streams across your cheeks like melted glass, awakening ancient Caladan seas inside Other Memory while reminding you that survival demands adapting to change rather than worshipping stasis.",
                        "next": "b3_a01_e17",
                    },
                    {
                        "text": "Stilgar bellows in outraged alarm and drags you both back beneath the overhang, scolding that the heirs of Muad'Dib will not mock the old water-discipline before watching elders.",
                        "next": "b3_a01_e18",
                    },
                    {
                        "text": "Out on the slick rock shelf you spot a lone drenched messenger climbing Tabr's back trail on foot—bringing stark tales from Arrakeen's Temple steps before the priests can silence them.",
                        "next": "b3_a01_e19",
                    },
                ],
            },
            {
                "text": "Command the youths back inside to seal the spice-stores before damp ruins Tabr's sacred melange hoard.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your crisp practical order snaps the laughing youths back into discipline, earning silent nods from the older water-masters as they haul heavy plastene tarps over the spice bins.",
                        "next": "b3_a01_e18",
                    },
                    {
                        "text": "Two boastful young warriors grumble beneath their breath that Tabr's children act like miserly Qizarate landlords even while heaven pours free water across the cliffs.",
                        "next": "b3_a01_e17",
                    },
                    {
                        "text": "Hurrying into the dark spice-vaults ahead of the damp exposes half-empty bins whose seals were quietly broken weeks ago—a theft Stilgar never logged in Tabr's ledger.",
                        "next": "b3_a01_e19",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the barometric drop and lightning azimuth to show Stilgar how artificially seeded clouds choke the erg.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You trace the unnatural storm front with uncanny precision, proving weather-control satellites once banned by Muad'Dib now nudge rain onto the dunes, igniting cold fury in Stilgar's eyes.",
                        "next": "b3_a01_e18",
                    },
                    {
                        "text": "The storm wind drowns half your words as Irulan pulls you indoors, troubled that your ecological diagnosis sounds less like a boy's grief than a planetary sovereign's indictment.",
                        "next": "b3_a01_e19",
                    },
                    {
                        "text": "Pinpointing the storm's artificial vector reveals that the rain deliberately skirts Arrakeen's spice silos while hammering the old Fremen sietches—an instrument of slow political domestication.",
                        "next": "b3_a01_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e11",
        "title": "The Bene Gesserit Primer",
        "prose": (
            "By late afternoon, rain drums steadily against the high stone vents while Irulan lays three ivory cylinders of Sisterhood training onto her lamp-lit desk. "
            "She knows your blood already carries centuries of Reverend Mother memory through Lady Jessica, yet she offers to drill you and Ghanima in formal prana-bindu breath and Voice pitch. "
            "\"Borrowed instincts are not armor,\" Irulan murmurs, her eyes grave. \"Only chosen discipline separates a living mind from a chorus of ghosts.\""
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Accept Irulan's structured drills patiently, anchoring ancient Sisterhood arts inside your own nine-year-old muscle memory.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan smiles with rare pride as your breathing slows to a blade-sharp cadence, quietly building conscious sinew over instincts that might otherwise belong more to dead ancestors than to you.",
                        "next": "b3_a01_e20",
                    },
                    {
                        "text": "Halfway through the third kata your reflexes jump a beat ahead of her lesson, leaving Irulan pale as she realizes how effortlessly ancient muscle memory overrides childish limits.",
                        "next": "b3_a01_e19",
                    },
                    {
                        "text": "Between breath counts Irulan mentions Lady Jessica's old Wallach IX teacher with sudden wistfulness, letting slip that she expects Jessica herself to inspect Tabr before the next quarter-moon.",
                        "next": "b3_a01_e18",
                    },
                ],
            },
            {
                "text": "Decline the Sisterhood cylinders and insist Atreides heirs must forge a discipline Wallach IX cannot predict.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan slowly closes the ivory cases, acknowledging with sober respect that the Bene Gesserit breeding plan shattered the moment Jessica bore a son instead of an obedient daughter.",
                        "next": "b3_a01_e20",
                    },
                    {
                        "text": "Irulan's tone sharpens into bruised frustration, warning grimly that reckless arrogance toward proven Bene Gesserit safeguards is precisely how pre-born children stumble blindfolded into Abomination.",
                        "next": "b3_a01_e19",
                    },
                    {
                        "text": "Your refusal draws an approving nod from Ghanima, who privately spotted a subtle Sisterhood conditioning cadence woven into the third scroll's introductory mantra.",
                        "next": "b3_a01_e18",
                    },
                ],
            },
            {
                "text": "Turn the lesson around and ask Irulan how Bene Gesserit Truthsayers diagnose possession inside a Regent's court.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan lowers her voice and lists the telltale signs—sudden appetites, archaic phrasing, cruelty masked as piety—every syllable painting an unmistakable portrait of St. Alia.",
                        "next": "b3_a01_e19",
                    },
                    {
                        "text": "Irulan shuts the study door firmly and refuses to name Alia aloud, cautioning that speaking treason inside a sietch wired with Qizarate ears could get them all killed.",
                        "next": "b3_a01_e18",
                    },
                    {
                        "text": "While reciting the clinical litany, Irulan trembles faintly at the mention of Harkonnen appetites, unknowingly handing you the exact diagnostic key you will need when Alia arrives.",
                        "next": "b3_a01_e20",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch a single harmonic syllable to break Irulan's guarded posture and ask what she hides from Stilgar.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Irulan's fingers unclench instantly at the resonant pitch, releasing a breathless confession that Lady Jessica's Guild transport already approaches Arrakis with orders to test Alia and the twins.",
                        "next": "b3_a01_e20",
                    },
                    {
                        "text": "Trained in Voice resistance since infancy, Irulan snaps her chin up in icy anger, admonishing you sharply never to wield Sisterhood compulsion against the one woman trying to save you.",
                        "next": "b3_a01_e19",
                    },
                    {
                        "text": "Even as Irulan recovers her composure, the brief compulsion cracks open a deeper secret: she carries a hidden poison vial meant not for you, but for herself if Alia breaks her.",
                        "next": "b3_a01_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e12",
        "title": "Alia's Unexpected Visitation",
        "prose": (
            "Without warning, the beat of emerald-winged ornithopters rattles the loose scree outside Tabr's landing shelf. "
            "Minutes later, St. Alia of the Knife sweeps through the moisture seal flanked by crimson-sashed Temple guards, her green robes perfumed with heavy city ambergris that makes Stilgar wince. "
            "At twenty-five, your aunt looks luminous yet taut as over-spun wire. "
            "When she kneels to embrace you and Ghanima, her smile shines too bright, and beneath her lavender scent lurks a cold, amused mockery entirely alien to House Atreides."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Return Alia's embrace calmly while searching her pupils for any trace of the loyal sister Paul once trusted.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For one wrenching heartbeat the real Alia surfaces in tears behind her dilated pupils, squeezing your shoulder with desperate tenderness before a cold veil snaps back across her face.",
                        "next": "b3_a01_e19",
                    },
                    {
                        "text": "Alia laughs too loudly and holds you at arm's length, mocking Stilgar's damp cave air while remarking how solemnly desert boys stare at their own Regent.",
                        "next": "b3_a01_e20",
                    },
                    {
                        "text": "Pressed briefly against her collarbone, you feel her heartbeat spike at the sight of Stilgar's crysknife—not with fear, but with a fat, wheezing glee that chills your marrow.",
                        "next": "b3_a01_e21",
                    },
                ],
            },
            {
                "text": "Play the dutiful nine-year-old nephew and praise the gilded robes of her Temple retinue without challenge.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Flattered and momentarily off-guard, Alia relaxes her rigid scrutiny, granting you and Ghanima precious hours to observe her priests and speak privately with Duncan Idaho.",
                        "next": "b3_a01_e21",
                    },
                    {
                        "text": "Alia narrows her eyes at your sudden childish meekness, murmuring playfully to her priests that Paul's quiet son has grown altogether too polite since she last visited Tabr.",
                        "next": "b3_a01_e19",
                    },
                    {
                        "text": "Turning away in smug satisfaction, Alia lets slip an archaic Giedi Prime idiom to her chamberlain, confirming beyond doubt that an enemy ancestor now sits beside her throne.",
                        "next": "b3_a01_e20",
                    },
                ],
            },
            {
                "text": "Ask innocently before her guards why the Regent's water-edicts are drowning the sandtrout below Tabr.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A ripple of uneasy murmurs moves through the Fremen guards at your blunt question, forcing Alia to promise an ecological review while Stilgar hides grim satisfaction behind his beard.",
                        "next": "b3_a01_e21",
                    },
                    {
                        "text": "Alia's smile freezes like cracked glaze as she snaps that children who read too many dusty Kynes journals should attend palace tutors instead of lecturing the Imperium's Regent.",
                        "next": "b3_a01_e19",
                    },
                    {
                        "text": "At your mention of dying sandtrout, an ugly flash of triumph crosses Alia's mouth—betraying that whatever sits behind her eyes secretly relishes the slow ruin of Muad'Dib's desert.",
                        "next": "b3_a01_e20",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Brush gently against Alia's open ancestral resonance to name the dark passenger laughing behind her smile.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your mind touches hers like cold steel on grease, unveiling Baron Vladimir Harkonnen's bloated chuckle crouched behind her ribs before you withdraw untouched behind your twin barrier.",
                        "next": "b3_a01_e19",
                    },
                    {
                        "text": "Alia gasps and wrenches her hands off your shoulders as though burned, glaring with naked paranoid fury as the hidden Baron snarls silently at a nine-year-old spy.",
                        "next": "b3_a01_e20",
                    },
                    {
                        "text": "In that fleeting mental collision you realize the true horror: Alia did not merely fall to the Baron—she struck a desperate bargain with him to silence the screaming crowd.",
                        "next": "b3_a01_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e13",
        "title": "Duncan's Quiet Warning",
        "prose": (
            "While Alia's priests inspect Tabr's grain vaults, Duncan Idaho slips away to the narrow armory alcove where old Fedaykin practice blades hang oiled on stone pegs. "
            "His Tleilaxu metal eyes gleam flat silver beneath the glowglobe as he balances a weighted wooden crysknife with swordmaster grace. "
            "As Alia's husband and Mentat councilor, Duncan owes loyalty to the Regency, yet his weathered jaw carries the unmistakable grief of a soldier watching his own citadel rot from inside."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Take up a practice blade and ask Duncan plainly whether the woman he married still rules Arrakeen.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan freezes for one brutal second before tapping your wooden guard lightly, admitting in a dry whisper that he no longer recognizes the cold laughter echoing through Alia's private chambers.",
                        "next": "b3_a01_e20",
                    },
                    {
                        "text": "Duncan's silver eyes narrow in fierce, wounded loyalty as he snaps that a nine-year-old boy should not repeat palace gossip against the Regent who carried House Atreides for nine years.",
                        "next": "b3_a01_e21",
                    },
                    {
                        "text": "As you spar two quick exchanges, Duncan deliberately slips a folded micro-scroll into your belt sash—containing secret flight schedules for Lady Jessica's imminent arrival from Caladan.",
                        "next": "b3_a01_e22",
                    },
                ],
            },
            {
                "text": "Ask Duncan to evaluate Stilgar's guard rotation honestly and point out where Arrakeen assassins might strike.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stepping instantly into his old Ginaz instructor rhythm, Duncan sketches three blind spots around Tabr's ventilation shafts and quietly pledges to brief Stilgar before sunset.",
                        "next": "b3_a01_e21",
                    },
                    {
                        "text": "Duncan frowns and lowers his training blade, warning sharply that treating Alia's own guards like enemy commandos could spark the very Atreides civil war you hope to avert.",
                        "next": "b3_a01_e22",
                    },
                    {
                        "text": "Tracing the vulnerability on Tabr's outer cliff makes Duncan pause with sudden Mentat clarity—realizing the greatest danger to the twins will not arrive in Qizarate robes, but from Salusa Secundus.",
                        "next": "b3_a01_e20",
                    },
                ],
            },
            {
                "text": "Remind Duncan of his original oath to Duke Leto and ask where his sword stands if duty splits.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The mention of your grandfather straightens Duncan's spine like an electric jolt; he bows his head once and swears that an Atreides swordmaster serves the living line, never a corrupted throne.",
                        "next": "b3_a01_e22",
                    },
                    {
                        "text": "Pain flickers across Duncan's scarred brow as he protests that gholas are tired of being pulled in pieces between dead dukes, haunted widows, and children who speak like old generals.",
                        "next": "b3_a01_e20",
                    },
                    {
                        "text": "Behind his solemn vow you read Mentat anguish: Duncan already suspects he may soon have to perform an unforgivable act to shake Stilgar free of blind obedience to the Regency.",
                        "next": "b3_a01_e21",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Flash through a full Ginaz counter-feint to prove Paul's combat discipline lives intact inside your nine-year-old frame.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your blur of prana-bindu footwork taps Duncan's wrist before his blade finishes rising, wringing a fierce, stunned laugh from the old swordmaster as hope finally replaces his quiet despair.",
                        "next": "b3_a01_e21",
                    },
                    {
                        "text": "Duncan parries your strike with bruising Mentat speed and pins your wooden blade against the stone, growling that raw reflexes mean nothing if nine-year-old bones shatter in a real trap.",
                        "next": "b3_a01_e22",
                    },
                    {
                        "text": "Catching his breath, Duncan stares at the precise angle of your stance—an unmistakable House Atreides cadence that convinces him to leak Alia's inner council secrets directly to Irulan.",
                        "next": "b3_a01_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e14",
        "title": "The Dream of the Sandtrout Skin",
        "prose": (
            "\"My father looked upon the Golden Path and turned away because his heart still knew how to be human; I woke inside the womb knowing how little mercy history leaves.\" "
            "—from The Stolen Journals, Fragment IV. "
            "Before dawn breaks over Tabr, you jerk upright on your sleeping pallet soaked in cold sweat from a spice-dream neither Paul nor Chani ever dared finish. "
            "Across the stone alcove, Ghanima sits wide-eyed with her arms locked around her knees, trembling from the exact same vision: silver-green living armor sealing human skin across three thousand lonely years."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Swear softly to Ghanima that you will examine the Golden Path unflinchingly rather than flee as Paul fled.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima's breath shudders out in quiet sorrow as she clasps your cold fingers, recognizing that one twin must bear the monstrous crucible so humanity never sleeps into silent extinction.",
                        "next": "b3_a01_e23",
                    },
                    {
                        "text": "Ghanima pulls her hand back fiercely, whispering that surrendering human warmth to a desert nightmare turns you into a cold god no better than the Qizarate idols your father despised.",
                        "next": "b3_a01_e22",
                    },
                    {
                        "text": "Speaking the oath aloud sends an eerie shimmer through the spice-residue in your blood, confirming your father's blind shadow still wanders the erg hoping his son never takes this step.",
                        "next": "b3_a01_e21",
                    },
                ],
            },
            {
                "text": "Reject the metamorphosis for now and insist you can save the desert through politics and Fremen renewal.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima exhales in desperate relief and leans her brow against yours, eager to believe that human courage, Stilgar's sietches, and smart diplomacy might still outrun the terrible vision.",
                        "next": "b3_a01_e21",
                    },
                    {
                        "text": "Even as you speak the hopeful words, cold mathematical visions tick beneath your ribs, showing every mortal coalition collapsing within two centuries into absolute stagnation and hunter-seeker doom.",
                        "next": "b3_a01_e23",
                    },
                    {
                        "text": "A soft scrape beyond the hallway curtain warns that Irulan stood listening in the predawn dark, shaken to hear nine-year-old twins debating the survival of the entire human species.",
                        "next": "b3_a01_e22",
                    },
                ],
            },
            {
                "text": "Compare the dream's blind spots with Ghanima to learn what Alia's clouded spice-trances fail to see.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Comparing every jagged frame exposes a crucial flaw: Alia's reckless spice overdoses shattered her oracle sight, leaving her blind to both the approaching Corrino snare and your hidden growth.",
                        "next": "b3_a01_e22",
                    },
                    {
                        "text": "Probing the blurred seams triggers a pounding migraine behind both your temples, forcing you to swallow raw spice-coffee before the waking dream draws Stilgar's anxious guards.",
                        "next": "b3_a01_e21",
                    },
                    {
                        "text": "In the darkest gap of the shared dream you glimpse a distant woman carrying Atreides blood whom no oracle can ever track—a seed that will require millennia to bloom.",
                        "next": "b3_a01_e23",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Dive deliberately back into the spice-dream's furnace to map the exact price of Kralizec and survival.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You hold steady inside the searing nexus until every branch clears: only an unforgettable predator's peace can breed humans wild and invisible enough to escape the coming extinction machines.",
                        "next": "b3_a01_e23",
                    },
                    {
                        "text": "The immensity of three thousand solitary years slams against your young heart like a falling cliff, leaving blood at your nostrils until Ghanima drags you gasping back to Tabr's stone.",
                        "next": "b3_a01_e21",
                    },
                    {
                        "text": "Returning from the abyss, you notice your fingers curling instinctively as though already remembering the cool clasp of sandtrout cilia—a silent transformation already begun in spirit.",
                        "next": "b3_a01_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e15",
        "title": "Corrino Spies in the Bazaar",
        "prose": (
            "Down in Tabr's lower trading concourse, where city Fremen barter stillsuit seals for gaudy off-world silks, Irulan intercepts a merchant carrying carved spice-wood toys destined for the twins' chambers. "
            "Inside a hollow hawk figurine she pries free a hairline ridulian wafer etched with the double-hook cipher of House Corrino. "
            "Her pale hands stay rock-steady as she spreads the decoded fragment on a low stone bench: her sister Wensicia on Salusa Secundus has begun buying eyes inside Sietch Tabr."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Urge Irulan to feed false schedules back through the captured courier so Wensicia tips her real weapon early.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's courtly training flashes alive as she drafts a flawlessly poisoned itinerary, turning her sister's arrogance into a clean lens pointed straight back toward Salusa Secundus.",
                        "next": "b3_a01_e23",
                    },
                    {
                        "text": "Irulan hesitates, warning that counter-espionage games often burn the pawns closest to the board and could expose Stilgar's loyal guards to Corrino retaliation in the open dunes.",
                        "next": "b3_a01_e22",
                    },
                    {
                        "text": "Checking the toy hawk's resin smell, Ghanima detects a faint biological lure baked into the varnish—proof Wensicia is conditioning something alive to hunt royal scent markers.",
                        "next": "b3_a01_e24",
                    },
                ],
            },
            {
                "text": "Hand the Corrino wafer straight to Stilgar's Fedaykin and sweep the bazaar clean of off-world informants.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's veterans seal the concourse gates within minutes, rooting out three compromised water-brokers and restoring a harsh, familiar desert vigilance along Tabr's lower tunnels.",
                        "next": "b3_a01_e22",
                    },
                    {
                        "text": "The noisy raid terrifies honest spice-traders and sends word straight to Arrakeen's Temple that Sietch Tabr is fortifying itself against outside authority.",
                        "next": "b3_a01_e24",
                    },
                    {
                        "text": "During interrogation one trapped peddler swears his gold came not from Salusa Secundus alone, but through an Arrakeen priest close to Alia's own inner chamber.",
                        "next": "b3_a01_e23",
                    },
                ],
            },
            {
                "text": "Ask Irulan gently whether any fragment of Corrino sisterhood still tempts her toward Wensicia's cause.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan snaps the ridulian wafer cleanly in half across her knee, meeting your eyes without flinching as she declares that her only family left on Arrakis stands in this room.",
                        "next": "b3_a01_e22",
                    },
                    {
                        "text": "Hurt flares briefly beneath Irulan's cool composure as she reminds you bitterly that she forfeited throne, Sisterhood favor, and Corrino blood nine years ago to guard Chani's children.",
                        "next": "b3_a01_e23",
                    },
                    {
                        "text": "Even as Irulan affirms her fidelity, she silently pockets Wensicia's wax signet—anticipating a coming crisis where she may need her sister's seal to ransom young Prince Farad'n's ear.",
                        "next": "b3_a01_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e16",
        "title": "The Worm That Refused the Damp",
        "prose": (
            "Far south of Tabr's tamarisk windbreaks, where stubborn golden sand still fights the creeping sagebrush, Stilgar leads you and Ghanima onto a low rock crest at dusk. "
            "Without any thumper beating the erg, a scarred juvenile sandworm breaches violently two hundred meters below, its cinnamon-smelling segments thrashing as wet evening mist scalds its open rings. "
            "Seconds later the wounded Maker dives furiously southward toward the shrinking deep desert, leaving bitter alkali steam curling in the cooling air."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Kneel beside Stilgar in the ancient Fremen blessing for Shai-Hulud and vow the desert will not die quietly.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar bows his graying head beside yours over the cooling grit, finding renewed courage in the certainty that Muad'Dib's son still hears the dying heartbeat of Arrakis.",
                        "next": "b3_a01_e24",
                    },
                    {
                        "text": "Ghanima murmurs grimly that prayers alone never halted a rising water table, warning that unless someone breaks Arrakeen's greening machinery, our grandchildren will see worms only in museums.",
                        "next": "b3_a01_e23",
                    },
                    {
                        "text": "While your knees press the damp sand, a sudden surge of ancestral hunger rises from the spice-rich dust—reminding you how fragile the boundary remains between human reverence and inner swarm.",
                        "next": "b3_a01_e17",
                    },
                ],
            },
            {
                "text": "Point out to Stilgar how swiftly the damp edge advanced since last season and press him to hide deep-erg caches.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Recognizing sound desert logistics beneath your nine-year-old voice, Stilgar agrees to stock three unmarked water-and-thumper caches beyond the southern rim without informing Arrakeen's clerks.",
                        "next": "b3_a01_e24",
                    },
                    {
                        "text": "Stilgar bristles at the implication that Tabr should prepare for outlaw flight, insisting proud Fremen do not skulk like water-stealing Jacurutu fugitives on their own homeworld.",
                        "next": "b3_a01_e23",
                    },
                    {
                        "text": "At the casual mention of secret southern desert caches, your ancestral memory flashes with forbidden maps of Fondak and Jacurutu—names no living Fremen dares speak aloud.",
                        "next": "b3_a01_e17",
                    },
                ],
            },
            {
                "text": "Follow the retreating worm's trail with Ghanima to measure how deep the dry sand still runs.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Walking the blistered trench in silent desert rhythm shows you the exact narrowing corridor where wild worms still survive, etching a living map into your memory for days ahead.",
                        "next": "b3_a01_e23",
                    },
                    {
                        "text": "Stilgar calls you both back sharply from the crumbling lip, furious that royal wards would risk open sand at twilight when wind-borne spies patrol the ridges.",
                        "next": "b3_a01_e17",
                    },
                    {
                        "text": "Along the edge of the worm-track you spot fresh padded paw-prints far larger than any desert fox—an alien predator's scouting trail already skirting Tabr's perimeter.",
                        "next": "b3_a01_e24",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Set your bare ear to the dune stone and read the distant bass rumble of every surviving Maker.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Deep vibrations travel straight through your cheekbones like drummed brass, counting the shrinking wild herds across the southern bled and proving your blood already speaks the worm's language.",
                        "next": "b3_a01_e24",
                    },
                    {
                        "text": "The raw resonance of a scalded Maker slams through your nervous system in blinding empathy, leaving you gasping against the rock while Stilgar catches you by the stillsuit harness.",
                        "next": "b3_a01_e17",
                    },
                    {
                        "text": "Beneath the fleeing worms' low rumble you detect the unmistakable faint beat of an unlogged ornithopter dropping crates far south—confirming someone secretly harvests spice outside Alia's registry.",
                        "next": "b3_a01_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e17",
        "title": "The Choir of Hungry Ghosts",
        "prose": (
            "Rain rattles softly against the outer rock seals while you stand alone inside Tabr's darkened spice-vault checking the dry casks. "
            "Without Ghanima beside you to hold the twin mirror, the damp air and thick raw melange vapor suddenly loosen the latch inside your skull. "
            "A hundred ancient voices surge at once—conquerors, Bene Gesserit schemers, desert zealots, and one slick, wheezing Harkonnen shadow whispering that a nine-year-old boy should hand over the helm and rest."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Plant your feet in strict prana-bindu breath and banish every voice demanding dominion over your body.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Iron breath slows your racing pulse to thirty beats a minute, slamming the inner vault doors cleanly shut and leaving you soaked in sweat yet completely sovereign over your flesh.",
                        "next": "b3_a02_e01",
                    },
                    {
                        "text": "Your rigid wall holds back the roaring crowd, yet the oily Harkonnen voice lingers longest at the keyhole, mocking how closely your stubborn isolation resembles your doomed aunt's.",
                        "next": "b3_a02_e02",
                    },
                    {
                        "text": "Emerging shaken from the spice-vault, you realize brute suppression can only win one skirmish at a time; lasting sanity will demand forging a lawful treaty among the memories.",
                        "next": "b3_a02_e03",
                    },
                ],
            },
            {
                "text": "Summon Paul's quiet discipline to confront the oily Harkonnen voice directly and expose its cowardice.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paul's cool clarity slices through the greedy whisper like a clean crysknife, driving the Baron's phantom screeching back into darkness while reaffirming Atreides pride across your mind.",
                        "next": "b3_a02_e02",
                    },
                    {
                        "text": "Leaning too hard on your dead father nearly trades one passenger for another; for three dizzying heartbeats you forget your own nine-year-old height before shaking Paul's ghost loose.",
                        "next": "b3_a02_e01",
                    },
                    {
                        "text": "During the clash the retreating Harkonnen echo lets slip a smug gloating laugh about already holding a warmer throne in Arrakeen, confirming Alia's battle is nearly lost.",
                        "next": "b3_a02_e03",
                    },
                ],
            },
            {
                "text": "Flee the heavy melange vapor immediately and sprint up the stairs to find Ghanima and cold stone air.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Clean hallway air and Ghanima's fierce, grounding grip pull you swiftly back to shore, proving that knowing when to withdraw from spice-overload is wisdom rather than defeat.",
                        "next": "b3_a02_e03",
                    },
                    {
                        "text": "Stilgar catches sight of your white face and dilated blue eyes on the stairwell, reviving his unspoken terror that both Atreides twins walk the same cliff-edge as Alia.",
                        "next": "b3_a02_e01",
                    },
                    {
                        "text": "Even as the hallway chill clears your lungs, you carry away one chilling certainty: the Baron inside Alia now knows the twins can smell his rot across miles of rock.",
                        "next": "b3_a02_e02",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Convene the strongest benign ancestors into an orderly council to bind the predatory voices under law.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "A stern ancient pharaoh steps forward beside Paul and Chani to impose quiet law on the inner multitude, handing you the first glimmer of an indestructible sovereign coalition.",
                        "next": "b3_a02_e01",
                    },
                    {
                        "text": "Negotiating with dead emperors taxes your young nerves to the breaking point, dropping you to one knee beside the spice casks before the fragile inner truce snaps into place.",
                        "next": "b3_a02_e03",
                    },
                    {
                        "text": "From the newly quieted inner senate rises a sobering insight: Alia fell because she fought alone, whereas a shared inner republic can endure even millennia of solitude.",
                        "next": "b3_a02_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e18",
        "title": "Rumors of the Blind Preacher",
        "prose": (
            "\"Religion and law are the same iron collar whenever priests speak for a dead prophet who never asked for temples.\" "
            "—from Sayings of the Preacher at Arrakeen. "
            "At twilight a salt-crusted water-peddler slips into Tabr's common chamber with trembling news from the capital: a ragged, eyeless wanderer led by a desert boy has appeared on the Temple steps, denouncing St. Alia's priesthood in the unmistakable cadence of Paul Muad'Dib. "
            "Stilgar freezes with his spice-cup raised while Ghanima's fingernails press hard into your palm."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Question the peddler closely about the Preacher's exact words and whether the Temple guards dared arrest him.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The peddler whispers that Qizarate guards dropped their spears in paralyzed awe when the blind man rebuked them, confirming a terrifying resonance that no mere impostor could counterfeit.",
                        "next": "b3_a02_e03",
                    },
                    {
                        "text": "Stilgar slams his cup onto the stone table and orders the rumor-monger silenced, insisting fiercely that Paul Muad'Dib gave his water to Shai-Hulud nine years ago and ghosts do not preach.",
                        "next": "b3_a02_e02",
                    },
                    {
                        "text": "Listening to the peddler repeat a subtle Zensunni paradox from the Preacher's sermon, Ghanima goes pale—recognizing a private phrase Paul once spoke only beside Chani's birthing mat.",
                        "next": "b3_a02_e04",
                    },
                ],
            },
            {
                "text": "Remind Stilgar quietly that Fremen tradition honors truth from the deep desert regardless of whose throat speaks it.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's knotted brow softens into troubled respect as he admits the old desert never stopped judging Arrakeen's luxury, ordering scouts to watch the western erg tracks discreetly.",
                        "next": "b3_a02_e03",
                    },
                    {
                        "text": "An Arrakeen Temple scribe dining in Tabr's hall protests loudly that praising a heretic vagabond invites imperial sedition charges against Sietch Tabr's entire Naib council.",
                        "next": "b3_a02_e04",
                    },
                    {
                        "text": "Behind Stilgar's stern nod you read a poignant contradiction: half his heart prays the Preacher is merely a madman, while the other half aches desperately for Usul's return.",
                        "next": "b3_a02_e02",
                    },
                ],
            },
            {
                "text": "Whisper to Ghanima that whether the blind man is father or phantom, his heresy shatters Alia's religious shield.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima's dark eyes brighten with cold strategic clarity; if the Preacher cracks Qizarate infallibility from the street, Alia's priests can no longer hide Abomination behind Paul's sainted name.",
                        "next": "b3_a02_e02",
                    },
                    {
                        "text": "Ghanima squeezes your wrist in fierce reproach, reminding you that if your father truly survived the blind walk, treating his agony as a mere political lever would disgrace Chani's memory.",
                        "next": "b3_a02_e03",
                    },
                    {
                        "text": "Your quiet exchange draws a sharp sidelong glance from Irulan across the hall, who already suspects the blind wanderer will force every hidden faction onto Arrakeen's Temple square.",
                        "next": "b3_a02_e04",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your inner sight down the desert wind toward Arrakeen's plaza to sense the Preacher's true echo.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Across forty leagues of darkening sand your vision locks onto empty burned sockets brimming with bitter love—confirming your father walks alive in the erg and still dreads your path.",
                        "next": "b3_a02_e03",
                    },
                    {
                        "text": "Two rival prescient fields collide like thunderheads over Arrakeen, snapping your sight shut in blinding white static while Ghanima catches you before you tip off the bench.",
                        "next": "b3_a02_e04",
                    },
                    {
                        "text": "In the split second before the oracle interference blinds you, you sense the Preacher turn his eyeless face directly toward Sietch Tabr—knowing his own nine-year-old son just touched his mind.",
                        "next": "b3_a02_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e19",
        "title": "Alia's Mirror in the Lamp-Light",
        "prose": (
            "On the eve of her departure for Arrakeen, you pass the half-open hanging of the guest chamber and catch St. Alia alone before a burnished silver reflector. "
            "Her fingers clench a jeweled crysknife until the knuckles bleach white while her lips move in an angry, two-sided hiss—one syllable pleading in Alia's desperate voice, the next purring in a fat, mocking baritone. "
            "When her reflection catches your stillness in the doorway, her face snaps back into smooth imperial porcelain a half-heartbeat too late."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Speak gently to the real Alia trapped inside and offer to share the twin anchor technique before it is too late.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A raw sob escapes Alia's throat as the jeweled knife drops onto the rug; for three aching seconds she clutches your wrists in terror before pride and the Baron slam the door shut.",
                        "next": "b3_a02_e03",
                    },
                    {
                        "text": "Alia whips around with lethal Weirding speed, spitting that a nine-year-old infant dares pity the Regent who bore the Imperium alone while her mother fled to Caladan's beaches.",
                        "next": "b3_a02_e04",
                    },
                    {
                        "text": "Even as she orders you from the room in regal fury, you see her other hand trembling uncontrollably—proving the real Alia is losing hours at a time to her internal usurper.",
                        "next": "b3_a02_e05",
                    },
                ],
            },
            {
                "text": "Pretend you noticed nothing at all and deliver a bland household message about her morning ornithopter escort.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your flawless childlike blankness tricks the watchful presence behind Alia's eyes into lowering the blade, buying you safe passage down the hall without provoking an immediate strike.",
                        "next": "b3_a02_e04",
                    },
                    {
                        "text": "Alia studies your smooth posture in the silver glass and smiles cruelly, observing that Paul's little shadows have grown far too clever at pretending deafness when adults whisper.",
                        "next": "b3_a02_e05",
                    },
                    {
                        "text": "Backing quietly out of the doorway, you notice an emerald vial of raw spice-essence hidden behind her washbasin—evidence she doses herself heavily to silence voices that only grow louder.",
                        "next": "b3_a02_e03",
                    },
                ],
            },
            {
                "text": "Call out Baron Vladimir Harkonnen's name softly in the silent room to see how swiftly the mask tears.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's posture shifts instantly into an unmistakable heavy-shouldered swagger as cold amusement widens her mouth—exposing the ancient enemy in plain sight so neither twin ever doubts again.",
                        "next": "b3_a02_e05",
                    },
                    {
                        "text": "Rage turns Alia's eyes to poisoned jade as she lunges across the carpet, stopped only when Stilgar's heavy footsteps ring outside the curtain and force her to sheathe the knife.",
                        "next": "b3_a02_e03",
                    },
                    {
                        "text": "Before she regains her royal mask, the Baron's voice purrs through her lips that Lady Jessica's arrival will be delightfully entertaining—warning you he already plans a deadly welcome.",
                        "next": "b3_a02_e04",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Project Jessica's old Bene Gesserit ward-cadence across the room to jar the Baron off Alia's nerves.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Alia staggers against the dressing table as the resonant cadence drives the Baron sputtering backward, allowing your aunt one lucid, weeping whisper: 'Run from me before I destroy you both.'",
                        "next": "b3_a02_e03",
                    },
                    {
                        "text": "The ancient ward rebounds off Alia's frantic psychic chaos like sparks off flint, scorching your nerves with a wave of Harkonnen malice before you snap your own shields closed.",
                        "next": "b3_a02_e04",
                    },
                    {
                        "text": "Recovering beside the cracked reflector, the usurper inside Alia realizes you command ancestral discipline far beyond her reach—marking you instantly as the chief threat to his silent coup.",
                        "next": "b3_a02_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e20",
        "title": "The Caladan Beacon",
        "prose": (
            "A tight-beam pulse from Arrakeen's landing field sets Tabr's communications alcove humming before noon. "
            "Irulan lifts the warm strip of dispatch tape with hands that tremble just enough for Ghanima to notice: Lady Jessica has broken nine years of ocean exile on Caladan and descended aboard a Guild lighter with Gurney Halleck at her back. "
            "Every Fremen elder knows why a Bene Gesserit Reverend Mother returns unannounced to a court ruled by pre-born blood—she comes carrying the gom jabbar of judgment."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Welcome Jessica's return openly, trusting your grandmother's fierce Atreides heart over Wallach IX's cold mandates.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan breathes easier at your steady poise, remarking that if any living soul can read the rot inside Alia's Regency without blinking, it is the woman who bore Paul Muad'Dib.",
                        "next": "b3_a02_e04",
                    },
                    {
                        "text": "Ghanima counters sharply that Jessica abandoned Alia to the pre-born storm nine years ago and now arrives wearing Sisterhood robes that demand cold proof of our sanity.",
                        "next": "b3_a02_e05",
                    },
                    {
                        "text": "Reading between the landing manifest's brisk lines, Irulan notices Gurney Halleck brought smugglers' desert packs rather than court baggage—suggesting Jessica already expects violence.",
                        "next": "b3_a02_e06",
                    },
                ],
            },
            {
                "text": "Prepare with Ghanima to pass Jessica's Truthsayer inspection while keeping the Golden Path strictly hidden from her.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima agrees instantly, rehearsing the subtle breath-control and emotional shields needed to satisfy a Reverend Mother's scrutiny without letting Wallach IX seize the reins of your destiny.",
                        "next": "b3_a02_e05",
                    },
                    {
                        "text": "Irulan warns gently that hiding half-truths from Lady Jessica is a dangerous gamble; a single micro-hesitation could convince your grandmother that you conceal the same poison as Alia.",
                        "next": "b3_a02_e04",
                    },
                    {
                        "text": "Mapping Jessica's likely questions reveals a chilling twist: her Bene Gesserit superiors may order her to test not only whether you are sane, but whether you can be bred or controlled.",
                        "next": "b3_a02_e06",
                    },
                ],
            },
            {
                "text": "Send a coded warning through Gurney Halleck's old smuggler channel alerting Jessica that Alia is no longer alone.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan encodes your brisk warning onto an innocuous spice-barter reel, knowing Gurney's street-smart suspicion will carry the message straight to Jessica's ear before Alia's welcome feast.",
                        "next": "b3_a02_e06",
                    },
                    {
                        "text": "Stilgar objects sternly when he learns of the back-channel note, cautioning that bypassing Alia's official courier net gives Qizarate spies fresh pretext to raid Sietch Tabr.",
                        "next": "b3_a02_e04",
                    },
                    {
                        "text": "Within an hour an encrypted acknowledgment bounces back from Arrakeen spaceport signed with Gurney's baliset cipher—confirming Jessica already smelled treachery from orbit.",
                        "next": "b3_a02_e05",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace Jessica's landing trajectory through the swirling time-streams to see whether she arrives as shield or snare.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Spice-fire illuminates two intersecting roads: Jessica's razor-sharp test will hurt, yet her presence splits Alia's coalition wide open and carries the Sisterhood's discipline onto Salusa Secundus.",
                        "next": "b3_a02_e04",
                    },
                    {
                        "text": "Your oracle glance slams into a tangle of steel cages and roaring desert storms where Jessica's own fear triggers a desperate gamble, leaving your heart hammering in cold uncertainty.",
                        "next": "b3_a02_e06",
                    },
                    {
                        "text": "At the bright edge of the vision you see Gurney Halleck standing beside a grim Jacurutu cellar, proving your grandmother's return sets in motion the very crucible that will forge you.",
                        "next": "b3_a02_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e21",
        "title": "The Law of the Dying Erg",
        "prose": (
            "By lamp-lit dusk Stilgar convenes Tabr's water-ring elders around the cold stone basin to read Regent Alia's newest administrative decree aloud. "
            "All deep-desert thumpers and maker hooks not registered to Qizarate agricultural squads are to be surrendered so imperial canal crews can level the southern dunes without worm interference. "
            "Young city-minded Fremen murmur eager approval, while gray-bearded sandriders grip their crysknives in speechless rage—and Stilgar looks silently toward two nine-year-old heirs."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Stand beside the old sandriders and declare that any Fremen who surrenders his maker hooks surrenders his soul.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A fierce roar of fist-struck leather sweeps the elder benches as Stilgar tears the wax seal cleanly from the decree, refusing to disarm Tabr's riders for Arrakeen's canal clerks.",
                        "next": "b3_a02_e05",
                    },
                    {
                        "text": "The young water-barons sneer openly at your traditionalism, warning Stilgar that defying the Regent's modernization edict will cut Tabr off from imperial grain and CHOAM stipends.",
                        "next": "b3_a02_e06",
                    },
                    {
                        "text": "Watching the generational rift tear the room apart, you see with stark clarity how the Jihad's riches already hollowed out Fremen unity far more effectively than Harkonnen troops ever could.",
                        "next": "b3_a02_e07",
                    },
                ],
            },
            {
                "text": "Propose surrendering rusted ceremonial hooks publicly while caching Tabr's working desert gear in the deep caves.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar strokes his beard with grim, reluctant appreciation, recognizing the old guerrilla cunning that once beat Baron Harkonnen and ordering the hidden vaults packed before dawn.",
                        "next": "b3_a02_e06",
                    },
                    {
                        "text": "Two proud Fedaykin veterans protest that sneaking like smugglers beneath Alia's decrees dishonors Muad'Dib's name, forcing Stilgar to spend hard political capital keeping order.",
                        "next": "b3_a02_e07",
                    },
                    {
                        "text": "While the elders argue logistics, Duncan Idaho's quiet agent near the archway nods once in approval, confirming the Regency's own swordmaster wants Tabr armed and intact.",
                        "next": "b3_a02_e05",
                    },
                ],
            },
            {
                "text": "Warn the young Fremen sharply that when the last wild worm dies, Arrakis loses the only lever keeping off-world fleets at bay.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your blunt strategic truth silences the laughing youths instantly; even museum-minded city boys realize a green, spice-less Arrakis becomes just another conquered backwater to the Landsraad.",
                        "next": "b3_a02_e07",
                    },
                    {
                        "text": "An ambitious young sub-naib scoffs that off-world spice stockpiles will keep the Imperium rich for lifetimes, dismissing your nine-year-old warning as archaic sietch superstition.",
                        "next": "b3_a02_e05",
                    },
                    {
                        "text": "Your economic diagnosis makes Stilgar stare at you with sudden chilled awe, realizing you no longer think like a tribal ward but like an emperor calculating planetary survival.",
                        "next": "b3_a02_e06",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Lift Stilgar's own scarred maker hooks before the council and recite the oldest unbroken covenant of Shai-Hulud.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Ancient Chakobsa cadence pours from your young throat with such commanding desert authenticity that elders and youths alike bow their heads, swearing Tabr's hooks stay in Fremen hands.",
                        "next": "b3_a02_e05",
                    },
                    {
                        "text": "The archaic pre-Jihad dialect chills half the room even as it moves them, reminding anxious elders that no nine-year-old boy should remember chants older than Tabr's oldest cistern.",
                        "next": "b3_a02_e07",
                    },
                    {
                        "text": "Taking back his hooks, Stilgar whispers fiercely that if Alia ever commands him to betray the old desert completely, he will look to your word over the Silver Throne.",
                        "next": "b3_a02_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e22",
        "title": "Irulan's Oath in the Shadow",
        "prose": (
            "Late that evening, after the council hall empties and rain-chill creeps along Tabr's stone passages, Irulan kneels on the woven carpet of her scriptorium so her golden eyes meet yours on the level. "
            "She sets aside her imperial chronicles and clasps both your small hands and Ghanima's together. "
            "\"I failed your father and wronged your mother,\" she says in a voice stripped bare of every palace flourish. \"Whatever comes from Arrakeen, Wallach IX, or Salusa Secundus, I will stand in front of the knife.\""
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Golden_Path",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Accept Irulan's oath warmly and name her your trusted counsel before Stilgar and the coming court storm.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nine years of quiet penance finally lift from Irulan's brow as she bows her golden head over your joined hands, swearing an unbreakable devotion that no Sisterhood envoy can bend.",
                        "next": "b3_a02_e06",
                    },
                    {
                        "text": "Ghanima softens slightly yet reminds Irulan with cool Chani frankness that words in a quiet study are cheap compared to what Alia's Temple dungeons will soon test.",
                        "next": "b3_a02_e07",
                    },
                    {
                        "text": "Touching Irulan's pulse as she speaks, you feel no trace of deception—only an aching maternal resolve that will one day keep Ghanima alive when you must walk alone.",
                        "next": "b3_a02_e08",
                    },
                ],
            },
            {
                "text": "Tell Irulan plainly that loyalty to you may soon mean defying Lady Jessica, Alia, and her own Corrino blood.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan meets your austere warning without blinking, replying quietly that she already burned every bridge back to her old titles the night Chani died giving you life.",
                        "next": "b3_a02_e07",
                    },
                    {
                        "text": "A flash of wounded pride crosses Irulan's face as she asks quietly whether Atreides heirs must test every friend with steel before granting even a sliver of trust.",
                        "next": "b3_a02_e08",
                    },
                    {
                        "text": "Your harsh clarity prompts Irulan to unlock her secret wall-niche and share her private dossier on Wensicia's son Farad'n—a young Corrino prince far sharper than his scheming mother.",
                        "next": "b3_a02_e06",
                    },
                ],
            },
            {
                "text": "Ask Irulan to safeguard Ghanima above all else if an ambush ever splits the two of you apart.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's eyes widen at the eerie foresight behind your request, yet she seals the promise without hesitation while Stilgar nods solemnly from the shadowed threshold behind her.",
                        "next": "b3_a02_e08",
                    },
                    {
                        "text": "Ghanima jerks her hand free in sudden fierce anger, refusing to let you speak as though you already plan to disappear into the deep erg and leave her behind.",
                        "next": "b3_a02_e06",
                    },
                    {
                        "text": "Seeing Stilgar quietly listening at the doorway confirms that guardian and princess have finally laid aside nine years of mutual suspicion to form a united wall around you.",
                        "next": "b3_a02_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e23",
        "title": "The Gift of Royal Robes",
        "prose": (
            "Before dawn an ivory courier chest arrives through Tabr's cargo seal, bearing Arrakeen customs wax over an older, unmistakable Corrino ribbon. "
            "Inside lie two exquisite nine-year-old's desert cloaks stitched with gold Atreides hawks—a formal gesture of kinship from Lady Wensicia on Salusa Secundus, approved carelessly by Alia's palace clerks. "
            "Irulan catches her breath at the familiar Corrino weave, while Ghanima leans close to the collar and narrows her eyes at a faint, sharp animal musk baked beneath the dye."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_irulan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Burn the Corrino robes immediately in Tabr's waste furnace before any scent-trained predator locks onto their weave.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan applauds your swift caution as the gold-threaded cloth curls into bitter blue smoke, snapping Wensicia's distant leash before a hunter can smell the trail across the dunes.",
                        "next": "b3_a02_e07",
                    },
                    {
                        "text": "Ghanima argues sharply that destroying the bait blind leaves Wensicia free to strike again unseen, whereas studying the scent-trap might let you turn Salusa Secundus's weapon back on its maker.",
                        "next": "b3_a02_e08",
                    },
                    {
                        "text": "As the fabric chars inside the chute, a hidden metallic thread melts with an unmistakable synthetic hum—confirming off-world trainers paired scent markers with remote transmitter filaments.",
                        "next": "b3_a02_e01",
                    },
                ],
            },
            {
                "text": "Seal the robes inside an airtight specimen tube so you can spring Wensicia's ambush on ground of your choosing.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima flashes a fierce, knowing smile as you lock the scent-laced cloth away; a hunter sent against children expecting easy prey will instead walk straight into Atreides desert craft.",
                        "next": "b3_a02_e08",
                    },
                    {
                        "text": "Irulan protests in genuine horror, insisting that nine-year-old wards have no business playing live bait with whatever lethal beasts her sister trained inside Salusa Secundus's kennels.",
                        "next": "b3_a02_e01",
                    },
                    {
                        "text": "Inspecting the palace customs stamp on the chest lid exposes an even darker betrayal: Alia's own inner aide signed the clearance without ever running a standard poison-snooper sweep.",
                        "next": "b3_a02_e07",
                    },
                ],
            },
            {
                "text": "Send the untouched chest straight back to Alia's Keep with a blunt note asking why her clerks cleared Corrino lures.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan seals your sharp diplomatic rebuke with grim satisfaction, forcing Alia's priests to answer publicly before Arrakeen's court why House Corrino's gifts pass uninspected into Tabr.",
                        "next": "b3_a02_e01",
                    },
                    {
                        "text": "Irulan warns quietly that tossing the snare back at Alia only confirms to the Baron inside her that you spotted the plot, prompting harsher assassins next time.",
                        "next": "b3_a02_e07",
                    },
                    {
                        "text": "Before the chest leaves Tabr's dock, a nervous Arrakeen courier whispers to Irulan that two massive armored cages were unloaded at a private desert estate last night.",
                        "next": "b3_a02_e08",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Inhale the faint organic musk beneath the gold dye and identify the exact predatory beast conditioned to hunt it.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Your desert-trained nose isolates the dry feline pheromone instantly—Salusan Laza tigers imprinted on this exact weave—handing you and Ghanima a decisive edge before the claws ever leap.",
                        "next": "b3_a02_e08",
                    },
                    {
                        "text": "The chemical scent-trigger stings your sinuses with unnatural acridity, making Irulan snatch the cloak away in terror that Wensicia laced the hem with a contact nerve toxin.",
                        "next": "b3_a02_e07",
                    },
                    {
                        "text": "Naming the Laza tigers aloud makes Irulan go pale as alabaster; she realizes Wensicia plans an apparent wilderness accident that neither Alia nor the Landsraad can prove as murder.",
                        "next": "b3_a02_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a01_e24",
        "title": "The Pact of the Two Children",
        "prose": (
            "\"We stood at the wet rim of Sietch Tabr while clouds strangled the last wild dunes, two nine-year-old minds carrying five thousand years of ghosts and one unbearable dawn.\" "
            "—from The Stolen Journals, Opening Canticle. "
            "High on Tabr's outer watch-ledge, wet northern mist collides with the final dry breath rising off the southern erg. "
            "Behind you wait Stilgar's anxious guards, Irulan's quiet faith, Alia's poisoned Regency, and Jessica's imminent storm. "
            "Ghanima clasps your hand in the dusk, her blue-within-blue eyes unwavering as you seal the twin covenant for everything to come."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Swear with Ghanima to walk straight into the coming fire, whatever part of your humanity the Golden Path demands.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima locks her fingers tightly around yours in fierce, tearless courage, sealing the twin pact that will carry one of you into the sandtrout abyss and the other through the throne room.",
                        "next": "b3_a02_e01",
                    },
                    {
                        "text": "A sharp desert gust whips rain across the watch-ledge as Ghanima murmurs that even a necessary monster still breaks the hearts of everyone who loved the boy he used to be.",
                        "next": "b3_a02_e02",
                    },
                    {
                        "text": "Turning back toward Tabr's moisture seal, you catch Stilgar standing sentinel in the shadowed cleft—already sensing that the quiet childhood of Muad'Dib's twins ended tonight forever.",
                        "next": "b3_a02_e08",
                    },
                ],
            },
            {
                "text": "Vow to save both the desert and your Aunt Alia if any spark of her true soul still fights the Baron.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima inclines her head in quiet mercy, agreeing that House Atreides owes its tragic Regent one final chance at redemption before judgment falls on Arrakeen's Temple steps.",
                        "next": "b3_a02_e02",
                    },
                    {
                        "text": "Ghanima's jaw tightens as she warns bluntly that sentimentality toward Abomination will get Stilgar, Irulan, and half the loyal sietches butchered before the storm clears.",
                        "next": "b3_a02_e08",
                    },
                    {
                        "text": "Beneath your merciful oath your inner ancestral choir stirs restlessly, reminding you that Baron Harkonnen treats Atreides compassion as his favorite opening for a poisoned blade.",
                        "next": "b3_a02_e01",
                    },
                ],
            },
            {
                "text": "Pledge first to preserve Tabr's old desert law and free the Fremen from Arrakeen's bloated religious empire.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Warm dry wind rises briefly from the southern erg as though Shai-Hulud heard your vow, steadying Ghanima's heart as you both descend toward Stilgar's waiting watch.",
                        "next": "b3_a02_e08",
                    },
                    {
                        "text": "Ghanima reminds you quietly that Tabr alone cannot save a galaxy bound to melange; freeing the Fremen means confronting both the blind Preacher and the looming Corrino alliance.",
                        "next": "b3_a02_e01",
                    },
                    {
                        "text": "Below the cliff the distant running lights of Arrakeen's patrol ornithopters sweep across the wet dune-line, proving Alia's Regency already tightens its net around the old sietches.",
                        "next": "b3_a02_e02",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Align both your twin minds on the narrow knife-edge ahead and step deliberately into the coming storm.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Twin prescient sight snaps into crystalline harmony above the rain-dark dunes—showing Jessica's test, Alia's cracked mirror, the Preacher's fire, and the lone desert trail that saves humankind.",
                        "next": "b3_a02_e01",
                    },
                    {
                        "text": "The dazzling convergence nearly tears your breathing apart as a thousand contested futures clamor at once, forcing you and Ghanima to steady each other against the wet rock parapet.",
                        "next": "b3_a02_e08",
                    },
                    {
                        "text": "As the golden shimmer fades, you realize with breathless awe that a single dark void lies beyond the next season—a blind spot where even the Golden Path requires blind courage.",
                        "next": "b3_a02_e02",
                    },
                ],
            },
        ],
    },
]
