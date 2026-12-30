#!/usr/bin/env python3
"""Book IV (God Emperor of Dune, 13,724 AG) — Arc 07: Tuono Wedding, Ixian No-Rooms & Guild Extinction.

24 bespoke SweepWeave 0.1.9 encounters (b4_a07_e01 .. b4_a07_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b4_a07_e01",
        "title": "Proclamation Over Ancient Tuono",
        "prose": (
            "'A god who marries confesses that eternity has grown too narrow for a single pulse.' "
            "— The Stolen Journals. From the Citadel parapet above the walled Sareer, your seven-meter "
            "segmented flanks shift on the Royal Cart as you announce that your wedding to Hwi Noree "
            "will convene not in festival Onn, but in dusty, stone-roofed Tuono Village. Moneo's fingers "
            "blanch around his ridulian clipboard. Beside the archway, Hwi listens with luminous, aching "
            "stillness while imperial scribes stumble over ink-wells to record three millennia of celibate "
            "law cracking open."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Command Moneo to strip ceremonial pomp and let Tuono's dry stones frame a stark bridal covenant.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo bows until his silver hair brushes his knees, recognizing desert austerity beneath the romantic scandal; even Hwi lowers her lashes in quiet gratitude for a vow stripped of imperial glitter.",
                        "next": "b4_a07_e09",
                    },
                    {
                        "text": "Moneo hesitates beside the parapet, warning that provincial elders in Tuono lack cisterns, guard-towers, and loyal Fish Speaker barracks to screen off-world assassins descending upon a bridal procession.",
                        "next": "b4_a07_e10",
                    },
                    {
                        "text": "Behind Moneo's dutiful nod, you catch his swift glance toward Hwi's calm throat—he suspects this rustic venue is less a love-offering than a carefully lit stage inviting hidden enemies forward.",
                        "next": "b4_a07_e11",
                    },
                ],
            },
            {
                "text": "Invite every Great House, Guild factor, and Ixian attaché to witness the Tyrant take an Ixian bride.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Court heralds seize the decree with breathless zeal, realizing that compressing all factions into Tuono's narrow alleys will expose every diplomatic whisper, concealed courier, and nervous alliance beneath your eye.",
                        "next": "b4_a07_e10",
                    },
                    {
                        "text": "Moneo's jaw tightens as he tallies impossible baggage trains choking the high road; imperial pageantry crammed into a village square invites trampling, riots, and sabotage beyond Fish Speaker control.",
                        "next": "b4_a07_e11",
                    },
                    {
                        "text": "Hwi folds her hands over her ambassadorial sleeve, silently perceiving that the invitation treats her heart like bait lowered into shark-bright political water to flush Ixian conspirators into daylight.",
                        "next": "b4_a07_e09",
                    },
                ],
            },
            {
                "text": "Speak directly to Hwi across the terrace, naming her humanity the lone mirror still worthy of your solitude.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Color rises in Hwi's cheeks as she steps closer to the spice-scented flanks, answering your terrible honesty with a steady warmth that hushes the bustling scribes along the basalt rail.",
                        "next": "b4_a07_e11",
                    },
                    {
                        "text": "Moneo recoils half a pace at the naked tenderness in your voice, terrified that a mortal woman's softness might dull the predator's edge holding the Golden Path upright.",
                        "next": "b4_a07_e09",
                    },
                    {
                        "text": "A ripple of unease passes through the hidden Ixian clerks behind the pillars; they expected iron calculation from the Worm, and your unguarded yearning unsettles their own manufactured script.",
                        "next": "b4_a07_e10",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch the wedding proclamation across harmonic overtones that bind court obedience while rattling Ixian spies.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three thousand years of vocal mastery vibrate through the limestone courtyard; heralds kneel in synchronized awe while an Ixian cipher-clerk drops his stylus, betraying his hidden listening spool.",
                        "next": "b4_a07_e09",
                    },
                    {
                        "text": "The resonant command compels immediate silence, yet Moneo winces as hairline fractures spider across a ceremonial water-urn, reminding you how dangerously close compulsion sits to the Worm's blind rage.",
                        "next": "b4_a07_e10",
                    },
                    {
                        "text": "Hwi alone fails to flinch beneath the harmonic wave, meeting your blue-within-blue gaze with tragic clarity—someone engineered her nervous system to endure even the full thunder of your Voice.",
                        "next": "b4_a07_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e02",
        "title": "Hwi's Quiet Consent in the Alcove",
        "prose": (
            "Away from the scribes, a limestone alcove filters Rakis's afternoon sun into pale amber strips "
            "across Hwi Noree's dark hair. She knows you cannot embrace her with human arms, cannot give "
            "her children, cannot even cross wet grass without blistering in blue smoke. Yet she holds a "
            "dried Sareer blossom between two slender fingers, studying the human face still framed inside "
            "your grey-pink sandtrout cowl. Moneo waits outside the beaded curtain, pretending not to hear "
            "the muffled footsteps of Ixian and Guild couriers lingering down the gallery."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Warn Hwi bluntly that marrying the Tyrant chains her life to every knife aimed at the Golden Path.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi touches the cool stone beside your cart and accepts the hazard without theatrical bravado, swearing she will walk beside the man buried inside the carapace even toward a violent end.",
                        "next": "b4_a07_e10",
                    },
                    {
                        "text": "Tears glint along Hwi's lashes as she challenges your fatalism, asking why an omniscient ruler must insist that love can survive only inside the jaws of an ambush.",
                        "next": "b4_a07_e11",
                    },
                    {
                        "text": "Outside the curtain, Moneo exhales in sharp relief at your candor, mistaking your protective warning for a quiet sign that you will yet cancel the perilous Tuono ceremony.",
                        "next": "b4_a07_e12",
                    },
                ],
            },
            {
                "text": "Ask Hwi to describe her childhood on Ix, watching how her memory skirts the blank rooms of her youth.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Her voice softens over memories of recessed galleries, warm lamps, and Uncle Malky's tutors—clues confirming she was raised inside a shielded chamber that swallowed your prescient sight completely.",
                        "next": "b4_a07_e11",
                    },
                    {
                        "text": "Hwi falters when your questions turn forensic, hurt by the cold Mentat scalpel slicing through her happiest recollections just hours after you asked for her hand in marriage.",
                        "next": "b4_a07_e12",
                    },
                    {
                        "text": "She answers with transparent innocence, yet a subtle cadence in her phrasing echoes Bene Gesserit courtesy—revealing that Ixian designers studied far more than engineering when sculpting her soul.",
                        "next": "b4_a07_e10",
                    },
                ],
            },
            {
                "text": "Grant Hwi full authority over the Tuono wedding rites so mortals remember gentleness before the coming storm.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A luminous smile transforms Hwi's face; she promises music without triumphal drums, bread broken without Fish Speaker spears, and a quiet afternoon that will outlive imperial chronicles.",
                        "next": "b4_a07_e12",
                    },
                    {
                        "text": "Moneo steps through the beaded curtain to protest softly that ceding ceremonial command to an Ixian ambassador undermines Fish Speaker jurisdiction along the entire Sareer perimeter.",
                        "next": "b4_a07_e10",
                    },
                    {
                        "text": "Down the stone corridor, an eavesdropping courier hurries away with the news—convinced the God Emperor has finally surrendered his iron discipline to an Ixian emotional snare.",
                        "next": "b4_a07_e11",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Probe the radiant void surrounding Hwi's silhouette to measure where her unseen origin begins.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your oracle sight glides smoothly across Moneo and the gallery pillars, then strikes an absolute silver zero around Hwi's infancy—proving Ix has built a true mechanical blindfold against prescience.",
                        "next": "b4_a07_e10",
                    },
                    {
                        "text": "Forcing your vision against that engineered blankness stabs behind your eyes like dry lightning; Hwi rushes forward in alarm as your massive body shudders against the cart rail.",
                        "next": "b4_a07_e11",
                    },
                    {
                        "text": "Even inside the prescient vacuum you glimpse one terrifying truth: your enemies made Hwi to weaken you, yet the very machine that hid her cradle may rescue humanity from future oracles.",
                        "next": "b4_a07_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e03",
        "title": "Moneo's Ledger of the Exposed Road",
        "prose": (
            "In the vaulted chartroom, Moneo unrolls linen relief-maps of the Royal Road linking the "
            "Citadel to ancient Tuono across the deep Idaho River gorge. Every red wax pin marks a choke "
            "point: high suspension cables above rushing water, limestone overhangs where lasgun teams "
            "might nest, and humid orchards whose irrigation runoff smells like poison to your sandtrout "
            "skin. Moneo's voice stays impeccably calm, yet the vein at his temple hammers with an aging "
            "majordomo's dread—he knows his rebel daughter Siona has studied these same cliffs."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Order Moneo to keep the bridge route unchanged and forbid heavy armor sweeps over the river cliffs.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo stares down at the gorge contours until grief yields to austere comprehension; he rolls the map shut without arguing, accepting that his master refuses to hide behind fortress steel.",
                        "next": "b4_a07_e11",
                    },
                    {
                        "text": "Sweat beads along Moneo's collar as he slams a brass weight onto the suspension bridge mark, protesting that exposing the God Emperor above open rapids violates every Fish Speaker security oath.",
                        "next": "b4_a07_e12",
                    },
                    {
                        "text": "Your casual dismissal of aerial sweeps quietly confirms Moneo's darkest suspicion—that you are leaving an open seam in the schedule specifically so Siona's unseen fury can reach you.",
                        "next": "b4_a07_e13",
                    },
                ],
            },
            {
                "text": "Fortify the Tuono highway with double Fish Speaker pickets and reroute moisture canals below bedrock.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo exhales and begins drafting dispatch seals with crisp efficiency, reassured that imperial caution still governs the wedding march rather than melancholy indifference to survival.",
                        "next": "b4_a07_e12",
                    },
                    {
                        "text": "When word of the fortified road reaches the lower quarters, Siona's scouts mock the frightened Worm—turning your bridal procession into an armed occupation that alienates Tuono's villagers.",
                        "next": "b4_a07_e13",
                    },
                    {
                        "text": "Even as Moneo seals the garrison orders, he pauses over a missing patrol slate from the gorge—realizing someone inside his own staff already copied the earlier unguarded itinerary.",
                        "next": "b4_a07_e11",
                    },
                ],
            },
            {
                "text": "Question Moneo directly about whether Siona's rebel cell has scouted the limestone bluffs above Tuono.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo meets your gaze with tragic Atreides courage, admitting he cannot see where Siona hides yet swearing he will never beg mercy for his daughter if she lifts steel against you.",
                        "next": "b4_a07_e13",
                    },
                    {
                        "text": "His shoulders stiffen beneath the grey tunic; asking a father to betray his own child's footprints pushes even Moneo's seasoned composure close to quiet breaking.",
                        "next": "b4_a07_e11",
                    },
                    {
                        "text": "In the microsecond before Moneo answers, his eyes flick to a blank margin beside the river bridge—revealing he already noticed Siona's chalk trailmarks and chose not to erase them.",
                        "next": "b4_a07_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-index Moneo's dispatch timings against Ixian cargo manifests moving quietly toward Tuono Village.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your computational lattice isolates three anomalous freight weights disguised as wedding tapestries: dense field-coils engineered on Ix to shelter contraband rooms from every orbital and prescient scan.",
                        "next": "b4_a07_e11",
                    },
                    {
                        "text": "Moneo blinks in chagrin as your rapid deduction uncovers customs gaps his clerks missed for two months, immediately ordering Fish Speaker auditors to impound the Ixian waybills.",
                        "next": "b4_a07_e12",
                    },
                    {
                        "text": "The numbers align too neatly for coincidence—someone in the Ixian mission wanted a Mentat eye to trace those crates to Tuono, drawing you straight toward their hidden demonstration.",
                        "next": "b4_a07_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e04",
        "title": "Siona's Contempt Beneath the Arches",
        "prose": (
            "In the dry colonnade overlooking the Sareer wall, Siona Atreides leans against a wind-pitted "
            "pillar, her dark desert-burned face tight with scorn as servants carry white ceremonial banners "
            "past her boots. Whenever your eyes leave her physical silhouette, she vanishes utterly from "
            "your prescient lattice—a living hole cut clean through three thousand years of prophecy. "
            "Far across the courtyard, Duncan Idaho watches from the barracks rail, hand resting near his "
            "belt, measuring every heartbeat between your cart and the defiant woman."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Tell Siona that your wedding in Tuono honors mortal endurance, not the monster she longs to kill.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona's sneer falters for a fraction of a breath as she remembers the raw spice vision in the Sareer, grudgingly sensing a sorrow in you deeper than ordinary imperial vanity.",
                        "next": "b4_a07_e12",
                    },
                    {
                        "text": "She spits cleanly onto the sunlit flagstone, declaring that a tyrant who buys an Ixian doll for a bride only mocks the billions he starved into docile museum sleep.",
                        "next": "b4_a07_e13",
                    },
                    {
                        "text": "Across the courtyard Duncan shifts his stance; watching Siona bridle at your gentler tone makes him wonder whether your vulnerability is genuine or another trap spun for rebels.",
                        "next": "b4_a07_e14",
                    },
                ],
            },
            {
                "text": "Remind Siona that her own invisible bloodline is the true heir of this marriage's political upheaval.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Her desert-hardened eyes widen in sudden fierce comprehension; hating you does not prevent her from grasping that her unreadable genes outrank every royal title on Rakis.",
                        "next": "b4_a07_e13",
                    },
                    {
                        "text": "Siona steps aggressively toward the cart, snarling that she refuses to be bred like a prized hound in your genetic kennel merely so you can admire your own cleverness.",
                        "next": "b4_a07_e14",
                    },
                    {
                        "text": "Duncan catches the sharp tremor in Siona's shoulders from afar, misreading her pride as fresh hatred and quietly tightening his grip on the covert signal knife inside his sleeve.",
                        "next": "b4_a07_e12",
                    },
                ],
            },
            {
                "text": "Order Siona to serve in the bridal escort at Tuono, daring her to strike where all Rakis can watch.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A wolfish grin crosses Siona's mouth as she accepts the post with stiff rebel salute, thrilled to gain unchallenged access to the Tuono road and its high stone defiles.",
                        "next": "b4_a07_e14",
                    },
                    {
                        "text": "Siona refuses to bow, warning that forcing an Atreides rebel into wedding livery will only prove to the Fish Speakers how recklessly their God tempts assassination.",
                        "next": "b4_a07_e12",
                    },
                    {
                        "text": "From the barracks rail Duncan watches you hand Siona the keys to your own perimeter, suddenly unsettled by the suspicion that the Tyrant wants her ambush to succeed.",
                        "next": "b4_a07_e13",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Close your physical eyes and trace the crisp silhouette of Siona's absence against future timelines.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Pure joy floods your ancient chest as her presence erases every neighboring probability thread—combined with an Ixian blind chamber, her children will scatter beyond every future oracle forever.",
                        "next": "b4_a07_e12",
                    },
                    {
                        "text": "The sheer emptiness where Siona stands breaks your concentration and sends a jagged spasm through your sandtrout segments, drawing a sharp laugh of triumph from her dry throat.",
                        "next": "b4_a07_e13",
                    },
                    {
                        "text": "By noting the exact edges where Siona's blankness overlaps Ixian freight shadows, you discover a second blind pocket already operating nearby—one forged from metal rather than blood.",
                        "next": "b4_a07_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e05",
        "title": "The Guild Envoy's Spice Tremor",
        "prose": (
            "'Monopolies rot from the center long before the outer hull cracks; the wise parasite mistakes "
            "the host's patience for eternal shelter.' — Imperial Dispatch to the Spacing Guild. In the "
            "cool reception hall, two high-ranking Guild envoys wear blue-tinted contact lenses over "
            "melange-saturated eyes, their gloved hands trembling around ivory tribute cylinders. Rumors "
            "of your wedding in ancient Tuono have sent Heighliner premiums into panic across ten thousand "
            "worlds, for the Guild fears an emotional Tyrant may suddenly choke off their quarterly spice dole."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Remind the envoys that every Heighliner breathes only at your sufferance, and halve their emergency reserve.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The senior envoy's breath hitches behind his perfume veil; terrified of withdrawal in the deep tanks, the Guild immediately pledges unconditional transport cooperation for the Tuono bridal court.",
                        "next": "b4_a07_e13",
                    },
                    {
                        "text": "Behind their rigid court bows, both delegates exchange cold glances, whispering that cutting melange allotments will drive desperate Guild Navigators into secret engineering pacts with Ix.",
                        "next": "b4_a07_e14",
                    },
                    {
                        "text": "Moneo records the halved quota with practiced calm, yet catches the flicker of satisfaction in your eyes—you want the Guild starved enough to abandon its parasitic faith in spice.",
                        "next": "b4_a07_e15",
                    },
                ],
            },
            {
                "text": "Demand that a third-stage Steersman attend the Tuono celebrations in person rather than hiding behind mortal mouthpieces.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shocked into stunned compliance, the envoys agree to haul a pressurized orange melange tank down the dry Tuono road so a living Navigator can hear your ultimatum unfiltered.",
                        "next": "b4_a07_e14",
                    },
                    {
                        "text": "The Guild representatives protest violently that gravity and desert heat endanger a mutated Steersman's fragile vessel, insisting diplomatic custom forbids hauling tanks across open planetary rock.",
                        "next": "b4_a07_e15",
                    },
                    {
                        "text": "Beneath their terror at exposing a Navigator to dry air lies a sharper dread: they fear your prescient gaze will spot the subtle Ixian sensors lately bolted onto their Heighliner decks.",
                        "next": "b4_a07_e13",
                    },
                ],
            },
            {
                "text": "Promise steady melange deliveries through the wedding season in exchange for unrestricted inspection of Guild-Ixian cargo.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Relief washes over the blue-eyed envoys as they sign transit inspection writs, unwittingly unlocking the bonded manifests linking Ixian laboratories to Guild navigation hulls.",
                        "next": "b4_a07_e15",
                    },
                    {
                        "text": "The junior envoy balks at surrendering Guild cargo immunity, warning that breaking ten millennia of transport secrecy will spark silent boycotts across CHOAM's outer merchant houses.",
                        "next": "b4_a07_e13",
                    },
                    {
                        "text": "Moneo notices the delegates surrender their spice manifests far too eagerly, suggesting the most dangerous Ixian hardware is moving not in Guild holds but inside diplomatic bridal gifts.",
                        "next": "b4_a07_e14",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop your register to an arid whisper that evokes dry air inside an empty Navigator tank.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The senior envoy clutches his throat as phantom spice-starvation seizes his nerves, blurting out that Guild Steersmen already face blind fog along every future shipping corridor past Tuono.",
                        "next": "b4_a07_e13",
                    },
                    {
                        "text": "Your vocal strike breaks the younger envoy to his knees, forcing Moneo to summon water-bearers before the diplomatic chamber degrades into open panic before foreign witnesses.",
                        "next": "b4_a07_e14",
                    },
                    {
                        "text": "Between gasps the broken envoy lets slip a phrase meant only for Steersman ears—that the Guild is already secretly funding Ixian workarounds for a spice-barren galaxy.",
                        "next": "b4_a07_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e06",
        "title": "Lead-Lined Crates from the Ixian Embassy",
        "prose": (
            "Before dusk, six heavy diplomatic chests stamped with the silver helix of Ix rest on low "
            "suspensor pallets in the Citadel receiving court. Officially they hold bridal silks, "
            "chime-mirrors, and fine optical instruments for Hwi Noree's household in Tuono. Yet as your "
            "Royal Cart glides past the third crate, an uncanny quiet settles across your inner senses: "
            "a dull metallic hum that feels neither like a weapon nor a spice-blocker, but like a small "
            "piece of space removed from time's gaze."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Crack the third crate open before the Ixian attaché and weigh its hidden shielding coils by hand.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The brass lock snaps cleanly beneath Fish Speaker pry-bars, exposing concentric crystal-filament emitters that hum softly—an Ixian prototype no-field masquerading as a bridal vanity chest.",
                        "next": "b4_a07_e14",
                    },
                    {
                        "text": "The Ixian attaché protests indignantly that violating diplomatic seals breaches the Imperial Accord, claiming the dense alloys merely shield delicate harmonic strings from Rakis's static storms.",
                        "next": "b4_a07_e15",
                    },
                    {
                        "text": "Hwi gazes into the opened crate with unmistakable grief, realizing her own embassy smuggled secret field-hardware under the cover of her bridal trousseau without telling her.",
                        "next": "b4_a07_e16",
                    },
                ],
            },
            {
                "text": "Leave the seals unbroken and allow the crates to reach Tuono under quiet Fish Speaker surveillance.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your apparent indifference relaxes the Ixian engineers enough to assemble their apparatus inside Tuono's guest wing, handing you an intact working no-chamber rather than half-wired scrap.",
                        "next": "b4_a07_e15",
                    },
                    {
                        "text": "Captain guards murmur uneasily as uninspected Ixian machinery rolls past the inner gate, fearing a concealed lasgun relay or Tleilaxu poison capsule rides inside the wedding baggage.",
                        "next": "b4_a07_e16",
                    },
                    {
                        "text": "Hwi catches your subtle smile as the pallets depart and wonders with aching perplexity why you would willingly invite an unseen Ixian device directly into your bridal sanctuary.",
                        "next": "b4_a07_e14",
                    },
                ],
            },
            {
                "text": "Ask Hwi privately whether her uncle Malky ever spoke of rooms that erase their occupants from memory.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi closes her eyes and recalls Malky's sardonic laughter about 'blind pockets where even gods cannot peek,' confirming that Ix perfected mechanical sanctuary long before her birth.",
                        "next": "b4_a07_e16",
                    },
                    {
                        "text": "The mention of Malky makes Hwi shiver beside the lead-lined chests; she hates knowing her own affectionate spirit shares a workshop lineage with cynical anti-Atreides weaponry.",
                        "next": "b4_a07_e14",
                    },
                    {
                        "text": "Watching the Ixian attaché stiffen at Malky's name tells you more than Hwi's words—the embassy fears you are closing in on their deepest Butlerian-edge secret.",
                        "next": "b4_a07_e15",
                    },
                ],
            },
            {
                "text": "[MENTAT] Calculate the crate's mass-to-volume ratio and trace its resonant null-field signature to Ixian wave-math.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Within three heartbeats you reconstruct the missing equations: non-Euclidean damping coils folding causal telemetry inward so neither spice-trance nor orbital scan can resolve what breathes inside.",
                        "next": "b4_a07_e14",
                    },
                    {
                        "text": "The Ixian technocrat pales as you recite the exact alloy densities aloud, scrambling to invoke ancient trade charters before you can classify his device as a forbidden thinking machine.",
                        "next": "b4_a07_e15",
                    },
                    {
                        "text": "Even your own Mentat proof reveals an irony worthy of Malky: Ix built this blind box to plot your murder, yet it forms the exact missing twin to Siona's unseen genome.",
                        "next": "b4_a07_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e07",
        "title": "Fish Speaker Murmurs Along the Road-Wall",
        "prose": (
            "Along the crenellated perimeter overlooking the Tuono highway, veteran Fish Speaker officers "
            "stand in crimson-trimmed desert cloaks, watching carpenters lash pale wedding pavilions "
            "above ancient Fremen masonry. Their devotion to Siaynoq is fierce and possessive; for three "
            "millennia you belonged solely to your priestess-army and to the austere desert silence. "
            "Now low murmurs ripple down the watch-line—why must the Lord Leto bind himself to a soft "
            "Ixian ambassador while heretical machines creep closer to the Citadel?"
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Address the officer cadre directly, reminding them that Siaynoq serves humanity's survival rather than jealous worship.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hard-eyed commanders straighten along the stone parapet, swallowing their wounded pride as your quiet cadence steadies their loyalty without feeding bloodthirsty fanaticism against Ix.",
                        "next": "b4_a07_e15",
                    },
                    {
                        "text": "A senior watch-captain salutes stiffly while her jaw works in unspoken resentment; telling warrior-priestesses to restrain their jealousy toward an alien bride only deepens their hidden unease.",
                        "next": "b4_a07_e16",
                    },
                    {
                        "text": "Moneo observes how swiftly the officers' eyes return to Hwi's distant balcony—their obedience holds for now, yet the very devotion you forged will shatter violently the hour you fall.",
                        "next": "b4_a07_e09",
                    },
                ],
            },
            {
                "text": "Invoke the ecstatic memory of Siaynoq to silence doubt, commanding blind reverence for every bride you choose.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears shine on weathered cheeks as the officers chant the sacred cadence in unison, snapping back into absolute ritual discipline along every mile of the Tuono road.",
                        "next": "b4_a07_e16",
                    },
                    {
                        "text": "Hwi watches the sudden feverish unison from the lower terrace and shivers, grieving that even love must be enforced upon your soldiers through the intoxicating whip of worship.",
                        "next": "b4_a07_e09",
                    },
                    {
                        "text": "Moneo notices one zealous sergeant whispering to her squad that a god's mortal bride cannot survive the radiance of Siaynoq—reminding you how easily fanatic love curdles into murder.",
                        "next": "b4_a07_e15",
                    },
                ],
            },
            {
                "text": "Send Moneo to rotate hardline zealots off the Tuono detail and assign pragmatic desert-born scouts instead.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo quietly executes the roster shift before sunset, replacing ecstatic temple guards with lean perimeter trackers who read wind, rock, and thirst better than hymns.",
                        "next": "b4_a07_e09",
                    },
                    {
                        "text": "Displaced temple officers storm into Moneo's office demanding to know whose whisper questioned their fidelity, sowing bitter factional rivalry inside the bridal escort.",
                        "next": "b4_a07_e15",
                    },
                    {
                        "text": "The desert-born replacements bring sharper eyes yet looser ideological awe—and two of them quietly report every convoy change to Siona's underground network before midnight.",
                        "next": "b4_a07_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e08",
        "title": "The Empty Seat in the Ancestral Chorus",
        "prose": (
            "Before the royal convoy rolls toward ancient Tuono, you seal the inner sanctum and sink "
            "into the murmuring sea of Other Memory. Millions of voices crowd the golden cavern behind "
            "your eyelids—Pharaoh Harum holding order, Paul Muad'Dib turning away in silent sorrow, "
            "Chani smelling of dry desert sage, Ghanima weeping for the boy who traded flesh for scales. "
            "Yet one chair in the ancestral council stands eerily empty: Hwi Noree has no ancestor who "
            "can warn you what Ix forged inside her dark cradle."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_chani",
        "options": [
            {
                "text": "Hold Chani's fierce tenderness in memory and vow not to harden your heart against Hwi's mortal grace.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's desert-clear cadence stills the clamoring swarm inside your skull, reminding you that a tyrant who forgets how to grieve a beloved face ceases to know why humanity deserves saving.",
                        "next": "b4_a07_e16",
                    },
                    {
                        "text": "Harum and the colder warlords of your lineage roar in protest from the deep vault, warning that sentimental longing for a mortal companion cracks the iron vessel holding Abomination back.",
                        "next": "b4_a07_e09",
                    },
                    {
                        "text": "When you open your eyes to Hwi waiting gently by the doorway, you realize her compassion feels perilously close to Chani's—proof that Ixian geneticists read your hidden soul with chilling precision.",
                        "next": "b4_a07_e10",
                    },
                ],
            },
            {
                "text": "Seal the sentimental voices beneath Harum's bronze discipline and treat the wedding solely as statecraft.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The ancestral tumult flattens into cold crystalline focus; every beat of the Tuono wedding snaps into strategic alignment—exposing Ixian no-rooms and forcing the Guild to embrace navigation machines.",
                        "next": "b4_a07_e09",
                    },
                    {
                        "text": "Ghanima's remembered voice cuts across your chill armor like blown grit, accusing you of hollowing out the last human boy inside the Worm merely to win an argument with history.",
                        "next": "b4_a07_e10",
                    },
                    {
                        "text": "Even behind Harum's merciless discipline, your sandtrout hide trembles slightly when Hwi's shadow crosses the lintel—exposing the quiet lie that love can be filed away like an imperial edict.",
                        "next": "b4_a07_e16",
                    },
                ],
            },
            {
                "text": "Invite Paul's tragic memory to weigh whether breaking the Guild monopoly justifies welcoming forbidden Ixian machines.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your father's blind gaze answers from memory with bitter clarity: he chose the desert rather than bear this metamorphosis, and now only blind machines plus Siona's blood can finish his mercy.",
                        "next": "b4_a07_e10",
                    },
                    {
                        "text": "Ancient Butlerian veterans howl through your inner corridor at the bare whisper of navigation machines, threatening to drag your awareness back into old nightmares of metallic enslavement.",
                        "next": "b4_a07_e16",
                    },
                    {
                        "text": "Across the memory haze, you perceive that Paul's greatest horror was never technology itself—it was any singular eye, whether machine or prophet, capable of hunting every human soul to extinction.",
                        "next": "b4_a07_e09",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Convene Harum, Paul, and Chani in harmonic stillness to steady your ego before entering Tuono's blind zone.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Ten thousand generations lock into serene concert around your sovereign center, arming your spirit to walk willingly into Ixian blindness without losing the thread of the Golden Path.",
                        "next": "b4_a07_e16",
                    },
                    {
                        "text": "Harmonizing so many dead monarchs costs a fierce metabolic fever; steam curls from your dorsal segments before your mind snaps back to stone walls and dry air.",
                        "next": "b4_a07_e09",
                    },
                    {
                        "text": "In the quiet after the chorus settles, Chani's lingering whisper leaves an unexpected sting—she asks whether you truly wish to outlive the day Hwi wears your bridal veil.",
                        "next": "b4_a07_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e09",
        "title": "The Unseen Cradle of Hwi Noree",
        "prose": (
            "'Whenever an oracle finds an empty page in the chronicle of a living woman, he should fall to "
            "his knees—either in terror of his assassin, or in thanksgiving for humanity's reprieve.' "
            "— Oral History of Ancient Tuono. Beneath the low sandstone vaults of Tuono's guest house, "
            "the Ixian ambassadorial retinue stands stiffly beside Hwi Noree while your cart blocks the "
            "arched exit. You lay bare the impossible truth before them: your prescient sight tracks "
            "every breath on Ix, yet Hwi's entire upbringing exists behind a wall of total static."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_hwi",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Press the Ixian technocrats to confess how they shielded Hwi's nursery from three millennia of oracular sight.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cornered by your calm anatomical precision, the chief Ixian artificer lowers his eyes and admits to a sunken null-chamber on Ix where causal signals never escape the outer lattice.",
                        "next": "b4_a07_e17",
                    },
                    {
                        "text": "The Ixian envoy denies any forbidden apparatus with brittle formality, claiming planetary magnetic storms on Ix naturally scramble long-range spice visions across deep subterranean galleries.",
                        "next": "b4_a07_e18",
                    },
                    {
                        "text": "Hwi listens to her countrymen stammer and understands in one cold flash why her tutors never let her glimpse the stars—she was grown inside a blind cage engineered solely to pierce your armor.",
                        "next": "b4_a07_e19",
                    },
                ],
            },
            {
                "text": "Shield Hwi from her own embassy's interrogation and commend Ixian ingenuity for finally building a blind spot.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Astonishment strips the guarded mask from the Ixian delegate's face; expecting Butlerian execution, he instead hears the God Emperor praise the very sanctuary they built to defy him.",
                        "next": "b4_a07_e18",
                    },
                    {
                        "text": "Hwi steps forward with tears trembling on her dark lashes, horrified that even her own heartbreak serves merely as welcome proof that your long tyranny can finally be outgrown.",
                        "next": "b4_a07_e19",
                    },
                    {
                        "text": "The chief artificer bows deeply in polite relief while secretly signaling a junior clerk—certain your praise hides a ruthless Atreides maneuver to seize their blueprints intact.",
                        "next": "b4_a07_e17",
                    },
                ],
            },
            {
                "text": "Threaten immediate revocation of Ixian CHOAM charters unless they surrender the no-chamber specifications by sunset.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Faced with commercial ruin across the Imperium, the Ixian envoy unlocks his wrist-spool and promises full access to the prototype room hidden beneath their ambassadorial barge.",
                        "next": "b4_a07_e19",
                    },
                    {
                        "text": "The embassy delegation closes ranks in icy defiance, warning that Ixian workshops answer to survival rather than threats and will purge every schematic crystal before sunrise.",
                        "next": "b4_a07_e17",
                    },
                    {
                        "text": "Hwi watches the mercantile standoff in desolate silence, realizing that in the shadow of empires both Ix and the Tyrant speak fluently in hostages whenever fear enters the room.",
                        "next": "b4_a07_e18",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your spice-trance back across Hwi's journey from Ix to locate the exact spatial perimeter of the void.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your vision traces the glowing filament of Hwi's arrival until it shears off cleanly at a hexagonal chamber outline—revealing the exact geometry of an Ixian no-room already humming beneath Tuono.",
                        "next": "b4_a07_e17",
                    },
                    {
                        "text": "Pushing past the boundary rebounds with blinding vertiginous pressure, forcing you to exhale dry spice-smoke while the Ixian technocrats watch in hushed awe at your discomfort.",
                        "next": "b4_a07_e18",
                    },
                    {
                        "text": "At the fractured seam of the blind sphere you glimpse something the Ixians themselves never noticed: the mechanical shield echoes the exact causal silence humming inside Siona's living blood.",
                        "next": "b4_a07_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e10",
        "title": "Blueprints of the Mechanical Void",
        "prose": (
            "Below the false floor of the Ixian ambassadorial barge, recessed amber lamps illuminate "
            "etched plaz plates spread across a fold-out drafting table. Moneo hovers beside the hatch "
            "with drawn breath while two nervous Ixian designers explain the impossible lattice: layered "
            "Holtzman-adjacent dampening fields that sever causal radiation from prescient resonance "
            "without violating the letter of the Butlerian Jihad. Every circuit screams heresy against "
            "the old Imperium, yet every equation sings with the promise of untraceable human futures."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Correct the phase-drift flaw in the Ixian equations so the no-room scales cleanly onto deep-space ship hulls.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Both Ixian engineers freeze with styluses mid-air as your three-millennia math dissolves a power-leak that baffled their guilds for decades, transforming a secret cellar into a starship cloak.",
                        "next": "b4_a07_e18",
                    },
                    {
                        "text": "Moneo grips the table rail until his knuckles whiten, horrified that his Lord is personally perfecting the very stealth vessels rebels and off-world powers will use to vanish forever.",
                        "next": "b4_a07_e19",
                    },
                    {
                        "text": "One designer quietly pockets a spare crystal slate beneath his cuff, stunned into realizing that the God Emperor is deliberately accelerating the weapon meant to outlive his empire.",
                        "next": "b4_a07_e20",
                    },
                ],
            },
            {
                "text": "Impound the etched plates under Imperial seal and warn Ix that unsanctioned blind chambers invite swift ruin.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo moves swiftly to lock the blueprints inside an imperial cipher-case, relieved that lethal anti-oracle technology will remain chained beneath the Citadel's vault keys.",
                        "next": "b4_a07_e19",
                    },
                    {
                        "text": "The senior Ixian master smiles with thin subterranean pride, reminding you that minds on Ix still carry every equation behind bone walls no Fish Speaker raid can confiscate.",
                        "next": "b4_a07_e20",
                    },
                    {
                        "text": "As Moneo seals the steel chest, you observe a micro-etching already wiped clean on the underside—Ix brought decoy revisions to Tuono while keeping the true mobile emitter elsewhere.",
                        "next": "b4_a07_e18",
                    },
                ],
            },
            {
                "text": "Interrogate the designers on whether Spacing Guild Navigators can pilot a ship wrapped inside such a null-field.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The designers confirm the fatal paradox: a no-field blinds Guild Steersmen inside their own hulls, proving that invisible starships will require mechanical navigation engines rather than spice-mutants.",
                        "next": "b4_a07_e20",
                    },
                    {
                        "text": "Panic flickers across the younger engineer's mouth at the implication; speaking openly of replacing Guild Navigators with machines brushes straight against the Butlerian death penalty.",
                        "next": "b4_a07_e18",
                    },
                    {
                        "text": "Moneo follows the chain of deduction with widening eyes, suddenly comprehending why you summoned a Guild Steersman to dusty Tuono at the very hour Ix revealed its blind chamber.",
                        "next": "b4_a07_e19",
                    },
                ],
            },
            {
                "text": "[MENTAT] Audit the secondary power buses and expose the concealed navigation-computer scaffold embedded inside the blueprint.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your finger traces a dormant tertiary circuit that has nothing to do with hiding—it is an unlit heuristic path-finder awaiting permission to replace spice-bound Guild pilots across foldspace.",
                        "next": "b4_a07_e18",
                    },
                    {
                        "text": "Both Ixians drop to one knee in stark terror as your Mentat reading lays bare their deepest Butlerian transgression, begging you not to burn their subterranean cities from orbit.",
                        "next": "b4_a07_e19",
                    },
                    {
                        "text": "Moneo stares at the revealed circuit in stunned silence, catching your rare dry chuckle—you never came here to punish Ixian heresy, only to force it out of hiding before the Guild.",
                        "next": "b4_a07_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e11",
        "title": "Threshold of the Demonstration No-Room",
        "prose": (
            "Deep inside an excavated Tuono cistern converted by Ixian craftsmen, a seamless matte-grey "
            "octagonal chamber hums at the edge of hearing. Its double seal stands propped open by a "
            "brass chock. Beyond that threshold, your three-thousand-year oracle sight hits an abrupt, "
            "exhilarating curtain of darkness—no glimmer of future footsteps, no echo of spoken words, "
            "nothing at all. Siona stands just inside the shadow with arms folded, daring you to look "
            "upon a sanctuary where neither prophet nor hunter-seeker can follow."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_siona",
        "options": [
            {
                "text": "Roll your cart right to the threshold and savor the rare, intoxicating thrill of genuine surprise.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Laughter rumbles deep inside your cavernous chest like shifting dunes; for the first time since childhood you gaze at a room whose next heartbeat belongs truly to the unknown.",
                        "next": "b4_a07_e19",
                    },
                    {
                        "text": "The Ixian operator edges back toward the emergency breaker, alarmed by a God Emperor who greets his own blindness with fierce appetite instead of imperial wrath.",
                        "next": "b4_a07_e20",
                    },
                    {
                        "text": "Siona watches your delight from inside the matte shadow and feels her certainties crack—a tyrant who genuinely rejoices at being blinded does not match the monster in rebel pamphlets.",
                        "next": "b4_a07_e21",
                    },
                ],
            },
            {
                "text": "Order the field emitters ramped to full load while you measure whether any trace of Siona leaks outward.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "As the hum climbs toward silence, Siona disappears doubly—hidden by her own blood and encased in Ixian geometry—confirming that archives, embryos, and starships can endure any prescient hunter.",
                        "next": "b4_a07_e20",
                    },
                    {
                        "text": "Ozone crackles sharply across the cistern stone as the prototype coils overheat, forcing the Ixian master to cut power before the field collapses onto everyone inside.",
                        "next": "b4_a07_e21",
                    },
                    {
                        "text": "During the split-second power sag, Siona memorizes the relay switches along the lintel—already calculating how rebel cells could replicate a cheap no-room beneath Onn or the Citadel.",
                        "next": "b4_a07_e19",
                    },
                ],
            },
            {
                "text": "Warn the Ixian overseer that hiding from prophets will not shield fools from ordinary human knives and poison.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The overseer nods soberly beneath the low stone ceiling, accepting that a no-room offers freedom from destiny rather than invulnerability from discipline, vigilance, and desert craft.",
                        "next": "b4_a07_e21",
                    },
                    {
                        "text": "Siona scoffs from the doorway, shooting back that ordinary human knives are precisely what mortals prefer when facing an immortal predator stripped of his prescient leash.",
                        "next": "b4_a07_e19",
                    },
                    {
                        "text": "Your desert proverb reminds the Ixian clerk that mechanical brilliance breeds complacency unless paired with hardened survivors—quietly steering Ix toward respecting Siona's kind.",
                        "next": "b4_a07_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e12",
        "title": "Blood and Machine in Symmetry",
        "prose": (
            "Inside the dry stone courtyard outside the cistern, Siona Atreides stands beside the humming "
            "Ixian no-field generator while cool wind sweeps dust over both of them. For three thousand "
            "five hundred years you pruned the Atreides bloodline toward her unreadable pulse, enduring "
            "rebellion, grief, and monstrous transformation. Now the second half of the lock clicks into "
            "place before your eyes: her genes make living humanity unfindable, while Ixian chambers make "
            "ships, vaults, and whole worlds invisible to any future Arafel."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_siona",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Explain to Siona how her unreadable lineage and Ixian no-ships together guarantee humanity's eternal Scattering.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The terrible desert vision she suffered in the Sareer aligns with the humming metal box beside her boot; Siona's breath steadies as hatred deepens into grim historical responsibility.",
                        "next": "b4_a07_e20",
                    },
                    {
                        "text": "Siona slams her palm against the alloy housing, raging that she wants no partnership with Ixian machine-peddlers or a worm-god's three-thousand-year breeding plan.",
                        "next": "b4_a07_e21",
                    },
                    {
                        "text": "The Ixian engineer watching from the doorway widens his eyes at your pairing—suddenly grasping that this rebel Atreides woman possesses biologically what Ix spent centuries forging in crystal.",
                        "next": "b4_a07_e22",
                    },
                ],
            },
            {
                "text": "Test Siona's instinct by asking whether she would destroy the Ixian machines once your throne finally empties.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona studies the matte emitter with fierce desert pragmatism and admits she would spare any vessel that carries free tribes beyond the reach of a single imperial capital.",
                        "next": "b4_a07_e21",
                    },
                    {
                        "text": "Her rebel suspicion flares immediately; she accuses you of fishing for treasonous confessions so Fish Speaker tribunals can execute her comrades before your wedding day.",
                        "next": "b4_a07_e22",
                    },
                    {
                        "text": "Standing within earshot, the Ixian envoy notes Siona's hard-headed answer and realizes that even after the God Emperor dies, Ix will have to negotiate with Atreides heirs.",
                        "next": "b4_a07_e20",
                    },
                ],
            },
            {
                "text": "Caution the Ixian delegate that machines alone fail without Siona's untamed genetic resilience inside their hulls.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Ixian master inclines his head in sober respect, conceding that every shield eventually cracks unless the crews inside carry the living silence Siona breathes effortlessly.",
                        "next": "b4_a07_e22",
                    },
                    {
                        "text": "The technocrat counters smoothly that repeatable hardware can outfit ten thousand hulls overnight, whereas fragile human bloodlines take centuries to propagate across the stars.",
                        "next": "b4_a07_e20",
                    },
                    {
                        "text": "Siona notices the Ixian ambassador's eyes linger clinically on her wrists and throat—warning her that once the Worm falls, Ix and the Bene Gesserit will both hunt her genes.",
                        "next": "b4_a07_e21",
                    },
                ],
            },
            {
                "text": "[MENTAT] Map the combined survival curve of Siona-line crews aboard Ixian no-ships against autonomous hunter-seeker sweeps.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your spoken probability cascade leaves both Siona and the Ixian silent: neither gene nor machine suffices singly, yet braided together they push human extinction risk asymptotically toward zero.",
                        "next": "b4_a07_e20",
                    },
                    {
                        "text": "Siona recoils from the icy Mentat cadence that reduces billions of suffering lives to survival exponents, swearing she will prove humans are more than figures in your terrible equation.",
                        "next": "b4_a07_e21",
                    },
                    {
                        "text": "The Ixian technocrat hastily memorizes your threshold ratios—unaware that your calculation also exposes the exact vulnerability where future Guild Steersmen will lose their monopoly forever.",
                        "next": "b4_a07_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e13",
        "title": "Malky's Ghost in the Calibration Crystals",
        "prose": (
            "Inside the quiet study adjacent to the Tuono no-chamber, a faceted Ixian calibration crystal "
            "projects faint telemetry rings across the plaster wall. Hidden inside the baseline harmonic "
            "sits Malky's unmistakable signature: ironic mathematical intervals mocking Atreides earnestness, "
            "coupled with psychoprofile templates calibrated to mirror every longing buried inside your "
            "ancient chest. Hwi Noree stands beside the glow with pale hands clasped tight, mourning the "
            "proof that her uncle sculpted her tenderness inside a blind machine built to shatter you."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_hwi",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Reassure Hwi that knowing how a flower was bred never erases the genuine beauty of its bloom.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A shuddering breath leaves Hwi's lungs as she touches the cold wall; your refusal to reduce her to a weapon restores her sovereign dignity faster than any imperial apology could.",
                        "next": "b4_a07_e21",
                    },
                    {
                        "text": "Hwi shakes her head softly against the crystal light, whispering that loving a god inside the shadow of Malky's cruel prank makes every sincere word feel tainted by craft.",
                        "next": "b4_a07_e22",
                    },
                    {
                        "text": "The Ixian custodian eavesdropping outside the shuttered screen notes your gentle answer in disbelief—realizing Malky's trap succeeded only because you deliberately refused to crush its bait.",
                        "next": "b4_a07_e23",
                    },
                ],
            },
            {
                "text": "Dissect Malky's telemetry openly, turning his cynical masterpiece into a manual on Ixian psychological warfare.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Line by line you strip away Malky's vanity, exposing the hidden diplomatic leverage Ix intended to harvest while leaving the embassy attaché sweating beneath the cool plaster arch.",
                        "next": "b4_a07_e22",
                    },
                    {
                        "text": "Hwi turns her face away from the humming crystal as your clinical dissection reduces her deepest childhood memories to laboratory levers pulled by dead technicians.",
                        "next": "b4_a07_e23",
                    },
                    {
                        "text": "Beneath the psychological charts sits a deeper surprise—Malky left a quiet technical footnote praising whoever would finally dare couple no-chambers to mechanical starship navigation.",
                        "next": "b4_a07_e21",
                    },
                ],
            },
            {
                "text": "Shatter the telemetry crystal beneath your cart rim so neither Hwi nor Ixian spies need relive Malky's shadow.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Glass dust scatters across the sandstone floor in silent absolution; Hwi kneels to sweep aside the sharpest splinters, grateful that you chose mercy over forensic triumph.",
                        "next": "b4_a07_e23",
                    },
                    {
                        "text": "The Ixian engineer cries out softly as an irreplaceable tuning standard snaps into powder, lamenting that destroying calibration records sets mobile no-room stability back by years.",
                        "next": "b4_a07_e21",
                    },
                    {
                        "text": "Crushing the crystal eases Hwi's eyes yet deepens the embassy's quiet terror—they assume you smashed the data only because you memorized every cipher hidden inside its facets first.",
                        "next": "b4_a07_e22",
                    },
                ],
            },
            {
                "text": "[MENTAT] Invert Malky's harmonic signature to recover the encrypted Ixian shipyard coordinates masked inside the bridal telemetry.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The inverted intervals unfold into orbital dry-dock manifests on Ix—confirming prototypes of blind transport hulls already await only a Guild commission and navigation logic to fly.",
                        "next": "b4_a07_e21",
                    },
                    {
                        "text": "Hwi watches the cold numbers dance across your voice and grips the windowsill, sensing how terrifyingly effortless it is for your mind to harvest secrets even from her sorrow.",
                        "next": "b4_a07_e22",
                    },
                    {
                        "text": "Malky's hidden layer carries one final sting of dark humor: he buried the shipyard ledger inside Hwi's own bridal files knowing only a God Emperor could unlock it in time.",
                        "next": "b4_a07_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e14",
        "title": "Tleilaxu Envy at the Closed Door",
        "prose": (
            "Outside the cistern lane, two grey-robed Tleilaxu Masters wait in the dust with brittle "
            "smiles and pale, sharp teeth, their miniature silver eyes fixed greedily on the sealed "
            "Ixian no-chamber. Having learned that Ix concealed an entire ambassador's birth from your "
            "oracle gaze, the Bene Tleilax burn with jealous dread of losing imperial patronage. "
            "Moneo stands rigid beside your cart as the senior Master bows low, offering refined Face "
            "Dancers and fresh ghola lineages to neutralize Ixian mechanical arrogance."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Mock the Tleilaxu offer and tell them Ixian blind steel outstrips every counterfeit face grown in their tanks.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Wounded Tleilaxu vanity boils behind their painted court manners, driving the Masters to double their own hidden research into synthetic melange and biological counters that will fuel the Scattering.",
                        "next": "b4_a07_e22",
                    },
                    {
                        "text": "The senior Master hisses softly through chalk-pale lips, warning that an emperor who favors metallic heresy over biological craft invites sudden vengeance from the ancient Butlerian faithful.",
                        "next": "b4_a07_e23",
                    },
                    {
                        "text": "Moneo recognizes the cruel brilliance of your insult: by bruising Tleilaxu pride right outside Ix's door, you guarantee neither faction will ever unite against your fragile heir.",
                        "next": "b4_a07_e24",
                    },
                ],
            },
            {
                "text": "Accept a narrow Tleilaxu trade covenant so their biological craft balances Ixian hardware in the centuries ahead.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Masters bow until their grey hoods scrape Tuono's grit, eager to secure imperial spice credits that will quietly fund their secret axolotl quest for artificial melange.",
                        "next": "b4_a07_e23",
                    },
                    {
                        "text": "Moneo stiffens in visible distaste at granting fresh privileges to Face Dancer breeders whose assassins stormed Onn Plaza scarcely a season ago.",
                        "next": "b4_a07_e24",
                    },
                    {
                        "text": "Behind the senior Master's obsequious smile lurks cold religious scorn—he calls you powindah in silence and believes your deal proves the Worm grows weak with bridal sentiment.",
                        "next": "b4_a07_e22",
                    },
                ],
            },
            {
                "text": "Order Moneo to expel the Tleilaxu delegation from Tuono before their Face Dancers can touch the no-room.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fish Speaker halberds close cleanly around the grey robes; Moneo escorts the sputtering Masters beyond the dry village wall, keeping Ixian technicians safe from cellular sabotage.",
                        "next": "b4_a07_e24",
                    },
                    {
                        "text": "Expelling accredited envoys on the eve of a royal wedding sends sharp tremors through CHOAM observers, who whisper that the Tyrant has lost his famous tolerance for rival schemes.",
                        "next": "b4_a07_e22",
                    },
                    {
                        "text": "As the grey robes retreat down the dust lane, one silent bearer blinks with unnatural symmetry—a Face Dancer already slipped past the cordon wearing a village baker's face.",
                        "next": "b4_a07_e23",
                    },
                ],
            },
            {
                "text": "[VOICE] Strip the Tleilaxu Master's composure with a lethal harmonic snap that reveals every secret agent in his train.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "At your resonant command, two baggage porters freeze out of human cadence—unmasking disguised Face Dancers instantly before Moneo's guards drag them into iron restraint.",
                        "next": "b4_a07_e22",
                    },
                    {
                        "text": "The senior Master staggers backward clutching his ears as the sharp Voice note shatters his calm, leaving a bitter blood-feud smoldering inside every Tleilaxu embassy across the Imperium.",
                        "next": "b4_a07_e23",
                    },
                    {
                        "text": "Even under full vocal shock the Master refuses to betray one hidden whisper—that Tleilaxu breeders have nearly solved how to grow melange without sandworms, threatening your final lever.",
                        "next": "b4_a07_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e15",
        "title": "Moneo's Terror of the Blind Future",
        "prose": (
            "Late afternoon shadows stretch across Tuono's low terrace where Moneo finally breaks decades "
            "of courtly restraint. His voice trembles—not from fear of your anger, which he has survived "
            "for a lifetime, but from sheer dread of a universe his master can no longer see. If Ixian "
            "no-rooms multiply alongside Siona's invisible blood, assassins may plot behind every wall "
            "and starships may vanish beyond the God Emperor's peace. He begs you to crush the blind "
            "engines while your immense weight still holds the galaxy motionless."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Tell Moneo that an empire which survives only under one god's watchful eye is already a tomb waiting to collapse.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo bows his silver head against the warm stone balustrade as thirty-five centuries of your patience finally pierce his fear; peace was never the prize, only the dry pressure before explosion.",
                        "next": "b4_a07_e23",
                    },
                    {
                        "text": "A dry sob catches in Moneo's throat as he protests that billions will die in chaos once the Golden Peace breaks, questioning whether survival justifies unleashing blind anarchy.",
                        "next": "b4_a07_e24",
                    },
                    {
                        "text": "Hearing your defense of blindness, Moneo remembers Siona's defiant jaw in the Citadel court—and realizes with piercing sorrow that his daughter's rebellion has always been your secret triumph.",
                        "next": "b4_a07_e17",
                    },
                ],
            },
            {
                "text": "Remind Moneo that your own prescience once imprisoned Paul Muad'Dib, and blindness is the sole gift worth dying for.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The invocation of Muad'Dib stills Moneo's trembling fingers; he looks upon your massive sandtrout body with fresh tragic awe, grasping the unbearable loneliness of knowing every tomorrow.",
                        "next": "b4_a07_e24",
                    },
                    {
                        "text": "Moneo steps back uneasily at the words 'worth dying for,' terrified that your sudden embrace of blindness signals you have already chosen the hour of your own execution.",
                        "next": "b4_a07_e17",
                    },
                    {
                        "text": "In the hush after you speak, Moneo quietly resolves to stay beside you on the Royal Road even if Siona's hidden ambush waits ahead—binding fatherly grief to unwavering loyalty.",
                        "next": "b4_a07_e23",
                    },
                ],
            },
            {
                "text": "Reassure Moneo that you will keep strict imperial licensing over Ixian no-rooms until the Guild yields.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Orderly bureaucratic procedure restores color to Moneo's cheeks; he drafts charter clauses restricting every blind chamber to registered tribute vaults under Fish Speaker inspection.",
                        "next": "b4_a07_e17",
                    },
                    {
                        "text": "Even as Moneo nods gratefully, you taste ash behind your teeth—tightening imperial paperwork around no-rooms only teaches clever Ixians to build smaller, dirtier units further underground.",
                        "next": "b4_a07_e23",
                    },
                    {
                        "text": "Siona later laughs harshly when informants report your licensing compromise, telling her followers that even an immortal worm instinctively tries to tax the air before suffocating.",
                        "next": "b4_a07_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e16",
        "title": "Sanctioning the Forbidden Craft",
        "prose": (
            "'Never smash the lockpick forged by your sharpest prisoner; buy the workshop, stamp it with "
            "the royal seal, and teach him to build fleets.' — The Stolen Journals. Beneath Tuono's dry "
            "portico, the Ixian Technocrat Council's chief emissary kneels before your Royal Cart expecting "
            "either Butlerian flames or confiscatory tribute. Instead, an imperial charter crystal rests "
            "between your vestigial hands—granting Ix secret royal protection to scale their mechanical "
            "no-rooms into planetary shields and deep-space vessels, provided they build what the Guild fears most."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Grant Ix full Imperial dispensation to expand no-room engineering in return for building blind navigation machines.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Ixian envoy receives the charter crystal with trembling hands, realizing that your secret patronage just legalized the greatest technological leap since the Butlerian Jihad.",
                        "next": "b4_a07_e24",
                    },
                    {
                        "text": "Moneo whispers a grave objection as the seal glows—granting formal dispensation for navigation machines will trigger fierce fury from the Bene Gesserit and orthodox priesthoods alike.",
                        "next": "b4_a07_e17",
                    },
                    {
                        "text": "Beneath his grateful bow, the Ixian already calculates vast profits—unaware that your charter guarantees Ix will become the engine that shatters every centralized empire forever.",
                        "next": "b4_a07_e18",
                    },
                ],
            },
            {
                "text": "Attach a spice-tribute bond to the charter so Ixian no-ships remain funded directly from your bridal treasury.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The promise of direct melange capital ignites fierce zeal across the Ixian delegation; they pledge to launch full prototype hulls before the next imperial harvest cycle closes.",
                        "next": "b4_a07_e17",
                    },
                    {
                        "text": "The envoy balks at tying Ixian workshops so overtly to the Tyrant's purse, warning that rival Houses will accuse Ix of trading Hwi Noree for dirty imperial coin.",
                        "next": "b4_a07_e18",
                    },
                    {
                        "text": "Moneo logs the golden bond transfer with quiet irony—you are paying your own assassins' homeworld in sacred melange to manufacture the ships that will render melange optional.",
                        "next": "b4_a07_e24",
                    },
                ],
            },
            {
                "text": "Keep the Ixian charter unwritten and oral, letting deniable whispers push their laboratories forward without parchment proof.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The seasoned diplomat understands at once: no written edict means no Butlerian witch-hunt, leaving Ixian subterranean forges free to perfect blind hulls in shadowy quiet.",
                        "next": "b4_a07_e18",
                    },
                    {
                        "text": "Without an imperial seal, the envoy hesitates nervously, fearing Fish Speaker inquisitors could still burn Ixian freighters and claim they never heard any spoken pardon.",
                        "next": "b4_a07_e24",
                    },
                    {
                        "text": "Keeping the compact invisible to imperial clerks satisfies Moneo's protocol while quietly seeding doubt—the Ixians suspect you want them exposed should the Guild resist.",
                        "next": "b4_a07_e17",
                    },
                ],
            },
            {
                "text": "[MENTAT] Embed a mandatory open-architecture clause inside the Ixian patent so no single cartel can monopolize no-rooms.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your surgical legal geometry forces modular crystal interfaces across every licensed emitter—guaranteeing that after the Scattering begins, even frontier worlds can assemble blind sanctuaries without Ixian kings.",
                        "next": "b4_a07_e24",
                    },
                    {
                        "text": "The Ixian ambassador winces sharply at losing exclusive patent control, arguing that open specifications will let Tleilaxu and rogue smugglers undercut Ixian craft within a generation.",
                        "next": "b4_a07_e17",
                    },
                    {
                        "text": "Moneo smiles faintly for the first time all afternoon—seeing that you have neutralized Ix's ambition for a new monopoly at the exact moment you liberated its invention.",
                        "next": "b4_a07_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e17",
        "title": "The Orange Tank in Tuono's Dust",
        "prose": (
            "'Behold the supreme pilot of ten thousand stars: a bloated fish pickled in borrowed spice, "
            "begging a worm for air.' — Fragment from Dar-es-Balat. In the sun-baked stone courtyard "
            "of ancient Tuono, heavy suspensor sleds lower a massive pressurized plaz tank humming "
            "with amber melange gas. Inside, a third-stage Spacing Guild Steersman floats with elongated "
            "skull and webbed fingers pressed anxiously against the curved glass. Its translator speaker "
            "crackles through dry desert air as Fish Speaker drums fall utterly silent."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Strip away diplomatic courtesies and tell the floating Steersman bluntly that his species stands at extinction's rim.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Orange gas swirls violently as the Steersman recoils from the glass; stripped of comforting court euphemisms, the mutated Navigator finally opens its narrow prescient gaze to the abyss ahead.",
                        "next": "b4_a08_e01",
                    },
                    {
                        "text": "The translator box crackles with outraged Guild arrogance, declaring that no Imperium can trade, eat, or govern without Heighliners guided by Guild Navigators.",
                        "next": "b4_a08_e02",
                    },
                    {
                        "text": "Moneo watches the Steersman's tiny dark eyes dart frantically toward the hidden Ixian emissaries along the wall—confirming the Guild already fears its indispensability is hollow.",
                        "next": "b4_a04_e01",
                    },
                ],
            },
            {
                "text": "Invite the Steersman to cast his spice-sight forward fifty years and report what greets his clouded mind.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Inside the amber tank the Steersman spasms in sudden terror—every shipping corridor beyond Rakis dissolves into a lightless wall of blind bloodlines and silent Ixian voids.",
                        "next": "b4_a08_e02",
                    },
                    {
                        "text": "The Navigator snarls electronically that your immense prescient shadow deliberately obscures Guild vision, accusing you of manufacturing blindness solely to extort higher transport tariffs.",
                        "next": "b4_a04_e01",
                    },
                    {
                        "text": "As the Steersman probes the dark horizon, he collides with Siona's unseen trail passing outside the courtyard wall—and shudders at a blankness even the Worm did not create.",
                        "next": "b4_a08_e01",
                    },
                ],
            },
            {
                "text": "Remind the Guild politely that you have fed their tanks for three millennia and now ask only that they learn to walk.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unexpected paternal gravity stills the thrashing fins inside the tank; for the first time in centuries a Guild Steersman listens to the Tyrant without reflexive defensive venom.",
                        "next": "b4_a04_e01",
                    },
                    {
                        "text": "The Steersman's metallic speaker replies with frigid suspicion, insisting that a predator who speaks kindly to his livestock has already sharpened the butcher's blade.",
                        "next": "b4_a08_e01",
                    },
                    {
                        "text": "Moneo records the exchange with quiet awe, recognizing that you are offering the proudest cartel in human history one last bridge across its own evolutionary doom.",
                        "next": "b4_a08_e02",
                    },
                ],
            },
            {
                "text": "[VOICE] Resonate directly through the tank's plaz shell so the Steersman feels your ultimatum inside his spice-saturated nerves.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Standing waves ripple visibly through the amber vapor; the Steersman presses both webbed palms flat against the glass in total submission, begging to know what price buys survival.",
                        "next": "b4_a08_e01",
                    },
                    {
                        "text": "The acoustic shock trips two pressure alarms on the suspensor sled, forcing Guild attendants to scramble with emergency gas valves before their fragile master suffocates in Tuono's dust.",
                        "next": "b4_a08_e02",
                    },
                    {
                        "text": "Shaken out of millennia of complacency, the Steersman's open speaker leaks a panicked dispatch code summoning Guild engineers immediately to negotiate with Ix.",
                        "next": "b4_a04_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e18",
        "title": "Accounting the Last Spice Hoard",
        "prose": (
            "Beside the humming orange tank, you command your clerks to project the true planetary "
            "melange ledger onto Tuono's limestone wall. For three thousand years Rakis has been green "
            "save for your walled Sareer, and not a single wild sandworm survives outside your own "
            "enormous flesh. The Guild Steersman stares through swirling spice-gas at stark columns of "
            "declining vaults. When your body finally breaks, centuries of Famine Times will starve "
            "every melange tank dry before new worms ever rise again."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Trace the exact depletion year where Guild tanks choke dry after your death unless navigation divorces melange.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Arithmetic strips away ten millennia of Guild mysticism; the Steersman floats motionless in stunned horror as his own calculations confirm total suffocation within two generations of your fall.",
                        "next": "b4_a08_e02",
                    },
                    {
                        "text": "Guild accountants beside the sled denounce the figures as imperial forgery, clinging desperately to rumors of hidden Sareer reserves that could sustain Heighliner lanes forever.",
                        "next": "b4_a08_e03",
                    },
                    {
                        "text": "Hwi watches the cold numbers march across the limestone and grips her cloak tightly, realizing that even your eventual murder is already itemized in your survival ledger.",
                        "next": "b4_a04_e02",
                    },
                ],
            },
            {
                "text": "Offer the Guild one final hoard from your hidden desert vaults solely to bankroll Ixian machine navigation.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Desperate greed and survival instinct fuse inside the amber tank; the Steersman accepts the conditional hoard, agreeing to funnel Guild gold directly into Ixian navigation foundries.",
                        "next": "b4_a08_e03",
                    },
                    {
                        "text": "Senior Guild representatives bristle at taking charity tied to their own professional obsolescence, demanding unrestricted spice access with no Ixian strings attached.",
                        "next": "b4_a04_e02",
                    },
                    {
                        "text": "Hwi notices the Ixian envoy smiling faintly behind a sandstone pillar—your melange bribe just transformed the Guild from Ix's fiercest censor into its richest paying patron.",
                        "next": "b4_a08_e02",
                    },
                ],
            },
            {
                "text": "Remind the Steersman that your hidden hoards belong to future desert tribes unless the Guild proves useful to humanity.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The desert-born cadence wakes primitive dread in the off-world pilots; realizing you owe no loyalty to star-bound merchants, the Steersman hastens to ask for realistic terms.",
                        "next": "b4_a04_e02",
                    },
                    {
                        "text": "The Navigator's speaker sneers that rustic Fremen ghosts cannot pilot Heighliners between galaxies, betting that imperial commerce will collapse long before the last tank empties.",
                        "next": "b4_a08_e02",
                    },
                    {
                        "text": "Your mention of buried hoards quietly plants a rumor that will ignite treasure hunts across Rakis for a thousand years—keeping human hunger alive long after Tuono turns to dust.",
                        "next": "b4_a08_e03",
                    },
                ],
            },
            {
                "text": "[MENTAT] Project the full Famine Times commodity collapse and prove only mechanical pathfinders can survive the drought.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your ruthless logistic proof maps every planetary famine, stalled granary, and stranded fleet; defeated by airtight math, the Steersman signals his council to open Ixian design bids.",
                        "next": "b4_a08_e02",
                    },
                    {
                        "text": "Hwi flinches at the icy serenity with which you recite coming centuries of hunger, asking softly whether anyone can truly guide humanity without weeping for the starving.",
                        "next": "b4_a08_e03",
                    },
                    {
                        "text": "Even the Guild's own Mentat-clerks whisper in stunned despair—your projection leaves them no dignified retreat except surrendering ten thousand years of prescient privilege to Ixian brass.",
                        "next": "b4_a04_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e19",
        "title": "Anatomy of an Evolutionary Cul-de-Sac",
        "prose": (
            "You roll closer until the spice-scented warmth of your sandtrout hide fogs the lower rim "
            "of the Guild tank. Through swirling orange haze you study the Steersman's vestigial legs, "
            "fish-like mouth, and hypertrophied cranium—the price of surrendering human adaptability to "
            "a single chemical drug from a single world. Siona watches from the shadowed archway with "
            "fierce desert disgust, comparing the trapped mutant inside glass to every complacent courtier "
            "who traded freedom for safe imperial corridors."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_siona",
        "options": [
            {
                "text": "Diagnose the Steersman aloud as a warning to humanity against trading wild adaptability for safe prescient cages.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona nods slowly from the archway, hating your cruelty yet unable to deny the lesson floating in orange gas—any species tethered to one prophet or one drug invites slaughter.",
                        "next": "b4_a08_e03",
                    },
                    {
                        "text": "The Steersman lashes its long limbs against the tank glass in humiliated rage, accusing the giant worm-emperor of hypocrisy while wearing four tons of inhuman carapace himself.",
                        "next": "b4_a08_e04",
                    },
                    {
                        "text": "Your brutal honesty cuts both ways: Siona silently observes that you diagnosed your own monstrous sacrifice just as starkly as you dissected the mutated Navigator.",
                        "next": "b4_a04_e03",
                    },
                ],
            },
            {
                "text": "Acknowledge your shared tragedy with the Navigator—two monsters warped by melange so ordinary humans need never repeat it.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silence falls heavy across the dry stone court as the Steersman stops thrashing; recognizing a kindred exile inside your grey scales softens Guild defiance into somber realism.",
                        "next": "b4_a08_e04",
                    },
                    {
                        "text": "Siona scoffs loudly from the shaded stone wall, refusing to feel pity for gilded monsters who locked ten thousand worlds inside stagnant tribute schedules.",
                        "next": "b4_a04_e03",
                    },
                    {
                        "text": "Moved despite itself, the Steersman's metallic voice whispers a haunting question—when both worm and navigator vanish, will blind machines remember mercy better than gods did?",
                        "next": "b4_a08_e03",
                    },
                ],
            },
            {
                "text": "Point directly toward Siona and reveal that her unborn children will navigate space without ever kneeling to a tank.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Steersman strains toward the shadowed archway and recoils violently—his spice-fogged vision sees nothing standing there at all, proving the biological end of Guild supremacy.",
                        "next": "b4_a04_e03",
                    },
                    {
                        "text": "Siona glares fiercely at you for exposing her before alien spies, hand dropping to her crysknife hilt as Guild attendants frantically scramble to record her physical likeness.",
                        "next": "b4_a08_e03",
                    },
                    {
                        "text": "That single blinded glance seals the Guild's surrender far faster than threats—if an ordinary human woman can erase herself from a Steersman's sight, the old cosmos is already dead.",
                        "next": "b4_a08_e04",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Link briefly with the Steersman's limited spice-trance and show him the empty stars after Heighliners fail.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "For three unbearable seconds you flood his narrow oracle mind with the full weight of dark, silent starlanes; gasping through orange vapor, the Steersman consents immediately to Ixian navigation engines.",
                        "next": "b4_a08_e03",
                    },
                    {
                        "text": "The vast surge of your three-millennia sight nearly ruptures the weaker pilot's neural lattice, leaving his attendants shouting frantically as the translator speaker dies in white static.",
                        "next": "b4_a08_e04",
                    },
                    {
                        "text": "Even inside the shared vision, you glimpse a sliver of the Steersman's secret hope—that mechanical navigators will free future Guild scions to breathe clean air outside amber glass again.",
                        "next": "b4_a04_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e20",
        "title": "The Ixian Compass Beyond Butlerian Taboo",
        "prose": (
            "Now the trap closes cleanly under Tuono's dry sky. Before the quivering orange tank, "
            "you summon the Ixian technocrats forward and lay down an unthinkable command: the Spacing "
            "Guild must fund and deploy Ixian mechanical navigation machines capable of guiding Heighliners "
            "across foldspace without a single drop of melange. Gasps erupt from conservative courtiers "
            "who hear the ancient Butlerian commandment—'Thou shalt not make a machine in the likeness "
            "of a human mind'—shattering on the God Emperor's own lips."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Declare that a compass does not counterfeit a human soul, and command Guild and Ix to build foldspace engines.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your crisp philosophical distinction cuts the religious knot cleanly; relieved Ixian masters step beside the orange tank to present their non-sentient mathematical pathfinders to the shaken Guild.",
                        "next": "b4_a08_e04",
                    },
                    {
                        "text": "Orthodox observers and Fish Speaker clerics recoil in sharp scandal, murmuring that clever semantics cannot hide the shadow of forbidden thinking machines creeping back into starships.",
                        "next": "b4_a08_e05",
                    },
                    {
                        "text": "Moneo notes how deftly you framed the law—by separating mechanical navigation from conscious thought, you let humanity scatter across the dark without reviving ancient machine tyranny.",
                        "next": "b4_a04_e04",
                    },
                ],
            },
            {
                "text": "Give the Guild ten days to sign the Ixian navigation contract or face permanent embargo on Rakis.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Faced with instant starvation of every active Navigator tank, the Guild council capitulates on the spot, instructing its stewards to draft joint engineering charters with Ix before sunset.",
                        "next": "b4_a08_e05",
                    },
                    {
                        "text": "The Steersman's metallic voice roars that coercing the Guild in public view invites instant panic across every CHOAM trade world, risking planetary food riots before dawn.",
                        "next": "b4_a04_e04",
                    },
                    {
                        "text": "Coercion buys signatures yet breeds venomous resentment—the Guild envoys begin whispering to Bene Gesserit listeners about accelerating the Tyrant's fall before Ix owns the stars.",
                        "next": "b4_a08_e04",
                    },
                ],
            },
            {
                "text": "Let Moneo mediate a quiet technical covenant between Ixian craftsmen and Guild mathematicians away from court clerics.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo shepherds both delegations into Tuono's cool stone cellar with seamless bureaucratic grace, transforming an explosive heresy into a dull, unstoppable logistics treaty.",
                        "next": "b4_a04_e04",
                    },
                    {
                        "text": "Stripped of your immediate terrifying presence, Guild lawyers bog the Ixian craftsmen down in endless liability clauses meant to stall prototype navigation flights for decades.",
                        "next": "b4_a08_e04",
                    },
                    {
                        "text": "Away from the priests' ears, Guild mathematicians confess they already secretly tested Ixian telemetry on unmanned probes—their public horror was pure theatrical bargaining.",
                        "next": "b4_a08_e05",
                    },
                ],
            },
            {
                "text": "[VOICE] Pronounce the Butlerian dispensation with the full majesty of three millennia, silencing every priest and Guild delegate.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Your layered ancestral resonance rings off Tuono's ancient walls like bronze bells; priests bow in hushed reverence while the Guild Steersman yields ten millennia of star-monopoly without another word.",
                        "next": "b4_a08_e04",
                    },
                    {
                        "text": "The staggering vocal weight leaves two older court scribes bleeding faintly from the nose, reminding Moneo that absolute command always bruises the fragile mortals forced to carry it.",
                        "next": "b4_a08_e05",
                    },
                    {
                        "text": "In the stunned stillness that follows, an Ixian master lifts his eyes with sudden terrifying clarity—knowing the God Emperor just handed Ix the keys to an ungovernable universe.",
                        "next": "b4_a04_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e21",
        "title": "Hwi's Plea for the Mutated Pilots",
        "prose": (
            "After the harsh ultimatum ends, Guild attendants drape heavy sun-cloths over the amber "
            "tank to cool their shaken Steersman. Hwi Noree lingers beside the damp condensation valves, "
            "her dark eyes filled with aching sorrow as she watches the trapped creature drift weakly "
            "behind scratched plaz. Turning back toward your Royal Cart, she speaks in a voice soft "
            "enough for only you to hear: must every necessary lesson of the Golden Path be beaten into "
            "frightened beings with the iron lash of extinction?"
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_hwi",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Confess to Hwi that gentle persuasion failed ten thousand empires, and only terror shakes parasites awake.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi listens without interrupting as centuries of bloodless stagnation pass through your quiet summary; grief stays in her eyes, yet she accepts that you chose harshness out of terrible devotion.",
                        "next": "b4_a08_e05",
                    },
                    {
                        "text": "She places a trembling palm against the dusty wheel-guard, protesting that anyone who speaks so calmly of terror risks forgetting that survival means nothing when kindness dies first.",
                        "next": "b4_a08_e06",
                    },
                    {
                        "text": "Through the thin sun-cloth, a Guild attendant overhears your grim confession and shivers—realizing the God Emperor truly does not hate the Guild; he is brutally pruning it to live.",
                        "next": "b4_a04_e05",
                    },
                ],
            },
            {
                "text": "Grant Hwi's mercy by assuring the Steersmen sanctuary pensions and gradual transition alongside Ixian pilots.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Warm gratitude lights Hwi's face as Guild representatives hear the generous transition clause, easing panic across the delegation and binding their engineers to honest cooperation.",
                        "next": "b4_a08_e06",
                    },
                    {
                        "text": "Hardline Fish Speaker officers mutter at the concession, warning that softening deadlines lets the proud Guild stall mechanical navigation until your grip finally loosens.",
                        "next": "b4_a04_e05",
                    },
                    {
                        "text": "Inside the shaded tank the Steersman watches Hwi bow in thanks and understands instantly why Ix built her—her compassion just wrested better terms from the Worm than ten fleets could.",
                        "next": "b4_a08_e05",
                    },
                ],
            },
            {
                "text": "Ask Hwi gently whether she weeps for the trapped Navigator or for the boy imprisoned inside your sandtrout skin.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears spill freely down Hwi's cheeks as she whispers 'For both of you,' pressing her brow lightly against the dry brass rail in an intimacy no royal chronicler could comprehend.",
                        "next": "b4_a04_e05",
                    },
                    {
                        "text": "Startled by the sudden mirror turned on her own heart, Hwi steps back beneath the sun-cloth, fearing her tenderness only deepens the loneliness you must carry to Tuono.",
                        "next": "b4_a08_e05",
                    },
                    {
                        "text": "Watching from the shadowed colonnade, an Ixian liaison scribbles furiously on a wax slate—convinced Hwi's quiet empathy has fractured the Tyrant's granite armor at last.",
                        "next": "b4_a08_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e22",
        "title": "Siona Reads the Star-Charts of Exile",
        "prose": (
            "Along a quiet stone parapet above Tuono's outer cisterns, Siona Atreides unrolls a stolen "
            "Guild astrogation sheet beside a charcoal sketch of an Ixian no-ship hull. Dry evening wind "
            "tugs at her dark tunic while Duncan Idaho watches from the lower stair, torn between his "
            "old Atreides loyalty and his loathing of your monstrous reign. For the first time, Siona "
            "traces outward past the mapped Imperium—seeing blank stars where navigation machines, "
            "no-rooms, and her invisible blood can vanish beyond any future emperor."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Tell Siona that the true desert is no longer Rakis alone, but the uncharted black beyond the old Imperium.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fremen blood answers inside Siona's chest despite her hatred of you; her fingers trace the empty rim of the chart as the ancient desert ethic expands to embrace infinite galaxies.",
                        "next": "b4_a08_e06",
                    },
                    {
                        "text": "Siona crumples the corner of the parchment, snapping that you stole the real desert from her ancestors and now offer cold void to justify three thousand years of tyranny.",
                        "next": "b4_a08_e07",
                    },
                    {
                        "text": "From the lower stair Duncan hears your desert metaphor and blinks in uneasy recognition—it carries the exact wild ring of Paul Muad'Dib before thrones poisoned the air.",
                        "next": "b4_a04_e06",
                    },
                ],
            },
            {
                "text": "Challenge Siona to keep Duncan alive after the Scattering begins, for old honor will still be needed among blind ships.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A sharp flash of surprise softens Siona's dark gaze toward the swordmaster below; without admitting agreement, she tucks the star-chart safely inside her desert sash.",
                        "next": "b4_a08_e07",
                    },
                    {
                        "text": "Duncan steps up two stairs with bristling anger, roaring that he needs no matchmaking blessing from a worm-tyrant who has murdered hundreds of his earlier ghola selves.",
                        "next": "b4_a04_e06",
                    },
                    {
                        "text": "Both rebels exchange a stunned glance after you speak—suspecting you foresaw their private alliance even though Siona's silhouette remains completely invisible to your oracle sight.",
                        "next": "b4_a08_e06",
                    },
                ],
            },
            {
                "text": "Warn Siona that breaking the Guild monopoly will unleash centuries of violent diaspora before new worlds settle.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona squares her shoulders against the dry parapet wind and accepts the bloody cost with stark clarity—better a wild, dangerous explosion among the stars than docile extinction in a pen.",
                        "next": "b4_a04_e06",
                    },
                    {
                        "text": "Duncan frowns sharply at your calm forecast of upheaval, demanding why an emperor supposedly devoted to peace spent three millennia priming a galaxy-wide detonation.",
                        "next": "b4_a08_e06",
                    },
                    {
                        "text": "Your sober warning strips away Siona's last romantic illusion about easy revolution, forging her from a bitter street conspirator into a leader hard enough to survive your death.",
                        "next": "b4_a08_e07",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Invoke the old water-discipline of Sietch Tabr to bless Siona's unseen trail into the deep void.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The forgotten Chakobsa cadence strikes Siona like hot Sareer wind; involuntarily she answers with the ancient Fremen gesture of water-brotherhood, accepting her burden as Shai-Hulud's free heir.",
                        "next": "b4_a08_e06",
                    },
                    {
                        "text": "Siona jerks her hand back as if burned by the archaic tongue, furious that the dead desert's rhythms still echo through your voice after millennia of green imperialism.",
                        "next": "b4_a08_e07",
                    },
                    {
                        "text": "Standing below the parapet, Duncan closes his eyes at the unmistakable Fremen accent—remembering Stilgar's sietch and realizing at last that the Worm never stopped being a desert child.",
                        "next": "b4_a04_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e23",
        "title": "The Covenant of the Blind Ships",
        "prose": (
            "As twilight cools Tuono's carved stone plaza, three seals rest side by side on a portable "
            "slate table: the silver helix of Ix, the blue spice-ring of the Spacing Guild, and the "
            "golden Atreides hawk held in Moneo's steady grip. Fish Speaker torches flare along the "
            "mudbrick walls while Guild envoys affix their reluctant signet to the navigation-machine "
            "charter—trading ten thousand years of absolute monopoly for one final spice endowment and "
            "the bitter chance to survive the coming Famine Times."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Witness the triple seal in austere silence and order the first blind navigation hulls laid down immediately.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo stamps the hawk cleanly into warm wax while Ixian and Guild envoys sign without delay; in a single quiet stroke, the monopoly that bound humanity for ten millennia breaks forever.",
                        "next": "b4_a08_e07",
                    },
                    {
                        "text": "A Guild negotiator hesitates with stylus hovering above the crystal slate, protesting that rushing production before trial cycles invites catastrophic misjumps in uncharted foldspace.",
                        "next": "b4_a08_e08",
                    },
                    {
                        "text": "Torchlight catches a silent nod passing between the Ixian artificer and Guild factor—united by sheer fear of you, the two old rivals already plan how to build ships you cannot track.",
                        "next": "b4_a04_e07",
                    },
                ],
            },
            {
                "text": "Reserve a permanent share of every future blind ship registry for the Fish Speaker bureaucracy.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo inserts the imperial registry clause cleanly, calming anxious Fish Speaker commanders who feared the Ixian treaty might leave your empire's provincial garrisons stranded.",
                        "next": "b4_a08_e08",
                    },
                    {
                        "text": "Both Ixian and Guild envoys object sharply to permanent Fish Speaker inspectors aboard experimental hulls, arguing that priestess-bureaucrats will choke engineering freedom.",
                        "next": "b4_a04_e07",
                    },
                    {
                        "text": "Even as the ink dries, you foresee that Fish Speaker clerks will eventually lose their grip on those blind ships—carrying your rituals outward into wild frontier branches of the Scattering.",
                        "next": "b4_a08_e07",
                    },
                ],
            },
            {
                "text": "Release one public copy of the charter to CHOAM and the Bene Gesserit so no cabal can bury the breakthrough.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Before midnight fast couriers carry the explosive news across the Imperium; the Sisterhood, CHOAM houses, and frontier guilds realize simultaneously that the starlanes are opening to everyone.",
                        "next": "b4_a04_e07",
                    },
                    {
                        "text": "Guild delegates erupt in cold fury at the breach of diplomatic confidentiality, warning that publicizing mechanical navigation will crash Heighliner bond values before sunrise.",
                        "next": "b4_a08_e07",
                    },
                    {
                        "text": "Moneo dispatches the public copies with quiet admiration—once ten thousand worlds know blind ships can be built, no assassin or successor can ever close that door again.",
                        "next": "b4_a08_e08",
                    },
                ],
            },
            {
                "text": "[MENTAT] Audit the charter's hidden penalty schedules and strip out the Guild's secret sabotage clause before sealing.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your instantaneous legal scan catches an embedded indemnity loop meant to stall Ixian shipyards in arbitration for forty years; red-faced Guild clerks erase the clause under Moneo's cold gaze.",
                        "next": "b4_a08_e07",
                    },
                    {
                        "text": "Exposing the petty Guild trickery in open torchlight humiliates the senior envoy before Ixian witnesses, poisoning courtesy even as the tightened treaty locks into force.",
                        "next": "b4_a08_e08",
                    },
                    {
                        "text": "As the corrected charter seals, Moneo notices a subtle spark of respect in the Ixian master's eyes—your razor audit just guaranteed their navigation machines will actually leave dry-dock.",
                        "next": "b4_a04_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a07_e24",
        "title": "Dusk Over the Wedding Stones of Tuono",
        "prose": (
            "'When the blind ship sails, the invisible daughter walks free, and the bride waits beneath "
            "gathering clouds, the Tyrant's work is almost done.' — Final Margin Note of the Tuono Roll. "
            "Violet dusk settles across ancient Tuono Village as workmen finish raising the pale bridal "
            "canopy above dry flagstones. The Guild Steersman's tank has departed in humbled silence; the "
            "Ixian no-rooms hum under imperial license; dark rainclouds bruise the horizon toward the "
            "Idaho River bridge. Beside your cart, Hwi Noree rests one warm hand on the cold brass rail "
            "while Moneo watches the distant storm."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Turn your face toward Hwi beneath the bridal canopy and savor this last dry twilight before the Royal Road.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi smiles softly through the gathering dusk, speaking neither of Guilds nor empires as cool evening breeze lifts the pale wedding silk—giving the trapped boy inside you one unhurried hour of peace.",
                        "next": "b4_a08_e08",
                    },
                    {
                        "text": "Moneo clears his throat gently beside the lantern post, reminding you that storm-fronts over the river gorge demand immediate departure schedules and updated Fish Speaker bridge guards.",
                        "next": "b4_a08_e01",
                    },
                    {
                        "text": "Even as you linger beside Hwi's warmth, the smell of approaching wet thunder prickles along your sandtrout hide—warning that the sky above the Idaho River is already sharpening its blade.",
                        "next": "b4_a04_e08",
                    },
                ],
            },
            {
                "text": "Command Moneo to seal the final Dar-es-Balat crystal transcripts before the wedding procession mounts the Royal Road.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo bows deeply with grave lucidity, accepting your vault keys so the Stolen Journals will sleep inside an Ixian-shielded crypt until distant centuries are brave enough to read them.",
                        "next": "b4_a08_e01",
                    },
                    {
                        "text": "Hwi looks up from the brass rail in sudden chill alarm, sensing that archiving your final confessions on the eve of your wedding reads less like celebration than a testament.",
                        "next": "b4_a04_e08",
                    },
                    {
                        "text": "As Moneo secures the crystal satchel, he glances once toward the darkened ridge where Siona vanished—silent witness to a father and emperor completing the same unbearable reckoning.",
                        "next": "b4_a08_e08",
                    },
                ],
            },
            {
                "text": "Leave Siona's path open along the shadowed cliffs and let blind chance govern the final stretch toward Tuono.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A wild exhilaration stirs beneath your ancient carapace as you refuse to patrol the storm-lit ridges—handing the closing chapter of your reign over to the very freedom you bred.",
                        "next": "b4_a04_e08",
                    },
                    {
                        "text": "Moneo's shoulders droop under sudden heavy age; he obeys your order without arguing, yet every line of his face mourns the reckless mercy inviting an ambush onto the bridal bridge.",
                        "next": "b4_a08_e08",
                    },
                    {
                        "text": "Hwi traces the darkened horizon beside you in quiet courage, refusing to flee the road even as lightning flickers faintly above the high suspension span over the Idaho River.",
                        "next": "b4_a08_e01",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast one last sweeping gaze across the fractured horizon—and rejoice where Siona and the blind ships erase tomorrow.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Where once stretched one suffocating metallic corridor of extinction, billions of unreadable stars now shimmer in joyous darkness—your Golden Path holds, and for the first time you can let go.",
                        "next": "b4_a08_e08",
                    },
                    {
                        "text": "The sheer vastness of the newly blinded futures floods your ancient nerves with bittersweet vertigo; Hwi catches your tremor and steadies her hand against your cart until the wind subsides.",
                        "next": "b4_a08_e01",
                    },
                    {
                        "text": "Just beyond the bright edge of tomorrow's veil, one unseeable shadow moves across wet stone above the gorge—and you smile in the dark, welcoming the surprise you spent three millennia earning.",
                        "next": "b4_a04_e08",
                    },
                ],
            },
        ],
    },
]
