"""Book I (Dune) · Arc 07: Staban Tuek's Smuggler Sanctuary, Giedi Prime Dispatches, Hawat's Mentat Game, and Feyd's Arena.

24 bespoke SweepWeave 0.1.9 encounters (b1_a07_e01 .. b1_a07_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b1_a07_e01",
        "title": "Staban Tuek's Basalt Vault",
        "prose": (
            "\"Smugglers survive between empires by remembering that a water-debt outlives any Duke and that spice buys silence faster than blood.\" "
            "—from Arrakis Awakening by the Princess Irulan. "
            "Beneath an unmapped basalt spur west of the Shield Wall, Staban Tuek's sanctuary hums with muffled air-scrubbers and the dry cinnamon tang of unrefined melange. "
            "Esmar Tuek's son watches your desert-stained robes across a crate of contraband Guild transponders, his hand resting near a concealed maula pistol while his lookouts scan the southern ridge."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Invoke Esmar Tuek's old compact with Duke Leto and lay two Fremen water rings on the crate.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Staban's jaw unclenches at the quiet ring of calibrated metal, honoring his murdered father's memory by sliding a coded Giedi Prime courier tube across the dusty oilcloth toward your fingertips.",
                        "next": "b1_a07_e09",
                    },
                    {
                        "text": "The smuggler captain scoffs that dead dukes pay no orbital landing fees, demanding twice the melange quota before his scouts will share a single line of Harkonnen freight intelligence.",
                        "next": "b1_a07_e10",
                    },
                    {
                        "text": "Though Staban pockets the water rings politely, his lieutenant's sidelong glance toward the cargo lift warns that a Guild banker already outbid desert sentiment for this sanctuary's neutrality.",
                        "next": "b1_a07_e11",
                    },
                ],
            },
            {
                "text": "Warn Staban that Beast Rabban's patrols are already squeezing every off-world freighter outside Arrakeen.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sharp tally of Rabban's confiscated ore-tugs strips away Tuek's swagger, convincing him that trading Giedi Prime dispatches now is cheaper than losing his hidden fuel cisterns next month.",
                        "next": "b1_a07_e10",
                    },
                    {
                        "text": "Staban snaps back that his desert spotters know Rabban's brutality better than any sietch outlaw, slamming the transponder lid shut until you prove you can actually disrupt Harkonnen patrols.",
                        "next": "b1_a07_e11",
                    },
                    {
                        "text": "Mentioning Rabban's raids makes Staban's comms operator flinch a half-second too early, betraying that certain Harkonnen patrol schedules have been quietly sold from inside this very basalt cave.",
                        "next": "b1_a07_e09",
                    },
                ],
            },
            {
                "text": "Offer safe passage through deep-erg sandworm routes in exchange for every intercepted Harkonnen spool.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Greed and survival align in Staban's eyes; a guaranteed worm-free harvest corridor is worth ten Imperial commissions, and he immediately unlocks his iron box of black-sealed Barony reels.",
                        "next": "b1_a07_e11",
                    },
                    {
                        "text": "Staban bristles at the notion of Fremen dictating where smugglers drop their thopters, warning that a desert escort too closely resembles a leash tied to fanatics.",
                        "next": "b1_a07_e09",
                    },
                    {
                        "text": "While Tuek bargains eagerly over deep-erg coordinates, you notice him copying your route markings onto Guild-grade ridulian film meant for eyes far beyond Arrakis's atmosphere.",
                        "next": "b1_a07_e10",
                    },
                ],
            },
            {
                "text": "[MENTAT] Audit the humidity stains, Guild crate stamps, and fuel manifests to pinpoint Tuek's secret off-world buyer.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Within three breaths you name the exact Heighliner berth and CHOAM factor laundering Tuek's melange, stunning Staban into immediate respect and yielding the uncut Giedi Prime intelligence cache.",
                        "next": "b1_a07_e09",
                    },
                    {
                        "text": "Your cold recital of his secret invoices turns the basalt chamber glacial; Staban's guards tighten on their stunners while he demands to know whether the Baron sent a Mentat spy.",
                        "next": "b1_a07_e11",
                    },
                    {
                        "text": "The manifest arithmetic exposes an unmistakable anomaly: someone in Barony Keep has been deliberately leaving low-grade spice shipments unguarded so Staban's crews will recover planted shigawire intelligence.",
                        "next": "b1_a07_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e02",
        "title": "The Smuggler Water-Toll and Guild Bribe",
        "prose": (
            "Inside the vault's rear alcove, a narrow-shouldered Spacing Guild liaison weighs translucent cylinders of refined melange against micro-etched orbital clearance codes. "
            "Neither weather satellites nor high-orbit surveillance may gaze over Arrakis's southern wastes so long as this monthly spice tribute flows unbroken. "
            "Staban Tuek sweats beneath his loose tunic as the Guild agent demands an emergency surcharge to cover Baron Harkonnen's latest troop ferries from Giedi Prime, squeezing smugglers and Fremen alike."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Match the Guild agent's surcharge from your own hidden spice caches to preserve orbital blindness.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Guild liaison's amber-stained fingers close smoothly around the heavy spice canister, confirming that the southern hemisphere will remain dark to Imperial sensors throughout the coming season.",
                        "next": "b1_a07_e10",
                    },
                    {
                        "text": "Paying so swiftly only whets the Guild representative's appetite; he smoothly raises next quarter's tariff while muttering that desert warlords clearly harvest far more spice than they declare.",
                        "next": "b1_a07_e11",
                    },
                    {
                        "text": "As the agent signs the clearance chit, you catch the tremor in his pulse: the Guild is terrified not of Harkonnen troops, but of a sudden drop in total Arrakeen output.",
                        "next": "b1_a07_e12",
                    },
                ],
            },
            {
                "text": "Remind the Guild envoy that a single sabotaged spice blow would starve every Navigator in orbit.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Color drains from the envoy's thin cheeks at your quiet arithmetic of destruction; he waives the surcharge instantly and slips you the manifest of Baron Harkonnen's private courier shuttle.",
                        "next": "b1_a07_e11",
                    },
                    {
                        "text": "The Guild agent recoils in cold fury, snapping that threats against melange supply invite Sardaukar firestorms from orbit and forcing Staban Tuek to step hastily between your drawn blades.",
                        "next": "b1_a07_e12",
                    },
                    {
                        "text": "Your veiled threat triggers an unexpected concession, yet the envoy's glassy stare tells you the Navigators have already glimpsed a shadowed nexus gathering around Arrakis that blinds their charts.",
                        "next": "b1_a07_e10",
                    },
                ],
            },
            {
                "text": "Let Staban haggle the tariff alone while you memorize the encrypted orbital schedules reflected on the agent's slate.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Standing silent in the shadow of the spice scales, you capture three Barony shuttle drop-windows and a Landsraad observer's registry code without spending a single gram of melange.",
                        "next": "b1_a07_e12",
                    },
                    {
                        "text": "Left without backing, Staban yields a ruinous third of his cache and shoots you a bitter look afterward for treating his sanctuary's survival like a spectator sport.",
                        "next": "b1_a07_e10",
                    },
                    {
                        "text": "The reflected schedule holds a startling cipher: Princess Irulan's household historians have been purchasing the exact same smuggler telemetry logs to cross-check Baron Harkonnen's official spice tax filings.",
                        "next": "b1_a07_e11",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch an undertone of quiet dread into the Guild envoy's ears and command him to reveal his Barony freight lists.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Guided by your resonant low register, the envoy unlocks his copper dispatch cylinder before his conscious mind resists, spilling encrypted freight ledgers from Giedi Prime's slave-pens onto the table.",
                        "next": "b1_a07_e10",
                    },
                    {
                        "text": "Bene Gesserit training warnings flash behind the agent's narrowed eyes; he jerks backward against the damp stone and breaks the vocal hook, cursing you as a witch-trained renegade.",
                        "next": "b1_a07_e12",
                    },
                    {
                        "text": "He surrenders the freight cipher obediently, yet his pupils dilate with sudden recognition, revealing that the Guild already suspects an Atreides survivor trained in Sisterhood arts walks the deep desert.",
                        "next": "b1_a07_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e03",
        "title": "Gurney's Nine-String Baliset in the Cargo Bay",
        "prose": (
            "Across the oil-slick floor of Tuek's maintenance bay, a scarred mercenary crouches beside an ornithopter wing strut, tuning a nine-string baliset with calloused fingers. "
            "An inkvine scar slashes purple across Gurney Halleck's jawline, and the bitter chord he plucks is an old Caladan lament for murdered masters. "
            "Between him and your quiet footsteps stand six armed smuggler mechanics who know him only as their fiercest weapons-chief, hungry for any Harkonnen blood price."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Quote the second verse of his Caladan battle hymn softly so only Gurney catches the Atreides cadence.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gurney's fingers freeze on the humming strings before a fierce, tear-bright grin breaks across his scar, drawing him to your side with news of Harkonnen prisoners dragged off-world.",
                        "next": "b1_a07_e11",
                    },
                    {
                        "text": "Suspicion hardens Gurney's face before nostalgia can thaw it; he demands proof that you are not some Harkonnen mimic sent to bait the last free Atreides soldiers into a trap.",
                        "next": "b1_a07_e12",
                    },
                    {
                        "text": "Recognition floods Gurney's eyes, yet his immediate muttered question about Lady Jessica's whereabouts carries a razor edge, exposing that smuggler rumors still whisper her name beside Yueh's treason.",
                        "next": "b1_a07_e13",
                    },
                ],
            },
            {
                "text": "Stay hooded in the gallery shadows and test Gurney's smuggler squad through an intermediary's trade offer.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Watching unseen while Gurney negotiates spare lasgun capacitors confirms his unbroken discipline, letting you harvest his intelligence on Barony troop movements without risking premature exposure among Tuek's mercenaries.",
                        "next": "b1_a07_e12",
                    },
                    {
                        "text": "Gurney senses a practiced fighter observing from the catwalk and hurls a blunt wrench near your boot, forcing a tense standoff with suspicious smugglers before peace is restored.",
                        "next": "b1_a07_e13",
                    },
                    {
                        "text": "Keeping your hood down spares you a loud reunion, yet you overhear Gurney telling his men that Thufir Hawat died in the caves—proving how deeply Harkonnen disinformation has poisoned smuggler channels.",
                        "next": "b1_a07_e11",
                    },
                ],
            },
            {
                "text": "Challenge Gurney's men to verify the Harkonnen serial stamps on their salvaged Carthag ammunition crates.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sharp inspection uncovers fresh Giedi Prime foundry seals beneath scraped paint, rallying Gurney's veterans around concrete proof that the Baron is quietly arming a second garrison beyond Rabban's command.",
                        "next": "b1_a07_e13",
                    },
                    {
                        "text": "Tuek's mechanics bristle at a desert stranger questioning their salvage, and Gurney must bark them back while eyeing your Atreides military jargon with wary calculation.",
                        "next": "b1_a07_e11",
                    },
                    {
                        "text": "Inside one ammunition crate lies a waterproof leather pouch stitched with an old Atreides house-guard knot—a silent message left by a captive veteran bound for Feyd-Rautha's blood arena.",
                        "next": "b1_a07_e12",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Cross the hangar floor in a single prana-bindu blur to catch Gurney's drawn kindjal at the flat.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You halt Gurney's reflex lunge an inch from your ribs with impossible grace, leaving the old warmaster breathless in awe before he sinks to one knee and swears his smugglers' intelligence to you.",
                        "next": "b1_a07_e11",
                    },
                    {
                        "text": "Gurney twists out of your grip with bruised pride and a barked oath, warning that blinding speed makes a warrior careless against slow poisons and whispered palace betrayals.",
                        "next": "b1_a07_e13",
                    },
                    {
                        "text": "While Tuek's crew gapes at your uncanny footwork, a Guild spotter near the fuel line memorizes your combat posture, quietly filing a report that links desert Fedaykin to Atreides weirding arts.",
                        "next": "b1_a07_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e04",
        "title": "Shigawire Spools from a Downed Ornithopter",
        "prose": (
            "Two of Staban Tuek's desert scavengers dump a sand-blasted Harkonnen courier chest onto a scarred workbench, its metallic lacquer scorched by lightning from the northern erg. "
            "Inside rest three coiled shigawire spools, an imperial-grade poison snooper, and a crumpled water-bag stamped with the ram's-head crest of House Harkonnen. "
            "One spool carries a spring-loaded acid capsule rigged to dissolve its recordings the instant an untrained thumb trips the magnetic catch."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Disarm the acid detent by hand using Caladan locksmith geometry before threading the shigawire reel.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your steady needle pins the hair-spring clear of the glass ampoule, letting the intact spool whisper a raw conversation between Baron Vladimir and his captive new Mentat.",
                        "next": "b1_a07_e12",
                    },
                    {
                        "text": "A fine crack hisses in the ampoule before you yank the wire free, salvaging half the dispatch while acrid yellow fumes sting your eyes and burn away the courier's sender seal.",
                        "next": "b1_a07_e13",
                    },
                    {
                        "text": "The trap yields so cleanly that suspicion prickles at your nape: no Harkonnen security master leaves a spring that soft unless he secretly hoped an Atreides analyst would open it.",
                        "next": "b1_a07_e14",
                    },
                ],
            },
            {
                "text": "Hand the booby-trapped reel to Staban's Guild technician in return for a shared playback transcript.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The technician neutralizes the capsule with a cold-beam probe and plays back clean audio of Rabban begging Giedi Prime for extra Sardaukar battalions against an unnamed desert prophet.",
                        "next": "b1_a07_e13",
                    },
                    {
                        "text": "Tuek's engineer edits out two minutes of commercial coordinates before passing you the transcript, reminding you that smugglers never give away leverage for free.",
                        "next": "b1_a07_e14",
                    },
                    {
                        "text": "As the Guild technician decodes the wire, his fingers pause over a familiar Barony encryption header—exposing that the Spacing Guild itself manufactures the Baron's private intelligence seals.",
                        "next": "b1_a07_e12",
                    },
                ],
            },
            {
                "text": "Bypass the booby-trapped reel entirely and analyze the courier's flight recorder and water rations first.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The flight chip maps an unlisted high-altitude drop between Carthag and a Giedi Prime frigate, revealing how Baron Harkonnen bypasses Rabban's staff to keep secret informants on Arrakis.",
                        "next": "b1_a07_e14",
                    },
                    {
                        "text": "While you sift flight vectors, an impatient smuggler jars the bench and ruins the acid-rigged spool, costing you the Baron's spoken words in exchange for dry navigation metrics.",
                        "next": "b1_a07_e12",
                    },
                    {
                        "text": "Inside the courier's ration tin sits an unlabelled vial of bitter green antidote matching no Arrakeen toxin—the unmistakable tether of a slow-acting Harkonnen residual poison.",
                        "next": "b1_a07_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e05",
        "title": "Ciphered Dispatches Under the Black Sun",
        "prose": (
            "Projected onto the rough stone wall of Tuek's cipher room, intercepted Harkonnen dispatches from Giedi Prime unfold in jagged columns of oil-black glyph script. "
            "Beneath the sterile quarterly reports of whale-fur tariffs and plastisteel foundries lie coded annexes listing gladiatorial transfers, slave-master reprimands, and medical stipends for an unnamed senior adviser. "
            "A thin Guild decryption crystal hums beside your ear, translating Baron Vladimir's baroque ironies into cold strategic intent."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Cross-check the slave-gladiator manifests against the missing roster of Duke Leto's captured house guard.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three veteran Atreides troopers surface beneath false mining tags, bound directly for Feyd-Rautha's seventeenth name-day arena so the na-Baron can win public glory over broken enemies.",
                        "next": "b1_a07_e13",
                    },
                    {
                        "text": "The Harkonnen clerks scrambled prisoner surnames under blood-tax serials, forcing hours of bleak cross-referencing that confirm your soldiers' suffering without giving you a clean rescue vector.",
                        "next": "b1_a07_e14",
                    },
                    {
                        "text": "One Atreides captive's sedation order has been quietly scratched out and rewritten in a cramped, unmistakable military hand—someone inside Barony Keep wants Feyd-Rautha to face an undrugged blade.",
                        "next": "b1_a07_e15",
                    },
                ],
            },
            {
                "text": "Trace the Baron's hidden spice reserves to see whether he is defying Emperor Shaddam's tax assessors.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The hidden columns expose an illegal hoard stockpiled on Giedi Prime, proving Vladimir Harkonnen dreams of outlasting both the Emperor's treasury and the CHOAM combine.",
                        "next": "b1_a07_e14",
                    },
                    {
                        "text": "Layered shell syndicates tangle the trail across four Great Houses, leaving Staban Tuek muttering that Landsraad accounting is deadlier quicksand than any drum-sand basin.",
                        "next": "b1_a07_e15",
                    },
                    {
                        "text": "Buried inside the tax discrepancy lies an Imperial Truthsayer's quiet audit stamp, revealing that Emperor Shaddam already knows about the Baron's hoard and is waiting for the right excuse to strike.",
                        "next": "b1_a07_e13",
                    },
                ],
            },
            {
                "text": "Copy the diplomatic correspondence announcing Count Hasimir Fenring's impending visit to Giedi Prime.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Imperial travel decree confirms that the Emperor's deadliest errand-boy and his Bene Gesserit wife will attend Feyd-Rautha's arena spectacle, turning a birthday pageant into a silent tribunal.",
                        "next": "b1_a07_e15",
                    },
                    {
                        "text": "A Guild static jam clips the final third of Fenring's itinerary, hiding the true political price the Emperor intends to extract from Baron Vladimir during the games.",
                        "next": "b1_a07_e13",
                    },
                    {
                        "text": "Beneath Lady Margot Fenring's formal acceptance sits a Sisterhood breeding sigil, signaling that the Bene Gesserit mean to salvage the Harkonnen bloodline even as they sharpen knives for the Baron.",
                        "next": "b1_a07_e14",
                    },
                ],
            },
            {
                "text": "[MENTAT] Enter first-order computation to strip away four layers of Harkonnen financial noise and isolate the author's mind.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Patterns snap into luminous relief: the Baron's strategic memos shift abruptly three months ago from Piter de Vries's sadistic flourishes to Thufir Hawat's disciplined, knife-edged probability trees.",
                        "next": "b1_a07_e13",
                    },
                    {
                        "text": "The sheer density of forged double-entries strains your Mentat focus, spitting back three conflicting probability branches that warn how dangerously subtle Giedi Prime's counter-intelligence has become.",
                        "next": "b1_a07_e15",
                    },
                    {
                        "text": "Your projection isolates a devastating ghost variable: Hawat is structuring every briefing to bleed the Baron's treasury dry while still believing Lady Jessica murdered Duke Leto.",
                        "next": "b1_a07_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e06",
        "title": "Irulan's Margin Gloss on CHOAM Directorships",
        "prose": (
            "\"To know the true sickness of a Great House, read not its public heraldry but the margin notes its creditors write when they believe the throne cannot hear.\" "
            "—from In My Father's House by the Princess Irulan. "
            "Tucked inside a diplomatic pouch sold by a bribed Guild purser lies a velvet-bound Landsraad ledger annotated in Princess Irulan's crisp Kaitain calligraphy. "
            "Her private notes dissect Baron Harkonnen's debt to the Spacing Guild for transporting Sardaukar legions disguised in Harkonnen livery."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Extract Irulan's exact troop-transport figures to prove Emperor Shaddam illegally lent Sardaukar to House Harkonnen.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every Guild tonnage fee matches the exact weight of two Imperial Sardaukar legions, giving you documentary ammunition capable of splitting the Landsraad open if ever revealed before the High Council.",
                        "next": "b1_a07_e14",
                    },
                    {
                        "text": "Irulan's diplomatic phrasing wraps every accusation in cautious hypotheticals, making the ledger useless as formal courtroom proof even as it confirms your darkest suspicions.",
                        "next": "b1_a07_e15",
                    },
                    {
                        "text": "Studying the dry ink reveals that Irulan deliberately left the troop-cost totals unencrypted—an imperial princess already preparing a historical justification in case her father's Arrakeen gamble fails.",
                        "next": "b1_a07_e16",
                    },
                ],
            },
            {
                "text": "Send a coded Bene Gesserit counter-gloss back through the purser to test whether Irulan acts for her father or the Sisterhood.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your subtle Wallach IX idiom rides the return courier pouch undetected, opening an unseen back-channel into the Corrino court that neither the Baron nor the Sardaukar can trace.",
                        "next": "b1_a07_e15",
                    },
                    {
                        "text": "The terrified Guild purser balks at carrying a reply stamped with Sisterhood cadence, forcing you to bribe him with scarce desert water before he reluctantly seals the pouch.",
                        "next": "b1_a07_e16",
                    },
                    {
                        "text": "Reviewing the purser's courier route proves Irulan's ledger was never stolen at all; Reverend Mother Mohiam's network let it drift toward Arrakis to measure who still reads Atreides ciphers.",
                        "next": "b1_a07_e14",
                    },
                ],
            },
            {
                "text": "Burn the Landsraad finance sheets and memorize only the names of the Harkonnen officers commanding the Arrakeen purge.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Blue flame devours Kaitain's polite evasions, leaving your mind sharpened around twelve flesh-and-blood Harkonnen command targets whose heads will break the occupiers' grip on the desert.",
                        "next": "b1_a07_e16",
                    },
                    {
                        "text": "Staban Tuek groans as priceless blackmail ash flutters across the workbench, muttering that desert vengeance always throws away the sharpest political levers of the Imperium.",
                        "next": "b1_a07_e14",
                    },
                    {
                        "text": "As the last parchment curls in the brazier, heat brings out invisible lemon-oil ink in the margin—a frantic Sisterhood warning that Baron Harkonnen plans to install Feyd-Rautha as Arrakis's savior.",
                        "next": "b1_a07_e15",
                    },
                ],
            },
            {
                "text": "[VOICE] Question the trembling Guild purser with a soft, truth-probing cadence until he reveals who placed Irulan's folio in his bag.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stripped of evasion by your measured register, the purser confesses a hooded Corrino chamberlain paid in uncut spice to deliver the folio directly to Staban Tuek's desert scouts.",
                        "next": "b1_a07_e14",
                    },
                    {
                        "text": "The purser bites his tongue bloody rather than name his Kaitain patron, leaving you with a bruised witness and proof that Corrino agents fear someone worse than you.",
                        "next": "b1_a07_e16",
                    },
                    {
                        "text": "His broken stammer reveals a startling twist: Princess Irulan personally authorized the leak to learn whether Paul Atreides truly died in the storm or rose again as Muad'Dib.",
                        "next": "b1_a07_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e07",
        "title": "Thufir's Fingerprint in the Harvest Ledgers",
        "prose": (
            "Spread across a battered folding table, six months of stolen Harkonnen spice-harvest audits display a sudden, chilling transformation. "
            "Where Beast Rabban's early patrols bludgeoned villages at random, recent defensive grids place thopter squadrons in tight overlapping triangles that mirror Castle Caladan's classic perimeter doctrine. "
            "In the corner of a requisition slip, one tiny arithmetic shorthand mark halts your breath—the private tally stroke Thufir Hawat taught you when you were nine years old."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Keep the discovery silent from Lady Jessica until you verify why Thufir serves the Baron.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Holding your counsel spares Jessica a needless wound while letting you study Hawat's patrol triangles cleanly, turning your old teacher's own defensive geometry into ambush maps for the Fedaykin.",
                        "next": "b1_a07_e15",
                    },
                    {
                        "text": "Your guarded silence looks like cold calculation to the Fremen scouts watching the table, sowing quiet unease that you shelter an enemy strategist out of boyhood nostalgia.",
                        "next": "b1_a07_e16",
                    },
                    {
                        "text": "Hiding the tally mark forces you to stare at its bitter logic alone: Thufir only joined Vladimir Harkonnen because he believes Jessica's betrayal destroyed every Atreides he loved.",
                        "next": "b1_a07_e09",
                    },
                ],
            },
            {
                "text": "Alert your desert commanders immediately that a living Mentat now directs Harkonnen strategy from Giedi Prime.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your candid briefing shakes the smugglers and Fedaykin out of easy contempt for Rabban's cruelty, tightening raid security before Hawat's traps can close around a water cache.",
                        "next": "b1_a07_e16",
                    },
                    {
                        "text": "Naming Thufir Hawat as the Baron's new strategist sparks furious whispers among Gurney's veterans, who refuse to believe the old Master of Assassins would ever serve the murderer of Duke Leto.",
                        "next": "b1_a07_e09",
                    },
                    {
                        "text": "By exposing Hawat's hand openly, you notice that every single patrol triangle leaves one deliberate blind corridor toward the southern erg—Thufir is sabotaging the Baron even while serving him.",
                        "next": "b1_a07_e15",
                    },
                ],
            },
            {
                "text": "Plant a false smuggler dispatch signed with Caladan nursery idioms to let Hawat guess you still live.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet signal rides out on a captured courier's routine wire, planting a seed of hope inside Barony Keep that no Harkonnen torturer can detect or decode.",
                        "next": "b1_a07_e09",
                    },
                    {
                        "text": "Risking a personal cipher draws a blunt warning from Staban Tuek that sentimental messages get smuggler networks burned to glass whenever the Baron smells a living Atreides.",
                        "next": "b1_a07_e15",
                    },
                    {
                        "text": "Even before the decoy wire departs, a sick chill catches your throat: if Baron Vladimir intercepts that boyhood phrase before Hawat does, Thufir's daily antidote will stop immediately.",
                        "next": "b1_a07_e16",
                    },
                ],
            },
            {
                "text": "[MENTAT] Reconstruct Hawat's exact poisoning and mental premises from the three subtle distortions in his harvest projections.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your Mentat model locks onto the whole tragedy in seconds: Thufir lives on a Harkonnen residual-poison leash, plotting the Baron's ruin through Feyd-Rautha while grieving a Duke he thinks Jessica slew.",
                        "next": "b1_a07_e15",
                    },
                    {
                        "text": "Computing your old teacher's slow degradation scrapes raw against human grief, muddying your probability tree until you force your breathing back into cold Bene Gesserit stillness.",
                        "next": "b1_a07_e09",
                    },
                    {
                        "text": "The deepest equation reveals an ironic mercy: Hawat's hatred of the Bene Gesserit makes him utterly blind to your survival as a desert prophet, shielding Sietch Tabr from his deadliest deductions.",
                        "next": "b1_a07_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e08",
        "title": "Airlock Parley Beneath the Guild Frigate",
        "prose": (
            "At the dead hour before dawn, blue docking beacons blink along the salt pan where a Guild lighter drops silently from orbit to exchange smuggler melange for off-world news and spare parts. "
            "Wind-blown sand hisses across the armored hull while Staban Tuek's loaders roll spice drums up the ramp. "
            "A masked courier from the Barony sector waits beside the hydraulics, clutching a sealed diplomatic case addressed to House Harkonnen's factor in Carthag."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_Weirding",
        "npc": "char_guild_tleilax",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Swap the Barony courier's diplomatic seals with forged copies while Tuek's loaders distract the hatch guard.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your hands move quieter than drifting grit, duplicating the Giedi Prime briefing cylinder before the ramp seals and securing a complete blueprint of Baron Vladimir's coming arena spectacle.",
                        "next": "b1_a07_e16",
                    },
                    {
                        "text": "The Guild hatch guard catches the faint scrape of wax and levels a stunner, forcing Staban to throw an extra spice drum onto the scale to hush the incident.",
                        "next": "b1_a07_e09",
                    },
                    {
                        "text": "Back in the dunes, the duplicated dispatch reveals a courier addendum warning Carthag that Beast Rabban is being intentionally starved of reinforcements to make Feyd-Rautha's eventual arrival look glorious.",
                        "next": "b1_a07_e10",
                    },
                ],
            },
            {
                "text": "Pay the Guild pilot directly in uncut desert melange for an oral report on Giedi Prime's political climate.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Soothed by pure spice, the pilot murmurs that Baron Vladimir grows paranoid behind his suspensors, trusting only a gaunt old Atreides Mentat while his younger nephew plots in the arena.",
                        "next": "b1_a07_e09",
                    },
                    {
                        "text": "The pilot pockets your spice and offers only stale Landsraad gossip about whale-fur prices, demonstrating how tightly Spacing Guild neutrality shields paying clients like House Harkonnen.",
                        "next": "b1_a07_e10",
                    },
                    {
                        "text": "Between dry shipping figures, the pilot slips a startling rumor: Emperor Shaddam's own Sardaukar officers are grumbling that Baron Harkonnen treats Arrakis as a private breeding ground for rivals.",
                        "next": "b1_a07_e16",
                    },
                ],
            },
            {
                "text": "Signal your desert spotters to shadow the Harkonnen courier all the way back toward Carthag's outer wall.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Slipping over the windward ridge like dust ghosts, your scouts map three dead-drops linking Barony spies to Carthag's water merchants before the courier ever reaches Harkonnen gates.",
                        "next": "b1_a07_e10",
                    },
                    {
                        "text": "A sudden dust-devil masks the courier's ornithopter lift-off, forcing your spotters to abort before they can identify which Harkonnen safe-house receives the Giedi Prime pouch.",
                        "next": "b1_a07_e16",
                    },
                    {
                        "text": "Your scouts return wide-eyed: the courier bypassed Carthag's governor entirely, handing his cylinder to a quiet Harkonnen physician who answers only to Baron Vladimir's private chambers on Giedi Prime.",
                        "next": "b1_a07_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e09",
        "title": "Oily Twilight Over Barony Keep",
        "prose": (
            "\"A tyrant's fortress reveals its master in the air its servants breathe; on Giedi Prime, even the rain tastes of furnace slag and bought silence.\" "
            "—from Manual of Muad'Dib by the Princess Irulan. "
            "Through decoded Barony briefings and deep Mentat reconstruction, you step inside the windowless plastisteel warren of Harko City. "
            "Beneath humming amber glowglobes, Baron Vladimir Harkonnen glides on whining suspensors above polished obsidian, his rings clicking rhythmically as he inspects spice receipts from Arrakis while his new captive Mentat waits in the corner."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Trace how Baron Vladimir uses industrial scarcity on Giedi Prime to keep his own guard dependent.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mapping every rationed water tank and drugged garrison unit reveals the Baron's central weakness: his fortress runs on fear and addiction rather than loyalty, fracturing the moment supply chains bend.",
                        "next": "b1_a07_e17",
                    },
                    {
                        "text": "Yet your model warns against underestimating industrial tyranny; starved populations fight brutally for scraps, and Baron Vladimir has spent decades perfecting how to turn desperation into obedience.",
                        "next": "b1_a07_e18",
                    },
                    {
                        "text": "Looking closer at the ration rolls exposes an eerie parallel: Emperor Shaddam's court depends on the exact same artificial scarcity of melange that the Baron rehearses on Giedi Prime's slaves.",
                        "next": "b1_a07_e19",
                    },
                ],
            },
            {
                "text": "Study the Baron's suspensor harness and acoustic baffles to locate every hidden listening cone in his audience hall.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three recessed cone-of-silence emitters jump out of the floor plans, showing where Baron Vladimir conspires with Count Fenring's agents while keeping his own ambitious nephew outside earshot.",
                        "next": "b1_a07_e18",
                    },
                    {
                        "text": "Harkonnen counter-surveillance sweeps shift frequencies daily, forcing you to discard half the stolen architectural notes before a flawed floor-plan costs an informant's life.",
                        "next": "b1_a07_e19",
                    },
                    {
                        "text": "The acoustic dead-zone behind the Baron's globe map is wired to a secondary recorder—proving someone in the household staff secretly spies on Vladimir Harkonnen for Feyd-Rautha's circle.",
                        "next": "b1_a07_e17",
                    },
                ],
            },
            {
                "text": "Compare the Baron's triumphant boasting to Princess Irulan's quiet Landsraad dossier on House Harkonnen's rising debt.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Set beside Irulan's cold financial columns, the Baron's booming confidence rings hollow; fifty years of Arrakeen spice revenue barely covered the Guild freight cost of destroying House Atreides.",
                        "next": "b1_a07_e19",
                    },
                    {
                        "text": "Even bled white by Guild transport fees, the Baron still commands CHOAM reserves vast enough to outlast any conventional Landsraad coalition unless Arrakis's spice output collapses completely.",
                        "next": "b1_a07_e17",
                    },
                    {
                        "text": "Irulan's cross-reference reveals the Baron's true gamble: he did not conquer Arrakis merely for revenge, but to build a war-chest large enough to place Feyd-Rautha on the Lion Throne.",
                        "next": "b1_a07_e18",
                    },
                ],
            },
            {
                "text": "[MENTAT] Project the Baron's vanity curve to predict the exact blind spot Thufir Hawat will exploit first.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your computation snaps cleanly onto the fault line: Baron Vladimir prizes cleverness above caution, making him irresistibly vulnerable to a poisoned Mentat who flatters his grand schemes while twisting their parameters.",
                        "next": "b1_a07_e17",
                    },
                    {
                        "text": "Vladimir Harkonnen's paranoia spikes erratically across your projection matrix, warning that one misjudged compliment could trigger a sudden purge of his entire household including Thufir.",
                        "next": "b1_a07_e19",
                    },
                    {
                        "text": "The deepest branch reveals a terrifying symmetry: the Baron knows Hawat hates him and welcomes that hatred, believing a Mentat's rage against House Corrino will still serve Harkonnen ambition.",
                        "next": "b1_a07_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e10",
        "title": "Residual Poison and the Baron's Daily Phial",
        "prose": (
            "In a damp anteroom beneath Barony Keep, Thufir Hawat holds a thin crystal vial up to the sulfur light—the daily antidote mixed into his gruel by Baron Harkonnen's physician. "
            "Without that bitter measure, the latent residual poison already seeded through the old Mentat's tissues will turn fatal within days, leaving no trace for a Landsraad snooper. "
            "Hawat's weathered hands do not tremble as he drinks, his dark eyes calculating every heartbeat of borrowed time left to him."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_harkonnen",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Analyze the residual toxin's metabolic curve to see whether a Bene Gesserit prana-bindu adept could neutralize it.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your metabolic audit confirms a trained adept could transmute the compound in minutes, underscoring how cruelly Hawat's lack of Sisterhood training binds an iron mind to chemical slavery.",
                        "next": "b1_a07_e18",
                    },
                    {
                        "text": "The Harkonnen compound binds irreversibly to aged liver enzymes without specialized spice catalysts, proving no desert smuggler could brew a clean counter-agent from afar.",
                        "next": "b1_a07_e19",
                    },
                    {
                        "text": "Inspecting the poison's chemical signature uncovers a Tleilaxu synthesis tag—showing House Harkonnen quietly trades with the Bene Tleilax for assassination tools that bypass Great Convention bans.",
                        "next": "b1_a07_e20",
                    },
                ],
            },
            {
                "text": "Weigh whether Hawat accepts the leash out of survival instinct or to buy time for a masterstroke against the Baron.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every gesture in the intelligence dossier proves Hawat treats his remaining breath like an assassin's dart—swallowing daily humiliation purely to position himself within striking distance of Harkonnen throats.",
                        "next": "b1_a07_e19",
                    },
                    {
                        "text": "Yet prolonged exposure to chemical dependence wears down even a Mentat's certainty; your records show Hawat sleeping less each week, haunted by ghosts of Arrakeen's burning walls.",
                        "next": "b1_a07_e20",
                    },
                    {
                        "text": "The cruelest realization surfaces last: Hawat does not merely plan to bleed the Baron—he intends to use Feyd-Rautha's ambition to destroy Vladimir and then leave the nephew fatally exposed.",
                        "next": "b1_a07_e18",
                    },
                ],
            },
            {
                "text": "Trace the Baron's apothecary chain to see whether a Guild smuggler could slip an antidote reserve to Hawat.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Smuggler bribery maps reveal a greedy kitchen steward who handles the physician's trays, offering a slender thread of contact should you ever dare send word into Barony Keep.",
                        "next": "b1_a07_e20",
                    },
                    {
                        "text": "Baron Vladimir mixes the final catalyst beside his own chamber chair each morning, making outside substitution impossible without betraying your entire intelligence ring to his interrogators.",
                        "next": "b1_a07_e18",
                    },
                    {
                        "text": "Your trace exposes a grim irony: Captain Nefud already skims half the apothecary's sedatives for his own semuta habit, yet dares not touch a single drop of Hawat's locked antidote.",
                        "next": "b1_a07_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Replicate the toxin's tremor in your own pulse through prana-bindu discipline to feel the pace of Hawat's cage.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Lowering your heartbeat until cold numbness creeps along your nerves, you grasp the exact six-hour window of peak clarity Hawat uses each day to outthink Baron Vladimir before fatigue returns.",
                        "next": "b1_a07_e18",
                    },
                    {
                        "text": "The somatic simulation bites sharper than expected, leaving sweat beading across your ribs and reminding you how swiftly chemical leverage breaks lesser minds into compliance.",
                        "next": "b1_a07_e20",
                    },
                    {
                        "text": "Inside that chilled stillness you sense a chilling truth: Hawat already knows his body will fail before he can save anyone, which makes a dying Mentat far more reckless than the Baron suspects.",
                        "next": "b1_a07_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e11",
        "title": "Sapho Stains in Piter de Vries's Empty Chair",
        "prose": (
            "Baron Vladimir's strategy chamber still reeks faintly of sweet perfume and old blood where Piter de Vries died beside Duke Leto's poison tooth. "
            "Now Thufir Hawat sits in that high iron-backed chair, red sapho juice staining his dry lips as he answers the Baron's silky queries about spice logistics and Sardaukar losses. "
            "Between them hangs an unspoken duel: the Baron tests whether his new Mentat can be twisted like Piter, while Hawat measures every ounce of fat and vanity floating opposite him."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Contrast Hawat's austere Mentat ethics with the twisted Tleilaxu conditioning that drove Piter de Vries.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The contrast illuminates why the Baron both fears and covets Hawat: Piter delighted in cruelty that clouded his judgment, whereas Thufir offers terrifyingly clean truth wrapped inside concealed vengeance.",
                        "next": "b1_a07_e19",
                    },
                    {
                        "text": "Yet your comparison carries a sober warning: even an untwisted Mentat becomes a deadly weapon for evil once his master controls every fact fed into his sealed chamber.",
                        "next": "b1_a07_e20",
                    },
                    {
                        "text": "Digging into Piter's vacant logs exposes a secret Tleilaxu contract—the Baron has already inquired about ordering a replacement twisted Mentat in case Hawat proves too stubborn to break.",
                        "next": "b1_a07_e21",
                    },
                ],
            },
            {
                "text": "Watch how Hawat feeds the Baron half-truths about Fremen desert numbers to lull Giedi Prime into complacency.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hawat deliberately understates southern sietch populations by an order of magnitude while quoting accurate northern skirmish tallies, preserving his credibility with Vladimir while hiding your true legions.",
                        "next": "b1_a07_e20",
                    },
                    {
                        "text": "Baron Vladimir's narrowed eyes catch the thin margin in Hawat's desert estimates, prompting him to cross-check the figures against Rabban's frantic dispatches from Carthag.",
                        "next": "b1_a07_e21",
                    },
                    {
                        "text": "Studying Hawat's estimates closely reveals a double shock: Thufir is not deliberately hiding the southern sietches at all—he genuinely does not yet know how many millions dwell beyond the storms.",
                        "next": "b1_a07_e19",
                    },
                ],
            },
            {
                "text": "Examine the sapho-juice supply line that keeps Hawat's cognition burning through forty-hour Barony briefings.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ecaz sapho barrels arrive through the same Guild brokers who carry your desert intelligence, proving how interconnected even sworn blood enemies remain beneath the Spacing Guild's monopoly.",
                        "next": "b1_a07_e21",
                    },
                    {
                        "text": "Baron Harkonnen laces Hawat's high-energy sapho with mild anxiety stimulants to keep the old man off-balance, turning Mentat brilliance into a jagged, exhausting burn.",
                        "next": "b1_a07_e19",
                    },
                    {
                        "text": "The sapho audit uncovers an unexpected edge: Hawat secretly spits half his dosed draught into his sleeve when the Baron turns away, preserving clearer judgment than his captors realize.",
                        "next": "b1_a07_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e12",
        "title": "Hawat's Poisoned Premise Against Lady Jessica",
        "prose": (
            "The sharpest dagger Baron Vladimir ever planted in Thufir Hawat's chest was not a blade at all, but a carefully cropped lie. "
            "Convinced by intercepted Harkonnen bait that Lady Jessica lowered the Arrakeen house shields for Bene Gesserit masters, Hawat builds every calculation around hatred of the Sisterhood. "
            "In his dim study on Giedi Prime, the old Master of Assassins whispers Duke Leto's name over a forged note while Baron Harkonnen chuckles behind the spy-slit."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Acknowledge how Jessica's own secrecy aboard Caladan and Arrakeen fed the Baron's planted forgery.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Facing that bitter truth clarifies your own statecraft: secrets kept from loyal lieutenants hand enemies the exact cracks they need to shatter a house from within.",
                        "next": "b1_a07_e20",
                    },
                    {
                        "text": "Jessica's pride flares when her past silences are weighed beside Harkonnen lies, reminding you that a Bene Gesserit Mother guards her motives even from the son she defied her Order to bear.",
                        "next": "b1_a07_e21",
                    },
                    {
                        "text": "Tracing the forged note's phrasing uncovers a chill twist: Baron Vladimir never had to invent Hawat's suspicion—he merely echoed fears Thufir had already confided to Duke Leto months earlier.",
                        "next": "b1_a07_e22",
                    },
                ],
            },
            {
                "text": "Defend Lady Jessica's absolute loyalty to Duke Leto and trace how Dr. Yueh broke Imperial conditioning.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Reconstructing Yueh's shattered Suk oath exposes the true mechanism of the betrayal, arming you with proof that shatters Baron Harkonnen's greatest psychological lie whenever Hawat finally hears it.",
                        "next": "b1_a07_e21",
                    },
                    {
                        "text": "Even with Yueh's broken diamond mark laid bare, stubborn grief refuses easy medicine; a Mentat who failed to foresee a Suk traitor clings fiercely to a grander witch-conspiracy to protect his pride.",
                        "next": "b1_a07_e22",
                    },
                    {
                        "text": "Examining Yueh's ransom—his wife Wanna, a Bene Gesserit tortured in Barony cells—shows that the Baron deliberately left Sisterhood fingerprints beside Yueh's crime to poison Hawat's mind forever.",
                        "next": "b1_a07_e20",
                    },
                ],
            },
            {
                "text": "Exploit Hawat's misplaced fury by letting Harkonnen agents believe the Sisterhood controls the desert uprising.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Feeding Giedi Prime false whispers of Wallach IX saboteurs draws Harkonnen assassins toward phantom Bene Gesserit cells while your Fedaykin raid spice harvesters unopposed.",
                        "next": "b1_a07_e22",
                    },
                    {
                        "text": "Weaponizing a lie against your own old teacher leaves a sour taste of Harkonnen cruelty on your tongue, drawing a silent, disapproving stare from Jessica across the dim tent.",
                        "next": "b1_a07_e20",
                    },
                    {
                        "text": "The decoy succeeds too brilliantly: Baron Vladimir begins hoarding anti-Voice dampeners and demanding answers from Count Fenring's Bene Gesserit wife, accelerating a dangerous rift inside the Imperial court.",
                        "next": "b1_a07_e21",
                    },
                ],
            },
            {
                "text": "[VOICE] Rehearse the exact contralto cadence Jessica would need to break Hawat's grief-locked conditioning on sight.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You isolate the narrow harmonic tremor of old Caladan duty beneath Hawat's bitterness—a vocal key capable of halting his blade without stripping away his sovereign Mentat will.",
                        "next": "b1_a07_e20",
                    },
                    {
                        "text": "Testing that commanding pitch feels dangerously close to puppeteering an honorable friend, warning you that Voice used to compel belief only deepens a Mentat's hatred of witches afterward.",
                        "next": "b1_a07_e22",
                    },
                    {
                        "text": "Listening to your own resonant overtones reveals an unsettling mirror: Baron Harkonnen uses flattery and poison the way lesser adepts use Voice, sculpting loyalty out of fear and shame.",
                        "next": "b1_a07_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e13",
        "title": "The Baron's Two-Nephew Squeeze on Dune",
        "prose": (
            "Over a glowing three-dimensional relief globe of Arrakis, Baron Vladimir Harkonnen spreads thick jeweled hands and laughs until his suspensors bob like buoys on dark oil. "
            "His grand design is stripped bare before Thufir Hawat: let Beast Rabban bleed the Arrakeen cities dry with merciless quotas until every surviving citizen prays for relief, then execute Rabban and send handsome Feyd-Rautha as their smiling savior. "
            "Hawat's lips purse in dry, silent calculation as he pretends to admire the elegance of the trap."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Map how Rabban's brutal squeeze unintentionally drives neutral Arrakeen townsfolk into Fremen water-brotherhood.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every village Rabban torches sends desperate water-sellers and smuggler apprentices straight to your desert scouts, turning Baron Vladimir's deliberate cruelty into the finest recruitment banner Muad'Dib could wish.",
                        "next": "b1_a07_e21",
                    },
                    {
                        "text": "Yet your tactical audit counts the grim human price: hundreds of noncombatant townsfolk will starve or hang from Carthag's lamp-posts before the Baron's slow timetable collapses.",
                        "next": "b1_a07_e22",
                    },
                    {
                        "text": "Reviewing Hawat's endorsements of the squeeze reveals his hidden knife: Thufir encourages the Baron to starve Rabban of troops precisely because he expects Arrakis's desert fury to swallow both nephews.",
                        "next": "b1_a07_e23",
                    },
                ],
            },
            {
                "text": "Expose Baron Vladimir's plan in smuggler broadsheets across Carthag so no citizen mistakes Feyd-Rautha for a savior.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Whispered ink-sheets circulating through Carthag's spice alleys mock the Baron's staged theater, inoculating the towns against Feyd-Rautha's charm months before his shuttle ever touches Arrakeen stone.",
                        "next": "b1_a07_e22",
                    },
                    {
                        "text": "Rabban's armored troopers answer the subversive pamphlets by torching three Carthag merchant quarters and stringing up smuggler runners along the market wall, driving terrified informants underground for weeks.",
                        "next": "b1_a07_e23",
                    },
                    {
                        "text": "Word of your broadsheets races back to Kaitain rather than Giedi Prime alone, catching Princess Irulan's sharp eye and tipping Emperor Shaddam that someone on Dune reads Baron Vladimir's mind.",
                        "next": "b1_a07_e21",
                    },
                ],
            },
            {
                "text": "Leave Rabban in place and starve his harvesters selectively so the Baron's treasury cracks before Feyd arrives.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Surgical raids on carryalls and spice crawlers force Rabban to beg Giedi Prime for money the Baron no longer has, tightening an economic garrote around Barony Keep without touching civilians.",
                        "next": "b1_a07_e23",
                    },
                    {
                        "text": "Choking spice exports provokes furious warnings from Spacing Guild factors in orbit, who threaten to hike smuggler water tariffs unless melange starts flowing again.",
                        "next": "b1_a07_e21",
                    },
                    {
                        "text": "Watching Rabban's panicked dispatches exposes a fatal fracture inside House Harkonnen: the elder nephew now suspects his uncle wants him killed on Dune and is quietly hoarding weapons of his own.",
                        "next": "b1_a07_e22",
                    },
                ],
            },
            {
                "text": "[MENTAT] Calculate the breaking point where Baron Vladimir's squeeze triggers an Imperial Sardaukar audit on Arrakis.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your probability curve locks onto a precise shortfall threshold: drop spice output forty percent below CHOAM forecasts and Emperor Shaddam must descend to Arrakis personally—bringing the Lion Throne straight into your trap.",
                        "next": "b1_a07_e21",
                    },
                    {
                        "text": "Pressing the projection further exposes a terrifying counter-branch where an alarmed Emperor deploys orbital atomics against suspected desert hives rather than landing his household pavilion.",
                        "next": "b1_a07_e23",
                    },
                    {
                        "text": "At the edge of the equation shimmers a chilling truth: Thufir Hawat has already solved this exact shortfall threshold and is secretly steering the Baron toward catastrophic confrontation with the Emperor.",
                        "next": "b1_a07_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e14",
        "title": "Captain Iakin Nefud and the Semuta Music",
        "prose": (
            "Outside the Baron's private corridor, newly promoted Captain of the Guard Iakin Nefud sits slumped over a crackling micro-crystal player, his dilated pupils swimming in atonal semuta music. "
            "Raised from lowly corporal solely because Baron Vladimir knows an addict obeys whoever holds his drug crystal, Nefud signs watch-rosters without reading half the names. "
            "Every time a soft footstep passes along the black stone hall, the captain clutches his stunner with trembling, suspicious fury."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_harkonnen",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Assess how Nefud's semuta addiction creates exploitable blind spots around Feyd-Rautha's slave-pens.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Watch logs show Nefud leaves the inner arena corridors unmanned for twenty minutes each midnight while chasing his trance, explaining how an undrugged Atreides gladiator could slip past Harkonnen security.",
                        "next": "b1_a07_e22",
                    },
                    {
                        "text": "Semuta addicts make notoriously erratic sentries; Nefud's sudden fits of paranoid cruelty trigger unpredictable midnight guard sweeps that repeatedly ruin carefully timed infiltration schedules around the slave-pens.",
                        "next": "b1_a07_e23",
                    },
                    {
                        "text": "Checking the contraband manifests reveals that Feyd-Rautha's own slave-master secretly supplies Nefud's purest semuta crystals—buying the Captain of the Guard right beneath Baron Vladimir's nose.",
                        "next": "b1_a07_e24",
                    },
                ],
            },
            {
                "text": "Contrast Harkonnen rule by drug-dependence with the fierce water-discipline that binds Fremen Fedaykin.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Where Nefud's guards trade dignity for chemical ecstasy, a desert warrior guards every drop of his tribe's moisture with iron pride—proving why ten Harkonnen levies break before one Fedaykin knife.",
                        "next": "b1_a07_e23",
                    },
                    {
                        "text": "Yet honest reflection catches your conscience: spice saturation binds the desert tribes in its own irreversible chemical dependence, warning that addiction wears holy robes as easily as Harkonnen black.",
                        "next": "b1_a07_e24",
                    },
                    {
                        "text": "The comparison illuminates an uneasy truth inside your own ranks—if victory ever brings soft off-world wealth to your Fedaykin, they too could rot into palace guards like Nefud.",
                        "next": "b1_a07_e22",
                    },
                ],
            },
            {
                "text": "Bribe Nefud's Guild drug broker through Staban Tuek's network to plant an encoded listening crystal inside his semuta case.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The modified crystal rides straight past Barony scanners inside a shipment of Ecaz music needles, streaming muffled fragments of the Baron's midnight quarrels with Feyd-Rautha back to Tuek's vault.",
                        "next": "b1_a07_e24",
                    },
                    {
                        "text": "Nefud's drunken fumbling snaps the fragile resonator pin on the second evening, yielding only distorted semuta chords and wasting a costly Guild smuggling favor.",
                        "next": "b1_a07_e22",
                    },
                    {
                        "text": "Before static swallows the channel, you overhear Thufir Hawat quietly lecturing Nefud on blade protocols—proving the old Mentat has been grooming even the Baron's guard captain for an upcoming trap.",
                        "next": "b1_a07_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e15",
        "title": "Salusa Secundus Measured Against the Deep Erg",
        "prose": (
            "Inside Baron Vladimir's soundproof map room, Thufir Hawat drops a bombshell that makes the Baron's suspensors jolt three inches downward: the Emperor's invincible Sardaukar are forged not by royal blood, but by the hellish prison-planet environment of Salusa Secundus. "
            "Hawat's voice drops to a dry rasp as he points toward Arrakis on the glowing globe—a world harsher still, capable of breeding fighters who make Sardaukar look soft. "
            "For one terrible heartbeat, greed overrides caution in Vladimir Harkonnen's eyes."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Trace how Hawat's insight tempts the Baron to dream of raising his own Fremen army against the Emperor.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Watching the Baron swallow that poisoned ambition reveals Hawat's genius: the instant Emperor Shaddam smells Vladimir turning Arrakis into a rival Salusa Secundus, Imperial legions will turn against House Harkonnen.",
                        "next": "b1_a07_e23",
                    },
                    {
                        "text": "Yet the Baron's dangerous epiphany cuts both ways; alerted to Fremen lethality, Harkonnen intelligence may finally stop dismissing desert raids as mere banditry before your tribes are ready.",
                        "next": "b1_a07_e24",
                    },
                    {
                        "text": "Beneath Hawat's seemingly loyal lecture sits a lethal barb: he knows Baron Vladimir's ego cannot resist whispering this Salusa Secundus comparison where Count Fenring's spies are bound to hear it.",
                        "next": "b1_a07_e17",
                    },
                ],
            },
            {
                "text": "Confront the dreadful mirror between Salusa Secundus and Dune—does harshness forge heroes or only deadlier fanatics?",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sober meditation cuts beneath martial vanity: the desert crucible makes your Fedaykin unstoppable, yet unless you tether their fervor to humane law, Arrakis will birth a worse empire than Salusa ever did.",
                        "next": "b1_a07_e24",
                    },
                    {
                        "text": "Fremen elders who hear you question desert hardness bristle immediately, reminding you that soft Caladan philosophers do not survive a single Coriolis storm without bleeding blades.",
                        "next": "b1_a07_e17",
                    },
                    {
                        "text": "A flash of prescient cold brushes your temples: centuries from now, historians like Irulan will write that House Corrino fell not to superior armor, but because comfort hollowed Salusa's heirs while Dune kept its edge.",
                        "next": "b1_a07_e23",
                    },
                ],
            },
            {
                "text": "Cross-check Princess Irulan's private chronicles to verify how terrified Emperor Shaddam is of losing his Sardaukar edge.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's coded essays confirm her father's deepest nightmare: two Duke Leto divisions trained by Duncan Idaho and Gurney Halleck already approached Sardaukar parity—which is why Shaddam backed Harkonnen treachery.",
                        "next": "b1_a07_e17",
                    },
                    {
                        "text": "Royal secrecy shields exact Sardaukar attrition numbers even from the Emperor's eldest daughter, leaving wide gaps in how quickly Corrino reserves could reinforce Arrakeen.",
                        "next": "b1_a07_e23",
                    },
                    {
                        "text": "Reading between Irulan's polished lines exposes a quiet Corrino trap: Count Fenring is traveling to Giedi Prime specifically to gauge whether Baron Harkonnen has uncovered the Salusa Secundus secret.",
                        "next": "b1_a07_e24",
                    },
                ],
            },
            {
                "text": "[MENTAT] Run a full combat-parity calculus comparing Sardaukar survival ratios on Salusa against Fremen attrition in the deep bled.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The numbers blaze across your mind with chilling finality: even untutored in the Weirding Way, desert Fremen outclass Imperial Sardaukar three-to-one in close quarters—meaning your final battle is already won if you force ground combat.",
                        "next": "b1_a07_e23",
                    },
                    {
                        "text": "Factoring in Guild orbital superiority and shielded artillery sobers the equation; overwhelming ground superiority still shatters if the Emperor refuses to land beneath a sandstorm.",
                        "next": "b1_a07_e17",
                    },
                    {
                        "text": "Your calculus uncovers a terrible consequence at the bottom line: fighters this lethal cannot simply return to quiet spice harvesting once the Lion Throne breaks—they will hunger to conquer the stars.",
                        "next": "b1_a07_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e16",
        "title": "The Poisoned Needle in the Na-Baron's Sleeve",
        "prose": (
            "\"Every Harkonnen heir learns two dances before manhood: how to bow before his uncle's suspensors, and where to hide the needle when the uncle turns his back.\" "
            "—from Songs of Muad'Dib by the Princess Irulan. "
            "On the eve of his seventeenth name-day, dark-haired Feyd-Rautha Harkonnen leans over a velvet weapon-case in his private gymnasium while the frightened slave-master sweats beside him. "
            "A thin metallic needle—slender as a hair and tipped with quick-death chaumurky—slides silently inside a slave boy's thigh-muscle, aimed directly at Baron Vladimir's private quarters."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_harkonnen",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Study Feyd-Rautha's eagerness to murder his uncle to measure the impatience inside your future blood-rival.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Feyd-Rautha's assassination scheme is sleek, vicious, and fatally theatrical—revealing a prodigy who trusts hidden tricks and poison needles more than patient statecraft whenever pride gets bruised.",
                        "next": "b1_a07_e24",
                    },
                    {
                        "text": "Dismissing Feyd as merely reckless would be suicidal; his blade drills show terrifying feral speed and natural killer reflexes honed by Bene Gesserit bloodlines meant to match your own.",
                        "next": "b1_a07_e17",
                    },
                    {
                        "text": "Tracing who sold Feyd the undetectable thigh-needle brings a jolt of dark recognition: Thufir Hawat quietly guided the na-Baron's hands toward the exact poison that Baron Vladimir knows how to sniff out.",
                        "next": "b1_a07_e18",
                    },
                ],
            },
            {
                "text": "Weigh how the Bene Gesserit breeding plan intended Feyd-Rautha to wed an Atreides daughter instead of fighting an Atreides son.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Seeing Feyd-Rautha's cruel grace through Sisterhood genealogy chills your spine: had Lady Jessica obeyed Wallach IX and borne a girl, this smiling assassin would have been your bloodline's mate rather than its executioner.",
                        "next": "b1_a07_e17",
                    },
                    {
                        "text": "Dwelling on Reverend Mother Mohiam's breeding charts stirs bitter anger at being treated like prize livestock, hardening your resolve to shatter both Harkonnen ambition and Sisterhood control.",
                        "next": "b1_a07_e18",
                    },
                    {
                        "text": "The genetic pairing reveals why Lady Margot Fenring rides to Giedi Prime tonight: if Feyd dies in the arena or on Dune, the Sisterhood loses ten centuries of carefully culled Harkonnen genes unless she intervenes.",
                        "next": "b1_a07_e24",
                    },
                ],
            },
            {
                "text": "Let the intercepted assassination report stand untouched so uncle and nephew bleed each other behind closed walls.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Holding back keeps your hands clean while Barony Keep devours its own trust; whether the needle strikes or fails, Baron Vladimir's household will wake tomorrow terrified of its own shadows.",
                        "next": "b1_a07_e18",
                    },
                    {
                        "text": "Waiting passively while the Baron sharpens his counter-stroke costs you a chance to bargain with Feyd's panicked confederates before Vladimir drags them to the torture benches.",
                        "next": "b1_a07_e24",
                    },
                    {
                        "text": "Silence turns out to be the Baron's favorite theater: Vladimir already planted a second spy inside Feyd's gymnasium and lets the plot ripen purely to force his nephew onto a permanent leash.",
                        "next": "b1_a07_e17",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Mimic Feyd-Rautha's feint-and-poison-hip footwork in the dim vault to memorize every tell before Kanly ever meets.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Translating the intercepted arena holos into living muscle memory exposes a quarter-second drop in Feyd's left shoulder whenever he shifts from white blade to poisoned spur—a lesson worth your life.",
                        "next": "b1_a07_e24",
                    },
                    {
                        "text": "Practicing Harkonnen treacherous strikes strains against Atreides sword-master habits, forcing you to break and rebuild your guard stance twice before the counter-step feels natural.",
                        "next": "b1_a07_e18",
                    },
                    {
                        "text": "As your boots pivot through Feyd's lethal low lunge, an icy prescient double-image overlays the basalt floor—not a Giedi Prime slave-pit, but an Imperial throne room where that exact poisoned hip-needle seeks your ribs.",
                        "next": "b1_a07_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e17",
        "title": "The Triangular Black-Stone Amphitheater",
        "prose": (
            "\"Watch how a crowd cheers a staged slaughter, and you will know the exact currency a tyrant uses to buy one more year of sleep.\" "
            "—from Analysis: The Arrakeen Crisis by the Princess Irulan. "
            "In Giedi Prime's triangular amphitheater, ten thousand Harkonnen citizens roar beneath bruised industrial skies as pennants of blue and black snap above the killing pit. "
            "From the high Imperial box, Baron Vladimir floats on purring suspensors beside Count Hasimir Fenring and Lady Margot, while seventeen-year-old Feyd-Rautha steps onto the black grit, oiled and smiling beneath his protective belt-shield."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_harkonnen",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Read the crowd's blood-frenzy as a barometer of how brittle House Harkonnen's public majesty truly is.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every shriek from the tiered basalt seats reveals hunger dressed as spectacle; Baron Vladimir must burn captives in public precisely because he cannot trust his subjects to love him without terror.",
                        "next": "b1_a08_e01",
                    },
                    {
                        "text": "Yet dismissing arena bread-and-blood as mere decay invites complacency; ten thousand roaring throats still obey the ram's-head banner and supply endless levies for Harkonnen cruisers.",
                        "next": "b1_a08_e02",
                    },
                    {
                        "text": "A sudden chill touches your collar as you compare this roaring amphitheater to Fremen war-chants—crowd ecstasy looks perilously alike whether fed by Harkonnen sadism or religious prophecy.",
                        "next": "b1_a04_e01",
                    },
                ],
            },
            {
                "text": "Focus on Lady Margot Fenring's unblinking Bene Gesserit appraisal as Feyd bows toward the Imperial box.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Margot's poised stillness strips away the arena's theater in an instant; she does not watch a birthday boy, but a prized breeding stallion whose seed must be secured before catastrophe strikes House Harkonnen.",
                        "next": "b1_a08_e02",
                    },
                    {
                        "text": "Bene Gesserit masks yield nothing to casual observers; Margot's polite smile reveals neither whether she approves of Feyd's grace nor what instructions Wallach IX whispered before she boarded her frigate.",
                        "next": "b1_a04_e01",
                    },
                    {
                        "text": "Catching a tiny flick of Margot's fan toward Baron Vladimir reveals a deeper agenda: the Sisterhood is measuring whether Feyd can be implanted with a covert hypnotic control phrase tonight.",
                        "next": "b1_a08_e01",
                    },
                ],
            },
            {
                "text": "Scan the arena floor gates to verify whether the Baron's guards switched out the gladiator's customary sedatives.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Beneath the portcullis shadow, no elacca-drug haze dulls the challenger's eyes; someone bypassed the slave-master's syringe tray so Feyd-Rautha will face genuine lethal steel for the first time in his pampered life.",
                        "next": "b1_a04_e01",
                    },
                    {
                        "text": "Thick basalt pillars block the inner holding cells from the smuggler holo-feed, keeping the challenger's condition hidden until iron bars groan upward onto the black sand.",
                        "next": "b1_a08_e01",
                    },
                    {
                        "text": "Zooming on the gate-keeper's trembling knuckle confirms the sabotage came from inside the Baron's own staff—and Baron Vladimir's calm smirk suggests he suspects far more than Feyd realizes.",
                        "next": "b1_a08_e02",
                    },
                ],
            },
            {
                "text": "[VOICE] Analyze the roaring arena acoustics and Feyd's strutting shout to identify the exact tonal trigger of his ego.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Beneath Feyd-Rautha's velvet bravado vibrates a boy's frantic dread of looking weak before his uncle—an acoustic fault line that a calibrated Voice taunt could crack open in a single breath.",
                        "next": "b1_a08_e01",
                    },
                    {
                        "text": "Ten thousand screaming spectators drown out the finest harmonic edges of Feyd's speech, leaving your vocal profile unfinished and warning against relying on subtle compulsion in noisy combat.",
                        "next": "b1_a04_e01",
                    },
                    {
                        "text": "Your ear catches a second, colder resonance inside the Imperial box: Count Fenring's humming laugh mirrors Bene Gesserit pitch calibration, proving the Emperor's assassin knows how to guard his own nervous system.",
                        "next": "b1_a08_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e18",
        "title": "An Undrugged Atreides Swordsman in the Sand",
        "prose": (
            "Iron grates slam upward and a lean, scar-lined captive strides onto the black gravel—wearing torn Atreides green-and-black instead of slave burlap. "
            "No sluggish elacca venom fogs his gaze; his balance flows with the clean, merciless poise of a veteran drilled by Duncan Idaho and Gurney Halleck on Castle Caladan. "
            "Across the triangle of sand, Feyd-Rautha's smug grin falters as the crowd hushes, recognizing the sudden smell of real death instead of choreographed cruelty."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_harkonnen",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Honor the captive swordsman's unbroken Caladan stance and commit his sacrifice to Atreides memory.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even doomed and shieldless beneath a black sun, one Atreides trooper forces House Harkonnen's pampered heir to bleed for every inch of sand—feeding a quiet, iron pride through your marrow.",
                        "next": "b1_a08_e02",
                    },
                    {
                        "text": "Grief tightens your throat as you watch another loyal servant die for spectacle; noble stances do not resurrect the dead, and Duncan Idaho would have cursed wasting a veteran on Harkonnen applause.",
                        "next": "b1_a08_e03",
                    },
                    {
                        "text": "Studying the trooper's subtle left-wrist salute before he engages reveals an astonishing truth: he chose to walk onto this sand undrugged knowing he would die, solely to strip away Feyd-Rautha's hidden tricks before witnesses.",
                        "next": "b1_a04_e02",
                    },
                ],
            },
            {
                "text": "Trace how the gladiator uses shield-fighting feints to back Feyd-Rautha toward the stone wall.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every measured slow-blade thrust exposes Feyd's impatience under real pressure; when denied an easy kill, the na-Baron abandons clean geometry and lunges wide with his ribs exposed.",
                        "next": "b1_a08_e03",
                    },
                    {
                        "text": "Yet Feyd recovers from each stumble with startling feline balance, proving that beneath his cruel arrogance lurks a fighter far more dangerous than his bloated uncle or brutish brother.",
                        "next": "b1_a04_e02",
                    },
                    {
                        "text": "Watching the veteran's slow-blade rhythm reveals an eerie handicap: Caladan shield habits still tether his wrists, reminding you why Fremen unshielded knife-speed would carve through both men in seconds.",
                        "next": "b1_a08_e02",
                    },
                ],
            },
            {
                "text": "Turn away from the blade duel and watch Thufir Hawat's motionless expression in the Baron's shadow.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hawat's stony eyes never blink as his former trooper fights for breath—proving the old Mentat sent an undrugged Atreides warrior onto the sand deliberately to put Baron Vladimir's heir within a hair's breadth of death.",
                        "next": "b1_a04_e02",
                    },
                    {
                        "text": "Watching your old teacher sacrifice a loyal Atreides soldier like a wooden chess piece chills your blood, forcing you to wonder how much of the old Thufir still survives beneath Harkonnen poison.",
                        "next": "b1_a08_e02",
                    },
                    {
                        "text": "Hawat's jaw twitches once when Feyd nearly takes a fatal thrust—not in relief, but in cold triumph, because a terrified heir makes far better mistakes than a dead one.",
                        "next": "b1_a08_e03",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Map every micro-shift in Feyd-Rautha's hip torque and blade grip during the trooper's relentless opening flurry.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your prana-bindu sight slows the clash to crystal frames, locking onto Feyd's telltale habit of lowering his guard a fraction whenever he prepares a treacherous off-hand cut.",
                        "next": "b1_a08_e02",
                    },
                    {
                        "text": "Feyd's wild, improvisational slash breaks every orthodox Ginaz sequence, warning your muscles that predicting him solely by classical sword-school patterns could get your throat opened.",
                        "next": "b1_a04_e02",
                    },
                    {
                        "text": "Inside that crystal stillness you notice the captive trooper's eyes flick upward to the Imperial box twice—he recognizes Count Fenring's silent hand-signs and realizes even the Emperor is watching House Harkonnen bleed.",
                        "next": "b1_a08_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e19",
        "title": "White Blade of Honor, Black Blade of Venom",
        "prose": (
            "Dust plumes around the locked combatants as Feyd-Rautha draws twin arena knives: a long ivory-hilted blade in his right hand and a shorter black blade in his left. "
            "Every Harkonnen spectator knows the arena code—the black blade carries lethal soporific poison while the white blade remains clean for honorable parries. "
            "Yet as steel scrapes steel and blood beads on Feyd's cheek, his desperate eyes glint with the secret reversal he bribed his weapon-smith to forge: the poison sits on the white tip."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Catalog Feyd-Rautha's reversed poison-blade trick as permanent doctrine for every future encounter with House Harkonnen.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You engrave the treachery deep into memory: never trust a Harkonnen's ceremonial display of honor, because the deadliest venom always hides on the clean-looking weapon waved beneath your gaze.",
                        "next": "b1_a08_e03",
                    },
                    {
                        "text": "Even knowing the reversal, the sheer cold cynicism of corrupting an ancient arena rite leaves a metallic bitterness in your mouth that no tactical ledger can wash away.",
                        "next": "b1_a08_e04",
                    },
                    {
                        "text": "Studying the smeared sheen on the ivory steel reveals a subtler clue: Feyd's own uncle did not know which blade held the toxin—proving the na-Baron already hides murder-tricks from Baron Vladimir himself.",
                        "next": "b1_a04_e03",
                    },
                ],
            },
            {
                "text": "Vow never to fight Harkonnen treachery with concealed poisons, binding your Fedaykin to clean crysknife steel.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Rejecting venom draws a stark moral boundary between Fremen water-honor and Harkonnen rot, stiffening your desert fighters' pride that Muad'Dib wins by discipline rather than coward's needles.",
                        "next": "b1_a08_e04",
                    },
                    {
                        "text": "Old desert veterans murmur that refusing poison against an enemy who cheats at every breath is fine poetry for Caladan courtiers, yet costly when fighting killers who laugh at honor.",
                        "next": "b1_a04_e03",
                    },
                    {
                        "text": "Your vow catches Lady Jessica's sharp gaze from across the sietch fire—her silence reminding you that half your own blood carries Vladimir Harkonnen's ruthless instinct whether you swear against poison or not.",
                        "next": "b1_a08_e03",
                    },
                ],
            },
            {
                "text": "Study how the Atreides gladiator traps Feyd's short black blade while leaving his own flank exposed to the white point.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Watching the veteran sacrifice half an inch to the supposedly clean white steel reveals the fatal cost of assuming an adversary obeys his own advertised rules—an unforgettable lesson in hypergame deception.",
                        "next": "b1_a04_e03",
                    },
                    {
                        "text": "The sequence flashes past too swiftly in the roaring dust for casual eyes to confirm when the scratch lands, forcing you to replay the grim ending frame by frame.",
                        "next": "b1_a08_e03",
                    },
                    {
                        "text": "Even with venom burning through his shoulder, the Atreides trooper does not drop instantly—his sheer stamina nearly impales Feyd anyway, exposing how narrowly Harkonnen treachery escaped humiliation.",
                        "next": "b1_a08_e04",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Dissect the poison-blade reversal through prana-bindu reflex timing to design an unbreakable double-wrist disarm.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Breaking down Feyd's crossed-wrist feint reveals a single neutral pivot inside his elbows where both white and black points can be pinned simultaneously before either edge touches skin.",
                        "next": "b1_a08_e03",
                    },
                    {
                        "text": "Executing a double-blade trap against a fighter of Feyd's feral speed demands razor-thin timing; a two-millisecond hesitation leaves your own belly wide open to a low knee strike.",
                        "next": "b1_a04_e03",
                    },
                    {
                        "text": "As your hands rehearse the disarm, a chilling symmetry settles over you: Feyd reversed white and black solely because he expects his enemies to read rules—never imagining an opponent who reads his pulse instead.",
                        "next": "b1_a08_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e20",
        "title": "The Hypnotic Key Word That Failed to Freeze",
        "prose": (
            "Pinned against the black basalt barrier with an Atreides blade inches from his throat, Feyd-Rautha gasps out the secret hypnotic paralysis word the slave-master promised would freeze his opponent cold. "
            "Instead of locking stiff, the veteran gladiator only bares blood-flecked teeth and drives harder—someone in Barony Keep left the conditioning unfinished or swapped the trigger word altogether. "
            "Above the roaring pit, Baron Vladimir's puffy cheeks drain white while Count Fenring leans forward over the velvet rail with delighted curiosity."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Note how utterly Feyd-Rautha panics the instant his rigged conditioning fails in front of the Landsraad envoy.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "That split-second flash of raw animal terror strips away the myth of the invincible na-Baron; strip away his rigged safeguards and Feyd fights like a cornered jackal rather than a prince.",
                        "next": "b1_a08_e04",
                    },
                    {
                        "text": "Yet even panicked, Feyd finds the vicious presence of mind to hurl grit and lunge low with his white point, proving a cornered jackal still rips arteries if you gloat too early.",
                        "next": "b1_a08_e05",
                    },
                    {
                        "text": "Watching Lady Margot Fenring's eyes narrow at the failed hypnosis uncovers a quiet Bene Gesserit plan: she intends to plant a true Sisterhood trigger inside Feyd himself before she leaves Giedi Prime.",
                        "next": "b1_a04_e04",
                    },
                ],
            },
            {
                "text": "Trace how Princess Irulan's later histories will spin this near-fatal arena blunder against House Harkonnen.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "In Imperial court gossip, a House that cannot even stage its own heir's birthday slaughter loses mystic terror faster than a lost battalion—weakening Harkonnen standing across the entire Landsraad.",
                        "next": "b1_a08_e05",
                    },
                    {
                        "text": "Baron Vladimir's censors will strangle every witness below noble rank before nightfall, ensuring only the Emperor's inner circle learns how close the na-Baron came to dying on his own sand.",
                        "next": "b1_a04_e04",
                    },
                    {
                        "text": "Princess Irulan's subtle phrasing in your smuggled folio shows she already hears whispers from Count Fenring's dispatches—quietly archiving every crack in Baron Vladimir's armor for Kaitain.",
                        "next": "b1_a08_e04",
                    },
                ],
            },
            {
                "text": "Compare crude Harkonnen hypnotic triggers with the deep vocal authority of genuine Bene Gesserit Voice.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sloppy drug-and-suggestion words shatter whenever a handler betrays his master, whereas true Voice reads live physiology in the moment—reminding you why the Sisterhood guards its art so jealously.",
                        "next": "b1_a04_e04",
                    },
                    {
                        "text": "Yet relying on vocal compulsion against a seasoned killer still courts disaster if a single octave slips, urging you never to let esoteric craft replace blade discipline.",
                        "next": "b1_a08_e04",
                    },
                    {
                        "text": "The comparison exposes a hidden warning: Baron Vladimir's fury over the failed word will make Feyd deeply paranoid about verbal commands—immunizing him partly against casual Voice tricks later.",
                        "next": "b1_a08_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e21",
        "title": "Count Fenring's Humming Appraisal in the Imperial Box",
        "prose": (
            "\"Never mistake a stammer or a polite hum for hesitation; the deadliest courier in my father's Imperium spoke in half-sentences only while choosing where to place his knife.\" "
            "—from Count Fenring: A Profile by the Princess Irulan. "
            "As the Atreides gladiator finally collapses from the white blade's venom, slender Count Hasimir Fenring applauds softly beside Lady Margot, murmuring 'hmmm-ah' beneath his ferret-sharp smile. "
            "Every time your prescient memory tries to trace Fenring's silhouette beside the Baron, your inner sight slides off an unsettling, opaque void."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_irulan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Respect the unexplained blankness surrounding Count Fenring and treat him as the single deadliest unknown in the Imperium.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Accepting that your oracle vision has blind spots tempers dangerous hubris, preparing your mind for an enemy who walks outside every timeline you can map from spice-trance.",
                        "next": "b1_a08_e05",
                    },
                    {
                        "text": "Admitting an unseen killer can walk straight through your foresight unsettles your confidence, reminding you that no prophet owns tomorrow completely while men like Fenring draw breath.",
                        "next": "b1_a08_e06",
                    },
                    {
                        "text": "Holding humble stillness lets a stark deduction surface cleanly: Fenring is invisible to prescience because he himself was an almost-Kwisatz Haderach—a genetic eunuch forged from the same Sisterhood dream as you.",
                        "next": "b1_a04_e05",
                    },
                ],
            },
            {
                "text": "Focus on Fenring's diplomatic leverage as Imperial Spice Minister rather than his ghostly aura in vision.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Examining Fenring's official portfolio explains why Baron Vladimir sweats beneath his silks: the Count can audit Arrakeen spice receipts and whisper treason charges straight into Emperor Shaddam's ear.",
                        "next": "b1_a08_e06",
                    },
                    {
                        "text": "Reducing Fenring to a mere Imperial bureaucrat misreads the coil in his shoulders; even Spacing Guild agents visibly step back whenever the Count turns his quiet eyes toward their balcony.",
                        "next": "b1_a04_e05",
                    },
                    {
                        "text": "Cross-checking Fenring's travel seals with Staban Tuek's smuggler logs reveals that the Count privately met a Guild factor in orbit before descending—meaning Kaitain and the Guild already compare notes on Arrakis.",
                        "next": "b1_a08_e05",
                    },
                ],
            },
            {
                "text": "Study the silent finger-language passing between Count Fenring and Lady Margot behind their applauded palms.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three swift Bene Gesserit battle-signs confirm their division of labor: Count Fenring will intimidate Baron Vladimir over Sardaukar rumors while Margot quietly tests and seduces young Feyd-Rautha tonight.",
                        "next": "b1_a04_e05",
                    },
                    {
                        "text": "Their private marital cipher twists standard Sisterhood signs beyond recognition, masking half their verdict on Feyd-Rautha behind affectionate nods and lazy smiles.",
                        "next": "b1_a08_e05",
                    },
                    {
                        "text": "Even through the clipped sign-code, one shocking loyalty shines clear: Hasimir Fenring loves his Bene Gesserit wife fiercely enough to keep her bloodline missions safe even from his lifelong friend the Emperor.",
                        "next": "b1_a08_e06",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Press your spice-trance against the dark ripple around Fenring to map the exact edges of what your oracle cannot see.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You map the boundary of silence itself—a negative silhouette proving prescient vision breaks whenever two hidden potentials collide, planting the first distant seed of what humanity will someday need to escape oracle tyranny.",
                        "next": "b1_a08_e05",
                    },
                    {
                        "text": "Forcing spice-sight against Fenring's blankness snaps back like a bruised optic nerve, leaving migraines dancing behind your temples and confirming that staring harder only deepens the void.",
                        "next": "b1_a04_e05",
                    },
                    {
                        "text": "Just beyond the blank horizon flickers a trembling branch of time: years hence, that exact silent man will stand behind you with a drawn blade and choose mercy for reasons even your oracle cannot compute.",
                        "next": "b1_a08_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e22",
        "title": "The Baron's Wrath in the Slave-Master's Gallery",
        "prose": (
            "Behind sealed blast doors beneath the amphitheater, the celebration curdles into terror. "
            "Baron Vladimir Harkonnen hangs bloated and trembling above the kneeling slave-master, his bass voice quivering with cold fury as he confronts Feyd-Rautha over both the undrugged gladiator and the hidden thigh-needle planted in his own quarters. "
            "To buy back his uncle's mercy, Feyd-Rautha is ordered to walk into the women's slave-quarters alone and execute every attendant who knew of his botched assassination plot."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Measure how Baron Vladimir's blood-lesson binds Feyd-Rautha through shared complicity rather than killing his heir.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The dark logic snaps into focus: by forcing Feyd to slaughter his own confidants personally, Vladimir breaks the boy's secret network while hardening him into a colder, more obedient Harkonnen weapon.",
                        "next": "b1_a08_e06",
                    },
                    {
                        "text": "Yet blood-lessons breed deeper poison; forcing an ambitious nephew to butcher his own pleasure-house merely teaches Feyd to hide his next assassination attempt far more carefully.",
                        "next": "b1_a08_e07",
                    },
                    {
                        "text": "Checking the gallery guard shift reveals an irony Vladimir missed: Baron Harkonnen spared Thufir Hawat from the purge solely because he thinks the old Mentat exposed the plot rather than engineered it.",
                        "next": "b1_a04_e06",
                    },
                ],
            },
            {
                "text": "Examine the tortured slave-master's confession to see how deeply Harkonnen paranoia now paralyzes Barony Keep.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The dying handler's delirious babble implicates six innocent supply officers, triggering a week of purges that paralyzes Barony logistics and starves Rabban's Arrakeen garrisons of fresh spare parts.",
                        "next": "b1_a08_e07",
                    },
                    {
                        "text": "Bloody purges terrify your own informants on Giedi Prime as well, forcing two of Staban Tuek's best courier contacts into deep hiding until the interrogation chambers fall silent.",
                        "next": "b1_a04_e06",
                    },
                    {
                        "text": "Reading the transcript's final line confirms Hawat's masterstroke: the slave-master died swearing he acted alone out of spite, leaving Vladimir completely blind to the true puppeteer standing behind his suspensor chair.",
                        "next": "b1_a08_e06",
                    },
                ],
            },
            {
                "text": "Contrast House Harkonnen's devouring dynasty with the fierce trust that held House Atreides together on Caladan.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Remembering how Duke Leto inspired men to die willingly rather than under torture anchors your spirit against becoming a mirror of the Baron as war drags you toward imperial ruthlessness.",
                        "next": "b1_a04_e06",
                    },
                    {
                        "text": "Even bright Caladan honor could not stop one broken doctor from selling out your father—a harsh reminder that love without vigilance falls quickly in a universe ruled by Great Houses.",
                        "next": "b1_a08_e06",
                    },
                    {
                        "text": "A sober thought settles quietly in your chest: one day your own desert followers will kill in your name with the same terrifying certainty unless you guard what separates devotion from slavery.",
                        "next": "b1_a08_e07",
                    },
                ],
            },
            {
                "text": "[MENTAT] Reconstruct the exact sequence of leaks inside the gallery to prove how Hawat survived both the Baron and Feyd.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your reconstruction lays bare a breathtaking Mentat tightrope: Hawat tipped Vladimir just late enough to terrify him, saved Feyd just enough to earn his gratitude, and left uncle and nephew permanently poisoned against each other.",
                        "next": "b1_a08_e06",
                    },
                    {
                        "text": "Modeling three overlapping lies simultaneously reveals how razor-thin Thufir's margin has grown—one slip of his poisoned tongue and Vladimir will withhold his antidote before dawn.",
                        "next": "b1_a04_e06",
                    },
                    {
                        "text": "At the dead center of the probability tree gleams a chilling prize: Baron Vladimir now trusts Hawat's survival instincts more than his own kin, handing an Atreides loyalist the keys to Harkonnen high strategy.",
                        "next": "b1_a08_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e23",
        "title": "Hawat's Whispered Wedge Between Uncle and Heir",
        "prose": (
            "Later that blood-slick evening, Thufir Hawat finds young Feyd-Rautha wiping pale wrists in an empty corridor while Baron Vladimir bathes two decks above. "
            "With grandfatherly gravity and sapho-darkened lips, the captive Mentat murmurs that the Baron grows old, suspicious, and dangerous—yet also hints how easily a patient heir might inherit Dune and the Imperium alike. "
            "Every word is calibrated like a clockmaker's spring to keep both Harkonnens leaning over the abyss while Hawat guides their footing."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_harkonnen",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Trust Thufir Hawat's long poison-game to hollow House Harkonnen from within without risking an early rescue.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Leaving the old Master of Assassins to finish his masterpiece lets internal distrust paralyze Giedi Prime's reinforcement schedules throughout the crucial months while your desert legions prepare.",
                        "next": "b1_a08_e07",
                    },
                    {
                        "text": "Abandoning a loyal mentor to rot under Harkonnen poison cuts deep against Atreides fidelity, leaving you haunted by whether grand strategy is slowly turning you as cold as Baron Vladimir.",
                        "next": "b1_a08_e08",
                    },
                    {
                        "text": "Your patience pays an unforeseen dividend: blinded by paranoia toward his nephew, Baron Vladimir cancels three scouting frigates bound for Arrakis's southern erg to keep elite guards near his own bed.",
                        "next": "b1_a04_e07",
                    },
                ],
            },
            {
                "text": "Authorize Staban Tuek's deepest off-world runners to smuggle a single Atreides signet-coded truth back to Hawat.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A slim micro-dot carrying Duke Leto's private childhood cipher travels out aboard a Guild spice freighter, carrying the fragile hope that Hawat will learn Jessica's innocence before the end.",
                        "next": "b1_a08_e08",
                    },
                    {
                        "text": "Tuek warns bluntly that smuggling messages into Barony Keep costs five times its weight in melange and still risks alerting Harkonnen counter-spies that Paul Atreides breathes.",
                        "next": "b1_a04_e07",
                    },
                    {
                        "text": "Unknown to your smugglers, the Guild courier carrying your micro-dot passes through Princess Irulan's intelligence screen first—putting Kaitain's sharpest historian quietly on your trail.",
                        "next": "b1_a08_e07",
                    },
                ],
            },
            {
                "text": "Amplify Hawat's wedge by feeding Carthag rumors that Baron Vladimir plans to disinherit Feyd in favor of Rabban.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Planted whispers race from Arrakeen cantinas straight up the Guild mail-chutes to Giedi Prime, inflaming Feyd-Rautha's jealousy until he demands immediate command privileges that alarm his uncle.",
                        "next": "b1_a04_e07",
                    },
                    {
                        "text": "Baron Vladimir's seasoned spymasters smell external tampering in the sudden wave of identical Carthag rumors, tightening interrogation nets across your desert smuggler contacts.",
                        "next": "b1_a08_e07",
                    },
                    {
                        "text": "The rumor backfires in an ironic direction: alarmed that his nephews are squabbling before Imperial observers, Baron Vladimir summons Lady Margot Fenring closer to broker peace—accelerating Sisterhood plans for Feyd.",
                        "next": "b1_a08_e08",
                    },
                ],
            },
            {
                "text": "[VOICE] Distill Hawat's gentle cadence with Feyd into a vocal mirror showing how flattery disarms ruthless vanity faster than threats.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Blending Hawat's Mentat phrasing with Bene Gesserit vocal resonance sharpens a devastating diplomatic instrument—teaching you how to let prideful adversaries talk themselves into your trap while believing they command the room.",
                        "next": "b1_a08_e07",
                    },
                    {
                        "text": "Mastering manipulative gentleness carries a quiet venom of its own; Jessica's warnings echo in your ear that rulers who turn every conversation into a vocal snare soon forget how to hear honest counsel.",
                        "next": "b1_a04_e07",
                    },
                    {
                        "text": "Your vocal study reveals why Feyd listens so hungrily to an old Atreides prisoner: beneath Harkonnen cruelty, the boy is starved for any elder who speaks to him without dripping contempt.",
                        "next": "b1_a08_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a07_e24",
        "title": "Black Sand, Guild Couriers, and the Coming Squeeze",
        "prose": (
            "Dawn breaks copper-red above Staban Tuek's basalt spur as the final decoded Giedi Prime spools cool beside your stillsuit chest-plate. "
            "Every thread now converges across the stars: Lady Margot Fenring moves toward Feyd-Rautha's bedchamber, Count Fenring whispers Imperial warnings beneath the Baron's suspensors, Thufir Hawat plays his poisoned endgame, and Beast Rabban tightens his iron fist over Carthag and Arrakeen. "
            "Outside the sanctuary seal, desert wind scours the stone, waiting for Muad'Dib's next strike."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Seal a formal intelligence pact with Staban Tuek and march straight toward monitoring Fenring and Rabban's squeeze.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Staban clasps your wrist in solemn smuggler truce, opening every off-world courier channel from Giedi Prime to Kaitain so you can track Lady Fenring's seduction and Rabban's crumbling hold on Arrakeen.",
                        "next": "b1_a08_e08",
                    },
                    {
                        "text": "Tuek signs the water-and-spice compact reluctantly, warning that aligning openly with a desert rebel puts every smuggler crew in the crosshairs of Spacing Guild enforcers.",
                        "next": "b1_a08_e01",
                    },
                    {
                        "text": "As the seal dries, Tuek slips one last unlabelled reel into your pack—rumors of an orbital Guild bribe keeping Arrakis blind while the Baron's desperation mounts toward open crisis.",
                        "next": "b1_a04_e08",
                    },
                ],
            },
            {
                "text": "Turn back into the deep-erg rock ridges to harden your desert blades before confronting Imperial spies.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Leaving the smugglers' damp caves behind, you step back onto clean desert grit where crysknives, water-discipline, and the honest weight of Sietch Tabr outweigh every palace whisper on Giedi Prime.",
                        "next": "b1_a04_e08",
                    },
                    {
                        "text": "Turning away from off-world intelligence channels risks flying blind while Count Fenring and the Bene Gesserit reshape House Harkonnen's bloodline behind your back.",
                        "next": "b1_a08_e01",
                    },
                    {
                        "text": "Even as sand swallows your footprints, the decoded spools hum in memory—reminding you that the fight in the deep erg and the poison games of Barony Keep are halves of one single war.",
                        "next": "b1_a08_e08",
                    },
                ],
            },
            {
                "text": "Transmit a sharp spice-quota ultimatum through the Guild courier to force Baron Vladimir and Emperor Shaddam into the open.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your calculated threat ripples across orbital channels like thunder beneath dry clouds, daring House Harkonnen and the Lion Throne alike to discover who truly rules the spice of Arrakis.",
                        "next": "b1_a08_e01",
                    },
                    {
                        "text": "Pressing the Guild so brazenly draws furious counter-pressure from orbital factors, who double Rabban's emergency transport discounts and accelerate Imperial scrutiny of your desert sanctuaries.",
                        "next": "b1_a08_e08",
                    },
                    {
                        "text": "The ultimatum reaches far more ears than you intended: across a thousand light-years, both Princess Irulan and Lady Margot Fenring recognize the unmistakable Atreides hand moving beneath the Fremen veil.",
                        "next": "b1_a04_e08",
                    },
                ],
            },
        ],
    },
]
