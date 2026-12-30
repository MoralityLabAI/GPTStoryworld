"""Book III (Children of Dune) · Arc 07: Javid's Bedchamber Corruption, Naib Purges & Stilgar's Hidden Caves.

24 bespoke SweepWeave 0.1.9 encounters (b3_a07_e01 .. b3_a07_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b3_a07_e01",
        "title": "Incense in the Regent's Bedchamber",
        "prose": (
            "\"Corruption rarely enters a throne room with drawn steel; it arrives bearing scented oils, sympathetic ears, and an excuse to relax old vows.\" "
            "—from Princess Irulan's Private Notes on the Regency. "
            "Heavy rose-attar smothers the dry mineral breath of Arrakeen inside Alia's vaulted bedchamber. "
            "Javid pours spiced Caladanian wine into a chased silver goblet, his dark priest's eyes glinting with soft mockery as his fingers linger against her wrist. "
            "Deep behind Alia's temples, Baron Vladimir Harkonnen chuckles with wet satisfaction, urging her to drink until the dead fall silent."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Strike the goblet from Javid's tray and order the scented braziers extinguished before desert witnesses.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silver clangs across the basalt flagstones and bitter smoke yields to dry desert wind, startling Alia back into a brief, fierce flicker of Atreides water-discipline.",
                        "next": "b3_a07_e09",
                    },
                    {
                        "text": "Javid merely bows with oiled humility while wine pools dark as blood between the tiles, quietly noting which servants hurried too eagerly to snuff his censers.",
                        "next": "b3_a07_e10",
                    },
                    {
                        "text": "Even as Alia applauds the sudden austerity, an amused fat baritone rolls beneath her sternum, pleased that her rage still obeys the Baron's oldest theatrical rhythms.",
                        "next": "b3_a07_e11",
                    },
                ],
            },
            {
                "text": "Indulge Javid's honeyed service so the smiling priest drops his guard and reveals his true masters.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Flattered by indulgent silence, Javid leans closer beside the silk bolster and lets slip the names of two Qizarate treasurers skimming water-tariffs from southern sietches.",
                        "next": "b3_a07_e10",
                    },
                    {
                        "text": "Warm spiced wine lowers Alia's inner guard faster than caution can brace it, inviting a tide of sensual Harkonnen appetites that leaves her trembling by dusk.",
                        "next": "b3_a07_e11",
                    },
                    {
                        "text": "Between whispered endearments, Javid's thumb measures the pulse beneath Alia's jaw like a butcher sizing livestock, confirming his devotion serves neither Saint nor Atreides blood.",
                        "next": "b3_a07_e09",
                    },
                ],
            },
            {
                "text": "Question Javid sharply about his lineage and the strange desert idioms buried inside his temple prayers.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your abrupt probe freezes Javid's oiled smile for half a heartbeat, exposing an antique Jacurutu inflection before he retreats behind smooth Qizarate liturgy and rehearsed awe.",
                        "next": "b3_a07_e11",
                    },
                    {
                        "text": "Alia snaps defensively on her favorite priest's behalf, resenting any challenge to the one companion who never stares at her eyes looking for signs of madness.",
                        "next": "b3_a07_e09",
                    },
                    {
                        "text": "Javid answers every genealogical query with spotless parchment dates, yet his gaze flicks toward the Baron's old ruby ring on Alia's finger with unmistakable conspiratorial hunger.",
                        "next": "b3_a07_e10",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Anchor Alia's ancestral council around Chani's dry desert pragmatism to choke the Baron's whisper.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's stern sietch cadence rises cleanly across the inner storm, thrusting Vladimir Harkonnen back behind iron shutters while Alia stares at Javid with sudden lucid loathing.",
                        "next": "b3_a07_e09",
                    },
                    {
                        "text": "The Baron snarls through a dozen howling ancestral voices at once, turning the brief interior truce into a blinding migraine that sends Alia clutching her canopy.",
                        "next": "b3_a07_e10",
                    },
                    {
                        "text": "Even through the cleared haze of Other Memory, a chilling realization settles: Alia only survived the swarm this long because she secretly welcomed the Baron's cruel shield.",
                        "next": "b3_a07_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e02",
        "title": "The Mirror That Smiles Back",
        "prose": (
            "Twin glowglobes frame an arched Ixian mirror bolted beside Alia's dressing couch, where Javid fastens a heavy Harkonnen-cut bloodstone necklace around her pale throat. "
            "Alia leans forward until her breath mists the silvered glass, searching her nineteen-year-old face for any hairline trace of aging that might signal failing spice-control. "
            "Behind her blue-within-blue irises, the reflection tilts its chin with Baron Vladimir Harkonnen's gross theatrical smirk, savoring the terror flickering in his granddaughter's pulse."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Shatter the silvered Ixian mirror and forbid Javid from adorning the Regent in off-world jewels.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jagged shards rain across the woven carpet while Alia exhales through clenched teeth, momentarily stripping the Baron of the vanity stage he uses to seduce her.",
                        "next": "b3_a07_e10",
                    },
                    {
                        "text": "A stray splinter scores Alia's knuckles, and the Baron's booming laughter floods her throat at the sight of red droplets beading over pale Atreides skin.",
                        "next": "b3_a07_e11",
                    },
                    {
                        "text": "Kneeling meekly to gather broken glass, Javid pockets a thumb-sized mirror shard without looking up, murmuring that a thousand temple mirrors still obey the Regent's gaze.",
                        "next": "b3_a07_e12",
                    },
                ],
            },
            {
                "text": "Let the Baron's brazen poise govern the room so courtiers mistake possession for terrifying imperial Majesty.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Borrowing her grandfather's theatrical menace, Alia turns with predatory calm that drives chattering attendants backward in awed silence, mistaking inner rot for divine ruthlessness.",
                        "next": "b3_a07_e11",
                    },
                    {
                        "text": "The borrowed swagger curdles swiftly into coarse mockery, shocking two senior Fedaykin guards who exchange horrified glances as they recognize an unmistakable Giedi Prime sneer.",
                        "next": "b3_a07_e12",
                    },
                    {
                        "text": "In the quiet after the servants flee, the Baron collects his unspoken toll: another chamber of Alia's childhood memory sinks smoothly beneath his gloating weight.",
                        "next": "b3_a07_e10",
                    },
                ],
            },
            {
                "text": "Demand that Javid account for the crimson stone's provenance before it touches Atreides flesh again.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pressed for records, Javid admits the bloodstone came from auctioned Harkonnen vault spoils, giving you a concrete paper trail linking his priesthood to black-market smugglers.",
                        "next": "b3_a07_e12",
                    },
                    {
                        "text": "Javid wraps the stone's pedigree in pious doubletalk about conquered trophies of the Jihad, turning Alia's irritation directly against your suspicion instead of his deceit.",
                        "next": "b3_a07_e10",
                    },
                    {
                        "text": "Beneath the jeweler's filigree you spot a microscopic Tleilaxu hall-mark, hinting that Javid's luxuries are financed by far darker merchants than mere temple tithe-collectors.",
                        "next": "b3_a07_e11",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Isolate the Baron's voice inside a Bene Gesserit mnemonic cage and audit his exact leverage.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Drawing cold Reverend Mother geometry around the roaring ego, you map how the Baron feeds specifically on Alia's terror of Duncan's estrangement and Paul's vanished sight.",
                        "next": "b3_a07_e10",
                    },
                    {
                        "text": "The Baron slams against the mental bars with obscene recollections of Giedi Prime torture pits, cracking the cage until bile rises sharp in Alia's mouth.",
                        "next": "b3_a07_e11",
                    },
                    {
                        "text": "Locked face to face in the interior dark, Vladimir whispers a hideous half-truth: without his cold cunning, Alia would already have drowned beneath ten million gentler ghosts.",
                        "next": "b3_a07_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e03",
        "title": "The Whispering Scribe of the Qizarate",
        "prose": (
            "Below the gilded dome of Alia's Temple, candle tallow drips across a black basalt scriptorium table strewn with water-tax ledgers and intercepted desert runner tallies. "
            "Javid glides beside the Regent's high-backed chair, unrolling a narrow strip of ridulian crystal engraved with twenty-seven Fremen Naib names. "
            "His silk voice twists Duncan Idaho's flight with Lady Jessica into proof of a coordinated desert uprising, pressing the wet sealing-wax stylus gently between Alia's cold fingers."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Cross-examine each Naib's record aloud and strike every name lacking corroborated desert testimony.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Line by line, Javid's fabricated treason charges unravel beneath cold water-ledger arithmetic, forcing him to withdraw nineteen veteran Naib seals before the temple clerks.",
                        "next": "b3_a07_e11",
                    },
                    {
                        "text": "Irritated by procedural restraint, Alia snatches back the ridulian strip and signs six warrants unread, snapping that mercy already cost her mother and husband alike.",
                        "next": "b3_a07_e12",
                    },
                    {
                        "text": "Reviewing the remaining eight unstricken names, you notice every single man once served under Stilgar at Sietch Tabr, revealing Javid's purge targets one specific sietch.",
                        "next": "b3_a07_e13",
                    },
                ],
            },
            {
                "text": "Endorse swift exemplary arrests across the peripheral sietches to terrify conspirators before rebellion spreads.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Temple runners sprint into the blue twilight bearing Alia's red wax, snapping wavering water-barons to heel within hours while Javid bows with rapturous gratitude.",
                        "next": "b3_a07_e12",
                    },
                    {
                        "text": "Word of midnight raids spreads across the deep erg faster than thopters can fly, driving once-loyal Fedaykin veterans straight toward silent caves beyond Temple reach.",
                        "next": "b3_a07_e13",
                    },
                    {
                        "text": "Watching the seals cool, the Baron purrs inside Alia's blood that terrified subjects are half-won already, oblivious that Javid quietly slipped three rivals onto the roster.",
                        "next": "b3_a07_e11",
                    },
                ],
            },
            {
                "text": "Delay the warrants by demanding a public Council of Naibs where elders must judge their own.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invoking ancient sietch law forces Javid to shelve his midnight arrest squads, buying precious days for messengers to warn Tabr and the southern erg.",
                        "next": "b3_a07_e13",
                    },
                    {
                        "text": "Alia's eyes narrow as she remembers how Paul once silenced that very Council, sneering that desert elders now hoard canal-shares instead of crysknife honor.",
                        "next": "b3_a07_e11",
                    },
                    {
                        "text": "Javid agrees with suspicious warmth, already calculating how a staged public trial in Arrakeen will trap every skeptical Naib inside one guarded marble hall.",
                        "next": "b3_a07_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Trace the ink syntax and spice-freight discrepancies across Javid's list to expose his secret faction.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cross-indexing twenty-seven condemned sietches against smuggler transit routes proves Javid is systematically liquidating every elder guarding the western erg approaches to legendary Jacurutu.",
                        "next": "b3_a07_e11",
                    },
                    {
                        "text": "Your relentless questions catch Javid's sharp eye; before dawn, the incriminating customs tallies vanish from the scriptorium vault in a convenient oil-lamp fire.",
                        "next": "b3_a07_e12",
                    },
                    {
                        "text": "Worst of all, the Mentat projection confirms Alia herself signed the original fuel requisitions for Javid's secret flights, sleepwalking through commands drafted by the Baron.",
                        "next": "b3_a07_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e04",
        "title": "The Sealed Cisterns of Sietch Tabr",
        "prose": (
            "Three hundred meters beneath Sietch Tabr's ventilated living-halls, the rock grows cold and smells of ancient limestone, dry salt, and forgotten water-discipline. "
            "Stilgar leans his shoulder against a rusted plasteel moisture-seal whose wheel has not turned since the war against the Harkonnens. "
            "Behind him, Princess Irulan stands wrapped in a drab grey robe beside a veiled palanquin, guarding the sleeping stillness of nine-year-old Ghanima while distant temple horns echo down the vents."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Crack the ancient moisture-seal and relocate Ghanima and Irulan beneath Tabr's deepest unmapped reservoirs.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The wheel gives with a dry metallic shriek, admitting clean cavern air untouched by Arrakeen's rain while Stilgar's old guardsmen form a silent living screen.",
                        "next": "b3_a07_e12",
                    },
                    {
                        "text": "Rusted hinges shriek louder than planned along the stone shaft, forcing Stilgar to station two knife-men at the upper baffle lest Qizarate listeners trace the echo.",
                        "next": "b3_a07_e13",
                    },
                    {
                        "text": "Stepping over the threshold, Irulan watches Stilgar's jaw lock in quiet agony; hiding the twins from Alia means admitting his sacred Regent can no longer be trusted.",
                        "next": "b3_a07_e14",
                    },
                ],
            },
            {
                "text": "Keep Ghanima visible in the upper guest quarters so Alia's informants report complete compliance.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Displaying Ghanima calmly at the communal meal quiets nervous sietch whispers and persuades two hovering temple spies that Tabr harbors neither conspiracy nor flight.",
                        "next": "b3_a07_e13",
                    },
                    {
                        "text": "Irulan protests in furious low tones that visibility invites an assassin's dart, reminding Stilgar how swiftly Laza tigers struck the twins on open sand.",
                        "next": "b3_a07_e14",
                    },
                    {
                        "text": "Ghanima herself approves the bold visibility with a chillingly adult half-smile, knowing a child hidden in shame looks far guiltier than an orphan mourning openly.",
                        "next": "b3_a07_e12",
                    },
                ],
            },
            {
                "text": "Split the trail by sending a decoy caravan into the erg while sealing the true refuge below.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pack-thopters depart westward under false dust-cloaks, drawing Alia's aerial patrols across fifty kilometers of dune while Irulan secures Tabr's lower stone lock untouched.",
                        "next": "b3_a07_e14",
                    },
                    {
                        "text": "Stilgar balks at risking young Fremen riders as bait for temple hunters, consenting only after Irulan pledges her own imperial signet to draw the chase.",
                        "next": "b3_a07_e12",
                    },
                    {
                        "text": "Watching the decoy wing rise into red haze, Stilgar realizes with grim amusement that he is finally fighting Muad'Dib's sister using Muad'Dib's old guerrilla tricks.",
                        "next": "b3_a07_e13",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read Tabr's subterranean barometric drafts to mask every breath-vapor trace from Qizarate sensors.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Venting the hidden chamber into the cold condenser siphon strips every trace of warmth and moisture from the vents, rendering the refuge invisible to temple scanners.",
                        "next": "b3_a07_e12",
                    },
                    {
                        "text": "Reversing the deep airflow draws parching alkali dust through the sleeping alcove, testing Irulan's off-world lungs while Stilgar adjusts the stillsuit catchpockets by touch.",
                        "next": "b3_a07_e13",
                    },
                    {
                        "text": "Stilgar touches the dry stone draft with misty eyes, recalling that Liet-Kynes himself designed these forgotten shafts to shelter Fremen if an Emperor ever turned tyrant.",
                        "next": "b3_a07_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e05",
        "title": "Ghanima's Locked Grief",
        "prose": (
            "\"To survive an enemy who reads your blood as clearly as ink, a twin must bury half her own soul beneath an oath even she cannot unlock alone.\" "
            "—from the Oral History of Sietch Tabr. "
            "Inside a dim sandstone recess lit by a single green glowglobe, nine-year-old Ghanima rocks slowly with her knees drawn tight beneath her desert aba. "
            "Her dry voice repeats without tears that Laza tigers tore Leto apart in the erg. "
            "Princess Irulan sits beside her on the woven rug, trembling at the terrifying Bene Gesserit precision of the child's self-hypnotic seal."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_irulan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Respect Ghanima's hypnotic fortress and shield her from any probing question about Leto's fate.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan lowers her voice to a gentle lullaby and bars every curious elder from the alcove, leaving Ghanima's protective grief unbroken against Alia's distant Truthsayer arts.",
                        "next": "b3_a07_e13",
                    },
                    {
                        "text": "Stilgar chafes outside the hanging rug, swearing bitterly that grief without tears is unnatural even for Muad'Dib's daughter and smells dangerously of witch-craft.",
                        "next": "b3_a07_e14",
                    },
                    {
                        "text": "As Ghanima drifts toward restless sleep, her lips shape a desert word—Secher Nbiw—so softly that Irulan realizes the lock holds a key meant only for Leto.",
                        "next": "b3_a07_e15",
                    },
                ],
            },
            {
                "text": "Gently probe the cracks in Ghanima's memory using Bene Gesserit cadence to learn if Leto lives.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Soft harmonic questioning nudges Ghanima's breathing for one startling second, letting Irulan glimpse calm certainty beneath the surface grief before the mental shutters snap tight.",
                        "next": "b3_a07_e14",
                    },
                    {
                        "text": "Ghanima recoils with a feral hiss that sounds startlingly like Chani's anger, warning Irulan that pulling one brick from her wall invites Abomination inside.",
                        "next": "b3_a07_e15",
                    },
                    {
                        "text": "Even the brief probe chills Irulan to her marrow: the child's hypnotic defense mirrors ancient Sisterhood conditioning far older than anything taught on Wallach IX.",
                        "next": "b3_a07_e13",
                    },
                ],
            },
            {
                "text": "Bring Stilgar inside the cave so the old Naib witnesses Ghanima's fragile vulnerability with his own eyes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Seeing Paul's daughter small and shivering beneath a coarse blanket melts Stilgar's rigid hesitation, binding the old warrior's protective instinct tighter than any imperial decree.",
                        "next": "b3_a07_e15",
                    },
                    {
                        "text": "Ghanima stiffens instantly at Stilgar's heavy footsteps along the cavern floor, treating his clumsy desert sympathy as yet another temple interrogation she must outlast behind stone-faced grief.",
                        "next": "b3_a07_e13",
                    },
                    {
                        "text": "Watching Stilgar brush grit from the child's sleeve, Irulan understands with sudden clarity why Alia fears the Naib more than any Sardaukar legion.",
                        "next": "b3_a07_e14",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Walk the quiet corridor beside Ghanima's trance without breaching her seal to calm the ancestral clamor.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Standing sentinel outside her closed psychic door, you quiet the restless murmur of dead Atreides voices until Ghanima's pulse slows into deep, restorative desert sleep.",
                        "next": "b3_a07_e13",
                    },
                    {
                        "text": "Echoes of the Baron's distant malice bleed across the bloodline bond anyway, forcing you to burn bitter mental focus keeping Alia's rot from brushing the child.",
                        "next": "b3_a07_e14",
                    },
                    {
                        "text": "Across that silent blood-link you taste a faint ozone tang from the deep erg, confirming Leto breathes—and is already becoming something no longer merely human.",
                        "next": "b3_a07_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e06",
        "title": "The Baron's Appetite at Midnight",
        "prose": (
            "Midnight bells toll softly across the green canals of Arrakeen while Javid draws heavy velvet hangings across Alia's high balcony doors. "
            "On a low mother-of-pearl table sit platters of honeyed figs, chilled off-world meats, and foaming jars of raw melange beer—excesses that would have earned death in any old desert sietch. "
            "Alia laughs too loudly as Javid feeds her spiced fruit by hand, while Vladimir Harkonnen's monstrous hunger coils behind her tongue, demanding sharper thrills before dawn."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Overturn the banquet table and summon the ascetic Fedaykin watch to witness the priest's decadence.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Splintering pearl and spilled spice-beer shock the outer guard into stunned wakefulness, forcing Javid to retreat with crimson wine dripping from his gold-trimmed hem.",
                        "next": "b3_a07_e14",
                    },
                    {
                        "text": "Alia lashes out with furious prana-bindu speed, slamming the doors shut herself and shouting that desert ascetics stole her youth and deserve nothing from her table.",
                        "next": "b3_a07_e15",
                    },
                    {
                        "text": "Outside in the dim corridor, two young Fremen guards quietly pocket spilled figs rather than recoil, showing how deeply Arrakeen's luxury has already hollowed the watch.",
                        "next": "b3_a07_e16",
                    },
                ],
            },
            {
                "text": "Feed the Baron's craving for political gossip instead of flesh so his vanity reveals Alia's blind spots.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tempted by grander cruelty than mere sweets, the Baron brags through Alia's smirk about buying CHOAM spice-quotas and tightening a financial noose around stubborn Naibs.",
                        "next": "b3_a07_e15",
                    },
                    {
                        "text": "Javid catches the tactical shift immediately and drowns the conversation in heavy flattery, steering Alia back toward drunken lethargy before dangerous secrets can spill further.",
                        "next": "b3_a07_e16",
                    },
                    {
                        "text": "Listening to the Baron's cadences roll off Alia's lips, you notice Javid never once flinches at the crude masculine syntax—he has known the parasite for months.",
                        "next": "b3_a07_e14",
                    },
                ],
            },
            {
                "text": "Leave Alia and Javid to their midnight gluttony while slipping word of her decay to Duncan's network.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A coded courier slips past the drowsy temple watch before first light, carrying irrefutable descriptions of Javid's bedchamber rule straight toward loyalists waiting beyond the shield wall.",
                        "next": "b3_a07_e16",
                    },
                    {
                        "text": "Leaving the Baron unchecked until sunrise costs another high price: Alia awakens hungover and paranoid, signing fresh exile orders against three temple stewards who saw her stumble.",
                        "next": "b3_a07_e14",
                    },
                    {
                        "text": "In the quiet stairwell, an aged housekeeper whispers that Alia wept for Duncan twice during the night even while Javid's arms remained wrapped around her shoulders.",
                        "next": "b3_a07_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e07",
        "title": "Stilgar's Ledger of Water-Debts",
        "prose": (
            "A single tallow flame trembles across Stilgar's narrow map-table inside Sietch Tabr, illuminating thirty copper water-rings stacked beside a stiff parchment bearing Alia's bronze Regent seal. "
            "The decree commands Stilgar to surrender Ghanima and Princess Irulan to Temple escorts at dawn for their own protection. "
            "Stilgar's calloused thumb rubs the milky tooth-hilt of his crysknife until his knuckle bleeds, trapped between twenty years of water-bound oath and the creeping rot in Arrakeen."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Urge Stilgar to place blood-loyalty to Muad'Dib's children above every paper seal issued by the Regency.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's shoulders straighten as old Fedaykin iron returns to his gaze; he presses the bronze decree face-down into the sand-tray and orders the inner doors barred.",
                        "next": "b3_a07_e15",
                    },
                    {
                        "text": "He slams his palm onto the copper water-rings, roaring that breaking his sworn word to the Regent turns a Naib into an oath-breaker worse than any off-worlder.",
                        "next": "b3_a07_e16",
                    },
                    {
                        "text": "Quietly, Stilgar turns one ring belonging to dead Jamis over in his palm, muttering that Paul himself once warned him how easily faithful servants become blind instruments.",
                        "next": "b3_a07_e09",
                    },
                ],
            },
            {
                "text": "Counsel formal legal delay by answering Alia's courier with ancient sietch water-right petitions.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Citing three archaic chapters of Fremen hospitality law buys Tabr seven lawful days of sanctuary without forcing Stilgar to draw steel against Muad'Dib's sister.",
                        "next": "b3_a07_e16",
                    },
                    {
                        "text": "Alia's courier smirks at the parchment scrolls, reminding Stilgar aloud that Qizarate decrees now supersede tribal custom wherever rain falls upon the canals.",
                        "next": "b3_a07_e09",
                    },
                    {
                        "text": "As the messenger departs, Stilgar admits in a dry whisper that he drafted the delay less to fool Alia than to postpone the hour he must choose.",
                        "next": "b3_a07_e15",
                    },
                ],
            },
            {
                "text": "Challenge Stilgar to remember how Alia's eyes looked the last time she spoke of the desert.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A shadow crosses Stilgar's scarred face as he recalls Alia's mocking laughter at the drying dunes; he quietly removes his ceremonial Regent sash from his belt.",
                        "next": "b3_a07_e09",
                    },
                    {
                        "text": "Stilgar bristles against the implication of Abomination, snapping that a grief-maddened young woman surrounded by flatterers still deserves a warrior's protection rather than whispered treason.",
                        "next": "b3_a07_e15",
                    },
                    {
                        "text": "Yet long after the argument stops, Stilgar leaves his crysknife uncleaned upon the parchment warrant, staring at the bronze wax as though watching a scorpion.",
                        "next": "b3_a07_e16",
                    },
                ],
            },
            {
                "text": "[MENTAT] Map the troop movements behind Alia's summons to prove the escort carries silent assassination orders.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Comparing escort supply weights, poison-sniffer absences, and Javid's hand-picked temple captains strips every illusion away; Stilgar reads the cold calculus and seals Tabr's cisterns immediately.",
                        "next": "b3_a07_e15",
                    },
                    {
                        "text": "Stilgar hates the clinical Mentat arithmetic even while unable to refute a single number, accusing you of thinking like the cold off-worlders who ruined Arrakis.",
                        "next": "b3_a07_e16",
                    },
                    {
                        "text": "Hidden in the courier's fuel log lies an even darker datum: the escort carries a second sealed casket sized for Stilgar himself should he object.",
                        "next": "b3_a07_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e08",
        "title": "Irulan's Night-Watch at the Airlock",
        "prose": (
            "Near the upper moisture-baffle of Sietch Tabr, damp breeze hums softly through baffled rock louvers while the sietch sleeps. "
            "Princess Irulan steps from a dark shadow alcove to intercept a smooth-cheeked Qizarate acolyte crouching beside the lower stairwell, his fingers dusting luminous spice-chalk along the stone lip to track descending feet. "
            "Gone is the cold Corrino spy of Paul's early reign; standing between this temple hound and Ghanima's hiding place, Irulan wears imperial poise like a drawn blade."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Confront the acolyte with imperial majesty and expel him from Tabr under threat of Stilgar's wrath.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's chill royal stare strips the boy's priestly arrogance to bare panic, sending him stumbling upward through the baffle while she wipes every grain of chalk clean.",
                        "next": "b3_a07_e16",
                    },
                    {
                        "text": "Cornered, the acolyte sneers loudly about a barren Corrino consort hiding secrets in the dark, waking two nearby watchmen who stare suspiciously at Irulan's veiled sleeve.",
                        "next": "b3_a07_e09",
                    },
                    {
                        "text": "As the youth flees up the stone ramp, Irulan recognizes the embroidered scorpion knot inside his sleeve—Javid's personal household now runs informants inside Stilgar's own home.",
                        "next": "b3_a07_e10",
                    },
                ],
            },
            {
                "text": "Feed the young spy false trails leading toward the eastern qanats to misdirect Javid's searchers.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pretending anxious haste, Irulan murmurs a planted departure hour within his earshot, steering Javid's midnight patrol three ridges east while the deep cave remains untouched.",
                        "next": "b3_a07_e09",
                    },
                    {
                        "text": "The sharp-eyed acolyte notices Irulan's dustless slippers and doubts her staged errand, lingering at the sietch threshold long enough to count Stilgar's guard rotations.",
                        "next": "b3_a07_e10",
                    },
                    {
                        "text": "Back below the baffle, Irulan feels a grim flicker of Lady Jessica's old lessons—saving Chani's children now demands every deceit the Sisterhood ever polished.",
                        "next": "b3_a07_e16",
                    },
                ],
            },
            {
                "text": "Detain the intruder silently in the rock lock and interrogate him before he can report back.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A swift nerve-pinch drops the spy without a sound, yielding a coded temple wax-tablet listing every Tabr water-guard Javid already bribed with off-world spice stipends.",
                        "next": "b3_a07_e10",
                    },
                    {
                        "text": "A missing Qizarate acolyte triggers loud inquiries from Arrakeen by mid-morning, tightening Temple scrutiny over Tabr's outer cliff far sooner than Stilgar can prepare.",
                        "next": "b3_a07_e16",
                    },
                    {
                        "text": "When the bound boy wakes whimpering, Irulan realizes with sickened pity that he is barely fifteen—another desert child hollowed out by Javid's gilded temple.",
                        "next": "b3_a07_e09",
                    },
                ],
            },
            {
                "text": "[VOICE] Tune Irulan's command to the boy's guilty pitch so he forgets the stairs and names his handler.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Harmonic Bene Gesserit resonance collapses the youth's resistance cleanly; he murmurs Javid's dead-drop cipher in Arrakeen before wandering back upstairs convinced the passage stood empty.",
                        "next": "b3_a07_e16",
                    },
                    {
                        "text": "A sharp twitch of temple counter-conditioning snaps the boy's teeth shut halfway through his confession, leaving him nose-bleeding and terrified of witch-craft in Tabr.",
                        "next": "b3_a07_e09",
                    },
                    {
                        "text": "Hearing the exact sub-vocal cadence of his conditioning, Irulan goes cold: someone inside Alia's bedchamber has been teaching crude Bene Gesserit defenses to Qizarate spies.",
                        "next": "b3_a07_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e09",
        "title": "Blood on the Naibs' Council Bench",
        "prose": (
            "\"When the throne begins executing the gray-beards who carried its banner across dry sand, every surviving knife remembers the taste of old freedom.\" "
            "—from the Lament of the Old Fedaykin. "
            "Morning sunlight slashes through the high slit windows of Arrakeen's Council Hall onto carved spice-wood benches stained dark with spilled tea. "
            "Two crimson-cloaked Temple Amazons haul grizzled Naib Rajifiri upright by his scarred elbows while Javid recites forged water-theft charges. "
            "High upon the basalt dais, Alia leans forward with black-dilated pupils, smiling as the Baron's malice curls across her mouth."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Rise from the council bench and demand Rajifiri's ancient right to trial by single crysknife combat.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A low roar rolls across thirty veteran Naibs banging knuckles on spice-wood, forcing Alia to pause the execution lest the entire hall draw desert steel together.",
                        "next": "b3_a07_e17",
                    },
                    {
                        "text": "Alia mocks the ancient custom in a shrill, unsteady voice, ordering the guards to drag Rajifiri toward the cellar anyway while younger canal-born Naibs avert their eyes.",
                        "next": "b3_a07_e18",
                    },
                    {
                        "text": "Across the stone floor, Stilgar's knuckles whiten on his thigh; he stays seated under his oath, yet the look he turns on Alia is already a funeral.",
                        "next": "b3_a07_e19",
                    },
                ],
            },
            {
                "text": "Keep silence on the bench and memorize which intimidated Naibs still flinch when Javid smirks.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "While Rajifiri goes silently to the temple cells, you tally eleven outraged desert chieftains whose clenched jaws mark the exact spine of a future rebellion.",
                        "next": "b3_a07_e18",
                    },
                    {
                        "text": "Your calculated silence emboldens Javid to read two additional arrest names before noon, turning passive observation into a bitter price paid in old Fedaykin blood.",
                        "next": "b3_a07_e19",
                    },
                    {
                        "text": "Leaving the hall, Rajifiri spits dry dust at Javid's gilt sandals and locks eyes with you for one scorching instant, asking silently how long Atreides heirs will watch.",
                        "next": "b3_a07_e17",
                    },
                ],
            },
            {
                "text": "Offer a face-saving exile to the southern erg so Alia preserves majesty without spilling Fedaykin blood.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Appealing to Alia's pride as Paul's merciful sister wins Rajifiri banishment beyond the Shield Wall, sparing his life while quietly swelling the desert exiles outside Arrakeen.",
                        "next": "b3_a07_e19",
                    },
                    {
                        "text": "Javid murmurs silkily beside the throne that exiled elders become magnets for heretic preachers, swaying Alia's mood back toward a quiet strangling before dusk.",
                        "next": "b3_a07_e17",
                    },
                    {
                        "text": "Even while signing the exile writ, Alia's hand jerks sideways in brief interior struggle, revealing how fiercely some trapped remnant of her true self still craves clemency.",
                        "next": "b3_a07_e18",
                    },
                ],
            },
            {
                "text": "[VOICE] Cut across Javid's accusation with Paul's remembered battle-register to break the hall's terrified stupor.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The unmistakable desert timber vibrates through basalt pillars and ribs alike; Temple Amazons freeze mid-stride while Alia gasps aloud, shrinking back against her throne in trembling shock.",
                        "next": "b3_a07_e17",
                    },
                    {
                        "text": "The Baron surges furiously inside Alia's larynx to answer with his own warped Voice, turning the Council chamber into an eerie duel of competing resonant commands.",
                        "next": "b3_a07_e18",
                    },
                    {
                        "text": "Shaken white beneath his bronze paint, Javid drops the accusation scroll—proof to every staring elder that the smooth priest possesses none of the sacred gift he claims.",
                        "next": "b3_a07_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e10",
        "title": "The Scent of Jacurutu in the Sanctuary",
        "prose": (
            "Behind a carved lattice of fragrant spice-fiber separating Alia's bath-court from the temple archive, low voices murmur over trickling fountain water. "
            "Javid leans against a porphyry pillar beside a hooded desert courier whose stillsuit bears no recognized sietch weave—only the faint alkaline crust of the forbidden Cast-Out water-stealers. "
            "Between sips of warm spice-coffee, Javid trades Arrakeen patrol schedules for sealed vials of heavy melange essence while Alia sleeps off her midday trance upstairs."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Follow the hooded courier out into Arrakeen's spice-markets to trace his smuggler rendezvous back to Jacurutu.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shadowing the silent rider through narrow mud-brick alleys leads straight to a Guild-chartered cistern barge hauling unlicensed water and melange toward the deep western erg.",
                        "next": "b3_a07_e18",
                    },
                    {
                        "text": "The courier spots your tail near the camel-pens and vanishes through a bolthole beneath the canal grates, leaving only an old Jacurutu water-mark scratched in wet plaster.",
                        "next": "b3_a07_e19",
                    },
                    {
                        "text": "Watching the barge cast off, you realize with chilled astonishment that Javid is feeding both Alia's addiction and the very water-thieves who hold Leto's desert trail.",
                        "next": "b3_a07_e20",
                    },
                ],
            },
            {
                "text": "Burst through the carved lattice and denounce Javid's Jacurutu dealings before the waking Regent.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Lattice wood splinters inward as the courier bolts through the fountain arcade, leaving Javid scrambling to explain why raw unrefined desert essence stains his priestly cuffs.",
                        "next": "b3_a07_e19",
                    },
                    {
                        "text": "Roused by shouting, Alia defends Javid blindly and dismisses the fleeing figure as a temple alchemist, her Baron-tinted pride refusing to admit any man plays her.",
                        "next": "b3_a07_e20",
                    },
                    {
                        "text": "Yet as Alia turns back upstairs, her eyes narrow on the spilled glass vial; deep beneath the Baron's arrogance, a sliver of Atreides suspicion finally catches fire.",
                        "next": "b3_a07_e18",
                    },
                ],
            },
            {
                "text": "Swap one of Javid's concentrated spice vials for inert cinnamon oil while he walks the courier out.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Reducing Alia's next evening dosage dulls the trance fog without raising alarm, buying her tortured mind one rare morning of crisp lucidity before the Baron recovers.",
                        "next": "b3_a07_e20",
                    },
                    {
                        "text": "Alia's spice-starved nerves flare into violent withdrawal by midnight, driving her into a shrieking tantrum that leaves two hapless chambermaids bruised against the marble.",
                        "next": "b3_a07_e18",
                    },
                    {
                        "text": "Inspecting the stolen genuine vial later, you find trace Tleilaxu soporific mixed into the melange—Javid has been deliberately softening Alia's ego walls for the Baron.",
                        "next": "b3_a07_e19",
                    },
                ],
            },
            {
                "text": "[MENTAT] Decode the courier's trade tallies and Guild shipping weights from their whispered cadence behind the screen.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Fitting three whispered tonnage figures against shrinking spice-harvest yields proves Javid's Jacurutu kin are hoarding private melange stockpiles for the coming ecological collapse of the worms.",
                        "next": "b3_a07_e18",
                    },
                    {
                        "text": "Your faint shift of breath behind the cedar screen alerts Javid's animal caution; he cuts the bargaining short and switches abruptly into banal temple liturgies.",
                        "next": "b3_a07_e19",
                    },
                    {
                        "text": "The Mentat projection reveals a bitter irony: the Baron inside Alia imagines he commands Javid, yet the smiling Jacurutu priest is milking the Baron's greed to ruin House Atreides.",
                        "next": "b3_a07_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e11",
        "title": "The Unsealing of the Bone-Vaults",
        "prose": (
            "Stilgar leads Princess Irulan and veiled Ghanima down three hundred damp basalt steps cut when Arrakis knew neither rain nor Atreides banners. "
            "In Tabr's pre-Jihad burial shafts, dried wind-chimes of desert glass hang mute above bone-niches whose water was reclaimed generations ago. "
            "No Qizarate surveyor has ever inked these blind fissures onto a Temple map, yet the stale cold presses against Stilgar's chest like the breath of disapproving ancestors."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Dedicate the bone-vaults under ancient Fremen sanctuary law so even Stilgar's guards treat them as sacred.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Speaking the old water-rites over the threshold transforms shameful hiding into solemn desert duty, stiffening the spines of the six gray-beards sworn to hold the stairs.",
                        "next": "b3_a07_e19",
                    },
                    {
                        "text": "Two younger guards whisper nervously beneath the bone-niches that invoking ancient spirits while defying Saint Alia risks bringing a double curse down upon Tabr.",
                        "next": "b3_a07_e20",
                    },
                    {
                        "text": "Touching a cold stone plaque bearing Liet-Kynes's forgotten seal, Ghanima murmurs softly that the bones down here understand the desert better than anyone walking in sunlight.",
                        "next": "b3_a07_e21",
                    },
                ],
            },
            {
                "text": "Stock the deep caves with dry rations, spare stillsuits, and hidden escape ropes leading to the southern erg.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Methodical logistics turn a desperate hiding hole into a sustainable desert fortress, complete with concealed chimney vents opening onto wind-scoured rock beyond Temple observation.",
                        "next": "b3_a07_e20",
                    },
                    {
                        "text": "Hauling heavy stillsuit packs down narrow shafts scrapes dust onto the lower flagstones, forcing Irulan to spend an hour brushing out every stray bootprint by lantern.",
                        "next": "b3_a07_e21",
                    },
                    {
                        "text": "Inspecting the coiled desert ropes, Stilgar realizes with grim finality that he is no longer waiting out a storm—he is preparing his people for civil war.",
                        "next": "b3_a07_e19",
                    },
                ],
            },
            {
                "text": "Leave Irulan in charge of the lower sanctuary while Stilgar returns upstairs to face Temple scrutiny alone.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan accepts the brass key without flinching, freeing Stilgar to sit visibly upon Tabr's council rug where his calm silence keeps panicking elders from betraying the caves.",
                        "next": "b3_a07_e21",
                    },
                    {
                        "text": "Several old Fedaykin mutter bitterly against trusting a Corrino princess with Muad'Dib's surviving daughter, testing Stilgar's bruised authority before he even reaches the main hall.",
                        "next": "b3_a07_e19",
                    },
                    {
                        "text": "As Stilgar climbs back toward the light, Irulan rests one hand on Ghanima's shoulder, silently thanking Chani's ghost for a redemption she never dared ask of Paul.",
                        "next": "b3_a07_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e12",
        "title": "Voices in the Catchbasin Dark",
        "prose": (
            "Black underground water laps once against stone steps deep inside Tabr's cistern-vault, reflecting the pale jade glowglobe like a lidless eye. "
            "Sitting beside the basin, nine-year-old Ghanima shivers violently as Chani's fierce, loving voice presses hard against the inner seams of her hypnotic lock. "
            "Across the dim cavern, Princess Irulan freezes with a cup of spice-tea halfway to her lips, hearing the child murmur warnings in her dead mother's unmistakable Fremen cadence."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Speak gently to Chani's surfacing memory through Ghanima, begging her guidance to keep the child whole.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's protective tenderness steadies the trembling child without seizing her ego, whispering clearly that Alia's sanctuary now houses a Harkonnen predator hungry for Atreides blood.",
                        "next": "b3_a07_e20",
                    },
                    {
                        "text": "Inviting even a beloved mother to speak through pre-born lips stirs darker ancestral echoes behind her, forcing Ghanima to bite her own tongue until iron taste restores silence.",
                        "next": "b3_a07_e21",
                    },
                    {
                        "text": "Listening to Chani's voice address her without ancient hatred, Irulan blinks back sudden salt tears—the bitter rivalry of Paul's bedchamber has finally ended in a dark cave.",
                        "next": "b3_a07_e22",
                    },
                ],
            },
            {
                "text": "Snap Ghanima sharply back to the cold cavern stone using crisp Bene Gesserit grounding drills.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Counting breath, cold water-vapor, and stone grain under Irulan's disciplined rhythm anchors Ghanima back inside her own nine-year-old body before the ancestral swarm can rush through.",
                        "next": "b3_a07_e21",
                    },
                    {
                        "text": "Ghanima glares up with eyes far too ancient for her small face, snapping that Sisterhood parlor drills could never save Alia and cannot substitute for desert blood.",
                        "next": "b3_a07_e22",
                    },
                    {
                        "text": "Even while resenting the interruption, Ghanima clutches Irulan's wrist with childlike gratitude, silently acknowledging how thin the glass wall stands between selfhood and Abomination.",
                        "next": "b3_a07_e20",
                    },
                ],
            },
            {
                "text": "Record every fragment Ghanima whispers into Irulan's secret cipher notebook before the trance recedes.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's rapid shorthand captures exact warnings about Alia's Corrino marriage snare and Javid's Jacurutu gold, turning haunted whispers into actionable intelligence for Stilgar.",
                        "next": "b3_a07_e22",
                    },
                    {
                        "text": "Noticing the scratching stylus, Ghanima clamps her jaw shut in wounded suspicion, fearing her guardian still writes Imperial histories out of her pain.",
                        "next": "b3_a07_e20",
                    },
                    {
                        "text": "Re-reading the hurried script by glowglobe light, Irulan shudders at one repeated line: a blind Preacher walks back toward Arrakeen carrying a verdict older than the Empire.",
                        "next": "b3_a07_e21",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Weave Chani's fierce vigilance into an exterior ward without letting any dead voice usurp Ghanima.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Establishing clean parliamentary distance inside Other Memory lets Chani stand watch like a sentinel at the gate while Ghanima remains sole sovereign of her own breath.",
                        "next": "b3_a07_e20",
                    },
                    {
                        "text": "Maintaining that delicate inner treaty drains you nearly to vertigo, proving why even Paul's iron-willed sister broke once loneliness left her without a living anchor.",
                        "next": "b3_a07_e21",
                    },
                    {
                        "text": "In the calm before the link closes, Chani leaves one piercing insight behind: Leto has already accepted a terrible skin that will outlive every throne in Arrakeen.",
                        "next": "b3_a07_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e13",
        "title": "The Confiscated Stillsuits of Arrakeen",
        "prose": (
            "\"Strip a Fremen of his stillsuit and give him a green canal garden, and within two generations he will trade his crysknife for a priest's blessing.\" "
            "—Decree of the Qizarate Tax-Stewards, Year Ten of the Regency. "
            "Outside the bronze gate of Alia's Temple, Javid's green-robed inquisitors stack patched desert stillsuits stripped from purged Naibs into a smoking pyre. "
            "Burning filter-rubber stinks acridly beneath the wet afternoon sky while priests distribute silk tunics and open water-permits to young museum-Fremen swearing oaths solely to Saint Alia's Knife."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Walk directly into the acrid smoke and pull a fallen Fedaykin's stillsuit out of the temple pyre.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Scorched filter-tubes in your bare hands hush the jeering crowd at once; old desert men drop to one knee while Javid's tax-priests shuffle nervously backward toward the bronze steps.",
                        "next": "b3_a07_e21",
                    },
                    {
                        "text": "Temple wardens lower shock-staves across the plaza cobblestones, turning the charred garment into a flashpoint that leaves three outspoken desert elders clubbed and dragged inside.",
                        "next": "b3_a07_e22",
                    },
                    {
                        "text": "Watching from an upper slit window, Alia digs her nails into the sandstone sill until blood wells—some buried remnant of her childhood still despises the burning of water-gear.",
                        "next": "b3_a07_e23",
                    },
                ],
            },
            {
                "text": "Quietly buy back the confiscated desert gear through smuggler middlemen before the flames consume it.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Coin changes hands effortlessly behind the temple ash-carts, rescuing forty intact stillsuits and desert literjons that quietly arm fugitive Naibs gathering beyond the Shield Wall.",
                        "next": "b3_a07_e22",
                    },
                    {
                        "text": "One greedy temple clerk takes your solaris and still whispers your buyer's description to Javid, burning two useful safehouses inside Arrakeen's spice-quarter before nightfall.",
                        "next": "b3_a07_e23",
                    },
                    {
                        "text": "Inspecting the salvaged thigh-pockets reveals a grim truth: Javid's inquisitors only burned torn decoys publicly while selling the finest Fremen gear to off-world collectors.",
                        "next": "b3_a07_e21",
                    },
                ],
            },
            {
                "text": "Encourage the canal-born crowds to wear temple silk so their softness blinds them to the deep desert.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Flattered city youths trade dusty cloaks for scented linen without protest, leaving the open erg cleanly divided between soft temple dependents and hardened sietch rebels.",
                        "next": "b3_a07_e23",
                    },
                    {
                        "text": "Disgusted by what looks like cynical surrender to decadence, two old Tabr scouts spit in the gutter and refuse to carry further dispatches for your house.",
                        "next": "b3_a07_e21",
                    },
                    {
                        "text": "Watching youths boast of rainfall beside a dying palm row, you catch the Baron's private calculation: tame urban Fremen will never again threaten a Harkonnen throne.",
                        "next": "b3_a07_e22",
                    },
                ],
            },
            {
                "text": "[VOICE] Shame the chanting temple wardens in ancient Chakobsa so the plaza remembers who conquered Arrakis.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pitch-tuned desert battle-vowels crack across the square like dry thunder; half the wardens drop their torches in involuntary shame while citizens kick sand across the smoldering stillsuits.",
                        "next": "b3_a07_e21",
                    },
                    {
                        "text": "A zealous Qizarate herald shrieks heresy to drown out your resonant command, igniting a brief, ugly scuffle between canal-guards and gray-bearded desert veterans along the steps.",
                        "next": "b3_a07_e22",
                    },
                    {
                        "text": "Even as the flames die down, you glimpse Javid smiling calmly beside the bronze doors—public friction between city Fremen and desert tribes serves his Jacurutu masters completely.",
                        "next": "b3_a07_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e14",
        "title": "The Baron's Bargain Over Spice-Coffee",
        "prose": (
            "Late afternoon storm-light turns the curtains of Alia's high sanctuary the color of bruised figs. "
            "Curled inside a mound of tasseled silk cushions beside cooling spice-coffee, Alia presses trembling palms against her temples, weeping silently for Paul's vanished hand while a thousand ancestral voices clamor like starving birds behind her eyes. "
            "Out of the din glides Baron Vladimir Harkonnen's velvety baritone, offering absolute quiet in exchange for one small concession: let him sign the evening's execution decrees."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Refuse the Baron's quiet and endure the raw ancestral storm until Alia reclaims her own hand.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sweat soaks her silk shift as competing millennia tear at her focus, yet Alia hurls the parchment warrants unopened into the cold hearth before collapsing onto clean stone.",
                        "next": "b3_a07_e22",
                    },
                    {
                        "text": "Without a disciplined inner council like Leto's Harum, raw refusal leaves Alia shattered by midnight, weeping uncontrollably when Javid slips back inside with fresh spice-wine.",
                        "next": "b3_a07_e23",
                    },
                    {
                        "text": "Through the retreating roar of dead voices, Vladimir chuckles with infinite patience—every agonizing hour Alia fights alone only makes his next offer of silence sweeter.",
                        "next": "b3_a07_e24",
                    },
                ],
            },
            {
                "text": "Strike a narrow tactical truce with the Baron's cold intellect to unmask Javid's hidden treachery first.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Delighted by the invitation, the Baron silences the howling mob instantly and dissects Javid's flattery with razor Giedi Prime cynicism, exposing three forged priest accounts within minutes.",
                        "next": "b3_a07_e23",
                    },
                    {
                        "text": "Giving the grandfather even an inch of the steering wheel lets him surge straight into Alia's mouth, barking cruel punishment orders at her startled maidservants before she can stop him.",
                        "next": "b3_a07_e24",
                    },
                    {
                        "text": "Once the room clears, Alia discovers the Baron did not truly mute the ancestral chorus—he merely locked them behind a door whose only key now hangs from his belt.",
                        "next": "b3_a07_e22",
                    },
                ],
            },
            {
                "text": "Call out for Duncan Idaho's remembered steadiness instead of drinking another drop of spiced coffee.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Speaking her estranged husband's name aloud pierces the perfumed stupor; Alia sets the silver cup untouched upon the floor and walks barefoot to the dry balcony wind.",
                        "next": "b3_a07_e24",
                    },
                    {
                        "text": "The Baron twists Duncan's memory into acid jealousy, whispering that her swordmaster chose Jessica's skirts over his wife's bed until Alia's grief curdles swiftly into fury.",
                        "next": "b3_a07_e22",
                    },
                    {
                        "text": "Listening outside the curtained archway, Javid hears Duncan's name whispered tenderly and smiles thinly, already plotting how to turn the ghola's return into Alia's final break.",
                        "next": "b3_a07_e23",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Summon Lady Jessica's early Caladan sternness inside Alia's bloodline to counter Vladimir's seduction.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Drawing upon the uncorrupted Bene Gesserit poise stored in pre-born memory cuts straight through Vladimir's theatrical purr, restoring cold Atreides clarity to Alia's trembling fingers.",
                        "next": "b3_a07_e22",
                    },
                    {
                        "text": "The old wound between daughter and mother flares hotter than anticipated, sparking bitter mutual recrimination inside Other Memory that lets the Baron slip quietly between both women.",
                        "next": "b3_a07_e23",
                    },
                    {
                        "text": "Even in that fleeting victory, Alia realizes why Jessica fled Arrakis: the Reverend Mother's image inside Alia's skull looks back at her own child with unmistakable dread.",
                        "next": "b3_a07_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e15",
        "title": "The Inquisitors at Tabr's Outer Seal",
        "prose": (
            "Red torches hiss against the dry cliff-face of Sietch Tabr as twelve crimson-armored Temple inquisitors hammer rifle-butts against the outer plasteel moisture-lock. "
            "Their captain holds aloft Alia's bronze palm-seal, shouting across the night wind that Princess Irulan and the orphan Ghanima must step forward immediately for truth-trance questioning. "
            "Inside the airlock vestibule, Stilgar stands motionless with twenty veteran crysknife fighters behind him, sweat beading along his gray beard as oath and sanity pull him in half."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Crack the moisture-lock alone and invoke Tabr's ancient blood-sanctuary to bar the armed priests.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's towering desert authority stops the captain dead on the threshold; unwilling to spill Tabr blood before witnesses, the inquisitors withdraw down the scree muttering dark threats.",
                        "next": "b3_a07_e23",
                    },
                    {
                        "text": "The brash young captain shoves past Stilgar's shoulder waving Alia's wax, forcing Tabr's guards to flatten three priests against the stone wall with bruised ribs and broken torches.",
                        "next": "b3_a07_e24",
                    },
                    {
                        "text": "Closing the heavy airlock behind the retreating unit, Stilgar realizes his hands have stopped shaking—not from peace, but because crossing Alia's seal leaves no road backward.",
                        "next": "b3_a07_e17",
                    },
                ],
            },
            {
                "text": "Admit two unarmed officers under strict escort to inspect the empty upper guest-halls and depart.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Guided briskly through swept carpets and bare alcoves, the two priests find neither runaway nor heresy, leaving Stilgar's formal obedience intact while Tabr's deep caves remain unsuspected.",
                        "next": "b3_a07_e24",
                    },
                    {
                        "text": "One sharp-nosed inquisitor lingers beside the lower condenser grate, smelling faint unfamiliar spice-tea rising from supposedly sealed cisterns before Stilgar hustles him back upstairs.",
                        "next": "b3_a07_e17",
                    },
                    {
                        "text": "Watching the priests leave empty-handed, Stilgar's own lieutenants whisper angrily behind his back, wondering how many humiliations their proud Naib will swallow for a mad Regent.",
                        "next": "b3_a07_e23",
                    },
                ],
            },
            {
                "text": "Seal the outer lock completely and let Alia's inquisitors freeze beneath the desert stars until dawn.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Unanswered stone silence humiliates the soft canal-born patrol; by sunrise, frost-bitten wardens trudge back to their ornithopters swearing Tabr has reverted to savage pre-Imperial defiance.",
                        "next": "b3_a07_e17",
                    },
                    {
                        "text": "Enraged by the bolted door, the temple captain fires a lasgun warning scorch across Tabr's windtrap vents, declaring Stilgar formally contumacious to the Regency throne.",
                        "next": "b3_a07_e23",
                    },
                    {
                        "text": "Inside the darkened vestibule, Irulan softly touches Stilgar's rigid elbow; for the first time since Paul vanished, the old Naib has answered the Temple with solid rock.",
                        "next": "b3_a07_e24",
                    },
                ],
            },
            {
                "text": "[VOICE] Project cold Reverend Mother dismissal through the speaking tube to shatter the captain's nerve immediately.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Knife-edged harmonic command rattles straight down the bronze tube into the captain's chest; his knees buckle on the gravel and he signals a ragged midnight retreat.",
                        "next": "b3_a07_e23",
                    },
                    {
                        "text": "The captain staggers backward shrieking that Bene Gesserit witches command Sietch Tabr, handing Javid the exact religious pretext he wanted to call down a punitive siege.",
                        "next": "b3_a07_e24",
                    },
                    {
                        "text": "Stilgar stares sideways at Irulan after the echoes fade, stunned by the realization that an Imperial princess now guards Muad'Dib's hearth more fiercely than Muad'Dib's own sister.",
                        "next": "b3_a07_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e16",
        "title": "The Bloodied Kerchief from Sietch Umbu",
        "prose": (
            "Before sunrise, a wind-burnt desert runner staggers through Tabr's upper watch-post and collapses onto the woven rush mats, blood crusting his cracked stillsuit noseplugs. "
            "With blistered fingers he presses a salt-stiffened kerchief into Stilgar's palm; wrapped inside lie three snapped copper Naib water-rings from Sietch Umbu. "
            "Between dry gasps, the boy whispers that Javid invited Umbu's elders to a Regency reconciliation feast in Arrakeen—and served them slow poison in gilded cups."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Display the snapped water-rings before Tabr's assembled council so every elder grasps Javid's treachery.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Broken copper rings clattering onto the council rug turn uneasy murmurs into a fierce united roar; forty veteran blades flash half-drawn as Tabr swears never to yield Ghanima.",
                        "next": "b3_a07_e24",
                    },
                    {
                        "text": "Younger temple-schooled Fremen shout that a delirious runner cannot indict Saint Alia without proof, splitting Tabr's assembly into shouting factions before Stilgar restores order.",
                        "next": "b3_a07_e17",
                    },
                    {
                        "text": "Holding the snapped rings beside his own chest, Stilgar quietly murmurs Duncan Idaho's name, recalling the swordmaster's grim prediction that Alia's feast-table would drown the old tribes.",
                        "next": "b3_a07_e18",
                    },
                ],
            },
            {
                "text": "Tend the dying runner in secret and dispatch discreet water-couriers to warn neighboring desert sietches.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silent desert relays carry Umbu's warning across six southern sietches before dusk, saving four proud Naibs from walking blindly into Javid's smiling banquet invitations in Arrakeen.",
                        "next": "b3_a07_e17",
                    },
                    {
                        "text": "Keeping the atrocity hidden inside Stilgar's cell breeds dangerous complacency among Tabr's outer guards, who still treat Alia's priesthood as mere bureaucratic meddlers.",
                        "next": "b3_a07_e18",
                    },
                    {
                        "text": "Before slipping into fevered sleep, the runner clutches Stilgar's robe and whispers that one Umbu survivor fled westward toward rumors of a blind Preacher walking the deep bled.",
                        "next": "b3_a07_e24",
                    },
                ],
            },
            {
                "text": "Send the bloodied kerchief straight back to Alia's Keep demanding she disavow Javid publicly.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Laying the unmistakable murder-proof at Alia's feet tests whether any Atreides honor survives inside the Regent, forcing Javid onto the defensive before the startled court.",
                        "next": "b3_a07_e18",
                    },
                    {
                        "text": "Javid intercepts the stained parcel at the inner gate and turns it into proof that Stilgar plots sedition with forged relics, accelerating warrants against Sietch Tabr.",
                        "next": "b3_a07_e24",
                    },
                    {
                        "text": "Stilgar watches his lone courier vanish into heat-haze with hollow eyes, admitting aloud that he sent the cloth only so his conscience can swear he tried peace.",
                        "next": "b3_a07_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e17",
        "title": "The Poisoned Ewer of the Priests",
        "prose": (
            "\"Tyrants seldom fear the blade of an honest enemy; they purchase slow syrups from smiling clerks and call the silence harmony.\" "
            "—from the Sayings of Muad'Dib, Suppressed Qizarate Edition. "
            "Inside Alia's private refectory, Javid slides an antique Harkonnen crystal vial across the inlaid mosaic table beside a tall silver water-ewer. "
            "The clear draught induces languor and muddled speech in stubborn Naibs without bruising a throat or staining a cup. "
            "Javid watches Alia's eyes intently, waiting for the Baron's heavy grin to bless the bottle."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Sweep the Harkonnen poison vial onto the flagstones and remind Alia of House Atreides law.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shattered crystal hisses harmlessly across dry mosaic grout; Alia stares at the evaporating drop in sudden revulsion, banishing Javid from the dining hall for the remainder of the watch.",
                        "next": "b3_a08_e01",
                    },
                    {
                        "text": "The Baron snarls instantly behind Alia's teeth, furious at wasted craft, and snaps an order docking your household's access to the inner Temple corridors until further notice.",
                        "next": "b3_a08_e02",
                    },
                    {
                        "text": "Retreating smoothly with bowed shoulders, Javid lets one dry chuckle escape outside the drapery—he keeps six identical crystal flasks locked inside the Qizarate apothecary vault.",
                        "next": "b3_a04_e01",
                    },
                ],
            },
            {
                "text": "Force Javid to taste the silver water-ewer himself before allowing the feast to begin.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pale sweat pricks Javid's hairline as he drinks cleanly from the untainted pitcher, proving your suspicion aloud before three startled temple stewards who immediately whisper warnings southward.",
                        "next": "b3_a08_e02",
                    },
                    {
                        "text": "Javid drinks deeply with theatrical calm—having coated his own palate with Bene Gesserit antidote wax—and mocks your paranoia until Alia laughs bitterly along with him.",
                        "next": "b3_a04_e01",
                    },
                    {
                        "text": "Watching Javid swallow without blinking, the Baron purrs inside Alia's mind in delighted respect: the Jacurutu priest plays old Giedi Prime poison games with genuine artistry.",
                        "next": "b3_a08_e01",
                    },
                ],
            },
            {
                "text": "Note the poison's chemical bouquet silently so loyal desert healers can brew an immediate counter-tincture.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Identifying bitter creosote-root and Ixian nerve-esters lets Sietch Tabr's sayyadinas distribute charcoal antidotes before the next temple assembly, blunting Javid's silent purge cleanly.",
                        "next": "b3_a04_e01",
                    },
                    {
                        "text": "Waiting for an antidote leaves two lesser Arrakeen elders exposed that very evening, their slurred confession before the Qizarate court handing Javid two more confiscated water-trusts.",
                        "next": "b3_a08_e01",
                    },
                    {
                        "text": "Studying the reagent's oily ring inside the glass reveals traces of rare deep-erg lichen—the exact compound Cast-Out water-stealers distill inside hidden Jacurutu stills.",
                        "next": "b3_a08_e02",
                    },
                ],
            },
            {
                "text": "[MENTAT] Deduce the vial's exact Harkonnen batch-formula and link its smuggling route to Alia's treasury.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Recognizing the antique Piter de Vries solvent ratio exposes how Javid launders Guild contraband through Regency charity funds, handing Duncan's allies explosive proof for the coming confrontation.",
                        "next": "b3_a08_e01",
                    },
                    {
                        "text": "Your clinical recitation of old Harkonnen poison-craft triggers the Baron's sharp vigilance; Alia's gaze hardens instantly, marking you as a mind far too dangerous to leave unguarded.",
                        "next": "b3_a08_e02",
                    },
                    {
                        "text": "Worse still, the Mentat audit uncovers matching requisition slips sent toward Fondak and Jacurutu—proving the same hidden syndicate hunting the twins finances Alia's poisoned banquets.",
                        "next": "b3_a04_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e18",
        "title": "Alia's Trembling Knife Before the Altar",
        "prose": (
            "At the third hour before dawn, Alia sends Javid from her chamber and kneels barefoot upon cold basalt before her brother Paul's empty desert mantle. "
            "No scented candles burn here—only dry night air pouring through open arches from the distant erg. "
            "Her fingers wrap around a milk-white crysknife whose point trembles millimeters above her pale collarbone, while Vladimir Harkonnen roars inside her skull that suicide would cheat them both of empire."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Speak softly to the lonely sister beneath the Regency robes, begging her to seek Jessica's aid.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears spill freely across Alia's cheeks as she lowers the milky blade to the stone, whispering for one aching minute that she never meant to lose Duncan or her brother's dream.",
                        "next": "b3_a08_e02",
                    },
                    {
                        "text": "Mentioning Lady Jessica ignites raw abandonment terror; Alia hurls the knife skittering across the floor and cries out that her mother fled to Caladan when the voices first began.",
                        "next": "b3_a08_e03",
                    },
                    {
                        "text": "Even while Alia sobs against Paul's dusty cloak, Vladimir's shadow settles back over her eyes before sunrise—compassion alone cannot exorcise a parasite invited in out of fear.",
                        "next": "b3_a04_e02",
                    },
                ],
            },
            {
                "text": "Stay silent in the arched doorway and let Alia face the razor edge of her own sovereignty.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Left completely alone with Paul's silent cloak, Alia sheaths the crysknife with austere finality and burns two pending Naib arrest orders before the dawn watch enters.",
                        "next": "b3_a08_e03",
                    },
                    {
                        "text": "Silence stretches too long in the cold chamber; panicking at the empty dark, Alia rings the silver bell for Javid to drown her terror in wine and flattery again.",
                        "next": "b3_a04_e02",
                    },
                    {
                        "text": "Watching her knuckles whiten on the hilt, you understand the cruel geometry of Abomination: Alia still fights heroically in brief midnight pockets, yet loses a little more territory every dawn.",
                        "next": "b3_a08_e02",
                    },
                ],
            },
            {
                "text": "Remind Alia coldly that an Atreides Regent owes the twins protection, not theatrical self-pity.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Harsh duty strikes deeper than sympathy; Alia rises slowly off the cold flagstones, tucking the crysknife into her sash with grim resolve to postpone the Tabr warrant one more day.",
                        "next": "b3_a04_e02",
                    },
                    {
                        "text": "The Baron exploits your stern rebuke instantly, twisting Atreides shame into venomous resentment against Ghanima and Stilgar for making Alia feel small inside her own Keep.",
                        "next": "b3_a08_e02",
                    },
                    {
                        "text": "As Alia turns away from Paul's empty mantle, her shoulder twitches with an unmistakable Baron shrug—duty has become just another whip her grandfather uses to drive her.",
                        "next": "b3_a08_e03",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Invoke Paul's quiet voice from the shared bloodline to force Vladimir backward for one clean breath.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The austere cadence of Muad'Dib rolls through blood-memory like desert dusk; the Baron recoils snarling into shadow while Alia presses her forehead gratefully against your sleeve in brief peace.",
                        "next": "b3_a08_e02",
                    },
                    {
                        "text": "Paul's image wavers painfully inside the psychic glare because the real man still breathes in the erg, leaving Alia frantic with the sudden conviction that the Preacher is her brother.",
                        "next": "b3_a08_e03",
                    },
                    {
                        "text": "In that split second of exposed interior light, you see the tragic fracture complete: Alia knows she is falling, and already gazes toward the high balcony as her last mercy.",
                        "next": "b3_a04_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e19",
        "title": "Stilgar's Oath Between Rock and Madness",
        "prose": (
            "Deep inside Tabr's lowest sandstone fissure, Stilgar squats beside a hooded glowglobe and scratches two straight furrows into dry stone grit with his crysknife tip. "
            "The left line marks his sacred water-oath sworn to Paul's Regent; the right marks the living safety of Paul's daughter sleeping twenty paces behind the false wall. "
            "His weathered voice cracks like dry shale as he asks Princess Irulan how a Fremen Naib keeps honor when both halves of his vow demand blood."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Erase the left furrow in the grit and tell Stilgar that an oath to Abomination is void.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar stares long at the obliterated mark before exhaling a breath he seems to have held for nine years; slowly he lifts his blade to guard the right line alone.",
                        "next": "b3_a08_e03",
                    },
                    {
                        "text": "He jerks your wrist away from the dust in fierce anguish, growling that desert law leaves no soft escape clause just because a ruler's mind grows ugly.",
                        "next": "b3_a08_e04",
                    },
                    {
                        "text": "Watching the Naib's agonized restraint, Irulan murmurs softly that only an external shock—a wound to his pride or sanctuary—will finally free Stilgar from his own integrity.",
                        "next": "b3_a04_e03",
                    },
                ],
            },
            {
                "text": "Counsel Stilgar to maintain outward neutrality while secretly preparing Tabr for an inevitable siege.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pragmatic sietch neutrality gives Stilgar a narrow ledge he can stand on without shattering; he double-bars the cistern vaults while still signing routine Regency water-dispatches upstairs.",
                        "next": "b3_a08_e04",
                    },
                    {
                        "text": "Irulan warns gently that neutrality between a predator and her prey merely grants Alia time to bring heavy temple levies right to Tabr's cliff rim.",
                        "next": "b3_a04_e03",
                    },
                    {
                        "text": "Stilgar nods grimly over his scratched diagram, knowing in his tired bones that half-measures satisfy neither Baron Harkonnen's hunger nor Duncan Idaho's returning blade.",
                        "next": "b3_a08_e03",
                    },
                ],
            },
            {
                "text": "Remind Stilgar of Paul's private fear that he had turned a proud Fremen Naib into a creature.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "That painful memory cuts straight to Stilgar's old desert marrow; his jaw hardens and he vows aloud that no Regent will reduce Sietch Tabr to a tame kennel.",
                        "next": "b3_a04_e03",
                    },
                    {
                        "text": "Stilgar rises abruptly, wounded to silence by the stinging reminder, and stalks back toward the moisture-lock muttering that the dead should not be used to taunt the living.",
                        "next": "b3_a08_e03",
                    },
                    {
                        "text": "After his footsteps vanish up the shaft, Irulan notices Stilgar left his ceremonial gold Regency pin dropped deliberately into the stone dust beside the right furrow.",
                        "next": "b3_a08_e04",
                    },
                ],
            },
            {
                "text": "[MENTAT] Frame Stilgar's dilemma as a water-trust equation where protecting Ghanima preserves the entire Fremen tribe.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Translating political treason into pure tribe-survival water-math cuts straight through Stilgar's guilt; a Naib's first oath belongs to the living sietch, not a poisoned throne in Arrakeen.",
                        "next": "b3_a08_e03",
                    },
                    {
                        "text": "Stilgar shakes his gray head skeptically at the neat logical proof, muttering that Duncan Idaho talks in those same cold Mentat loops right before someone ends up dead.",
                        "next": "b3_a08_e04",
                    },
                    {
                        "text": "Yet before turning out the glowglobe, Stilgar memorizes every escape tunnel and rebel rally point you calculated, silently crossing the threshold from reluctant guardian to desert insurgent.",
                        "next": "b3_a04_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e20",
        "title": "Irulan's Cipher to the Rebel Sietches",
        "prose": (
            "Beneath a cupped indigo glowglobe inside Tabr's concealed alcove, Princess Irulan pricks microscopic Bene Gesserit cipher dots into an ordinary spice-paper laundry tally. "
            "Her slender hands stay rock-steady despite the damp cold creeping through her desert robe. "
            "Across the folded sheet lie two desperate gambits: warning surviving Naibs against Javid's poisoned invitations, and tracing the whispered desert coordinates of a blind Preacher denouncing Alia's temple in Muad'Dib's cadence."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Dispatch the coded warnings to every unpurged Naib first so the desert tribes unite before Javid strikes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three trusted Tabr smuggler-wives slip the laundry slips past Arrakeen's market guards before dawn, linking nine fearful sietches into a quiet resistance network behind Stilgar.",
                        "next": "b3_a08_e04",
                    },
                    {
                        "text": "One nervous Naib burns Irulan's coded slip unread, refusing to trust any whisper written by a Corrino princess even while Qizarate tax-squads march toward his caves.",
                        "next": "b3_a08_e05",
                    },
                    {
                        "text": "Sealing the final bundle, Irulan catches herself smiling faintly—after decades of chronicling Paul's conquests from the margins, she is finally writing history that saves living children.",
                        "next": "b3_a04_e04",
                    },
                ],
            },
            {
                "text": "Direct the cipher toward the deep erg scouts to verify whether the blind Preacher is truly Paul.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Desert runners bring back startling confirmation within two days: the sightless wanderer speaks with Paul's exact Caladan idioms and wears a tattered stillsuit from Sietch Tabr.",
                        "next": "b3_a08_e05",
                    },
                    {
                        "text": "Chasing rumors of a blind heretic pulls scarce scouts off Tabr's perimeter watch, allowing a Qizarate probe-thopter to map the upper cliff windtraps unchallenged.",
                        "next": "b3_a04_e04",
                    },
                    {
                        "text": "Hearing the scout's report, Irulan lowers her stylus in trembling awe; if Paul truly walks out of the sand, he returns not to restore his throne, but to shatter it.",
                        "next": "b3_a08_e04",
                    },
                ],
            },
            {
                "text": "Include a hidden missionaria postscript for Lady Jessica on Salusa Secundus detailing Alia's bedchamber rot.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Smuggled aboard a Guild spice-lighter, Irulan's clinical notes reach Jessica alongside Farad'n's court, aligning the off-world constitutional compact directly with Tabr's survival.",
                        "next": "b3_a04_e04",
                    },
                    {
                        "text": "Routing messages through off-world Guild couriers leaves a narrow credit trace that Temple auditors begin sniffing before the week ends, tightening the ring around Tabr.",
                        "next": "b3_a08_e04",
                    },
                    {
                        "text": "In the narrow postscript margin, Irulan admits candidly to her old Sisterhood rival that she would gladly trade Corrino restoration for Ghanima's safe breath.",
                        "next": "b3_a08_e05",
                    },
                ],
            },
            {
                "text": "[MENTAT] Layer dual-key mathematical steganography into the laundry tallies so intercepted slips frame Javid's own clerks.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "When Temple censors seize one decoy bundle at the canal gate, their surface decryption implicates two of Javid's own bribe-collectors, paralyzing the Qizarate search apparatus in mutual paranoia.",
                        "next": "b3_a08_e04",
                    },
                    {
                        "text": "The dense double-cipher delays one rural Naib's translator by a crucial night, letting Alia's revenue troops impound his sietch's water-reservoir before his elders can flee.",
                        "next": "b3_a08_e05",
                    },
                    {
                        "text": "Admiring the elegant snare, Irulan realizes how deeply Duncan's Mentat habits have rubbed off on Tabr's survivors—even the spies now wage war through layered epistemic misdirection.",
                        "next": "b3_a04_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e21",
        "title": "Javid's Betrothal Trap for the Twins",
        "prose": (
            "\"Never trust an amnesty written on gilded vellum; the gold hides the weight of the dagger resting underneath.\" "
            "—from Princess Irulan's Secret Chronicle of the Corrino Match. "
            "Draped in stiff gold-braided Qizarate robes, Javid unrolls an illuminated Imperial betrothal contract across Alia's bedchamber lectern. "
            "The parchment offers Sietch Tabr full royal pardon if Ghanima emerges from hiding to wed Prince Farad'n Corrino in Arrakeen—while buried beneath the crimson ribbon sits a quiet clause granting Alia sole custody of the bride's bloodline."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Expose the hidden custody clause aloud before the Corrino emissaries so the trap collapses in public.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Reading the buried codicil aloud strips the gilded pardon bare before startled Landsraad observers, forcing Javid to stammer lame clerical excuses while Alia's cheeks flush dark with fury.",
                        "next": "b3_a08_e05",
                    },
                    {
                        "text": "Alia slices straight through your objection with icy regal menace, warning that questioning a Regent's marriage contract borders on high treason against the Golden Lion Throne.",
                        "next": "b3_a08_e06",
                    },
                    {
                        "text": "Yet a silent Corrino secretary jots down every exposed phrase—Farad'n and Jessica will arrive on Arrakis forewarned that Alia's wedding hall conceals an executioner's blade.",
                        "next": "b3_a04_e05",
                    },
                ],
            },
            {
                "text": "Pretend to praise the Corrino match while smuggling word of the poisoned clause straight to Ghanima.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Lulled by smooth flattery, Javid seals the parchment confident of easy victory while your covert courier reaches Tabr's caves with a full transcript before midnight.",
                        "next": "b3_a08_e06",
                    },
                    {
                        "text": "Your apparent approval horrifies two loyal Fremen attendants standing near the door, spreading painful rumors in the bazaar that Atreides insiders now endorse Alia's Corrino scheme.",
                        "next": "b3_a04_e05",
                    },
                    {
                        "text": "Reading the smuggled copy beneath Tabr's glowglobe, Ghanima's cold eyes brighten—a royal wedding before the full Landsraad may be the exact stage needed to unmask Alia.",
                        "next": "b3_a08_e05",
                    },
                ],
            },
            {
                "text": "Warn Alia privately that inviting Farad'n and Jessica back to Arrakeen risks unleashing Bene Gesserit scrutiny.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's hand jerks back from the crimson wax seal in sudden raw dread of Reverend Mother Truthsayers, stalling Javid's grand banquet schedule by three decisive days.",
                        "next": "b3_a04_e05",
                    },
                    {
                        "text": "The Baron's cocky bravado overrides Alia's terror within moments, boasting that a dead Corrino bridegroom and a silenced daughter will end Sisterhood meddling forever.",
                        "next": "b3_a08_e05",
                    },
                    {
                        "text": "Watching Javid subtly steer Alia's vanity back toward the contract, you realize the priest actually wants Jessica and Farad'n inside the Temple trap together.",
                        "next": "b3_a08_e06",
                    },
                ],
            },
            {
                "text": "[VOICE] Press Alia's guilt over Chani's memory so she hesitates before signing Ghanima's blood away.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Calibrated to the exact warm timbre of Sietch Tabr's birth-chamber, your Voice jolts Alia upright; she tears the hidden assassin-rider off the contract before Javid can stop her.",
                        "next": "b3_a08_e05",
                    },
                    {
                        "text": "Feeling Bene Gesserit compulsion touch her nerves triggers instant feral recoil; Alia slams the lectern sideways and orders Temple guards to bar your entry to her chambers.",
                        "next": "b3_a08_e06",
                    },
                    {
                        "text": "Even after Javid smoothly re-drafts the severed page, his wary sideways glance concedes a crucial defeat: Alia's inner armor still cracks whenever Chani's name strikes true.",
                        "next": "b3_a04_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e22",
        "title": "The Whisper of Duncan's Returning Blade",
        "prose": (
            "Near midnight, a desert smuggler drops a tarnished silver Atreides hawk-ring down Sietch Tabr's narrow grain-chute wrapped inside a shred of oilskin. "
            "Three clipped Mentat words are scratched into the inner band in Duncan Idaho's unmistakable angular hand: Sanctuary will bleed. "
            "Standing beside the moisture-seal, Stilgar closes his scarred fist around the cold metal until his knuckles pale, knowing Duncan is coming back to shatter his agonizing paralysis by force."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Prepare Tabr's hidden desert passages immediately so Stilgar can flee with Ghanima the moment blood spills.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pack-stills, water-skins, and unmarked thopter beacons are staged inside the lower rock chimney before sunrise, ensuring Duncan's coming storm sweeps Tabr cleanly into open rebellion.",
                        "next": "b3_a08_e06",
                    },
                    {
                        "text": "Stilgar protests gruffly that preparing flight looks like surrendering his sietch before a single blow falls, delaying the packing until Irulan quietly shames him into prudence.",
                        "next": "b3_a08_e07",
                    },
                    {
                        "text": "Turning Duncan's silver ring between thumb and forefinger, Stilgar whispers with tragic prescience that his oldest friend intends to buy Tabr's awakening with his own throat.",
                        "next": "b3_a04_e06",
                    },
                ],
            },
            {
                "text": "Send word along smuggler channels begging Duncan to stay off Arrakis and spare his own life.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your urgent plea reaches the smuggling docks just as Duncan lands—he reads it with a brief, crooked Caladan smile and sharpens his crysknife anyway, grateful Tabr still cares.",
                        "next": "b3_a08_e07",
                    },
                    {
                        "text": "Sending a live courier back toward Arrakeen's spaceport risks alerting Javid's dock-watchers, who tighten customs sweeps around every incoming salt-freighter by morning.",
                        "next": "b3_a04_e06",
                    },
                    {
                        "text": "Stilgar watches the courier depart knowing the message is futile: a Mentat swordmaster who already watched his wife turn Abomination no longer bargains for a quiet old age.",
                        "next": "b3_a08_e06",
                    },
                ],
            },
            {
                "text": "Show the silver hawk-ring to Irulan so she can brace Ghanima for the coming rupture with Alia.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan reads Duncan's brutal Mentat logic at a glance and quietly drills Ghanima on three contingency routes out of the bone-vaults should sanctuary law break before noon.",
                        "next": "b3_a04_e06",
                    },
                    {
                        "text": "Ghanima hears Duncan's warning through her hypnotic veil and shivers violently, knowing the swordmaster's return signals the final countdown before blood floods both Tabr and the Temple.",
                        "next": "b3_a08_e06",
                    },
                    {
                        "text": "Returning the silver ring to Stilgar's rough palm, Irulan observes calmly that Duncan trusts Stilgar's honor enough to stake his own blood upon how the Naib will answer.",
                        "next": "b3_a08_e07",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the sharp nexus around Duncan's ring to trace where sanctuary blood breaks Stilgar's oath.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through stinging spice-haze you glimpse Javid dead upon neutral stone and Duncan forcing Stilgar's reluctant blade—horrible, clean surgery that finally breaks the Regency's grip on the desert.",
                        "next": "b3_a08_e06",
                    },
                    {
                        "text": "The prescient knot snags violently against an unseen blind spot pulsing from the deep erg, leaving your temples throbbing where Leto's metamorphosis already bends the future out of sight.",
                        "next": "b3_a08_e07",
                    },
                    {
                        "text": "Emerging from the trance with dry salt on your cheeks, you realize the darkest mercy of all: Duncan chooses death not out of despair, but to save Stilgar's soul.",
                        "next": "b3_a04_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e23",
        "title": "The Deep Cave's False Wall",
        "prose": (
            "Hobnailed boots clatter abruptly down Tabr's upper ventilation corridor as a bribery-guided squad of Qizarate searchers slips past an unwatched lower grate. "
            "Inside the dim cistern gallery, Princess Irulan eases nine-year-old Ghanima behind a dry-stone false wall smeared with stale bat-guano and chalk dust to defeat scent-hounds. "
            "Standing alone in the narrow rock shadow as swinging lantern beams slice the damp air, Irulan slips a poisoned gom jabbar needle smoothly between her knuckles."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_irulan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Step smoothly into the lantern glare as Princess Irulan and divert the trespassers upward with imperious rage.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Confronted by the unblinking daughter of Shaddam IV demanding their captain's seal, the flustered searchers retreat awkwardly up the damp steps without tapping a single mortar seam.",
                        "next": "b3_a08_e07",
                    },
                    {
                        "text": "A bold temple sergeant refuses to back down and orders his men to overturn Irulan's lantern chest, forcing Stilgar's arriving knife-men to intervene before the false wall breaks.",
                        "next": "b3_a08_e08",
                    },
                    {
                        "text": "Behind the chalk-smeared boulders, Ghanima holds her breath without a tremor, realizing with quiet wonder that the once-cold Corrino princess would die right here to guard her.",
                        "next": "b3_a04_e07",
                    },
                ],
            },
            {
                "text": "Douse the cavern glowglobe and ambush the trespassing squad silently in pitch darkness with weirding strikes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moving faster than swinging lanterns can track, you drop three temple intruders onto the stone dust with silent nerve-blows before Stilgar's guards drag them to the deep cells.",
                        "next": "b3_a08_e08",
                    },
                    {
                        "text": "A stray maula dart ricochets wildly off wet basalt in the blackout, grazing Irulan's shoulder and leaving blood drops that alert the trailing rear guard upstairs.",
                        "next": "b3_a04_e07",
                    },
                    {
                        "text": "Searching the stunned sergeant's belt uncovers a freshly inked map of Tabr's lower cisterns—one of Stilgar's own bribed canal-wardens guided Javid's hounds straight beneath the sietch.",
                        "next": "b3_a08_e07",
                    },
                ],
            },
            {
                "text": "Open the upper condenser sluice slightly so rushing cold mist seals the corridor and hides every sound.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Freezing cavern fog billows down the stone shaft, quenching two oil torches and convincing the superstitious temple searchers that Tabr's forgotten bone-vaults truly house restless desert spirits.",
                        "next": "b3_a04_e07",
                    },
                    {
                        "text": "Wasting precious condensed vapor triggers a sharp barometric alarm in Tabr's water-control room, forcing Stilgar to explain the pressure drop to suspicious elders before dawn.",
                        "next": "b3_a08_e07",
                    },
                    {
                        "text": "As the damp mist clears and Irulan unseals the false stones, she catches Stilgar watching from the archway with quiet tears—he finally knows the sietch can no longer hide passively.",
                        "next": "b3_a08_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a07_e24",
        "title": "The Regent's Summons to Neutral Ground",
        "prose": (
            "Dawn light bleeds copper across Arrakeen's irrigated palms as Javid steps from an armored ornithopter outside Sietch Tabr's neutral truce-hall, bearing Alia's final gilded summons. "
            "If Stilgar surrenders Ghanima and Irulan by sunset, Tabr keeps its water-rings and life; if he refuses, Qizarate legions will burn the cliff by nightfall. "
            "Far back inside the Keep's perfumed bedchamber, Baron Vladimir Harkonnen laughs silently through Alia's teeth, already savoring the coming slaughter on neutral stone."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Meet Javid inside the neutral truce-hall and publicly denounce the Baron's voice speaking through Alia's decrees.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Speaking the forbidden word Abomination across neutral stone freezes every Fremen witness in chilled recognition, draining Javid's smug smile as desert warriors quietly loosen their crysknives.",
                        "next": "b3_a08_e08",
                    },
                    {
                        "text": "Javid whips his silk sleeve back shouting blasphemy, demanding Tabr's own neutral guards arrest you on the spot and pushing Stilgar within a heartbeat of open battle.",
                        "next": "b3_a08_e01",
                    },
                    {
                        "text": "High above the truce-hall ridge, a lone figure in dusty black watches Javid enter neutral ground—Duncan Idaho has arrived, and the priest's clock runs out in minutes.",
                        "next": "b3_a04_e08",
                    },
                ],
            },
            {
                "text": "Stall Javid with formal desert hospitality while Stilgar evacuates Ghanima toward the hidden erg tunnels.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Slow spice-coffee etiquette and painstaking seal inspections stretch morning into high noon, buying Irulan and Ghanima precious hours to vanish cleanly beyond Javid's troop cordon.",
                        "next": "b3_a08_e01",
                    },
                    {
                        "text": "Growing impatient with elaborate desert ritual, Javid signals his hovering ornithopters to seal Tabr's upper ridges early, squeezing the evacuation corridor down to a razor's edge.",
                        "next": "b3_a04_e08",
                    },
                    {
                        "text": "Sipping Tabr's bitter coffee with hidden contempt, Javid lets his fingers brush the secret Jacurutu knife beneath his sash—never dreaming how swiftly sanctuary stone will drink his own blood.",
                        "next": "b3_a08_e08",
                    },
                ],
            },
            {
                "text": "Accept Alia's challenge to meet at the Temple while planting loyal Fedaykin inside Javid's own escort.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Disguised beneath crimson temple cloaks, twelve sworn Tabr veterans board Javid's escort transports undetected, turning Alia's proud ultimatum into a Trojan horse bound straight for Arrakeen.",
                        "next": "b3_a04_e08",
                    },
                    {
                        "text": "Javid's paranoid sergeant spots mismatched stillsuit boots among the returning squad, sparking a sharp fire-fight at the landing apron that blows half the infiltration cover.",
                        "next": "b3_a08_e08",
                    },
                    {
                        "text": "Back in the Keep, Alia laughs with Vladimir's coarse triumph at news of Tabr's seeming surrender—blind to the gathering tempest closing on her bronze doors from every dune.",
                        "next": "b3_a08_e01",
                    },
                ],
            },
            {
                "text": "[VOICE] Lock Javid's arrogance onto neutral ground so the priest lingers exposed until Duncan's blade arrives.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Pitching subtle contempt into every courteous syllable traps Javid's vanity inside the truce-hall; he stays to gloat over Stilgar's humiliation just as Duncan's shadow darkens the doorway.",
                        "next": "b3_a08_e08",
                    },
                    {
                        "text": "Javid catches the faint Bene Gesserit hook beneath your tone and jerks backward toward his guards, cutting the parley short in suspicious fury before the trap snaps shut.",
                        "next": "b3_a08_e01",
                    },
                    {
                        "text": "Standing beside the stone lintel as Stilgar finally draws breath free of hesitation, you realize the Baron's greatest error: feeding Javid's pride handed Duncan the perfect sacrifice.",
                        "next": "b3_a04_e08",
                    },
                ],
            },
        ],
    },
]

