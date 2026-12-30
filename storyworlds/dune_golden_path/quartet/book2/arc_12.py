"""Book II (Dune Messiah) · Arc 12: Hayt's Awakening, Sight Through Leto's Eyes, Scytale & Bijaz, Regency Transfer & The Blind Walk.

23 bespoke SweepWeave 0.1.9 encounters (b2_a12_e01 .. b2_a12_e23).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b2_a12_e01",
        "title": "The Whisper of the Trigger",
        "prose": (
            "\"To bind a dead man's hand against the friend he died to save is to split the soul down its grain.\" "
            "—from Commentaries on the Ghola Awakening by Princess Irulan. "
            "Inside Sietch Tabr's lamplit birth chamber, Chani's slender frame cools beneath raw desert linen while newborn twins breathe faintly in their woven crib. "
            "Across the stone slab, the Tleilaxu trigger words detonate inside Hayt's skull; his leather-gloved fingers jerk violently toward the black-hilted crysknife as your sightless face turns toward the sudden rasp of his breath."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Speak Duncan's true Caladan name softly across the cooling shroud without raising a defensive hand.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The old syllable strikes deeper than Tleilaxu hypnosis, freezing Hayt's wrist inches from the scabbard while Alia exhales softly beside the twin cradle at the trembling human warmth returning to his stance.",
                        "next": "b2_a12_e09",
                    },
                    {
                        "text": "Hayt's jaw clenches until his teeth grind like millstones, the implanted Mentat reflex snarling back that sentiment is merely another imperial snare woven to paralyze a servant's sworn blade.",
                        "next": "b2_a12_e10",
                    },
                    {
                        "text": "Though Hayt halts half a pace short of striking, Alia catches the bitter flicker across his silver eyes: he realizes you tested his love while gambling your helpless infants' safety on an old ghost.",
                        "next": "b2_a12_e11",
                    },
                ],
            },
            {
                "text": "Step directly between the trembling ghola and the woven crib, trusting blind stance to anchor the room.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your poised stillness echoes the swordmaster lessons he once drilled into your boyhood bones, shattering the smooth killer rhythm Bijaz wound into his spine and making his knife-hand falter violently.",
                        "next": "b2_a12_e10",
                    },
                    {
                        "text": "Your blind body blocks the lantern's arc, yet Hayt's Tleilaxu reflexes still coil lower like a desert viper, calculating angles around your sightless ribs while Alia snaps her own crysknife half clear.",
                        "next": "b2_a12_e11",
                    },
                    {
                        "text": "Moving blindly to shield the crib exposes the sudden hollow gap where your oracle once lived; from the shadowed alcove, a subtle shift of fabric proves someone else has noticed your sight is gone.",
                        "next": "b2_a12_e09",
                    },
                ],
            },
            {
                "text": "Order Alia to keep her blade sheathed and let Hayt confront the contradiction tearing his mind apart.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia obeys with fierce restraint, leaving Hayt stripped of any external foe so the engineered murder impulse must collide head-on against the unyielding bedrock of Duncan Idaho's devotion.",
                        "next": "b2_a12_e11",
                    },
                    {
                        "text": "Alia hisses between clenched teeth that mercy toward a poisoned weapon will orphan the twins before dawn, her hand hovering over her hilt as Hayt advances another stiff, shuddering stride.",
                        "next": "b2_a12_e09",
                    },
                    {
                        "text": "Watching Alia hold back reveals a darker hunger beneath her calm: the ancestral voices within her secretly relish witnessing whether Tleilaxu flesh can truly outgrow its maker's chain.",
                        "next": "b2_a12_e10",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch your cadence to the low stone resonance of Caladan's training hall and command his sword-arm to remember.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The harmonic strikes his nervous system like salt surf breaking on wet granite; Hayt gasps aloud as the Tleilaxu conditioning splinters along its seams and his drawn blade clatters onto stone.",
                        "next": "b2_a12_e10",
                    },
                    {
                        "text": "The Voice wrenches his shoulder back against his will, yet the artificial Mentat barriers surge upward in furious counter-pressure, leaving him bleeding from the nose while he fights your vocal grip.",
                        "next": "b2_a12_e09",
                    },
                    {
                        "text": "As the resonance recedes, Alia shudders at how cleanly your blind Voice bent a man's skull, recognizing with sudden dread that compulsion and salvation sound terribly alike in Atreides throats.",
                        "next": "b2_a12_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e02",
        "title": "Silver Eyes Against Steel",
        "prose": (
            "Glowglobe light pools across Hayt's metallic Tleilaxu eyes, turning his sockets into cold twin mirrors reflecting the shroud-draped bier behind you. "
            "Every muscle in his forearms trembles with the agony of opposing imperatives: Bijaz's hummed directive to butcher the blinded Messiah colliding against the deep-carved loyalties of a dead Atreides warrior. "
            "Beside the stone doorway, Alia shifts her weight onto the balls of her feet, measuring whether she must kill the man she loves to save her brother's throat."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Challenge Hayt to name the first sword-guard he taught a ten-year-old heir beside Caladan's sea cliffs.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "His left boot slides backward into the high Caladan parry before his mind can censor the reflex, tearing a jagged rent through the sterile Tleilaxu veil that caged his memories.",
                        "next": "b2_a12_e10",
                    },
                    {
                        "text": "Hayt snarls that dead boys and sea cliffs belong to another man's corpse, driving his metallic glare straight into your ruined sockets as his knuckles whiten around the crysknife handle.",
                        "next": "b2_a12_e11",
                    },
                    {
                        "text": "The old fencing question rattles Hayt, yet Alia notices his Mentat eye flickering toward the midwife's quiet corner—realizing even half-hypnotized, he already senses a second predator sharing this vault.",
                        "next": "b2_a12_e12",
                    },
                ],
            },
            {
                "text": "Signal Alia to guard the infants' cradle alone while you draw Hayt's advance across the open flagstones.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Separating the duel from the newborn cradle eases Alia's feral tension, letting your calm footwork steer the tormented ghola away from the woven basket where Leto and Ghanima sleep.",
                        "next": "b2_a12_e11",
                    },
                    {
                        "text": "Alia protests sharply that an eyeless man cannot parry a Ginaz swordmaster gone mad, stepping forward half a pace and forcing Hayt's lethal gaze to snap back toward her ribs.",
                        "next": "b2_a12_e12",
                    },
                    {
                        "text": "Drawing Hayt across the flagstones leaves the dark curtain beside the crib unguarded for three heartbeats, a thin gap that someone wearing a Tabr midwife's cloak silently measures.",
                        "next": "b2_a12_e10",
                    },
                ],
            },
            {
                "text": "Mock the Tleilaxu masters aloud for thinking dead flesh could ever be owned by a dwarf's nursery tune.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Contempt bites clean through Hayt's Zensunni pride, igniting a fierce personal rage against the axolotl masters that burns hotter than the hypnotic leash tugging at his spine.",
                        "next": "b2_a12_e12",
                    },
                    {
                        "text": "The taunt strikes too harshly at his fractured dignity; Hayt lunges forward in a blurred arc that forces Alia to fling a silver brass bowl ringing across the stone to break his stride.",
                        "next": "b2_a12_e10",
                    },
                    {
                        "text": "Your bitter mockery makes Alia flinch, because she hears beneath your scorn the haunted fear that every Atreides—ghola, pre-born, and blind oracle—remains someone else's engineered instrument.",
                        "next": "b2_a12_e11",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Slip inside his trembling knife-arc by ear alone and pin his wrist against your unarmored chest.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Prana-bindu precision carries you beneath his blade faster than thought; feeling your steady heartbeat press against his knuckles breaks the hypnotic glaze and wrings a hoarse sob from Duncan's chest.",
                        "next": "b2_a12_e11",
                    },
                    {
                        "text": "Your blind deflection catches his sleeve, but the ghola's razor-honed reflexes wrench free in a bruising twist that leaves crimson stinging across your forearm before he staggers back panting.",
                        "next": "b2_a12_e12",
                    },
                    {
                        "text": "Pinning his blade proves your body still remembers Weirding speed without eyes, yet Alia sees your sudden breathless sway and grasps that total blindness has finally claimed Muad'Dib.",
                        "next": "b2_a12_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e03",
        "title": "The Cracked Conditioning",
        "prose": (
            "Hayt crashes onto one knee beside the carved water-basin, his breath tearing raggedly through clenched teeth as sour spice-sweat beads along his collar. "
            "Two incompatible architectures claw for possession of his skull: the Zensunni Mentat crafted by Master Scytale to obey a triggered command, and the dead Ginaz swordmaster who held a dark desert cavern against nineteen Sardaukar so a boy could live. "
            "You hear the scrape of his boots on stone and smell iron rising off his overheated skin."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Force Hayt's Mentat logic to compute why Scytale chose this exact grief-stricken hour to trigger his blade.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Analytical clarity turns the Tleilaxu weapon back upon itself; Hayt's racing logic exposes the emotional leverage in his own skull, cracking the hypnotic wall from the inside out.",
                        "next": "b2_a12_e11",
                    },
                    {
                        "text": "Hayt clutches both temples with a choked groan, protesting that Mentat computation cannot weigh ghosts when every neural path still screams to complete the strike he was bred to deliver.",
                        "next": "b2_a12_e12",
                    },
                    {
                        "text": "As Hayt traces the conspiracy's timing aloud, a subtle stillness settles over the shadowy midwife behind the curtain—signaling Scytale has realized his grand psychological masterpiece is slipping its gears.",
                        "next": "b2_a12_e13",
                    },
                ],
            },
            {
                "text": "Tell him plainly that Chani is dead and ask whether killing her blind husband heals a single scar.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Raw mortal grief strips away imperial armor, cutting straight to the loyal friend buried beneath wax-flesh; Hayt's shoulders shudder as the knife tip droops toward the dusty flagstones.",
                        "next": "b2_a12_e12",
                    },
                    {
                        "text": "Speaking Chani's death aloud inadvertently echoes Bijaz's buried key phrase, sending another violent tremor through Hayt's ribs as his right hand twitches skyward against his own desperate groaning.",
                        "next": "b2_a12_e13",
                    },
                    {
                        "text": "From the shadowed archway, Scytale listens to the hollow fracture in your voice and privately revises his plan, seeing that grief may buy what murder conditioning failed to take.",
                        "next": "b2_a12_e11",
                    },
                ],
            },
            {
                "text": "Stand motionless and invite him to strike if he truly believes he is only Tleilaxu clay.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unblinking desert fatalism forces Hayt to choose his own identity in a single white-hot second; he slams his empty fist into the stone floor rather than become another master's butcher.",
                        "next": "b2_a12_e13",
                    },
                    {
                        "text": "Hayt curses your stubborn Atreides recklessness in a half-remembered Caladan baritone, rising unsteadily while the crysknife still quivers only a handspan from your undefended sternum.",
                        "next": "b2_a12_e11",
                    },
                    {
                        "text": "Offering your throat chills the room, because even the hidden Face Dancer wonders whether Muad'Dib secretly longs for Duncan's blade to spare him the terrible walk awaiting outside.",
                        "next": "b2_a12_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Dissect the exact Zensunni paradox separating an engineered reflex from a freely sworn oath.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You fold his own Zensunni discipline like a blade against its forge; Hayt's eyes widen as the false premise collapses cleanly, releasing a torrent of unbroken boyhood memories across his face.",
                        "next": "b2_a12_e12",
                    },
                    {
                        "text": "The philosophical knife cuts deep, yet Hayt resists with fierce Mentat stubbornness, spitting blood onto the tile as he demands how any oracle can lecture another prisoner about free will.",
                        "next": "b2_a12_e11",
                    },
                    {
                        "text": "The crystalline logic unravels Scytale's conditioning while silently exposing a disturbing truth to you both: the Tleilaxu built Hayt to awaken, wagering that resurrected memory would become its own leverage.",
                        "next": "b2_a12_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e04",
        "title": "Blood Memory of the Shield Wall",
        "prose": (
            "Memory bursts through Hayt's cells like flash-flood water cracking baked wadi clay. "
            "He mutters broken fragments aloud—the green glare of Sardaukar shields in a narrow testing-station tunnel, the iron taste of a head wound, Lady Jessica's cloak vanishing down a hidden shaft while he barred the stone mouth alone. "
            "Every syllable drags the old Duncan Idaho closer to the surface while the room holds its breath around your blind stance and the restless whimper of your newborn daughter."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_duncan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Anchor his flood of memory by describing the quiet cavern smell of spice and damp rock where he fell.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Grounding his fragmented visions in shared physical truth knits the severed years together; Hayt breathes deep, his metal eyes tracking the dark chamber with the unmistakable focus of Duncan Idaho.",
                        "next": "b2_a12_e12",
                    },
                    {
                        "text": "The vivid memory of dying blades overwhelms his battered nerves, sending him reeling backward against the rock wall with both palms pressed hard over his ringing ears.",
                        "next": "b2_a12_e13",
                    },
                    {
                        "text": "Recalling how Duncan died to save you stirs an ache beside Chani's cooling bier—reminding every witness that survival in House Atreides always demands someone else's blood on stone.",
                        "next": "b2_a12_e14",
                    },
                ],
            },
            {
                "text": "Tell him his watch at the testing station is finally finished and release him from every Atreides oath.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Absolving him of debt breaks the last chain binding his will; Duncan raises his head slowly, choosing freely to stay beside your children because no master—Atreides or Tleilaxu—commands him now.",
                        "next": "b2_a12_e13",
                    },
                    {
                        "text": "Duncan rejects absolution with fierce Caladan pride, barking through ragged breath that no Duke dismisses a swordmaster while enemies still breathe inside the same stone doorway.",
                        "next": "b2_a12_e14",
                    },
                    {
                        "text": "Even as you speak release, your blind face angles toward Chani's motionless shroud, revealing that freeing Duncan is also your quiet rehearsal for leaving every living bond behind.",
                        "next": "b2_a12_e12",
                    },
                ],
            },
            {
                "text": "Ask what the Tleilaxu promised him in the silent dark before his eyes opened inside Arrakeen's Keep.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan's Mentat training snaps cleanly into alliance with his restored self, spitting out the exact Tleilaxu bargain—how Scytale planned to trade a cloned Chani for the Empire's surrender.",
                        "next": "b2_a12_e14",
                    },
                    {
                        "text": "The question drags Bijaz's mocking cadence back across Duncan's tongue, making him gag in fury at how deeply the little master's voice still stains the edges of his thoughts.",
                        "next": "b2_a12_e12",
                    },
                    {
                        "text": "Naming the axolotl bargain sends a sudden icy hush across the chamber; Chani's quiet presence on the stone table seems to warn you that the dead must never become currency.",
                        "next": "b2_a12_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e05",
        "title": "Alia's Resonance in the Dark",
        "prose": (
            "Alia steps swiftly past the tall brass incense burner and presses two cool fingers against Hayt's sweat-drenched temple. "
            "Inside her adolescent mind, ten thousand ancestral Reverend Mothers stir like storm-petrels above black water, smelling the alien geometry of Tleilaxu conditioning coiled around Duncan's spine. "
            "Her breath catches sharply in the cramped air, half terror and half fierce tenderness, while your blind ears catch the rising tremor in her voice."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Guide Alia to hold her own singular voice steady rather than letting ancestral phantoms flood the ghola.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia shuts the ancestral chorus behind iron discipline and offers Duncan one warm, unborrowed heartbeat; he leans into her palm as the last foreign command dissolves like morning frost.",
                        "next": "b2_a12_e13",
                    },
                    {
                        "text": "Alia snaps back that you never lived with a screaming multitude inside your womb-memory, her fingers trembling on Duncan's brow as her own pulse races perilously close to trance.",
                        "next": "b2_a12_e14",
                    },
                    {
                        "text": "Though Alia steadies Duncan with tenderness, your sharpened hearing catches a faint wheezing chuckle buried deep beneath her sigh—a cruel old grandfather's cadence nobody else in the vault notices.",
                        "next": "b2_a12_e15",
                    },
                ],
            },
            {
                "text": "Warn Alia to pull back immediately before Tleilaxu mental traps turn her empathy into another leverage point.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia withdraws half a step with cool Sisterhood caution, maintaining watchful distance while Duncan fights his own battle through to clean human sovereignty without leaning on her fragile mind.",
                        "next": "b2_a12_e14",
                    },
                    {
                        "text": "Alia defies your caution outright, keeping her palm pressed over Duncan's cheek while insisting that cold imperial suspicion already cost House Atreides too many souls tonight.",
                        "next": "b2_a12_e15",
                    },
                    {
                        "text": "Pulling Alia back chills the narrow space between her and Duncan, planting a quiet seed of resentment that will later make her crave voices who never tell her to stand apart.",
                        "next": "b2_a12_e13",
                    },
                ],
            },
            {
                "text": "Ask Alia to listen beyond Duncan for the second heartbeat hiding quietly among the chamber's wet hangings.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's trained senses sweep the humid chamber in a heartbeat, catching the overly smooth respiration of a stranger draped in midwife linen near the newborns' basket and murmuring a quiet warning.",
                        "next": "b2_a12_e15",
                    },
                    {
                        "text": "Distracted by Duncan's shuddering grip on her wrist, Alia scans the curtains too hastily and insists only stunned Tabr attendants wait beyond the doorway while danger draws closer.",
                        "next": "b2_a12_e13",
                    },
                    {
                        "text": "Her outward sweep alerts the hidden Face Dancer a fraction too soon; a soft rustle shifts closer to the cribs as Duncan's eyes snap open to catch the intruder's silhouette.",
                        "next": "b2_a12_e14",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Reach across the shared Atreides bloodline to steady Alia's ancestral roar while Duncan wakes.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "For one luminous instant brother and sister stand shoulder to shoulder against the whispering abyss, lending Alia clean silence while Duncan breaks free of his Tleilaxu yoke beside her knees.",
                        "next": "b2_a12_e14",
                    },
                    {
                        "text": "Linking blood-memories pulls a scalding wave of ancestral grief through your blind skull, forcing both of you to gasp apart while Duncan catches Alia's swaying shoulders with steady arms.",
                        "next": "b2_a12_e13",
                    },
                    {
                        "text": "Inside that brief union you taste the vast loneliness haunting Alia's future—and recognize with cold heartbreak that leaving her as Regent means leaving an unguarded fortress beside a rising tide.",
                        "next": "b2_a12_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e06",
        "title": "The Swordmaster Reborn",
        "prose": (
            "\"No flesh can be raised from the dead without remembering what it loved enough to die for.\" "
            "—from the Zensunni Notebooks of Duncan Idaho. "
            "A raw, shuddering sob breaks from Hayt's chest, and real salt tears spill over the cold rims of his Tleilaxu metal eyes. "
            "The rigid Mentat mask fractures forever; Duncan Idaho climbs to his boots whole, staring in horror at the drawn crysknife still clenched in his hand while his gaze swings rapidly toward the darkened crib alcove."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Welcome Duncan Idaho home by name and ask him to lend his restored eyes to your blind defense.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan reverses the crysknife cleanly in his palm and takes station at your left shoulder, his restored warrior instincts immediately reading the subtle wrongness in the chamber's shadowed doorway.",
                        "next": "b2_a12_e14",
                    },
                    {
                        "text": "Duncan's throat tightens with fresh grief as he looks upon your burned sockets, cursing the years he missed in the dark and swearing fiercely that no Tleilaxu scheme survives this night.",
                        "next": "b2_a12_e15",
                    },
                    {
                        "text": "Welcoming Duncan home restores your oldest shield, yet Alia watches his weeping metal eyes lock onto yours and realizes he still sees the boy of Caladan rather than the broken god-emperor.",
                        "next": "b2_a12_e16",
                    },
                ],
            },
            {
                "text": "Keep your tone austere and direct Duncan straight toward the moisture-seal to cut off any escaping conspirator.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Discipline steadies Duncan faster than comfort; he lunges silently toward the heavy plastic door-seal, sealing the vault from outside interference so Scytale cannot vanish into Tabr's crowded warrens.",
                        "next": "b2_a12_e15",
                    },
                    {
                        "text": "Duncan obeys the tactical order, though a flash of wounded bewilderment crosses his newly awakened face at receiving brisk battle commands before a single word of grief passes between old friends.",
                        "next": "b2_a12_e16",
                    },
                    {
                        "text": "Moving Duncan to the outer seal bars escape, yet leaves a wider open span between your blind hands and the twin cradle just as a quiet figure steps from behind the curtain.",
                        "next": "b2_a12_e14",
                    },
                ],
            },
            {
                "text": "Tell Duncan to guard Alia and the newborn children above your own life if steel flashes in the dark.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan nods once with absolute Ginaz solemnity, planting himself in an angled guard that protects both Alia's flank and the woven crib without crowding your own listening space.",
                        "next": "b2_a12_e16",
                    },
                    {
                        "text": "Duncan snaps back that he did not claw his way out of an axolotl grave just to watch Duke Leto's son throw his own life away in a damp cave.",
                        "next": "b2_a12_e14",
                    },
                    {
                        "text": "Hearing you place the infants ahead of yourself tells Alia more than your blind face hides: you already know the next breath inside this chamber may be your last as Emperor.",
                        "next": "b2_a12_e15",
                    },
                ],
            },
            {
                "text": "[VOICE] Bind Duncan's awakened fury into crystalline calm so he neither strikes prematurely nor yields a fraction.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your measured cadence cools the roaring adrenalin in Duncan's veins, wedding his restored Ginaz swordcraft to cold Mentat clarity so he becomes the deadliest guardian in the Imperium.",
                        "next": "b2_a12_e15",
                    },
                    {
                        "text": "Duncan stiffens at the unmistakable hook of Bene Gesserit Voice, warning you hoarsely never again to lay a vocal leash over a man who just tore one from his own neck.",
                        "next": "b2_a12_e14",
                    },
                    {
                        "text": "Alia watches Duncan's jaw tighten under the calm resonance and notes privately how easily command becomes habit—a lesson she fears she has already inherited too well.",
                        "next": "b2_a12_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e07",
        "title": "Scytale's Shadow at the Crib",
        "prose": (
            "The woven hanging beside the nursery alcove parts without a whisper. "
            "Scytale steps into the dim amber glow wearing the familiar creased face of an aged Sietch Tabr midwife, except his eyes hold the flat, amused geometry of a Tleilaxu Face Dancer. "
            "Before anyone can close the gap, his pale hand settles over a needle-thin crysknife poised half a breath above newborn Leto and Ghanima, turning the entire chamber into a razor's edge."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Hold Duncan and Alia back with a raised palm so Scytale's blade stays still above the woven blankets.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your instant stillness keeps Scytale talking instead of slashing; Duncan freezes on the edge of a lethal leap while the Face Dancer savors the apparent collapse of Atreides invincibility.",
                        "next": "b2_a12_e15",
                    },
                    {
                        "text": "Duncan hisses low in his throat that hesitation hands a Tleilaxu killer the initiative, his fingers flexing around his hilt as Scytale's knife inches closer to infant Leto's brow.",
                        "next": "b2_a12_e16",
                    },
                    {
                        "text": "Listening closely as Scytale gloats, you detect a tiny bewildered hesitation in his stolen voice—the Face Dancer never anticipated finding two silent infants where your own oracle promised only one.",
                        "next": "b2_a12_e09",
                    },
                ],
            },
            {
                "text": "Speak calmly to Scytale's real identity, naming his Wallach IX conspiracy and Edric's hidden spice tank.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Exposing his secret council rattles the Face Dancer's composure by a vital fraction, pulling his focus off the crib and onto your scarred blind face as he wonders how much you still see.",
                        "next": "b2_a12_e16",
                    },
                    {
                        "text": "Scytale laughs softly through stolen midwife lips, retorting that clever post-mortems mean nothing when an eyeless emperor stands helpless three paces from his children's throats.",
                        "next": "b2_a12_e09",
                    },
                    {
                        "text": "Naming the conspiracy makes Scytale glance briefly toward Duncan's reborn eyes, betraying that the Tleilaxu masters care less about killing the twins than proving their ghola craft triumphed.",
                        "next": "b2_a12_e15",
                    },
                ],
            },
            {
                "text": "Turn your scarred face gently toward the crib, listening for every tiny rustle of the twins' breathing.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shutting out Scytale's taunts sharpens your inner ear until the silence around the crib hums with strange, lucid awareness—an infant mind watching the Face Dancer without a trace of fear.",
                        "next": "b2_a12_e09",
                    },
                    {
                        "text": "Scytale mistakes your quiet turn for helpless resignation, tapping the flat of his knife against the wicker rim while Duncan struggles to keep his fury leashed behind his teeth.",
                        "next": "b2_a12_e15",
                    },
                    {
                        "text": "In the stillness you sense something uncanny answering from beneath the wool blanket: not a helpless baby's panic, but a calm, ancient patience waiting to offer you a pair of eyes.",
                        "next": "b2_a12_e16",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Shift half a finger-width into balanced knife-throw alignment without telegraphing a single shoulder twitch.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Prana-bindu mastery masks every micro-tension in your wrists and calves; Scytale sees only a broken blind man while your fingers settle silently over the balance point of your hidden crysknife.",
                        "next": "b2_a12_e09",
                    },
                    {
                        "text": "Scytale's Face Dancer eyes catch the whisper of cloth along your hip and hiss a sharp warning, lifting his needle blade a hair higher above your daughter's tiny throat.",
                        "next": "b2_a12_e16",
                    },
                    {
                        "text": "Even from across the vault, Duncan recognizes the deadliest calm in the Imperium settling over your stance—and shifts his own weight by an inch to clear your blind throwing lane.",
                        "next": "b2_a12_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e08",
        "title": "The Ghola Bargain Offered",
        "prose": (
            "Scytale lowers his borrowed voice into a silky murmur that smells faintly of sweet spice-oil and axolotl preservatives. "
            "\"Look at Duncan Idaho, Sire,\" he purrs above the silent crib. \"Our tanks gave you back your swordmaster whole. Sign over your CHOAM holdings, step down to exile on Tupile, and our cells will return Chani warm and laughing to your arms—unaged, unbroken, and entirely yours.\" "
            "Across the stone vault, Chani's cooling shroud answers with absolute desert silence."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Feign wavering grief to keep Scytale talking while you measure his exact height and breathing cadence.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your bowed head feeds Scytale's vanity; he leans two inches closer to describe the Tupile sanctuary, placing his throat squarely along a line your ears and hidden senses map with chilling care.",
                        "next": "b2_a12_e16",
                    },
                    {
                        "text": "Scytale's Face Dancer instincts smell theatrical restraint beneath your tremor and he snaps back that a blind man's stall buys neither time nor mercy for two unguarded infants.",
                        "next": "b2_a12_e09",
                    },
                    {
                        "text": "Outside the heavy moisture-seal, Princess Irulan's quiet ears catch the monstrous offer through the vent, sharpening her revulsion against the conspirators she once aided on Wallach IX.",
                        "next": "b2_a12_e10",
                    },
                ],
            },
            {
                "text": "Reject the axolotl mockery outright and swear that Chani's water belongs to Arrakis, never to Tleilaxu vats.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fremen law rings through your answer like desert bronze, stripping Scytale of moral leverage and firing Duncan's face with quiet pride at seeing Muad'Dib refuse a living ghost.",
                        "next": "b2_a12_e09",
                    },
                    {
                        "text": "Your blunt refusal strips the smile from Scytale's stolen lips; his knuckles whiten over the crysknife as he hisses that fanatical purity will cost you both children before the next heartbeat.",
                        "next": "b2_a12_e10",
                    },
                    {
                        "text": "Even while your tongue scorns the vat-bred phantom, a sharp private tremor betrays how fiercely the mortal Usul still aches to hear Chani's laugh one more time in the dark.",
                        "next": "b2_a12_e16",
                    },
                ],
            },
            {
                "text": "Ask Scytale what hidden leash the Bene Tleilax would weave inside a resurrected Chani's heart.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your surgical question exposes the poison inside the gift; Scytale grins unashamedly, confirming every word that Duncan and Alia need to know about the bottomless cruelty of his masters.",
                        "next": "b2_a12_e10",
                    },
                    {
                        "text": "Scytale purrs that love itself is the sweetest leash ever invented, mocking your own imperial bloodline while nudging the wicker crib with his hip to force a hasty answer.",
                        "next": "b2_a12_e16",
                    },
                    {
                        "text": "Listening to Scytale boast about chaining hearts through memory chills Irulan behind the outer curtain, sealing her quiet decision to abandon Bene Gesserit orthodoxy forever.",
                        "next": "b2_a12_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e09",
        "title": "The Empty Sockets' Silence",
        "prose": (
            "\"When the vision falls away, a man discovers whether he walked the dunes or was merely dragged along a wire.\" "
            "—from The Stolen Sayings of Muad'Dib. "
            "With Chani's death, the iron track of your prescient sight has vanished completely, leaving only hot, velvety darkness behind your burned sockets. "
            "Scytale stands silent beside your newborn twins; the slightest miscalculation by ear will kill the wrong heartbeat in this cramped Tabr vault."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Surrender the panic of blindness and open your awareness blindly toward the quiet pulse of your newborn son.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Letting go of the shattered oracle clears the static from your mind; a bright, startling window flickers open inside infant Leto's consciousness, sketching Scytale's silhouette in sharp silver light.",
                        "next": "b2_a12_e17",
                    },
                    {
                        "text": "Your blind mind gropes through suffocating ink while Scytale shifts silently on soft leather soles, his amused breath warning that no dead prophet's prayer can guide a sightless blade.",
                        "next": "b2_a12_e18",
                    },
                    {
                        "text": "Reaching toward your son's infant mind unveils a chilling wonder: behind those fresh blue eyes waits a presence older and far sterner than any oracle you ever dared become.",
                        "next": "b2_a12_e19",
                    },
                ],
            },
            {
                "text": "Map the chamber purely by Fremen desert hearing—tracking rock echo, lamp heat, and Scytale's damp cloak.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Years of listening for sand-shift in dark ergs sharpen your hearing to razor focus, fixing Scytale's boots within a handspan while Stilgar's muffled footsteps approach the outer passage.",
                        "next": "b2_a12_e18",
                    },
                    {
                        "text": "The stone vault bounces damp echoes off the cistern wall, distorting Scytale's stance by three fatal inches as the Face Dancer deliberately slides one foot without lifting his heel.",
                        "next": "b2_a12_e19",
                    },
                    {
                        "text": "Relying purely on desert senses restores your dignity as Usul, yet leaves you acutely aware that Stilgar and the old sietch will still demand the blind walk once blood dries.",
                        "next": "b2_a12_e17",
                    },
                ],
            },
            {
                "text": "Force Scytale to answer a sharp legal demand about CHOAM shares so his speaking voice betrays his exact stance.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Scytale takes the bait with merchant arrogance, tilting his chin as he recites the Guild transfer clauses and unknowingly giving away both his stance and the height of his face.",
                        "next": "b2_a12_e19",
                    },
                    {
                        "text": "The Face Dancer throws his voice subtly off the curved stone archway using Tleilaxu throat craft, mocking your transparent trick while edging his knife lower above the twins.",
                        "next": "b2_a12_e17",
                    },
                    {
                        "text": "Bargaining aloud over CHOAM shares buys precious breaths, yet the cool calculation in your tone briefly alarms the listening guards outside who fear their Mahdi might actually yield.",
                        "next": "b2_a12_e18",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Abandon the dead timeline and bridge your mind directly into the unclouded eye of your own blood.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Spice-fire leaps across the shared Atreides synapse; suddenly you see the vault from pillow-height through Leto's eyes—every bead of sweat on Scytale's brow exposed in merciless clarity.",
                        "next": "b2_a12_e18",
                    },
                    {
                        "text": "The psychic bridge jolts your exhausted nerves like lightning through dry salt, making your blind knees buckle for half a beat before you steady your palm against the stone table.",
                        "next": "b2_a12_e17",
                    },
                    {
                        "text": "Looking back at your own blind, grieving face through infant Leto's eyes reveals a terrifying mirror: your son already perceives the Golden Path you refused, and he does not flinch.",
                        "next": "b2_a12_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e10",
        "title": "Through Infant Leto's Eyes",
        "prose": (
            "\"Ask not whether the son borrows the father's throne; ask whose eyes watched the knife fly in Sietch Tabr.\" "
            "—from The Stilgar Chronicle. "
            "Without warning, blackness splits into crystalline double vision. "
            "From the warm linen nest of the crib, you look upward through infant Leto's astonishing blue eyes—seeing your own scarred, weeping face towering across the lamplight, Duncan's braced shoulders behind you, and Scytale's pale throat leaning directly over your son's small chest."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_alia",
        "options": [
            {
                "text": "Accept your son's borrowed gaze silently and align your right hand to the geometry he reveals.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Father and newborn breathe as one uncanny instrument; Scytale's smug smile turns to sudden bewilderment as your blind face snaps directly onto his shifting eyes with impossible precision.",
                        "next": "b2_a12_e18",
                    },
                    {
                        "text": "The dizzying parallax of watching yourself move from a crib below wrenches your balance for one breathless second, making your drawn crysknife tremble while Scytale tenses to strike.",
                        "next": "b2_a12_e19",
                    },
                    {
                        "text": "Alia gasps softly as she catches the silent psychic spark jumping between father and infant, realizing with cold vertigo that the twins were born awake inside the same ancestral sea she dreads.",
                        "next": "b2_a12_e20",
                    },
                ],
            },
            {
                "text": "Speak softly to Scytale from two perspectives at once, unnerving him with details no blind man could know.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Describing the exact tremor in his borrowed midwife fingers freezes Scytale's blood; superstitious dread cracks his Tleilaxu polish wide open a heartbeat before your arm moves.",
                        "next": "b2_a12_e19",
                    },
                    {
                        "text": "Taunting the Face Dancer alerts him that your sight has returned through some unnatural conduit; his gaze darts wildly toward Alia and the crib as his knife drops a fraction closer.",
                        "next": "b2_a12_e20",
                    },
                    {
                        "text": "Speaking with borrowed sight chills even your own sister, who sees in that eerie miracle how swiftly a house of prophets turns its own children into weapons of survival.",
                        "next": "b2_a12_e18",
                    },
                ],
            },
            {
                "text": "Shield Ghanima's tiny flank in your shared gaze and wait for Scytale's breath to crest before acting.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Patience rewards discipline: Scytale shifts his weight onto his forward heel to threaten you with the knife, lifting the blade cleanly clear of both infants for one fatal half-second.",
                        "next": "b2_a12_e20",
                    },
                    {
                        "text": "Waiting for the crest of his breath stretches the room's tension nearly to snapping; Alia's fingers whiten on her dagger as she fears your blind trance has finally locked solid.",
                        "next": "b2_a12_e18",
                    },
                    {
                        "text": "Even through Leto's infant gaze, you notice tiny Ghanima watching her brother in quiet solidarity—two halves of a single mind already dividing the burden of the century ahead.",
                        "next": "b2_a12_e19",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Synchronize father and son across the dual viewpoint until distance, angle, and heartbeat lock into certainty.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Time slows into liquid amber across two linked minds; you behold every tendon in Scytale's neck and every dust mote hanging between your fingers and his right eye.",
                        "next": "b2_a12_e19",
                    },
                    {
                        "text": "The overwhelming rush of a pre-born child's raw unshielded awareness nearly drowns your own ego, forcing you to clamp your jaw tight so the throw stays cleanly under your hand.",
                        "next": "b2_a12_e18",
                    },
                    {
                        "text": "At the crest of synchronization, Leto's infant mind quietly brushes against your deepest terror—letting you know without words that he has seen the sandtrout path you cannot bear to walk.",
                        "next": "b2_a12_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e11",
        "title": "The Blind Crysknife Throw",
        "prose": (
            "Milky sandworm tooth balances cool and weightless across your right palm. "
            "Your own eyes are charred ash, yet through infant Leto's unbroken upward gaze you see your own forearm draw back like a desert hawk folding its wings. "
            "Scytale senses the sudden lethal stillness an instant too late; his stolen midwife face contorts, his knife twitches toward the blankets, and the entire survival of House Atreides hangs on a single blind cast."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Weirding",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Release the crysknife straight for Scytale's right eye on the exact line Leto's gaze holds steady.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The ivory blade streaks true across the dim vault and drives home cleanly to the hilt, dropping Scytale instantly away from the cradle before his twitching fingers can bruise a single blanket.",
                        "next": "b2_a12_e19",
                    },
                    {
                        "text": "The cast clips the edge of Scytale's temple as he jerks aside, staggering him backward in a spray of crimson until Duncan leaps past the crib to finish the stunned Face Dancer.",
                        "next": "b2_a12_e20",
                    },
                    {
                        "text": "As the knife buries itself cleanly, Duncan freezes in stunned awe—realizing a sightless man just executed a master-level throw by a miracle no Mentat equation will ever comfortably explain.",
                        "next": "b2_a12_e21",
                    },
                ],
            },
            {
                "text": "Throw low to pin Scytale's knife-wrist and hurl him clear of the crib for Duncan to take alive.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your milky blade shears straight through Scytale's tendons, sending his needle knife clattering across the stone while Duncan tackles the shrieking Face Dancer clear of the newborn basket.",
                        "next": "b2_a12_e20",
                    },
                    {
                        "text": "Aiming to wound narrows the margin perilously; Scytale twists his sleeve free with a wet hiss and kicks the wicker cradle sideways before Duncan's steel slams him down onto basalt.",
                        "next": "b2_a12_e21",
                    },
                    {
                        "text": "Sparing Scytale's throat for interrogation horrifies Duncan, who sees the dying Face Dancer still grinning through blood because a live prisoner keeps the Tleilaxu bargain whispering inside Tabr.",
                        "next": "b2_a12_e19",
                    },
                ],
            },
            {
                "text": "Snap a short distraction command at Duncan so the Face Dancer flinches half an inch into your throw.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan's feint draws Scytale's startled blink at the exact split-second your wrist uncoils; teacher and pupil move like one old Caladan blade, ending the threat cleanly in mid-breath.",
                        "next": "b2_a12_e21",
                    },
                    {
                        "text": "The shouted cue makes Scytale duck half a handspan lower, forcing your whistling crysknife to graze his collarbone before Duncan closes the distance in a furious flurry of steel.",
                        "next": "b2_a12_e19",
                    },
                    {
                        "text": "Working seamlessly with Duncan heals the fresh scar of his conditioning, though both men know the instant quiet settles that this shared strike is likely the last battle they will ever fight together.",
                        "next": "b2_a12_e20",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Uncoil prana-bindu velocity from heel to fingertip, striking faster than a Face Dancer's nerve reflex.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "No eye in the chamber tracks the white blur leaving your fingers; Scytale's borrowed smile freezes untouched as the crysknife finds his eye socket with terrifying mathematical finality.",
                        "next": "b2_a12_e20",
                    },
                    {
                        "text": "The blinding whip of Weirding force tears an old wound along your ribs as the knife strikes home, leaving you leaning hard against the stone pillar while silence rushes back into the room.",
                        "next": "b2_a12_e19",
                    },
                    {
                        "text": "Watching a blind man execute the deadliest strike in Tabr's history leaves Duncan murmuring an old Caladan prayer—terrified less by the corpse than by the silent infant who guided the throw.",
                        "next": "b2_a12_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e12",
        "title": "Death of the Face Dancer",
        "prose": (
            "Scytale collapses backward without a sound, the crysknife buried clean in his right eye. "
            "Even as his breath leaves his lungs, his stolen Tabr midwife mask slackens and runs like tallow in a hot kiln, smoothing back into the featureless, gray-eyed anonymity of a dead Tleilaxu Face Dancer. "
            "The link to infant Leto's eyes snaps shut like an iron shutter, plunging you once more into total darkness while the ozone tang of spilled blood fills the stone chamber."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Step blindly to the crib first and lift each newborn briefly against your shoulder to confirm they are unharmed.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Two warm, spice-scented hearts beat steadily beneath your scarred cheeks, grounding you in mortal fatherhood before imperial duty or Fremen custom can claim the remainder of this night.",
                        "next": "b2_a12_e20",
                    },
                    {
                        "text": "As your blind palms brush the woven blanket, Alia murmurs nervously that blood still drips near the stone sill and Stilgar's guards will burst through the moisture-seal within moments.",
                        "next": "b2_a12_e21",
                    },
                    {
                        "text": "Holding infant Leto against your collarbone reveals an eerie stillness—no newborn wail at all, only a calm, heavy attentiveness that feels startlingly like being weighed by a future judge.",
                        "next": "b2_a12_e22",
                    },
                ],
            },
            {
                "text": "Command Duncan to recover your crysknife from the corpse and wipe it clean in Fremen silence.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan kneels beside the melting Tleilaxu features, draws the milky tooth cleanly from bone, and returns the scabbarded blade to your palm with the solemn grace of an ancient honor guard.",
                        "next": "b2_a12_e21",
                    },
                    {
                        "text": "Duncan recoils slightly from the rubbery slackening face before pulling the blade free, muttering grimly that the Bene Tleilax never send a single dancer without leaving a deeper snare behind.",
                        "next": "b2_a12_e22",
                    },
                    {
                        "text": "Cleaning the blooded blade while Chani lies shrouded behind you strikes a bitter chord; Stilgar will hear of this miracle throw and weave another mythic legend around a man who only wants to end legends.",
                        "next": "b2_a12_e20",
                    },
                ],
            },
            {
                "text": "Order the chamber searched immediately for Bijaz, knowing Scytale would never leave his trigger-dwarf far behind.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your swift Mentat deduction strips the shadows of cover; from behind the copper water-pipes rises a soft, mocking hum announcing that Bijaz has been listening to every word.",
                        "next": "b2_a12_e22",
                    },
                    {
                        "text": "Alia sweeps the curtains aside with fierce impatience, insisting no dwarf could have slipped past Tabr's Fedaykin sentries—until a high, melodic chuckle echoes directly behind the cistern.",
                        "next": "b2_a12_e20",
                    },
                    {
                        "text": "Calling out Bijaz reveals your fear of the last card Scytale prepared: not another assassin's blade, but a living tongue still holding the formula to resurrect Chani.",
                        "next": "b2_a12_e21",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Read the sudden silence after Scytale's fall to measure which hidden threat still breathes in the vault.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Even stripped of active vision, the trained contour of your awareness catches the faint ripple of a second Tleilaxu mind—small, singing, and waiting patiently in the alcove with one final bargain.",
                        "next": "b2_a12_e21",
                    },
                    {
                        "text": "Straining for one last shimmer of oracle light brings only blinding salt pain behind your sockets, forcing you to steady your elbow against the carved water-stone while darkness closes tight.",
                        "next": "b2_a12_e20",
                    },
                    {
                        "text": "The vanished horizon confirms a liberating truth: for the first time in twelve years, the next minute belongs to unscripted human choice rather than an iron oracle's prison.",
                        "next": "b2_a12_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e13",
        "title": "The Dwarf's Song of Chani",
        "prose": (
            "From the shadowed water-alcove steps Bijaz, his oversized eyes gleaming wetly in the amber glow as he hums a bright, venomous nursery cadence over Scytale's cooling body. "
            "\"One master falls, another still holds the key,\" the dwarf chirps, spreading tiny ink-stained palms toward your blind sockets. "
            "\"Spare the Bene Tleilax, yield your CHOAM throne, and I will wake your Sihaya fresh from the flesh-tanks before her shroud even stiffens with desert salt.\""
        ),
        "axis": "Golden_Path",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Demand that Bijaz speak plainly about how much of Chani's memory an axolotl tank can actually restore.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cold interrogation strips away Bijaz's fairy-tale sheen, forcing him to admit that a ghola wife must be broken by trauma before her old love can even flicker awake.",
                        "next": "b2_a12_e21",
                    },
                    {
                        "text": "Bijaz claps his small hands in sly delight, mistaking clinical questioning for desperate longing while Duncan's jaw tightens in sick alarm beside your blind shoulder.",
                        "next": "b2_a12_e22",
                    },
                    {
                        "text": "Even asking how the tanks work chills the quiet chamber; Duncan realizes the terrible price of love is that even Muad'Dib briefly measures the weight of a Tleilaxu counterfeit.",
                        "next": "b2_a12_e17",
                    },
                ],
            },
            {
                "text": "Turn your scarred face away from Bijaz and tell Duncan to end this mockery before its poison spreads.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your stark refusal restores iron clarity to the room; Duncan draws a slow, grateful breath and steps cleanly between your grief and the singing dwarf's venomous offer.",
                        "next": "b2_a12_e22",
                    },
                    {
                        "text": "Bijaz shrieks a sharp warning that killing him destroys the sole living mnemonic key to Chani's cellular pattern, trying desperately to snag your mercy before Duncan's shadow closes over him.",
                        "next": "b2_a12_e17",
                    },
                    {
                        "text": "Handing the execution to Duncan protects your own bloodied palms, yet both men know you asked your reborn swordmaster to bury your last mortal temptation so you would not weaken.",
                        "next": "b2_a12_e21",
                    },
                ],
            },
            {
                "text": "Expose Bijaz's dual role as a living recording device built to trap both Atreides and Tleilaxu alike.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Naming the dwarf's true nature drains the playful arrogance from his tiny face; Bijaz falters mid-rhyme as Duncan nods grimly, confirming every trigger phrase etched inside the creature's skull.",
                        "next": "b2_a12_e17",
                    },
                    {
                        "text": "Bijaz twists your deduction into a sharp riddle, piping that an emperor trapped inside his own dead visions is no freer than a dwarf built inside a tank.",
                        "next": "b2_a12_e21",
                    },
                    {
                        "text": "Unmasking Bijaz's layered conditioning makes Duncan stare down at his own silver-ringed hands, quietly terrified by how many unactivated phrases might still sleep inside resurrected human flesh.",
                        "next": "b2_a12_e22",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop your timbre into desert granite and silence Bijaz's hypnotic humming before a single trigger note lands.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The seismic bass of the Voice clamps shut Bijaz's throat mid-syllable, leaving the tiny manipulator gasping on his knees while Duncan steps forward untouched by a single residual compulsion.",
                        "next": "b2_a12_e22",
                    },
                    {
                        "text": "Bijaz resists through raw Tleilaxu counter-conditioning, spitting a jagged rhyme through bleeding lips that rattles Alia's nerves even as the dwarf collapses backward against the cistern stones.",
                        "next": "b2_a12_e21",
                    },
                    {
                        "text": "Silencing the dwarf effortlessly reminds Duncan how vast the gap remains between human will and Bene Gesserit mastery—and why your blind withdrawal from the throne may be the only mercy left.",
                        "next": "b2_a12_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e14",
        "title": "Temptation of the Axolotl Tank",
        "prose": (
            "Bijaz inches closer across the blood-spattered stone, dropping his jester's mask to whisper straight into your blind grief. "
            "He conjures Chani in cruel sensory miniature—the cinnamon warmth of her stillsuit collar, the quick desert laugh beside Tabr's night wind, the fierce blue glare that kept Muad'Dib human across twelve years of slaughter. "
            "Across the room, Duncan watches your scarred fingers hover trembling above the cold linen edge of your dead wife's shroud."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_alia",
        "options": [
            {
                "text": "Admit aloud how desperately you ache for Chani, then refuse to let her soul be chained by Tleilaxu masters.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Honest grief breaks the spell faster than false stoicism; by naming the longing without bowing to it, you strip Bijaz of his final hook and steady Alia's horrified breathing.",
                        "next": "b2_a12_e22",
                    },
                    {
                        "text": "Bijaz leaps upon your confession like a dune jackal, crooning that noble refusals grow cold in lonely decades while a warm ghola bride awaits only one sealed imperial writ.",
                        "next": "b2_a12_e17",
                    },
                    {
                        "text": "Hearing the quiet crack in your voice terrifies Alia far more than Scytale's blade did, revealing how thin the wall stands between the Mahdi's legend and a grieving husband's ruin.",
                        "next": "b2_a12_e18",
                    },
                ],
            },
            {
                "text": "Remind Bijaz that any ghola Chani would wake hating the broken coward who sold her children's birthright.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Desert truth cuts clean through Tleilaxu sophistry; Chani of Sietch Tabr would sooner draw her own crysknife than live as a hostage leash, leaving Bijaz blinking in sullen defeat.",
                        "next": "b2_a12_e17",
                    },
                    {
                        "text": "Bijaz giggles bitterly and answers that Tleilaxu surgeons can trim away inconvenient pride before waking, a casual obscenity that turns Alia's knuckles white around her bronze hilt.",
                        "next": "b2_a12_e18",
                    },
                    {
                        "text": "Defending Chani's fierce desert pride confirms to Alia that your heart already walks back toward the dunes—leaving her to inherit an imperial capital she secretly fears.",
                        "next": "b2_a12_e22",
                    },
                ],
            },
            {
                "text": "Stand silent beside the shroud and let your refusal speak through the dry quiet of the rock chamber.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Unbroken silence unnerves the dwarf far worse than curses; his smooth pitch falters into ragged repetition as he realizes no syllable left in his repertoire can move you.",
                        "next": "b2_a12_e18",
                    },
                    {
                        "text": "Alia mistakes your frozen stillness for wavering temptation and lunges half a pace forward, snapping at Bijaz that she will cut out his tongue herself before her brother signs a line.",
                        "next": "b2_a12_e22",
                    },
                    {
                        "text": "Inside that heavy silence you taste the last secret poison of the conspiracy: even without signing, knowing a Chani ghola could exist will haunt your blind dreams forever.",
                        "next": "b2_a12_e17",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Recall every dark timeline where an axolotl Chani lived—and lay bare the horror waiting at its end.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Remembered visions burn away every false comfort: you describe the gilded cage on Tupile and the dead hollowness behind cloned blue eyes until even Bijaz shrinks backward from your sightless glare.",
                        "next": "b2_a12_e17",
                    },
                    {
                        "text": "Reliving those abandoned futures tears fresh anguish through your temples, leaving your voice ragged as you banish the phantom while Alia grips your sleeve against the tremor.",
                        "next": "b2_a12_e22",
                    },
                    {
                        "text": "Recounting the ruined Tupile futures convinces Alia that your oracle has not wholly died—deepening her lonely conviction that she too must master spice visions to survive the Regency.",
                        "next": "b2_a12_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e15",
        "title": "Duncan's Mercy Upon Bijaz",
        "prose": (
            "Duncan Idaho crosses the blood-streaked floor with the terrible, unhurried grace of a man who understands exactly how a friend's soul is destroyed. "
            "\"He will never stop singing Chani's name, Paul,\" Duncan murmurs, silver Tleilaxu eyes gleaming softly beneath dark brows as Bijaz scrambles backward against the carved cistern wall. "
            "The swordmaster raises his borrowed crysknife, pausing a single fraction of a breath for your blind nod before ending the dwarf's poison forever."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Grant Duncan quiet permission to silence Bijaz cleanly so the ghola bargain dies inside this stone room.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan strikes once with merciful Ginaz precision; Bijaz falls without a final rhyme, and the oppressive weight of Tleilaxu temptation lifts from the air like burnt smoke clearing after storm.",
                        "next": "b2_a12_e17",
                    },
                    {
                        "text": "As Bijaz drops silently to stone, Duncan wipes his blade with a grimace of self-disgust, hating how swiftly reborn loyalty turns back into quiet bloodshed for House Atreides.",
                        "next": "b2_a12_e18",
                    },
                    {
                        "text": "Just as Duncan lowers his steel, the moisture-seal groans open to reveal Stilgar's stunned silhouette—leaving the Naib wondering whether Duncan executed a conspirator or silenced a secret witness.",
                        "next": "b2_a12_e19",
                    },
                ],
            },
            {
                "text": "Order Duncan to spare Bijaz as a chained witness for Stilgar's tribunal so no secret remains buried.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan binds and gags the squirming dwarf with curt Fremen knots, preserving living proof of the Wallach IX conspiracy for Stilgar's council while keeping Bijaz's voice tightly muffled.",
                        "next": "b2_a12_e18",
                    },
                    {
                        "text": "Duncan objects fiercely that a living Tleilaxu recording will poison every guard in Sietch Tabr before sunrise, sheathing his knife only under visible strain against your stubborn restraint.",
                        "next": "b2_a12_e19",
                    },
                    {
                        "text": "Sparing Bijaz keeps a thin, glittering sliver of the ghola promise alive behind the gag—and Duncan catches the sudden bitter awareness in your blind face that you know it too.",
                        "next": "b2_a12_e17",
                    },
                ],
            },
            {
                "text": "Tell Duncan the judgment is his alone—not as a servant of the throne, but as a free man wronged by Tleilax.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan accepts the sovereign weight with grave calm and ends Bijaz swiftly, sealing both his personal reckoning with the axolotl masters and his freely chosen guardianship of your children.",
                        "next": "b2_a12_e19",
                    },
                    {
                        "text": "Duncan snaps back that he will not be tricked into carrying an Emperor's conscience, yet still strikes Bijaz down to keep the dwarf's corrosive promises from breaking you further.",
                        "next": "b2_a12_e17",
                    },
                    {
                        "text": "Refusing to give the order marks the exact breath your imperial command slips away—leaving Stilgar's approaching guards to witness a swordmaster acting by his own code inside Tabr.",
                        "next": "b2_a12_e18",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Catch Duncan's elbow for a heartbeat to steady his breath before guiding his decisive stroke home.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Shared prana-bindu calm passes silently from your palm into his wrist; Duncan strikes cleanly without anger or hatred, closing the Tleilaxu chapter in austere desert solemnity.",
                        "next": "b2_a12_e18",
                    },
                    {
                        "text": "Your blind grip brushes an old bruised tendon from his conditioning struggle, making Duncan hiss briefly before driving the knife downward with grim, uneven haste.",
                        "next": "b2_a12_e17",
                    },
                    {
                        "text": "Sharing the weight of that fatal stroke binds Duncan's conscience to yours forever—teaching Stilgar, arriving at the sill, that reborn Duncan Idaho answers to deeper ghosts than imperial law.",
                        "next": "b2_a12_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e16",
        "title": "Stilgar at the Bloodied Threshold",
        "prose": (
            "The heavy moisture-seal hisses aside and Naib Stilgar surges into the vault with six Fedaykin blades shining white in the lantern haze. "
            "He halts dead on the stone sill, his grizzled face turning gray beneath his catchpocket scars as his eyes take in the impossible tableau: two dead Tleilaxu sprawled beside the cradle, Chani motionless under desert linen, Duncan's metallic eyes wet with salt tears, and his blind Emperor standing untouched amid slaughter."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Speak first in flat Tabr water-cant, informing Stilgar that the twins live and Chani's water has returned to the tribe.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The ancient desert cadence anchors Stilgar instantly; he sheathes his crysknife with trembling reverence and motions his Fedaykin to seal the passage against Qizarate gossips and priests.",
                        "next": "b2_a12_e18",
                    },
                    {
                        "text": "Stilgar's weathered chest heaves as he mutters that the old ways cannot explain a blind man slaying a Face Dancer across a crowded room, his loyalty warring with superstitious awe.",
                        "next": "b2_a12_e19",
                    },
                    {
                        "text": "Behind Stilgar's broad shoulder, Princess Irulan slips quietly across the sill, eyes locking immediately onto the uncovered twins with a grief-stricken tenderness that surprises every Fremen guard.",
                        "next": "b2_a12_e20",
                    },
                ],
            },
            {
                "text": "Order Stilgar to clear all guards from the chamber except himself, Alia, Duncan, and Princess Irulan.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar barks crisp orders that send his Fedaykin back beyond the outer curtains, securing a tight inner ring where the fate of the Imperium can be settled without priestly ears.",
                        "next": "b2_a12_e19",
                    },
                    {
                        "text": "Stilgar bristles sharply at including Princess Irulan inside Chani's birth-vault, demanding why the Bene Gesserit wife who conspired on Wallach IX should stand near Atreides newborns.",
                        "next": "b2_a12_e20",
                    },
                    {
                        "text": "Summoning Irulan into the inner circle sends an unmistakable tremor through Stilgar: he realizes you are already assembling a fractured council to govern Arrakis without Muad'Dib.",
                        "next": "b2_a12_e18",
                    },
                ],
            },
            {
                "text": "Ask Stilgar plainly what the ancient law of the sietch commands for a leader whose sight has truly died.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar lowers his gray head in bitter honor, admitting softly that the blind belong to Shai-Hulud while silently swearing he will guard your children until his own water runs dry.",
                        "next": "b2_a12_e20",
                    },
                    {
                        "text": "Stilgar flares in fierce refusal, swearing you just proved your sight lives by putting steel through Scytale's eye and insisting no Naib on Arrakis will drive Muad'Dib into the bled.",
                        "next": "b2_a12_e18",
                    },
                    {
                        "text": "Invoking desert law exposes the quiet divide widening between old Tabr and the new Empire: Irulan watches Stilgar weep and understands the Emperor has already chosen his own departure.",
                        "next": "b2_a12_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e17",
        "title": "Water for the Dead Wife",
        "prose": (
            "\"She gave moisture to the sand and two fierce stars to the dark; no temple bell can weigh what Sietch Tabr lost that night.\" "
            "—from the Oral History of Sietch Tabr. "
            "In the sudden quiet beside the death-stills' bronze door, you lay scarred palms over Chani's cooling linen shroud. "
            "Stilgar waits with a sealed brass death-ring while Alia weeps silently near the archway, waiting to learn whether Chani's body joins Tabr's ancient cisterns or becomes a golden Qizarate relic."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Surrender Chani's water strictly to Sietch Tabr's communal cisterns with no Qizarate marble tomb or shrine.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar bows until his brow nearly touches stone, whispering the ancient water-blessing in ragged gratitude that Usul refused to let Arrakeen's priests gild a true daughter of the erg.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Alia protests softly that denying pilgrims a memorial will inflame the Qizarate mobs across Arrakeen, warning that pure desert austerity makes her coming Regency twice as fragile.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Returning Chani to Tabr's hidden stills honors her mortal truth, yet you sense Stilgar already framing the humility of your gift into a sharper legend that will outlive the water itself.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
            {
                "text": "Weep open salt tears beside her shroud and let every witness see Muad'Dib break as an ordinary husband.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unashamed tears shatter the stone idol built by twelve years of Jihad; Stilgar and Alia kneel beside you, reminded that blood and sorrow still outlast every imperial title.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Old desert conditioning makes Stilgar shift uneasily at moisture spilled freely onto dry stone, murmuring that grief must temper steel before the Landsraad sharks smell weakness on Arrakis.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Giving moisture openly to the dead satisfies the deepest Fremen tribute—yet Alia hears the faint hum of priests outside already turning your private tears into a sacred liturgy.",
                        "next": "b2_a12_e24",
                    },
                ],
            },
            {
                "text": "Place Chani's carved crysknife inside the twins' blanket so her desert craft guards them after you leave.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar approves with solemn Fremen pride as the milky blade settles beside the sleeping infants, sealing their birthright to the old sietch rather than the basalt palaces of Arrakeen.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Alia flinches at seeing cold desert steel tucked beside newborns, insisting that arming babies with relics only teaches them to expect betrayal from every corridor of the Keep.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "As the ivory hilt touches the wool beside infant Leto's tiny fist, his small fingers curl around it with startling deliberate strength—as if accepting both weapon and burden without hesitation.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Speak the forbidden deep-erg farewell known only to Shai-Hulud riders, binding Chani's name to living sand.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The ancient sandrider litany resonates through Tabr's rock ribs; Stilgar closes his eyes in hushed awe, knowing the old desert has reclaimed both Chani and her blind rider at last.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "The archaic syllables leave Alia feeling abruptly shut outside her brother's grief—reminding her bitterly that she was born of spice and stone rather than the free dunes you still love.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Speaking the sandrider vow restores fierce desert peace to your chest, yet even in farewell you sense the creeping green irrigation canals already threatening the dunes you invoke.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e18",
        "title": "Irulan's Penitent Vigil",
        "prose": (
            "Princess Irulan kneels beside the woven crib with her royal golden robes smeared by dust from Sietch Tabr's floor. "
            "Gone is the porcelain Bene Gesserit mask and the careful Corrino calculation; real tears streak her cheeks as she whispers her confession over the sleeping infants. "
            "\"I betrayed you with Wallach IX and poisoned your table,\" she chokes, gripping the wicker rim. \"Give me no throne and no pardon—only let me raise Chani's children as my sole atonement.\""
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Accept Irulan's penitent oath openly and charge her to teach Leto and Ghanima every Bene Gesserit snare.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan bows her golden head to the stone floor in fierce relief, swearing cleanly before Stilgar that the Sisterhood has lost its royal daughter forever to the defense of Chani's blood.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Stilgar growls low in his beard that mercy toward a poisoner invites fresh daggers in the dark, accepting your ruling only because Fremen custom forbids challenging a dying chief's last trust.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Entrusting the twins to Irulan heals one bitter corridor of House Corrino's fall, yet Stilgar quietly vows to keep Tabr watchers beside her shadow until her devotion proves stainless.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
            {
                "text": "Bind Irulan under Stilgar's strict sietch watch so her repentance is tested by years rather than tears.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan accepts the austere desert probation without flinching, earning a grudging nod from Stilgar as she strips the Corrino jewels from her throat and lays them beside the cradle.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Irulan's shoulders stiffen briefly at being placed beneath a Naib's leash, though she swallows her imperial pride and promises that time will outlast every doubt inside Tabr.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Setting Stilgar as Irulan's jailer and co-guardian creates an unexpected bond of dry vigilance between old desert law and Corrino statecraft—the exact shield your orphans will soon require.",
                        "next": "b2_a12_e24",
                    },
                ],
            },
            {
                "text": "Forbid Irulan from touching the twins and order her kept solely as royal chronicler of the Atreides fall.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold justice satisfies Stilgar's wounded desert pride; Irulan retreats pale and silent from the wicker crib, clutching her ridulian notebook like a shield against a lifetime of sterile exile.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Irulan begs fiercely not to be condemned back into hollow court histories when she finally sees the human warmth she sacrificed for Wallach IX's bloodline ledgers.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Banishing Irulan from the cradle leaves the pre-born twins without a single gentle court ally—and guarantees the official chronicles of your reign will carry the icy sting of unhealed grief.",
                        "next": "b2_a12_e24",
                    },
                ],
            },
            {
                "text": "[VOICE] Probe the tremor in Irulan's weeping throat to test whether Bene Gesserit calculation still hides beneath her vow.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Under your surgical pitch-probe, every trace of Sisterhood armor shatters clean; Irulan's agony rings unmistakably pure, leaving Stilgar stunned by the depth of her genuine conversion.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Irulan recoils sharply from the invasive vocal hook, crying out that if you still must dissect a broken woman's grief like a Reverend Mother, then no mercy survives on Dune.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Confirming Irulan's sincerity also exposes her quiet dread of Alia's rising Temple—whispering an early warning that the true war for your children's future will be fought inside the Regency.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e19",
        "title": "The Seal of the Regency",
        "prose": (
            "You slide the heavy hawk signet of House Atreides off your scarred finger and hold the cool silver band out into the warm darkness toward Alia. "
            "Her small hand closes swiftly around yours, yet beneath the bright adoration in her greeting you hear a faint, restless echo—like crowded voices murmuring behind a locked cistern door. "
            "Beside her, Duncan and Stilgar wait for the exact words that will divide imperial power across Arrakis after dawn."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Name Alia Regent of the Imperium while explicitly charging Duncan and Stilgar to check her authority by council.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia accepts the signet with fierce young dignity while Duncan clasps her other hand, binding imperial majesty to Mentat vigilance and Tabr water-discipline in one balanced compact.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "A flash of wounded pride tightens Alia's grip around the silver ring; she murmurs sharply that dividing a Regent's crown invites every Qizarate priest and Great House to test her borders.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Sharing power steadies the council tonight, yet Duncan's silver eyes narrow slightly at how quickly Alia's pulse slows—sensing another, far older strategist already measuring the margins of your decree.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
            {
                "text": "Place full sovereign Regency in Alia's hands alone so no conspirator dares doubt Atreides continuity.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia straightens to her full height as St. Alia of the Knife, her clear commanding voice promising to crush every lingering spark of rebellion before the Spacing Guild learns you are gone.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Duncan steps forward in blunt alarm, warning that piling an entire Jihad-drenched galaxy onto a pre-born teenager's lonely shoulders is cruelty disguised as dynastic resolve.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "As the hawk ring slides cleanly onto Alia's thumb, a faint triumphant warmth blossoms in her throat—not wholly her own voice, savoring the unguarded throne you just left behind.",
                        "next": "b2_a12_e24",
                    },
                ],
            },
            {
                "text": "Warn Alia quietly in private about the ancestral swarm and beg her never to drink raw spice alone.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tenderness cuts through Alia's temple armor; she presses her brow against your blind shoulder and swears to lean on Duncan's steady voice whenever the inner corridor grows loud.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Alia pulls half a step back in defensive anger, insisting she survived womb-awakening without your lectures and cannot rule blind zealots while fearing her own blood.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Whispering your warning reveals how deeply you already suspect the danger waiting inside your sister's skull—and confirms to Duncan why his vigil beside Alia will be his hardest battle.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Listen deep beneath Alia's breath as you pass the signet and seal her against the darkest ancestral shadow.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You catch the unmistakable greasy whisper of Baron Harkonnen lurking behind her youthful pulse and anchor a clean Atreides ward beside Duncan's name before releasing the ring.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "The ancestral tide surges viciously against your weary mind, throwing you back a half-step while Alia gasps aloud, furious that you reached into her private dark uninvited.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Tasting that familiar Harkonnen malice inside Alia's bloodline freezes your spine: even as you prepare to walk free into the erg, the dead grandfather already waits in the wings.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e20",
        "title": "Stilgar's Oath of Execution",
        "prose": (
            "Naib Stilgar stands rigid as sun-baked iron beside the curtained passage, waiting for your last imperial justice upon the surviving plotters. "
            "In Arrakeen's dungeon cells wait Reverend Mother Gaius Helen Mohiam, the trapped Guild Navigator Edric floating inside dim spice-gas, and Korba the traitor priest. "
            "Stilgar's palm rests flat on his crysknife pommel; one quiet word from your blind lips will send desert steel sweeping cleanly through the capital before sunrise."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Direct Stilgar to execute Edric and Korba swiftly, but forbid any blade from touching Reverend Mother Mohiam.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar memorizes the exact boundary with stern Fremen precision, respecting your calculated restraint toward the Bene Gesserit so Jessica's distant peace on Caladan is not drenched in blood.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Alia intervenes sharply behind Stilgar's elbow, warning that sparing the old witch who threatened your twins leaves a viper coiled inside the dungeons waiting for your back to turn.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Stilgar nods solemnly to your mercy for Mohiam, yet his sidelong glance toward Alia reveals he already knows St. Alia of the Knife rarely honors restraints once a Regent's seal dries.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
            {
                "text": "Unleash Stilgar's full Fremen reckoning upon every conspirator—Mohiam, Edric, and Korba—to leave the twins no surviving foes.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's eyes harden with austere desert finality; he strikes his fist against his breastplate and promises that before noon no hand from Wallach IX will ever reach toward Leto or Ghanima.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Even fierce Stilgar hesitates a heartbeat over slaying a Guild Navigator in his tank, reminding you bluntly that the Spacing Guild may answer with an orbital blockade across ten thousand worlds.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Ordering total purge satisfies Alia's cold wrath, yet chills your own heart—proving how effortlessly a departing prophet hands the next generation the exact same bloody grammar of rule.",
                        "next": "b2_a12_e24",
                    },
                ],
            },
            {
                "text": "Commute every execution to blind desert exile or lifelong confinement, refusing to end your reign with another purge.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unexpected clemency stills the murderous fever pulsing through the vault; Stilgar bows thoughtfully, recognizing a weary attempt to pry the Fremen spirit loose from endless retribution.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Stilgar protests gruffly that sparing traitors in a blood-feud mocks sixty-one billion dead and teaches rebellious sietches that the Atreides blade has rusted soft beneath palace silks.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "As you speak mercy, Alia's quiet breathing beside the archway does not soften by a fraction—telling you without a single word that she intends to reverse your pardon before evening.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Bind Stilgar by old Sietch Tabr water-oath to shield the twins' freedom even if the Regency itself turns corrupt.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Stilgar grips your blind forearm in the ancient sandrider clasp, swearing on Shai-Hulud's makers that his loyalty belongs first to the living children and the old desert, never to palace priests.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Alia stiffens visibly at the implied warning aimed directly at her coming throne, her voice turning crystalline and cold as she asks why her brother trusts Tabr's Naib more than his own blood.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Placing that desert safeguard inside Stilgar's conscience plants the exact seed of honorable rebellion that will one day break open the Temple when Abomination finally claims Arrakeen.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e21",
        "title": "Duncan and Alia's Covenant",
        "prose": (
            "Near Sietch Tabr's red basalt portico, where dry night wind whispers past the outer moisture locks, Duncan Idaho reaches out and folds Alia's cold hands inside his scarred palms. "
            "Two creatures torn out of ordinary time—one resurrected from dead axolotl cells, the other awakened before birth—lean into each other's fragile warmth. "
            "Stilgar stands back in respectful shadow while you listen to their quiet vows brace against the storm of an empire losing its prophet."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Bless Duncan and Alia's union openly, asking Duncan's mortal honor to serve as Alia's lighthouse in dark years.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia lets out a fragile, luminous laugh through her tears while Duncan inclines his dark head, swearing on his reborn life to keep her moored to human decency against every whisper.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Duncan murmurs wryly that an awakened ghola makes a battered lighthouse for a temple goddess, yet holds Alia's fingers tighter as if daring the entire galaxy to test their bond.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Blessing their covenant brings rare tenderness to the threshold, though Stilgar quietly fears that love between two haunted shields may blind Duncan when Alia needs ruthless correction most.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
            {
                "text": "Charge Duncan strictly with his Mentat swordmaster duty, warning him never to let affection dull his watch over Alia.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan meets your stark warning with steady Ginaz resolve, promising that love will sharpen rather than soften his vigilance over both Alia's mind and the newborn heirs.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Alia bristles sharply beside Duncan's arm, accusing you of freezing even your farewell inside Mentat suspicion when she needs one ally who does not weigh her like a ticking trap.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Laying cold duty across their embrace echoes your own father's austere code—reminding Duncan with bitter clarity how House Atreides always turns human love into state fortification.",
                        "next": "b2_a12_e24",
                    },
                ],
            },
            {
                "text": "Ask Duncan to tell your children stories of Caladan's green rains and the man Paul Atreides was before the Jihad.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan's throat tightens with fierce affection; he swears that Leto and Ghanima will know the laughing boy of Castle Caladan rather than only the bronze idol carved by Arrakeen's priests.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Alia reminds you gently that pre-born children already carry Caladan's salt spray locked inside ancestral memory, needing desert cunning now far more than nostalgic boyhood tales.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Entrusting your human memory to a resurrected friend seals a poignant irony: only the man raised from the dead remembers who you were before prescience hollowed you out.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e22",
        "title": "The Naming of Leto and Ghanima",
        "prose": (
            "Before turning toward the outer seal, you rest both sightless palms lightly across the warm, silky crowns of your newborn twins. "
            "\"Leto,\" you whisper over the boy—for your slain father and the firstborn lost in desert blood—\"and Ghanima,\" for spoil of war won out of grief. "
            "Beneath your fingers neither child wails; instead, an uncanny, ancient stillness answers your touch, carrying the breathless scent of melange and unwalked millennia."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_irulan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Whisper a quiet apology to Leto for leaving him the monstrous Golden Path your mortal heart refused to bear.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Infant Leto's tiny palm curls solidly around your thumb with startling steadiness, accepting the silent handoff across generations while Irulan weeps softly at the strange gravity filling the cradle.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Stilgar frowns in protective confusion at hearing you beg forgiveness from a newborn hour-old babe, insisting loudly that a father leaves his son glory and honor rather than cryptic guilt.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Speaking the unspoken burden aloud confirms Irulan's deepest chill: the true crisis of House Atreides did not end with Scytale's knife—it has only just opened its blue eyes in Sietch Tabr.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
            {
                "text": "Tell Ghanima and Leto to reject thrones and prophets alike, seeking ordinary mortal warmth beyond imperial myths.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan clasps her hands gratefully at your gentle blessing, vowing to shelter the children's laughter inside Tabr's quiet chambers as long as any royal wall can keep the priests outside.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Even Stilgar shakes his grizzled head sadly, murmuring that children carrying Muad'Dib's blood and Chani's name will never be allowed an ordinary life by a hungry universe.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Offering mortal freedom feels sweet on your tongue, yet infant Ghanima's steady breathing beneath your fingertips carries a bittersweet truth: pre-born twins can never unknow the oceans inside their skulls.",
                        "next": "b2_a12_e24",
                    },
                ],
            },
            {
                "text": "Dedicate both twins to the living desert of Arrakis so the makers and open erg outlast every stone palace.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar answers with the deep Tabr throat-salute, promising to teach Leto and Ghanima stillsuit discipline and sandrider balance before Qizarate tutors ever lay ink across their fingers.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "Irulan cautions quietly that Arrakis is already turning green along the northern qanats, warning that binding the heirs to vanishing dunes may pit them against their own Regent's canals.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Dedicating your son to the living desert sends a faint shudder through your blind palms—an unintended prophecy of how literally infant Leto will one day wed his own flesh to the sand.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Brush infant Leto's open mind one final time to glimpse the distant Scattering beyond three thousand years.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A brief dazzling flare unveils humanity spilling unbound past a billion unseen stars—invisible to every oracle forever—letting you lift your scarred hands from your son's brow in austere peace.",
                        "next": "b2_a12_e23",
                    },
                    {
                        "text": "The terrible scale of the sandtrout metamorphosis jolts backward through your blind skull like white fire, forcing you to pull away trembling while Irulan steadies your swaying elbow.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Touching that distant horizon leaves one unmistakable certainty etched in silence: you walk into the dunes as a failed messiah so your son may rise as humanity's last necessary predator.",
                        "next": "b2_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a12_e23",
        "title": "Into the Deep Bled Alone",
        "prose": (
            "\"Now I am free.\" "
            "—Last recorded words of Paul Muad'Dib at the threshold of Sietch Tabr, from The Qizarate Litany of the Blind. "
            "Dry pre-dawn wind pours through Tabr's high rock cleft, scouring your sightless face with fine cinnamon dust and the crisp breath of the open erg. "
            "Behind the moisture-seal stand Stilgar, Alia, Duncan, and Irulan—silent witnesses to ancient Fremen law as the blind man turns away from throne, myth, and empire toward Shai-Hulud's singing dunes."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Step past the rock mouth unguided without a single backward glance, giving your blind water wholly to Shai-Hulud.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Loose crest sand shifts cleanly beneath your unguided boots as Stilgar bows his gray head in hushed Fremen honor, letting the blind desert swallow Usul free of every golden chain.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Alia's muffled sob tears through the wind behind the rock cleft while Duncan holds her trembling shoulders back, forcing the Regent to watch her brother vanish into empty starlight.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Even as you walk into silence to kill the godhead, Stilgar murmurs a reverent desert invocation behind your retreating shadow—proving that a blind sacrifice only deepens the myth you sought to burn.",
                        "next": "b2_a12_e24",
                    },
                ],
            },
            {
                "text": "Pause one heartbeat at the stone sill to speak \"Now I am free\" so Duncan knows your peace is real.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan raises his hand in the old Caladan sword-salute with salt glistening on his silver eyes, carrying your parting peace back inside the sietch as your dark cloak melts into the dunes.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Stilgar grips the rock jamb until his scarred knuckles turn white, muttering bitterly that freedom won at the cost of abandoning an unsettled Imperium leaves harsh winter for the survivors.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Irulan memorizes those four quiet syllables before the sand-wind scatters them—knowing already that future scribes will argue for three thousand years whether freedom meant salvation or surrender.",
                        "next": "b2_a12_e24",
                    },
                ],
            },
            {
                "text": "Drop your imperial signet chain onto the dusty threshold and step forth stripped down to a plain Fremen stillsuit.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The dull ring of silver against basalt marks the clean end of the Padishah Emperor; wearing only worn desert gray, you match the natural rhythm of the dunes like any unnamed wanderer.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Duncan bends slowly to lift the fallen hawk chain while Stilgar scowls at the empty gesture, warning quietly that sixty-one billion ghosts do not vanish simply because a stillsuit closes.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Leaving imperial metal on Tabr's stone strips away the Emperor's costume, yet something stubborn and observant survives inside your stride—a blind voice that desert nomads may one day call the Preacher.",
                        "next": "b2_a12_e24",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the dry pre-dawn wind by cheek and boot-sole, stepping off rhythm straight toward the deep makers' sea.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Without eyes or oracle, your body walks the natural sandwalk effortlessly along the ridge crest; Stilgar watches in awed silence as the desert itself rises to greet its truest rider.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "A sudden gust of sharp coriolis grit lashes your scarred lids as you crest the first slipface, testing every grain of desert endurance while the sietch lights disappear forever behind your heels.",
                        "next": "b2_a12_e24",
                    },
                    {
                        "text": "Moving off-rhythm through total darkness keeps the great worms distant rather than devouring you at once—silently opening the narrow, unmapped years between a blind messiah's death and a heretic's return.",
                        "next": "b2_a12_e24",
                    },
                ],
            },
        ],
    },
]

