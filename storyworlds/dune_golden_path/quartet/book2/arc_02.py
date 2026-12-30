"""Book II (Dune Messiah) · Arc 02: Wallach IX Conspiracy, Edric's Tank, Hayt the Ghola, Irulan's Poison & Alia's Temple.

24 bespoke SweepWeave 0.1.9 encounters (b2_a02_e01 .. b2_a02_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b2_a02_e01",
        "title": "The Orange Veil of Wallach IX",
        "prose": (
            "\"Where two oracles stare into the same river of time, the currents eddy into blind froth; "
            "neither prophet nor navigator sees the knife slipping beneath the foam.\" "
            "—from Analysis of the Taraza Files, Arrakeen Imperial Archives. "
            "Far across folded space on winter-bound Wallach IX, a Guild Navigator named Edric hangs suspended "
            "inside a rolling orange tank of pressurized melange gas. Beside his glass hull gather Reverend Mother "
            "Gaius Helen Mohiam, the Tleilaxu Face Dancer Scytale, and Princess Irulan—their treason muffled from "
            "your prescient inner eye by the Navigator's deliberate smudge."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Map the crisp outline of the blind spot rather than forcing your vision through its fog.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "By measuring the exact perimeter where future threads vanish, you triangulate a four-power cabal on Wallach IX without expending your sanity against Edric's dense orange haze.",
                        "next": "b2_a02_e09",
                    },
                    {
                        "text": "Restraint leaves the interior of their covenant unreadable; you glimpse only a shadowed vessel descending toward Arrakeen, its cargo masked like a viper coiled in silk.",
                        "next": "b2_a02_e10",
                    },
                    {
                        "text": "The outline itself betrays a disturbing symmetry: Irulan's absence from the perimeter proves she already walks inside your Keep as the cabal's silent conduit.",
                        "next": "b2_a02_e11",
                    },
                ],
            },
            {
                "text": "Drive raw spice-trance awareness straight into the orange static to shatter Edric's shield.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For half a heartbeat the fog parts like seared cloud, revealing webbed Guild fingers tapping a plaz wall while Mohiam's black hood leans toward an iron-eyed man.",
                        "next": "b2_a02_e10",
                    },
                    {
                        "text": "The counter-pressure slams back behind your temples like a desert windstorm, leaving cinnamon blood on your lip while Edric's smug murmur slides cleanly beyond your grasp.",
                        "next": "b2_a02_e11",
                    },
                    {
                        "text": "Forcing the veil alerts the Navigator that you are probing Wallach IX, convincing the conspirators to accelerate their hidden courier's departure before your guards tighten orbit.",
                        "next": "b2_a02_e09",
                    },
                ],
            },
            {
                "text": "Dispatch an unannounced Fedaykin listening frigate to inspect Guild freighters orbiting Wallach IX.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your captains sweep the highliner manifests with ruthless desert efficiency, logging an unscheduled diplomatic tank registered under Edric's personal seal and bound straight for Arrakeen.",
                        "next": "b2_a02_e11",
                    },
                    {
                        "text": "Guild Steersmen stonewall your boarding crews with labyrinthine CHOAM charters, stalling the search long enough for Scytale's small transport to slip clear of Wallach IX.",
                        "next": "b2_a02_e09",
                    },
                    {
                        "text": "The show of Imperial muscle alarms the Sisterhood's lesser houses, proving to Mohiam that Muad'Dib feels the creeping blindness around his throne and strikes out in fear.",
                        "next": "b2_a02_e10",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the downstream ripples of Irulan's future grief to back-calculate every oath sworn on Wallach IX.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Skipping past the occluded present, you read the aftermath etched in Irulan's later guilt and reconstruct every clause of their plot—except the exact face Scytale will borrow.",
                        "next": "b2_a02_e09",
                    },
                    {
                        "text": "Tracing downstream sorrow pulls you dangerously close to Chani's pale deathbed, forcing you to wrench free of the trance before grief turns prophecy into rigid stone.",
                        "next": "b2_a02_e11",
                    },
                    {
                        "text": "The back-calculation reveals an unexpected hitch: Edric does not trust Mohiam or Scytale, and his own secret dread of a spice-starved universe makes him brittle.",
                        "next": "b2_a02_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e02",
        "title": "Four Voices Around the Tank",
        "prose": (
            "In your basalt study high above Arrakeen, four carved melange-wood tokens rest upon an ancient "
            "Landsraad map: the Spacing Guild, the Bene Gesserit, the Bene Tleilax, and House Corrino's "
            "disinherited bloodline. None of these old monopolies could tolerate one another before your Jihad, "
            "yet terror of your absolute spice chokehold has welded them into an unnatural quaternion. "
            "Every courier cipher from your listening posts confirms they seek not mere assassination, "
            "which would leave you a martyr, but the slow, rotting ruin of your myth."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Separate the four factions by offering the Guild quiet sandworm transit quotas beyond Arrakis.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The bait fractures Edric's coalition along its deepest fault line; Guild bankers begin secret back-channel queries even while Reverend Mother Mohiam hisses warnings against trusting an Atreides.",
                        "next": "b2_a02_e10",
                    },
                    {
                        "text": "Your Fremen naibs recoil when rumor of off-world worms leaks into the council, condemning any compromise over Shai-Hulud as heresy worse than open war.",
                        "next": "b2_a02_e11",
                    },
                    {
                        "text": "Edric pockets your tentative feeler without slowing the conspiracy, realizing you will never truly surrender the desert monopoly that holds the Imperium in a single fist.",
                        "next": "b2_a02_e12",
                    },
                ],
            },
            {
                "text": "Send a private encrypted letter to Lady Jessica on Caladan requesting the Sisterhood's internal fractures.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica replies in terse Atreides battle-code, confirming that Mohiam leads a desperate old-guard faction willing to traffic with dirty Tleilaxu flesh-vats to reclaim your bloodline.",
                        "next": "b2_a02_e11",
                    },
                    {
                        "text": "Your mother's answer arrives curt and guarded, warning that your own Qizarate priesthood spies on her Caladan courier bags and edits every word before it reaches your desk.",
                        "next": "b2_a02_e12",
                    },
                    {
                        "text": "Between Jessica's careful lines hides a sharper rebuke: she suspects you cling to imperial martyrdom because you refuse to face what your sister Alia is becoming.",
                        "next": "b2_a02_e10",
                    },
                ],
            },
            {
                "text": "Sweep the four wooden markers from the board and prepare to meet their chosen weapon head-on.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Refusing to dance inside Landsraad parlor traps steadies your Fedaykin veterans, who prefer facing a visible Tleilaxu gift with bare crysknives over trading endless ciphers.",
                        "next": "b2_a02_e12",
                    },
                    {
                        "text": "Brushing aside political nuance leaves your flank bare; while you brace for poison or dagger, the conspirators craft a psychological wedge aimed directly at your conscience.",
                        "next": "b2_a02_e10",
                    },
                    {
                        "text": "A stray splinter from the Tleilaxu token catches your thumb, reminding you that contempt for an enemy's subtlety is the first luxury of a doomed emperor.",
                        "next": "b2_a02_e11",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-correlate CHOAM cargo anomalies with Bene Tleilax gene-bank transfers to identify their delivery instrument.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "The logistic ratios snap together with icy precision: twelve years ago a Sardaukar transport sold a celebrated Atreides corpse to Tleilax—meaning they have grown a ghola.",
                        "next": "b2_a02_e10",
                    },
                    {
                        "text": "Your Mentat lattice flags three conflicting cargo manifests, proving Scytale deliberately seeded false accounting trails to exhaust your clerks before Edric's formal audience.",
                        "next": "b2_a02_e12",
                    },
                    {
                        "text": "Once the probability settles on Duncan Idaho's resurrected flesh, a cold dread pierces your logic: the Sisterhood knows you cannot bear to execute your dead friend twice.",
                        "next": "b2_a02_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e03",
        "title": "The Navigator's Diplomatic Tank",
        "prose": (
            "The Grand Reception Hall of the Keep swallows three hundred paces of polished green marble, yet "
            "Edric's hovering plaz capsule dominates the room like an alien furnace. Inside the swirling amber "
            "vapor floats a fish-limbed creature whose elongated torso once belonged to humanity. Cinnamon-sharp "
            "melange fumes hiss through bronze pressure valves as Edric rotates his huge, featureless dark eyes "
            "toward your throne. Stilgar stands rigid beside your dais, nostrils flared against the extravagant "
            "waste of spice and moisture suspended before the desert's Emperor."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Hold Edric waiting in silence until his tank's atmospheric pumps betray the impatience beneath his poise.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Five slow minutes pass before Edric's webbed hands flutter nervously against the intake baffles, letting Stilgar savor the spectacle of a Guild god sweating beneath Atreides quiet.",
                        "next": "b2_a02_e11",
                    },
                    {
                        "text": "Edric turns the silence back upon your court, speaking through his metallic vocoder to mock how quickly Fremen austerity rots into Padishah pageantry.",
                        "next": "b2_a02_e12",
                    },
                    {
                        "text": "The pause exposes a subtle anomaly: Edric keeps his tank oriented toward Irulan's gallery alcove rather than your dais, silently checking her cues through the orange haze.",
                        "next": "b2_a02_e13",
                    },
                ],
            },
            {
                "text": "Greet the Guild envoy with formal Padishah courtesy and invite him to state his embassy's price.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your measured Imperial grace disarms the watching Landsraad delegates, forcing Edric to present his diplomatic credentials before unveiling the singular gift concealed in his baggage.",
                        "next": "b2_a02_e12",
                    },
                    {
                        "text": "Stilgar mutters an old sietch curse under his breath, dismayed to see Muad'Dib bandying courtesies with a creature that swims in enough melange to feed ten tribes.",
                        "next": "b2_a02_e13",
                    },
                    {
                        "text": "Courteous protocol lets Edric glide closer to the royal dais, expanding the invisible umbrella of his prescient static until it covers Chani's side chambers.",
                        "next": "b2_a02_e11",
                    },
                ],
            },
            {
                "text": "Order the hall vents opened to desert wind so Arrakis strips away the Guild's artificial perfume.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dry sand-scented air rushes through the high clerestories, making Edric's stabilizers whine while Fremen guards grin with fierce approval at the desert's blunt reminder.",
                        "next": "b2_a02_e13",
                    },
                    {
                        "text": "Fine grit scratches the Ambassador's plaz casing, handing Edric a formal Landsraad grievance that his Guild lawyers immediately log against Atreides hospitality.",
                        "next": "b2_a02_e11",
                    },
                    {
                        "text": "As your servants crank the shutters wide, an unremarkable Guild attendant near the rear pillar slips an encrypted micro-cylinder into the hem of a palace sweeper's robe.",
                        "next": "b2_a02_e12",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Measure the exact radius of Edric's temporal occlusion while locking gazes through the amber glass.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You map the boundary of his muddy aura down to the floor tile, noting that his presence blinds him to your deeper Golden Path threads even as it shields his own plot.",
                        "next": "b2_a02_e11",
                    },
                    {
                        "text": "Edric flinches inside the swirling gas as your unblinking oracle pressure bruises his weaker navigation sense, breaking his theatrical calm with a harsh mechanical squawk.",
                        "next": "b2_a02_e13",
                    },
                    {
                        "text": "Your calibrated scan confirms an unsettling truth: Edric is merely the lantern-bearer whose fog lets a far more subtle predator walk beside his float-tank unexamined.",
                        "next": "b2_a02_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e04",
        "title": "Scytale Behind the Ambassador's Train",
        "prose": (
            "Three paces behind Edric's suspensor carriage stands a short, round-shouldered scribe wearing the "
            "drab gray tunic of a junior Guild archivist. No palace guard spares him a second glance—his features "
            "seem engineered to slide cleanly out of memory the instant one looks away. Yet your prana-bindu "
            "training catches what ordinary eyes miss: a fraction of a second too much elasticity across his "
            "jawline, and pupils that track Chani's slight limp rather than the glittering majesty of your throne."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_chani",
        "options": [
            {
                "text": "Permit the disguised Face Dancer to move freely while discreetly dusting his cloak with spice-marker.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A silent Fedaykin steward brushes past the scribe's shoulder with dry indigo spores, ensuring every Arrakeen back-alley Scytale enters tonight will glow faintly to your night-scouts.",
                        "next": "b2_a02_e12",
                    },
                    {
                        "text": "Within an hour the scribe discards his gray cloak in a public cistern and melts into the pilgrim throng with a new brow, taller spine, and borrowed beggar's gait.",
                        "next": "b2_a02_e13",
                    },
                    {
                        "text": "Chani catches your subtle hand-signal and narrows her eyes, realizing with cold certainty that a Tleilaxu assassin already breathes the same air as her household.",
                        "next": "b2_a02_e14",
                    },
                ],
            },
            {
                "text": "Call the gray scribe forward by surprise and ask him to recite the Guild's cargo manifest aloud.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Scytale recites seventeen pages of tonnage without stumbling, yet the unnatural cadence of his throat betrays a mimic rehearsed in too many dead tongues.",
                        "next": "b2_a02_e13",
                    },
                    {
                        "text": "Edric immediately intervenes with loud diplomatic immunity protests, accusing your throne of harassing harmless Guild clerks while Scytale bows low with mocking, velvet-smooth humility.",
                        "next": "b2_a02_e14",
                    },
                    {
                        "text": "While your gaze pins the Face Dancer on the marble steps, his smooth performance lets him study your vocal pitch and micro-expressions from six paces away.",
                        "next": "b2_a02_e12",
                    },
                ],
            },
            {
                "text": "Signal your personal bodyguards to bar the scribe from entering the inner residential wings.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fedaykin spearmen close ranks along the inner archways, confining the Guild retinue to the public guest quarters and protecting Chani's chambers from immediate infiltration.",
                        "next": "b2_a02_e14",
                    },
                    {
                        "text": "Shutting the palace doors drives Scytale straight into Arrakeen's sprawling Mud Quarter, where disgruntled Jihad veterans provide richer soil for treason than marble halls ever could.",
                        "next": "b2_a02_e12",
                    },
                    {
                        "text": "The scribe accepts the restriction with an eerie, satisfied smile, confirming that his real work waits outside your walls rather than beneath your guard towers.",
                        "next": "b2_a02_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e05",
        "title": "Irulan's Cold Ledger of Histories",
        "prose": (
            "\"History is not written by victors alone, but by the unloved wives who sit beside the lamp "
            "long after the conqueror turns his back.\" "
            "—from In My Father's House by the Princess Irulan. "
            "Golden afternoon light filters across the eastern conservatory where your Imperial consort composes "
            "another luminous chapter of Muad'Dib's legend. Tall, blonde, and regal in white Corrino silk, "
            "Irulan pauses her shigawire stylus as you cross the threshold. Beneath her folded velvet sleeve "
            "lingers the faint, metallic tang of an apothecary stopper that does not belong to her ink."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Read aloud from her unfinished manuscript and quietly ask which sentences belong to Mohiam.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Color rises faintly along Irulan's collarbone; she meets your stare without flinching, conceding that every princess raised by the Sisterhood learns to serve two masters at once.",
                        "next": "b2_a02_e13",
                    },
                    {
                        "text": "She snaps the bronze clasp over her shigawire spool and reminds you crisply that a husband who denies his wife both bed and counsel buys her silence dearly.",
                        "next": "b2_a02_e14",
                    },
                    {
                        "text": "Your barbed literary probe distracts her just long enough for her fingertips to brush the concealed vial, silently confirming her guilt without giving her an excuse to flee.",
                        "next": "b2_a02_e15",
                    },
                ],
            },
            {
                "text": "Acknowledge the cruelty of her gilded cage and ask what price would buy her genuine loyalty.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For one unguarded instant her Bene Gesserit armor cracks, revealing a lonely woman starved for significance who might still be turned against Wallach IX if offered dignity.",
                        "next": "b2_a02_e14",
                    },
                    {
                        "text": "Irulan laughs bitterly, declaring that the only coin worth anything in House Corrino is a royal child—and she knows you will never grant her an Atreides heir.",
                        "next": "b2_a02_e15",
                    },
                    {
                        "text": "Your rare gentleness unsettles her deeply, seeding a private remorse that later fractures her resolve whenever she pours powder into Chani's morning cup.",
                        "next": "b2_a02_e13",
                    },
                ],
            },
            {
                "text": "Remind her coldly that treason against the Atreides household carries a desert sentence regardless of royal blood.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan bows her blonde head in rigid Corrino protocol, retreating behind icy obedience while calculating how many hours remain before her next secret message to Edric.",
                        "next": "b2_a02_e15",
                    },
                    {
                        "text": "She answers with quiet defiance that executing Shaddam's daughter would ignite half the Landsraad Great Houses and hand your enemies the martyrdom they crave.",
                        "next": "b2_a02_e13",
                    },
                    {
                        "text": "Threatening her hardens her cold fear into desperate resolve, driving her deeper into Mohiam's hands on Wallach IX even as she secretly despises Scytale's repulsive company.",
                        "next": "b2_a02_e14",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop your timbre into the exact Reverend Mother register and command her to lay her sleeve bare.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Her trained muscles jerk before conscious thought can resist, shaking a slender crystal phial of tasteless contraceptive dust onto the conservatory's green mosaic table.",
                        "next": "b2_a02_e13",
                    },
                    {
                        "text": "Irulan fights the vocal compulsion with fierce prana-bindu breath, locking her wrist in midair and glaring at you with tears of humiliation burning in her green eyes.",
                        "next": "b2_a02_e15",
                    },
                    {
                        "text": "Even as the Voice forces her hand open, she reads the terrible hesitation in your face—guessing that you have known of the poison for months and let it continue.",
                        "next": "b2_a02_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e06",
        "title": "The Bitter Trace in Morning Spice",
        "prose": (
            "Dawn mist clings to the palace gardens as a silent kitchen girl carries a silver breakfast tray "
            "toward Chani's inner suite: warm flatbread, pressed dates from Sietch Tabr, and a ceramic beaker "
            "of steaming melange broth. You lift the lid under pretense of sharing the first sip. Beneath the "
            "rich cinnamon aroma, your Bene Gesserit palate registers the microscopic alkaline sting of a "
            "slow-acting contraceptive. In your memory, the vision of Chani's childbirth blood rises like a "
            "crimson tide—this quiet poison is also keeping her alive."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Set the beaker back on the tray untouched, buying Chani another season of life at terrible cost.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The tray vanishes down the corridor while a crushing tenderness hollows your chest; you have traded your own line's future for a few more borrowed mornings beside Chani.",
                        "next": "b2_a02_e14",
                    },
                    {
                        "text": "Within minutes your conscience burns hotter than desert noon, knowing every silent meal you permit leaves Irulan believing she outwits the Kwisatz Haderach.",
                        "next": "b2_a02_e15",
                    },
                    {
                        "text": "The serving girl glances back once with frightened eyes—she saw your nostrils flare over the cup and now wonders why the Emperor left poison untouched.",
                        "next": "b2_a02_e16",
                    },
                ],
            },
            {
                "text": "Pour the tainted broth into the garden stones and summon Chani's Fremen guards to seal the kitchen.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dark steam hisses off the gravel as Chani's loyal sietch women take command of every pot and water-jar, restoring desert trust even as the fatal timeline ticks closer.",
                        "next": "b2_a02_e15",
                    },
                    {
                        "text": "Rumors of a thwarted poisoning tear through the household staff within the hour, alerting Irulan to destroy her remaining vials and sever her courier link.",
                        "next": "b2_a02_e16",
                    },
                    {
                        "text": "Chani watches the spilled melange sink into the dry pebbles and asks softly why your hand trembled not with rage, but with sheer grief.",
                        "next": "b2_a02_e14",
                    },
                ],
            },
            {
                "text": "Quietly swap the doctored beaker for clean spice-tea and track which steward reports to Irulan.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "By midday your silent watchers trace a terrified pastry steward straight to Irulan's private antechamber, handing you airtight leverage without triggering a public scandal.",
                        "next": "b2_a02_e16",
                    },
                    {
                        "text": "Irulan quickly senses the altered dosing rhythm through her physician's whispers and suspects you are playing a deeper, crueler game with both women's bodies.",
                        "next": "b2_a02_e14",
                    },
                    {
                        "text": "Protecting Chani in secret deepens the chasm between you: she detects your covert household meddling and bristles against being guarded like a sheltered Landsraad wife.",
                        "next": "b2_a02_e15",
                    },
                ],
            },
            {
                "text": "[MENTAT] Assay the chemical dosage on your tongue to calculate Irulan's exact supply source and fertility window.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Micro-analysis confirms a standard Bene Gesserit suppression compound—reversible within one lunar cycle if Chani shifts to raw desert melange, giving you exact control over the clock.",
                        "next": "b2_a02_e14",
                    },
                    {
                        "text": "The trace reagent reveals a startling complication: the compound carries a secondary Tleilaxu stabilizer that Mohiam never authorized, proving Scytale tampered with Irulan's vials.",
                        "next": "b2_a02_e16",
                    },
                    {
                        "text": "Precision brings cold clarity rather than relief: every day you delay Chani's conception postpones her death, yet drags the Imperium closer to an heirless civil war.",
                        "next": "b2_a02_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e07",
        "title": "Alia at the Bronze Temple Gates",
        "prose": (
            "Two miles across the white pilgrim square rises the monumental Temple of Alia, its cantilevered "
            "plasteel wings casting cool cobalt shadow over thousands of kneeling off-worlders. Sixteen years "
            "old and radiant in flowing emerald robes, Saint Alia of the Knife emerges from the spice-incense "
            "gloom between chanting Qizarate priests. Her voice rings with adult authority as she dismisses "
            "a petitioning cardinal, yet when her gaze finds yours, a sudden flicker of terrified, pre-born "
            "loneliness flashes behind her blue-within-blue eyes."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Walk her away from the cheering Qizarate throng to speak simply as brother and sister.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Once the bronze doors muffle the hymns, Alia drops her saintly mask and confesses that the ancestral multitudes inside her skull grow louder whenever Edric's fog drifts near.",
                        "next": "b2_a02_e15",
                    },
                    {
                        "text": "Alia bristles at your protective tone, snapping that she has governed this temple while you brooded over visions, and she is no longer a child needing shelter.",
                        "next": "b2_a02_e16",
                    },
                    {
                        "text": "Stilgar watches the two of you vanish into the side colonnade, privately fearing that the priesthood worships Alia's divine title far more than her living blood.",
                        "next": "b2_a02_e09",
                    },
                ],
            },
            {
                "text": "Rebuke Korba's priests before the crowd for turning Atreides blood into an idolatrous cult.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sharp desert rebuke silences the gilded acolytes, reminding the older Fremen veterans along the steps that Muad'Dib still distrusts temple gold and theatrical piety.",
                        "next": "b2_a02_e16",
                    },
                    {
                        "text": "Pilgrims misread your anger as sacred mystery, dropping to their knees in louder rapture while Korba bows with oily deference that masks deep bureaucratic resentment.",
                        "next": "b2_a02_e09",
                    },
                    {
                        "text": "Alia's jaw tightens at being undercut in her own plaza; the ancient memories inside her hiss that Paul hoards the godhead while leaving her only the empty incense.",
                        "next": "b2_a02_e15",
                    },
                ],
            },
            {
                "text": "Ask Alia whether her temple spies have picked up rumors of the Guild's incoming tribute.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia brightens at being treated as a full political equal, whispering that her acolytes heard a Tleilaxu name—Hayt—attached to Edric's private cargo manifest.",
                        "next": "b2_a02_e09",
                    },
                    {
                        "text": "She admits with a troubled frown that her own spice-visions hit the same amber wall as yours, leaving her blind to whatever Edric carries up from the spaceport.",
                        "next": "b2_a02_e15",
                    },
                    {
                        "text": "Mentioning the Guild's gift sparks an eerie blush across Alia's cheeks; an older female ancestor inside her memory already stirs with hungry curiosity toward a resurrected swordsman.",
                        "next": "b2_a02_e16",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Reach silently into the shared maternal echo to steady Alia's crowding inner voices.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For a quiet breath your minds harmonize around Jessica's calm discipline, pushing the howling past-lives back behind clean mental doors until Alia sighs in grateful relief.",
                        "next": "b2_a02_e15",
                    },
                    {
                        "text": "Something sly, jovial, and unmistakably Harkonnen darts across the edge of Alia's inner corridor before vanishing, leaving you chilled by what waits inside her blood.",
                        "next": "b2_a02_e09",
                    },
                    {
                        "text": "Alia recoils sharply from the psychic touch, accusing you of auditing her soul like a Reverend Mother inspecting an Abomination before the Bene Gesserit council.",
                        "next": "b2_a02_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e08",
        "title": "Static Over the Shield Wall",
        "prose": (
            "At twilight you stand alone along the western battlement of the Keep, watching the serrated crest "
            "of the Shield Wall burn bronze against Arrakis's violet sky. For twelve years every breeze, "
            "assassin's blade, and planetary uprising unfolded before your inner eye like inked parchment. "
            "Tonight a drifting gray smudge mars the horizon of time wherever Edric's tank lingers below. "
            "Beneath your palms the cold basalt vibrates with an unfamiliar sensation you have not felt since "
            "boyhood on Caladan: genuine uncertainty."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_alia",
        "options": [
            {
                "text": "Welcome the unmapped darkness as a rare breath of human freedom beyond the oracle's cage.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Letting go of absolute foreknowledge unclenches a decade-old knot behind your ribs; for one exhilarating moment you feel like Usul facing the open desert rather than a trapped god.",
                        "next": "b2_a02_e16",
                    },
                    {
                        "text": "Alia steps onto the parapet beside you and chides your relief sharply, warning that an unblinded enemy strikes fastest when an emperor grows sentimental about mystery.",
                        "next": "b2_a02_e09",
                    },
                    {
                        "text": "Even as you savor the fog, a quieter dread surfaces: if prescience is a trap, perhaps Edric's blindness is the only doorway through which a worse horror slips.",
                        "next": "b2_a02_e10",
                    },
                ],
            },
            {
                "text": "Double your spice intake tonight to burn away the hazy fringes around the coming week.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Raw essence floods your bloodstream until the timelines sharpen around Edric's shadow, exposing the exact corridor where the Guild plans to unveil their resurrection gift.",
                        "next": "b2_a02_e09",
                    },
                    {
                        "text": "Overdosing melange locks the future into rigid, brittle grooves—each choice you foresee feels less like a free act and more like a rehearsed line in a tragedy.",
                        "next": "b2_a02_e10",
                    },
                    {
                        "text": "The heavy spice trance blinds you to the ordinary human present: while you scour next month's dunes, Scytale quietly bribes a water-carrier beneath your own wall.",
                        "next": "b2_a02_e16",
                    },
                ],
            },
            {
                "text": "Summon Stilgar and your Fremen scouts to guard the Keep by desert craft rather than prophecy.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar answers with fierce energy, posting watch-teams along the air-ducts and cistern grates where flesh-and-blood traitors leave tracks that no spice-gas tank can hide.",
                        "next": "b2_a02_e10",
                    },
                    {
                        "text": "Your reliance on physical patrols alarms the Qizarate ministers, who whisper behind silk screens that Muad'Dib's sacred oracle light is finally dimming.",
                        "next": "b2_a02_e16",
                    },
                    {
                        "text": "Desert vigilance catches two clumsy Corrino informants before midnight, yet misses the far subtler lure waiting patiently inside Edric's sealed diplomatic crate.",
                        "next": "b2_a02_e09",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Anchor your sight on the distant 3,500-year horizon to see whether tonight's plot threatens the species.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Peering far beyond Edric's narrow veil, you catch the terrible golden shimmer of the Secher Nbiw—realizing this petty assassination plot is merely the prelude to humanity's deeper test.",
                        "next": "b2_a02_e16",
                    },
                    {
                        "text": "The monstrous price of that distant horizon recoils against your mortal heart, convincing you to hold back from metamorphosis even if it leaves the burden for your unborn children.",
                        "next": "b2_a02_e10",
                    },
                    {
                        "text": "Along the deep current flashes an impossible beacon: the silver eyes of a dead swordmaster standing beside your sister long after your own sight turns to ash.",
                        "next": "b2_a02_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e09",
        "title": "The Gift of Steel Eyes",
        "prose": (
            "\"Never ask what a Bene Tleilax gift costs in Solaris; ask which buried grief inside your own ribs "
            "they measured before carving it.\" "
            "—from The Tleilaxu Ghola Protocols, Qizarate Restricted Index. "
            "Edric presses a brass stud on his tank and a tall man steps calmly out from the velvet curtain: "
            "curling black goat-hair, broad Atreides shoulders, and the unmistakable jawline of Duncan Idaho, "
            "slain twelve years ago shielding your flight from the Sardaukar. Where Duncan's warm dark eyes "
            "once laughed now gleam two faceted balls of silvery Tleilaxu metal. Edric announces his name: Hayt."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Accept Hayt into your personal service openly, daring the conspirators to watch their trap live beside you.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt bows with crisp Zensunni composure as metallic irises dilate in appraisal, accepting the dangerous intimacy of serving an Emperor who already knows he is a weapon.",
                        "next": "b2_a02_e17",
                    },
                    {
                        "text": "Stilgar grips his crysknife hilt in open horror, whispering that Fremen law forbids welcoming corpse-flesh raised in filthy Tleilaxu tanks into the naib's own hall.",
                        "next": "b2_a02_e18",
                    },
                    {
                        "text": "Edric curls smugly inside his orange vapor; accepting the ghola places a trained Mentat observer inside your inner rooms and plants a lethal emotional splinter beside Alia.",
                        "next": "b2_a02_e19",
                    },
                ],
            },
            {
                "text": "Demand Hayt tell the court what hidden murder compulsion the Masters of Tleilax stitched into his nerves.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Without flinching, Hayt answers that a blade does not know the smith's final stroke until the hilt warms in someone's palm, impressing your Mentat mind with brutal honesty.",
                        "next": "b2_a02_e18",
                    },
                    {
                        "text": "Edric shrieks indignation through his tank speaker, calling your blunt interrogation a barbaric insult to a sincere Guild gesture of reconciliation and philosophical fellowship.",
                        "next": "b2_a02_e19",
                    },
                    {
                        "text": "The cold clinical question hurts no one but you: watching Duncan's familiar lips answer with a stranger's serene detachment proves how cruelly the Tleilaxu studied your heart.",
                        "next": "b2_a02_e17",
                    },
                ],
            },
            {
                "text": "Order the ghola quartered under armed Fremen guard until your own physicians examine his artificial eyes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fedaykin escorts guide Hayt toward the guest tower without violence; he goes peacefully, noting that an emperor who inspects his gifts carefully still remembers Caladan's hard lessons.",
                        "next": "b2_a02_e19",
                    },
                    {
                        "text": "Alia steps forward from the side colonnade, her emerald robe flaring as she protests treating Duncan's reborn body like a smuggled Harkonnen lasgun.",
                        "next": "b2_a02_e17",
                    },
                    {
                        "text": "Your physicians find zero transmitters or poison glands inside the steel orbs, leaving you with the unsettling realization that the deadliest mechanism inside Hayt is pure psychology.",
                        "next": "b2_a02_e18",
                    },
                ],
            },
            {
                "text": "[MENTAT] Read Hayt's micro-posture, pulse rhythm, and Zensunni phrasing to isolate his Tleilaxu conditioning seam.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A tiny hesitation behind his jaw whenever someone mentions your father betrays buried cellular memory—proving the real Duncan Idaho sleeps just beneath the Tleilaxu varnish.",
                        "next": "b2_a02_e17",
                    },
                    {
                        "text": "Your rapid Mentat scan meets an equal analytical wall: Hayt's own Mentat discipline catches you measuring him, and he rewards your precision with a cool, challenging nod.",
                        "next": "b2_a02_e19",
                    },
                    {
                        "text": "You isolate the exact paradox planted by the Tleilaxu Masters: they want you to awaken Duncan's old loyalty only at the precise second a hidden trigger turns him deadly.",
                        "next": "b2_a02_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e10",
        "title": "Testing the Dead Swordmaster",
        "prose": (
            "Later that afternoon the Keep's basalt practice hall smells of oiled steel, leather straps, and "
            "cold floor dust. Dismissing your Fedaykin guards, you stand opposite Hayt beside the rack of "
            "blunted Ginaz longswords. Twelve years ago Duncan Idaho taught you how to parry a hunter's lunge "
            "while laughing at your bruised knuckles. Now his reconstructed double studies the blades with "
            "detached Zensunni calm, silver eyes catching the skylight as though weighing an abstract theorem "
            "rather than the ghost of a warrior."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Toss a weighted Ginaz practice blade directly at Hayt's chest without warning and watch his hands.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Before conscious thought can intervene, Hayt's left hand snaps up to catch the balance point in classic Ginaz guard—his silver eyes flashing startled recognition at his own reflex.",
                        "next": "b2_a02_e18",
                    },
                    {
                        "text": "Hayt lets the flat steel clatter harmlessly against his shin rather than catching it, dryly observing that a philosopher refuses to perform parlor tricks for a nostalgic monarch.",
                        "next": "b2_a02_e19",
                    },
                    {
                        "text": "His involuntary half-parry confirms Duncan's lethal speed survives intact, reminding Stilgar from the gallery door that this gentle scholar could cut down three guards in two heartbeats.",
                        "next": "b2_a02_e20",
                    },
                ],
            },
            {
                "text": "Ask Hayt to analyze the tactical flaws in the Fedaykin guard rotation protecting your inner court.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Within minutes Hayt identifies three blind aqueduct shafts and a lax Qizarate courier checkpoint, proving his Mentat utility even while reminding you how easily he reads your fortress.",
                        "next": "b2_a02_e19",
                    },
                    {
                        "text": "Stilgar storms down from the balcony when he hears a Tleilaxu creature critiquing Fremen battle-watch, sparking a bitter rift between old desert pride and imperial security.",
                        "next": "b2_a02_e20",
                    },
                    {
                        "text": "One flaw Hayt deliberately omits from his report—the kitchen service vent—tells you he is already mapping which weaknesses he should disclose and which he must reserve.",
                        "next": "b2_a02_e18",
                    },
                ],
            },
            {
                "text": "Speak softly of Castle Caladan's sea-cliffs and Duke Leto's funeral to test for emotional bleed-through.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "At the sound of Duke Leto's name a sudden muscle spasm crosses Hayt's brow, leaving him momentarily breathless as ghosts of salt spray press against his erased mind.",
                        "next": "b2_a02_e20",
                    },
                    {
                        "text": "Hayt folds his hands inside his sleeves and refuses the bait, stating politely that borrowed grief belongs to the dead man whose cells were harvested, not to him.",
                        "next": "b2_a02_e18",
                    },
                    {
                        "text": "Probing for your old teacher's warmth leaves your own guard dangerously thin; Hayt quietly notes how desperately Muad'Dib misses having one honest friend in his empire.",
                        "next": "b2_a02_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Close the twenty-pace gap in a blur of prana-bindu speed and stop a flat edge beside his throat.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Your Weirding burst halts a millimeter from his pulse; Hayt neither blinks nor flinches, whispering that speed cannot sever the philosophical riddle already standing inside your gates.",
                        "next": "b2_a02_e18",
                    },
                    {
                        "text": "His shoulder rotates a fraction of a second faster than any untrained scholar's should, grazing your sleeve with a reflex counter-lock that proves his body still remembers killing Sardaukar.",
                        "next": "b2_a02_e20",
                    },
                    {
                        "text": "At skin's breadth you smell faint Tleilaxu preservative oil beneath his tunic—and realize you could not force yourself to finish the stroke even if prophecy demanded his blood.",
                        "next": "b2_a02_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e11",
        "title": "The Zensunni Riddle of the Clone",
        "prose": (
            "Water murmurs across carved sandstone troughs in the Keep's inner cloister, an obscene extravagance "
            "by old sietch standards. Hayt sits cross-legged beside the basin, letting cool droplets run across "
            "his bronze knuckles. When you join him, his metallic eyes tilt upward with quiet irony. "
            "\"The Zensunni ask whether a cracked mirror remembers the face it broke upon, Sire,\" he says softly. "
            "\"Tell me: do you watch me for signs of your dead friend, or for the assassin who might finally "
            "release you from godhood?\""
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Answer that an emperor keeps every dangerous tool close until he learns who forged its edge.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt inclines his head in crisp Mentat acknowledgment, granting that your ruthless clarity matches the Tleilaxu game board better than pious court flatteries ever could.",
                        "next": "b2_a02_e19",
                    },
                    {
                        "text": "He smiles thinly at your iron posture, observing that a ruler who treats friendship strictly as weaponry eventually forgets how to lay down the shield even with lovers.",
                        "next": "b2_a02_e20",
                    },
                    {
                        "text": "Alia overhears the cool exchange from the arched doorway and frowns deeply, sensing you are hardening Hayt into a rival mind rather than helping him reclaim a soul.",
                        "next": "b2_a02_e21",
                    },
                ],
            },
            {
                "text": "Admit frankly that godhood is a gilded prison and you crave a mind sharp enough to contradict you.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unexpected candor stills the ripple of Hayt's fingers in the basin; for the first time his Mentat curiosity softens into something resembling genuine human regard.",
                        "next": "b2_a02_e20",
                    },
                    {
                        "text": "Hayt warns you sharply that inviting a Tleilaxu construct to be your confessor is precisely the psychological erosion Scytale wagered on back on Wallach IX.",
                        "next": "b2_a02_e21",
                    },
                    {
                        "text": "Confessing weariness of your own throne rings alarmingly close to a hidden phrase buried in his conditioning, causing his steel lenses to click in sudden, unbidden focus.",
                        "next": "b2_a02_e19",
                    },
                ],
            },
            {
                "text": "Turn the koan back on him and ask why Alia's laughter unsettles his Zensunni detachment.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt pauses two full heartbeats before answering that your sister carries centuries inside a girl's pulse—and that watching her endure such solitude makes even metal eyes ache.",
                        "next": "b2_a02_e21",
                    },
                    {
                        "text": "He bristles politely at the personal probe, reminding you that he is sworn to advise the Emperor on statecraft, not to submit his private sympathies to imperial audit.",
                        "next": "b2_a02_e19",
                    },
                    {
                        "text": "Raising Alia's name inadvertently binds her closer to his thoughts; you realize too late that the conspirators designed Hayt to be irresistible to an isolated pre-born woman.",
                        "next": "b2_a02_e20",
                    },
                ],
            },
            {
                "text": "[MENTAT] Deconstruct the Zensunni paradox step by step to expose the exact Tleilaxu logical bait hidden inside.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You strip the koan down to its behavioral root: its purpose is to force self-doubt upon an oracle until hesitation breaks his timing. Hayt bows low, openly admiring the counter-proof.",
                        "next": "b2_a02_e19",
                    },
                    {
                        "text": "Your relentless logic corners Hayt into conceding a darker corollary: if the Tleilaxu built him to break your certainty, then defeating him logically may trigger an irrational backup plan.",
                        "next": "b2_a02_e21",
                    },
                    {
                        "text": "Watching your two Mentat minds lock like twin gears sparks a strange, quiet truce—both of you now understand that the true battlefield lies inside Hayt's own awakening.",
                        "next": "b2_a02_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e12",
        "title": "The Contraceptive Confession",
        "prose": (
            "Moonlight strips the color from the white columns of the Imperial Gallery as you block Irulan's "
            "path back from the conservatory. Chani's Fremen healer departed an hour ago with grim eyes and "
            "another empty lunar tally. Irulan meets your quiet fury with rigid Corrino poise, her blonde hair "
            "bound in golden filigree, yet her breath catches when you name the exact Bene Gesserit suppression "
            "compound slipped into Chani's food. \"Would you rather she conceive tonight,\" Irulan whispers, "
            "\"or live to see another harvest?\""
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Golden_Path",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Forbid her from ever touching Chani's food again, accepting the fatal timeline rather than her treachery.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan pales as the full weight of Atreides authority descends; she surrenders her hidden keys to the kitchen pantry, leaving Chani free to claim the heir she fiercely desires.",
                        "next": "b2_a02_e20",
                    },
                    {
                        "text": "She obeys your command with biting irony, warning that once Chani conceives and dies in childbed, you will have only your own stubborn pride left to blame.",
                        "next": "b2_a02_e21",
                    },
                    {
                        "text": "Stopping the poison immediately shifts the Wallach IX schedule: Mohiam's agents realize their leverage over your heirless succession is collapsing and move to harsher measures.",
                        "next": "b2_a02_e22",
                    },
                ],
            },
            {
                "text": "Force Irulan to reveal Mohiam's full Wallach IX blueprint in exchange for keeping her crime hidden from Chani.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Terrified of Chani's crysknife more than your throne, Irulan discloses that Edric's tank shields a second physical threat smuggled into Arrakeen's slums—though she swears she knows not its name.",
                        "next": "b2_a02_e21",
                    },
                    {
                        "text": "Irulan trades only safe half-truths about Bene Gesserit breeding anxiety while concealing Scytale's deepest movements, playing for time until Mohiam arrives in orbit.",
                        "next": "b2_a02_e22",
                    },
                    {
                        "text": "Burying Irulan's crime binds you to her secret; if Chani ever discovers you bargained over her womb behind her back, her desert pride will cut deeper than any assassin.",
                        "next": "b2_a02_e20",
                    },
                ],
            },
            {
                "text": "Confess bleakly that you knew of her poison all along because childbirth spells Chani's death.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Horror and sudden pity shatter Irulan's icy mask; realizing you endured her betrayal purely to prolong Chani's life transforms her cold ambition into genuine, aching remorse.",
                        "next": "b2_a02_e22",
                    },
                    {
                        "text": "Irulan recoils from the tragic weight of your oracle sight, whispering that a man who lets his enemy drug his beloved to stave off fate has already surrendered his soul.",
                        "next": "b2_a02_e20",
                    },
                    {
                        "text": "Your confession hands her dangerous psychological insight: now she knows that threatening Chani's survival is the one lever capable of bending Muad'Dib himself.",
                        "next": "b2_a02_e21",
                    },
                ],
            },
            {
                "text": "[VOICE] Tune your whisper to her childhood fear of Reverend Mother Mohiam and extract every courier drop.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Caught off balance by the precision pitch, Irulan spills two secret drops—one inside the Temple plaza, one beside Edric's water-barge—before slamming her teeth shut in trembling fury.",
                        "next": "b2_a02_e20",
                    },
                    {
                        "text": "She throws up a desperate Bene Gesserit counter-cadence and staggers back against a pillar, swearing she will never forgive you for using the Sisterhood's own lash against her mind.",
                        "next": "b2_a02_e22",
                    },
                    {
                        "text": "Between her coerced phrases slips an unguarded truth: Irulan genuinely hates Scytale's plots and wishes she had been allowed to love your house instead of sabotaging it.",
                        "next": "b2_a02_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e13",
        "title": "Chani's Desert Diet and Fury",
        "prose": (
            "Inside the private apartments where red Sietch Tabr rugs soften the cold basalt, Chani sweeps a "
            "porcelain Imperial tureen off the low table. Shards scatter across the woven wool. Her eyes—deep, "
            "unyielding Fremen blue—blaze with a fierce certainty no palace physician can soothe. "
            "\"Palace food makes my blood sluggish, Usul,\" she says, tying a desert kerchief over her dark hair. "
            "\"From tonight I eat only raw desert spice-meal and dried bird-flesh prepared by my own sietch women. "
            "I will give you an heir even if the golden princess chokes on her jealousy.\""
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Embrace her desert resolve and share the bitter Fremen fertility meal beside her tonight.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's fierce anger melts into fierce tenderness as you sit cross-legged on the sietch rug together, reclaiming one luminous night of desert truth before fate closes around your home.",
                        "next": "b2_a02_e21",
                    },
                    {
                        "text": "Even while you hold her close, the heavy spice-meal accelerates the prophetic current behind your eyes—bringing the crimson shadow of the birth-chamber closer with every breath.",
                        "next": "b2_a02_e22",
                    },
                    {
                        "text": "Word of Chani's abrupt rejection of royal kitchens reaches Irulan before dawn, proving the contraceptive shield is broken and forcing the princess toward a desperate reckoning.",
                        "next": "b2_a02_e23",
                    },
                ],
            },
            {
                "text": "Plead with her to delay returning to the harsh spice diet until Edric's shadowy embassy leaves Arrakeen.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sensing genuine anguish beneath your request rather than imperial politics, Chani relents for a single week—buying breathing room to hunt Scytale before pregnancy weakens her strength.",
                        "next": "b2_a02_e22",
                    },
                    {
                        "text": "Chani pulls away sharply, demanding to know since when Usul lets a floating Guild fish dictate when a Fremen woman bears her husband's children.",
                        "next": "b2_a02_e23",
                    },
                    {
                        "text": "Your desperate tone betrays too much; Chani's brow furrows as she realizes your terror is not for the Guild's knives, but for some private doom waiting inside her own body.",
                        "next": "b2_a02_e21",
                    },
                ],
            },
            {
                "text": "Tell her plainly that Irulan has been dosing her meals, and let desert justice guide her response.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani draws her milky crysknife half an inch before mastering her rage, swearing an oath of cold Fremen vigilance rather than giving the Landsraad a royal murder scandal.",
                        "next": "b2_a02_e23",
                    },
                    {
                        "text": "Fury blazes white-hot across the room; only your swift grip on her wrist stops Chani from crossing the gallery to spill Corrino blood before midnight.",
                        "next": "b2_a02_e21",
                    },
                    {
                        "text": "Once the shock settles, Chani asks the one question you dreaded most: how long have you known about the poison, and why did you let Irulan keep breathing?",
                        "next": "b2_a02_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e14",
        "title": "Alia's Adolescent Sanctuary",
        "prose": (
            "\"To worship a girl who remembers ten thousand mothers is to build a cathedral over an active "
            "volcano and marvel at the warmth of the floor.\" "
            "—from Commentary on the Temple of Alia by the Princess Irulan. "
            "Behind triple sound-baffled bronze doors high inside her Temple, Alia casts off her heavy emerald "
            "oracle cloak. Without the chanting priesthood, she is sixteen years old, flushed from fierce "
            "sword-practice, and trembling with an ache no ancient Reverend Mother inside her skull can quiet: "
            "her eyes keep straying toward the courtyard where Hayt walks alone beneath the palms."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Warn Alia sternly that Hayt is a Tleilaxu instrument designed specifically to breach her defenses.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia lifts her chin with fierce intelligence, promising to keep her knife close while quietly studying how Hayt's Zensunni silence cools the noise inside her head.",
                        "next": "b2_a02_e22",
                    },
                    {
                        "text": "Your lecture ignites an explosive adolescent rebellion; Alia accuses you of hoarding Chani's warmth while condemning your sister to eternal marble chastity as a living statue.",
                        "next": "b2_a02_e23",
                    },
                    {
                        "text": "Forbidding Hayt only sharpens his allure—inside Alia's crowded memory, a hundred sensual ancestors laugh softly and whisper that forbidden fruit tastes sharpest before a storm.",
                        "next": "b2_a02_e24",
                    },
                ],
            },
            {
                "text": "Encourage Alia to seek honest companionship with Hayt so long as she never drinks excessive spice alone.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gratitude softens Alia's fierce posture; trusting her judgment strengthens her fragile ego-anchor against the ancestral swarm far better than gilded temple locks ever could.",
                        "next": "b2_a02_e23",
                    },
                    {
                        "text": "Even as she nods eagerly, Alia hides a silver canister of concentrated melange essence behind her mirror—determined to pierce Edric's fog on her own terms tonight.",
                        "next": "b2_a02_e24",
                    },
                    {
                        "text": "Allowing them close plays straight into Scytale's subtle psychological map, yet also plants the unexpected human love that may someday shatter Hayt's Tleilaxu chains.",
                        "next": "b2_a02_e22",
                    },
                ],
            },
            {
                "text": "Offer to share an evening of prana-bindu combat drills with her so she vents her fire without melange.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sweat, bruised wrists, and sharp sibling laughter banish the oppressive temple incense for an hour, grounding Alia back inside her own living sixteen-year-old skin.",
                        "next": "b2_a02_e24",
                    },
                    {
                        "text": "Her strikes come dangerously fast and reckless, pushing far past safe sparring speed until you glimpse the savage fury simmering beneath her composed saintly smile.",
                        "next": "b2_a02_e22",
                    },
                    {
                        "text": "Exhausted on the mat afterward, Alia lets slip that Hayt already spoke to her at dusk—asking gentle questions about your blindness to the coming week.",
                        "next": "b2_a02_e23",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Teach Alia the iron gate-breathing that locks predatory ancestral personas behind sealed inner stone.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Breathing in precise unison, you help Alia erect a quiet mental citadel around her own young voice, buying her years of resilience against the dark murmur beneath her blood.",
                        "next": "b2_a02_e22",
                    },
                    {
                        "text": "The drill nearly works until a booming, mocking baritone rattles the outer gate of her trance—reminding both of you that Grandfather Vladimir's shadow never sleeps for long.",
                        "next": "b2_a02_e24",
                    },
                    {
                        "text": "Through the resonant link you glimpse Alia's secret longing: she does not merely desire Hayt, she hopes his steel eyes will see the lonely girl no worshipper ever notices.",
                        "next": "b2_a02_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e15",
        "title": "Scytale's Shifting Shadow in the Bazaar",
        "prose": (
            "Before dawn a dusty Fedaykin night-scout kneels in your shadow-alcove with two confiscated items: "
            "a strip of dyed Fremen mourning cloth and a forged water-counter bearing an obsolete Sietch Tabr "
            "stamp. Down in Arrakeen's crowded Old Quarter, an agile stranger who changed stature twice between "
            "alleyways has been questioning embittered Jihad veterans—men blinded on distant water-worlds who "
            "curse the marble Keep. Scytale is no longer merely watching your court; he is shopping for a "
            "disaffected Fremen face."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Send Stilgar's plain-clothes desert veterans into the Old Quarter to warn old comrades without mass arrests.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Old sietch loyalties reawaken in the mud-brick alleys; two veterans quietly reveal that a Tleilaxu buyer asked directions to Otheym's crumbling house beside the southern cistern.",
                        "next": "b2_a02_e23",
                    },
                    {
                        "text": "Stilgar's scouts find only cold ashes and closed shutters—too many scarred Fedaykin resent how Imperial priests grew rich while their own brothers bled across sixty billion graves.",
                        "next": "b2_a02_e24",
                    },
                    {
                        "text": "Scytale spots Stilgar's unmistakable desert stride from a rooftop loom and slips away smiling, delighted to learn how thinly stretched your grassroots intelligence has grown.",
                        "next": "b2_a02_e17",
                    },
                ],
            },
            {
                "text": "Order Qizarate marshals to lock down the spice bazaar and inspect every off-world face with truth-lamps.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Heavy temple patrols flush two minor smuggling rings and force Scytale off the main plazas, buying twenty-four hours of disruption before his next hidden rendezvous.",
                        "next": "b2_a02_e24",
                    },
                    {
                        "text": "Brutal Qizarate sweeps smash merchant stalls and humiliate proud desert elders, pouring fresh oil onto the exact veteran resentment Scytale came to harvest.",
                        "next": "b2_a02_e17",
                    },
                    {
                        "text": "A Face Dancer wears a Qizarate marshal's brass collar as easily as a beggar's rags; your own dragnet accidentally gives Scytale a fresh uniform and security clearance.",
                        "next": "b2_a02_e23",
                    },
                ],
            },
            {
                "text": "Trace the forged water-counter's dye chemistry back to the spice-merchant guilds financing rebel talk.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The indigo pigment matches ink used inside Korba's own pilgrimage ministry, exposing an alarming bridge between ambitious Qizarate clerks and Scytale's slum agents.",
                        "next": "b2_a02_e17",
                    },
                    {
                        "text": "Following the financial trail burns precious daylight through crooked CHOAM shell ledgers while the real Face Dancer quietly secures a deadly weapon beyond the city wall.",
                        "next": "b2_a02_e23",
                    },
                    {
                        "text": "Your analysts realize the forged counter was left behind on purpose—a breadcrumb meant to draw your gaze toward the merchants while Scytale approaches your old friend Otheym.",
                        "next": "b2_a02_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e16",
        "title": "Edric's Audacious Bargain",
        "prose": (
            "Near midnight Edric requests a private audience in the darkened colonnade, floating upside-down "
            "inside his amber cloud like an embryonic god. The Navigator's vocoder purrs softly as he drops "
            "diplomatic pretense: the Spacing Guild cares nothing for Mohiam's breeding charts or Scytale's "
            "philosophical cruelty. Grant the Guild a lawful license to transplant sandworms onto a single "
            "secret desert planet beyond Arrakis, Edric murmurs, and he will lift his prescient veil tonight "
            "and hand you the other conspirators bound in silk."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Reject the bribe coldly and remind Edric that you can still destroy all Arrakeen melange with one word.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Edric recoils backward through the orange mist, webbed fingers spasming as the old terror of total spice extinction reminds him why the Guild knelt to Muad'Dib at the Shield Wall.",
                        "next": "b2_a02_e24",
                    },
                    {
                        "text": "Your absolute refusal locks Edric permanently into Mohiam and Scytale's orbit; convinced he cannot bargain with a living storm, he resolves to see your empire shattered instead.",
                        "next": "b2_a02_e17",
                    },
                    {
                        "text": "Threatening to poison Shai-Hulud leaves a bitter taste on your own tongue: wielding the Water of Death against the desert proves how far Emperor Paul has drifted from Usul.",
                        "next": "b2_a02_e18",
                    },
                ],
            },
            {
                "text": "String Edric along with conditional survey treaties to widen the crack between the Guild and Wallach IX.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Greed flickers behind Edric's featureless black eyes; before leaving the colonnade he lets slip that Reverend Mother Mohiam has already boarded an unauthorized highliner bound for Dune.",
                        "next": "b2_a02_e17",
                    },
                    {
                        "text": "Edric laughs softly through his metallic grille, smelling the stalling tactic instantly and warning that your delay merely costs you the narrow window to save Chani.",
                        "next": "b2_a02_e18",
                    },
                    {
                        "text": "Word of secret Guild negotiations leaks to Irulan's spies within hours, convincing the princess that her fellow conspirators are already preparing to sell her out to save their spice.",
                        "next": "b2_a02_e24",
                    },
                ],
            },
            {
                "text": "Ask Edric whether his own cloudy visions truly show a surviving Guild once your throne falls.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silence freezes inside the tank for ten long seconds; Edric's tiny fins tremble as he confronts the truth that chaos after Muad'Dib's death could starve every Navigator alive.",
                        "next": "b2_a02_e18",
                    },
                    {
                        "text": "Edric snaps back that any blind chance beyond your suffocating monopoly is preferable to watching humanity wither inside an Atreides cage for eternity.",
                        "next": "b2_a02_e24",
                    },
                    {
                        "text": "Your chilling rhetorical question plants deep panic inside the Navigator's mind, making him reckless enough to overlook Scytale's darker nuclear contingency in the slums.",
                        "next": "b2_a02_e17",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch your command through his tank's resonator grille so Edric involuntarily blurts Scytale's rendezvous hour.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "The acoustic harmonic vibrates across the plaz wall straight into his fluid-soaked inner ear; before he can seal the vocoder, he gasps out 'third moonrise—the old beggar's well.'",
                        "next": "b2_a02_e24",
                    },
                    {
                        "text": "Edric violently vents his intake valve in screeching static to drown your pitch, slamming his carriage into reverse while raging that Muad'Dib broke diplomatic sanctuary.",
                        "next": "b2_a02_e18",
                    },
                    {
                        "text": "Though the Voice wrenches a location from his throat, the Guild Steersman guarding the outer hall records the attack—giving the Landsraad fresh proof of your terrifying mental coercion.",
                        "next": "b2_a02_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e17",
        "title": "The Mentat's Double Ledger",
        "prose": (
            "Before the Council of Ministers convenes, Hayt lays two slate-gray ledger cylinders across your "
            "obsidian map table. His steel eyes sweep the room once, taking in Stilgar's simmering distrust "
            "and Korba's absent velvet chair. In crisp, unemotional Mentat cadence, the ghola traces three "
            "million Solaris skimmed from Qizarate pilgrimage tithes into an off-book cargo account at Arrakeen's "
            "freight docks—an account whose weight-manifest matches a prohibited military device smuggled "
            "off Ix and buried somewhere inside the southern slums."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Follow Hayt's freight trail immediately toward the southern slums before the hidden weapon moves.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar salutes grudgingly as you turn directly toward Arrakeen's impoverished veteran quarter, choosing swift desert reconnaissance over another week of stagnant palace committee debates.",
                        "next": "b2_a03_e01",
                    },
                    {
                        "text": "Hayt cautions quietly that walking straight into an unmapped slum trap may fulfill the very sequence Scytale budgeted for when he left those freight receipts unburned.",
                        "next": "b2_a07_e01",
                    },
                    {
                        "text": "Racing after the smuggled device leaves Korba's priests unchallenged inside the Ministry, forcing you to sharpen your inner disciplines before the Qizarate turns openly hostile.",
                        "next": "b2_a10_e01",
                    },
                ],
            },
            {
                "text": "Challenge Hayt on why a Tleilaxu-built Mentat would hand you evidence implicating his own sponsors.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt answers evenly that loyalty to truth precedes loyalty to any maker, opening a razor-edged philosophical contest between you that begins cracking his Tleilaxu conditioning from within.",
                        "next": "b2_a07_e01",
                    },
                    {
                        "text": "Questioning his report in front of Stilgar freezes Hayt into cool professional reserve, reminding both men that trust inside an empire of spies is always conditional.",
                        "next": "b2_a10_e01",
                    },
                    {
                        "text": "Hayt lifts one eyebrow and replies that if he truly wanted you dead in the slums, he would have buried the freight manifest rather than placing it under your lamp.",
                        "next": "b2_a03_e01",
                    },
                ],
            },
            {
                "text": "Summon Korba's auditors under seal so the Qizarate answers for every missing gram of melange.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your surprise audit sends tremors straight through the Qizarate hierarchy, forcing ambitious priests to reveal how deeply outside conspirators have penetrated your holy bureaucracy.",
                        "next": "b2_a10_e01",
                    },
                    {
                        "text": "Korba buries your inspectors beneath ten thousand pious petitions and sacred charters, stalling the palace inquiry while Scytale's couriers finish assembling their weapon down in the Old Quarter.",
                        "next": "b2_a03_e01",
                    },
                    {
                        "text": "Watching you dismantle priestly corruption without rage draws a rare flicker of admiration across Hayt's silver eyes, deepening the Zensunni bond forming beside your council table.",
                        "next": "b2_a07_e01",
                    },
                ],
            },
            {
                "text": "[MENTAT] Recompute the cargo density ratios against Ixian forbidden ordnance to identify the exact weapon type.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Mass, lead shielding, and thermal signature converge on one terrifying word: a Stone Burner—an atomic J-ray device capable of blinding every unprotected eye for a mile around.",
                        "next": "b2_a03_e01",
                    },
                    {
                        "text": "Even with the terrifying deduction confirmed, you realize the conspiracy chose a blinding weapon specifically to invoke ancient Fremen law condemning the eyeless to the deep desert.",
                        "next": "b2_a10_e01",
                    },
                    {
                        "text": "Hayt watches your jaw tighten as the calculation completes and whispers softly that only a man already rehearsing darkness could name that device without flinching.",
                        "next": "b2_a07_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e18",
        "title": "Irulan's Ultimatum of Blood",
        "prose": (
            "\"Deny a princess her throne and she will endure in silence; deny her the future inside her womb "
            "and she will tear down the sky to plant a single seed.\" "
            "—from Secret Chronicles of the Golden Lion Throne. "
            "Late night finds Irulan waiting uninvited inside your darkened study, her white gown luminous "
            "in the starlight pouring through the slit windows. She does not pretend innocence now. "
            "With Mohiam's shuttle nearing orbit and her contraceptive plot exposed, she lays down one stark "
            "ultimatum: give her a lawful child of your body, or stand aside while she takes a secret consort."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Golden_Path",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Tell her she may take discreet lovers if she wishes, but never dare pass another man's child as Atreides.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your chillingly calm boundary strips away every Bene Gesserit illusion; Irulan bows her head in cold defeat, knowing any bastard heir would cost her life before the Landsraad.",
                        "next": "b2_a07_e02",
                    },
                    {
                        "text": "Humiliation flashes crimson across her cheeks as she vows that House Corrino will outlast your desert fanaticism, storming out toward Edric's guest wing before dawn.",
                        "next": "b2_a03_e02",
                    },
                    {
                        "text": "Even while you refuse her bed, the stark mercy of letting her live unpunished plants a quiet rift between Irulan and Mohiam's ruthless genetic agenda.",
                        "next": "b2_a10_e02",
                    },
                ],
            },
            {
                "text": "Refuse her ultimatum outright and place her eastern wing under discreet Fedaykin observation.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silent desert guards take their posts outside her garden arches by sunrise, severing her direct link to Wallach IX couriers just as the slum conspiracy approaches ignition.",
                        "next": "b2_a03_e02",
                    },
                    {
                        "text": "Confining Shaddam's daughter sharpens whispers across the Great Houses that Muad'Dib's throne is cracking from within, forcing you to govern by stricter discipline and sharper presence.",
                        "next": "b2_a10_e02",
                    },
                    {
                        "text": "Locked inside her gilded library, Irulan turns her bitter attention toward Alia and Hayt, documenting their forbidden closeness with venomous literary precision.",
                        "next": "b2_a07_e02",
                    },
                ],
            },
            {
                "text": "Ask her plainly whether she wants an Atreides child for Mohiam's breeding register or for her own lonely heart.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears catch the starlight on Irulan's lashes before she can summon Sisterhood control; she admits she dreads Scytale's cruelty far more than she covets your crown.",
                        "next": "b2_a10_e02",
                    },
                    {
                        "text": "She hardens her chin and refuses to dissect her heart for a man who gives all his devotion to a Fremen concubine, turning back toward the dark hallway without yielding.",
                        "next": "b2_a07_e02",
                    },
                    {
                        "text": "That single vulnerable instant breaks her allegiance to the cabal—on her way out she leaves a folded slum street-map beside your lamp pointing toward a singing Tleilaxu dwarf.",
                        "next": "b2_a03_e02",
                    },
                ],
            },
            {
                "text": "[VOICE] Bind her with a low, hypnotic cadence to swear she will never harm Chani's unborn children.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The resonance sinks straight past her pride into her deepest maternal instinct; trembling, Irulan whispers a solemn oath that will one day make her the fiercest guardian of your twins.",
                        "next": "b2_a10_e02",
                    },
                    {
                        "text": "Irulan staggers against the desk, gasping through clenched teeth that binding her with Bene Gesserit sorcery proves you are no better than the Reverend Mothers you despise.",
                        "next": "b2_a07_e02",
                    },
                    {
                        "text": "As the vocal hold fades, she looks up with haunted clarity and warns you softly that Scytale no longer consults her—meaning the final strike in Arrakeen has already begun.",
                        "next": "b2_a03_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e19",
        "title": "Alia's Vision in the Melange Smoke",
        "prose": (
            "Dense cinnamon smoke coils across the bronze mosaic floor of Alia's inner altar, thicker than any "
            "healthy reverie allows. When you burst past the startled acolytes, your sister kneels gripping the "
            "brazier rim with blistered palms, eyes wide and unseeing inside the orange haze. "
            "\"Paul!\" she gasps, her voice splitting between a sixteen-year-old girl and a choir of drowned "
            "matriarchs. \"Edric's fog tore open! I saw white fire eating two sockets—and Hayt holding a knife "
            "wet with our blood!\""
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Snuff the spice brazier immediately and pull Alia out into the clean desert night air.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold night wind clears the narcotic fumes from her lungs; Alia clings to your sleeve shivering, vowing to fight the rising ancestral tide beside Hayt rather than drowning in melange.",
                        "next": "b2_a07_e03",
                    },
                    {
                        "text": "Alia pushes your arms away once her breath returns, angry that you broke the vision just as she was about to read the face of the traitor lighting that white fire.",
                        "next": "b2_a03_e03",
                    },
                    {
                        "text": "Snuffing the coals spares her mind tonight, yet the lingering terror in her eyes confirms that both Atreides oracles now feel the trap snapping shut around Arrakeen.",
                        "next": "b2_a10_e03",
                    },
                ],
            },
            {
                "text": "Press her urgently to describe the street and the faces she glimpsed beneath the blinding white flash.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through chattering teeth Alia names a cracked mud-brick courtyard, a weeping blind boy remembering ocean waves, and a small mocking figure humming an eerie tune.",
                        "next": "b2_a03_e03",
                    },
                    {
                        "text": "Forcing her deeper into the trance lets a dozen impatient ancestral voices flood her throat at once, leaving her sobbing in feverish disarray until Hayt arrives to steady her.",
                        "next": "b2_a07_e03",
                    },
                    {
                        "text": "The fragments she gasps out align with your darkest dread: losing physical eyes may be the only price that lets you keep steering the Golden Path past Edric's shield.",
                        "next": "b2_a10_e03",
                    },
                ],
            },
            {
                "text": "Summon Hayt into the sanctum to witness her prophecy and watch how his steel eyes react.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "At the mention of a bloody blade in his own hand, Hayt drops quietly to one knee beside Alia, swearing he would shatter his own wrist before harming Atreides blood.",
                        "next": "b2_a07_e03",
                    },
                    {
                        "text": "Hayt's calm presence steadies Alia far faster than your own voice, triggering a sharp stab of brotherly unease as you watch Tleilaxu craftsmanship soothe her trembling soul.",
                        "next": "b2_a10_e03",
                    },
                    {
                        "text": "Studying Alia's frantic phrases with crisp Mentat focus, Hayt identifies the humming dwarf she described as a known Tleilaxu conditioning master—Bijaz—operating somewhere in Arrakeen.",
                        "next": "b2_a03_e03",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Merge your spice-trance briefly with Alia's raw flash to stabilize the fractured fork in time.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your twin Atreides visions lock like crossed lenses, burning cleanly through Edric's static for three blinding seconds to reveal both the Stone Burner's scorched floor and a hidden survival path.",
                        "next": "b2_a10_e03",
                    },
                    {
                        "text": "The joint current lashes back with ferocious psychic heat, flinging both of you across the mosaic tiles while Alia's inner ancestors shriek against the scorching glare of the Golden Path.",
                        "next": "b2_a07_e03",
                    },
                    {
                        "text": "Inside the merged vision you glimpse an agonizing choice ahead: entering Otheym's alley means losing your sight, yet staying safe inside the Keep destroys Chani and your unborn heirs.",
                        "next": "b2_a03_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e20",
        "title": "The Face Dancer's Stolen Uniform",
        "prose": (
            "Torchlight flickers across wet stone inside the aqueduct maintenance vault beneath the Keep's "
            "southern bastion. Two grim Fedaykin sergeants lift a rough canvas tarp to reveal a young "
            "household dispatch-rider—neck broken cleanly with a single expert twist, stripped of his crimson "
            "Atreides tunic and voice-seal ring. Beside his cold fingers lies a discarded flake of gray "
            "Guild scribe's wool. Scytale has shed his ambassadorial disguise and stepped straight inside "
            "your domestic perimeter wearing a trusted servant's face."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Seal the aqueduct grates silently and feed false travel orders to every crimson-liveried runner.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your covert counter-trap draws the impostor into delivering a poisoned message drop near the Old Quarter gate, confirming Scytale is baiting you out toward Otheym's district.",
                        "next": "b2_a03_e04",
                    },
                    {
                        "text": "Scytale's uncanny mimicry slips past two silent checkpoints before your sergeants realize he already abandoned the crimson tunic for a blind pilgrim's shawl.",
                        "next": "b2_a10_e04",
                    },
                    {
                        "text": "Hayt helps you cross-check the courier's delivery schedule, quietly pointing out that Scytale sought access to Alia's private garden gate rather than your throne room.",
                        "next": "b2_a07_e04",
                    },
                ],
            },
            {
                "text": "Order an immediate blood-oath challenge across every inner palace post using private Sietch Tabr passwords.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Old Chakobsa call-and-response codes instantly expose every off-world accent inside the Keep, driving Scytale out over the lower canal wall before he can approach Chani.",
                        "next": "b2_a10_e04",
                    },
                    {
                        "text": "Paranoia ripples like brushfire through the corridors as proud Fedaykin draw blades on bewildered off-world clerks, making the Keep feel less like a home than a besieged bunker.",
                        "next": "b2_a03_e04",
                    },
                    {
                        "text": "Hayt stands peacefully through the password sweep with hands open, remarking dryly that a Face Dancer fears genuine memory most because he can borrow faces but never lives.",
                        "next": "b2_a07_e04",
                    },
                ],
            },
            {
                "text": "Place Hayt at Alia's door as her sworn shadow while you take Fedaykin trackers down the drainage tunnel.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Entrusting your sister's safety to the ghola shocks Stilgar yet ignites fierce, protective focus inside Hayt—awakening Duncan Idaho's ancient oath of service across the threshold.",
                        "next": "b2_a07_e04",
                    },
                    {
                        "text": "Down the slick aqueduct tunnel your trackers recover a Tleilaxu scent-capsule leading straight into the crowded mud-brick maze where Otheym's dying house waits.",
                        "next": "b2_a03_e04",
                    },
                    {
                        "text": "Separating your strongest protectors stretches your inner circle thin, forcing you to sharpen every combat and vocal reflex for the dark hours ahead.",
                        "next": "b2_a10_e04",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Inspect the courier's broken neck and sprint the dark aqueduct barefoot to overtake the fleeing mimic.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Moving like desert wind through pitch-black stone, you clip a fleeing figure's shoulder at the culvert mouth—tearing away a silk pouch holding Otheym's forged seal before Scytale dives into the canal.",
                        "next": "b2_a03_e04",
                    },
                    {
                        "text": "In the blind darkness of the sluice you learn how effortlessly your ears and prana-bindu balance navigate without sight, unknowingly rehearsing the eyeless trials soon to come.",
                        "next": "b2_a10_e04",
                    },
                    {
                        "text": "You return breathless with damp mud on your boots to find Hayt waiting calmly by the stairs, deducing from your torn quarry-cloth that Scytale already wears a Fremen woman's face.",
                        "next": "b2_a07_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e21",
        "title": "Whispered Token from Old Otheym",
        "prose": (
            "As morning mist burns off the pilgrim plaza, a gaunt, one-armed Fedaykin veteran pushes past your "
            "ceremonial lancers and presses a smooth olive-wood water ring into your palm. You recognize the "
            "notched desert carving instantly: it belongs to Otheym, who fought beside you through the sandstorm "
            "at the Shield Wall and now lies rotting from an off-world plague in Arrakeen's Old Quarter. "
            "The runner breathes four cracked words before slipping back into the crowd: \"Treason wears "
            "Fremen robes. Come alone.\""
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Honor Otheym's water-debt personally and prepare to walk into the Old Quarter with minimal escort.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar bows deeply at the sight of the olive-wood token, acknowledging that Muad'Dib cannot refuse a dying Fedaykin's summons even when every instinct screams of an ambush.",
                        "next": "b2_a03_e05",
                    },
                    {
                        "text": "Your ministers protest wildly against risking the Emperor in plague-ridden slums, yet your quiet certainty silences their courtly terror as you strap on a worn desert stillsuit.",
                        "next": "b2_a10_e05",
                    },
                    {
                        "text": "Before you step through the postern gate, Hayt asks to walk behind you—his metallic eyes narrowing with strange foreboding at the smell of Tleilaxu wax clinging to the wood.",
                        "next": "b2_a07_e05",
                    },
                ],
            },
            {
                "text": "Send Stilgar's silent advance scouts to encircle Otheym's alley before you cross the threshold.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar deploys roof-watchers across the mud-brick quarter without sounding trumpets, spotting a strange veiled woman resembling Otheym's daughter Lichna slipping through the rear courtyard.",
                        "next": "b2_a03_e05",
                    },
                    {
                        "text": "Heavy scout movement alerts the nervous rebel cell inside the tenements, prompting them to bury their hidden J-ray trigger deeper beneath the clay floor before dusk.",
                        "next": "b2_a10_e05",
                    },
                    {
                        "text": "Waiting for reconnaissance reports gives you one quiet hour with Hayt and Alia, where Zensunni discipline sharpens your composure before the slum descent.",
                        "next": "b2_a07_e05",
                    },
                ],
            },
            {
                "text": "Have Otheym's message inspected by Hayt for Tleilaxu phrasing before committing your life to the alley.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt turns the olive-wood token under the lamplight and confirms Otheym's genuine palm-oil, yet warns that the conspirators expect your desert honor to walk straight into their crucible.",
                        "next": "b2_a07_e05",
                    },
                    {
                        "text": "Stilgar bristles at seeing a ghola judge a Fedaykin comrade's blood-token, reminding you sharply that hesitation breaks desert brotherhood faster than enemy blades.",
                        "next": "b2_a03_e05",
                    },
                    {
                        "text": "Examining the token carefully alerts you to a deeper spiritual test waiting behind Otheym's wall: what survives of Muad'Dib when both eyes and throne are stripped away.",
                        "next": "b2_a10_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e22",
        "title": "Hayt and Alia Beneath the Palms",
        "prose": (
            "From the shadowed upper balcony you look down upon the palace water-courtyard, where twenty "
            "imported Caladan date-palms drink enough precious moisture to sustain a hundred desert villagers. "
            "Below, Alia sways suddenly against a carved limestone bench as an unseen gust of ancestral noise "
            "assails her mind. Before she can fall, Hayt steps smoothly beside her, steadying her elbows with "
            "unhurried gentleness. Alia leans her forehead briefly against his Zensunni wool shoulder, and "
            "for one heart-stopping second the ghola's metallic gaze holds pure, unconditioned tenderness."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Step back quietly into the shadows and allow your sister one unguarded moment of human warmth.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Choosing mercy over suspicion lets a genuine, fierce bond take root between Alia and Hayt—the one unpredictable human chord the cold calculators of Tleilax never understood.",
                        "next": "b2_a07_e06",
                    },
                    {
                        "text": "Walking away leaves a cold knot in your belly, knowing Scytale wagered everything on using your sister's awakened heart as a lever against your household.",
                        "next": "b2_a03_e06",
                    },
                    {
                        "text": "Yet Hayt glances up once toward the empty balustrade, sensing you watched and chose trust—a silent wager that begins rewriting his purpose inside the Keep.",
                        "next": "b2_a10_e06",
                    },
                ],
            },
            {
                "text": "Descend the stone stair and interrupt them with crisp council orders separating their duties.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt withdraws immediately with formal Mentat discipline, while Alia turns blazing emerald eyes upon you—warning that policing her solitude will only drive her deeper into spice trances.",
                        "next": "b2_a07_e06",
                    },
                    {
                        "text": "Dispatching Hayt to audit the city cistern guards keeps him clear of Alia's temple tonight, though it draws both of you closer to the explosive plot ticking in the Old Quarter.",
                        "next": "b2_a03_e06",
                    },
                    {
                        "text": "Standing stiffly beside the splashing water-basins, you realize how harshly Imperial vigilance turns even love into a battlefield requiring constant inner command.",
                        "next": "b2_a10_e06",
                    },
                ],
            },
            {
                "text": "Join them beneath the palms and ask Hayt openly whether a ghola can choose whom he loves.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt meets your gaze without shame and replies that if he can suffer a choice his makers forbade, then he is already becoming more human than the Masters of Tleilax believe.",
                        "next": "b2_a07_e06",
                    },
                    {
                        "text": "Alia flushes fiercely yet stands her ground beside him, thanking you quietly for treating their bond with philosophical honesty instead of imperial paranoia.",
                        "next": "b2_a10_e06",
                    },
                    {
                        "text": "As the three of you talk beneath the cooling fronds, a distant drumbeat sounds from the Old Quarter wall—signaling that the city's unrest will not wait for palace philosophy.",
                        "next": "b2_a03_e06",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the fragile golden thread linking Alia's pulse to Hayt's awakened memory across future years.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.13,
                "reactions": [
                    {
                        "text": "Through the thinning haze you glimpse Hayt weeping real tears with Duncan Idaho's restored soul, standing steadfast beside your house long after you walk eyeless into the deep erg.",
                        "next": "b2_a07_e06",
                    },
                    {
                        "text": "Beside that bright strand coils a darker shadow: should Alia fall to her inner ancestors years hence, even Duncan's restored sword will bleed trying to save her.",
                        "next": "b2_a10_e06",
                    },
                    {
                        "text": "The glimpse steadies your resolve for the immediate ambush in Arrakeen's slums—confirming that whatever traps await tomorrow, Hayt's true awakening is worth the terrible gamble.",
                        "next": "b2_a03_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e23",
        "title": "Mohiam's Sealed Directive from Wallach IX",
        "prose": (
            "Your palace cryptographers lay a cracked Bene Gesserit micro-cylinder across the brass reader, "
            "confiscated from a diplomatic spice-crate bound for Irulan's private parlor. The stark black-and-white "
            "glyphs bear Reverend Mother Gaius Helen Mohiam's unmistakable hand: defying your Imperial interdict, "
            "the old Truthsayer has already reached Arrakis orbit aboard a Guild Heighliner. Her directive "
            "chills the room—should Muad'Dib fall in Arrakeen, the Sisterhood demands Atreides seed salvaged "
            "at any moral price, even by pairing brother with sister."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Order Fedaykin orbital cutters to intercept Mohiam's shuttle and haul the old crone down in irons.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your swift military order cages the Sisterhood's grand schemer inside your own dungeon cells, stripping the Wallach IX cabal of its sharpest voice just as the crisis peaks.",
                        "next": "b2_a10_e07",
                    },
                    {
                        "text": "Arresting the Emperor's former Truthsayer triggers furious Bene Gesserit protests across fifty worlds, while Scytale smiles in the slums knowing Mohiam's capture leaves him total command.",
                        "next": "b2_a03_e07",
                    },
                    {
                        "text": "Learning Mohiam's obscene breeding scheme hardens Alia's contempt for the Sisterhood, driving your sister deeper toward Hayt's quiet defiance beneath her temple roof.",
                        "next": "b2_a07_e07",
                    },
                ],
            },
            {
                "text": "Place the decoded cylinder directly before Irulan and demand she renounce Wallach IX forever.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Revulsion drains the blood from Irulan's lips as she reads Mohiam's grotesque contingency; tearing the script film in two, she quietly swears to warn you if the cabal moves tonight.",
                        "next": "b2_a07_e07",
                    },
                    {
                        "text": "Irulan stares grimly at the cipher and whispers that Mohiam's desperation proves the Sisterhood fears your empire's collapse even more than they fear your living power.",
                        "next": "b2_a10_e07",
                    },
                    {
                        "text": "Confronting Irulan buys her shaken honesty: she confirms Mohiam never approved of nuclear weapons in Arrakeen, meaning Scytale and Edric have gone rogue inside the city.",
                        "next": "b2_a03_e07",
                    },
                ],
            },
            {
                "text": "Forward a sealed copy to Lady Jessica on Caladan so she sees what her old teacher has become.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Though Caladan lies light-years away, sending the evidence preserves the moral record of House Atreides and reminds you that Jessica broke the Sisterhood's breeding cage out of love.",
                        "next": "b2_a07_e07",
                    },
                    {
                        "text": "Looking backward to Caladan cannot shield tonight's streets; before the courier shuttle clears orbit, urgent alarms sound from your Fremen watchers patrolling Otheym's slum quarter.",
                        "next": "b2_a03_e07",
                    },
                    {
                        "text": "Sharing the burden with your mother steadies your inner resolve, preparing your mind for the severe tests of Voice, Mentat craft, and blind navigation gathering at your gates.",
                        "next": "b2_a10_e07",
                    },
                ],
            },
            {
                "text": "[VOICE] Broadcast a single unencrypted Imperial summons to the Heighliner commanding Mohiam to land alone and unarmed.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Even filtered across orbital comms, your calibrated pitch cracks the Guild Steersman's nerve; Mohiam's shuttle touches down under Atreides guns within the hour, her arrogance stripped bare.",
                        "next": "b2_a10_e07",
                    },
                    {
                        "text": "Mohiam obeys with icy fury, stepping onto Arrakeen tarmac only to hiss that silencing the Sisterhood will not stop the Tleilaxu fuse already burning inside your city.",
                        "next": "b2_a03_e07",
                    },
                    {
                        "text": "Hearing you humble the dreaded Reverend Mother from orbit sends an electric tremor through Alia's Temple—reminding your sister how frighteningly potent the Atreides Voice has become.",
                        "next": "b2_a07_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a02_e24",
        "title": "The Threshold of the Blind Hour",
        "prose": (
            "\"Every conspiracy imagines it builds a cage around the lion, never noticing that the lion has "
            "already chosen which bar to break—and which scar to carry out through the gap.\" "
            "—from Muad'Dib's Private Meditations, Qizarate Restricted Vault. "
            "Midnight cools the colossal basalt terraces of Arrakeen. Below, Edric's amber tank hums in "
            "guarded isolation, Hayt paces softly beside the palms, Irulan keeps sleepless watch in her "
            "conservatory, and Alia's bronze temple bells toll across the sleeping erg. Every snare woven "
            "on Wallach IX has drawn taut; only your next step decides where the storm breaks."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Strap on your desert stillsuit and descend into Arrakeen's slums to confront Otheym's warning directly.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Leaving imperial robes on the basalt rail, you walk down into the dusty mud-brick alleys as Usul once more—stepping willingly toward the blinding fire waiting inside Otheym's house.",
                        "next": "b2_a03_e08",
                    },
                    {
                        "text": "As you pass the lower postern gate, Hayt falls silently into stride ten paces behind you, sworn to answer Scytale's hidden trap with both Zensunni clarity and forgotten steel.",
                        "next": "b2_a07_e08",
                    },
                    {
                        "text": "The desert wind bites sharply across your cheek, sharpening every non-visual sense for the dark crucible where an oracle must prove himself without physical eyes.",
                        "next": "b2_a10_e08",
                    },
                ],
            },
            {
                "text": "Walk first into Alia's Temple alongside Hayt to confront the ancestral storm before leaving the Keep.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Crossing the incense-heavy nave together welds an unexpected triangular alliance between brother, sister, and Mentat-ghola—preparing Alia's mind for the brutal trials about to strike.",
                        "next": "b2_a07_e08",
                    },
                    {
                        "text": "While you steady Alia's trembling trances beneath the bronze arches, urgent drums erupt along the southern slums, warning that Scytale's hidden weapon has moved closer to ignition.",
                        "next": "b2_a03_e08",
                    },
                    {
                        "text": "The midnight vigil tests every discipline you possess—Voice, Other Memory, and Mentat calm—forging the inner steel you will need once Edric's fog finally shatters.",
                        "next": "b2_a10_e08",
                    },
                ],
            },
            {
                "text": "Enter silent Mentat-prescient stillness on the parapet and drill every faculty for governing in darkness.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Closing your eyes deliberately against the twin moons, you trace sound, wind-pressure, and vocal resonance across the Keep—entering the crucible of the blind oracle by sovereign choice.",
                        "next": "b2_a10_e08",
                    },
                    {
                        "text": "From the quiet terrace you hear Hayt's rhythmic breathing down in the garden and realize his unbreakable Zensunni riddle will be your sharpest mirror through the coming siege.",
                        "next": "b2_a07_e08",
                    },
                    {
                        "text": "At dawn your meditation ends with cold clarity: the conspiracy's fuse ends in Arrakeen's poorest lane, and no meditation can spare you from walking straight into its glare.",
                        "next": "b2_a03_e08",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Lock onto the single narrow corridor where Chani's heirs survive even if Muad'Dib walks blind.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Every competing nightmare falls away until one razor-thin filament shines clear: sacrifice your eyes in the slum fire, awaken Duncan's true soul, and carry your children past Wallach IX's reach.",
                        "next": "b2_a03_e08",
                    },
                    {
                        "text": "The locked vision binds your footsteps with terrible precision—every word you speak to Hayt and Alia from this midnight onward becomes a deliberate key turning inside Tleilax's own lock.",
                        "next": "b2_a07_e08",
                    },
                    {
                        "text": "You open your eyes onto the starry desert sky knowing this may be one of the last nights you see its silver fire directly, yet your spirit enters the blind crucible unbroken.",
                        "next": "b2_a10_e08",
                    },
                ],
            },
        ],
    },
]
