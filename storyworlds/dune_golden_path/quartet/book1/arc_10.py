"""Dune · Book I of The Golden Path — Arc 10: Crucible of Disciplines.

24 bespoke SweepWeave 0.1.9 encounters (b1_a10_e01 .. b1_a10_e24) weaving the
Bene Gesserit Voice, Weirding Way combat kata, Mentat probability trees,
spice-trance prescience, Other Memory harmonies, and grandfather sandworm riding.
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b1_a10_e01",
        "title": "The Pitch of Command",
        "prose": (
            '"The Voice is not volume; it is the exact hinge where a listener\'s fear meets obedience." '
            "—from the Manual of Muad'Dib by Princess Irulan. "
            "Inside Tabr's acoustic wind-trap gallery, dry air hums like a taut wire. Lady Jessica stands "
            "behind a suspicious Fremen water-guard whose knuckles whiten around his crysknife. Beside the "
            "moisture seal, Chani watches Paul's throat for the slightest hint of off-world sorcery. One "
            "wrong resonance will fracture desert trust before the lesson ends."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Speak in plain Fremen water-law cadence, refusing to twist the guard's nerves with Bene Gesserit harmonics.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "The water-guard lowers his milky blade with crisp respect, recognizing custom over compulsion, while Chani's shoulder relaxes beside the seal and Jessica silently notes your deliberate restraint.",
                        "next": "b1_a10_e09",
                    },
                    {
                        "text": "The guard scoffs at a soft-voiced duke reciting desert etiquette, forcing Jessica to step closer with a cold stare that makes Chani's fingers drift toward her own knife.",
                        "next": "b1_a10_e10",
                    },
                    {
                        "text": "Your plain cadence calms the guard, yet Jessica's narrowed gaze reveals she heard an accidental overtone slip beneath your words—proof the Sisterhood's conditioning already speaks through you.",
                        "next": "b1_a10_e11",
                    },
                ],
            },
            {
                "text": "Ask Jessica to isolate the guard's defensive register aloud so both you and Chani study the technique openly.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Jessica dissects the man's clipped breathing like a dry anatomical chart, turning feared witchcraft into repeatable discipline that Chani watches with fierce, pragmatic hunger for combat advantage.",
                        "next": "b1_a10_e10",
                    },
                    {
                        "text": "The guard bristles at being examined like a trapped jerboa, snapping his hood shut as Jessica reprimands you in Galach for blunting a secret weapon with public explanation.",
                        "next": "b1_a10_e11",
                    },
                    {
                        "text": "Jessica obliges with clinical grace, yet omits the deepest nerve-pitch from her lecture—and Chani catches the half-truth in the sudden stillness of your mother's jaw.",
                        "next": "b1_a10_e09",
                    },
                ],
            },
            {
                "text": "Test a subtle calming undertone buried inside a formal greeting, watching only the guard's pulse at his collar.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "His thumb eases off the crysknife pommel on your third syllable, leaving him convinced the calm arose from his own discipline while Jessica inclines her head in rare approval.",
                        "next": "b1_a10_e11",
                    },
                    {
                        "text": "The undertone catches too high on the rock echo, snapping the guard's head up in startled anger until Chani intervenes to blame the howling wind-trap shaft.",
                        "next": "b1_a10_e09",
                    },
                    {
                        "text": "The guard obeys without realizing why, yet Chani whispers afterward that your voice sounded briefly like a Reverend Mother's—a chill warning that desert ears miss very little.",
                        "next": "b1_a10_e10",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop your timbre into the exact basalt resonance of his childhood sietch and command his blade back into its sheath.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The crysknife slides home before his conscious mind finishes the thought; awe flickers across Jessica's pale eyes as she realizes your pitch calibration has surpassed her own drills.",
                        "next": "b1_a10_e09",
                    },
                    {
                        "text": "His hand jerks toward the sheath and halts halfway, fighting your sonic hook with bloody stubbornness while Chani steps between you both to break the suffocating pressure.",
                        "next": "b1_a10_e10",
                    },
                    {
                        "text": "The guard bows deeply, whispering the sacred name Lisan al-Gaib—confirming Jessica's silent fear that mastering the Voice in this cavern feeds the very fanaticism you hope to leash.",
                        "next": "b1_a10_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e02",
        "title": "Steps Inside the Shield",
        "prose": (
            "Above Sietch Tabr's moisture seals, orange glowglobes throw elongated shadows across the stone "
            "sparring terrace. Stilgar stands with folded arms while twelve young Fedaykin watch Paul trace "
            "the swift closing footwork Duncan Idaho once drilled into him on Caladan—and later taught "
            "Stilgar's scouts before the Harkonnen fall. Without Holtzman shields in the deep desert, speed "
            "alone decides who keeps their water, yet prana-bindu muscle bursts demand nerve control harsher "
            "than any swordmaster's ring."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Fuse Duncan's Ginaz feint with desert lunges, teaching the Fedaykin to strike before a Sardaukar shield drops.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "The young fighters grasp the rhythm within ten exchanges, their stillsuit boots whispering across basalt as Stilgar murmurs that Duncan Idaho's blade still guards House Atreides.",
                        "next": "b1_a10_e10",
                    },
                    {
                        "text": "Two Fedaykin overcommit on the foreign half-turn and collide hard against the stone rim, drawing a blunt growl from Stilgar about off-world tricks costing desert blood.",
                        "next": "b1_a10_e11",
                    },
                    {
                        "text": "Their lethal precision draws cheers from the gallery, yet you notice the youths mimicking Duncan's killing finish with religious fervor—turning a defensive art into a crusade.",
                        "next": "b1_a10_e12",
                    },
                ],
            },
            {
                "text": "Drill only defensive parries and breath economy so the troop survives Imperial legions without chasing bloody glory.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Stilgar nods approvingly as the youths learn to conserve sweat and stance inside protracted pressure, transforming eager hotheads into patient, unbreakable guardians of their sietch.",
                        "next": "b1_a10_e11",
                    },
                    {
                        "text": "Restless fighters mutter that water-cautious footwork will never break Carthag's walls, testing your authority until you parry three rapid strikes without leaving your chalk circle.",
                        "next": "b1_a10_e12",
                    },
                    {
                        "text": "The drill quiets the room, yet you catch Stilgar quietly drilling a veteran aside in the deadlier closing strike—proof the Naib plans a sharper war than you promised.",
                        "next": "b1_a10_e10",
                    },
                ],
            },
            {
                "text": "Strip away Ginaz elegance entirely and match Stilgar's brutal close-quarters rock-fighting tempo shoulder to shoulder.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Bruised ribs and sharp desert laughter seal your place among the troop as Stilgar declares you finally fight like a man who trusts sand more than steel.",
                        "next": "b1_a10_e12",
                    },
                    {
                        "text": "Abandoning Duncan's balanced guard leaves your flank exposed to a low sweeping kick, reminding your aching ribs why House Atreides paid dearly for Ginaz training.",
                        "next": "b1_a10_e10",
                    },
                    {
                        "text": "The Fremen hail your ferocity, yet in the mirror of Stilgar's dark eyes you glimpse how easily Usul can swallow the last trace of Caladan's mercy.",
                        "next": "b1_a10_e11",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Ignite full prana-bindu acceleration across the terrace, disarming three lunging Fedaykin inside a single indrawn breath.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three wrapped blades clatter against the rock before the first fighter finishes pivoting; Stilgar stares in hushed wonder, recalling Duncan's promise that no Sardaukar could match this speed.",
                        "next": "b1_a10_e10",
                    },
                    {
                        "text": "Your burst tears a calf muscle fiber on loose grit, forcing you to mask the sharp tremor while Stilgar shrewdly notes that lightning still bleeds when it slips.",
                        "next": "b1_a10_e11",
                    },
                    {
                        "text": "The disarmed fighters drop to one knee crying out the name of the Mahdi, revealing that superhuman combat speed makes you less their teacher and more their idol.",
                        "next": "b1_a10_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e03",
        "title": "The Sapho Ledger of Raids",
        "prose": (
            "By the yellow hiss of a spice-oil lamp, captured Harkonnen harvester manifests lie weighed down "
            "with river pebbles from Tabr's cisterns. Stilgar traces two crawler tracks across the northern "
            "bleed with a scarred thumbnail while Jessica watches Paul's eyes widen into Mentat abstraction. "
            "Thufir Hawat taught that every raid alters the enemy's appetite three moves ahead. Burn the "
            "spice crawlers now and Beast Rabban starves—or sends Sardaukar hunting south for every hidden "
            "water-catchment qanat."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Map a surgical interdiction of carryall wing-crews that stalls spice output without provoking a southern purge.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Stilgar admires the clean water-economy of crippling carryalls instead of wasting Fedaykin against gunships, while Jessica approves the quiet squeeze on Harkonnen Guild quotas.",
                        "next": "b1_a10_e11",
                    },
                    {
                        "text": "Stilgar objects that half-measures let Rabban reinforce his garrisons, tapping the crimson supply tallies until you concede a second raid along the windward ridge.",
                        "next": "b1_a10_e12",
                    },
                    {
                        "text": "Your restrained calculus saves southern sietches today, yet Jessica whispers that choking spice gradually will still force Emperor Shaddam's personal armada straight into Arrakeen orbit.",
                        "next": "b1_a10_e13",
                    },
                ],
            },
            {
                "text": "Urge relentless crawler ambushes across every northern sector to break Rabban's grip before fresh legions land.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Stilgar strikes the stone table in fierce agreement, sketching interlocking troop corridors that turn the northern erg into a furnace for every off-world spice-hunter.",
                        "next": "b1_a10_e12",
                    },
                    {
                        "text": "Jessica challenges your attrition curves aloud, forcing you to acknowledge how many water-brothers and hidden southern nurseries Rabban's blind artillery retaliation could bury.",
                        "next": "b1_a10_e13",
                    },
                    {
                        "text": "Stilgar embraces the offensive, yet you catch him omitting three southern qanats from your shared map—proof the Naib still keeps tribal secrets from his young Mentat.",
                        "next": "b1_a10_e11",
                    },
                ],
            },
            {
                "text": "Divert raided spice stockpiles directly to the Spacing Guild smugglers to buy continued silence over the deep south.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Both Stilgar and Jessica recognize the cold utility of feeding the Guild's addiction while your greening nurseries grow safely behind an unblinking orbital blindfold.",
                        "next": "b1_a10_e13",
                    },
                    {
                        "text": "Stilgar spits beside the lamp at the thought of enriching smuggler parasites, warning that Fremen blood should never subsidize the cowards who orbit above the storm.",
                        "next": "b1_a10_e11",
                    },
                    {
                        "text": "The bribe buys months of sky-darkness, yet the ledgers quietly reveal a deeper hook: the more melange you steer toward Navigators, the tighter their fate locks onto yours.",
                        "next": "b1_a10_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Enter full projection trance and compute the exact four-season spice deficit that forces Baron Harkonnen into bankruptcy.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Numbers snap into crystalline relief: three targeted crawler losses per month bleed Harkonnen coffers dry without triggering Imperial panic, leaving Stilgar stunned by your cold precision.",
                        "next": "b1_a10_e11",
                    },
                    {
                        "text": "Your equations snag on an unaccounted CHOAM subsidy from Kaitain, forcing Jessica to supply the political variable your purely mechanical Mentat lattice could not deduce alone.",
                        "next": "b1_a10_e12",
                    },
                    {
                        "text": "The finished probability tree proves triumph is mathematically certain—yet every branch ends in the same burning silhouette of green-and-black Atreides banners marching across alien worlds.",
                        "next": "b1_a10_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e04",
        "title": "Dunes Beneath Closed Lids",
        "prose": (
            '"To know the future is to become trapped by its edges, unless one learns how time breathes like sand." '
            "—from Arrakis Awakening by Princess Irulan. "
            "In the narrow woven-rug cleft off Tabr's coffee hall, melange saturates every breath until the "
            "rock walls thin into shimmering dunes of probability. Chani grips Paul's forearm as a waking "
            "trance drags him across branching seasons—a throne of bone, a drowned desert, a blade waiting "
            "in silence. Nearby, Jessica waits to learn whether her son rules his visions or drowns in them."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Anchor yourself to the calluses of Chani's palm and pull back from the spice current before certainty hardens.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Her dry warmth hauls you cleanly back into the scent of bitter spice-coffee, preserving human surprise even as Jessica frowns at the prophetic data you let slip away.",
                        "next": "b1_a10_e12",
                    },
                    {
                        "text": "Wrenching loose mid-wave leaves your temples throbbing with ghost-images of burning cities, forcing Chani to cool your brow with a damp rag while murmuring against dark dreams.",
                        "next": "b1_a10_e13",
                    },
                    {
                        "text": "You choose the present over the oracle, yet Chani's steady eyes darken as she realizes you recoiled not from madness—but from a specific grief involving her own name.",
                        "next": "b1_a10_e14",
                    },
                ],
            },
            {
                "text": "Dictate every shimmering branch aloud to Jessica so Bene Gesserit scrutiny can sift omen from mere fear.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Jessica sorts your fractured impressions with calm rigor, separating genuine tactical threats from fevered metaphor while Chani listens in guarded silence beside the doorway.",
                        "next": "b1_a10_e13",
                    },
                    {
                        "text": "Speaking the futures aloud makes Chani flinch as though you summoned ill luck into the sietch, driving a subtle wedge between desert intuition and Sisterhood analysis.",
                        "next": "b1_a10_e14",
                    },
                    {
                        "text": "Jessica records every detail with practiced neutrality, yet her sudden intake of breath reveals she heard an omen touching the Sisterhood's breeding plan that she refuses to explain.",
                        "next": "b1_a10_e12",
                    },
                ],
            },
            {
                "text": "Follow only the quietest, least violent thread through the dunes, searching for a narrow corridor free of jihad.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "A razor-thin ridge of mercy gleams between roaring oceans of flame; you memorize its markers while Chani exhales softly, sensing the terrible tension leave your shoulders.",
                        "next": "b1_a10_e14",
                    },
                    {
                        "text": "Every gentle turn collapses back into blood the instant your own death enters the equation, leaving your palms cold with salt sweat under Chani's worried gaze.",
                        "next": "b1_a10_e12",
                    },
                    {
                        "text": "You glimpse a peaceful path where you abandon Arrakis altogether—yet Jessica watches your jaw tighten and guesses the price of mercy would be surrendering Chani to the Baron.",
                        "next": "b1_a10_e13",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Hold your awareness open across three simultaneous time-crests, mapping where hidden forces bend the future.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "Time parts like wind-blown dust, revealing the exact shadow cast by Guild Navigators and an unnamed prescient rival; Jessica whispers that no human mind has ever seen so far.",
                        "next": "b1_a10_e12",
                    },
                    {
                        "text": "The triple sight blinds you for ten agonizing heartbeats until Chani's sharp slap snaps you back to the cavern floor, blood beading faintly beneath your nostrils.",
                        "next": "b1_a10_e13",
                    },
                    {
                        "text": "You trace the shimmering architecture of survival millennia ahead—and recoil in cold dread as you realize the clearest path demands a metamorphosis far crueler than mere conquest.",
                        "next": "b1_a10_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e05",
        "title": "Chorus in the Water-Vault",
        "prose": (
            "Far beneath Tabr's living halls, damp stone arches encircle the silent water cisterns where "
            "Sayyadina chants still linger in the air. Lady Jessica sits cross-legged on a black mat, "
            "guiding Paul toward the quiet harmonic threshold that borders Reverend Mother memory. Beside "
            "her knee sits pre-born Alia, barely beyond infancy yet fixing Paul with ancient, unblinking "
            "eyes—humming a lullaby no living soul on Arrakis has sung in twelve generations."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Draw a firm mental perimeter around your own boyhood memories before letting any ancestral murmur approach.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "The memory of Caladan's surf steadies your center like bedrock, allowing distant voices to brush the edge of awareness without eroding your name while Jessica breathes in deep relief.",
                        "next": "b1_a10_e13",
                    },
                    {
                        "text": "Your rigid walls shut out the murmur completely, making Alia giggle in an eerie grandmother's cadence as she teases that a frightened boy cannot hear the ocean behind a locked door.",
                        "next": "b1_a10_e14",
                    },
                    {
                        "text": "Your boundary holds firm, yet Jessica's pale fingers tighten around Alia's sleeve—betraying her terror that your sister never possessed a childhood self to build such walls at all.",
                        "next": "b1_a10_e15",
                    },
                ],
            },
            {
                "text": "Invite Jessica to share the maternal lineage cadence aloud so you anchor your breath to her tested Reverend Mother poise.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Her resonant humming aligns your nerve pathways with generations of Bene Gesserit discipline, turning chaotic ancestral static into an orderly gallery of counsel beneath the vault.",
                        "next": "b1_a10_e14",
                    },
                    {
                        "text": "The Sisterhood's rhythm clashes violently with the male-line shadow waiting behind your eyes, snapping you upright in coughing discomfort while Jessica pales at the unseen barrier.",
                        "next": "b1_a10_e15",
                    },
                    {
                        "text": "Jessica guides you with tender mastery, yet Alia whispers an archaic Harkonnen proverb between breaths—reminding you both of the darker bloodline Jessica would rather lock away forever.",
                        "next": "b1_a10_e13",
                    },
                ],
            },
            {
                "text": "Turn directly to Alia and ask whose ancient voice she is humming, treating the pre-born child as an equal witness.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Alia's solemn face brightens with fierce gratitude as she names a forgotten Fremen water-mother, bridging your isolation while Jessica marvels at the fragile bond uniting her children.",
                        "next": "b1_a10_e15",
                    },
                    {
                        "text": "Jessica sharply breaks the exchange, warning that indulging Alia's antique speech feeds the perilous crowd clamoring inside a mind forged too early in the Water of Life.",
                        "next": "b1_a10_e13",
                    },
                    {
                        "text": "Alia answers with uncanny precision, yet for one chilling heartbeat her voice deepens into an arrogant male baritone—a phantom hunger waiting patiently behind her child's smile.",
                        "next": "b1_a10_e14",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Open a measured resonance channel across both ancestral streams while holding Alia's tiny wrist as your tether.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.07,
                "reactions": [
                    {
                        "text": "A choir of dead strategists and Sayyadinas aligns in lucid harmony without drowning your will; Alia stops shivering and Jessica stares in hushed recognition of a balance no Sister has achieved.",
                        "next": "b1_a10_e13",
                    },
                    {
                        "text": "The twin currents roar louder than a sandstorm, forcing you to sever the link abruptly as tears slip down Alia's cheeks and the cistern ripples with your ragged exhalation.",
                        "next": "b1_a10_e14",
                    },
                    {
                        "text": "Through the clear harmonic bridge, you recognize that the ancestors do not merely advise—they bargain for resurrection, and Alia is already negotiating terms you cannot yet hear.",
                        "next": "b1_a10_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e06",
        "title": "Thumper on the Slipface",
        "prose": (
            "Before the first merciless flare of sun clears the Habbanya ridge, Stilgar kneels beside Paul "
            "on the windward slipface. The sand smells faintly of cinnamon and ozone. Stilgar places two "
            "curved crystal maker hooks in Paul's gauntleted hands and sets a spring-wound thumper beside "
            "his knee. Beyond the crest, Chani checks the wind-vane and scans the southern erg. Calling "
            "Shai-Hulud is never a trick of muscles; it is an act of reading the living desert's pulse."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Press your bare fingertips into the cool sand first, timing the thumper's stake to the faint deep-erg vibration.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Stilgar grins beneath his filter mask as the distant mound breaks surface exactly where you predicted, praising your patience for listening to the Maker before issuing any summons.",
                        "next": "b1_a10_e14",
                    },
                    {
                        "text": "Shifting surface grit deceives your palm, misjudging the worm's bearing by forty paces until Chani whistles sharply and drags you back toward firm bedrock.",
                        "next": "b1_a10_e15",
                    },
                    {
                        "text": "The sandworm turns cleanly toward your beat, yet Stilgar mutters a solemn prayer—convinced only a prophet favored by Shai-Hulud could read the deep currents so quickly.",
                        "next": "b1_a10_e16",
                    },
                ],
            },
            {
                "text": "Plant the thumper aggressively on the lower apron to draw a swift juvenile maker for rapid hook-placement practice.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "A lean hundred-meter worm bursts cleanly across the apron, letting you rehearse hook leverage against its rim while Chani applauds your swift, fearless footwork.",
                        "next": "b1_a10_e15",
                    },
                    {
                        "text": "The sharp thumping draws a bad-tempered territorial bull far too close to the rock spur, forcing Stilgar to fire a decoy charge to turn its snapping jaws aside.",
                        "next": "b1_a10_e16",
                    },
                    {
                        "text": "You master the hook angle swiftly, yet Chani quietly reminds you afterward that forcing the Maker into drill-servitude echoes the Imperial arrogance Fremen despise.",
                        "next": "b1_a10_e14",
                    },
                ],
            },
            {
                "text": "Hold the thumper uncocked and study Chani's wind-and-sandwalk signals until every movement wastes zero moisture.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "By noon your stillsuit catchpockets remain nearly dry and your arrhythmic stride blends seamlessly into wind-ripples, earning a rare double tap of respect from Stilgar's fist.",
                        "next": "b1_a10_e16",
                    },
                    {
                        "text": "Stilgar grows impatient with cautious rehearsal, reminding you that a Naib who only studies tracks never earns the hooks before the assembled council of the sietches.",
                        "next": "b1_a10_e14",
                    },
                    {
                        "text": "Chani drills you with fierce warmth, yet you notice her eyes lingering on the eastern horizon—weighing how soon desert discipline must serve an off-world war.",
                        "next": "b1_a10_e15",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Set a staggered double-beat rhythm with your boot heel and thumper, steering the distant sand-wave directly to your spur.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.06,
                "reactions": [
                    {
                        "text": "The colossal ridge of dust curves cleanly like a living ship answering a helm; Stilgar lowers his binoculars in stunned silence while Chani laughs aloud with wild pride.",
                        "next": "b1_a10_e14",
                    },
                    {
                        "text": "Two competing worms answer the double cadence from opposite flanks, forcing a hair-raising sprint up the scree slope while Stilgar shouts curses over the roaring gravel.",
                        "next": "b1_a10_e15",
                    },
                    {
                        "text": "The Maker glides past your stone perch in uncanny obedience, and you catch Stilgar whispering to Chani that the desert itself now bends to Muad'Dib's heel.",
                        "next": "b1_a10_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e07",
        "title": "Breath of the Slow Blade",
        "prose": (
            "In a sun-bleached basin tucked behind Tabr's upper wind-traps, Chani wraps rawhide guards "
            "around two milk-white crysknives. Twice already her darting desert thrust has scored chalk "
            "across Paul's stillsuit ribs, punishing the half-second hesitation trained into him for "
            "shielded Caladan duels. In his memory, Duncan Idaho's voice still warns that a blade-master "
            "who carries old habits into new terrain dies before he hears the whistle of steel."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_chani",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Shed the slow-blade deceleration completely and match Chani's explosive, shieldless desert strikes beat for beat.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Your wrapped blade finally meets hers in mid-lunge with a crisp crack of rawhide; Chani flashes a fierce grin, welcoming the warrior emerging from beneath the duke's cloak.",
                        "next": "b1_a10_e15",
                    },
                    {
                        "text": "Abandoning your guard too hastily lets Chani hook your ankle on loose scree, planting you flat on your shoulders while she mocks off-world impatience.",
                        "next": "b1_a10_e16",
                    },
                    {
                        "text": "You match her desert speed effortlessly, yet an echo of Duncan's warning pricks your mind—reminding you that Sardaukar behind active shields will exploit that very recklessness.",
                        "next": "b1_a10_e09",
                    },
                ],
            },
            {
                "text": "Blend Duncan's angled Ginaz footwork with a snapping wrist release so you switch seamlessly between shielded and open combat.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Chani's third thrust skims past empty air as your pivot carries you inside her reach; she nods with keen respect, demanding you show her the same Ginaz turn.",
                        "next": "b1_a10_e16",
                    },
                    {
                        "text": "The hybrid timing stalls halfway through the pivot, earning a stinging flat-blade tap across your forearm as Chani insists indecisive muscles belong to dead men.",
                        "next": "b1_a10_e09",
                    },
                    {
                        "text": "You hold both doctrines in crisp equilibrium, yet Chani pauses with a quiet frown—sensing you still keep one mental foot on distant Caladan even while fighting beside her.",
                        "next": "b1_a10_e15",
                    },
                ],
            },
            {
                "text": "Drop your guard intentionally for one exchange to read Chani's shoulder-telegraph purely through Bene Gesserit nerve observation.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Catching the microscopic twitch beneath her collarbone, you sidestep cleanly and tap her wrist—drawing an astonished laugh and a playful oath to break your witch-eyes next bout.",
                        "next": "b1_a10_e09",
                    },
                    {
                        "text": "Chani reads your trap before you finish inhaling and snaps a dust-cloud into your eyes, proving desert guile rarely respects neat off-world diagnostics.",
                        "next": "b1_a10_e15",
                    },
                    {
                        "text": "You read her strike before she moves, yet a flicker of unease crosses her face—wondering whether the man she loves sees her body as flesh or as predictable machinery.",
                        "next": "b1_a10_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e08",
        "title": "Interrogation of the Broken Ornithopter",
        "prose": (
            "Inside a rock-roofed hangar draped in camouflage netting, a downed Harkonnen scout craft ticks "
            "as its wing-vanes cool. Its captive pilot kneels bound with spice-fiber cord, bruised and "
            "reek-stained with terror. Stilgar stands beside the deathstill doorway, waiting for a brief "
            "word to claim the man's water for the sietch. Paul watches the pilot's darting pupils instead—"
            "a live instrument for testing Mentat deception-analysis against House Harkonnen's brutal "
            "fear-conditioning."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Cross-examine his patrol timing with calm Mentat logic, isolating truthful gaps from rehearsed Harkonnen lies.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Watching his pulse skip on fuel-depot names, you extract three fresh Sardaukar landing coordinates without laying a hand on him, impressing even Stilgar's skeptical veterans.",
                        "next": "b1_a10_e16",
                    },
                    {
                        "text": "The pilot shrieks Baron Harkonnen's conditioned cover story until froth flecks his lips, prompting Stilgar to scoff that soft questions waste precious daylight.",
                        "next": "b1_a10_e09",
                    },
                    {
                        "text": "Your cold questioning cracks him wide open—yet the terrified pilot mistakes your clinical detachment for the Baron's own cruelty, chilling you with the unwelcome mirror.",
                        "next": "b1_a10_e10",
                    },
                ],
            },
            {
                "text": "Offer the pilot his life and an unmarked desert water-skin in exchange for the truth about Rabban's Carthag garrisons.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Unaccustomed to mercy from any master, the pilot breaks into sobbing candor and sketches Carthag's outer sensor blind spots in the cave dust before Stilgar's startled eyes.",
                        "next": "b1_a10_e09",
                    },
                    {
                        "text": "Stilgar steps forward to block your promise, reminding you sharply that Tabr's water belongs to the tribe and no Harkonnen spy leaves a hidden sietch alive.",
                        "next": "b1_a10_e10",
                    },
                    {
                        "text": "The captive spills genuine supply numbers to earn mercy, yet a subtle tremor in his left eyelid warns your Mentat eye that he still conceals a Guild courier beacon in his boot.",
                        "next": "b1_a10_e16",
                    },
                ],
            },
            {
                "text": "Yield the interrogation to Stilgar's harsh desert judgment, studying only the ornithopter's flight-log crystals yourself.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Stripping the scorched telemetry crystal reveals the exact barometric shear patterns Harkonnen spotters fear most, while Stilgar enforces sietch law without interference.",
                        "next": "b1_a10_e10",
                    },
                    {
                        "text": "Half the data crystal melted in the crash, leaving you empty-handed while the captive's defiant curses echo down the hangar toward the deathstill.",
                        "next": "b1_a10_e16",
                    },
                    {
                        "text": "You recover clean flight vectors from the wreckage, yet turning your back on the prisoner's fate teaches Stilgar that Duke Leto's son can stomach Harkonnen ruthlessness when convenient.",
                        "next": "b1_a10_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e09",
        "title": "Two Voices in One Throat",
        "prose": (
            "Shouting shakes the hanging prayer-rugs of Tabr's assembly chamber. Two young Fedaykin "
            "squad leaders demand immediate execution of four captured off-world spice-mechanics, while "
            "older water-masters argue for ransom value. Stilgar watches from the basalt dais without "
            "lifting his hand, waiting to see how Muad'Dib holds a boiling room. Across the lantern "
            "smoke, Lady Jessica lifts two fingers beside her knee—the Bene Gesserit signal to bind the "
            "crowd's anger with Voice before blades leave their sheaths."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Ignore Jessica's signal and argue plain tactical necessity, proving the mechanics' knowledge serves the desert war.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "The elders murmur agreement as your cool inventory of harvester parts shames the hotheads into silence, earning a satisfied nod from Stilgar for winning without witch-tricks.",
                        "next": "b1_a10_e17",
                    },
                    {
                        "text": "The angriest Fedaykin interrupts with a bitter tally of dead cousins, forcing Stilgar to slam his staff on the stone floor while Jessica reproaches your hesitation with a glare.",
                        "next": "b1_a10_e18",
                    },
                    {
                        "text": "Your rational plea spares the captives today, yet Jessica quietly warns afterward that reasoned debate only works while your tribe believes you have never once needed compulsion.",
                        "next": "b1_a10_e19",
                    },
                ],
            },
            {
                "text": "Let Jessica deliver a single chilling Sayyadina admonition first, then step cleanly into the silence she carves.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Jessica's resonant low syllable freezes every drawn hand in the hall, allowing your measured verdict to settle like cool rain across the stunned assembly without drawing blood.",
                        "next": "b1_a10_e18",
                    },
                    {
                        "text": "Whispered curses about the off-world witch ripple along the rear benches the moment Jessica finishes, leaving Stilgar visibly uneasy over who truly commands the dais.",
                        "next": "b1_a10_e19",
                    },
                    {
                        "text": "The coordinated timing subdues the faction instantly, yet Stilgar studies your mother rather than you when the hall clears—measuring where the Reverend Mother's leash ends.",
                        "next": "b1_a10_e17",
                    },
                ],
            },
            {
                "text": "Redirect the Fedaykin's fury toward an honored blade-oath against Harkonnen commanders rather than helpless mechanics.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Roars of desert pride replace petty bloodlust as the young fighters sheathe their knives in unison, satisfied that their wrath now points straight at Baron Harkonnen's throat.",
                        "next": "b1_a10_e19",
                    },
                    {
                        "text": "The older water-masters frown at your fiery phrasing, muttering to Stilgar that promising steeper northern raids will cost the sietch far more water than four mechanics.",
                        "next": "b1_a10_e17",
                    },
                    {
                        "text": "The mechanics keep their lives, yet Jessica watches the gleaming fanaticism in the young men's eyes and whispers that you spared four prisoners by feeding a wider fire.",
                        "next": "b1_a10_e18",
                    },
                ],
            },
            {
                "text": "[VOICE] Layer twin harmonic registers over the hall—mercy for the elders' ear and iron discipline for the Fedaykin.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Every faction hears the exact command tailored to its bones; cries die mid-breath, blades vanish, and even Jessica stares at the impossible chord you just spun across thirty minds.",
                        "next": "b1_a10_e17",
                    },
                    {
                        "text": "Splitting pitch across rival temperaments strains your throat raw and jars two elders into dizzy nausea, drawing a sharp protective step from Stilgar toward the dais.",
                        "next": "b1_a10_e18",
                    },
                    {
                        "text": "Peace falls like a stone curtain, yet Stilgar's dark eyes flicker with sudden, chilling recognition—realizing for the first time that the boy he took in can bend his entire tribe's will.",
                        "next": "b1_a10_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e10",
        "title": "Kata in the Dust Storm",
        "prose": (
            '"Sight is the laziest of senses; strip it away and the body remembers what the mind pretends to forget." '
            "—from Songs of Muad'Dib by Princess Irulan. "
            "A scouring dry squall howls past Tabr's outer ledge, stinging stillsuit fabric with airborne "
            "quartz until visibility collapses to a forearm's span. Blindfolded with a coarse desert scarf, "
            "Paul stands on loose shale while Chani circles silently with twin training knives—testing "
            "whether prana-bindu proprioception can unite with Duncan Idaho's Ginaz combat instinct in pure darkness."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Listen solely to wind-eddies parting around Chani's cloak and answer each lunge with Duncan's compact Ginaz counter.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Without oracle crutches, your ears map every sliding pebble; your wooden blade locks Chani's wrist twice in the howling murk until she laughs aloud over the gale.",
                        "next": "b1_a10_e18",
                    },
                    {
                        "text": "A sudden gust reverses the acoustic echo off the canyon wall, letting Chani tap your ribs cleanly and remind you that Arrakis always cheats foreigners who trust sound alone.",
                        "next": "b1_a10_e19",
                    },
                    {
                        "text": "You parry blindly with uncanny grace, yet Chani strips off your scarf with narrowed eyes—suspecting your muscles moved half a beat before her boot ever shifted grit.",
                        "next": "b1_a10_e20",
                    },
                ],
            },
            {
                "text": "Drop low into the swirling shale and fight by heel-vibrations, trading upright swordmaster balance for desert ambush.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "The stone itself telegraphs her weight transfer straight up your calves; you sweep her forward step cleanly and catch her elbow before she hits the jagged basalt.",
                        "next": "b1_a10_e19",
                    },
                    {
                        "text": "Crouching blindly costs your reach when Chani vaults cleanly over a boulder and scores chalk across your shoulder blade, scolding you for forgetting high angles.",
                        "next": "b1_a10_e20",
                    },
                    {
                        "text": "Your low ambush startles even Chani, yet in the howling dark you remember Duncan's grave warning: crouch too deep against Sardaukar spears and you surrender the sky above.",
                        "next": "b1_a10_e18",
                    },
                ],
            },
            {
                "text": "Hold absolute motionless poise in the center of the gale until Chani commits fully, then redirect her own momentum.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Stillness turns the storm into your ally; Chani's lunge brushes past your exhaling chest and spends itself harmlessly against empty rock while you never raise a striking hand.",
                        "next": "b1_a10_e20",
                    },
                    {
                        "text": "Waiting too long inside blinding quartz lets Chani feint once and strike low behind your knee, proving patience without pressure invites a ruthless opponent to choose the wound.",
                        "next": "b1_a10_e18",
                    },
                    {
                        "text": "Your unmoving calm draws a hushed admission from Chani afterward: fighting a statue that refuses to strike feels less like sparring a lover and more like testing a monument.",
                        "next": "b1_a10_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Synchronize every tendon to the storm's cadence and execute a triple-arc blind kata that intercepts both blades mid-air.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your hands move faster than flying shale, catching both of Chani's wrists at full speed while your breathing stays dead level—Duncan's finest doctrine perfected through Bene Gesserit nerve mastery.",
                        "next": "b1_a10_e18",
                    },
                    {
                        "text": "The violent burst tears loose your nose-plug filter in the swirling grit, forcing you to drop into a dry cough while Chani rushes forward to reseal your stillsuit mask.",
                        "next": "b1_a10_e19",
                    },
                    {
                        "text": "Chani freezes inside your effortless grip, whispering that no human warrior should move like lightning through blind dust—reminding you how far your body has drifted from mortal kin.",
                        "next": "b1_a10_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e11",
        "title": "The Guild's Blind Orbit",
        "prose": (
            "Across a low brass tray filled with fine ochre sand, Paul arranges smuggler transponders, "
            "stamped spice-bribe weights, and three charred telemetry slivers recovered from a crashed "
            "weather probe. Lady Jessica leans over the rim as Paul drives his Mentat training into high "
            "focus. Above Arrakis's pale zenith, Spacing Guild Navigators accept Fremen melange in secret "
            "exchange for banning orbital satellites—yet every bribe hides a counter-move engineered by "
            "Guild, Tleilaxu, and Imperial brokers."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Trace the bribe weight ratios to expose which smuggler captains are double-selling Fremen coordinates to Carthag.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "A seven-percent tare discrepancy pinpoints two crooked factors operating out of Tuek's fringe, giving Jessica clean leverage to purge the leak before any southern sietch is mapped.",
                        "next": "b1_a10_e19",
                    },
                    {
                        "text": "The smuggler ledgers are too heavily doctored with Guild cipher-codes, forcing you to burn two hours chasing phantom accounts while Jessica notes the missing Imperial variables.",
                        "next": "b1_a10_e20",
                    },
                    {
                        "text": "You identify the spies cleanly, yet Jessica points out the harsher deduction: the Guild already knew about those leaks and allowed them simply to keep Fremen off-balance.",
                        "next": "b1_a10_e21",
                    },
                ],
            },
            {
                "text": "Calculate the Guild's minimum melange threshold to prove how fragile their orbital monopoly truly is.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "The sand-table math crystallizes an astonishing truth: the power to destroy a thing grants absolute mastery over it, and Jessica's breath catches at the weapon you just uncovered.",
                        "next": "b1_a10_e20",
                    },
                    {
                        "text": "Jessica challenges your reserve estimates, arguing the Guild hoards centuries of hidden melange vaults that would outlast any hasty desert blockade unless you threaten the worms themselves.",
                        "next": "b1_a10_e21",
                    },
                    {
                        "text": "Your calculation exposes the Navigators' cowardice, yet holding the universe's throat by a single spice-chain quietly binds any future Atreides throne to the exact same addiction.",
                        "next": "b1_a10_e19",
                    },
                ],
            },
            {
                "text": "Design a decoy spice-cache network in the barren western erg to feed false ecological readings back to Guild monitors.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "By planting phantom thumper stations and empty cistern vents, you blind off-world analysts cleanly while buying Kynes's southern plant-nurseries another unbroken year of silent growth.",
                        "next": "b1_a10_e21",
                    },
                    {
                        "text": "Diverting scarce water-tubes and scouts to build empty decoys irritates the sietch quartermasters, prompting Jessica to remind you that clever ruses still spend real desert labor.",
                        "next": "b1_a10_e19",
                    },
                    {
                        "text": "The decoys fool Harkonnen spotters effortlessly, yet a subtle shift in Guild freighter schedules warns you that prescient Navigators never relied on visual probes in the first place.",
                        "next": "b1_a10_e20",
                    },
                ],
            },
            {
                "text": "[MENTAT] Run a three-body game-theoretic sweep modeling Guild Navigators, House Corrino, and CHOAM spice futures simultaneously.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Every faction's secret incentive locks into a single gleaming equation: the Guild fears blind futures more than any Emperor, handing you the exact lever that will break Shaddam's coalition.",
                        "next": "b1_a10_e19",
                    },
                    {
                        "text": "The triadic projection hits a chaotic wall where Navigator prescience distorts rational probability, snapping you out of trance with a dull ache behind your eyes and an incomplete chart.",
                        "next": "b1_a10_e20",
                    },
                    {
                        "text": "Your flawless deduction proves you can bring the Spacing Guild to its knees—yet also reveals a colder truth: breaking their monopoly without replacing human stagnation only crowns a new tyrant.",
                        "next": "b1_a10_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e12",
        "title": "Trough of the Time-Wave",
        "prose": (
            "Perched on a salt-rimmed basalt ledge after drinking heavy spice-coffee, Paul stares across "
            "the twilight erg where shadows pool like dark water. His prescient sight suddenly slides into "
            "a dead trough between dunes of time—a blind hollow hiding an incoming Sardaukar hunter-team "
            "disguised in Harkonnen drab. Beside him, Chani checks her maula pistol while Stilgar awaits "
            "a bearing. When the oracle goes opaque, discipline decides whether pride or humility commands."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Admit openly to Stilgar and Chani that your sight has gone dark, entrusting the ambush layout to desert scoutcraft.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Stilgar honors your honesty with swift professionalism, dispersing lookouts along the windward chimneys so no disguised hunter can cross the dry wadi unseen before dawn.",
                        "next": "b1_a10_e20",
                    },
                    {
                        "text": "A flash of unease crosses two young scouts who believed Muad'Dib saw through solid stone, forcing Chani to bark crisp orders that restore the patrol's discipline.",
                        "next": "b1_a10_e21",
                    },
                    {
                        "text": "Surrendering omniscience deepens Chani's love for the mortal man beside her, yet Stilgar's tight jaw shows how fiercely the troop already craves an infallible messiah.",
                        "next": "b1_a10_e22",
                    },
                ],
            },
            {
                "text": "Hold your silence and deduce the hunters' path from the contour of the blind trough itself, setting a silent snare.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Reading the shadow's edges like a sand-drift around buried rock, you position three Fedaykin along the narrow cleft and capture the vanguard without firing a single dart.",
                        "next": "b1_a10_e21",
                    },
                    {
                        "text": "The Sardaukar shift two hundred paces east of your inferred rim, triggering a ragged skirmish in loose gravel that costs Chani a grazed shoulder before the raiders fall.",
                        "next": "b1_a10_e22",
                    },
                    {
                        "text": "Your concealed guess succeeds so smoothly that Stilgar whispers a blessing to the Prophet—never suspecting how close your blind gamble came to spending his scouts' water.",
                        "next": "b1_a10_e20",
                    },
                ],
            },
            {
                "text": "Order an immediate quiet withdrawal toward deep rock, refusing to gamble Fedaykin water on an unseen enemy.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Your column melts seamlessly into the dark scree before the hunters breach the ridge, saving every drop of tribal water while Chani squeezes your gloved hand in quiet gratitude.",
                        "next": "b1_a10_e22",
                    },
                    {
                        "text": "Stilgar protests leaving Imperial prowlers unpunished so close to Tabr's southern approaches, obeying your command only with a stony silence that lasts all the way to camp.",
                        "next": "b1_a10_e20",
                    },
                    {
                        "text": "Retreat keeps every scout breathing tonight, yet dawn brings word that the unchallenged Sardaukar patrol stumbled onto a stray water-cache meant for southern travelers.",
                        "next": "b1_a10_e21",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Drink a second bitter draught of raw spice-tea and vault mentally beyond the trough to catch the far crest.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "The haze rips open in searing cobalt clarity: you see the exact dry gully where the Sardaukar officer will halt in forty minutes, allowing Stilgar to close a bloodless trap.",
                        "next": "b1_a10_e20",
                    },
                    {
                        "text": "The sudden overdose floods your nerves with overlapping timelines until Chani catches you before you pitch off the basalt rim, swearing never to let you drink that cup alone.",
                        "next": "b1_a10_e21",
                    },
                    {
                        "text": "Beyond the ambush you glimpse why the trough existed at all: another human mind, shielded from every oracle, moves near the Imperial court—a blind spot waiting to claim your life.",
                        "next": "b1_a10_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e13",
        "title": "The Unborn Mirror",
        "prose": (
            "Beyond Tabr's heavy spice-incensed hangings, young Alia sits cross-legged on a woven carpet "
            "arranging polished water-rings into an ancient planetary ephemeris no child could learn. "
            "Lady Jessica watches nervously from the stone arch, her hand hovering near her ribcage as "
            "if guarding an old scar. When Paul kneels opposite his sister, Alia lifts eyes brimming with "
            "centuries of Reverend Mothers and speaks in dry amusement about the ancestors already pacing "
            "the threshold behind Paul's own brow."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Teach Alia to sort the ancestral chorus by naming one living Sietch Tabr anchor whenever dead voices crowd close.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Alia mimics your breathing rhythm with fierce childish pride, quieting the restless cadence in her throat while Jessica exhales softly at seeing her daughter anchored to the living.",
                        "next": "b1_a10_e21",
                    },
                    {
                        "text": "Alia scowls with an old woman's impatience and scatters the water-rings across the rug, declaring that your tidy little fences cannot hold back an ocean you have not yet entered.",
                        "next": "b1_a10_e22",
                    },
                    {
                        "text": "She adopts the exercise obediently, yet when Jessica turns away Alia whispers that one cunning male ancestor already knows how to hide silently behind every living anchor you name.",
                        "next": "b1_a10_e23",
                    },
                ],
            },
            {
                "text": "Question Alia gently about the oldest Fremen Sayyadina memories to uncover forgotten desert lore before the storm breaks.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Alia recites three lost migration verses naming dry cisterns along the southern Shield Wall, glowing with delight at finally proving useful rather than frightening to her brother.",
                        "next": "b1_a10_e22",
                    },
                    {
                        "text": "Jessica steps between you and ends the session sharply, rebuking you for treating your sister like a living library when every dive weakens her grip on her own name.",
                        "next": "b1_a10_e23",
                    },
                    {
                        "text": "The forgotten lore pours effortlessly from her lips, yet halfway through the chant her syntax shifts to cold Bene Gesserit calculation—showing how eagerly the dead borrow her tongue.",
                        "next": "b1_a10_e21",
                    },
                ],
            },
            {
                "text": "Set the water-rings aside and play a simple Caladan shell-riddle with her, insisting on childhood before destiny.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "For ten sunlit minutes the ancient shadows retreat behind genuine childish laughter; Jessica turns toward the tapestry to hide bright moisture she cannot afford to spill in Tabr.",
                        "next": "b1_a10_e23",
                    },
                    {
                        "text": "Alia solves the riddle instantly from an ancestor's memory and stares down at her small palms in sudden desolation, mourning a normal girlhood she can never counterfeit.",
                        "next": "b1_a10_e21",
                    },
                    {
                        "text": "She plays along to please you, yet her tender mimicry of innocence cuts deeper than mockery—revealing a lonely genius already acting the part of a child so her mother will not flee.",
                        "next": "b1_a10_e22",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Meet Alia's awareness across the shared lineage bridge and establish a calm sovereign council pact between your minds.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "For one luminous instant brother and sister stand side by side inside the vast ancestral gallery, silencing the greedy clamoring voices into respectful stillness beneath Jessica's astonished gaze.",
                        "next": "b1_a10_e21",
                    },
                    {
                        "text": "The shared bridge jolts against an iron knot of Harkonnen bloodline rage, flinging you both backward onto the carpet with ringing ears while Jessica rushes to catch Alia's trembling shoulders.",
                        "next": "b1_a10_e22",
                    },
                    {
                        "text": "The treaty steadies Alia for now, yet inside the resonant mirror you glimpse a terrifying silhouette years ahead—your sister standing alone at a high palace window while a dead Baron laughs.",
                        "next": "b1_a10_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e14",
        "title": "Reading the Sandtrout Seam",
        "prose": (
            "Beside a secret southern wadi where planted poverty-grass grips windblown gravel, Stilgar "
            "kneels beside an illicit seepage crack in a hidden qanat wall. With the flat of his knife he "
            "pries free a glistening, leathery sandtrout capsule—the tiny vector that drinks Arrakis dry "
            "to birth Shai-Hulud and melange. Chani watches Paul's face carefully. Liet-Kynes promised "
            "a green paradise of open rivers, yet every living drop of open water is poison to the Maker."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Return the sandtrout carefully to dry sand and explain how destroying the deep erg would extinguish melange and worms alike.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Stilgar studies the tiny creature gliding back into dusty fissure rock, grasping for the first time that paradise and Shai-Hulud require a strict living balance rather than blind conquest.",
                        "next": "b1_a10_e22",
                    },
                    {
                        "text": "Chani flares with quiet fury in memory of her father Liet-Kynes, demanding to know why generations of Fremen paid water-tithes if you now hesitate before their green dream.",
                        "next": "b1_a10_e23",
                    },
                    {
                        "text": "Your ecological counsel preserves the seam today, yet Stilgar wonders aloud whether any off-world duke truly understands why desert children hunger for rain they have never felt.",
                        "next": "b1_a10_e24",
                    },
                ],
            },
            {
                "text": "Seal the seepage with stone mortar to protect Kynes's growing grass-line, honoring the dream Chani inherited from her father.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Chani kneels beside you to pack damp clay into the stone seam, her eyes shining with fierce devotion as tiny green blades tremble bravely against the dry desert wind.",
                        "next": "b1_a10_e23",
                    },
                    {
                        "text": "Stilgar grunts bleakly as the evicted sandtrout curls lifeless in direct glare, muttering that a planet without Shai-Hulud will soon breed soft men who forget the stillsuit.",
                        "next": "b1_a10_e24",
                    },
                    {
                        "text": "The terrace flourishes under your care, yet a chill intuition strikes your chest: every hectare of green grass you plant slowly writes the death warrant of the old Fremen soul.",
                        "next": "b1_a10_e22",
                    },
                ],
            },
            {
                "text": "Carry the captured sandtrout back to Tabr's cistern rim to study how its skin binds moisture into pre-spice mass.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Watching the translucent membrane react to a single bead of sweat unlocks the hidden biological engine of Arrakis, linking melange, Maker, and human survival in one ruthless cycle.",
                        "next": "b1_a10_e24",
                    },
                    {
                        "text": "The little vector violently resists the damp cavern air and desiccates before you finish testing, earning a wry remark from Stilgar about treating desert mysteries like Imperial lab toys.",
                        "next": "b1_a10_e22",
                    },
                    {
                        "text": "As the leathery creature presses briefly against your bare thumb, a strange skin-deep shiver runs up your wrist—an eerie, unnamed foretaste of a symbiosis you will one day fear.",
                        "next": "b1_a10_e23",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Trace the hidden water-table contour by bare-sole pressure and chart a permanent dry sanctuary where worms can survive greening.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Your feet map the deep basalt fault locking dry erg from wet basin; Chani and Stilgar both bend over your scratched sand-map, seeing Kynes's dream reconciled with Shai-Hulud's eternal kingdom.",
                        "next": "b1_a10_e22",
                    },
                    {
                        "text": "A sudden tremor from a passing subsurface worm cracks the qanat mortar before your survey completes, reminding all three of you that Arrakis yields its borders to no human timetable.",
                        "next": "b1_a10_e23",
                    },
                    {
                        "text": "The sanctuary line you draw holds mathematical grace—yet Chani studies your stark enclosed desert boundary and asks softly whether a caged Maker is still a god or merely a prisoner.",
                        "next": "b1_a10_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e15",
        "title": "Poison Transmuted in Silence",
        "prose": (
            '"Control of the outer world begins at the membrane of a single cell; whoever cannot govern his own chemistry is already a slave." '
            "—from Collected Sayings of Muad'Dib by Princess Irulan. "
            "On a hammered brass salver rests a small cup of diluted pre-spice essence laced with a measured "
            "drop of desert nightshade. Lady Jessica sits poised with an antidote needle she refuses to touch, "
            "while Chani guards the doorway in taut silence. Before Paul ever dares the true Water of Life, "
            "prana-bindu discipline must prove it can rewrite toxin into nourishment inside living blood."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_chani",
        "options": [
            {
                "text": "Drink the measured drop calmly and dive inward through prana-bindu focus to neutralize the bitter alkaloid molecule by molecule.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Burning needles rush through your veins until steady breath locks onto the poison's jagged edge and flips its bond; sweetness blooms on your tongue as Jessica lowers her needle in awe.",
                        "next": "b1_a10_e23",
                    },
                    {
                        "text": "A stray surge of pulse-heat blinds you for twenty terrifying seconds before you isolate the toxin, leaving Chani clutching your shoulders and glaring furiously at Jessica's cold trial.",
                        "next": "b1_a10_e24",
                    },
                    {
                        "text": "You transmute the nightshade cleanly without assistance, yet Jessica's subtle pallor reveals her quiet alarm: no male student in Bene Gesserit history was ever supposed to survive that molecular turn.",
                        "next": "b1_a10_e17",
                    },
                ],
            },
            {
                "text": "Touch only a single glistening bead to your lower lip first, mapping the poison's chemical signature before committing your bloodstream.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Methodical caution lets your tongue isolate every bitter compound in orderly sequence before you swallow the rest, drawing an approving nod from Jessica for uniting Mentat precision with body mastery.",
                        "next": "b1_a10_e24",
                    },
                    {
                        "text": "Jessica sharply reminds you that the true Water of Life allows no hesitant sips, forcing you to finish the full cup under mounting pressure while sweat beads along your jaw.",
                        "next": "b1_a10_e17",
                    },
                    {
                        "text": "Your cautious staging keeps you wholly safe, yet Chani quietly notes that you tested your mother's cup as carefully as a Harkonnen banquet—a rift neither woman misses.",
                        "next": "b1_a10_e23",
                    },
                ],
            },
            {
                "text": "Pour half the cup onto the dry stone floor and insist Chani learn the counter-breathing alongside you rather than standing outside.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Refusing secret witch-barriers dissolves the frost between the two women; Chani kneels beside the salver to master nerve-slowing breath while Jessica reluctantly concedes your bond's strength.",
                        "next": "b1_a10_e17",
                    },
                    {
                        "text": "Jessica snaps at the wasted precious essence and warns that Fremen Sayyadina lore cannot substitute for decades of Sisterhood cellular conditioning, straining the cramped room's air.",
                        "next": "b1_a10_e23",
                    },
                    {
                        "text": "You share the discipline openly, yet as Chani breathes beside you, Jessica catches a sudden glint in your eyes—understanding you are already preparing Chani to endure an ordeal without your mother.",
                        "next": "b1_a10_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e16",
        "title": "The Ginaz Ghost in the Ring",
        "prose": (
            "Near midnight in the empty sparring gallery, Stilgar unwraps an oiled desert cloth and lays "
            "a notched Caladan steel practice blade across Paul's palms—the sword Duncan Idaho left "
            "inside Sietch Tabr before dying at the Botanical Testing Station to buy Paul's flight. "
            "Nineteen Sardaukar fell before Duncan's knees hit stone. Now Stilgar asks Paul to walk "
            "through that corridor fight step by step, translating one dead swordmaster's sacrifice into "
            "a living tactical doctrine for the coming assault."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Reconstruct Duncan's corridor angles with Mentat detachment, distilling the exact spacing that broke nineteen Sardaukar elites.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Chalk lines bloom across the rock floor as you map shield-choke points and low blade-sweeps; Stilgar memorizes every pivot, declaring Duncan's final wall now belongs to every Fedaykin.",
                        "next": "b1_a10_e24",
                    },
                    {
                        "text": "Cold analysis falters halfway through the seventh stroke as grief tightens your throat, forcing Stilgar to lay a steady weathered hand on your shoulder until your breath returns.",
                        "next": "b1_a10_e17",
                    },
                    {
                        "text": "Your brilliant diagram turns a friend's last heartbeat into efficient killing geometry—and Stilgar's solemn gaze measures how cleanly a young duke can weaponize his own sorrow.",
                        "next": "b1_a10_e18",
                    },
                ],
            },
            {
                "text": "Run Duncan's full heavy-blade kata at live Weirding speed until sweat honors his memory without reducing him to numbers.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Steel hums through the lantern-lit dark like a grieving hawk; when you halt, Stilgar touches his brow in water-brother salute to the ghost who taught you never to yield a doorway.",
                        "next": "b1_a10_e17",
                    },
                    {
                        "text": "Pushing a heavy off-world blade at prana-bindu velocity nearly wrenches your wrist on the final turn, reminding you that fury alone blurs the clarity Duncan prized most.",
                        "next": "b1_a10_e18",
                    },
                    {
                        "text": "The kata ends in ringing silence, yet Stilgar remarks softly that you fought like a man swearing vengeance rather than a Naib protecting his people—a wound Imperial blood may never close.",
                        "next": "b1_a10_e24",
                    },
                ],
            },
            {
                "text": "Present the notched blade to Stilgar's hall shrine and vow that no Fedaykin will ever be sacrificed as a lone rear-guard.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Stilgar accepts the steel with grave reverence, pledging that squad-depth and mutual cover will replace suicidal heroics whenever your desert troops meet the Emperor's blade.",
                        "next": "b1_a10_e18",
                    },
                    {
                        "text": "Stilgar counters bluntly that desert war always demands rear-guards who buy time with their water, reminding you that noble Caladan promises crumble quickly beneath Imperial artillery.",
                        "next": "b1_a10_e24",
                    },
                    {
                        "text": "Your oath moves the hardened Naib deeply, yet a whisper of prescient dread brushes your spine—warning you that Duncan Idaho's loyalty is bound to Atreides fate far beyond a single grave.",
                        "next": "b1_a10_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e17",
        "title": "The Chord That Stills a Mob",
        "prose": (
            "Beneath Tabr's great bronze ceiling-lantern, emissaries from three southern sietches crowd "
            "chest to chest over disputed water-ring shares and competing claims to the title of Mahdi. "
            "Crysknives whisper halfway out of sheaths while spice-heated shouts bounce off the vault. "
            "Stilgar stands ready to enforce challenge-law with blood if the circle breaks, while Lady "
            "Jessica measures the acoustics of the cavern. One clumsy word will split the southern tribes "
            "before the war against the Baron even peaks."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Step bare-handed into the ring and invoke Fremen Tahaddi water-law, forcing every disputing Naib to name his exact grievance.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Invoking ancestral arbitration strips away theatrical fury; the rival emissaries reluctantly sheath their blades and sit down to tally water-rings while Stilgar nods in quiet pride.",
                        "next": "b1_a05_e01",
                    },
                    {
                        "text": "A scarred southern envoy jeers that an off-worlder cannot quote water-law to desert blood, forcing Stilgar to step forward with drawn knife before order slowly returns.",
                        "next": "b1_a09_e01",
                    },
                    {
                        "text": "The council cools into grudging truce, yet Jessica notices the rival Naibs now study your bare wrists—realizing they can summon your personal arbitration whenever they wish to stall Stilgar.",
                        "next": "b1_a06_e01",
                    },
                ],
            },
            {
                "text": "Quiet the hall with a stark warning of coming Sardaukar raids, binding the jealous tribes under shared external peril.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Naming exact Imperial troop strengths turns tribal bickering into unified dread; all three delegations swear joint scout patrols before the lantern oil burns down another finger.",
                        "next": "b1_a09_e01",
                    },
                    {
                        "text": "One proud chief accuses you of crying wolf to centralize water-tithes under Tabr, requiring Jessica to produce captured Harkonnen manifests before the murmuring finally subsides.",
                        "next": "b1_a06_e01",
                    },
                    {
                        "text": "Fear welds the factions together instantaneously, yet Jessica catches your glance across the lantern smoke—both of you knowing unity forged from terror demands ever greater enemies to survive.",
                        "next": "b1_a05_e01",
                    },
                ],
            },
            {
                "text": "Yield the central dais to Stilgar and speak softly from his flank, reinforcing tribal authority above messianic spectacle.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Stilgar rises to full stature with unmistakable gratitude, hammering out a fair water compact between the three sietches while the elders praise Muad'Dib's rare humility.",
                        "next": "b1_a06_e01",
                    },
                    {
                        "text": "Several fiery zealots push past Stilgar's gavel anyway, shouting for the Lisan al-Gaib's direct verdict until you are forced to lift your hand and calm them yourself.",
                        "next": "b1_a05_e01",
                    },
                    {
                        "text": "Your deference strengthens Stilgar's hand tonight, yet Jessica quietly observes how even your step backward is already being recited in the rear ranks as a holy sign of prophecy.",
                        "next": "b1_a09_e01",
                    },
                ],
            },
            {
                "text": "[VOICE] Sound a deep three-tone harmonic chord off the stone dome that locks every warrior's breath and compels absolute silence.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The cavern ceiling hums like a living throat; sixty men drop their elbows in stunned unison, and Jessica recognizes a mastery of mass-Voice unseen in ten thousand years of Bene Gesserit history.",
                        "next": "b1_a05_e01",
                    },
                    {
                        "text": "Reverberation off the damp rock splits your overtone into a jagged screech that snaps two elders onto their knees in dizzy panic, forcing Stilgar to shield you from angry glares.",
                        "next": "b1_a09_e01",
                    },
                    {
                        "text": "Total obedience descends without a single drawn drop of blood, yet the terrified reverence flooding Stilgar's eyes warns you that a friend has just begun turning into a worshiper.",
                        "next": "b1_a06_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e18",
        "title": "Lightning Through the Stilltent",
        "prose": (
            "Just past moonrise, a silent dark ornithopter glides over an outer catchment ridge and drops "
            "four Sardaukar killers disguised in patched desert stillsuits. Their short composite blades "
            "gleam dull oil-black as they close on the unguarded moisture tunnel. Chani blocks the narrow "
            "rock doorway with raised crysknife while Paul steps into the sand-swept courtyard—every lesson "
            "of Duncan Idaho's Ginaz blade and Jessica's prana-bindu muscle mastery converging into four "
            "fatal seconds."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_chani",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Engage the vanguard officer head-on with Duncan's shield-breaking feint so Chani can flank the remaining killers from stone cover.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Your staggered Ginaz lunge draws two Sardaukar blades high while Chani's silent desert cut opens their blind flank, dropping the elite squad before a single distress pulse fires.",
                        "next": "b1_a05_e02",
                    },
                    {
                        "text": "The Sardaukar officer anticipates the Caladan rhythm and slashes across your stillsuit gauntlet, leaving you bleeding precious moisture before Chani's maula dart ends his advance.",
                        "next": "b1_a09_e02",
                    },
                    {
                        "text": "You win the skirmish cleanly together, yet examining the dead officer's Salusa Secundus lapel-pin reveals they knew the outpost's water-vents far too well—someone inside the fringe is talking.",
                        "next": "b1_a06_e02",
                    },
                ],
            },
            {
                "text": "Draw the squad away from the moisture tunnel into loose sliding dune gravel where heavy Imperial boots lose every trace of balance.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Ankle-deep sand turns Salusa Secundus footwork into clumsy stumbling; you and Chani circle like desert hawks, claiming all four water-loads without letting a single killer touch the seal.",
                        "next": "b1_a09_e02",
                    },
                    {
                        "text": "One Sardaukar holds back on firm basalt and fires a stun-needle that grazes your thigh, forcing a desperate grapple in the scree before Chani finishes the fight.",
                        "next": "b1_a06_e02",
                    },
                    {
                        "text": "The desert claims the invaders effortlessly, yet the dying squad leader whispers an Imperial code-phrase praising your desert trap—proof the Emperor already fears Fremen terrain more than Atreides steel.",
                        "next": "b1_a05_e02",
                    },
                ],
            },
            {
                "text": "Disable the squad leader's knife-wrist without killing him, gambling on taking a live Sardaukar veteran for Mentat interrogation.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Snapping his radius bone with a surgical palm strike leaves him alive and stunned before he can trigger his suicide tooth, yielding priceless confirmation of Emperor Shaddam's hidden arrival.",
                        "next": "b1_a06_e02",
                    },
                    {
                        "text": "Hesitating a fraction to spare his throat lets his off-hand blade slice your collar-tube, prompting Chani to slay him swiftly and scold your mercy in sharp Chakobsa.",
                        "next": "b1_a05_e02",
                    },
                    {
                        "text": "You wrench the prisoner alive from the melee, yet before dawn he crushes a concealed capsule anyway—leaving Chani certain that off-world mercy only buys an enemy time to strike again.",
                        "next": "b1_a09_e02",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Unleash the completed Weirding-Ginaz blur, moving inside the blink of their eyes to neutralize all four Sardaukar in sequence.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "To the doomed killers you vanish like heat-mirage and reappear behind every spine; four Imperial legends hit the sand before Chani even steps off the threshold, eyes blazing in stunned triumph.",
                        "next": "b1_a05_e02",
                    },
                    {
                        "text": "Pushing past human tendon limits cracks two ribs against a Sardaukar shoulder-plate on the fourth strike, leaving you gasping dry dust while Chani binds your chest in grim silence.",
                        "next": "b1_a09_e02",
                    },
                    {
                        "text": "Four elite soldiers fall in three heartbeats, and as the silence settles you remember Duncan Idaho's last stand—knowing with bitter clarity that you have become a deadlier weapon than any Emperor imagined.",
                        "next": "b1_a06_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e19",
        "title": "The Thousand-Branch Calculus",
        "prose": (
            '"A Mentat measures what is; a prophet measures what must become. When both inhabit one skull, every kindness shows its invoice centuries later." '
            "—from A Child's History of Muad'Dib by Princess Irulan. "
            "Inside Tabr's recessed map-niche, captured CHOAM freight manifests and Guild tariff seals "
            "cover the slate floor. Lady Jessica watches silently while Paul locks Mentat probability trees "
            "directly onto prescient fragments—tracing how crushing House Harkonnen sends shockwaves "
            "straight through Landsraad fiefs and Spacing Guild boardrooms."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Construct a constitutional bargain offering CHOAM directorships to surviving Great Houses so victory curbs Fremen fanaticism.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Jessica applauds the statecraft elegance of anchoring Atreides legitimacy in Landsraad law rather than naked desert fury, carving out a slender diplomatic corridor toward a bloodless throne.",
                        "next": "b1_a05_e03",
                    },
                    {
                        "text": "Every trade model collapses when you insert Fremen blood-grievances; Jessica quietly admits the Great Houses will never peacefully accept a desert duke who holds their spice supply hostage.",
                        "next": "b1_a09_e03",
                    },
                    {
                        "text": "Your legal architecture satisfies every CHOAM ledger on paper, yet beneath the numbers lurks a fatal blind spot: legal treaties only bind minds that do not already worship you as a god.",
                        "next": "b1_a06_e03",
                    },
                ],
            },
            {
                "text": "Map an iron economic encirclement that breaks the Guild and Landsraad simultaneously, leaving no rival power center intact.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Every shipping lane snaps cleanly onto Arrakis like spokes to a hub; Jessica shivers at the total hydraulic precision of a single-world chokehold over ten thousand inhabited stars.",
                        "next": "b1_a09_e03",
                    },
                    {
                        "text": "Jessica challenges the fragility of absolute centralization, reminding you that cornered Guild Navigators and Tleilaxu masters breed silent poisons when openly stripped of dignity.",
                        "next": "b1_a06_e03",
                    },
                    {
                        "text": "The encirclement guarantees total victory over Shaddam IV, yet the cold curve of your own equations reveals how an invincible hydraulic empire slowly petrifies all of humankind.",
                        "next": "b1_a05_e03",
                    },
                ],
            },
            {
                "text": "Sweep the CHOAM ledgers off the slate and refuse to treat billions of unborn lives as counters on a Mentat board.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Refusing cold abstraction preserves your conscience intact; Jessica kneels slowly to gather the scattered seals, respecting the son who still rejects the bloodless calculus of emperors.",
                        "next": "b1_a06_e03",
                    },
                    {
                        "text": "Jessica rebukes your outburst sharply, warning that Duke Leto died precisely because honor hesitated while Baron Harkonnen ran every dirty arithmetic variable to completion.",
                        "next": "b1_a05_e03",
                    },
                    {
                        "text": "You scatter the manifests in defiance, yet the totals keep scrolling relentlessly behind your closed eyelids—proving a Mentat mind cannot unsee a massacre simply by throwing away the ink.",
                        "next": "b1_a09_e03",
                    },
                ],
            },
            {
                "text": "[MENTAT] Fuse Mentat Bayesian trees with spice-sight to isolate the exact convergence hinge where human extinction diverges from survival.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A thousand collapsing branches illuminate one narrow thread stretching millennia beyond your reign: shatter stagnation now or watch humanity grow brittle and die, leaving Jessica speechless before the slate.",
                        "next": "b1_a05_e03",
                    },
                    {
                        "text": "Recursive probabilities overload your pulse until cold sweat soaks your stillsuit collar, forcing you to break off before the deepest branch resolves into actionable names.",
                        "next": "b1_a09_e03",
                    },
                    {
                        "text": "The fused computation succeeds beyond Thufir Hawat's wildest dreams—and delivers the bleakest verdict imaginable: the jihad is no accident of war, but a genetic fever humanity itself is demanding.",
                        "next": "b1_a06_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e20",
        "title": "The Unblinking Nexus",
        "prose": (
            "Inside a sealed spice-vapor stilltent pitched high on a wind-whipped ridge, blue lamp-light "
            "flickers over Paul's motionless knees. Chani waits with her hand resting near his pulse while "
            "young Alia sits silent near the flap, listening to currents neither wind nor stone can carry. "
            "Suddenly Paul's prescient horizon shears open onto an unblinking nexus: a single blurred human "
            "silhouette standing beside the Golden Lion Throne, wholly invisible to oracle sight yet capable "
            "of snapping Paul's entire future in half."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Accept the hidden silhouette as healthy proof that fate is never complete, welcoming the uncertainty back into your bones.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "A wild rush of relief steadies your chest; Chani smiles softly as color returns to your face, grateful that something in the vast universe still remains unscripted and free.",
                        "next": "b1_a05_e04",
                    },
                    {
                        "text": "Alia frowns darkly from the tent flap, warning in an unsettling adult murmur that welcoming a blind spot near the Lion Throne is simply inviting an assassin's knife inside your guard.",
                        "next": "b1_a09_e04",
                    },
                    {
                        "text": "You embrace mystery with honest courage, yet the glowing edge of the silhouette lingers in memory—foreshadowing a bloodline gift that will one day break prescience itself forever.",
                        "next": "b1_a06_e04",
                    },
                ],
            },
            {
                "text": "Ask Alia to scan the blurred outline through her pre-born Bene Gesserit awareness to identify whose genetic shadow blocks your eyes.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Alia tilts her head and names a Sisterhood near-miss—a genetic eunuch born one generation too early—allowing you to anticipate Count Fenring's lethal shadow before you ever meet him.",
                        "next": "b1_a09_e04",
                    },
                    {
                        "text": "Chani sharply pulls Alia back from the spice fumes, furious that you would drag a child deeper into oracle smoke simply to chase a ghost neither of you can stab.",
                        "next": "b1_a06_e04",
                    },
                    {
                        "text": "Alia identifies the hidden figure cleanly, yet her proud little smile sends a shiver down your back—showing how eagerly she hungers to share the throne of your sight.",
                        "next": "b1_a05_e04",
                    },
                ],
            },
            {
                "text": "Vent the spice vapor into the howling night air and step outside with Chani to ground your eyes in real stars.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Cold desert air scours the cinnamon haze from your lungs; beneath Canopus's crisp silver fire, Chani rests her forehead against yours and reminds you what real breath tastes like.",
                        "next": "b1_a06_e04",
                    },
                    {
                        "text": "Breaking the trance prematurely leaves jagged double-vision dancing across the dunes for an hour, forcing Chani to guide your stumbling boots back toward the safety of solid stone.",
                        "next": "b1_a05_e04",
                    },
                    {
                        "text": "You choose crisp starlight over blinding prophecy, yet as you look back at the tent flap you see Alia still sitting alone inside the fading blue mist, watching futures you refused.",
                        "next": "b1_a09_e04",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Probe the negative space around the blind spot, mapping every ripple it casts across Arrakeen's final convergence.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Like tracking an invisible sand-devil by the dust it lifts, you trace every step the hidden killer can take—securing the precise diplomatic stance that turns his loyalty into mercy.",
                        "next": "b1_a05_e04",
                    },
                    {
                        "text": "Pressing straight into a prescient void snaps back like a severed wire, knocking your chin onto your knees while Chani rips the tent seal open to flood you with cold air.",
                        "next": "b1_a09_e04",
                    },
                    {
                        "text": "Your negative-space mapping reveals the killer's hesitation—and simultaneously exposes a terrifying truth: the only way to shield humanity from future oracles is to breed that very invisibility into your own blood.",
                        "next": "b1_a06_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e21",
        "title": "The Place We Dare Not Look",
        "prose": (
            "Deep inside Sietch Tabr's quietest prayer-cell, two small spice lamps illuminate the stark "
            "geometry of three minds standing at a forbidden precipice. Every Bene Gesserit Reverend Mother "
            "recoils in terror from the male side of ancestral memory—the roaring dark that gives while the "
            "female side takes. Lady Jessica grips her shawl tightly as Paul steps to that interior chasm, "
            "while young Alia leans forward with breathless hunger to witness whether her brother can look "
            "straight into the place the Sisterhood dare not enter."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Halt cleanly at the chasm's rim and study its boundary through Bene Gesserit restraint, refusing reckless self-dissolution.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Jessica lets out a long, trembling breath of gratitude as you preserve intact selfhood on the safe edge, proving courage sometimes lies in refusing to leap unprepared.",
                        "next": "b1_a05_e05",
                    },
                    {
                        "text": "Alia scoffs softly at your cautious retreat, reminding you that the terrible Water of Life waits down the hall whether you rehearse its dark chasm today or face it blind tomorrow.",
                        "next": "b1_a09_e05",
                    },
                    {
                        "text": "You hold back from the dark today, yet a faint amused rumble rises from the hidden male vault—a grandfather's heavy voice patiently promising you will open that gate soon enough.",
                        "next": "b1_a06_e05",
                    },
                ],
            },
            {
                "text": "Speak your father Duke Leto's name into the gathering dark, summoning honor as the counterweight to ancestral predation.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "The steadiness of Duke Leto's remembered cadence clears the roaring static like dawn wind; Jessica's eyes shine wetly while even Alia bows her head in rare quiet reverence.",
                        "next": "b1_a09_e05",
                    },
                    {
                        "text": "Grief swells faster than discipline when your father's echo fades into blood-scent, shaking your posture until Jessica steadies your elbows with firm, wordless prana-bindu pressure.",
                        "next": "b1_a06_e05",
                    },
                    {
                        "text": "Leto's memory guards your heart cleanly, yet beside his gentle echo stands a far older Agamemnon-shadow—proof that House Atreides carries ancient ruthlessness beneath its noble crest.",
                        "next": "b1_a05_e05",
                    },
                ],
            },
            {
                "text": "Ask Jessica to recount Reverend Mother Mohiam's exact warnings about the Kwisatz Haderach so you dismantle Sisterhood myth with fact.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Stripping away millennia of hooded mysticism reveals a flawed breeding experiment rather than a god; Jessica reluctantly agrees that clear truth arms you better than Sisterhood awe.",
                        "next": "b1_a06_e05",
                    },
                    {
                        "text": "Jessica bristles at hearing her own Order reduced to cold eugenics in front of Alia, insisting ninety generations of discipline cannot be dismissed by a teenager's pride.",
                        "next": "b1_a05_e05",
                    },
                    {
                        "text": "Your clinical questions expose the Bene Gesserit's hidden panic: they never wanted a free Kwisatz Haderach—they wanted a captive oracle bound to the Sisterhood's leash.",
                        "next": "b1_a09_e05",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Look unblinkingly into both giving and taking streams at once, fusing male and female memory beneath your sovereign will.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "The forbidden abyss snaps into luminous symmetry; kings, witches, warriors, and wanderers fall silent before a mind wide enough to contain them all, leaving Jessica weeping softly in awe.",
                        "next": "b1_a05_e05",
                    },
                    {
                        "text": "The twin oceans slam together like opposing surf and knock you flat against the basalt bench, leaving Alia gripping your cold fingers until your own heartbeat climbs back to the surface.",
                        "next": "b1_a09_e05",
                    },
                    {
                        "text": "You hold both horizons without breaking—yet in the stillness of victory you recognize the price: you are no longer solely Paul of Caladan, and part of Jessica already mourns the boy who vanished.",
                        "next": "b1_a06_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e22",
        "title": "Mounting the Grandfather Maker",
        "prose": (
            "The southern erg heaves like a waking ocean beneath Paul's boots. Answering the steady hammer "
            "of his thumper comes no ordinary desert worm, but a true grandfather Maker—four hundred meters "
            "of scarred, cinnamon-breathing thunder pushing a half-league dune wave before its crystal maw. "
            "On the crest behind him, Stilgar lowers one gloved hand in solemn judgment while Chani stands "
            "breathless beside the troop. Every discipline Paul has forged now condenses to two hooks and "
            "one leap into roaring dust."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Sprint straight into the blinding slipface turbulence and seat both crystal hooks cleanly beneath the leading ring segment.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Sand roars over your visor as the giant rolls away from the exposed pink under-flesh, lifting you high into the blinding sky while Stilgar raises his fist and hails you as true Sandrider.",
                        "next": "b1_a05_e06",
                    },
                    {
                        "text": "Your trailing hook skids twice across armored silica before finally biting deep, bruising your shoulder badly against the ringing hide while Chani holds her breath along the ridge.",
                        "next": "b1_a09_e06",
                    },
                    {
                        "text": "You haul yourself onto the towering ridge of scales in pure triumph—and hear the ecstatic roar of sixty Fremen below hailing not merely a Sandrider, but the promised conqueror of Arrakis.",
                        "next": "b1_a06_e06",
                    },
                ],
            },
            {
                "text": "Wait two heartbeats longer than Fremen custom dictates, using Weirding burst speed to board high above the grinding sand-wake.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Explosive prana-bindu acceleration vaults you straight past the killing bow-wave onto the grandfather's upper flank, astounding veteran riders who have never witnessed a boarding so swift.",
                        "next": "b1_a09_e06",
                    },
                    {
                        "text": "The delayed jump nearly throws you beneath the secondary coil's whip-crack, forcing a frantic scrambling climb up burning scales that earns a dry rebuke from Stilgar after dismount.",
                        "next": "b1_a06_e06",
                    },
                    {
                        "text": "Your uncanny leap carries you cleanly to the summit, yet Chani whispers afterward that even while riding Shai-Hulud you moved like an off-world phantom rather than a desert son.",
                        "next": "b1_a05_e06",
                    },
                ],
            },
            {
                "text": "Signal the troop forward as soon as the grandfather settles, sharing the giant's broad back immediately instead of claiming solo glory.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Stilgar, Chani, and twenty laughing Fedaykin scramble cleanly up the towing lines beside you, turning a lonely rite of passage into an unstoppable desert war-band riding as one breath.",
                        "next": "b1_a06_e06",
                    },
                    {
                        "text": "Bringing riders aboard too early before the great worm fully settles nearly rolls two young men off the flank until your desperate double-hook pull stabilizes the rolling crest.",
                        "next": "b1_a05_e06",
                    },
                    {
                        "text": "Sharing the grandfather's back deepens tribal devotion beyond measure—yet Stilgar shouts over the wind that no Naib can ever match a leader whose humility makes men eager to die for him.",
                        "next": "b1_a09_e06",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Ride the grandfather's full acoustic tide with feathered hook-tension, steering the four-hundred-meter titan smoothly along the wind-line.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Without tearing a single sensitive ring, you turn the roaring colossus in a vast sweeping arc like a living galleon; Stilgar bows his head on the dunes, acknowledging the finest rider of his age.",
                        "next": "b1_a05_e06",
                    },
                    {
                        "text": "An abrupt sub-surface salt pan forces the grandfather into a violent lateral surge that snaps one towing thong, testing every ounce of your grip before you regain control.",
                        "next": "b1_a09_e06",
                    },
                    {
                        "text": "Standing upright on four hundred meters of obedient thunder, you feel the desert's wild pulse synchronize with your own heartbeat—and suddenly glimpse how terrifyingly easy it will be to break the Shield Wall.",
                        "next": "b1_a06_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e23",
        "title": "The Stillsuit of the Mind",
        "prose": (
            "At midnight atop a wind-carved pinnacle high above the quiet erg, Paul sits alone until Chani "
            "climbs softly beside him with two small cups of spice-tea. Far below, Tabr's moisture traps "
            "click steadily in the dark. Voice, Weirding speed, Mentat trees, prescient waves, Other Memory "
            "echoes, and the Sandrider's hooks have ceased to feel like six separate lessons—and in the "
            "hush between heartbeats, Duncan Idaho's remembered loyalty asks what kind of man remains "
            "inside so much power."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_duncan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Swear to Chani that every power you have mastered will stay bound to mortal love and the defense of living homes.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Chani leans her cheek against your stillsuit shoulder beneath the icy stars, sealing your human center against the imperial chill while Duncan's ghost seems to rest easy in the dark.",
                        "next": "b1_a05_e07",
                    },
                    {
                        "text": "Chani listens quietly, then murmurs that even love cannot keep a knife dry when the Emperor's ships darken the sky—gently refusing to let comforting vows blind either of you.",
                        "next": "b1_a09_e07",
                    },
                    {
                        "text": "Your tender oath rings utterly sincere tonight, yet even as you hold her hand a cold Mentat counter whispers that swearing to shield one woman may one day cost sixty billion strangers.",
                        "next": "b1_a06_e07",
                    },
                ],
            },
            {
                "text": "Integrate all six disciplines into a single silent watchfulness, preparing to carry whatever terrible burden survival demands.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Breath, nerve, equation, memory, and dune align into crystalline stillness; Chani watches your face under the starlight and recognizes a leader forged sharp enough to survive an empire.",
                        "next": "b1_a09_e07",
                    },
                    {
                        "text": "Holding all six streams at full pitch drains your eyes dry until Chani presses warm tea into your hands, reminding you sharply that iron snaps when it refuses to bend.",
                        "next": "b1_a06_e07",
                    },
                    {
                        "text": "Perfect discipline locks around your spirit like an armored stillsuit—yet Chani touches your cold fingers and softly wonders whether any warmth will still reach the boy inside by dawn.",
                        "next": "b1_a05_e07",
                    },
                ],
            },
            {
                "text": "Raise your cup to Duncan Idaho's memory and vow never to confuse absolute victory with justice.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Chani touches her cup to yours in solemn Fremen salute to the fallen off-worlder who fought like a desert brother, honoring a clean standard neither revenge nor fanaticism can erase.",
                        "next": "b1_a06_e07",
                    },
                    {
                        "text": "A bitter desert gust scatters drops of spice-tea across the rock, reminding you how swiftly Caladan ideals evaporated the night Harkonnen artillery shattered Arrakeen's walls.",
                        "next": "b1_a05_e07",
                    },
                    {
                        "text": "You toast Duncan's fierce decency under the quiet moons, yet your sharpened Mentat insight already foresees how justice on Arrakis will look indistinguishable from tyranny across ten thousand worlds.",
                        "next": "b1_a09_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a10_e24",
        "title": "Oath of the Crucible",
        "prose": (
            '"The crucible does not create metal; it burns away every comfortable lie until only what can endure the fire remains." '
            "—from the Manual of Muad'Dib by Princess Irulan. "
            "Pre-dawn lilac washes the distant Shield Wall as three hundred Fedaykin death-commandos kneel "
            "in silent ranks across the sand apron below Tabr's ledges. Stilgar stands beside the banner "
            "pole holding Paul's maker hooks, while Lady Jessica watches from the cave mouth. Every trial "
            "of Voice, Weirding, Mentat sight, prescience, memory, and desert craft now awaits its final "
            "command."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Dedicate the Fedaykin strictly to liberating Arrakis and safeguarding Kynes's living desert, forbidding off-world holy war.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Stilgar strikes his crysknife to his forehead in deep tribal loyalty as the commandos swear to defend Arrakis's water and freedom first, earning a rare relieved exhale from Jessica.",
                        "next": "b1_a05_e08",
                    },
                    {
                        "text": "Younger zealots along the rear flanks murmur restlessly against restraining the Mahdi's sword, forcing Stilgar to silence them with a thunderous glare before the formation disperses.",
                        "next": "b1_a09_e08",
                    },
                    {
                        "text": "Your restrained oath thrills the water-masters, yet Jessica watches the burning eyes in the front rank and knows the green Atreides banner has already outgrown any single promise.",
                        "next": "b1_a06_e08",
                    },
                ],
            },
            {
                "text": "Unleash the full unified crucible—binding Voice, Weirding, Mentat strategy, and Sandriders into the storm that breaks the Imperium.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Three hundred cries of Ya Hya Chouhada shake loose pebbles off the cliff face; Stilgar raises your maker hooks toward Arrakeen while every discipline locks into unstoppable momentum.",
                        "next": "b1_a09_e08",
                    },
                    {
                        "text": "Jessica steps out of the cave shadow with tight pale lips, warning in private Chakobsa that unleashing this sharpened storm will burn away every restraint House Atreides ever valued.",
                        "next": "b1_a06_e08",
                    },
                    {
                        "text": "The desert roars back in absolute devotion, and in that electric instant you feel the terrifying ease of godhood—knowing no emperor on Kaitain possesses any shield against what you just forged.",
                        "next": "b1_a05_e08",
                    },
                ],
            },
            {
                "text": "Name yourself neither prophet nor tyrant, declaring instead that the crucible forged free men who owe obedience only to truth.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "reactions": [
                    {
                        "text": "Startled silence gives way to fierce, grounded resolve as veteran Fedaykin rise as equals rather than thralls, moving Stilgar to call you both brother and true Naib of the free.",
                        "next": "b1_a06_e08",
                    },
                    {
                        "text": "Several Sayyadina acolytes look bewildered by your refusal of sacred titles, whispering anxiously to Jessica that stripping away prophecy may drain the southern tribes' uniting courage.",
                        "next": "b1_a05_e08",
                    },
                    {
                        "text": "You refuse the crown of a god with clear, ringing honesty—yet in the hushed tears rolling down a dozen scarred cheeks, you realize refusing worship only makes legends call you purer still.",
                        "next": "b1_a09_e08",
                    },
                ],
            },
        ],
    },
]
