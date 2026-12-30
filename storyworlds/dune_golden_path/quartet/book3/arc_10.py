"""Book III (Children of Dune) · Arc 10: Crucible of the Pre-Born.

Mastering Harum's inner treaty against the Baron, Voice duels against Alia's priests,
Mentat counter-games with Farad'n, and testing the superhuman reflexes of the living
sandtrout hide.

24 bespoke SweepWeave 0.1.9 encounters (b3_a10_e01 .. b3_a10_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b3_a10_e01",
        "title": "The Parliament of Harum",
        "prose": (
            "\"An unruled multitude within the skull devours the living host before the desert sun can set.\" "
            "—from The Stolen Journals of Leto II. "
            "Beneath basalt silence, spice-perfumed darkness coils around your pulse as ten thousand ancestral voices press against your fragile nine-year-old ego. "
            "At the center of that interior court stands Harum, an iron-willed pharaoh whose desert dynasties survived floods and famine alike. "
            "Beyond Harum's ring of torches, Baron Vladimir Harkonnen's wet chuckle probes the weakest seams of your concentration, waiting for a single crack through which Alia's doom might spill."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Swear Harum's constitutional compact aloud, granting loyal ancestors strict counsel while barring every predatory ego from the helm.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Harum inclines his bronze-crowned head as the clamoring lineage falls into disciplined ranks, sealing the Baron behind a cold ring of desert kings who answer only your waking will.",
                        "next": "b3_a10_e09",
                    },
                    {
                        "text": "The Baron's laughter swells like oily smoke against Harum's barrier, mocking your parliament as a boy's nursery fable that will crack the moment true pain tests your bones.",
                        "next": "b3_a10_e10",
                    },
                    {
                        "text": "In the quiet after the oath, you realize Harum's iron stewardship mirrors the very tyranny Alia feared, trading chaotic possession for a colder, far more patient sovereignty.",
                        "next": "b3_a10_e11",
                    },
                ],
            },
            {
                "text": "Address the Baron directly across the inner dark and force him to reveal how he first loosened Alia's defenses.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Flattered by your daring, the Baron boasts of whispering through Alia's loneliness until she mistook his cruel appetite for her own cleverness, handing you the exact pattern of her ruin.",
                        "next": "b3_a10_e10",
                    },
                    {
                        "text": "Simply naming the old Harkonnen draws his suffocating scent of musk and decay straight into your throat, forcing Harum to wrench your breath free before the shadow can root.",
                        "next": "b3_a10_e11",
                    },
                    {
                        "text": "You notice the Baron never threatens you with brute terror alone; he bargains with curiosity, proving that Alia fell less to weakness than to her hunger for forbidden knowledge.",
                        "next": "b3_a10_e09",
                    },
                ],
            },
            {
                "text": "Ground your breathing in the dry limestone chill of the physical chamber until every ancestral ghost shrinks to memory.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stone grit beneath your knees anchors your pulse to the waking desert, shrinking kings and monsters alike into quiet libraries waiting politely behind locked doors of your choosing.",
                        "next": "b3_a10_e11",
                    },
                    {
                        "text": "Retreating into bare physical sensation starves Harum of authority, leaving the restless outer chorus murmuring along your temples like dry sand scouring the mortar of an old cistern.",
                        "next": "b3_a10_e09",
                    },
                    {
                        "text": "Even while you banish the voices, your fingers tap a Harkonnen cadence against the rock, revealing how subtly an unexamined bloodline writes itself into reflex before conscious thought arrives.",
                        "next": "b3_a10_e10",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Bind Harum's ancient law to Paul's desert austerity, forging a dual tribunal that cages the Baron in total silence.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pharaoh and Mahdi lock shields inside your consciousness, banishing the Baron to a soundless oubliette while granting you instant command over three millennia of tactical, linguistic, and desert craft.",
                        "next": "b3_a10_e09",
                    },
                    {
                        "text": "The double tribunal holds firm, yet the sheer weight of so many harnessed lives sends blood beading from your nostril, warning you how fragile human flesh remains beneath immortal counsel.",
                        "next": "b3_a10_e11",
                    },
                    {
                        "text": "Sealed inside his dark pit, the Baron still smiles through Alia's distant reflection, reminding you that conquering your own bloodline does nothing to save the Regent already lost to him.",
                        "next": "b3_a10_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e02",
        "title": "Censer Smoke and the Pitch of Command",
        "prose": (
            "Thick cinnamon incense hangs beneath the vaulted arches of Alia's Outer Chapel, where three senior Qizarate Voice-cantors form a triangular screen around the basalt dais. "
            "Behind a filigree bronze lattice, St. Alia watches with bright, feverish stillness while her priests test a layered vocal chord engineered to bend a child's nervous system into public kneeling. "
            "Their first low hum vibrates through the stone beneath your boots, seeking the exact resonant pitch of obedience while Lady Jessica's distant lessons echo sharp and cool in your ears."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Drop your reply half a tonal step beneath their unison drone so the chapel's own stone echoes shatter their cadence.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cool undertone rebounds off the vaulted ribs and strikes the lead cantor's chest, making him stumble mid-syllable while pilgrims whisper in uneasy awe across the incense-clouded nave.",
                        "next": "b3_a10_e10",
                    },
                    {
                        "text": "Alia taps a silver nail against the bronze lattice, snapping her cantors back into harsher unison that bruises your eardrums and forces you to brace against a marble pillar.",
                        "next": "b3_a10_e11",
                    },
                    {
                        "text": "Watching the priests flinch, you recognize Jessica's unmistakable phrasing hidden inside their liturgical drills—proof that someone in the Regency has been raiding Bene Gesserit training ciphers.",
                        "next": "b3_a10_e12",
                    },
                ],
            },
            {
                "text": "Refuse the vocal contest altogether and speak flat, unadorned Fremen Chakobsa invoking water-law over temple theater.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The desert tongue cuts cleanly through scented ritual, drawing rough nods of approval from two stillsuited Fedaykin veterans guarding the doorway while the priests lose their theatrical grip.",
                        "next": "b3_a10_e11",
                    },
                    {
                        "text": "The senior cantor sneers at your rustic phrasing and raises his gilded censer, reminding the crowd that Arrakeen's Temple answers to the living Regent rather than dry sietch customs.",
                        "next": "b3_a10_e12",
                    },
                    {
                        "text": "Behind the lattice, Alia's posture tightens at the old desert dialect, betraying that the foreign voice inside her mind despises the austerity of the very people she rules.",
                        "next": "b3_a10_e10",
                    },
                ],
            },
            {
                "text": "Feign momentary dizziness on one knee to study how closely Alia directs her priests' tempo from behind the screen.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Convinced their chord has landed, the cantors relax their guard for three priceless heartbeats, letting you trace Alia's silent finger-signals conducting their phrasing from the dark gallery.",
                        "next": "b3_a10_e12",
                    },
                    {
                        "text": "Yielding even a feigned knee emboldens the fanatics along the nave, who surge forward chanting Alia's titles until you must scramble upright to preserve Atreides dignity.",
                        "next": "b3_a10_e10",
                    },
                    {
                        "text": "From floor level you catch Alia's shadow clapping silently in crude, theatrical glee—a broad, meaty gesture wholly alien to your aunt's slender hands and Bene Gesserit poise.",
                        "next": "b3_a10_e11",
                    },
                ],
            },
            {
                "text": "[VOICE] Thread a scalpel-thin Bene Gesserit harmonic between their three throats, commanding the lead cantor to drop his censer.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The brazen chain slips from the cantor's numb fingers and clangs across the flagstones, scattering glowing spice coals while every priest in the chapel freezes in sudden superstitious terror.",
                        "next": "b3_a10_e10",
                    },
                    {
                        "text": "Your command breaks the priests' chorus, yet Alia answers from behind the bronze screen with a jagged counter-bark that leaves a bitter metallic taste drying across your palate.",
                        "next": "b3_a10_e12",
                    },
                    {
                        "text": "The instant the censer hits stone, Jessica's watching informant near the pillar slips silently out the side arch, carrying word that the nine-year-old boy already outstrips Temple masters.",
                        "next": "b3_a10_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e03",
        "title": "The Salusan Ledger of Farad'n",
        "prose": (
            "Glowglobes float low above a slate map-table where Duncan Idaho spreads three intercepted dispatches smuggled from Salusa Secundus. "
            "Between mundane CHOAM freight manifests sit Prince Farad'n Corrino's marginal annotations: troop rotations of the remaining Sardaukar legion, water-baron tariffs, and curious philosophical notes borrowed from Bene Gesserit primer-texts. "
            "Duncan's metal-gray Mentat eyes never leave the ink patterns as Princess Irulan leans over his shoulder, quietly measuring whether her young nephew intends a coup, a marriage treaty, or a far shrewder constitutional game."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Map Farad'n's troop movements against CHOAM grain shipments to prove whether Salusa prepares a raid or a bargaining posture.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan smiles a razor edge as your arithmetic exposes bare garrison rations on Salusa—Farad'n lacks the lift-capacity for invasion and is instead pricing his Sardaukar as political leverage.",
                        "next": "b3_a10_e11",
                    },
                    {
                        "text": "Irulan counters that Corrino princes rarely advertise their hidden Guild retainers in freight manifests, warning that purely numerical models miss the pride simmering beneath Wensicia's roof.",
                        "next": "b3_a10_e12",
                    },
                    {
                        "text": "Checking the date stamps reveals a third hand edited the freight tallies in transit, suggesting Alia's own priesthood salted the intelligence to bait Duncan into a rash strike.",
                        "next": "b3_a10_e13",
                    },
                ],
            },
            {
                "text": "Focus on Farad'n's philosophical glosses and ask Irulan which Sisterhood tutor could have reshaped a Corrino heir so quickly.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan traces a familiar cadence in the ink and admits with quiet admiration that Farad'n is outgrowing Wensicia's crude venom, becoming a scholar capable of honoring a true compact.",
                        "next": "b3_a10_e12",
                    },
                    {
                        "text": "Duncan scowls and sweeps a wooden marker off the slate, insisting that polished philosophy never stopped a Corrino blade from sliding between an Atreides child's shoulder ribs.",
                        "next": "b3_a10_e13",
                    },
                    {
                        "text": "Irulan's hesitation before naming the Wallach IX syllabi confirms what she dares not voice aloud: the Sisterhood already hedges its bets on Farad'n should both twins fall.",
                        "next": "b3_a10_e11",
                    },
                ],
            },
            {
                "text": "Draft a deliberately flawed reply for Duncan's smuggler network to test how swiftly Salusa detects a planted discrepancy.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan approves the counter-trap at once, sealing a subtly misdated spice-quota ledger that will smoke out every double courier between Arrakeen's spaceport and Farad'n's study.",
                        "next": "b3_a10_e13",
                    },
                    {
                        "text": "Irulan objects that baiting Farad'n before Jessica reaches him could drive the uncertain prince back into his mother's assassin plots, ruining a rare chance for bloodless alliance.",
                        "next": "b3_a10_e11",
                    },
                    {
                        "text": "As you compose the bogus figures, Duncan quietly observes that your cold delight in recursive counter-espionage echoes Thufir Hawat's darkest wartime habits rather than Paul's youthful honor.",
                        "next": "b3_a10_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Run a three-ply probability projection across Farad'n, Wensicia, and Alia to isolate the single move all three overlook.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Numbers snap into crystalline focus across your mind: Farad'n seeks neither throne nor vengeance alone, but a historian's legitimacy—making him the ideal royal scribe once Alia falls.",
                        "next": "b3_a10_e11",
                    },
                    {
                        "text": "Your relentless projection rattles Duncan, who recognizes the terrifying precision of a Tleilaxu-trained Mentat compressed into a child's skull and steps half a pace back from the table.",
                        "next": "b3_a10_e13",
                    },
                    {
                        "text": "Yet one cell of the matrix stubbornly refuses to close: Irulan's own quiet loyalty shifts unpredictably whenever Ghanima's safety collides with House Corrino's survival.",
                        "next": "b3_a10_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e04",
        "title": "Cilia on the Wrist",
        "prose": (
            "Twilight cools the jagged basalt shelf above the northern erg as wind scours your bare forearms with dry quartz dust. "
            "Two translucent, silvery-gray sandtrout—drawn out of deep dune-moisture by a drop of your spice-rich blood—glide smoothly across your wrist, their velvet cilia locking into living skin like roots drinking rain. "
            "Where they fuse, your pulse surges with terrifying, electric endurance while Naib Stilgar watches from the ridge below, torn between Fremen awe of Shai-Hulud's spawn and sudden dread of what you are becoming."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Steady your heart rate and invite the living membrane to seal cleanly up both forearms before testing its grip on stone.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The sandtrout flatten into a shimmering second hide that drinks your sweat and returns pure kinetic fire, letting your fingers dent weathered basalt without bruising skin or bone.",
                        "next": "b3_a10_e12",
                    },
                    {
                        "text": "Stilgar climbs the ledge with his hand resting uneasily on his crysknife hilt, muttering ancient litanies against any man who wears the Little Maker's wet flesh upon his own.",
                        "next": "b3_a10_e13",
                    },
                    {
                        "text": "Deep beneath the membrane's exhilaration, a cold chemical certainty whispers that once enough sandtrout lock across your ribs, no Bene Gesserit healer will ever peel them back off.",
                        "next": "b3_a10_e14",
                    },
                ],
            },
            {
                "text": "Peel the restless creatures back into a dry sand-bowl before Stilgar reaches the shelf, keeping the symbiosis hidden.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "With sharp prana-bindu control you dry your pores until the sandtrout disengage cleanly, allowing you to greet the old Naib with ordinary human hands and calm his creeping fear.",
                        "next": "b3_a10_e13",
                    },
                    {
                        "text": "Tearing the eager cilia away leaves scarlet welts across your wrists that sting with residual spice-burn, reminding you how fiercely the desert rejects half-hearted bargains.",
                        "next": "b3_a10_e14",
                    },
                    {
                        "text": "Stilgar spots the faint pearlescent slime still drying inside your sleeve cuff and says nothing, yet his troubled glance tells you he will report the omen to Lady Jessica.",
                        "next": "b3_a10_e12",
                    },
                ],
            },
            {
                "text": "Call Stilgar up to touch the fused membrane himself so the desert's fiercest traditionalist witnesses the sacrifice firsthand.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's calloused fingertips tremble against the warm, diamond-tough sheath; bowing his head, he whispers that Shai-Hulud has chosen a strange new vessel to preserve the dying dunes.",
                        "next": "b3_a10_e14",
                    },
                    {
                        "text": "Stilgar jerks his hand back as if scorched by furnace iron, swearing bitterly that Paul Muad'Dib bled like a man and never turned himself into a creature of the sands.",
                        "next": "b3_a10_e12",
                    },
                    {
                        "text": "When Stilgar touches your forearm, the sandtrout flare with instinctive hostility toward the moisture in his stillsuit gloves—teaching you that human intimacy itself will soon become perilous.",
                        "next": "b3_a10_e13",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Harmonize your sweat-glands with the Little Makers' water-hunger, turning the living sheath into a seamless desert stillsuit.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bio-chemical equilibrium clicks into place across your nerves: no drop of moisture escapes your body, your vision sharpens into dusk-violet clarity, and every muscle coils like tempered plasteel.",
                        "next": "b3_a10_e12",
                    },
                    {
                        "text": "The surge of nonhuman metabolism lifts you three meters across the shelf in a single twitch, nearly startling Stilgar over the cliff-lip before you catch his cloak in midair.",
                        "next": "b3_a10_e14",
                    },
                    {
                        "text": "In that dazzling rush of power, Jessica's stern warning surfaces inside memory: whoever outgrows mortal vulnerability risks forgetting why fragile humanity deserves to endure at all.",
                        "next": "b3_a10_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e05",
        "title": "The Baron's Whisper in Alia's Mirror",
        "prose": (
            "\"Abomination never announces itself with trumpets; it borrows a sister's smile and shifts the angle of her chin.\" "
            "—from Codex of the Inner Parliament. "
            "Inside the Regency dressing gallery above Arrakeen's spice-plaza, St. Alia lifts a crystal carafe of honeyed melange wine while silver mirrors double her silhouette across every wall. "
            "As she turns toward you with tender concern, her left shoulder rolls in a heavy, sensual swagger wholly foreign to an Atreides woman, and a familiar predatory glee flickers behind her bright blue-within-blue eyes."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Watch the reflection rather than her face and trace the prescient divergence whenever the Baron takes her tongue.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Through the silver glass you perceive twin probability wakes trailing behind Alia—one terrified girl pleading for rescue, and one bloated shadow already plotting the poisoning of your bloodline.",
                        "next": "b3_a10_e13",
                    },
                    {
                        "text": "Alia catches your unblinking gaze in the mirror and slams the crystal carafe down hard, demanding in brittle anger why her nephew inspects her like a Bene Gesserit inquisitor.",
                        "next": "b3_a10_e14",
                    },
                    {
                        "text": "Studying her bifurcated future reveals a chilling symmetry: the Baron inside Alia cannot see your path clearly either, because his old mind refuses to believe any Atreides would choose metamorphosis.",
                        "next": "b3_a10_e15",
                    },
                ],
            },
            {
                "text": "Speak softly of old Sietch Tabr mornings to summon the genuine aunt still trapped beneath the Harkonnen clamor.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "For three heartbreaking seconds the heavy swagger vanishes; tears well along Alia's lashes as she grips your wrist and whispers that the dead never stop bargaining inside her sleep.",
                        "next": "b3_a10_e14",
                    },
                    {
                        "text": "A harsh snort breaks through her sob before she can finish, and Alia shoves your hand away, sneering that desert sentimentality rotted Paul's empire from the root upward.",
                        "next": "b3_a10_e15",
                    },
                    {
                        "text": "Her momentary grief confirms the cruellest truth of the Regency: Alia has not vanished, which means every purge Javid signs still drags her conscious mind through waking torment.",
                        "next": "b3_a10_e13",
                    },
                ],
            },
            {
                "text": "Accept the spiced goblet calmly and pivot the conversation toward Farad'n's embassies to see which voice answers politics.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "The instant you mention House Corrino, Alia's cadence drops half an octave into cold mercantile spite, exposing the Baron's glee at playing old Kanly blood-feuds with imperial troops.",
                        "next": "b3_a10_e15",
                    },
                    {
                        "text": "Alia swirls her goblet suspiciously and refuses the bait, reminding you that nine-year-old wards do not interrogate the Regent about Landsraad diplomacy before their elders' council.",
                        "next": "b3_a10_e13",
                    },
                    {
                        "text": "Lowering the untouched rim from your lips, you detect a faint almond bitterness beneath the cinnamon—either Alia tests your poison-transmutation or the Baron already grows impatient.",
                        "next": "b3_a10_e14",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your spice-trance two heartbeats ahead to intercept the Baron's unspoken sentence before Alia's lips form it.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "You speak the Baron's mocking Giedi Prime proverb a split second ahead of Alia's throat, turning her face chalk-pale as both Regent and parasite recoil in unmasked shock.",
                        "next": "b3_a10_e13",
                    },
                    {
                        "text": "Interlocking prescient sight with another pre-born unleashes a blinding white feedback flare across the mirrors, leaving both of you gasping while shattered glass chimes onto the rug.",
                        "next": "b3_a10_e15",
                    },
                    {
                        "text": "Inside that brief oracle collision, you glimpse the Baron's deepest secret fear: he dreads Lady Jessica's calm Truthsayer eye far more than he fears all the desert's Fedaykin knives.",
                        "next": "b3_a10_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e06",
        "title": "Prana-Bindu at the Rim of the Pit",
        "prose": (
            "Lady Jessica waits barefoot across the swept limestone floor of her private Arrakeen practice vault, wearing unadorned black linen devoid of ducal ornament. "
            "Sunlight falls through narrow ceiling slits in harsh geometric bars as Duncan Idaho stands sentinel by the bolted oak door, stopwatch silent in his palm. "
            "\"Show me whether you govern your own nerves,\" Jessica tells you softly, stepping into a blurring Bene Gesserit combat glide aimed to force your child-sized body out of ancestral habit and into true personal discipline."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Slip inside Jessica's strike using purely your own breathing and footwork, barring every veteran swordsman in Other Memory.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your palm deflects Jessica's wrist by a hair's breadth without a trace of borrowed stance, drawing a rare, fierce flash of grandmotherly pride across her guarded Bene Gesserit eyes.",
                        "next": "b3_a10_e14",
                    },
                    {
                        "text": "Refusing ancestral shortcuts leaves your smaller frame a fraction slow against a Reverend Mother's sweep, sending you rolling sharply across dusty limestone before you recover your guard.",
                        "next": "b3_a10_e15",
                    },
                    {
                        "text": "Duncan notices that even while you win Jessica's approval, she never once turns her back to the bolted door—proof she already expects Alia's priesthood to raid her quarters.",
                        "next": "b3_a10_e16",
                    },
                ],
            },
            {
                "text": "Channel Duncan's own Ginaz swordmaster footwork through Other Memory to counter Jessica's feint with uncanny familiarity.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The centuries-honed pivot breaks Jessica's balance cleanly, demonstrating that under Harum's council you can borrow lethal mastery without surrendering your waking mind to the crowd.",
                        "next": "b3_a10_e15",
                    },
                    {
                        "text": "Jessica halts dead in her tracks with chilling suspicion, warning you in clipped Sisterhood cadence that borrowing dead reflexes is the first sweet step onto Alia's precipice.",
                        "next": "b3_a10_e16",
                    },
                    {
                        "text": "By the door, Duncan's jaw tightens at seeing his own lost youth mirrored inside a nine-year-old boy, widening the silent ache between the ghola's loyalty and his dread of prescient gods.",
                        "next": "b3_a10_e14",
                    },
                ],
            },
            {
                "text": "Yield the opening clash and question Jessica bluntly about why the Sisterhood still demands an Abomination test for you.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica lowers her hands and answers without evasion, confessing that Wallach IX fears another uncontrolled Kwisatz Haderach far more than it fears Baron Harkonnen wearing her daughter's face.",
                        "next": "b3_a10_e16",
                    },
                    {
                        "text": "She strikes your collarbone lightly with two rigid fingers before stepping back, chiding you that verbal evasion in the combat pit earns a grave faster than an honest mistake.",
                        "next": "b3_a10_e14",
                    },
                    {
                        "text": "Watching Jessica defend the Sisterhood's cold arithmetic, you realize she already plans to train Prince Farad'n on Salusa Secundus as a counterweight should Atreides blood slip her leash.",
                        "next": "b3_a10_e15",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Accelerate your prana-bindu strike across three dead angles simultaneously, freezing your fingertips an inch from Jessica's throat.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A sharp hiss of displaced air fills the vault as Jessica freezes under your poised hand; she exhales slowly, acknowledging with quiet terror that the pupil has already outstripped the Sisterhood.",
                        "next": "b3_a10_e14",
                    },
                    {
                        "text": "Jessica twists beneath your wrist with blistering veteran instinct, grazing your shoulder as you both rebound apart, each breathing hard in mutual realization that neither will submit easily.",
                        "next": "b3_a10_e16",
                    },
                    {
                        "text": "Duncan clicks his stopwatch shut in grim silence, privately calculating that no ordinary assassin—neither Laza tiger nor Corrino guardsman—could survive two seconds inside your reach.",
                        "next": "b3_a10_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e07",
        "title": "The Tleilaxu Footnote in Farad'n's Envoy",
        "prose": (
            "Mist rises from ornamental water-basins inside a humid Arrakeen conservatory where an accredited Corrino courier bows low, offering a wax-sealed shigawire cylinder bearing Prince Farad'n's golden lion crest. "
            "Beside the stone fern-trough, Duncan Idaho folds his arms with quiet Mentat vigilance while noticing an unnatural quarter-second delay between the envoy's polite smile and the twitch of his lower eyelids. "
            "Beneath the perfume of wet moss and Corrino parchment lingers the faint sterile tang of a Tleilaxu axolotl clinic."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Interrogate the envoy on mundane Salusan weather and troop slang until his stolen Face Dancer persona misses a nuance.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Asked to name the garrison mess-bell at Salusa's northern wall, the courier hesitates half a breath too long, confirming Duncan's suspicion that Tleilaxu mimetics now shadow Farad'n's mail.",
                        "next": "b3_a10_e15",
                    },
                    {
                        "text": "The shapeshifter pivots smoothly into stiff imperial formality, rebuking your impertinent questions and demanding a sealed receipt before Alia's protocol clerks log an insult to House Corrino.",
                        "next": "b3_a10_e16",
                    },
                    {
                        "text": "Watching the imposter mimic Farad'n's hand gestures with eerie precision, you infer that Tleilaxu observers have already penetrated Wensicia's inner household without her arrogant notice.",
                        "next": "b3_a10_e09",
                    },
                ],
            },
            {
                "text": "Accept the cylinder with apparent innocence so Duncan can read its micro-encoded poison and trace the Guild courier chain.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You slide the warm cylinder into a shielded pouch without tripping its contact needle, earning Duncan's crisp nod as the unsuspecting envoy retreats believing his mission succeeded.",
                        "next": "b3_a10_e16",
                    },
                    {
                        "text": "Before the envoy clears the fern-arch, a Temple proctor enters demanding custody of all Corrino correspondence, forcing a tense standoff over who truly controls Atreides security.",
                        "next": "b3_a10_e09",
                    },
                    {
                        "text": "Later inspection proves the shigawire carries genuine conciliatory prose from Farad'n wrapped inside a Tleilaxu casing—someone wants you to execute an honest negotiator by mistake.",
                        "next": "b3_a10_e15",
                    },
                ],
            },
            {
                "text": "Speak a clipped Bene Gesserit recognition phrase at the envoy's temple to rattle whatever conditioning holds his mask.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The courier's cheek ripples like cooling wax for an instant before snapping rigid, betraying his Face Dancer nerves while leaving him terrified of how much an Atreides child knows.",
                        "next": "b3_a10_e09",
                    },
                    {
                        "text": "Unnerved by the sudden exposure, the agent triggers a flash-pellet at his boots and vaults over the wet fern wall, scattering frightened gardeners across the conservatory flagstones.",
                        "next": "b3_a10_e15",
                    },
                    {
                        "text": "Duncan recovers a dropped brass seal from the gravel and murmurs that the Tleilaxu are no longer merely selling eyes or gholas—they are hunting for the secret of your pre-born power.",
                        "next": "b3_a10_e16",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-index his micro-tremors, Guild transit stamps, and wax resin to unmask both his Tleilaxu master and his local buyer.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You recite his Heighliner berth, his altered wax formula, and Javid's secret Temple payoff in one calm breath, freezing the Face Dancer cold until Duncan disarms him without blood.",
                        "next": "b3_a10_e15",
                    },
                    {
                        "text": "Cornered by total deduction, the shapeshifter bites a hidden poison capsule behind his molars, leaving you holding a dead mask while Duncan swears softly over lost interrogation leads.",
                        "next": "b3_a10_e09",
                    },
                    {
                        "text": "The dead courier's ledger still delivers a devastating irony: Farad'n himself alerted the Guild to a leak on Salusa, quietly testing whether you possess the wit to become his match.",
                        "next": "b3_a10_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e08",
        "title": "Liturgy of the Seven Overtone Priests",
        "prose": (
            "Morning light spills through red plaz-glass lancets along the colonnade of Alia's Great Temple, bathing the marble floor in arterial crimson. "
            "Seven scarlet-robed acolytes step into a precision acoustic crescent across your path, pitching their ritual blessing into a hypnotic Bene Gesserit lock meant to freeze your stride before a gathering crowd of desert pilgrims. "
            "At the far end of the colonnade, Naib Stilgar grips his water-ring cord in silent fury while Alia's painted portrait gazes down from the gilded dome."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Break their acoustic crescent by striding straight into the dead acoustic node between the third and fourth acolytes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Stepping into the silent pocket turns their overlapping resonance against their own ears; the acolytes wince and stumble apart while Stilgar laughs softly beneath his desert hood.",
                        "next": "b3_a10_e16",
                    },
                    {
                        "text": "The outer priests whirl quickly to close the gap with gilded staves, accusing you loudly before the pilgrims of profaning the morning liturgy of St. Alia of the Knife.",
                        "next": "b3_a10_e09",
                    },
                    {
                        "text": "Passing close to the fourth priest's sleeve, you catch the scent of sweet Arrakeen soap rather than sietch spice—these are off-world opportunists masquerading as desert holy men.",
                        "next": "b3_a10_e10",
                    },
                ],
            },
            {
                "text": "Answer their chanting with the stark funeral litany of Muad'Dib's blind walk, shaming the Temple's gilded theater.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Pilgrims drop to quiet reverence as your bare words invoke the real desert Paul loved, leaving the overtone priests marooned in hollow pomp beneath their scarlet hoods.",
                        "next": "b3_a10_e09",
                    },
                    {
                        "text": "Two zealous Qizarate captains shout over your refrain, warning the crowd that anyone who pits dead Muad'Dib against his living sister flirts with heresy and water-forfeiture.",
                        "next": "b3_a10_e10",
                    },
                    {
                        "text": "Stilgar bows his head in fierce nostalgia, yet his eyes glint with dangerous messianic fervor—proving that invoking Paul's memory can ignite the very fanaticism you hope to tame.",
                        "next": "b3_a10_e16",
                    },
                ],
            },
            {
                "text": "Endure the full vocal pressure without flinching so Stilgar and every Fremen witness see how empty their spells remain.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Anchored by Harum's calm inner tribunal, you stand unmoved as their chanting peaks and collapses into breathless silence, winning awed murmurs from every desert warrior along the colonnade.",
                        "next": "b3_a10_e10",
                    },
                    {
                        "text": "Enduring seven layered voices at close range drives a dull iron spike behind your temples, leaving your vision swimming with crimson afterimages long after the priests retreat.",
                        "next": "b3_a10_e16",
                    },
                    {
                        "text": "As the acolytes file away in humiliated haste, one junior priest slips a folded parchment into Stilgar's robe—a quiet signal that even inside Alia's Temple, rebels are counting blades.",
                        "next": "b3_a10_e09",
                    },
                ],
            },
            {
                "text": "[VOICE] Turn their own seven-part cadence back upon them with a single imperative syllable that forces all seven priests to bow.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Seven scarlet backs fold toward the crimson marble as if struck by one desert gust; complete silence blankets the colonnade while Stilgar watches the heir of Muad'Dib claim command.",
                        "next": "b3_a10_e16",
                    },
                    {
                        "text": "The senior cantor fights through your compulsion with bleeding lips, screaming for Temple guards to arrest a demon child who steals the sacred Voice of the Regent.",
                        "next": "b3_a10_e10",
                    },
                    {
                        "text": "Seeing grown priests kneel to a single tone fills Stilgar with sudden uneasy awe—he realizes the boy he raised is already forging an authority harsher than any Naib's council.",
                        "next": "b3_a10_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e09",
        "title": "Harum's Seal Against the Swarm",
        "prose": (
            "\"We bred for a mind that could look down the long corridor of blood; we forgot how loudly the corridor shouts back.\" "
            "—from Private Litanies of Lady Jessica. "
            "Inside a spice-saturated trance cell cut deep into bedrock, your breathing slows until centuries unravel like dry papyrus. "
            "Baron Vladimir Harkonnen presses against the outer ring of your inner treaty, offering whispered maps of Alia's hidden treasury and secret guards in exchange for one tiny unguarded threshold—while Harum raises his bronze rod and demands an irrevocable seal."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Ratify Harum's permanent inner charter, granting every compliant ancestor a voice in council while walling the Baron behind eternal silence.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Golden desert light floods the interior court as Harum strikes his seal; the roaring horde settles into an ordered parliament whose pooled wisdom obeys your singular waking intent.",
                        "next": "b3_a10_e17",
                    },
                    {
                        "text": "Before the wall slams shut, the Baron hurls a venomous storm of Harkonnen cruelties across your nerves, leaving your hands trembling with cold sweat on the stone bench.",
                        "next": "b3_a10_e18",
                    },
                    {
                        "text": "Surveying the orderly assembly, you realize your inner peace mirrors the empire you must someday build—an absolute hierarchy erected so chaos can never consume the species.",
                        "next": "b3_a10_e19",
                    },
                ],
            },
            {
                "text": "Extract the Baron's intelligence about Alia's Temple vaults first, keeping Harum poised to slam the gate at the first sign of deceit.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You harvest the exact names of Javid's paid assassins and the hidden stair behind Alia's dais before Harum drops the obsidian portcullis straight across the Baron's gloating grin.",
                        "next": "b3_a10_e18",
                    },
                    {
                        "text": "Even three seconds of bargaining smears the Baron's greedy cadence across your inner ear, making your next waking phrase sound uncomfortably cruel when Jessica checks your trance.",
                        "next": "b3_a10_e19",
                    },
                    {
                        "text": "Reflecting on the bargain, you understand why the Bene Gesserit dread Abomination: the Baron never lies about human vanity, which makes his darkest counsel horribly practical.",
                        "next": "b3_a10_e17",
                    },
                ],
            },
            {
                "text": "Summon Lady Jessica's remembered Bene Gesserit litany against fear to cool the spice-trance before either king or Baron dominates.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The austere rhythm of the Sisterhood sweeps through your blood like clean mountain wind, quieting both Harum's ancient severity and Harkonnen malice until only your breathing remains.",
                        "next": "b3_a10_e19",
                    },
                    {
                        "text": "Harum warns in deep resonant disapproval that a Bene Gesserit litany meant for single-lived mortals cannot hold back an oceanic bloodline once full spice-metamorphosis begins.",
                        "next": "b3_a10_e17",
                    },
                    {
                        "text": "Opening your eyes, you find Jessica watching through the cell's observation slit, her expression softening with momentary hope that she can still steer you back toward Wallach IX.",
                        "next": "b3_a10_e18",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Enlist both male and female lineages beneath Harum's covenant, fusing the terrifying place the Sisterhood dare not look.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Reverend Mothers and ancient kings clasp hands across the genetic gulf inside your mind; the Baron shrinks to a dust-mote howling harmlessly outside an unbreakable citadel of self.",
                        "next": "b3_a10_e17",
                    },
                    {
                        "text": "Bridging both sides of the genetic chasm floods your skull with blinding memories of ancient plagues and fallen stars, leaving you kneeling on cold stone fighting for air.",
                        "next": "b3_a10_e19",
                    },
                    {
                        "text": "When Jessica unlocks the door and reads your calm pupils, she realizes with a shiver that neither the Sisterhood's breeding charts nor her daughter's madness can match what stands before her.",
                        "next": "b3_a10_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e10",
        "title": "Counterpoint in the Acoustic Dome",
        "prose": (
            "High beneath the ribbed brass ceiling of Alia's Inner Sanctum, Javid's hand-picked priest-interrogators encircle a polished obsidian table while Princess Irulan records every word on ridulian crystal. "
            "Armed with pilfered Bene Gesserit trigger phrases from Alia's private notebooks, two confessors strike alternating vocal keys designed to jar your breath out of rhythm and force a confession of disloyalty to the Regency. "
            "Every echo returns amplified from the gilded ribs overhead, turning the chamber itself into an instrument of coercion."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Pitch your calm rebuttal straight into the brass dome's center so the rebounding echo drowns both interrogators mid-sentence.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Acoustic physics turns traitor on Javid's clerks: your crisp syllable blossoms overhead like thunder, rattling their ink-styli and forcing the senior confessor to clap palms over his ears.",
                        "next": "b3_a10_e18",
                    },
                    {
                        "text": "The second interrogator shifts sharply into a piercing falsetto that cuts beneath your rebound, snapping your teeth together before you can turn the chamber's acoustics a second time.",
                        "next": "b3_a10_e19",
                    },
                    {
                        "text": "Irulan records the entire exchange with a faint, approving slant of her pen, quietly preserving sworn evidence that Alia's priesthood now deploys forbidden Sisterhood coercion against royal heirs.",
                        "next": "b3_a10_e20",
                    },
                ],
            },
            {
                "text": "Address Princess Irulan directly in crisp imperial court etiquette, refusing to dignify Javid's priests as lawful judges.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Irulan rises smoothly to cite Landsraad charter law, boxing the flustered confessors inside procedural precedent until they must adjourn the tribunal rather than scandalize the Great Houses.",
                        "next": "b3_a10_e19",
                    },
                    {
                        "text": "The chief priest slams his bronze staff against the obsidian table, sneering that Corrino paper charters hold zero water where St. Alia's sacred Regency governs Arrakis.",
                        "next": "b3_a10_e20",
                    },
                    {
                        "text": "While arguing jurisdictional law, Irulan slides a tiny folded note beneath your wrist—confirming that Alia's own guards have begun taking private retainers from Farad'n's Salusan bankers.",
                        "next": "b3_a10_e18",
                    },
                ],
            },
            {
                "text": "Calmly quote the exact Bene Gesserit primer page they stole their phrasing from, exposing their sloppy pitch modulation.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Humiliated by a child dissecting their borrowed vowels syllable by syllable, the two priests redden and stumble over their notes while Irulan hides a cool smile behind her crystal tablet.",
                        "next": "b3_a10_e20",
                    },
                    {
                        "text": "Your clinical precision backfires with Alia's hidden watchers: a curtain rustles in the upper gallery as Javid signals guards to double surveillance around your sleeping quarters.",
                        "next": "b3_a10_e18",
                    },
                    {
                        "text": "Hearing your effortless command of Reverend Mother doctrine, Irulan wonders privately whether Alia's dread of you stems from madness or from accurate recognition of her own replacement.",
                        "next": "b3_a10_e19",
                    },
                ],
            },
            {
                "text": "[VOICE] Weave an imperceptible hypnotic counter-chord that compels the lead confessor to read aloud Javid's secret purge orders.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Eyes glazing behind his scarlet cowl, the confessor recites three sealed arrest warrants targeting loyal Naibs straight into Irulan's crystal recorder before his horrified colleague can gag him.",
                        "next": "b3_a10_e18",
                    },
                    {
                        "text": "The priest fights your vocal snare halfway through the second warrant, biting his own tongue bloody rather than speak Alia's name while alarm chimes clang down the brass stair.",
                        "next": "b3_a10_e20",
                    },
                    {
                        "text": "As chaos erupts across the obsidian table, Irulan pockets the recorded crystal with icy precision, knowing you have just handed rebel sietches the legal spark to march on Arrakeen.",
                        "next": "b3_a10_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e11",
        "title": "Three Moves Past Corrino's Crown",
        "prose": (
            "Wax tapers flicker beside a carved bone cheops board overlooking Arrakeen's midnight irrigation canals, where humid air smells faintly of damp alfalfa and dying dunes. "
            "Duncan Idaho positions black and ivory stones representing Prince Farad'n's Sardaukar cadre, Wensicia's covert assassins, Alia's unstable priesthood, and Lady Jessica's quiet diplomatic shadow. "
            "\"Every house on the board thinks this is a dynasty dispute,\" Duncan murmurs, sliding a bone king toward the center. \"Show me the Mentat line that survives when all four knives fall at once.\""
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Sacrifice control of Arrakeen's formal court on the board so Jessica can reach Salusa and turn Farad'n into an ally.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Duncan's eyes widen as the sacrificed squares lock Farad'n's ambition onto Jessica's disciplined tutelage, neutralizing Wensicia's venom while stripping Alia of her favorite external scapegoat.",
                        "next": "b3_a10_e19",
                    },
                    {
                        "text": "He shakes his head sharply, insisting that handing Jessica over to Corrino soil risks losing the only Reverend Mother capable of holding loyal Fremen together if Alia snaps.",
                        "next": "b3_a10_e20",
                    },
                    {
                        "text": "Pushing the ivory marker toward Salusa, Duncan realizes with quiet unease that you already foresee his own reluctant role as Jessica's abductor before he has ever conceived the plan.",
                        "next": "b3_a10_e21",
                    },
                ],
            },
            {
                "text": "Play the deep-desert counter-gambit: cut off Arrakeen's melange pipelines until CHOAM and Salusa both starve for terms.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Duncan nods in grim respect as the economic chokepoint collapses every off-world coalition on the board, proving that whoever commands the living erg still owns the empire's throat.",
                        "next": "b3_a10_e20",
                    },
                    {
                        "text": "A spice embargo buys short-term leverage, Duncan warns, yet starving the Spacing Guild risks driving Navigators straight into an emergency pact with Alia's desperate priests.",
                        "next": "b3_a10_e21",
                    },
                    {
                        "text": "Looking down at the black stones encircling the canal-ringed city, you admit silently that breaking Arrakeen's green luxury will hurt loyal water-traders as harshly as corrupt priests.",
                        "next": "b3_a10_e19",
                    },
                ],
            },
            {
                "text": "Sweep the cheops markers aside and challenge Duncan's hidden assumption: why does he assume Farad'n wants the throne at all?",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Duncan freezes with an ivory piece poised between thumb and finger, suddenly seeing that a prince raised beneath Wensicia's shrill cruelty might crave honorable purpose far more than imperial pomp.",
                        "next": "b3_a10_e21",
                    },
                    {
                        "text": "Duncan sighs and sets the bone king firmly back down, reminding you that young heirs rarely get to choose modesty once Sardaukar colonels begin polishing ceremonial armor.",
                        "next": "b3_a10_e19",
                    },
                    {
                        "text": "Your sharp reading of Farad'n's unspoken weariness troubles Duncan deeply—it echoes the way Paul once read men's souls before locking them inside an inescapable prescient script.",
                        "next": "b3_a10_e20",
                    },
                ],
            },
            {
                "text": "[MENTAT] Compute the exact nine-turn sacrifice tree that strips Farad'n's Sardaukar while binding his bloodline to Ghanima's survival.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Stone after stone clicks into an airtight geometric trap: Wensicia exiled, Farad'n reshaped into a disciplined consort, and Alia's Regency isolated without plunging the Landsraad into nuclear fire.",
                        "next": "b3_a10_e19",
                    },
                    {
                        "text": "Duncan stares at the final configuration with stormy eyes, protesting that treating your twin sister's marriage like a ledger column makes you colder than any Bene Gesserit breeder.",
                        "next": "b3_a10_e21",
                    },
                    {
                        "text": "At the board's edge stands one unmoved bone piece representing yourself—reminding both Mentat and prince that the architect of this victory cannot remain human to enjoy it.",
                        "next": "b3_a10_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e12",
        "title": "The Blur Across the Rock-Sill",
        "prose": (
            "Above a jagged granite escarpment east of False Wall South, scorching midday air shimmers off pale scree twenty meters below your boots. "
            "Sheathed from collarbone to heel in the translucent living sandtrout hide, you poise on the cliff lip while Duncan Idaho and Naib Stilgar watch from the canyon floor beside a parked desert ornithopter. "
            "Every cell in your altered muscles hums with coiled biomechanical tension, daring you to leap without rope or suspensor and measure the true threshold of inhuman speed."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Step off the escarpment in controlled prana-bindu alignment, letting the sandtrout membrane channel impact straight into a flat sprint.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your heels kiss loose scree and explode forward in a thirty-meter blur of sunlit dust, halting beside the ornithopter wing with steady pulse while Stilgar gasps Shai-Hulud's sacred name.",
                        "next": "b3_a10_e20",
                    },
                    {
                        "text": "Raw force outruns your steering by a split second; your shoulder clips a basalt spire, shattering red stone into flying gravel while Duncan sprints forward expecting broken ribs.",
                        "next": "b3_a10_e21",
                    },
                    {
                        "text": "Landing unmarked after a fatal drop leaves Duncan strangely silent—he realizes no Swordmaster of Ginaz could ever defend human freedom against a creature moving at that velocity.",
                        "next": "b3_a10_e22",
                    },
                ],
            },
            {
                "text": "Descend in three deliberate bounding ricochets across the cliff ledges so your mortal nervous system learns every gradient of force.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Each toe-hold cracks weathered granite cleanly as you calibrate stride, balance, and deceleration, arriving at canyon floor with complete surgical command over the living carapace.",
                        "next": "b3_a10_e21",
                    },
                    {
                        "text": "Holding back half your strength makes the impatient sandtrout cilia bunch painfully beneath your ribs, resisting human caution like a wild maker fighting tight driver hooks.",
                        "next": "b3_a10_e22",
                    },
                    {
                        "text": "Stilgar notes with relief that you still choose sand-craft footwork over reckless spectacle, mistaking careful calibration for proof that the boy inside remains safely Fremen.",
                        "next": "b3_a10_e20",
                    },
                ],
            },
            {
                "text": "Halt on the brink and test a standing vertical leap onto an overhanging crag rather than showing off before stunned witnesses.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You clear four meters straight upward with soundless grace, confirming the hide's shear strength privately without turning yourself into a terrifying desert myth before Stilgar's troop.",
                        "next": "b3_a10_e22",
                    },
                    {
                        "text": "Duncan calls up wryly from the shadow of the thopter that hiding monsters behind polite modesty never kept an empire from discovering what lurks beneath its throne.",
                        "next": "b3_a10_e20",
                    },
                    {
                        "text": "Up on the lonely crag you catch your reflection in a vein of mica—even your posture has lengthened slightly, betraying the first irreversible geometry of a three-thousand-year metamorphosis.",
                        "next": "b3_a10_e21",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Unleash full fused-sheath acceleration across the canyon floor, plucking Duncan's thrown practice dart cleanly out of midair.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Time stretches like warm honey as you descend faster than human sight can track, closing two fingers around the whistling steel dart an inch before it strikes the basalt cairn.",
                        "next": "b3_a10_e20",
                    },
                    {
                        "text": "The shockwave of your braking skids loose boulders across Stilgar's path, bruising your shin on jagged flint and reminding you that sandtrout toughness does not abolish kinetic consequence.",
                        "next": "b3_a10_e22",
                    },
                    {
                        "text": "Accepting his steel dart back from a nine-year-old hand, Duncan's face goes bleak with prophecy—he knows now that whoever wears this hide will outlive every love he ever possessed.",
                        "next": "b3_a10_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e13",
        "title": "The Blind Spot Inside Spice-Sight",
        "prose": (
            "\"To look too greedily into tomorrow is to lock oneself inside a prison whose mortar is certainty.\" "
            "—from The Preacher's Discourses at Arrakeen. "
            "Inside an abandoned ecological monitoring station half-buried in drifting cinnamon sand, wind whistles through cracked barometer louvers while melange dust coats your lips. "
            "Reaching into unassisted spice-trance, you map the braided futures converging over Arrakeen—only to strike shimmering nodal voids where St. Alia's fevered prescience, Lady Jessica's Sisterhood contingencies, and Farad'n's unspoken choices cancel one another into silver haze."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Probe straight through the silver haze where Alia's oracle collides with yours, accepting the blinding cost of clear vision.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "The mist parts along a razor corridor revealing Alia's Temple doors trembling under rebel hammers and the blind Preacher stepping up sandstone stairs toward one final confrontation.",
                        "next": "b3_a10_e21",
                    },
                    {
                        "text": "Forcing open the nodal blind spot triggers a searing migraine behind your eye-sockets as Alia's frantic counter-vision lashes back across time, leaving metallic blood warming your tongue.",
                        "next": "b3_a10_e22",
                    },
                    {
                        "text": "Even inside that hard-won clarity, you notice one terrible truth: the sharper you define tomorrow's track, the more ruthlessly you trap Alia inside the exact doom she dreads.",
                        "next": "b3_a10_e23",
                    },
                ],
            },
            {
                "text": "Turn away from oracle certainty and rely on Mentat inference over the visible edges surrounding each prescient blind spot.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Mapping the shadow's silhouette rather than piercing its heart reveals every logistics bottleneck without locking fate into stone, preserving precious human freedom inside the coming storm.",
                        "next": "b3_a10_e22",
                    },
                    {
                        "text": "Harum murmurs inside memory that dry deduction misses the irrational fanaticism of dying empires, warning that unmapped voids swallow cautious princes who decline to seize the rudder.",
                        "next": "b3_a10_e23",
                    },
                    {
                        "text": "Measuring the blind spot's exact contour sparks a startling ambition: someday you might breed human beings who carry this protective invisibility inside their very cells forever.",
                        "next": "b3_a10_e21",
                    },
                ],
            },
            {
                "text": "Anchor the trance in Jessica's remembered heartbeat so you weigh human stakes before following any glittering prophetic thread.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Compassion steadies the dizzying cascade of timelines, showing you where sparing a single broken enemy or rescuing a frightened hostage can redirect an entire century of blood.",
                        "next": "b3_a10_e23",
                    },
                    {
                        "text": "Clinging to tender human attachments blurs the farther branches of the Golden Path, forcing you to watch two grim millennia flicker with threatened extinction across the stars.",
                        "next": "b3_a10_e21",
                    },
                    {
                        "text": "Through Jessica's calm emotional prism you realize how fiercely your grandmother fears losing a second generation of Atreides children to the cold seduction of prophetic absolutism.",
                        "next": "b3_a10_e22",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Weave a deliberate blind veil across your own future wake so Alia's frantic spice-trances find only empty desert silence.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Your projected choices fold inward like sand dunes erasing bootprints in a crosswind; miles away in Arrakeen, Alia's oracle glass clouds white as she loses your trail completely.",
                        "next": "b3_a10_e21",
                    },
                    {
                        "text": "Hiding your own wake from another oracle demands fierce split-mind tension, leaving you shivering against the rusted barometer casing while frost-cold sweat dries along your neck.",
                        "next": "b3_a10_e23",
                    },
                    {
                        "text": "Yet concealing yourself from Alia also blinds you to one approaching ripple—someone wearing old Fremen rags already walks across the outer erg singing your father's bitter psalms.",
                        "next": "b3_a10_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e14",
        "title": "The Sandtrout's Thirst for Canal Water",
        "prose": (
            "Beside an irrigated palm-ditch cut deep across what was once bone-dry erg, humid air hangs thick with rank algae and sweet date blossoms. "
            "Naib Stilgar kneels to inspect the plaster lip of Alia's newest catchment sluice while your fused sandtrout hide instantly recoils from the open water's vapor, tightening into hard, pearlescent scales along your forearms. "
            "Beneath the sudden stinging contraction, a sharp echo of Chani's dry-sietch discipline warns you that open moisture is already strangling both Shai-Hulud and the living skin clinging to your bones."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Step closer to the damp bank and force your nerves to endure the sandtrout's searing panic without breaking discipline.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Sweat hissingly seals inside your armored pores as the living skin learns to tolerate brief moisture near-miss without bolting, giving you command where raw instinct once panicked.",
                        "next": "b3_a10_e22",
                    },
                    {
                        "text": "A drop of canal spray flicks across your wrist and raises a pale sizzling blister beneath the cilia, making you stagger back while Stilgar grabs your cloak in sudden alarm.",
                        "next": "b3_a10_e23",
                    },
                    {
                        "text": "Enduring the chemical burn reveals your future body's fatal secret: water will always remain your one true poison, binding your mortal survival directly to the desert's harshness.",
                        "next": "b3_a10_e24",
                    },
                ],
            },
            {
                "text": "Trace the plaster cracks with Stilgar and teach him how unchecked qanat irrigation suffocates deep sandtrout breeding beds.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Stilgar studies the damp salt-crust choking nearby dune grass and nods gravely, realizing at last that Pardot Kynes's green paradise carries a hidden death sentence for Shai-Hulud.",
                        "next": "b3_a10_e23",
                    },
                    {
                        "text": "Stilgar frowns over the cool running water, protesting bitterly that generations of Fremen bled for these palm groves and will never willingly return their children to dry thirst.",
                        "next": "b3_a10_e24",
                    },
                    {
                        "text": "Listening to Stilgar defend the green ditches reminds you of Chani's quiet heartbreak: the desert warriors conquered the universe only to buy the very soft luxury that unmakes them.",
                        "next": "b3_a10_e22",
                    },
                ],
            },
            {
                "text": "Kick a fist-sized keystone loose from the canal parapet to gauge how swiftly the sandtrout hunger reacts to escaping water.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Plaster crumbles like dry pastry under a casual flick of your boot; the living hide pulses in fierce ecological approval as spilled moisture sinks harmlessly into thirsty sand.",
                        "next": "b3_a10_e24",
                    },
                    {
                        "text": "Stilgar seizes your shoulder with old Naib anger, warning that vandalizing public qanats in broad daylight hands Alia's priesthood every pretext to declare you a mad desert demon.",
                        "next": "b3_a10_e22",
                    },
                    {
                        "text": "As muddy water foams into the ditch floor, you spot wild sandtrout darting instantly beneath the wet bank to wall off the leak—nature itself already fighting Arrakeen's engineers.",
                        "next": "b3_a10_e23",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Commune with the chemical dread pulsing through your living hide, turning repulsion into a compass for every hidden qanat.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Every underground cistern and sealed pump within ten kilometers blooms like cold blue fire against your altered senses, mapping Alia's entire ecological betrayal across the dying dune belt.",
                        "next": "b3_a10_e22",
                    },
                    {
                        "text": "Opening your nerves fully to the Little Makers' collective thirst nearly overwhelms human speech, leaving you hissing dry Chakobsa syllables until Stilgar shakes you gently back to earth.",
                        "next": "b3_a10_e24",
                    },
                    {
                        "text": "Deep inside that sensory map you recognize Chani's quiet grief—saving the worms means breaking the lush dream her father Liet-Kynes died to plant across these red ridges.",
                        "next": "b3_a10_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e15",
        "title": "Chani's Warning Across the Genetic Veil",
        "prose": (
            "Midnight quiet fills a rock-cut alcove scented with crushed sage and roasted spice-coffee where you rest between brutal drills. "
            "Inside the hushed amphitheater of Other Memory, your mother Chani steps past Harum's bronze sceptre—not as a screaming ghost seeking dominion, but with fierce Sietch Tabr tenderness in her dark eyes. "
            "She looks past your shimmering forearms straight into your nine-year-old heart, asking quietly whether any Golden Path is worth forfeiting human love, mortal touch, and the right to die beside one's own kind."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Answer Chani honestly that Paul flinched from the terrible metamorphosis, leaving his son to pay the solitary price for humanity.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Chani's fierce chin trembles only once before she lays a remembered desert palm upon your brow, honoring a courage harsher than any Fedaykin raid even as tears wet her cheeks.",
                        "next": "b3_a10_e23",
                    },
                    {
                        "text": "Her voice rises with sudden desert wrath, crying that Paul chose love over monstrous eternity and warning you never to judge a father whose pain you have not yet borne.",
                        "next": "b3_a10_e24",
                    },
                    {
                        "text": "Standing beside Chani in the inner dusk, Jessica's genetic memory remains chillingly silent—revealing that the Sisterhood's breeding ambition secretly welcomes the sacrifice a mother weeps over.",
                        "next": "b3_a10_e17",
                    },
                ],
            },
            {
                "text": "Promise Chani you will guard Ghanima's mortal happiness fiercely so at least one Atreides twin keeps a warm human hearth.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Warmth floods Chani's dark gaze as she smiles her rare, fierce desert smile, blessing your silent pact to shoulder the lonely hide so Ghanima may bear living children.",
                        "next": "b3_a10_e24",
                    },
                    {
                        "text": "Chani warns softly that Ghanima carries the exact same pre-born fire in her blood and will resent any brother who treats her like porcelain while claiming all glory and ruin.",
                        "next": "b3_a10_e17",
                    },
                    {
                        "text": "Speaking your twin's name aloud recalls the cruel arithmetic ahead: even Ghanima's peace requires marrying Prince Farad'n, binding Chani's daughter to the house that murdered Paul's grandfather.",
                        "next": "b3_a10_e23",
                    },
                ],
            },
            {
                "text": "Ask Chani to teach you how to carry mortal tenderness inside stone discipline so three thousand years never turn you hollow.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "She sings three low lines of an old Sietch Tabr lullaby inside your skull, planting an uncorrupted ember of human memory deep below where sandtrout chemistry can ever reach.",
                        "next": "b3_a10_e17",
                    },
                    {
                        "text": "Harum steps quietly beside her, cautioning in dry pharaonic tones that clinging to mortal nostalgia across millennia will ache worse than a thousand Gom Jabbars when every loved one turns to dust.",
                        "next": "b3_a10_e23",
                    },
                    {
                        "text": "Waking with dry salt crusting your lashes, you understand why a god who refuses to forget humanity becomes far more dangerous—and far lonelier—than an unfeeling tyrant.",
                        "next": "b3_a10_e24",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Invite Chani's fiercely loyal desert spirit to sit as permanent conscience beside Harum's throne inside your inner treaty.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Ancient Egyptian statecraft balances against Fremen devotion as Chani takes the second chair beside Harum, ensuring your coming rule remembers the fragile breath of real people beneath grand design.",
                        "next": "b3_a10_e23",
                    },
                    {
                        "text": "Giving your mother a permanent seat wakes a storm of aching maternal grief across your nerves, momentarily threatening to flood Harum's crisp boundaries before you steady your breath.",
                        "next": "b3_a10_e17",
                    },
                    {
                        "text": "Across the quiet alcove, Jessica's watching eyes catch the sudden softening in your face and misread it as childish fatigue—never guessing which dead voice just armed your soul.",
                        "next": "b3_a10_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e16",
        "title": "Blades in the Dust-Devil",
        "prose": (
            "Stinging alkali grit whips across a flat salt-pan beyond Sietch Tabr's western rock-lip as Duncan Idaho draws two blunted training crysknives and drops into classic Ginaz low guard. "
            "\"Alia's priests send clumsy knives, and the Baron's whispers want you drunk on brute power,\" Duncan shouts over the whining wind, circling fast. "
            "\"Show me your new sandtrout hide still answers conscious Weirding restraint instead of turning you into a rabid beast before you reach Arrakeen.\""
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Match Duncan blade-for-blade at purely human speed first, proving your conscious discipline commands the hide beneath.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Milky blades click in rhythmic desert sparks as you parry Duncan's fiercest Ginaz combinations without leaning on superhuman force, restoring fierce, grinning trust to the swordmaster's gaze.",
                        "next": "b3_a10_e24",
                    },
                    {
                        "text": "Voluntarily throttling your reflexes lets Duncan's sweeping boot hook your ankle into biting salt-crust, reminding you grimly that real assassins never reward polite self-handicapping.",
                        "next": "b3_a10_e17",
                    },
                    {
                        "text": "Deep behind your ribs, the Baron's locked phantom chuckles at your chivalric duel—sneering that only sentimental Atreides nobles play by swordmaster rules when an empire burns.",
                        "next": "b3_a10_e18",
                    },
                ],
            },
            {
                "text": "Let the sandtrout carapace absorb Duncan's blunted edge flat against your forearm so he feels firsthand what awaits Alia's killers.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The crysknife glances off your shimmering forearm with a dry ceramic whine, leaving not even a pale scratch while Duncan staggers back staring at his vibrating hilt in stark disbelief.",
                        "next": "b3_a10_e17",
                    },
                    {
                        "text": "Duncan snarls in angry refusal and shifts immediately to targeting your unprotected eyes and throat, snapping that invulnerable armor only breeds lazy fighters who forget how to dodge.",
                        "next": "b3_a10_e18",
                    },
                    {
                        "text": "Watching Duncan's face harden at your impervious hide, you realize the loyal ghola is already asking himself how a mortal man could ever stop an Atreides god who cannot bleed.",
                        "next": "b3_a10_e24",
                    },
                ],
            },
            {
                "text": "Read the dust-devil's swirl through Mentat geometry and force Duncan's back into blinding windblown salt before disarming him.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Turning terrain and desert grit into silent allies lets you tap Duncan's sword-wrist clean while he blinks alkali dust away, winning his dry praise for tactical cunning over spectacle.",
                        "next": "b3_a10_e18",
                    },
                    {
                        "text": "A sudden cross-gust shifts the dust-devil straight back across your own eyes, allowing Duncan to close in blind swordmaster memory and lay his practice blade flat against your ribs.",
                        "next": "b3_a10_e24",
                    },
                    {
                        "text": "Brushing white crust from his jacket afterward, Duncan admits quietly that if you outthink him as easily as you outrun him, Alia's crude Temple intrigues have already lost the war.",
                        "next": "b3_a10_e17",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Flow into zero-telegraph prana-bindu symmetry, disarming both of Duncan's blades inside one hurricane heartbeat without bruising skin.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Both practice knives spin out of Duncan's numb palms and stand trembling upright in the alkali pan before the wind carries his shout away—perfect lethality governed by absolute mercy.",
                        "next": "b3_a10_e24",
                    },
                    {
                        "text": "Your blinding pivot tears Duncan's leather cuff and jars his wrist hard enough to bruise, proving how thin the hair's breadth has grown between your restraint and bone-breaking ruin.",
                        "next": "b3_a10_e18",
                    },
                    {
                        "text": "Retrieving his knives from the white crust, Duncan looks north toward Arrakeen and whispers that if you can dismantle a Ginaz master in one blink, Jessica must leave planet immediately.",
                        "next": "b3_a10_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e17",
        "title": "The Broken Chord of St. Alia",
        "prose": (
            "\"When two voices share one throat, listen for the breathless pause between them—there lies the captive soul.\" "
            "—from The Pre-Born's Manual of Harq al-Ada. "
            "Tall beeswax tapers smoke along Alia's candle-choked audience nave as the Regent steps down from the gilded dais without guards, her green robes whispering over dark stone. "
            "Abruptly her jaw sets with grotesque masculine arrogance, and a jagged double-pitched Voice command leaps from her lips—Alia's Bene Gesserit mastery welded to Baron Harkonnen's raw malice—aimed straight at breaking your will."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Meet her double-pitched onslaught with a calm, resonant tone addressed solely to Alia, refusing to acknowledge the Baron's intrusion.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your steady resonance wedges straight between the two clashing wills inside her chest; Alia staggers back gasping her own true name while you slip out toward the open desert dunes.",
                        "next": "b3_a05_e01",
                    },
                    {
                        "text": "The Baron surges furiously back over her vocal cords, shrieking for scarlet Temple guards as flame-smoke swirls across the nave and the rising Arrakeen mob roars outside the bronze doors.",
                        "next": "b3_a09_e01",
                    },
                    {
                        "text": "Through the cracked pitch of her fury, you catch Alia letting slip her secret warrant to seize Jessica—sending you racing word to Duncan before Salusa's trap snaps shut.",
                        "next": "b3_a06_e01",
                    },
                ],
            },
            {
                "text": "Name Baron Vladimir Harkonnen aloud inside the empty nave so Alia hears her true parasite exposed in ringing bronze echoes.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The forbidden name strikes Alia like cold water on glowing bronze; she claps trembling fingers to her mouth while rebel whispers outside the Great Square gather unstoppable momentum.",
                        "next": "b3_a09_e01",
                    },
                    {
                        "text": "Far from breaking, the Baron laughs openly through Alia's stretched lips, bragging that Jessica's flight toward Salusa Secundus will only leave Arrakeen ripe for Corrino blood and fire.",
                        "next": "b3_a06_e01",
                    },
                    {
                        "text": "Watching the Baron grin out of your aunt's eyes severs your last lingering illusion—only shattering Alia's water-monopoly in the deep erg will starve this gilded horror of power.",
                        "next": "b3_a05_e01",
                    },
                ],
            },
            {
                "text": "Deflect the command with silent Weirding poise and study which nerve triggers the Baron uses to steal her breath.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You catalog every micro-spasm along Alia's collarbone before bowing crisply out of reach, carrying clinical proof to Jessica and Duncan that Alia can no longer hold the Regency safely.",
                        "next": "b3_a06_e01",
                    },
                    {
                        "text": "Silent detachment enrages the unstable Regent; she hurls a heavy brass taper-stand across your path, forcing you to vault over smoking wax and vanish toward the desert water-canals.",
                        "next": "b3_a05_e01",
                    },
                    {
                        "text": "Beneath her snarling face, one desperate tear rolls cleanly down Alia's left cheek—proof she still begs silently for someone strong enough to end the monster wearing her crown.",
                        "next": "b3_a09_e01",
                    },
                ],
            },
            {
                "text": "[VOICE] Strike the exact harmonic seam between Regent and Baron, splitting their vocal lock and driving the parasite back into silence.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A single surgical octave tears the Baron's cadence cleanly from Alia's larynx; she sinks sobbing to the flagstones in brief, agonizing sanity while your path opens straight toward the deep erg.",
                        "next": "b3_a05_e01",
                    },
                    {
                        "text": "Even driven back down her throat, the Baron triggers Alia's panic-bell with a spasming hand, flooding the courtyard with fanatic priests as Duncan speeds Jessica toward Salusan exile.",
                        "next": "b3_a06_e01",
                    },
                    {
                        "text": "In that fleeting second of recovered selfhood, Alia whispers one terrible plea—begging you to face the blind Preacher in the Great Square before her own priests spill Atreides blood.",
                        "next": "b3_a09_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e18",
        "title": "Farad'n's Cipher of the Silent Scribe",
        "prose": (
            "Inside Lady Jessica's shuttered study, a cracked wax cylinder smuggled out of Salusa Secundus spins softly beneath a needle lens, projecting Prince Farad'n's crisp handwriting across dark plaster. "
            "Between formal House Corrino grievances, Farad'n embeds a hidden Bene Gesserit dialectic challenge—testing whether Arrakeen's young Atreides heirs are religious tyrants or minds worthy of a constitutional peace. "
            "Jessica watches your face with cool Sisterhood precision while Duncan Idaho awaits your Mentat verdict beside the bolted window."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Encode a calm Mentat counter-argument inviting Jessica's direct tutelage on Salusa to forge Farad'n into a counterweight against Wensicia.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Jessica's mouth curves into an austere smile as Duncan checks his hidden thopter clearance—your strategic green light seals the quiet mission that will remake Farad'n into Harq al-Ada.",
                        "next": "b3_a06_e02",
                    },
                    {
                        "text": "Duncan bristles at placing Jessica inside Wensicia's fortress, arguing fiercely that Arrakeen's boiling streets need a Reverend Mother's authority before the Great Square erupts into open civil war.",
                        "next": "b3_a09_e02",
                    },
                    {
                        "text": "Looking at the projected ink, you notice Jessica had already packed her travel pouch before entering this room—confirming your grandmother intended Salusa Secundus long before consulting you.",
                        "next": "b3_a05_e02",
                    },
                ],
            },
            {
                "text": "Reject Corrino constitutional games and insist Arrakis's true verdict belongs to the deep erg rather than court ciphers.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your stark desert certainty halts Jessica's diplomacy mid-thought; leaving the paper treaties behind, you turn your gaze toward the qanats and the blind prophet walking the dunes.",
                        "next": "b3_a05_e02",
                    },
                    {
                        "text": "Jessica warns sharply that desert pride without Landsraad statecraft breeds endless Jihad, urging you not to scorn a Corrino prince willing to learn Bene Gesserit restraint.",
                        "next": "b3_a06_e02",
                    },
                    {
                        "text": "Duncan lowers the shutter slat and notes dryly that while scholars trade ciphers, rebel Naibs are already sharpening crysknives beneath the Great Square's pilgrimage arches.",
                        "next": "b3_a09_e02",
                    },
                ],
            },
            {
                "text": "Answer Farad'n's hidden dialectic with an unsparing warning about Arrakeen's coming upheaval so he brings compact instead of legion.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your blunt warning strips away every Corrino illusion of easy conquest, setting Farad'n on the sober trajectory that will bring him to Arrakeen bearing constitutional parchment rather than Sardaukar spears.",
                        "next": "b3_a09_e02",
                    },
                    {
                        "text": "Jessica objects that revealing Arrakeen's fractures to an untrusted Corrino court risks inviting Wensicia's opportunists straight through the Shield Wall while Alia's Regency reels.",
                        "next": "b3_a05_e02",
                    },
                    {
                        "text": "Sealing your reply in black wax, Duncan smiles crookedly—recognizing that you just began training Farad'n across parsecs even before Jessica sets foot upon Salusa Secundus.",
                        "next": "b3_a06_e02",
                    },
                ],
            },
            {
                "text": "[MENTAT] Decode the triple-layered Salusan cipher to prove Farad'n already suspects Wensicia's tiger plot and seeks honorable exit.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Every misplaced comma resolves into an unmistakable confession: Farad'n despises his mother's treachery and is begging quietly for Jessica's prana-bindu instruction to remake House Corrino from within.",
                        "next": "b3_a06_e02",
                    },
                    {
                        "text": "Your instant decryption chills Jessica, who realizes her grandson already reads hidden minds faster than a seasoned Truthsayer—leaving her more determined than ever to build a Salusan check.",
                        "next": "b3_a09_e02",
                    },
                    {
                        "text": "With Farad'n's puzzle cleanly solved on the table, your own path snaps sharply clear: let Jessica refine the Corrino prince while you vanish into the deep erg to face Paul's ghost.",
                        "next": "b3_a05_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e19",
        "title": "Outrunning the Sand-Storm's Edge",
        "prose": (
            "A sixty-knot crimson dust-front roars down from the northern sink, turning the midday sky into hammered copper above open rolling dunes. "
            "Clad head to ankle in the pearlescent living sandtrout sheath, you launch from a wind-carved crest faster than an armored groundcar, each stride exploding brittle sandstone into golden spray. "
            "Far behind through the stinging haze, Naib Stilgar and Duncan Idaho track your inhuman plume through binoculars, realizing no ordinary Fremen sandrider could ever match this desert phantom."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Lean straight into the screaming dust-wall, letting the living hide seal eyes and nostrils while racing the storm toward the qanats.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Translucent membranes draw seamlessly across your corneas as sand-blast rebounds harmlessly off your ribs, carrying you straight across forty kilometers of storm toward Alia's doomed catchment canals.",
                        "next": "b3_a05_e03",
                    },
                    {
                        "text": "Static lightning discharges off the towering dust-wall and jolts the sandtrout carapace hard, tumbling you down a slip-face toward Arrakeen's outskirts where restless pilgrims huddle behind stone walls.",
                        "next": "b3_a09_e03",
                    },
                    {
                        "text": "Watching your silhouette vanish intact into lethal Coriolis grit, Duncan lowers his binoculars and mutters to Stilgar that Jessica needs immediate passage to Salusa before the boy becomes a hurricane.",
                        "next": "b3_a06_e03",
                    },
                ],
            },
            {
                "text": "Throttle down into a rhythmic, drum-sand-evading Fremen stride so passing sandworms recognize you as desert kin rather than prey.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Beneath the dunes a colossal grandfather maker glides past without breaching, greeting your sandtrout scent like dry kin as you veer back toward rebel sietches gathering outside Arrakeen.",
                        "next": "b3_a09_e03",
                    },
                    {
                        "text": "Curbing the carapace's explosive momentum makes every tendon ache with restrained pressure, reminding you how impatient the metamorphosis has grown to finish remaking your bones.",
                        "next": "b3_a05_e03",
                    },
                    {
                        "text": "Stilgar reads your respectful Fremen cadence through the drifting dust and breathes out in deep gratitude, never guessing how soon you must break even his cherished desert certainties.",
                        "next": "b3_a06_e03",
                    },
                ],
            },
            {
                "text": "Swerve back up the ridge beside Duncan's sheltered outcrop to prove you can halt inhuman momentum on a single chosen heartbeat.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You stop dead an arm's length from Duncan without kicking a single pebble across his boots, proving to both loyal warriors that human judgment still governs the terrifying speed.",
                        "next": "b3_a06_e03",
                    },
                    {
                        "text": "Stopping abruptly inside a rising sixty-knot gale whips blinding silt into Stilgar's mask, forcing you to guide both breathless men down to shelter before continuing into the erg.",
                        "next": "b3_a05_e03",
                    },
                    {
                        "text": "Touching your hot, glassy forearm as you steady him, Stilgar pulls back with silent superstition—realizing the child he taught to walk without rhythm has already outgrown every human measure.",
                        "next": "b3_a09_e03",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Ride the storm's updraft in thirty-meter bounding arcs, turning wind-shear and living hide into one unstoppable desert gale.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Gravity surrenders to pure kinetic symphony as you clear entire red dune-troughs in single bounds, arriving miles ahead of the storm front right where Alia's outer water-pumps hum.",
                        "next": "b3_a05_e03",
                    },
                    {
                        "text": "Crossing the storm crest exposes your unmistakable glowing trail to an orbiting Spacing Guild scout, alerting both Arrakeen's Temple spies and Salusa's watchers that a desert demon walks.",
                        "next": "b3_a06_e03",
                    },
                    {
                        "text": "Pilgrims sheltering beneath the Shield Wall glimpse a boy-sized shadow vaulting the storm's black lip and begin whispering along the roads that Muad'Dib's son has returned as living sand.",
                        "next": "b3_a09_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e20",
        "title": "The Trial of the Poisoned Goblet",
        "prose": (
            "Cool limestone walls enclose a quiet refectory beneath Alia's Keep where a trembling Temple deacon bows low, presenting a silver beaker of spiced ceremonial water on a hammered tray. "
            "Your sharpened sense of smell instantly separates cinnamon, sweet date syrup, and a razor-thin trace of delayed Chaumas derivative—calibrated not for swift death, but to trigger adrenal panic and hurl an untrained pre-born straight into ancestral Abomination. "
            "From the shadowed archway, Alia watches expectantly while Lady Jessica's distant lessons flash clear."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Drink the goblet smoothly and transmute the Chaumas molecule-by-molecule inside your bloodstream while holding Alia's stunned gaze.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.13,
                "reactions": [
                    {
                        "text": "Cold metabolic precision neutralizes every bitter chain before it touches your brain; you set the empty silver cup down cleanly and leave Alia staring in trembling dread as you stride toward the desert.",
                        "next": "b3_a05_e04",
                    },
                    {
                        "text": "Transmuting the complex toxin takes three grueling breaths during which sweat beads across your brow, emboldening Alia's fanatic guards to seal the upper corridors as unrest spreads into the Square.",
                        "next": "b3_a09_e04",
                    },
                    {
                        "text": "As you neutralize the poison, you identify the exact Wallach IX chemical signature inside the blend—confirming Alia stole old Sisterhood vials before Jessica escaped toward Salusa Secundus.",
                        "next": "b3_a06_e04",
                    },
                ],
            },
            {
                "text": "Tilt the silver cup gently onto the flagstones and ask the terrified deacon who altered the Regency's ceremonial water.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.13,
                "reactions": [
                    {
                        "text": "Spilling sacred water before Fremen retainers breaks every desert taboo in horrifying public scandal; the deacon collapses weeping Javid's name while outrage ripples straight down to Arrakeen's plaza.",
                        "next": "b3_a09_e04",
                    },
                    {
                        "text": "Alia sweeps out of the archway feigning righteous horror at your water-waste, using the staged outrage to scatter Jessica's remaining allies across the spaceport.",
                        "next": "b3_a06_e04",
                    },
                    {
                        "text": "Watching the dark spiced liquid hiss faintly against dry limestone dust, you realize the Temple has grown too rotten for diplomacy—only desert thunder will cleanse Arrakeen now.",
                        "next": "b3_a05_e04",
                    },
                ],
            },
            {
                "text": "Hand the beaker politely back to Alia's own outstretched fingers, challenging her in silent Kanly courtesy to share the first sip.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.13,
                "reactions": [
                    {
                        "text": "Alia freezes with silver trembling against her palms, knowing her fractured inner defenses cannot safely risk a nerve-destabilizing poison; her quiet retreat hands Jessica vital hours to reach Salusa.",
                        "next": "b3_a06_e04",
                    },
                    {
                        "text": "The Baron forces Alia's chin up into a reckless sneer and drinks deeply anyway, his dark laugh ringing through the refectory as you slip silently out toward the erg before her guards rally.",
                        "next": "b3_a05_e04",
                    },
                    {
                        "text": "Witnessing Alia's momentary terror at her own goblet strips away the deacon's blind faith on the spot, sending another quiet informant running toward the rebel Naibs ringing the Temple.",
                        "next": "b3_a09_e04",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Drain the poisoned beaker in one breath, convert the toxin into clean spice-energy, and exhale its harmless scent across Alia.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.13,
                "reactions": [
                    {
                        "text": "Reverend Mother chemistry fuses effortlessly with sandtrout metabolism: sweet cinnamon mist curls from your lips while Alia recoils against stone, broken by the certainty that her traps cannot touch you.",
                        "next": "b3_a05_e04",
                    },
                    {
                        "text": "The sudden rush of converted biochemical fire sends your pulse hammering like war-drums, driving the stunned deacon screaming down the stairwell straight into the boiling crowds of the Great Square.",
                        "next": "b3_a09_e04",
                    },
                    {
                        "text": "In the hush afterward, you understand the final lesson Jessica never dared teach aloud: once a mind conquers both death-poison and ancestral madness, ordinary human politics becomes brittle glass.",
                        "next": "b3_a06_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e21",
        "title": "The Treaty Signed in Ancient Blood",
        "prose": (
            "\"Every empire dies when its ruler mistakes the roaring chorus of ghosts for the quiet necessity of the living.\" "
            "—from Commentaries of Princess Irulan. "
            "At the nadir of your deepest waking stillness, the interior parliament stands fully assembled beneath obsidian stars. "
            "Harum lifts the crooked sceptre of ancient Egypt to seal your final sovereignty while Baron Vladimir Harkonnen rattles his chains along the outer vault, sneering one last question through the dark: what makes your cold Golden Path any nobler than his own hunger for dominion?"
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Answer the Baron cleanly that he enslaved men for appetite, whereas you accept eternal exile so humanity may one day break every leash.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.13,
                "reactions": [
                    {
                        "text": "The Baron falls abruptly speechless before Harum's closing doors, unable to comprehend a tyrant who deliberately engineers his own overthrow—freeing your mind completely for the desert reckoning ahead.",
                        "next": "b3_a05_e05",
                    },
                    {
                        "text": "He spits one parting sneer through the shrinking crack, predicting that millions crushed beneath your three-thousand-year peace will never bother thanking you for your noble philosophy.",
                        "next": "b3_a09_e05",
                    },
                    {
                        "text": "Closing the vault leaves an unexpected empathy for Alia lingering in your chest—she fell to the Baron's hunger, yet even your chosen discipline requires training successors like Farad'n to restrain absolute power.",
                        "next": "b3_a06_e05",
                    },
                ],
            },
            {
                "text": "Refuse to debate a parasite and command Harum to bind every predatory ancestor beneath iron silence while waking fully to the world.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.13,
                "reactions": [
                    {
                        "text": "Harum's bronze seal drops with the finality of a tomb slab; quiet sovereignty settles across your mind as distant drums echo from rebel sietches encircling Arrakeen's Great Square.",
                        "next": "b3_a09_e05",
                    },
                    {
                        "text": "Silencing the Baron without answering his challenge leaves a faint nagging echo in your bones—forcing you to test whether Jessica's constitutional design on Salusa can soften pure absolutism.",
                        "next": "b3_a06_e05",
                    },
                    {
                        "text": "Emerging from stillness with unbroken clarity, you feel the desert calling past all courtly murmurs toward the lone blind prophet waiting beyond Alia's crumbling irrigation lines.",
                        "next": "b3_a05_e05",
                    },
                ],
            },
            {
                "text": "Acknowledge the Baron's dark kinship honestly inside your bloodline so blind pride never lets you repeat Alia's fatal self-deception.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.13,
                "reactions": [
                    {
                        "text": "Stripped of secrecy, Harkonnen venom loses its mythic terror; Harum nods in grim approval as your clear-eyed humility prepares the constitutional compact Jessica will forge with Farad'n.",
                        "next": "b3_a06_e05",
                    },
                    {
                        "text": "Admitting shared blood sparks a brief ugly exultation inside the Baron's cage, reminding you how relentlessly every Atreides must guard against cruelty disguised as necessity.",
                        "next": "b3_a05_e05",
                    },
                    {
                        "text": "Bearing both Atreides honor and Harkonnen ruthlessness openly inside one steady gaze equips you to confront Alia in the Great Square without hypocrisy or naive mercy.",
                        "next": "b3_a09_e05",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Invoke the unified voice of Harum, Chani, and Paul's desert ancestors to lock the inner treaty for three thousand years.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.13,
                "reactions": [
                    {
                        "text": "Ten thousand centuries bow into seamless harmonic architecture around your singular core; Abomination becomes forever impossible as you stride out toward the deep erg to claim the Golden Path.",
                        "next": "b3_a05_e05",
                    },
                    {
                        "text": "The breathtaking weight of total ancestral consensus leaves ordinary nine-year-old emotions feeling pale and distant, sharpening your urgent resolve to settle Arrakeen's Temple crisis before nightfall.",
                        "next": "b3_a09_e05",
                    },
                    {
                        "text": "Even with the inner treaty complete, Harum whispers one sobering counsel: a god-emperor still requires mortal chroniclers like Harq al-Ada to remember what humanity sounded like before the Worm.",
                        "next": "b3_a06_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e22",
        "title": "Three Futures of the Greening Planet",
        "prose": (
            "Rain-heavy cloudbanks bruise the horizon above the Shield Wall as cool damp air drifts across your face, carrying the impossible scent of wet earth over Arrakis. "
            "Standing alone on a wind-swept bastion where Lady Jessica and Naib Stilgar once watched sandstorms roll unimpeded, you slip into deep spice-trance without drum or drug. "
            "Before your inner eye, Arrakis fractures into three vivid destinies: total green extinction of the worms, chaotic Fremen revolt, or the long, iron stewardship of the Golden Path."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Commit your inner compass to reversing the greening blight, accepting the hatred of every lush farmer to keep Shai-Hulud alive.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.13,
                "reactions": [
                    {
                        "text": "Distant thunder cracks across the clouds as your choice locks into granite clarity; only by smashing the wet qanats and confronting the blind Preacher can the desert endure.",
                        "next": "b3_a05_e06",
                    },
                    {
                        "text": "In the vision's margin, Stilgar weeps silently over green palm fronds turning brittle beneath scorching sand, reminding you that saving the species demands breaking loyal hearts.",
                        "next": "b3_a09_e06",
                    },
                    {
                        "text": "Watching the green frontier recede inside prescience shows you one vital lifeline: Farad'n and Jessica's Corrino compact must stabilize the Landsraad while Arrakis turns dry again.",
                        "next": "b3_a06_e06",
                    },
                ],
            },
            {
                "text": "Follow the fragile political thread where Jessica's diplomacy and Farad'n's reform temper imperial chaos without total ecological ruin.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.13,
                "reactions": [
                    {
                        "text": "The constitutional path glows with humane restraint, spotlighting Jessica's training halls on Salusa Secundus where a new Corrino scholar learns to balance Fremen fury with law.",
                        "next": "b3_a06_e06",
                    },
                    {
                        "text": "Five centuries down that gentle branch, your prescient gaze hits a silent black void—humanity stagnates comfortably beneath predictable spice quotas until an unseen predator sweeps the stars bare.",
                        "next": "b3_a05_e06",
                    },
                    {
                        "text": "Opening your eyes beneath the gathering clouds, you hear distant horns along Arrakeen's wall proving that no delicate treaty survives unless Alia's Temple madness is ended first.",
                        "next": "b3_a09_e06",
                    },
                ],
            },
            {
                "text": "Trace the roaring urban storm inside Arrakeen where pilgrims and rebel sietches prepare to tear down Alia's bronze doors.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.13,
                "reactions": [
                    {
                        "text": "Every faction in the Great Square crystallizes like chess pieces under lightning: Stilgar's rebel knives, Alia's desperate guards, and the blind Preacher's voice shattering false worship.",
                        "next": "b3_a09_e06",
                    },
                    {
                        "text": "Staring straight into the boiling street riot reveals how easily righteous rebellion curdles into another bloody Jihad unless a disciplined mind steps between the blades.",
                        "next": "b3_a05_e06",
                    },
                    {
                        "text": "Among the shouting faces in your vision, Jessica stands notably absent—confirming that her decisive contribution belongs far away on Salusa Secundus shaping the dynasty's next bloodline.",
                        "next": "b3_a06_e06",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Hold all three diverging millennia simultaneously until the narrow needle-eye of Secher Nbiw illuminates between ruin and stasis.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.13,
                "reactions": [
                    {
                        "text": "Three thousand five hundred years flash past like blown gold leaf—desert preserved, tyranny endured, Scattering unleashed—guiding your feet cleanly off the Shield Wall straight into the deep erg.",
                        "next": "b3_a05_e06",
                    },
                    {
                        "text": "Sustaining three entire planetary futures at once burns dry silver static behind your eyelids, leaving you swaying against rain-slick rock while Arrakeen's distant alarm sirens wail.",
                        "next": "b3_a09_e06",
                    },
                    {
                        "text": "Even inside that dazzling panorama, one quiet corner refuses to yield to pure force: the slow human patience Jessica instills in Prince Farad'n proves indispensable to keeping history honest.",
                        "next": "b3_a06_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e23",
        "title": "Shattering the Qanat Gate by Hand",
        "prose": (
            "Before a reinforced plasteel water-lock feeding Alia's showpiece citrus orchards outside Arrakeen, wet mist clings to olive leaves while four scarlet-cloaked Temple guards raise humming maula pistols in bewildered alarm. "
            "Your bare hands—sheathed invisibly in dense, shimmering sandtrout hide—rest lightly against inch-thick alloy bolts holding back thousands of liters of stolen desert moisture. "
            "Behind the trembling guards, Duncan Idaho watches from an archway shadow, witnessing the exact instant quiet training crosses into open defiance of the Regency."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Shear the plasteel sluice-bolts apart bare-handed so Alia's orchards drain into dry sand while the guards flee in awe.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Alloy groans and snaps like dry twigs beneath your nine-year-old palms; foaming water collapses into hungry desert fissures as the terrified guards drop their weapons and bolt toward the city.",
                        "next": "b3_a05_e07",
                    },
                    {
                        "text": "A panicked guard fires wild maula darts that bounce harmlessly off your shimmering forearms, drawing a roaring crowd from the market district straight toward the Temple plaza.",
                        "next": "b3_a09_e07",
                    },
                    {
                        "text": "Watching steel twist like wax beneath your small fingers, Duncan melts back into the archway shadow, finally certain that Jessica must be carried to Salusa before Arrakeen shatters.",
                        "next": "b3_a06_e07",
                    },
                ],
            },
            {
                "text": "Command the four guards in crisp imperial Voice to lower their pistols and open the diversion valves themselves.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Shame and Bene Gesserit cadence turn Alia's soldiers into obedient desert stewards; they crank the wheels wide open while murmurs of a living Atreides miracle sweep toward the Great Square.",
                        "next": "b3_a09_e07",
                    },
                    {
                        "text": "The scarlet sergeant resists your compulsion long enough to smash the alarm glass, forcing you to disarm him smoothly and slip away toward the dry canyon roads.",
                        "next": "b3_a05_e07",
                    },
                    {
                        "text": "Seeing Temple guards surrender without a drop of spilled blood restores a fierce spark of hope to Duncan's eyes as he speeds his covert message toward Salusa's couriers.",
                        "next": "b3_a06_e07",
                    },
                ],
            },
            {
                "text": "Disarm the guards with blinding Weirding speed and spare the lock until rebel Naibs can claim the water lawfully.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Four pistols clatter neatly onto dry stones inside two heartbeats without bruising a wrist; Duncan steps forward to secure the channel while dispatching word to Salusa Secundus.",
                        "next": "b3_a06_e07",
                    },
                    {
                        "text": "Sparing the orchard lock leaves the sandtrout membrane itching with fierce ecological fury across your ribs, reminding you that half-measures cannot halt Arrakis's creeping green death.",
                        "next": "b3_a05_e07",
                    },
                    {
                        "text": "News of a nine-year-old boy peacefully stripping four elite Qizarate guards of their weapons spreads through Arrakeen's wine-shops like brushfire, swelling the throng marching on Alia's steps.",
                        "next": "b3_a09_e07",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Punch clean through the armored sluice-gate and vanish across the cracked canal wall before the first drop hits dust.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Plasteel splits with the crack of thunder as you vault fifteen meters over the collapsing parapet into open golden dunes, launching the legend of the Demon of the Dunes straight into the erg.",
                        "next": "b3_a05_e07",
                    },
                    {
                        "text": "Your shattering departure sends shockwaves roaring back through Arrakeen's irrigation conduits, turning the stunned guards into trembling preachers who announce Alia's downfall across the Great Square.",
                        "next": "b3_a09_e07",
                    },
                    {
                        "text": "Inspecting the hand-shaped crater punched straight through solid alloy, Duncan touches the jagged metal in grim wonder and accelerates his desperate abduction plan to save Lady Jessica.",
                        "next": "b3_a06_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a10_e24",
        "title": "The Threshold of Secher Nbiw",
        "prose": (
            "Pale desert dawn gilds the salt-rim where the true deep erg still holds out against Arrakeen's spreading green orchards. "
            "Every trial of the crucible now rests quiet and razor-sharp inside your breath: Harum's sealed parliament silencing Baron Harkonnen, Bene Gesserit Voice tempered against Alia's priests, Mentat counter-trees mapping Farad'n's court, and the living sandtrout hide humming across your ribs. "
            "Below the ridge, Jessica's quiet watch, Duncan's distant thopter smoke, and the Great Temple's gilded towers await your irreversible step into myth."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Turn your face solely toward the endless red dunes to shatter Alia's water-traps and confront your blind father in the erg.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Warm cinnamon air greets your first effortless ten-meter stride into the open bled; leaving boyhood behind forever, you race toward the broken qanats and the Preacher's burning truth.",
                        "next": "b3_a05_e08",
                    },
                    {
                        "text": "Even as you plunge into the solitude of the erg, a fierce gale carries the distant clamor of Arrakeen's Great Square across your shoulders—proof the city's crisis cannot wait long.",
                        "next": "b3_a09_e08",
                    },
                    {
                        "text": "Glancing once at the fading silver dot of Duncan's outbound thopter, you silently bless Jessica's voyage to Salusa Secundus, knowing her quiet classroom balances your desert storm.",
                        "next": "b3_a06_e08",
                    },
                ],
            },
            {
                "text": "Pivot back toward Arrakeen's rising spires so Alia's Baron-ridden Regency falls before the Great Square drowns in pilgrim blood.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "With Harum's calm discipline ringing behind every syllable, you descend toward the roaring plaza where Stilgar's rebels and the blind Preacher wait to expose Abomination before the world.",
                        "next": "b3_a09_e08",
                    },
                    {
                        "text": "The Baron's faint imprisoned memory jeers from the far floor of your mind, betting that mercy for Arrakeen's crowds will still force you into brutal confrontation out in the dunes.",
                        "next": "b3_a05_e08",
                    },
                    {
                        "text": "Reaching the city's rim, you spy a coded Bene Gesserit pennant fluttering over the spaceport—signaling that Jessica and Duncan have already opened the Salusan flank with Farad'n.",
                        "next": "b3_a06_e08",
                    },
                ],
            },
            {
                "text": "Send Jessica one final calm Mentat signal entrusting Prince Farad'n's awakening to her hands before stepping off the known map.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Your mirrored sunlight flash reaches Jessica's keen eyes atop the high landing field; she inclines her head once in austere truce before departing to forge Harq al-Ada on Salusa.",
                        "next": "b3_a06_e08",
                    },
                    {
                        "text": "Even Jessica's fierce Sisterhood poise falters for half a heartbeat when she sees the pearlescent sheen along your jaw, knowing no Bene Gesserit breeding plan can leash your coming desert run.",
                        "next": "b3_a05_e08",
                    },
                    {
                        "text": "Below the salt-rim, temple bells begin tolling wildly across Arrakeen as Alia senses Jessica's escape and locks the bronze gates against the swelling fury of the Great Square.",
                        "next": "b3_a09_e08",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Align all six mastered disciplines along Secher Nbiw's razor edge and leap cleanly into the three-thousand-year crucible.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Voice, Weirding, Mentat rigor, Other Memory, Sandrider hide, and clear spice-sight lock into flawless resonance; one effortless bound carries you straight into the erg toward Paul's blind reckoning.",
                        "next": "b3_a05_e08",
                    },
                    {
                        "text": "As your silhouette blurs into golden dawn mist, both Alia's trembling priesthood and Stilgar's rebel banners feel history tilt beneath their boots across Arrakeen's waiting Great Square.",
                        "next": "b3_a09_e08",
                    },
                    {
                        "text": "Far above the atmosphere, Jessica feels an icy premonition cross her neck aboard Duncan's climbing courier—knowing the boy she tested has already stepped past mortal history into legend.",
                        "next": "b3_a06_e08",
                    },
                ],
            },
        ],
    },
]
