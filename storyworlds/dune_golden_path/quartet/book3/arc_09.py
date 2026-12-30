"""Book III (Children of Dune) · Arc 09: Riot in the Great Square, Farad'n's Constitutional Compact & Rebel Sietches at the Bronze Doors.

24 bespoke SweepWeave 0.1.9 encounters (b3_a09_e01 .. b3_a09_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b3_a09_e01",
        "title": "The Blind Voice on the Square",
        "prose": (
            "\"Religion turns the desert's fierce thirst into an audited tax, and calls the ledger holiness.\" "
            "—from the Words of the Preacher at Arrakeen. "
            "Noon glare strikes the Great Square's bleached flagstones as the blind Preacher mounts a cracked watering plinth opposite Alia's towering bronze Temple doors. "
            "His boy guide Assan Tariq steadies one scarred wrist while the old man speaks in Paul Muad'Dib's unmistakable clipped cadence. "
            "Three thousand pilgrims freeze mid-chant, and red-robed Qizarate wardens stiffen around the granite steps."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Amplify the Preacher's desert cadence so the outer square hears every indictment of Alia's temple priesthood.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your rhythmic breath carries his phrasing across the sunlit portico until scarred Fedaykin veterans repeat the old desert oath aloud, drowning the Qizarate hymn in sudden furious thunder.",
                        "next": "b3_a09_e09",
                    },
                    {
                        "text": "Temple heralds clash bronze cymbals to shatter the rhythm, sparking shoving matches near the fountain rim as devout off-world pilgrims scream heresy at the laughing Fremen flanks.",
                        "next": "b3_a09_e10",
                    },
                    {
                        "text": "Mid-sentence, the blind man turns his empty sockets directly toward your stance, his dry smile proving he recognized Atreides breath-control even before you stepped from the colonnade.",
                        "next": "b3_a09_e11",
                    },
                ],
            },
            {
                "text": "Signal the Qizarate crowd-marshals to seal the fountain lanes before a single stone breaks the peace.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Crimson-sashed marshals wedge between water-vendors and pilgrims along the marble channels, holding a tense corridor open so the Preacher's words strike air rather than drawn steel.",
                        "next": "b3_a09_e10",
                    },
                    {
                        "text": "A water-carrier hurls his earthen jug against a marshal's helmet anyway, and the sudden wet burst ignites a surging wave of fists across the eastern portico stairs.",
                        "next": "b3_a09_e11",
                    },
                    {
                        "text": "Watching the marshals obey your hand-sign too smoothly, Stilgar's hidden scouts mark your posture as a Regency tool, silently passing word back toward the desert siege lines.",
                        "next": "b3_a09_e09",
                    },
                ],
            },
            {
                "text": "Slip through the spice-sellers' awning to study how Alia's spies measure the Preacher's breathing patterns.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Beneath striped woven canvas you catch two temple scribes frantically comparing vocal-pitch scrolls against archived recordings of Muad'Dib, their hands trembling as every cadence matches exactly.",
                        "next": "b3_a09_e11",
                    },
                    {
                        "text": "A burly incense-merchant blocks your sleeve demanding water-scrip, costing precious moments while a squad of temple blade-men threads unseen toward Assan Tariq's narrow flank.",
                        "next": "b3_a09_e09",
                    },
                    {
                        "text": "One spy drops a brass signal-tag stamped with Corrino lions rather than Alia's hawk, revealing Salusa Secundus already listens inside Arrakeen's market arcades before Farad'n lands.",
                        "next": "b3_a09_e10",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch a sub-audible Bene Gesserit harmonic beneath the Preacher's syllables to paralyze the temple assassins' draw.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three cloaked priests edging up the plinth lock mid-stride as your low resonance knots their forearm tendons, leaving the Preacher untouched while the crowd surges forward in awe.",
                        "next": "b3_a09_e09",
                    },
                    {
                        "text": "One deafened veteran of the Jihad ignores the vocal compulsion completely, lunging past the plinth until Assan Tariq trips him into a shattered clay basin with his staff.",
                        "next": "b3_a09_e10",
                    },
                    {
                        "text": "Above the bronze cornice, Alia's own face snaps toward the exact pillar hiding you, confirming her heightened Sisterhood nerves registered your Voice over three thousand shouting throats.",
                        "next": "b3_a09_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e02",
        "title": "Shattered Clay and Water-Sellers",
        "prose": (
            "The first riot wave breaks around the Great Square's tiered cisterns where water-sellers hawk chilled Arrakeen runoff in painted jars. "
            "Scarred desert Fremen, furious at wasted moisture evaporating off hot sandstone, overturn the stalls while off-world Qizarate pilgrims scramble to salvage blessed vials. "
            "Dust rises thick with cinnamon spice and trampled basil from the palm-lined avenues. "
            "At the square's southern neck, Naib Stilgar's disguised outriders watch closely to see whether Arrakeen remembers Shai-Hulud's law or only imperial gold."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Rally the desert veterans to seal the cracked cisterns and punish anyone spilling water onto dry stone.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Old tabr-born fighters respond instantly to the stern water-discipline call, forming a shoulder-to-shoulder ring around the cistern lips while shame silences the reckless brawlers nearby.",
                        "next": "b3_a09_e10",
                    },
                    {
                        "text": "City-born youths jeer at your desert scruples, hurling broken tile shards across the basin until Stilgar's outriders flash blue-tinted eyes and force the rowdies back toward the bazaar.",
                        "next": "b3_a09_e11",
                    },
                    {
                        "text": "Kneeling to salvage a split amphora, you taste bitter chemical sealants beneath the water, realizing Alia's urban engineers already treat the open qanats to discourage wild sandtrout.",
                        "next": "b3_a09_e12",
                    },
                ],
            },
            {
                "text": "Shepherd frightened off-world pilgrims into the shaded arcade so riot rage targets only Temple tax-collectors.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Guiding weeping families behind heavy limestone arches spares dozens of innocents from trampling boots while concentrating popular anger squarely against the gilded Qizarate tithe-booths.",
                        "next": "b3_a09_e11",
                    },
                    {
                        "text": "Panicked merchants mistake your sweeping gesture for a Temple sweep, slamming iron shutters down too early and trapping a furious knot of rioters against the marble fountain steps.",
                        "next": "b3_a09_e12",
                    },
                    {
                        "text": "Inside the shaded arcade, a pilgrim woman hands Princess Irulan's waiting servant a folded wax tally, revealing how quietly the palace records every grievance whispered in the streets.",
                        "next": "b3_a09_e10",
                    },
                ],
            },
            {
                "text": "Track the barefoot street-runners carrying chalked messages between the overturned stalls and the spaceport gate.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Following two swift urchin couriers past the spice-presses exposes a clean relay chain timing the Great Square uprising to coincide with Farad'n's diplomatic shuttle touchdown.",
                        "next": "b3_a09_e12",
                    },
                    {
                        "text": "The older boy spots your measured stride through the cinnamon haze, ducking under a passing water-cart and vanishing into the twisting tenements behind the merchant quarter.",
                        "next": "b3_a09_e10",
                    },
                    {
                        "text": "Comparing the chalk marks on the alley lintels, you recognize Bene Gesserit trail-cipher rather than Fremen desert cant, proving Jessica choreographed part of this tumult from orbit.",
                        "next": "b3_a09_e11",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the wind-shift and ground-tremors across the plaza to steer the crowd like a breaking dune.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sensing the hot afternoon updraft before the crowd does, you channel the rioters down the leeward steps where choking grit blinds the advancing Qizarate pike-line without bloodshed.",
                        "next": "b3_a09_e10",
                    },
                    {
                        "text": "A sudden gust off the artificial palm-groves smells wet and wrong, throwing off your desert cadence for half a breath as priest-guards reclaim the central fountain plinth.",
                        "next": "b3_a09_e11",
                    },
                    {
                        "text": "Through your boot soles, a faint rhythmic vibration beneath Arrakeen's bedrock answers the tumult, warning that even under stone foundations the old desert remembers its buried sandtrout.",
                        "next": "b3_a09_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e03",
        "title": "The Corrino Lighter Descends",
        "prose": (
            "Above the heat-shimmering runways of Arrakeen Spaceport, a silver-and-gold House Corrino lighter drops cleanly through the haze on damped suspensors. "
            "No Sardaukar battle-horns sound; instead, Prince Farad'n descends the ramp in plain slate travel-cloth beside Lady Jessica's austere black Bene Gesserit robe. "
            "In his left hand rests an ivory cylinder bearing the seal of Jessica's constitutional compact—a treaty forged on Salusa Secundus to bind the Lion Throne before Alia's Regency tears the Imperium apart."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Meet Jessica and Farad'n at the blast-apron to escort the compact straight past Alia's customs spies.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica greets you with a scarcely perceptible nod of relief while Farad'n matches your brisk pace, carrying the ivory charter smoothly past flustered Qizarate port inspectors.",
                        "next": "b3_a09_e11",
                    },
                    {
                        "text": "Two Corrino armsmen instinctively block your approach with drawn pulse-swords until Jessica's cool flick of two fingers forces them back into rigid ceremonial stillness.",
                        "next": "b3_a09_e12",
                    },
                    {
                        "text": "Up close, Farad'n's stillness carries none of his mother Wensicia's brittle vanity; Jessica's prana-bindu lessons have already carved him into a sober scholar-prince far harder to manipulate.",
                        "next": "b3_a09_e13",
                    },
                ],
            },
            {
                "text": "Demand Farad'n leave his Sardaukar escort aboard the lighter so desert Fremen see no Corrino invasion.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n studies your desert gaze for two calm heartbeats, then orders all but six unarmed retainers back up the gangway, earning grudging respect from watching spice-dockers.",
                        "next": "b3_a09_e12",
                    },
                    {
                        "text": "His grizzled Bashar bristles at the insult to Corrino blood, delaying the procession long enough for Alia's courier ornithopters to dip low and count every banner on the apron.",
                        "next": "b3_a09_e13",
                    },
                    {
                        "text": "Jessica lets the dispute run three sentences longer than necessary, using the pause to pass an unseen fingernail-scroll into Princess Irulan's waiting courier's dry palm.",
                        "next": "b3_a09_e11",
                    },
                ],
            },
            {
                "text": "Question Jessica openly on whether her compact protects the Atreides twins or hands Arrakis back to Wallach IX.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica's emerald eyes flash like sunlit quartz as she answers softly that a living Ghanima under imperfect law beats a dead dynasty beneath Alia's screaming ancestors.",
                        "next": "b3_a09_e13",
                    },
                    {
                        "text": "Farad'n steps smoothly between you and the Reverend Mother, citing Landsraad precedent in crisp tones that turn a family reckoning into a chilly constitutional stalemate.",
                        "next": "b3_a09_e11",
                    },
                    {
                        "text": "Listening past Jessica's firm defense, you catch a tiny catch in her breath whenever Leto's name passes, revealing she still fears her grandson chose a path worse than death.",
                        "next": "b3_a09_e12",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the shimmering nexus around Farad'n's ivory cylinder to see which clauses survive the coming night.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Spice-bright time-strands bloom around the seal: the compact's crowns will shatter before dawn, yet Farad'n himself endures beside Ghanima as Harq al-Ada, the Royal Scribe of a new age.",
                        "next": "b3_a09_e11",
                    },
                    {
                        "text": "A sudden prescient haze blurs the spaceport runway—somewhere close, another oracle or no-blind current churns the future until your temples throb with cinnamon heat.",
                        "next": "b3_a09_e12",
                    },
                    {
                        "text": "In the vision's periphery you glimpse Jessica weeping not for Corrino treason, but for the terrible mercy required to let a nine-year-old boy outlive every treaty written here.",
                        "next": "b3_a09_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e04",
        "title": "Alia at the Amber Embrasure",
        "prose": (
            "Three stories above the churning Great Square, St. Alia grips the carved sandstone mullions of the amber embrasure until her knuckles turn wax-white. "
            "Below, the Preacher's cadence slices cleanly through Qizarate chants, and dust plumes on the horizon mark converging rebel sietches. "
            "Inside the cavern of her skull, old Baron Vladimir Harkonnen laughs with oily delight, whispering that one barrage of lasguns and poisoned incense will silence her brother's ghost forever. "
            "Her fingers twitch toward the crimson signal-cord."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Speak softly of childhood mornings in Sietch Tabr to call Alia's own voice back above the inner swarm.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For three aching seconds the cruel Harkonnen sneer slips from Alia's mouth, her hand falling from the signal-cord as tears streak the spice-dark blue of her eyes.",
                        "next": "b3_a09_e12",
                    },
                    {
                        "text": "The Baron surges back with a harsh bark of laughter through her throat, snarling that sentiment died the day Paul abandoned a child to rule sixty billion fanatics.",
                        "next": "b3_a09_e13",
                    },
                    {
                        "text": "Even while she curses you in the Baron's heavy syntax, Alia's left hand unconsciously taps the old Fremen mercy-sign against the stone ledge, begging you to stop what she cannot.",
                        "next": "b3_a09_e14",
                    },
                ],
            },
            {
                "text": "Warn Alia in cold statecraft terms that firing upon the square will unite every Landsraad House behind Farad'n.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even the Baron's scheming mind respects cold CHOAM arithmetic; Alia releases the crimson cord and orders her guard-captain to hold the upper gallery fire for now.",
                        "next": "b3_a09_e13",
                    },
                    {
                        "text": "Alia mocks your cautious ledger, insisting that fear taught Giedi Prime obedience and fear will crush Arrakeen before a single Corrino judge finishes reading parchment.",
                        "next": "b3_a09_e14",
                    },
                    {
                        "text": "Her abrupt shift from imperial fury to calculating poison-craft reveals the Baron now favors inviting Farad'n inside the bronze doors rather than slaughtering him in daylight.",
                        "next": "b3_a09_e12",
                    },
                ],
            },
            {
                "text": "Challenge the hidden grandfather directly, naming Baron Vladimir Harkonnen aloud before Alia's trembling attendants.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Two Qizarate acolytes recoil in horrified recognition as Alia's voice drops an octave in furious reflex, exposing the Abomination behind the Regent's sacred mask.",
                        "next": "b3_a09_e14",
                    },
                    {
                        "text": "Alia whips a hidden gom jabbar needle from her sleeve with blinding prana-bindu speed, driving you backward into the hall pillars while priests rush to seal the gallery.",
                        "next": "b3_a09_e12",
                    },
                    {
                        "text": "Rather than deny the name, the Regent smiles with terrible composure—proving her high priests already suspect her possession and stay loyal solely to preserve their own water-wealth.",
                        "next": "b3_a09_e13",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Project an ancestral treaty-chord into her awareness to wall off the Baron's voice for one lucid heartbeat.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your steady inner council holds back the Baron's roaring ego just long enough for Alia to gasp a warning about poisoned spice-wine prepared for Farad'n's reception hall.",
                        "next": "b3_a09_e12",
                    },
                    {
                        "text": "The Baron's parasitic hunger lunges across the psychic bridge like black oil, scorching your focus until you snap the link shut with salt sweat burning your eyes.",
                        "next": "b3_a09_e13",
                    },
                    {
                        "text": "In the brief silence between minds you sense a terrifying truth: Alia did not fall merely from weakness, but because she traded herself to keep the Baron from reaching the twins.",
                        "next": "b3_a09_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e05",
        "title": "Stilgar's Dust-Cloud at the Shield Wall",
        "prose": (
            "\"A Naib does not rebel against his Duke; he rebels when a demon wears his Duke's seal and bids him murder children.\" "
            "—from the Sietch Tabr Ledger of Naibs. "
            "Across the shimmering western flats where irrigation canals choke the old dunes, a low ochre dust-cloud advances with uncanny quiet. "
            "Naib Stilgar rides at its spearhead beside rebel elders of Red Wall and False Wall South, stillsuits patched with cured worm-hide and crysknives bared beneath dun cloaks. "
            "Their eyes fix upon Arrakeen's distant bronze Temple spires."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Ride out to Stilgar's vanguard and coordinate a silent encirclement of the Temple doors before dusk.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar clasps your forearm in the old Tabr grip, dividing three thousand desert fighters into disciplined crescent columns that slip down the dry culverts toward the Great Square.",
                        "next": "b3_a09_e13",
                    },
                    {
                        "text": "Younger Fedaykin hotheads shout for fire and blood against the city-born priesthood, forcing Stilgar to strike his staff into the grit twice before order settles over the ranks.",
                        "next": "b3_a09_e14",
                    },
                    {
                        "text": "As the banners move out, you notice Stilgar still wears Duncan Idaho's blood-stained neckerchief beneath his collar, carrying the dead swordmaster's final provocation into Arrakeen.",
                        "next": "b3_a09_e15",
                    },
                ],
            },
            {
                "text": "Urge Stilgar to wait outside the greenbelt while Jessica and Farad'n force Alia to sign the constitutional compact.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar halts the main camel-and-troop column along the palm-ditch ridge, agreeing to hold his blades sheathed for two hours while Jessica's parchment tests Alia's sanity.",
                        "next": "b3_a09_e14",
                    },
                    {
                        "text": "A scarred Naib from Umbu spits into the canal, declaring Corrino treaties worth less than morning dew and pushing two hundred warriors forward into the outer suburbs anyway.",
                        "next": "b3_a09_e15",
                    },
                    {
                        "text": "Stilgar privately murmurs that he grants Jessica this grace not for love of Wallach IX, but because his old heart still dreads shedding Atreides blood before the Temple steps.",
                        "next": "b3_a09_e13",
                    },
                ],
            },
            {
                "text": "Show Stilgar intercepted water-ledgers proving Alia's priests plan to flood the deep desert basins next season.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold fury hardens every weathered face along the ridge as the Naibs trace the canal maps, uniting rival sietches behind a single vow to break the Regency's water-choke.",
                        "next": "b3_a09_e15",
                    },
                    {
                        "text": "Two water-masters argue bitterly over whether Pardot Kynes's old green dream itself betrayed them, splintering the council into harsh voices while precious daylight bleeds away.",
                        "next": "b3_a09_e13",
                    },
                    {
                        "text": "Studying the imperial cipher stamped on the ledger's spine, Stilgar recognizes Guild surveyor ink, realizing off-world spice speculators quietly subsidize Arrakis's ecological ruin.",
                        "next": "b3_a09_e14",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Lead the rebel sietches along the buried wind-scoured salt pans invisible to Alia's city watchtowers.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moving in broken sandwalk rhythm across chalk-white depressions, Stilgar's entire vanguard reaches the southern Temple avenues unseen before Alia's lookouts raise a single horn.",
                        "next": "b3_a09_e13",
                    },
                    {
                        "text": "Seepage from a ruptured imperial qanat turns the lower pan into treacherous mud, slowing the heavy water-carriers while a patrolling ornithopter banks inquisitively overhead.",
                        "next": "b3_a09_e14",
                    },
                    {
                        "text": "Halfway along the salt trench, you find fresh giant-strided bootprints heading straight toward Arrakeen—footprints far too deep and wide apart for any ordinary desert traveler.",
                        "next": "b3_a09_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e06",
        "title": "Irulan's Ledger in the Cloister",
        "prose": (
            "Far from the shouting plaza, rain-scented shadows cool the Keep's inner cloister where Princess Irulan kneels beside an olive-wood chest. "
            "Inside lie triplicate ridulian copies of Jessica's constitutional compact and secret lists of Qizarate officers loyal to old Atreides honor. "
            "Ten paces away, nine-year-old Ghanima sits motionless on a stone bench, her eyes flat behind self-induced hypnotic grief, clutching a woven scarf that once belonged to her brother Leto. "
            "Heavy priest-guard boots echo along the upper gallery."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Help Irulan smuggle the compact's witness copies to the Landsraad couriers before the gallery patrol sweeps down.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan slips the thin crystals into laundry-baskets bound for the spice-gate, her poised imperial bearing disarming the patrolling sergeant with one lifted eyebrow.",
                        "next": "b3_a09_e14",
                    },
                    {
                        "text": "A suspicious priest-corporal insists on probing the linen hampers with his pike-butt, forcing you to stage a loud protocol quarrel while Irulan palms the vital seal.",
                        "next": "b3_a09_e15",
                    },
                    {
                        "text": "Passing the chest's false bottom, you spot Irulan's private marginalia condemning her own Corrino cousins—evidence she now guards the Atreides twins more fiercely than her birth House.",
                        "next": "b3_a09_e16",
                    },
                ],
            },
            {
                "text": "Probe Ghanima's tranquil face gently to learn whether her hypnotic block hides a pre-arranged signal for Leto.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima's voice remains cool and sorrowful, yet her fingers trace three interlocking desert spirals on the bench—confirming a sealed lock awaits only the spoken key.",
                        "next": "b3_a09_e15",
                    },
                    {
                        "text": "Irulan steps swiftly between you and the child, warning in taut Bene Gesserit cadence that cracking Ghanima's trance early will expose her to Alia's Truthsayer scrutiny.",
                        "next": "b3_a09_e16",
                    },
                    {
                        "text": "As you speak Leto's name, Ghanima's grief rings impossibly crisp and rehearsed, revealing she locked away her own twin's survival so convincingly that even she believes him dead.",
                        "next": "b3_a09_e14",
                    },
                ],
            },
            {
                "text": "Use Bene Gesserit court tone to redirect the approaching Qizarate patrol toward the rioting northern square.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your crisp royal register snaps the patrol leader to automatic deference, sending twelve armed wardens trotting down the outer stair and leaving Irulan's cloister safely unsearched.",
                        "next": "b3_a09_e16",
                    },
                    {
                        "text": "The sergeant obeys grudgingly while leaving two silent initiates posted at the arch, boxing Irulan and Ghanima inside the courtyard until nightfall or rescue.",
                        "next": "b3_a09_e14",
                    },
                    {
                        "text": "Irulan watches the retreating patrol with sudden quiet dread, whispering that those same wardens marched from Alia's private chamber wearing Harkonnen knuckle-rings beneath their robes.",
                        "next": "b3_a09_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e07",
        "title": "The Boy Guide's Warning",
        "prose": (
            "Behind the shouting Great Square, cinnamon dust hangs thick inside a narrow spice-alley lined with shuttered mudbrick warehouses. "
            "Assan Tariq grips the blind Preacher's tattered robe with bruised knuckles, pleading in rapid Fremen cant to vanish before Alia's blade-men seal the exits. "
            "The eyeless prophet tilts his scarred face toward the distant Temple bells, inhaling dry wind like a man tasting old grief. "
            "At both ends of the lane, boots scrape cautiously over loose limestone grit."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Clear the eastern alley exit with swift desert footwork so the Preacher can return safely to the square.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Two temple trackers never finish drawing their knives before your elbow-checks lay them silent against the spice-sacks, letting Assan Tariq guide the old man back into daylight.",
                        "next": "b3_a09_e15",
                    },
                    {
                        "text": "A third watcher atop a mudbrick parapet looses a stun-dart that grazes your shoulder-cloth, forcing a brisk dash through tumbling dye-baskets before the lane clears.",
                        "next": "b3_a09_e16",
                    },
                    {
                        "text": "Walking beside you without stumbling once over fallen crates, the blind Preacher murmurs the exact number of steps to the archway—betraying a memory-sight far deeper than blindness.",
                        "next": "b3_a09_e09",
                    },
                ],
            },
            {
                "text": "Ask the Preacher straight out why Muad'Dib returned to Arrakeen if he rejected the Golden Path in the erg.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "His weathered jaw tightens as he answers softly that a father who fled the monster's skin must still return to pull a sister back from Abomination's cliff.",
                        "next": "b3_a09_e16",
                    },
                    {
                        "text": "Assan Tariq snaps angrily that the Preacher is no dead Emperor and drags his master down a cross-lane while the old man laughs bitterly into his scarred beard.",
                        "next": "b3_a09_e09",
                    },
                    {
                        "text": "In the quiet pause after his reply, you realize the Preacher expects to die on Alia's steps today—and intends his murder to shatter the Qizarate spell forever.",
                        "next": "b3_a09_e15",
                    },
                ],
            },
            {
                "text": "Bribe the Jacurutu watchers shadowing Assan Tariq with coded news that Stilgar's banners already ring the Temple.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The concealed Cast Out handlers melt rapidly into the awning shadows, unwilling to risk Jacurutu's secret water-hoards in an open pitched war with Stilgar's united sietches.",
                        "next": "b3_a09_e09",
                    },
                    {
                        "text": "A suspicious desert handler demands your water-rings as surety, sparking a tense standoff until riot shouts from the Great Square scatter the alley crowd.",
                        "next": "b3_a09_e15",
                    },
                    {
                        "text": "Watching the boy's sudden relief when the Cast Out watchers vanish, you grasp that Assan Tariq was half-guide and half-jailer—and now chooses loyalty to the blind prophet alone.",
                        "next": "b3_a09_e16",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Align your oracle-sight with the blind man's scarred path to map the Temple assassins' blind intervals.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Two prescient webs lock like desert stars, illuminating a quiet ninety-second gap in Alia's rooftop cordon through which you shepherd both prophet and boy unscathed.",
                        "next": "b3_a09_e15",
                    },
                    {
                        "text": "Double prescience creates a violent shimmering feedback that twists both visions into blinding white static, leaving you staggering briefly against warm mudbrick while hoofbeats near.",
                        "next": "b3_a09_e16",
                    },
                    {
                        "text": "Through the overlapping futures you catch one devastating certainty: the Preacher sees the exact knife waiting on the bronze steps and walks toward it deliberately.",
                        "next": "b3_a09_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e08",
        "title": "Farad'n Reads the Compact",
        "prose": (
            "Inside an austere limestone transit hall flanking Arrakeen's curtain wall, Prince Farad'n unrolls Lady Jessica's constitutional compact across an inlaid map table. "
            "Sunlight falls through narrow dust-slits onto clauses limiting imperial decree, disbanding the Qizarate inquisition, and binding House Corrino's heir to Ghanima under Bene Gesserit witness. "
            "Distant yells from the Great Square rattle the tall shutters. "
            "Jessica watches Farad'n's steady hands in silence, gauging whether months of prana-bindu discipline forged a partner or a rival."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Strengthen the compact's Fremen autonomy clauses so Stilgar's rebel Naibs can sign without kneeling to Corrino.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n trims three feudal Corrino prerogatives with swift, unhesitating ink strokes, proving his Salusa Secundus studies taught him that desert loyalty cannot be bought by decrees.",
                        "next": "b3_a09_e16",
                    },
                    {
                        "text": "Jessica cautions that stripping too much Landsraad authority will alarm the Great Houses in orbit, prompting a crisp three-way debate while riot smoke drifts past the sill.",
                        "next": "b3_a09_e09",
                    },
                    {
                        "text": "Observing Farad'n's calm detachment while surrendering ancestral powers, you realize he already treats the Lion Throne as a fading relic rather than his life's true calling.",
                        "next": "b3_a09_e10",
                    },
                ],
            },
            {
                "text": "Back Jessica's original Sisterhood wording to assure CHOAM and the Guild that legal continuity holds tonight.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear endorsement settles the Corrino aides at once; Farad'n affixes the Golden Lion signet beside Jessica's thumbprint and seals the treaty for the Temple procession.",
                        "next": "b3_a09_e09",
                    },
                    {
                        "text": "An Arrakeen guild-factor peeking from the vestibule grimaces at the Qizarate disbandment clause, slipping away hurriedly to warn Alia's treasurers before the ink dries.",
                        "next": "b3_a09_e10",
                    },
                    {
                        "text": "Jessica's grateful glance hides a razor edge: she knows every word of this compact buys Wallach IX another century of breeding leverage unless an unforeseen force overturns the board.",
                        "next": "b3_a09_e16",
                    },
                ],
            },
            {
                "text": "Warn Farad'n bluntly that Ghanima wears a hidden crysknife and vows vengeance for her brother's murder.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n absorbs the warning without flinching, replying calmly that he banished his own mother Wensicia for the Laza tigers and will face Ghanima's blade with open palms.",
                        "next": "b3_a09_e10",
                    },
                    {
                        "text": "His Sardaukar guard-captain immediately demands double armor beneath the prince's tunic, clashing loudly with Jessica's insistence that Farad'n enter the Temple visibly unarmed.",
                        "next": "b3_a09_e16",
                    },
                    {
                        "text": "Princess Irulan's silent courier exchanges a sharp glance with Jessica, revealing both Bene Gesserit women already calculated that Farad'n's fearless honesty is the one weapon capable of disarming Ghanima.",
                        "next": "b3_a09_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e09",
        "title": "Cadence of the Dead Emperor",
        "prose": (
            "\"You built a bronze box around a dead god so no living desert wind could ever question your priests.\" "
            "—the Preacher before the Great Square. "
            "A startling hush ripples across four thousand throats as the blind prophet raises both palms toward Alia's gilded balcony. "
            "Every syllable falls in Paul Muad'Dib's exact clipped baritone—the cadence that once broke Sardaukar shields at the Arrakeen plain. "
            "Old Fedaykin drop to one knee weeping while panicked Qizarate captains shout contradictory orders from the bronze steps."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Echo the Preacher's desert challenge aloud so Qizarate soldiers hear the heresy unmasked as Atreides truth.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Whole ranks of temple auxiliaries lower their halberds in stunned recognition, refusing to lift steel against a voice carrying the unmistakable stamp of Sietch Tabr.",
                        "next": "b3_a09_e17",
                    },
                    {
                        "text": "Fanatical off-world priests rush forward swinging brass censers to beat back the kneeling veterans, turning awe into a swirling cloud of burning spice-smoke and cries.",
                        "next": "b3_a09_e18",
                    },
                    {
                        "text": "Hearing your voice harmonize with the blind man's cadence, Stilgar's watching scouts grow deathly quiet—wondering whether Paul truly lives or another Atreides oracle now takes his mantle.",
                        "next": "b3_a09_e19",
                    },
                ],
            },
            {
                "text": "Move quietly to the base of the plinth to shield Assan Tariq and the Preacher from fanatical stone-throwers.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your poised stance intercepts two jagged chunks of sandstone cleanly out of midair, shaming the zealots in the front rows into sullen silence while the sermon finishes.",
                        "next": "b3_a09_e18",
                    },
                    {
                        "text": "A wedge of Temple guards mistakes your rush to the plinth for an assassination lunge, slamming shields against your flank before Fremen bystanders pull them off.",
                        "next": "b3_a09_e19",
                    },
                    {
                        "text": "Close beside his shoulder, you hear the Preacher whisper Chani's name once beneath his breath, proving how much human ache still survives inside the scarred myth.",
                        "next": "b3_a09_e17",
                    },
                ],
            },
            {
                "text": "Watch Alia's upper gallery instead of the plinth to read which Qizarate faction breaks obedience first.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cool scan catches three senior temple commanders exchanging covert hand-signals behind Alia's back, quietly sliding bolt-locks open along the side colonnade for Farad'n's arrival.",
                        "next": "b3_a09_e19",
                    },
                    {
                        "text": "Looking upward costs you your footing in the surging crowd; a panicked pilgrim crashes into your ribs, bruising your breath before you regain the marble steps.",
                        "next": "b3_a09_e17",
                    },
                    {
                        "text": "Alia's own knuckles release the gilded rail in sudden tremor—not from anger, you realize, but from a trapped sister's desperate longing to hear her brother forgive her.",
                        "next": "b3_a09_e18",
                    },
                ],
            },
            {
                "text": "[VOICE] Layer a commanding imperial stillness over the Great Square so every rioter freezes before blood spills.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "One resonant downward syllable drops across the flagstones like desert nightfall; raised clubs dip to trembling sides, clearing a wide silent lane straight toward the bronze doors.",
                        "next": "b3_a09_e17",
                    },
                    {
                        "text": "Alia answers from the balcony with a harsh competing Voice of her own, clashing frequencies across the plaza until glass lanterns shatter along the arcade eaves.",
                        "next": "b3_a09_e18",
                    },
                    {
                        "text": "As the crowd bows involuntarily to your vocal mastery, the Preacher shakes his blind head in bitter sorrow—reminding you how easily compulsion breeds a fresh tyranny.",
                        "next": "b3_a09_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e10",
        "title": "Priest-Guard Phalanx at the Fountain",
        "prose": (
            "Crimson-cloaked Qizarate regulars lock brass-rimmed shields across the Great Square's central water-basin, driving rioters back beneath a forest of ceremonial hooked halberds. "
            "Shattered tiles crunch beneath armored sandals while red-tinted runoff sloshes over the dry marble rim. "
            "Behind the phalanx, Alia's ambitious temple-captains bark orders to clear the entire forecourt before Farad'n's diplomatic train reaches the bronze portals. "
            "At the edge of the melee, unarmed townswomen scramble over overturned spice-carts with no open lane behind them."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Step into the gap between the brass shields and the trapped townsfolk to force a clean retreat corridor.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shifting aside two halberd shafts with effortless prana-bindu economy, you hold the fountain step open until every trapped family slips safely down the shaded bazaar lane.",
                        "next": "b3_a09_e18",
                    },
                    {
                        "text": "A zealous priest-captain drives the butt of his pike into your collarbone, forcing a sharp clinch in ankle-deep fountain water before desert bystanders drag him back.",
                        "next": "b3_a09_e19",
                    },
                    {
                        "text": "Checking the disarmed captain's silver gorget, you recognize a former Sardaukar drill-stamp underneath the Qizarate hawk—evidence Alia has been buying off-world mercenaries to replace desert troops.",
                        "next": "b3_a09_e20",
                    },
                ],
            },
            {
                "text": "Call out the names of Tabr-born soldiers hidden inside the Qizarate ranks to shame them into breaking line.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Four blue-eyed guardsmen flinch at their sietch fathers' names, dropping their bronze shields with a loud clatter that opens a bloodless breach straight through the phalanx.",
                        "next": "b3_a09_e19",
                    },
                    {
                        "text": "Off-world officers shout over your words, cuffing the wavering Fremen recruits backward while tightening the remaining ranks into an angrier, tighter iron hedge.",
                        "next": "b3_a09_e20",
                    },
                    {
                        "text": "One desert guardsman mutters a half-heard blessing as he retreats, slipping you Princess Irulan's brass passkey to the upper ambassadorial stair without breaking stride.",
                        "next": "b3_a09_e18",
                    },
                ],
            },
            {
                "text": "Direct the crowd's stones toward the fountain's bronze sluice-valves to flood the pavement and halt armored footing.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A burst of slick basin water sheets across the tilted sandstone, sending heavy-booted temple regulars skidding harmlessly while nimble desert rioters scatter out of reach.",
                        "next": "b3_a09_e20",
                    },
                    {
                        "text": "Old Fremen veterans hiss in disgust at the deliberate waste of water, turning cold eyes upon you even as the priest-guard phalanx stumbles back toward the steps.",
                        "next": "b3_a09_e18",
                    },
                    {
                        "text": "Seeing the wasted water evaporate in steam off hot stone, you feel a bleak echo of the greening crisis—how easily Arrakeen forgets what every drop once cost in blood.",
                        "next": "b3_a09_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Blink through the phalanx's strike cadence to disarm three temple officers before a single blade lands.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Moving faster than the eye tracks in hot glare, you tap three nerve-knots in two breaths; three halberds clatter onto wet tile and the entire shield-wall dissolves in shock.",
                        "next": "b3_a09_e18",
                    },
                    {
                        "text": "A hidden maula-dart grazes your sleeve mid-turn, forcing you to roll clear over a shattered spice-cart while Qizarate bugles scream reinforcements from the inner doors.",
                        "next": "b3_a09_e19",
                    },
                    {
                        "text": "Staring at the bloodless precision of your nerve-strikes, Alia's shaken guards whisper that the Weirding Way itself has turned against the Regency—a rumor swifter than any sword.",
                        "next": "b3_a09_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e11",
        "title": "Jessica's Envoy at the North Postern",
        "prose": (
            "Beneath a pale olive banner bearing the Atreides hawk quartered beside the Bene Gesserit crest, Lady Jessica's advance envoy reaches Arrakeen's northern postern arch. "
            "Farad'n's gray-cloaked aides stand motionless behind her while riot thunder rumbles two blocks south. "
            "In the gatehouse slit, Alia's nervous portcullis captain rests sweaty fingers on the iron release-chain, torn between standing orders to detain the Reverend Mother and terror of sparking a Corrino war."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Step beneath the archway to vouch personally for Jessica's peaceful mission under ancient Fremen guest-right.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invoking the sacred law of water-and-salt steadies the gate-captain's desert conscience; heavy winches creak upward and Jessica's modest column glides smoothly inside the shade.",
                        "next": "b3_a09_e19",
                    },
                    {
                        "text": "A fanatical Qizarate scribe shrieks that guest-right died with Muad'Dib, sparking a sharp tussle over the winch chain until Farad'n's calm herald halts the fray.",
                        "next": "b3_a09_e20",
                    },
                    {
                        "text": "Passing your shoulder beneath the stone vault, Jessica murmurs that invoking desert custom bought peace for an hour—yet binds Farad'n to Fremen judgment he may not survive.",
                        "next": "b3_a09_e21",
                    },
                ],
            },
            {
                "text": "Cite the Great Convention's diplomatic immunity and remind the captain that Stilgar's troops hold the outer walls.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold arithmetic overrides priesthood fervor; realizing no relief column can save his garrison from Stilgar, the captain bows stiffly and yields the postern keys.",
                        "next": "b3_a09_e20",
                    },
                    {
                        "text": "The insulted officer insists on searching every diplomatic chest for hidden blades, dragging out an agonizing delay while smoke climbs higher above the Great Square.",
                        "next": "b3_a09_e21",
                    },
                    {
                        "text": "Inside the inspected trunk lies not steel, you notice, but a single blue Caladan shawl—Jessica's quiet reminder to Alia of the home they both lost before the spice changed them.",
                        "next": "b3_a09_e19",
                    },
                ],
            },
            {
                "text": "Signal Stilgar's concealed rooftop spotters to drop smoke-pots behind the gatehouse if the iron bars descend.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Catching the flint-glint of Fremen blades along the parapets above him, the gate-captain wisely steps back from the chain and lets the constitutional party pass untouched.",
                        "next": "b3_a09_e21",
                    },
                    {
                        "text": "An overeager spotter releases his acrid smudge-pot prematurely, enveloping Jessica's robes in stinging gray haze and forcing Farad'n's aides to cover their eyes as guards shout alarm.",
                        "next": "b3_a09_e19",
                    },
                    {
                        "text": "Jessica's sharp sideways glance tells you she spotted your hidden signal to Stilgar's roofs immediately, filing away how quickly desert warcraft shadows her diplomatic olive branch.",
                        "next": "b3_a09_e20",
                    },
                ],
            },
            {
                "text": "[VOICE] Lock onto the gate-captain's trembling timbre and command his hand off the release-chain without raising pitch.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three measured words in velvet pitch uncurl his clenched fingers as if by his own will; the iron grate stays raised and Jessica's compact enters Arrakeen unopposed.",
                        "next": "b3_a09_e19",
                    },
                    {
                        "text": "A deafened acolyte beside the winch misses the vocal cue and yanks the lever halfway down before the stunned captain himself slams his shoulder into the gear to stop it.",
                        "next": "b3_a09_e20",
                    },
                    {
                        "text": "Farad'n studies your quiet feat with sudden intense fascination—a prince newly trained in prana-bindu recognizing firsthand how effortlessly Bene Gesserit craft bends mortal thrones.",
                        "next": "b3_a09_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e12",
        "title": "Sietch Banners on the Aqueduct",
        "prose": (
            "High along the sandstone lip of Arrakeen's grand open qanat, rebel Naibs unfurl tattered desert banners stitched with crescent dunes and bare crysknives. "
            "Below them, green imperial canal water rushes straight toward Alia's Temple cisterns and terraced gardens. "
            "Two Tabr warriors kneel beside the bronze flood-gates holding weighted desert thumpers and stone wedges, ready to shatter the stonework and bleed the Regency dry if Qizarate guards open fire on the Great Square."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Hold the flood-gates as a silent threat only, reminding the Naibs that spilling water breaks desert law.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar nods grimly in agreement; the Naibs wedge the levers half-cocked without breaching the channel, hanging terror over Alia's priests without wasting a single liter of moisture.",
                        "next": "b3_a09_e20",
                    },
                    {
                        "text": "A bitter desert elder whose sietch wells failed calls your restraint city-born softness, striking the stone parapet until Stilgar's stern stare brings him back into line.",
                        "next": "b3_a09_e21",
                    },
                    {
                        "text": "Gazing into the bright green canal water beneath your boots, you see tiny iridescent flecks along the mortar—wild sandtrout already probing the aqueduct's joints in secret.",
                        "next": "b3_a09_e22",
                    },
                ],
            },
            {
                "text": "Divert the Temple's private garden spillway into the dry poor-quarters so Alia's priesthood loses its water monopoly.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cool streams rush down the neglected lower sluices into parched tenement basins, winning roaring cheers from Arrakeen's outer districts while Alia's ornate fountains sputter dry.",
                        "next": "b3_a09_e21",
                    },
                    {
                        "text": "The sudden pressure drop trips automated pressure-alarms inside the Keep, alerting Alia's engineers that rebel Fremen now stand directly above the Temple's northern wall.",
                        "next": "b3_a09_e22",
                    },
                    {
                        "text": "Watching Qizarate water-bailiffs abandon their ledgers to run after the diverted stream reveals how completely the Regency's sacred authority rested on metered faucets rather than faith.",
                        "next": "b3_a09_e20",
                    },
                ],
            },
            {
                "text": "Order the banners struck and move the Naibs down to the bronze doors before Alia trains lasguns on the rim.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your swift warning clears the exposed stone ridge moments before a Temple lookout sweeps the parapet with rangefinders, preserving Stilgar's veteran leaders for the square below.",
                        "next": "b3_a09_e22",
                    },
                    {
                        "text": "Proud desert fighters bristle at retreating off high ground, slowing the descent down the maintenance ladders while Qizarate archers claim the neighboring watch-spire.",
                        "next": "b3_a09_e20",
                    },
                    {
                        "text": "Descending through the damp aqueduct culvert, you find fresh tool-marks where someone already pried loose key mortar blocks from inside—far too clean for ordinary saboteurs.",
                        "next": "b3_a09_e21",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Strike a slow Shai-Hulud cadence on the hollow canal bronze so the acoustic pulse echoes through Alia's vault.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The rhythmic thumper-beat travels cleanly along the water-filled stone ducts straight into the Keep's foundation, filling Qizarate corridors with primal dread of the waking desert.",
                        "next": "b3_a09_e20",
                    },
                    {
                        "text": "Vibrations crack an aging clay seal along the rim, drenching your knees in icy runoff and forcing Stilgar's fighters to leap clear of the slick stone ledge.",
                        "next": "b3_a09_e21",
                    },
                    {
                        "text": "From miles beyond the palm-belts, a faint resonant tremor answers your cadence across the bedrock—proof that at least one old Maker still hears the call beneath the shrinking erg.",
                        "next": "b3_a09_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e13",
        "title": "The Baron's Whisper in the Audience Hall",
        "prose": (
            "\"Abomination never announces itself with horns; it arrives wearing the neat arithmetic of necessary cruelty.\" "
            "—from the Private Analyses of Lady Jessica. "
            "Behind sealed plaz-and-ebony doors, St. Alia paces before a golden chalice and the wedding contract drafted for Farad'n and Ghanima. "
            "Incense from the Qizarate braziers hangs cloying and thick while riot shouts thrum faintly through the bronze doors below. "
            "Baron Vladimir Harkonnen's ghostly purr coils behind her ribs, urging her to welcome the Corrino prince with smiling lips and chaumurky in the wine."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Upset the poisoned chalice openly and demand Alia face Jessica and Farad'n with honest Imperial steel.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Spiced wine hisses across the dark basalt floor, releasing the bitter almond reek of chaumurky while Alia stares down at the puddle in sudden trembling horror at herself.",
                        "next": "b3_a09_e21",
                    },
                    {
                        "text": "Alia's eyes narrow into Baron Harkonnen's cold gleam as she summons two temple wardens to drag you from the dais, swearing the Corrino upstart will drink anyway.",
                        "next": "b3_a09_e22",
                    },
                    {
                        "text": "Even as the spilt poison stains the marble grout, a trembling cupbearer slips away toward the side gallery to carry warning straight to Princess Irulan's private apartments.",
                        "next": "b3_a09_e23",
                    },
                ],
            },
            {
                "text": "Play along with the Baron's cynicism to learn which Qizarate high priests know about the wedding trap.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Flattered by your cool tactical tone, the Baron-voice inside Alia boasts three key names—giving you the exact cabal controlling the Temple's inner bars and wine-cellars.",
                        "next": "b3_a09_e22",
                    },
                    {
                        "text": "Alia's Bene Gesserit perceptiveness detects the slightest discord in your pulse, leaving her snarling that spies multiply like sand-fleas inside her own sacred sanctuary.",
                        "next": "b3_a09_e23",
                    },
                    {
                        "text": "Listening to the Baron's relish over Farad'n's ruin, you hear something uglier beneath his greed: he hopes to ruin Arrakis itself just to spite Paul Muad'Dib's memory.",
                        "next": "b3_a09_e21",
                    },
                ],
            },
            {
                "text": "Invoke the Bene Gesserit Trial of Abomination quietly and offer Alia safe exile to the deep desert.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A desolate stillness claims the hall as Alia whispers that no desert walk can outrun the voices inside her skull, yet she unbolts the inner gallery door to admit her mother.",
                        "next": "b3_a09_e23",
                    },
                    {
                        "text": "The word Abomination sends Alia spinning in blinding fury; her golden robe flares as she screams for the Temple bell to toll the interdict across all Arrakeen.",
                        "next": "b3_a09_e21",
                    },
                    {
                        "text": "In the split second before pride closes over her face again, you catch Alia glancing toward the tall balcony window—weighing the sheer drop against endless possession.",
                        "next": "b3_a09_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e14",
        "title": "Ghanima's Razor Behind Silk",
        "prose": (
            "Inside the pale alabaster bedchamber overlooking the Temple forecourt, Princess Irulan fastens pearl clasps along nine-year-old Ghanima's ceremonial bridal mantle. "
            "Through the shuttered louvers floats the dull roar of rebel sietches gathering around the bronze doors. "
            "Beneath the ivory silk, Ghanima slides an unfixed milk-white crysknife cleanly against her ribs, her voice chillingly flat under self-hypnosis as she murmurs that Prince Farad'n will pay in blood for Leto's empty desert cloak."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Leave Ghanima's hidden crysknife untouched while urging Irulan to position loyal Fremen maids beside the wedding dais.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan accepts the grim desert precaution without argument, arranging three silent Tabr attendants along the bridal aisle so Alia's priests cannot isolate the child at the altar.",
                        "next": "b3_a09_e22",
                    },
                    {
                        "text": "Ghanima flashes a cold ancestral smile far older than her nine years, warning that any maid who grabs her wrist when Farad'n steps near will lose three fingers.",
                        "next": "b3_a09_e23",
                    },
                    {
                        "text": "Watching Irulan smooth silk over the blade-ridge, you sense how deeply the former Empress fears that killing Farad'n will doom the last constitutional bridge left standing.",
                        "next": "b3_a09_e24",
                    },
                ],
            },
            {
                "text": "Convince Ghanima to hear Farad'n's proof of Wensicia's banishment before her knife leaves its sheath.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your steady cadence cuts through the brittle edge of her grief; Ghanima agrees to judge Farad'n's voice first by Bene Gesserit Truthsense before striking for her brother.",
                        "next": "b3_a09_e23",
                    },
                    {
                        "text": "Ghanima stiffens defensively, insisting that a Corrino prince who wears Jessica's discipline is doubly dangerous and reciting the blood-oath of kanly under her breath.",
                        "next": "b3_a09_e24",
                    },
                    {
                        "text": "As you speak of justice rather than vengeance, Ghanima blinks twice in faint confusion—the hypnotic wall around her hidden knowledge of Leto quivering for half a heartbeat.",
                        "next": "b3_a09_e22",
                    },
                ],
            },
            {
                "text": "Ask Irulan quietly whether Alia has placed Truthsayers inside the dressing room to catch any slip of Ghanima's trance.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan discreetly points a silver hairpin toward a hollowed vent lattice above the mirror, letting you speak neutral decoy lines that feed Alia's listeners useless certainty.",
                        "next": "b3_a09_e24",
                    },
                    {
                        "text": "A soft scrape behind the plaster reveals the listener heard your blunt question anyway, forcing Irulan to dismiss the dressing chamber hurriedly toward the marble corridor.",
                        "next": "b3_a09_e22",
                    },
                    {
                        "text": "Checking the louver dust before leaving, you realize the eavesdropper wasn't wearing Qizarate sandals at all—it was one of Lady Jessica's covert Sisterhood scouts watching over her granddaughter.",
                        "next": "b3_a09_e23",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Peer across the taut thread binding Ghanima's hidden crysknife to the exact moment the bronze doors break.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Golden haze reveals the blade staying sheathed at the crucial breath—not because Ghanima forgives Corrino, but because a living voice cries Secher Nbiw across shattered bronze.",
                        "next": "b3_a09_e22",
                    },
                    {
                        "text": "The twin bond snaps back against your oracle-sight like hot copper wire, blurring the throne room into jagged red fragments where every sword seems aimed at once.",
                        "next": "b3_a09_e23",
                    },
                    {
                        "text": "Even through the fragmented vision you glimpse an astonishing irony: Farad'n will never share Ghanima's crown, yet his bloodline will carry her secret rebellion three millennia onward.",
                        "next": "b3_a09_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e15",
        "title": "Guild Couriers in the Spice Fog",
        "prose": (
            "Inside the cool vaulted colonnade flanking Arrakeen's CHOAM bullion exchange, orange melange vapor curls lazily from a Spacing Guild factor's breather-tube. "
            "Two Landsraad observers and a hooded Tleilaxu broker peer through narrow grillwork at the riot sweeping the Great Square below. "
            "Between them rests a ciphered space-fold dispatch ready for the Heighliners in orbit—weighing whether to back Jessica's constitutional compact or declare Arrakis under emergency Guild embargo."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Assure the Guild factor that Jessica's compact preserves stable melange quotas far better than Alia's crumbling priesthood.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Guild factor's pale lids narrow in satisfied calculation, holding back the embargo signal so Farad'n's procession reaches the bronze doors under intact orbital truce.",
                        "next": "b3_a09_e23",
                    },
                    {
                        "text": "The Tleilaxu broker laughs dryly into his sleeve, reminding the Landsraad envoys that Bene Gesserit treaties rarely keep desert fanatics from burning spice silos in rebellion.",
                        "next": "b3_a09_e24",
                    },
                    {
                        "text": "Watching the factor hesitate over his transmitter stylus, you realize the Navigators in orbit already see an impenetrable blind wall ahead on Arrakis—and are terrified of what approaches.",
                        "next": "b3_a09_e17",
                    },
                ],
            },
            {
                "text": "Warn the off-world brokers bluntly that the greening of Arrakis is killing the worms unless desert law returns.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dead silence falls across the bullion alcove as the Guild representative drops his stylus, realizing Stilgar's rebel sietches may be the last barrier against melange extinction.",
                        "next": "b3_a09_e24",
                    },
                    {
                        "text": "Both Landsraad observers dismiss your desert prophecy as Fremen extortion, rushing to encrypt an emergency appeal for Imperial blockade cruisers above the polar sink.",
                        "next": "b3_a09_e17",
                    },
                    {
                        "text": "The hooded Tleilaxu broker alone does not pale at the thought of dying sandworms—quietly confirming their covert axolotl tanks already hunt synthetic spice substitutes in secret.",
                        "next": "b3_a09_e23",
                    },
                ],
            },
            {
                "text": "Seize the ciphered dispatch strip before it reaches the orbital relay so no off-world fleet intervenes tonight.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Snatching the ridulian crystal cleanly off the brass stand leaves the startled factors speechless while Arrakeen's destiny stays locked exclusively in desert and Atreides hands.",
                        "next": "b3_a09_e17",
                    },
                    {
                        "text": "Guild bodyguards raise shock-prods around the archway, turning the quiet alcove into a crackling skirmish until rioters surging past the colonnade scatter their line.",
                        "next": "b3_a09_e23",
                    },
                    {
                        "text": "Scanning the intercepted dispatch code outside in the sunlight, you find Princess Irulan's secret counter-signature buried inside—proof she had already tried to stall the Guild from within.",
                        "next": "b3_a09_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e16",
        "title": "The Iron Circle Around the Steps",
        "prose": (
            "By late afternoon, amber dust gilds the eaves of Arrakeen while Naib Stilgar's rebel sietches finish sealing every avenue feeding the Great Square. "
            "No war-drums sound; instead, three thousand stillsuit-clad Fremen stand shoulder to shoulder in a vast silent crescent ringing Alia's monumental bronze Temple doors. "
            "Every right hand rests lightly on an unsheathed milky crysknife. "
            "Caught inside that living wall of desert discipline, the Qizarate garrison along the top stair looks suddenly small and gilded like painted clay."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Walk the inner perimeter beside Stilgar to open a disciplined honor lane for Jessica and Farad'n's approach.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "At Stilgar's quiet palm-sweep, veteran fighters from seven sietches step back two exact paces, carving a stark sunlit avenue straight from the city gate to the bronze threshold.",
                        "next": "b3_a09_e24",
                    },
                    {
                        "text": "A wild-eyed band of young desert zealots refuses to yield ground for a Corrino prince until Stilgar steps nose-to-nose with their chief and stares him into obedience.",
                        "next": "b3_a09_e17",
                    },
                    {
                        "text": "Walking beside the aging Naib, you feel the weight of Duncan Idaho's sacrifice in every stiff line of Stilgar's shoulders—a loyal man forced at last to judge his own faith.",
                        "next": "b3_a09_e18",
                    },
                ],
            },
            {
                "text": "Call out to the wavering Qizarate guards on the granite stair offering full water-amnesty if they drop arms.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nearly half the outer stair-guard unbuckle their crimson sword-belts and walk slowly down into Stilgar's mercy, leaving Alia's remaining fanatics huddled behind the closing bronze leaves.",
                        "next": "b3_a09_e17",
                    },
                    {
                        "text": "A Temple arch-priest shrieks anathema from the upper arch and looses a burst of warning darts, hardening the rebel ring into low crouching readiness across the entire square.",
                        "next": "b3_a09_e18",
                    },
                    {
                        "text": "Among the defecting guards, one gray-bearded sergeant whispers that Alia has sealed every rear exit from the Keep—meaning she intends either absolute victory or mutual ruin.",
                        "next": "b3_a09_e24",
                    },
                ],
            },
            {
                "text": "Inspect the massive bronze Temple doors from forty paces to judge how deeply their iron inner bars are seated.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Studying the heavy twin bronze leaves reveals massive counterweighted plasteel bolts inside—no ordinary battering ram can break them without a siege or an inhuman hand.",
                        "next": "b3_a09_e18",
                    },
                    {
                        "text": "Stepping too close to the bare granite apron draws three nervous maula-aims from the upper slit windows, forcing a swift duck behind a carved hawk plinth.",
                        "next": "b3_a09_e24",
                    },
                    {
                        "text": "Even as you calculate the door's sheer tensile strength, a chill brushes your spine at the shadow-line on the terrace wall—as if someone far stronger than iron already watches the hinges.",
                        "next": "b3_a09_e17",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Spread the silent sietch water-hum through the encircled ranks so three thousand fighters breathe as one desert troop.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A low resonant murmur rises from three thousand stillsuit collars like wind across singing sand, extinguishing mob chaos and turning the Great Square into an unbreakable desert tribunal.",
                        "next": "b3_a09_e24",
                    },
                    {
                        "text": "City-born rioters unused to deep-desert breath discipline break cadence along the eastern fountain, briefly exposing a ragged seam that Qizarate spotters rush to target.",
                        "next": "b3_a09_e17",
                    },
                    {
                        "text": "Inside the synchronized desert silence, you hear something the crowd misses completely: a rapid, impossible stride crossing the upper roof terraces faster than any human runner alive.",
                        "next": "b3_a09_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e17",
        "title": "Farad'n Enters the Temple Forecourt",
        "prose": (
            "\"Constitutions do not conquer empires; they merely build a dry wall high enough to see the storm coming.\" "
            "—Harq al-Ada, Drafts of the Compact. "
            "Between twin walls of silent rebel Fremen, Prince Farad'n strides onto the sunlit Temple forecourt at Lady Jessica's left shoulder. "
            "Twelve bare-headed Sardaukar march six paces behind with empty holsters, while Farad'n carries the ivory compact cylinder openly across both palms. "
            "Above them, Alia's bronze doors loom sealed and glittering like furnace plates in the lowering sun."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Read the compact's opening clauses aloud before both Fremen and priests to force Alia to answer in daylight.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every clear phrase limiting Regency tyranny rings across the packed square; murmurs of fierce approval roll through the sietch ranks until Alia's herald dare not ignore the summons.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Qizarate trumpets blare harshly from the upper colonnade to drown out the constitutional terms, driving Stilgar's nearest Naibs two angry paces closer to the bronze steps.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "Listening to your own voice echo back from the bronze, you catch Jessica's flicker of quiet regret—recognizing how fragile legal parchment feels when tested against prophetic fire.",
                        "next": "b3_a06_e01",
                    },
                ],
            },
            {
                "text": "Step forward to pledge Stilgar's witness beside Jessica's seal, uniting desert law with the Salusa Secundus compact.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar touches the ivory cylinder with his calloused thumb in full view of the square, sealing an unprecedented truce between ancient Fremen honor and Corrino restraint.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "One grizzled Sardaukar veteran flinches at the sight of Fremen crysknives so near his prince, briefly breaking the solemn stillness until Farad'n's crisp glare stills him.",
                        "next": "b3_a06_e01",
                    },
                    {
                        "text": "Farad'n murmurs in low Bene Gesserit cipher that he already knows his mother's crimes poisoned Corrino honor—and welcomes Fremen scrutiny over his own house.",
                        "next": "b3_a11_e01",
                    },
                ],
            },
            {
                "text": "Draw Jessica aside for five seconds to demand what contingency she prepared if Alia refuses the compact entirely.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica replies without blinking that her contingency stands fifty paces to the left—both the blind Preacher's living voice and the hidden corridors Princess Irulan unbolted inside.",
                        "next": "b3_a06_e01",
                    },
                    {
                        "text": "Pausing on the exposed forecourt gives Alia's rooftop spotters a clear count of Farad'n's minimal guard, prompting sharp metallic clicks along the high embrasures.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Beneath Jessica's iron Sisterhood poise, you read a mother's quiet devastation: she came back to Arrakis knowing she might have to condemn her own daughter to death.",
                        "next": "b3_a11_e02",
                    },
                ],
            },
            {
                "text": "[VOICE] Project Sisterhood command through the bronze seams to compel Alia's inner door-wardens to draw the upper bolts.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your tuned resonance slips cleanly beneath the heavy bronze sill; iron chains groan inside the vestibule as startled wardens crack the side wicket wide enough for Jessica and Farad'n.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Alia's own furious Voice slams back from inside the foyer, snapping the wardens out of compulsion and slamming the bronze wicket shut with a deafening gong-like boom.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "In the dying metallic ring of the doors, Farad'n glances sideways at Jessica—silently measuring the terrifying gulf between mortal statecraft and Atreides-Bene Gesserit power.",
                        "next": "b3_a06_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e18",
        "title": "Alia's Bell Tolls the Interdict",
        "prose": (
            "Three monstrous flat strokes roll out from the copper bell atop Alia's high spire, shaking dry mortar dust onto the packed shoulders of the Great Square. "
            "By Qizarate rite, the triple toll declares spiritual interdict over Arrakeen—marking every unblessed desert tribe and foreign envoy outside the bronze doors as heretics forfeit to the knife. "
            "Inside the upper slit-windows, temple wardens haul heavy locking beams across the portals while St. Alia's amplified voice denounces her own mother as a Corrino traitor."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Challenge Alia's interdict publicly under ancient Landsraad and Fremen law, demanding she face Truthsense before the Naibs.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even devout city pilgrims pause in uneasy murmurs; a true Saint of the Knife would never fear Truthsense, and Alia's silence behind bronze rings louder than any bell.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "Alia's speakers shriek back with Baron Harkonnen's sneering mockery, inciting a score of frenzied temple novices to hurl burning oil-lamps down from the parapet ledges.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "From a darkened upper lattice, Princess Irulan waves a single pale kerchief twice—signaling that Alia's desperate interdict just broke the last hesitation among palace moderates.",
                        "next": "b3_a06_e02",
                    },
                ],
            },
            {
                "text": "Steady the wavering city crowd before Qizarate superstition triggers a stampede into Stilgar's drawn blades.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Guiding frightened townsfolk down along the stone cistern rims prevents a bloody crush while Stilgar's disciplined desert ranks part cleanly to let noncombatants pass.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "Panic still claims the spice-market fringe, spilling overturned baskets and bruised pilgrims across Farad'n's flank until Sardaukar discipline locks a quiet shield around the envoys.",
                        "next": "b3_a06_e02",
                    },
                    {
                        "text": "As the bell's bronze overtone dies away, you notice half the city pilgrims turning their backs on the Temple spire and staring instead toward the ragged blind Preacher.",
                        "next": "b3_a11_e02",
                    },
                ],
            },
            {
                "text": "Send agile desert climbers up the water-spouts to jam the spire bell's clapper and silence the priesthood's signal.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Two barefoot Fedaykin scale the weathered sandstone fluting like dune-hawks, wedging a stillsuit coil beneath the massive bronze clapper so the fourth stroke dies in a dull thud.",
                        "next": "b3_a06_e02",
                    },
                    {
                        "text": "Temple archers spot the climbers halfway up the buttress, pinning them beneath stone gargoyles while sparks fly off the chiseled sandstone lip.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "When the copper bell cuts off mid-swing, a sudden chilling roar erupts from the crowd—not in fear of interdict, but in exhilarated certainty that Alia's spell is breaking.",
                        "next": "b3_a11_e03",
                    },
                ],
            },
            {
                "text": "[VOICE] Catch the bell's dying copper overtone in your chest and counter-pitch a calm command that shatters the mob panic.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Riding the spire's exact resonant frequency turns Alia's weapon inside out; terror drains out of four thousand faces as every eye snaps coldly back upon the sealed bronze doors.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "The raw acoustic strain rasps your throat bloody as Alia's tower amplifiers crackle in distorted feedback, leaving half the square pressing hands over ringing ears.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "Lady Jessica turns her hooded head sharply at the perfection of your harmonic counter-pitch—measuring for the first time how far Atreides Voice has outgrown Wallach IX.",
                        "next": "b3_a06_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e19",
        "title": "The Sand-Walker at the Outer Wall",
        "prose": (
            "Far above the shouting square on the sun-baked wind-trap terrace, a solitary slender figure crouches inside a tattered desert burnoose. "
            "Where dust slips across bare forearms, the skin shimmers with a faintly translucent, pleated silver sheen that breathes without sweat. "
            "Beneath the cowl, impossibly ancient blue-within-blue eyes scan Stilgar's banners, Jessica's olive standard, and the blind Preacher walking below. "
            "One small hand rests lightly against a sandstone crenellation, leaving crisp powdered indentations where fingers pressed solid stone."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Climb the wind-trap stair quietly to confirm whether young Leto survived Jacurutu wearing a living sandtrout hide.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Before your boot touches the upper landing, the burnoosed boy turns with terrible stillness and whispers that the bronze doors must wait until his father speaks his last truth.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "By the time you crest the heated limestone steps, only a faint swirl of cinnamon dust and two thumb-prints crushed deep into solid sandstone remain along the empty rim.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "Touching the warm powdered groove left in stone sends cold awe through your palms—realizing no constitutional compact on earth will contain what is stepping out of the desert.",
                        "next": "b3_a06_e03",
                    },
                ],
            },
            {
                "text": "Keep your eyes locked on the square below so neither Alia's spotters nor Jessica notice the terrace silhouette.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your deliberate restraint keeps every lookout's attention anchored on Farad'n's banners, allowing the shimmering desert figure to vanish unseen along the high aqueduct arches.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "A keen-eyed Sardaukar watchman still catches motion against the sun-glare and points upward, triggering nervous whispers through Farad'n's escort about desert demons on the roof.",
                        "next": "b3_a06_e03",
                    },
                    {
                        "text": "Looking back down at Stilgar's weathered face, you wonder how the old Naib will endure learning that the gentle boy he guarded has already begun shedding humanity.",
                        "next": "b3_a11_e03",
                    },
                ],
            },
            {
                "text": "Whisper word to Stilgar alone that the Demon of the Dunes who smashed the qanats now overlooks Arrakeen.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's hand freezes on his crysknife hilt as stark dread and fierce desert wonder battle across his face, prompting him to tighten his flank against any sudden surge.",
                        "next": "b3_a06_e03",
                    },
                    {
                        "text": "An eavesdropping Tabr runner overhears the forbidden rumor and spreads panicked murmurs through the nearest banner, rattling disciplined Fremen ranks right before the Temple stairs.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "Stilgar mutters an ancient Zensunni prayer beneath his mask, confessing he always feared the deep erg would answer Arrakeen's green canals with a vengeance beyond blades.",
                        "next": "b3_a11_e04",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the dry-sand scent and impossible stride across the terrace to call out the true name of the metamorphosis.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Recognizing the unmistakable ozone-and-cinnamon tang of living sandtrout, you breathe Secher Nbiw upward; the hooded figure inclines his head once in solemn kinship before leaping off the parapet.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "The sheer ecological hunger radiating from that living membrane briefly overwhelms your desert senses, making your own stillsuit feel brittle and dry as dead husk.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "Watching him drop forty feet onto flagstones without sound or bruise, you grasp at last why Paul fled the vision—this living bridge will demand three thousand years of solitude.",
                        "next": "b3_a06_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e20",
        "title": "Jessica Measures Her Daughter's Shadow",
        "prose": (
            "Through a narrow bronze wicket cracked open beneath the Temple portico, incense smoke drifts out into dry desert sunlight. "
            "Lady Jessica halts thirty paces from the marble threshold and fixes her emerald eyes directly upon St. Alia standing inside the dim vestibule. "
            "Not a word passes between mother and daughter for five scorching seconds, yet every twitch of Alia's lip, every arrogant tilt of her jaw, betrays old Baron Harkonnen peering hungrily through Atreides flesh. "
            "Behind Jessica, Farad'n waits with hand poised on the compact seal."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Stand beside Jessica as second witness and invite Alia to submit peacefully to Bene Gesserit scrutiny.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica draws quiet strength from your presence, speaking softly to the frightened girl still buried beneath the Baron until Alia lowers her raised hand from the guard-signal.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "Alia spits a crude Harkonnen curse across the incense haze, accusing Jessica of abandoning a pre-born child to run back to Caladan's safe green rains.",
                        "next": "b3_a11_e05",
                    },
                    {
                        "text": "Hearing that raw filial wound break through the Baron's theatrical snarl shakes Jessica visibly—confirming her own guilt still clouds the Sisterhood's cold verdict.",
                        "next": "b3_a06_e04",
                    },
                ],
            },
            {
                "text": "Step slightly ahead of Farad'n to screen him from any poisoned dart loosed through the shadowed vestibule.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your subtle shift intercepts the exact line of fire from a concealed temple pillar, forcing a hidden Qizarate sniper to ease his finger off the needle-trigger.",
                        "next": "b3_a11_e05",
                    },
                    {
                        "text": "Farad'n gently touches your elbow to step forward anyway, insisting a prince who hides behind Atreides shoulders will never command respect from Stilgar's rebel Naibs.",
                        "next": "b3_a06_e04",
                    },
                    {
                        "text": "Glancing from your protective posture to Alia's venomous smirk, you see the Baron savoring how thoroughly every faction now dances inside his darkened doorway.",
                        "next": "b3_a11_e04",
                    },
                ],
            },
            {
                "text": "Whisper to Jessica that the blind Preacher is already climbing the steps behind her to break the stalemate.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica's breath catches once before Sisterhood training locks her face in marble calm; she widens the lane intentionally so mother and son can converge on Alia's pride.",
                        "next": "b3_a06_e04",
                    },
                    {
                        "text": "Alia reads the micro-flicker of your lips across thirty paces and immediately barks at her wardens to heave the bronze wicket barred before the Preacher reaches the plinth.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "Seeing Jessica's sudden pallor at the mention of the blind prophet proves she already suspects the devastating truth of who walks beneath those tattered desert rags.",
                        "next": "b3_a11_e05",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the dark knot inside Alia's mind to read whether any lucid spark still reaches for salvation.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Through the spice-blue mist you witness a lone brilliant ember—Alia's true ego hoarding one final heartbeat of sovereignty for a high stone balcony above the square.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "The Baron's howling inner carnival batters back against your prescient reach, flooding your vision with screaming ancestral faces until Jessica's cool touch grounds your wrist.",
                        "next": "b3_a11_e05",
                    },
                    {
                        "text": "In that piercing instant you understand the bitter mercy ahead: Alia can no longer be cured by compact or love, only freed to choose how she ends the Baron's reign.",
                        "next": "b3_a06_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e21",
        "title": "Irulan Opens the Side Gallery",
        "prose": (
            "\"History rarely turns upon the grand portals; it slips through the oiled servant bolt while the brass horns are blowing.\" "
            "—Princess Irulan, Unsent Letter to Salusa Secundus. "
            "While Qizarate drums hammer behind the towering front portals, a narrow limestone door set beneath the Temple's ambassadorial gallery clicks softly ajar. "
            "Princess Irulan stands inside the cool shadow holding an unlit glowglobe and a silk-wrapped signal baton, beckoning Jessica's diplomatic escort toward the upper colonnade overlooking the throne hall—where Ghanima waits beside Alia's trembling priests."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Lead Jessica and Farad'n swiftly through Irulan's side gallery to secure Ghanima before Alia springs any trap.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's quiet familiarity with every alcove guides the party above the roaring foyer cleanly, placing Farad'n and Jessica within earshot of the throne dais before Alia notices.",
                        "next": "b3_a11_e05",
                    },
                    {
                        "text": "Two loyalist priest-guards patrolling the linen stair stumble into your vanguard, triggering a brief silent struggle of smothered throats and clattering bronze gorgets in the dark.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "Brushing past Irulan in the stairwell, you realize how completely the once-scheming Corrino princess has redeemed herself—risking execution purely to shield Chani's orphaned daughter.",
                        "next": "b3_a06_e05",
                    },
                ],
            },
            {
                "text": "Send two of Stilgar's silent Fremen scouts up the gallery first to verify Irulan isn't walking into Alia's ambush.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's barefoot scouts glide up the limestone treads like dune shadows and return with an all-clear hand-sign, earning a tight nod of respect from Irulan's poised eyes.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "Irulan bristles faintly at the lingering desert distrust, costing two tense minutes while temple horns bellow louder outside the front bronze doors.",
                        "next": "b3_a06_e05",
                    },
                    {
                        "text": "Returning from the upper landing, the lead Tabr scout reports finding a freshly overturned vial of chaumurky near the dais—proving someone inside already sabotaged Alia's wine.",
                        "next": "b3_a11_e05",
                    },
                ],
            },
            {
                "text": "Keep Farad'n in public view outside while slipping inside alone with Irulan to unlock the bronze doors from within.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan hands you the bronze counterweight wrench without hesitation, lighting your path through the dusty service ducts directly behind the great front portal's iron bars.",
                        "next": "b3_a06_e05",
                    },
                    {
                        "text": "Heavy Temple acolytes guarding the bolt-winch spot your lantern beam too soon, forcing a breathless retreat along the vaulted gallery arches while alarms echo below.",
                        "next": "b3_a11_e05",
                    },
                    {
                        "text": "Pausing beside the massive interior hinges, you hear Stilgar's crysknife rhythm vibrating straight through six inches of solid bronze—the whole desert knocking at Alia's door.",
                        "next": "b3_a11_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e22",
        "title": "Stilgar's Knife Against the Bronze",
        "prose": (
            "Mounting the broad sunlit steps alone, Naib Stilgar stops directly before the towering embossed bronze doors of Alia's Temple. "
            "Slowly he reverses his milk-white crysknife and strikes the butt three deliberate times against the polished metal. "
            "Behind him, three thousand rebel Fremen raise their hilts against stone, shield, and breastplate until the entire Great Square pulses with a slow, terrifying desert heartbeat that rattles dust down from the high arches. "
            "Inside the foyer, Qizarate chants stumble and break."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Stand shoulder to shoulder beside Stilgar and invoke the ancient Naib's Challenge for water-reckoning against Alia's Regency.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every sietch banner dips once in solemn witness; bound by the oldest law of Arrakis, no desert-born guard left inside the Temple can lift a blade against your joint summons.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "Off-world Qizarate priests scream blasphemy from the embrasures and drop hot sand-baskets down the stair, stinging Stilgar's brow without shifting his footing an inch.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "Beside your arm, Stilgar murmurs bitterly that he never dreamed the final tahaddi of his long life would be struck against Muad'Dib's own little sister.",
                        "next": "b3_a06_e06",
                    },
                ],
            },
            {
                "text": "Hold Stilgar's fighters at the first knock so Farad'n and Jessica have one last chance to settle matters bloodlessly.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar honors your raised hand, freezing three thousand blades in poised discipline while Jessica steps onto the middle landing to make her final appeal through the bronze.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "Restless rebels from the southern deep-desert sietches hiss against further court delays, pressing forward until Stilgar's own veterans lock arms to hold the line.",
                        "next": "b3_a06_e06",
                    },
                    {
                        "text": "In the taut hush after the knocking stops, you hear frantic scraping inside the doors—not men opening the bolts, you realize, but priests piling marble benches behind them.",
                        "next": "b3_a11_e06",
                    },
                ],
            },
            {
                "text": "Order desert sappers to pry the bronze hinge-pins loose quietly while the rhythmic knocking masks every metallic ring.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Under cover of the booming crysknife chorus, two Tabr mechanics work hardened wedges beneath the lower pivot pins until the massive right leaf groans a finger-width off plumb.",
                        "next": "b3_a06_e06",
                    },
                    {
                        "text": "A sharp steel snap rings out between knocks, alerting a temple slit-guard who pours scalding oil down the jamb and forces the sappers leaping clear.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "Examining the sheared wedge in the dust, Stilgar shakes his head grimly—these doors were cast to withstand planetary storm-winds, not human chisels.",
                        "next": "b3_a11_e07",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Sync the three-thousand-hilt knock into the exact harmonic tremor of a charging grandfather sandworm.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The synchronized seismic beat shakes lime dust from the bronze lintel and sends panicking Qizarate novices fleeing the inner foyer as though Shai-Hulud itself rammed the Temple.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "The violent stone vibration fractures an overhanging cornice lamp that crashes onto the steps beside Stilgar, forcing both of you to pivot smoothly clear of flying bronze shards.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "Standing flush against the vibrating metal, you feel a single calm answering knock from the terrace high above—a promise that stronger hands than yours are about to break these doors.",
                        "next": "b3_a06_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e23",
        "title": "The Preacher Steps Between the Blades",
        "prose": (
            "Parting the ring of raised crysknives without touching a single warrior, the blind Preacher mounts the blood-flecked granite stairs alone. "
            "Assan Tariq stays weeping at the bottom step as ordered. "
            "Tattered gray cloth whips around the prophet's thin frame while sunset flares off the sealed bronze doors ahead of him. "
            "Stopping ten paces from the narrow open wicket where Alia's priests grip hidden daggers, he lifts his empty eye-sockets and calls softly for his little sister by her childhood Tabr pet-name."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Move two paces behind the Preacher's shoulder to guard his blind flank against any Qizarate priest's knife.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your poised Weirding stance freezes two crimson-sleeved assassins halfway out of the doorway shadow, buying the blind man clear air to pronounce his terrible indictment of Abomination.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "The Preacher himself lifts one scarred palm to hold you back, whispering harshly that you must not bleed into a reckoning that belongs solely to Muad'Dib's unfinished debt.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "Close behind his shoulder, you hear the quiet steadiness of his heartbeat—no tremor of fear, only the weary relief of an exile finally laying down a prophet's burden.",
                        "next": "b3_a06_e07",
                    },
                ],
            },
            {
                "text": "Call out to Stilgar and Jessica simultaneously so every witness hears Alia named Abomination before the square.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Four thousand souls fall silent as desert frost while Stilgar steps forward beside Lady Jessica, ensuring no temple chronicler can ever bury the truth spoken on these steps.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "A wild Qizarate priest lunges through the wicket shouting heresy to silence the testimony, sparking a furious rush of boots across the upper granite landing.",
                        "next": "b3_a06_e07",
                    },
                    {
                        "text": "Seeing Jessica's tears fall unashamedly in public sunlight for the first time since Duke Leto died confirms she recognizes her son's voice beyond every Bene Gesserit doubt.",
                        "next": "b3_a11_e07",
                    },
                ],
            },
            {
                "text": "Pull Assan Tariq safely behind Stilgar's shield-ring so Alia's priests cannot seize the blind prophet's young guide.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar wraps a firm protective arm around the trembling desert boy, keeping Jacurutu's last witness alive while the Preacher climbs alone toward the sunlit bronze threshold.",
                        "next": "b3_a06_e07",
                    },
                    {
                        "text": "Assan Tariq fights your grip fiercely, clawing toward his master's frayed cloak until the Preacher calls back one tender desert phrase that stills the boy in tears.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "Tucked inside the boy's belt-pouch glints an antique Atreides signet ring—Muad'Dib's silent farewell entrusted to a child of the Cast Out rather than to any priest.",
                        "next": "b3_a11_e08",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Step inside the razor-narrow nexus on the granite stair to glimpse whether the Preacher's death can be turned aside.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Every branch of time bends like desert grass around one crimson knife-stroke; saving the father prolongs the priesthood's war, while his chosen fall unlocks the Golden Path's dawn.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "Two mighty prescient currents collide directly over the bronze threshold, blinding you briefly in golden salt-fire as the blind man walks calmly beyond your outstretched hand.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "At the vision's quiet center, the Preacher smiles straight through time at you—asking without words that you bear the terrible loneliness he could not bring himself to wear.",
                        "next": "b3_a06_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a09_e24",
        "title": "The Hinge Before the Breaking",
        "prose": (
            "Low crimson sunset paints Arrakeen's bronze Temple doors the exact color of raw desert melange. "
            "Every thread of the Regency crisis hangs frozen in a single indrawn breath: Stilgar's rebel sietches ring the square with bare crysknives, Farad'n stands beside Lady Jessica holding the sealed constitutional compact, Princess Irulan watches from the shadowed gallery with Ghanima, and the blind Preacher faces Alia's trembling priests at the threshold. "
            "High above, wind shifts off the deep erg—and something faster than man drops silently toward the steps."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Anchor yourself beside Jessica and Farad'n to enforce constitutional order the instant the bronze doors give way.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica inclines her head once as Farad'n raises the ivory seal in steady calm, preparing to catch a splintering Imperium before fanatical vengeance consumes Arrakeen.",
                        "next": "b3_a06_e08",
                    },
                    {
                        "text": "A deafening metallic shriek from the front portals cuts across your courtly discipline as rioters and desert warriors surge simultaneously toward the splintering threshold.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "Seeing Farad'n's eyes widen toward the falling shadow above the portico, you know that even Jessica's finest constitutional treaty is about to be rewritten by a god-child.",
                        "next": "b3_a11_e01",
                    },
                ],
            },
            {
                "text": "Stand with Stilgar's frontline crysknives to storm the Temple steps and end Alia's Regency under desert justice.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar raises his milky blade against the crimson dusk and three thousand Fremen surge forward as one desert wave, breaking the Qizarate cordon cleanly off the granite stair.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "Desperate temple guards unleash a ragged volley of stun-bolts from the portico shadow, forcing Stilgar's vanguard to weave low behind marble plinths as smoke engulfs the doors.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Mid-charge, Stilgar stops dead in awe as a silvery-skinned boy lands soundlessly ahead of his fastest warriors and lays bare palms against the monumental bronze leaves.",
                        "next": "b3_a06_e08",
                    },
                ],
            },
            {
                "text": "Step clear into the silent center of the forecourt to meet the sandtrout-clad Atreides heir descending from the dusk.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Wind whistles softly off the iridescent sandtrout skin as the young Tyrant meets your eyes without blinking, acknowledging your silent readiness before striking the bronze doors.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Both Qizarate wardens and Corrino guards recoil simultaneously from the uncanny heat radiating off the steps, leaving you standing alone between old humanity and the coming metamorphosis.",
                        "next": "b3_a06_e08",
                    },
                    {
                        "text": "In that breathless instant before bronze shatters like dry clay, you understand that every riot, treaty, and sacrifice in this square merely cleared the stage for Secher Nbiw.",
                        "next": "b3_a11_e08",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Hold the entire converging square inside one lucid oracle frame and choose the hinge where humanity survives.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Three thousand five hundred years flash open like sunlit dunes—the Preacher's sacrifice, Alia's window, Farad'n's quiet chronicles, and the long predator's peace that saves mankind from extinction.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "The terrible gravity of so many linked destinies threatens to crush your mortal breath until you anchor yourself in the smell of dry cinnamon dust and step forward anyway.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "Far beyond the shattering bronze doors and millennia of desert tyranny, you catch one blinding silver void where future children finally walk free of every prophet's sight.",
                        "next": "b3_a06_e08",
                    },
                ],
            },
        ],
    },
]

