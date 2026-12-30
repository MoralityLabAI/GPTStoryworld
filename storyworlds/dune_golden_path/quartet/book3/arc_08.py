#!/usr/bin/env python3
"""Book III (Children of Dune) · Arc 08: Blood in Neutral Sanctuary, Duncan's Sacrifice, Stilgar's Rebellion & The Poisoned Corrino Wedding.

24 bespoke SweepWeave 0.1.9 encounters (b3_a08_e01 .. b3_a08_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b3_a08_e01",
        "title": "The Neutral Curtains of Sietch Tabr",
        "prose": (
            "\"Neutrality is the last luxury of men who still believe the storm remembers their old treaties.\" "
            "—from the Mentat Notebooks of Duncan Idaho. "
            "Heavy goat-hair rugs muffle the dry whisper of moisture traps as Duncan Idaho enters Sietch Tabr's sanctuary cavern, Tleilaxu metal eyes catching the amber glowglobes. "
            "Beneath the carved truce-arch, Stilgar sits rigid among his veteran Fedaykin while Javid's perfumed Jacurutu attendants lounge near the hanging spice-lamps, watching every shadow for treason against Alia's throne."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Salute Stilgar in strict Fremen desert form while cataloguing every blade and doorway in the sanctuary.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar answers the ancient fist-to-brow greeting with quiet relief, yet Duncan's sweeping glance has already measured the exact seven paces separating Javid's silk-robed throat from the sanctuary rug's edge.",
                        "next": "b3_a08_e09",
                    },
                    {
                        "text": "Javid's temple guards shift irritably as Duncan bows to the old desert forms, murmuring loud enough for the Naib to hear that antique rituals no longer shield suspects from Arrakeen.",
                        "next": "b3_a08_e10",
                    },
                    {
                        "text": "While Stilgar bows back in ceremonial courtesy, Duncan notes how the Naib's left thumb rubs an old burn scar—betraying a man already suffocating beneath the weight of his own truce.",
                        "next": "b3_a08_e11",
                    },
                ],
            },
            {
                "text": "Challenge Javid's armed escort at the threshold for sullying neutral stone with Alia's temple steel.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan's sharp rebuke freezes the temple wardens mid-stride, forcing Javid to wave his bodyguards back toward the curtains while Fremen onlookers nod grimly at the ghola's unforgiving eye for custom.",
                        "next": "b3_a08_e10",
                    },
                    {
                        "text": "Stilgar rises abruptly and orders both Duncan and the priest to keep peace beneath his roof, his clipped rebuke exposing how desperately he clings to the fragile fiction of neutrality.",
                        "next": "b3_a08_e11",
                    },
                    {
                        "text": "Javid smiles thinly and obeys with exaggerated humility, letting Duncan catch the glint of a concealed needle-ring beneath the priest's sleeve that proves Alia never respected sanctuary law at all.",
                        "next": "b3_a08_e09",
                    },
                ],
            },
            {
                "text": "Speak softly of old Caladan campaigns to test whether Stilgar still recognizes the danger inside Alia.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mention of Paul's first desert nights softens the hard lines around Stilgar's mouth, drawing a heavy sigh that confirms the Naib's heart still aches for the house Alia is devouring.",
                        "next": "b3_a08_e11",
                    },
                    {
                        "text": "Stilgar shuts down the reminiscence with stony formality, insisting that dead memories cannot feed the tribes or excuse breaking the Regent's lawful seal inside a sanctuary of peace.",
                        "next": "b3_a08_e09",
                    },
                    {
                        "text": "The moment Duncan invokes Paul Muad'Dib's name, two of Stilgar's own young water-guards exchange uneasy glances—revealing that Qizarate informers have already penetrated even the Naib's inner household.",
                        "next": "b3_a08_e10",
                    },
                ],
            },
            {
                "text": "[MENTAT] Compute the precise behavioral fracture point where Stilgar's Fremen honor must override his Regency oath.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan enters swift Mentat projection, mapping Stilgar's loyalty tree to its brutal root: neither warnings nor pleas will move the Naib, only a blood-violation that leaves rebellion his sole survival.",
                        "next": "b3_a08_e09",
                    },
                    {
                        "text": "The glacial equation brings a bitter taste of sapho-ghost to Duncan's tongue as every clean escape branch collapses into zero, condemning him to die by his oldest friend's own crysknife.",
                        "next": "b3_a08_e11",
                    },
                    {
                        "text": "Hidden inside the probability lattice sits one chilling anomaly: Javid's smug posture shows he expects Stilgar to arrest Duncan tonight, making the priest's own arrogance the perfect fulcrum for murder.",
                        "next": "b3_a08_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e02",
        "title": "Javid's Perfumed Warrant",
        "prose": (
            "Sweet Jacurutu musk cuts sharply across the clean ozone and cinnamon odor of Sietch Tabr as Javid unrolls an ivory-sealed Regency scroll beside the coffee brazier. "
            "Alia's secret lover smirks over his gold-trimmed robe, addressing Duncan as a stray husband who forgot his collar while hinting to Stilgar that rebellious sietches soon lose their water allotments. "
            "Beneath the polite diplomatic cadence lies a naked boast: Javid expects to sleep in Alia's bed before morning and see Duncan's ghola body silenced."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Mock Javid's Jacurutu heritage aloud so every desert-born witness recalls the ancient water-stealers' curse.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan's cold naming of Fondak and the water-thieves drains the color from Javid's cheeks, while three grizzled Tabr elders spit softly onto the stone floor in ancient desert disgust.",
                        "next": "b3_a08_e10",
                    },
                    {
                        "text": "Javid recovers with oily poise, reminding the assembly that Lady Alia personally elevated his priesthood above dusty desert superstitions and that insulting her envoy invites the Qizarate's iron rod.",
                        "next": "b3_a08_e11",
                    },
                    {
                        "text": "Under Duncan's barb, Javid's hand darts briefly toward a hidden amulet beneath his sash—exposing an illicit signal-transponder linked straight to Alia's assassin ornithopters circling beyond the rock rim.",
                        "next": "b3_a08_e12",
                    },
                ],
            },
            {
                "text": "Accept the ivory scroll calmly and demand Stilgar witness every treasonous clause written in Alia's hand.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar leans forward over the low table, reading the harsh seizure-orders in silence as the veins along his sun-baked temples swell with unmistakable anger against the Arrakeen bureaucrats.",
                        "next": "b3_a08_e11",
                    },
                    {
                        "text": "Javid snatches the parchment back before Stilgar reaches the final seal, accusing Duncan of twisting lawful imperial decrees to sow sedition among obedient desert tribes.",
                        "next": "b3_a08_e12",
                    },
                    {
                        "text": "Though the ink bears Alia's imperial ring, Duncan recognizes the jagged, gluttonous slant of old Baron Harkonnen's script buried in the margins—proof the Abomination now dictates state warrants directly.",
                        "next": "b3_a08_e10",
                    },
                ],
            },
            {
                "text": "Step smoothly within striking reach of Javid's brazier to gauge whether his guards react with combat speed.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan drifts two paces forward with silent Ginaz footwork; the temple guards blink half a heartbeat too late, confirming Javid's soft palace bodyguards could never intercept a true swordmaster's draw.",
                        "next": "b3_a08_e12",
                    },
                    {
                        "text": "Stilgar's palm slaps the stone bench with a crack like a maula shot, warning Duncan that any weapon drawn inside the sanctuary curtains turns Tabr's whole guard against him.",
                        "next": "b3_a08_e10",
                    },
                    {
                        "text": "As Duncan crowds the brazier, Javid does not flinch toward his guards at all—he gazes smugly at Stilgar instead, proving he relies entirely on the Naib's conservative honor as armor.",
                        "next": "b3_a08_e11",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Shift weight onto your front heel in a micro-feint that reads Javid's nervous system before drawing steel.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A quarter-inch drop of Duncan's shoulder triggers an involuntary flinch along Javid's collarbone, mapping the exact blind angle to his carotid artery while looking like a casual shift of stance.",
                        "next": "b3_a08_e10",
                    },
                    {
                        "text": "Stilgar's desert-honed eyes catch the subtle prana-bindu coiled beneath Duncan's cloak, hardening the Naib's jaw in sudden dread as he senses his old friend preparing an irreversible act.",
                        "next": "b3_a08_e12",
                    },
                    {
                        "text": "Even through the feint, Javid whispers Alia's pet name for Duncan with venomous relish, inadvertently confirming that the possessed Regent sent her lover specifically to break Duncan's ghola pride.",
                        "next": "b3_a08_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e03",
        "title": "The Naib's Frozen Balance",
        "prose": (
            "Away from the main hall, blue spice-oil lamps cast jagged rock shadows across Stilgar's private council alcove, where faded Fedaykin pennants hang motionless beside brass water-rings. "
            "Stilgar rests his weathered forearms across his knees, torn between forty years of fierce desert freedom and the iron habit of obeying Paul Muad'Dib's surviving sister. "
            "Every word from Arrakeen smells of rot and Harkonnen cruelty, yet Stilgar still fears that drawing his crysknife against the Regency will shatter Fremen unity into bloody tribal ruin."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Remind Stilgar how Paul chose him for stubborn honesty rather than blind bureaucratic obedience.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's knuckles tighten around his water-rings as pride briefly lights his dark eyes, acknowledging that Muad'Dib never asked a true Naib to bow before perfumed priests and spies.",
                        "next": "b3_a08_e11",
                    },
                    {
                        "text": "The Naib shakes his grizzled head bitterly, answering that Paul also left him sworn to protect the royal twins and keep the tribes from tearing Arrakis apart in civil slaughter.",
                        "next": "b3_a08_e12",
                    },
                    {
                        "text": "As Stilgar defends his oath to Muad'Dib's house, he glances unconsciously toward the sealed vault holding Ghanima's childhood toys—proving love for the twins is the true shackle holding him still.",
                        "next": "b3_a08_e13",
                    },
                ],
            },
            {
                "text": "Press the evidence of Alia's Abomination directly into Stilgar's hands and demand he summon the desert Naibs.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar studies the intercepted purge-lists and Jacurutu ledgers with growing horror, muttering an ancient protective prayer against the demon that has nested inside Paul's little sister.",
                        "next": "b3_a08_e12",
                    },
                    {
                        "text": "He shoves the spice-paper folios back across the carpet, insisting that a Fremen Naib does not judge Bene Gesserit mysteries or plunge ten thousand innocent water-bearers into war on Mentat whispers.",
                        "next": "b3_a08_e13",
                    },
                    {
                        "text": "Even while rejecting open revolt, Stilgar quietly slips one purge-list into his stillsuit belt—showing he already suspects Tabr's sanctuary days are numbered despite his stubborn public denial.",
                        "next": "b3_a08_e11",
                    },
                ],
            },
            {
                "text": "Concede his right to neutrality so Stilgar reveals what hidden threshold would finally make him ride to war.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Disarmed by the unexpected respect, Stilgar confesses softly that only a direct blood-stain upon Tabr's neutral ground or the peril of his tribe's honor could break his covenant of peace.",
                        "next": "b3_a08_e13",
                    },
                    {
                        "text": "Stilgar reads the concession as quiet defeat and closes the audience early, leaving the sanctuary air heavy with the dangerous illusion that patience alone will outlast Alia's madness.",
                        "next": "b3_a08_e11",
                    },
                    {
                        "text": "His candid reply hands Duncan the exact blueprint of his own doom: Stilgar will never break first, which means someone he loves must force the blade straight into his hand.",
                        "next": "b3_a08_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e04",
        "title": "Mentat Calculus of a Necessary Murder",
        "prose": (
            "In a narrow rock gallery smelling of damp basalt and cold spice-coffee, Duncan Idaho rests his palms against the stone and lets his Tleilaxu-restored mind strip away sentiment. "
            "Alia, the woman he once loved with fierce ghola devotion, is gone—drowned beneath the Baron's laughing shade while Javid feeds her paranoia. "
            "If Duncan simply rides away, Stilgar will hesitate in neutral comfort until Alia's death squads encircle Sietch Tabr; only one terrible lever remains inside Duncan's reach."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Commit fully to killing Javid under truce so Alia's wrath seals every road back to peaceful submission.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A serene Zensunni clarity settles across Duncan's chest as the lethal sequence locks together: Javid's spilled blood will ignite Alia's fury, leaving Stilgar nowhere to flee except open desert rebellion.",
                        "next": "b3_a08_e12",
                    },
                    {
                        "text": "Old Atreides honor rebels inside Duncan's memory against defiling a friend's sanctuary roof, momentarily tightening his breath as he weighs a swordmaster's code against a collapsing empire.",
                        "next": "b3_a08_e13",
                    },
                    {
                        "text": "Tracing the aftermath to its third order reveals a darker irony: Alia will mourn Javid less than her wounded pride, turning her vengeance toward Ghanima's Corrino wedding twice as fast.",
                        "next": "b3_a08_e14",
                    },
                ],
            },
            {
                "text": "Search the Mentat lattice for any bloodless gambit that spares Duncan's life while still waking Stilgar.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan tests forty non-lethal variations—kidnapping Javid, forging a Regency decree, staging an ambush outside Tabr—and watches each collapse with mathematical precision before Stilgar's stubborn neutrality.",
                        "next": "b3_a08_e13",
                    },
                    {
                        "text": "Clinging to survival clouds his focus until footsteps scrape outside the rock arch, reminding him how little time remains before Javid departs safely for Arrakeen with his spies.",
                        "next": "b3_a08_e14",
                    },
                    {
                        "text": "One startling truth emerges from every failed bloodless model: Stilgar still loves Duncan too much to obey his counsel, yet will obey Fremen death-law the instant Duncan forces his blade.",
                        "next": "b3_a08_e12",
                    },
                ],
            },
            {
                "text": "Encode a final secret message to Lady Jessica explaining why Duncan chose treason and death in Tabr.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Using old Caladan cipher-marks, Duncan scratches three brief lines onto a tiny moisture-seal tag and slips it to a loyal desert boy bound for the northern smugglers.",
                        "next": "b3_a08_e14",
                    },
                    {
                        "text": "Writing the farewell pierces Duncan's stoic armor with sharp memory of Alia's laughter before the Baron claimed her, nearly costing him the icy detachment needed for the chamber ahead.",
                        "next": "b3_a08_e12",
                    },
                    {
                        "text": "The courier boy pockets the tag without blinking and murmurs a Bene Gesserit recognition phrase—confirming Jessica's hidden network is already watching Tabr's exits for the spark Duncan intends to strike.",
                        "next": "b3_a08_e13",
                    },
                ],
            },
            {
                "text": "[MENTAT] Run a three-move sacrifice proof pairing Javid's execution with two calibrated insults against Stilgar's Fremen pride.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Every joint of the human trap snaps into razor focus: kill Javid to burn the bridge to Alia, strike Stilgar's honor once to wake his fury, twice to force the killing blow.",
                        "next": "b3_a08_e12",
                    },
                    {
                        "text": "The perfection of the proof leaves Duncan cold to the marrow, because he already knows the exact sound of Stilgar's grief when the Naib understands how cleanly he was steered.",
                        "next": "b3_a08_e14",
                    },
                    {
                        "text": "At the edge of his projection flickers a quiet realization: by dying twice for House Atreides, the Tleilaxu ghola finally proves his soul belongs neither to the tanks nor to Alia.",
                        "next": "b3_a08_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e05",
        "title": "The Hypnotic Lock Behind Ghanima's Eyes",
        "prose": (
            "\"To survive an Abomination's household, a child may have to bury half her soul beneath a lock whose key only the dead remember.\" "
            "—from Princess Irulan's Secret Lectures. "
            "Far across the dust-hazed basin in Arrakeen Keep, golden afternoon light slants through plastiglass louvers onto Ghanima's motionless face. "
            "Alia circles the nine-year-old girl like a gleaming hawk, probing the airtight post-hypnotic conviction that Leto died in the deep erg—knowing that if Leto lives, her Regency is already doomed."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Sustain Ghanima's rigid hypnotic wall with flat grief so Alia detects zero flicker of hidden conspiracy.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima recites the Laza tiger attack in a hollow, tear-scorched monotone that passes every micro-muscular test, forcing Alia to step back with frustrated suspicion rather than actionable certainty.",
                        "next": "b3_a08_e13",
                    },
                    {
                        "text": "Alia catches the slight unnatural symmetry in the girl's breathing and slams her palm against the chair arm, demanding to know why no Atreides twin weeps so neatly for her brother.",
                        "next": "b3_a08_e14",
                    },
                    {
                        "text": "Holding the hypnotic seal steady reveals an eerie echo inside Alia's own cadence—a greasy, masculine gloating beneath her velvet soprano that proves the Baron himself is directing this interrogation.",
                        "next": "b3_a08_e15",
                    },
                ],
            },
            {
                "text": "Direct Ghanima's trance toward fierce hatred of House Corrino to feed Alia's appetite for a bloody wedding.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "When Ghanima hisses that she will drink Farad'n's blood for Wensicia's tigers, a cruel smile curves Alia's painted lips, blinding the Regent to the deeper loyalty buried under the girl's trance.",
                        "next": "b3_a08_e14",
                    },
                    {
                        "text": "Alia's eyes narrow as she hears too much polished vengeance in a child's throat, prompting her to double the temple wardens guarding the nursery corridor and restrict Irulan's visits.",
                        "next": "b3_a08_e15",
                    },
                    {
                        "text": "Even as Ghanima's fierce oath satisfies Alia's bloodlust, Irulan notices the girl's fingers trace an old Fremen water-sign on her lap—proof the buried trigger-phrase remains safely untouched.",
                        "next": "b3_a08_e13",
                    },
                ],
            },
            {
                "text": "Let Irulan interrupt the questioning with ceremonial bridal measurements before Alia stumbles upon the trigger-word.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan glides in bearing bolts of Corrino gold silk and a cool Bene Gesserit reminder of the Landsraad timetable, smoothly prying Alia's feverish focus away from Ghanima's strained mind.",
                        "next": "b3_a08_e15",
                    },
                    {
                        "text": "Alia snaps at Irulan with sudden terrifying venom, warning the former empress that one more unsolicited intrusion into royal family counsel will see her sealed inside the palace vaults.",
                        "next": "b3_a08_e13",
                    },
                    {
                        "text": "As Irulan drapes the bridal silk across Ghanima's shoulders, Alia's gaze lingers greedily on the neckline—revealing she already imagines how a Corrino wedding corpse will look in royal gold.",
                        "next": "b3_a08_e14",
                    },
                ],
            },
            {
                "text": "[VOICE] Layer a subtle Bene Gesserit cadence beneath Ghanima's replies that lulls Alia's predatory suspicion without tripping the trance.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Measured sub-harmonic resonance wraps every syllable Ghanima utters, soothing the frantic clamor inside Alia's skull until the Regent dismisses the room convinced Leto's bones lie whitening in the erg.",
                        "next": "b3_a08_e13",
                    },
                    {
                        "text": "Alia's own Sisterhood training snaps awake mid-sentence, triggering a jagged glare as she accuses Ghanima of parroting Lady Jessica's old acoustic tricks to hide a brother's trail.",
                        "next": "b3_a08_e15",
                    },
                    {
                        "text": "The resonant tone unexpectedly makes Alia flinch and clutch her temple, exposing how tenuously her fractured ego holds back the roaring ancestral horde whenever Voice strikes her unguarded nerves.",
                        "next": "b3_a08_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e06",
        "title": "Irulan's Watch at the Nurseries",
        "prose": (
            "Tall basalt columns shadow the Keep's nursery arcade, where Princess Irulan pours pale spice-tea with hands that never tremble despite the Qizarate spies posted behind every lattice. "
            "For nine years she has guarded Paul and Chani's twins with a quiet devotion no Corrino courtier would believe; now only Ghanima sits across from her, locked inside an icy self-hypnosis while Alia grows stranger by the hour. "
            "Outside the arched balcony, trumpets rehearse the imperial fanfare for Prince Farad'n's arrival."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Test Ghanima gently with neutral desert idioms to confirm her mind remains whole beneath the hypnotic lock.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima answers each quiet Fremen proverb with lucid poise, letting Irulan verify that the child's core identity stands unbroken even while her conscious mind genuinely mourns a dead twin.",
                        "next": "b3_a08_e14",
                    },
                    {
                        "text": "One careless phrase brushes too close to the night of the tigers, making Ghanima's teacup rattle sharply against its saucer while a listening maidservant cranes her neck beside the doorway.",
                        "next": "b3_a08_e15",
                    },
                    {
                        "text": "Through the careful banter, Irulan realizes Ghanima herself planted a secondary suggestion—to slay Farad'n on the wedding night—meaning both Alia and the bride plan murder at the same altar.",
                        "next": "b3_a08_e16",
                    },
                ],
            },
            {
                "text": "Adopt haughty Corrino formality in front of the servants so Alia's informants report only harmless wedding vanity.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan discourses smoothly on imperial hemline customs and Kaitain silverware until the hidden Qizarate listeners grow bored and drift down the corridor, buying precious unobserved minutes.",
                        "next": "b3_a08_e15",
                    },
                    {
                        "text": "Ghanima's Fremen pride bristles at the hollow court chatter, drawing a biting retort about water-fat Corrino rituals that briefly draws Alia's patrolling captain back to the nursery arch.",
                        "next": "b3_a08_e16",
                    },
                    {
                        "text": "While fussing over heirloom brooches, Irulan notices a fresh drop of resin beneath the tea-tray rim—proving Alia's servants have already swapped the nursery dishes for monitored poison-test ware.",
                        "next": "b3_a08_e14",
                    },
                ],
            },
            {
                "text": "Confront Alia's looming presence in the doorway and invoke imperial law to keep the bride under Corrino chaperonage.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan cites the Great Convention with glacial dignity, compelling Alia to smile stiffly before her own attendants and leave Ghanima inside the nursery for one final guarded evening.",
                        "next": "b3_a08_e16",
                    },
                    {
                        "text": "Alia laughs with a coarse, unsettling bark that chills the gallery, telling Irulan that Great Convention parchment burns quickly once the Regent signs a betrothal warrant.",
                        "next": "b3_a08_e14",
                    },
                    {
                        "text": "Standing face to face with the Regent, Irulan catches the faint sweet tang of concentrated spice-essence on Alia's breath—confirming she is dosing heavily just to drown out her inner voices.",
                        "next": "b3_a08_e15",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch a protective harmonic across the nursery threshold that compels the Qizarate spies to overlook Irulan's silent hand-signs.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's tranquil vocal cadence lulls the corridor guards into drowsy inattention while her fingers swiftly sign a warning to Ghanima: drink nothing offered from Alia's golden ewer tomorrow.",
                        "next": "b3_a08_e14",
                    },
                    {
                        "text": "A senior temple acolyte trained against minor Sisterhood compulsion stiffens at the resonance, forcing Irulan to break the cadence abruptly before her warning reaches its final clause.",
                        "next": "b3_a08_e16",
                    },
                    {
                        "text": "Ghanima's eyes answer Irulan's silent sign with startling ancestral wisdom, revealing that Chani's inner memory already watches over the girl even through the locked curtain of her hypnosis.",
                        "next": "b3_a08_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e07",
        "title": "The Baron's Whisper Beneath the Gold Veil",
        "prose": (
            "Behind three sealed plasteel doors in the Regent's private spice-vault, Alia presses her forehead against the cool obsidian mirror while Baron Vladimir Harkonnen's bloated chuckle rolls through her skull. "
            "Every time she shuts her eyes, he urges her to savor the exquisite symmetry ahead: bring Farad'n Corrino to Arrakeen as Ghanima's bridegroom, slip slow venom into the bridal toast, and watch House Atreides and House Corrino choke together. "
            "Meanwhile, no courier has returned from Javid at Sietch Tabr, sharpening the Baron's venomous impatience."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Fight back against the Baron's gloating counsel and seek Paul's quieter voice amid the ancestral clamor.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For three agonizing heartbeats Alia wrenches her trembling fingers off the poison ledger, remembering the loyal child who once killed the Baron with a gom jabbar rather than obeying him.",
                        "next": "b3_a08_e15",
                    },
                    {
                        "text": "The Baron roars with mocking delight and floods her vision with a hundred shrieking ancestors until Alia begs him to silence them, trading away another sliver of her vanishing sovereignty.",
                        "next": "b3_a08_e16",
                    },
                    {
                        "text": "Beneath the Baron's roaring voice, a chilling silence answers where Paul's echo should stand—confirming her brother's memory refuses to rescue a sister who sold her throne to Harkonnen spite.",
                        "next": "b3_a08_e09",
                    },
                ],
            },
            {
                "text": "Embrace the Baron's ruthless wedding plot to secure the Regency before desert rebels can rally.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia straightens before the obsidian glass with cold, triumphant poise, signing the secret kitchen transfer that places Harkonnen-trained apothecaries beside the wedding wine-jars.",
                        "next": "b3_a08_e16",
                    },
                    {
                        "text": "Her sudden swagger knocks over a blue spice-chalice across the velvet carpet, making two entering priestesses freeze in terror at the gross, masculine sneer twisting their saint's face.",
                        "next": "b3_a08_e09",
                    },
                    {
                        "text": "Even as the Baron applauds her cleverness, a faint flash of residual foresight warns Alia that her lover Javid is already walking into a cold swordmaster's blade inside Sietch Tabr.",
                        "next": "b3_a08_e15",
                    },
                ],
            },
            {
                "text": "Order immediate scout-ornithopters toward Sietch Tabr to verify Javid's safety before finalizing the bridal poison.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's crisp dispatch sends three silent patrol thopters skimming across the night erg, putting her Qizarate commanders on alert just as trouble erupts inside Stilgar's caves.",
                        "next": "b3_a08_e09",
                    },
                    {
                        "text": "The Baron sneers at her sentimental anxiety over a Jacurutu lover, distracting her long enough that her trusted steward misreads the dispatch cipher and delays the desert wing.",
                        "next": "b3_a08_e15",
                    },
                    {
                        "text": "Sending scouts to Tabr strips away half the palace's own night-watch, unintentionally leaving the Keep's cedar storage corridors poorly guarded while Irulan investigates the wedding chests.",
                        "next": "b3_a08_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e08",
        "title": "The Secret Crysknife in the Bridal Chest",
        "prose": (
            "Beneath the Keep's arched linen vaults, where cedar oil struggles against the dry smell of Arrakeen dust, Princess Irulan lifts the heavy lid of Ghanima's ceremonial bridal trunk. "
            "Folded between gold-threaded Corrino mantles lie two damning relics from opposing conspiracies: a black-sheathed crysknife hidden by Ghanima herself for Farad'n's heart, and a tiny blown-glass phial of colorless chaumas venom slipped into the trim by Alia's secret attendants. "
            "Footsteps echo down the stone stairs just beyond the iron grate."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Swap Alia's colorless chaumas phial with harmless distilled rosewater while leaving Ghanima's hidden blade untouched.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's nimble fingers complete the exchange in four breathless seconds, lowering the cedar lid without a creak before the patrolling temple warden's glowglobe sweeps past the iron grate.",
                        "next": "b3_a08_e16",
                    },
                    {
                        "text": "A single drop of bitter toxin smears Irulan's thumb as she seals the decoy stopper, forcing her to neutralize the burn through prana-bindu while bluffing calmly past the suspicious guard.",
                        "next": "b3_a08_e09",
                    },
                    {
                        "text": "Examining the phial's etched stopper reveals a guild-smuggler mark from Salusa Secundus, hinting that someone inside Alia's own court plans to frame House Corrino for the poison as well.",
                        "next": "b3_a08_e10",
                    },
                ],
            },
            {
                "text": "Remove Ghanima's concealed crysknife so the hypnotized child cannot slaughter Farad'n before the truth emerges.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan wraps the milky unfixed blade cleanly inside her sash, buying precious time to reason with Farad'n and preserve the last fragile bridge between Atreides and Corrino blood.",
                        "next": "b3_a08_e09",
                    },
                    {
                        "text": "Removing the weapon leaves a faint indentation in the folded silk that Ghanima's eagle-sharp Fremen eyes will spot immediately, threatening to fracture the girl's hard-won trust in Irulan.",
                        "next": "b3_a08_e10",
                    },
                    {
                        "text": "As Irulan lifts the crysknife, she feels an unfamiliar warmth along the hilt—realizing Ghanima never hid it merely for vengeance, but to cut herself free if Alia tried to seize her.",
                        "next": "b3_a08_e16",
                    },
                ],
            },
            {
                "text": "Leave both lethal relics undisturbed and memorize their exact positions to expose Alia before the Landsraad envoys.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan closes the trunk with untouched seals and retreats into the shadows, holding devastating forensic proof that can shatter Alia's legitimacy the instant Farad'n's witnesses enter the Keep.",
                        "next": "b3_a08_e10",
                    },
                    {
                        "text": "Leaving the poison in place gambles every life at the high table on perfect timing, chilling Irulan's spine as Alia's grinning apothecary enters the vault moments later to inspect his work.",
                        "next": "b3_a08_e16",
                    },
                    {
                        "text": "Watching from behind a linen press, Irulan sees the apothecary retrieve not one phial but three—proving the bridal chest was merely a backup cache beside a far deadlier banquet plot.",
                        "next": "b3_a08_e09",
                    },
                ],
            },
            {
                "text": "[MENTAT] Deduce the poison's slow-release formula from its meniscus viscosity and trace which banquet course Alia intends to lace.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "One tilt beneath the dim vault lamp identifies delayed elacca-residuum that activates only in spiced wine, handing Irulan the exact course and antidote sequence needed to thwart the assassination.",
                        "next": "b3_a08_e16",
                    },
                    {
                        "text": "The intense analytical pause costs three vital seconds, forcing Irulan to flatten against the cold stone pillar while a lantern beam grazes the hem of her blue Bene Gesserit sleeve.",
                        "next": "b3_a08_e10",
                    },
                    {
                        "text": "Recognizing the rare Giedi Prime compounding signature confirms Irulan's worst dread: no Arrakeen priest brewed this venom—only Baron Harkonnen's resurrected memory knows how to mask it from poison-snoopers.",
                        "next": "b3_a08_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e09",
        "title": "Javid's Throat Beneath the Sanctuary Arch",
        "prose": (
            "\"When an old friend walks into a house of truce with a naked blade, know that he has already chosen his own grave beside his victim.\" "
            "—from The Fremen Codex of Sietch Tabr. "
            "Beneath the carved sandstone lintel forbidding bloodshed, Javid turns with a sneer to summon his temple guards—and finds Duncan Idaho already inside his reach. "
            "With terrifying Ginaz economy, Duncan catches the priest's silken sleeve while Stilgar's Fedaykin freeze around the oil braziers, knowing one heartbeat separates ancient neutrality from irreversible war."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Drive the hidden blade cleanly through Javid's throat before a single temple guard can cry alarm.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silver steel flashes once beneath the amber glowglobes; Javid collapses soundlessly across the sanctuary carpet as shocked Fremen elders gasp aloud, watching Tabr's fragile truce drown in crimson.",
                        "next": "b3_a08_e17",
                    },
                    {
                        "text": "Javid's dying hand claws wildly at Duncan's crimson cloak and triggers a belt-chime, sending frantic Qizarate attendants lunging backward through the hanging rugs toward the outer rock tunnels.",
                        "next": "b3_a08_e18",
                    },
                    {
                        "text": "As Javid's wide eyes glaze over in disbelief, Duncan glimpses not fear of death but sheer outrage that a mere ghola dared execute the Abomination's favored consort on sacred ground.",
                        "next": "b3_a08_e19",
                    },
                ],
            },
            {
                "text": "Announce Javid's Jacurutu crimes to the whole cavern before delivering the fatal swordmaster's stroke.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan proclaims Javid's betrayal of the twins and his secret beds in Arrakeen before striking once, leaving every warrior beneath the arch burning with shame that they ever tolerated the priest.",
                        "next": "b3_a08_e18",
                    },
                    {
                        "text": "Speaking first gives Javid half a second to wrench free a poisoned needle, grazing Duncan's wrist before the ghola's return slash silences the Jacurutu spy forever on the rugs.",
                        "next": "b3_a08_e19",
                    },
                    {
                        "text": "The public indictment achieves something deadlier than secrecy: Stilgar realizes fifty Fremen witnesses just heard Alia's lover branded a water-stealer, making polite silence before Arrakeen impossible.",
                        "next": "b3_a08_e17",
                    },
                ],
            },
            {
                "text": "Disarm Javid's escort in the same fluid arc so the execution stands as Duncan's act alone.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Two temple wardens hit the sandstone unconscious from blunt pommel blows before Javid even finishes falling, sparing Stilgar's own Fremen guards from spilling a single drop of Regency blood.",
                        "next": "b3_a08_e19",
                    },
                    {
                        "text": "Extending the arc lets a third attendant scramble behind a water pillar with a raised maula pistol, forcing Stilgar's men to draw crysknives and entangle Tabr directly in the melee.",
                        "next": "b3_a08_e17",
                    },
                    {
                        "text": "By sparing the lesser guards while slaying only Javid, Duncan ensures surviving witnesses will race straight back to Arrakeen and swear Stilgar watched Alia's lover butchered without lifting a finger.",
                        "next": "b3_a08_e18",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Execute a blinding prana-bindu lunging pivot that kills Javid before Stilgar can cross the chamber to intervene.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Duncan moves like a sandstorm gust through still air, severing Javid's spine before Stilgar's cry of protest finishes echoing off the vaulted basalt ceiling, sealing Tabr's fate in utter silence.",
                        "next": "b3_a08_e17",
                    },
                    {
                        "text": "The sheer inhuman velocity of the kill chills even grizzled Fedaykin veterans, momentarily making them recoil from Duncan as though a Tleilaxu weapon rather than an old friend stood beside them.",
                        "next": "b3_a08_e19",
                    },
                    {
                        "text": "Standing over the cooling corpse, Duncan lowers his blade with deliberate slowness so Stilgar sees every detail of the sacrifice: the ghola did not kill in rage, but with surgical mercy.",
                        "next": "b3_a08_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e10",
        "title": "Sanctuary Broken in Crimson",
        "prose": (
            "Dark arterial blood seeps across Sietch Tabr's woven sanctuary runner, filling the cool recycled air with iron steam that turns every Fremen face stony with ancestral dread. "
            "Duncan Idaho stands unhurried above Javid's sprawled purple silks, wiping his blade clean upon the dead priest's sleeve while Stilgar rises trembling beside the coffee brazier. "
            "Neutrality has died on the stone floor between them, yet Stilgar's hand hovers agonizingly beside his crysknife sheath, trapped by decades of brotherhood with Paul's swordmaster."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Tell Stilgar coldly that Alia will burn Sietch Tabr to ash whether he obeys her now or rebels.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan lays out Alia's vengeance with stark Mentat precision until Stilgar's Fedaykin murmur in grim agreement, realizing Javid's corpse has forever closed the path back to Arrakeen's mercy.",
                        "next": "b3_a08_e18",
                    },
                    {
                        "text": "Stilgar growls that he will send Duncan's head to Arrakeen in chains rather than start a civil war, desperately clutching one last doomed hope of appeasing the Regent.",
                        "next": "b3_a08_e19",
                    },
                    {
                        "text": "Even as Stilgar threatens arrest, his eyes keep flicking toward the fleeing temple servants—betraying that he already knows Alia never spares a Naib whose carpet drank her lover's blood.",
                        "next": "b3_a08_e20",
                    },
                ],
            },
            {
                "text": "Toss the bloodied knife onto the rug between them and dare Stilgar to enforce Fremen sanctuary law.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The blade clatters across the stained wool with a metallic ring that silences the whole cave; Stilgar's shoulders heave as old desert law clashes brutally against his love for Duncan.",
                        "next": "b3_a08_e19",
                    },
                    {
                        "text": "Instead of drawing his crysknife, Stilgar orders two guards to bind Duncan's wrists, refusing to play executioner for a man who once saved Paul Atreides from Harkonnen blades.",
                        "next": "b3_a08_e20",
                    },
                    {
                        "text": "Stilgar's refusal to strike seals Duncan's next bitter move: mere violation of sanctuary is not enough to break the Naib's paralysis—Duncan must wound Stilgar's deepest personal honor.",
                        "next": "b3_a08_e18",
                    },
                ],
            },
            {
                "text": "Whisper a plea in Chani's memory for Stilgar to take the tribe into the deep erg tonight.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Naming Chani pierces straight through Stilgar's bureaucratic mask, wringing a choked curse from his throat as grief for Paul's dead desert wife shakes his stubborn neutrality.",
                        "next": "b3_a08_e20",
                    },
                    {
                        "text": "Stilgar snaps back that Chani loved peace for her children and would never bless murdering a guest beneath Tabr's truce-stone, retreating furiously behind rigid legalism.",
                        "next": "b3_a08_e18",
                    },
                    {
                        "text": "Seeing Stilgar flinch at Chani's name confirms the tragic paradox: his devotion to the old Atreides ghosts keeps him paralyzed until Duncan forces him to act as a living Naib again.",
                        "next": "b3_a08_e19",
                    },
                ],
            },
            {
                "text": "[MENTAT] Read the exact tremor in Stilgar's jaw and gauge which personal insult will bypass his loyalty cleanly.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Micro-twitches along Stilgar's knuckles reveal that political arguments fail completely—only branding him a soft museum Fremen who cowers behind a woman's skirts can trigger his lethal desert reflex.",
                        "next": "b3_a08_e18",
                    },
                    {
                        "text": "Mapping his dearest comrade's psychological trigger-points like an enemy fortress fills Duncan's chest with quiet nausea, yet his silver eyes never blink away from the necessary cruelty.",
                        "next": "b3_a08_e20",
                    },
                    {
                        "text": "The Mentat scan also catches an unmistakable flash of comprehension in Stilgar's dark eyes: the Naib suspects Duncan is courting suicide, which means the first insult alone will not suffice.",
                        "next": "b3_a08_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e11",
        "title": "The First Insult to the Naib",
        "prose": (
            "Around the crimson pool of Javid's blood, thirty Fremen warriors stand frozen as stone pillars while Stilgar commands them to hold their blades and bind Duncan alive. "
            "Seeing the Naib still retreat behind Regency caution, Duncan steps forward over the corpse and delivers the first calculated lash across Stilgar's pride: calling him a museum Fremen, a water-fat palace dog grown too soft beneath Alia's velvet canopy to remember what a crysknife tastes like. "
            "Every warrior in Sietch Tabr inhales sharply at the taboo scorn."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Drive the first insult deeper by sneering that Stilgar sold Sietch Tabr's water-discipline for imperial silver.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Blood surges into Stilgar's weathered cheeks as two inches of milky crysknife slide clear of his sash, his tribal council whispering in alarm at the mortal challenge ringing off the stone.",
                        "next": "b3_a08_e19",
                    },
                    {
                        "text": "Stilgar forces the blade back into its scabbard with white-knuckled fury, roaring through clenched teeth that he sees through Duncan's Mentat game and will not murder an old comrade on command.",
                        "next": "b3_a08_e20",
                    },
                    {
                        "text": "Even while Stilgar resists the bait, his young Fedaykin stiffen in visible humiliation—meaning the Naib's own authority inside Tabr is already bleeding out with every second he stays silent.",
                        "next": "b3_a08_e21",
                    },
                ],
            },
            {
                "text": "Mock Stilgar's prized neutral sanctuary as a coward's burrow hiding behind Alia's Harkonnen skirts.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Linking Alia's throne to Baron Harkonnen's rot jolts Stilgar like an electric lash, tearing a low desert snarl from his throat as his feet automatically shift into a duelist's wide stance.",
                        "next": "b3_a08_e20",
                    },
                    {
                        "text": "Stilgar masters his breathing through forty years of harsh self-control, answering coldly that only a mad ghola slanders Muad'Dib's sister to buy himself a quick death.",
                        "next": "b3_a08_e21",
                    },
                    {
                        "text": "Behind the Naib's rigid facade, Duncan hears the slight hitch in Stilgar's voice whenever Alia's name is spoken—proving the Naib himself no longer trusts the Regent's sanity.",
                        "next": "b3_a08_e19",
                    },
                ],
            },
            {
                "text": "Hold Stilgar's furious gaze without flinching so he understands no jail cell will stop Duncan's provocation.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan stands empty-handed in the center of the rug, metallic eyes burning with terrible patience as Stilgar realizes locking him away will only let the scorn poison every guard in Tabr.",
                        "next": "b3_a08_e21",
                    },
                    {
                        "text": "Stilgar waves his warriors closer with desperate restraint, begging Duncan in a hoarse undertone to stop speaking before ancient Fremen blood-law strips both men of any choice.",
                        "next": "b3_a08_e19",
                    },
                    {
                        "text": "That whispered plea breaks Duncan's heart more sharply than any blade, yet confirms his terrifying arithmetic: Stilgar stands one unforgivable step away from breaking free of the Regency forever.",
                        "next": "b3_a08_e20",
                    },
                ],
            },
            {
                "text": "[VOICE] Infuse the taunt with the harsh cadence of an old desert challenge-cry that stirs every warrior's ancestral blood.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "The raw desert inflection resonates straight through Stilgar's bones, stripping away ten years of imperial court habit until the Naib trembles on the razor lip of unsheathing his tooth of Shai-Hulud.",
                        "next": "b3_a08_e19",
                    },
                    {
                        "text": "Stilgar catches the learned Bene Gesserit edge inside Duncan's tone and roars in bitter fury against witch-craft tricks, slamming his fist against a stone column instead of Duncan's chest.",
                        "next": "b3_a08_e21",
                    },
                    {
                        "text": "Every veteran Fedaykin along the cavern walls unconsciously shifts a hand to his own hilt, revealing that Tabr's true desert spirit was never dead—only waiting for someone to wake its rage.",
                        "next": "b3_a08_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e12",
        "title": "The Second Insult Beyond Forgiveness",
        "prose": (
            "Sweat beads along Stilgar's scarred brow as he battles his own trembling hand, still refusing to slay the ghola who shared Paul's fire in the deep bled. "
            "\"You want me to kill you, Duncan,\" Stilgar rasps softly, \"so I must flee into the desert.\" "
            "With cold tears hidden behind steel-gray Tleilaxu lenses, Duncan steps right inside the Naib's guard and delivers the second, unforgivable Fremen insult—striking Stilgar's face and defiling the honor of his wives and water-tribe before every watching warrior."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Strike Stilgar's cheek open-handed and drop all guard so Fremen amthal leaves him only the killing stroke.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The sharp crack of palm on sun-leathered skin ends every hesitation in the cavern; ancient Naib reflex erupts faster than thought, and Stilgar's crysknife clears its sheath in a blinding arc.",
                        "next": "b3_a08_e20",
                    },
                    {
                        "text": "Stilgar freezes for one agonized fraction of a breath as his own mind screams against the trap, yet twenty watching warriors leave him zero path back from public disgrace.",
                        "next": "b3_a08_e21",
                    },
                    {
                        "text": "As Stilgar's milky blade leaps upward, Duncan catches a sudden blinding clarity in the Naib's wet eyes—the exact instant friendship yields to grim gratitude for a gift paid in blood.",
                        "next": "b3_a08_e22",
                    },
                ],
            },
            {
                "text": "Spit the unforgivable desert curse against Stilgar's household water so Tabr's elders demand immediate blood.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "An outraged roar rolls from the tiered benches of Sietch Tabr; bound by sacred desert law before his entire tribe, Stilgar lunges forward with tears of wrath blinding his eyes.",
                        "next": "b3_a08_e21",
                    },
                    {
                        "text": "A young Fedaykin leaps ahead of Stilgar to defend his Naib's name, forcing Duncan to sweep the boy safely aside with a practiced Ginaz hip-throw so only Stilgar holds the fatal blade.",
                        "next": "b3_a08_e22",
                    },
                    {
                        "text": "By forcing the elders themselves to cry for blood-law, Duncan ensures Stilgar cannot later claim the killing was an accident—the whole sietch is now bound together in open defiance.",
                        "next": "b3_a08_e20",
                    },
                ],
            },
            {
                "text": "Whisper a quiet farewell beneath the brutal taunt so only Stilgar hears the love inside Duncan's betrayal.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "While the outer cavern hears only blistering scorn, Stilgar catches Duncan's faint murmur—\"Save the twins, old friend\"—right as desert muscle memory drives the crysknife home beneath Duncan's ribs.",
                        "next": "b3_a08_e22",
                    },
                    {
                        "text": "Hearing Duncan's tender undertone nearly wrecks Stilgar's lunge mid-thrust, turning a clean heart-strike into a ragged belly wound that prolongs both men's agony on the stained carpet.",
                        "next": "b3_a08_e20",
                    },
                    {
                        "text": "That hidden farewell transforms Stilgar's fury into a terrible cold clarity even before Duncan hits the floor: Alia took his friend's wife, his friend's sanity, and now his friend's second life.",
                        "next": "b3_a08_e21",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Guide your own torso straight onto Stilgar's rising crysknife so the Naib's hesitation cannot deflect a clean mortal stroke.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "With supreme swordmaster precision inverted into sacrifice, Duncan steps smoothly onto the milky point, sparing Stilgar a clumsy slaughter and sealing the Naib's rebellion in one decisive stroke.",
                        "next": "b3_a08_e20",
                    },
                    {
                        "text": "Stilgar feels the deliberate forward lean of Duncan's ribs against his hilt and cries out in anguished protest, realizing too late that his friend used Ginaz mastery to choose his own wound.",
                        "next": "b3_a08_e22",
                    },
                    {
                        "text": "Even as fiery cold spreads through Duncan's chest, he locks his fading gaze on Stilgar's trembling hand, proving that a ghola's finest fight was never killing enemies but freeing a friend.",
                        "next": "b3_a08_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e13",
        "title": "Steel Eyes Dimming on the Sietch Floor",
        "prose": (
            "\"Twice he gave his life for House Atreides: first against the Sardaukar steel of Arrakeen, and second against the deadlier mercy of a friend's hesitation.\" "
            "—from The Dune Chronicles by Harq al-Ada. "
            "Stilgar drops to both knees on the blood-soaked sanctuary carpet, cradling Duncan Idaho's slack shoulders while the whole cavern falls dead silent around Javid's stiff corpse. "
            "Duncan's Tleilaxu metallic eyes flicker dimly beneath the amber glowglobes as crimson foam touches his lips, leaving him barely breath enough for one last Mentat command."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Spend Duncan's final breath commanding Stilgar to raise the desert Naibs and strike before the Corrino wedding.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "\"Now you must rebel,\" Duncan whispers against Stilgar's ear; the Naib bows his bearded forehead over his dying brother and swears by Shai-Hulud that Alia's Regency ends before the new moon.",
                        "next": "b3_a08_e21",
                    },
                    {
                        "text": "Stilgar sobs hoarsely that Duncan paid too cruel a coin for an old man's waking, clutching the cooling tunic while his aides urgently warn that Javid's surviving scouts have already fled.",
                        "next": "b3_a08_e22",
                    },
                    {
                        "text": "As Duncan's breath stops, Stilgar discovers a tiny folded strip of spice-paper tucked inside the ghola's palm—listing every loyal sietch captain ready to march the instant Tabr's horns sound.",
                        "next": "b3_a08_e23",
                    },
                ],
            },
            {
                "text": "Urge Stilgar to send word to Lady Jessica and warn Irulan that Alia plans poison at Ghanima's marriage.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan forces out three urgent names—Jessica, Irulan, Ghanima—before stillness claims him, snapping Stilgar out of mourning into furious strategic motion across the sanctuary hall.",
                        "next": "b3_a08_e22",
                    },
                    {
                        "text": "A choking cough swallows half of Duncan's warning about the Corrino goblets, leaving Stilgar grimly piecing together the danger from fragmented syllables while the cavern erupts in shouting.",
                        "next": "b3_a08_e23",
                    },
                    {
                        "text": "Mentioning Alia's poison plot breaks the last ribbon of doubt among Tabr's watching priests, who rip the Regency gold bands from their sleeves before Duncan's metal eyes even close.",
                        "next": "b3_a08_e21",
                    },
                ],
            },
            {
                "text": "Let Duncan die with a quiet smile that absolves Stilgar of blood-guilt before all the watching Fedaykin.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan's bruised lips curve into the crooked grin Paul loved on Caladan, lifting the crushing shadow of murder from Stilgar's shoulders so the Naib rises clear-eyed and terrible in resolve.",
                        "next": "b3_a08_e23",
                    },
                    {
                        "text": "Seeing that gentle smile after two brutal insults wrenches a raw groan from Stilgar's chest, making him slam his bloody crysknife down beside Javid's skull in bitter self-reproach.",
                        "next": "b3_a08_e21",
                    },
                    {
                        "text": "Watching the Tleilaxu eyes go dark without hatred convinces even Tabr's most superstitious elders that Duncan Idaho died a true Fremen martyr rather than an imperial spy.",
                        "next": "b3_a08_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e14",
        "title": "Alia's Voice Against the Hypnotic Seal",
        "prose": (
            "In Arrakeen Keep's domed spice-gallery, fragrant blue vapor curls around gilded columns as Alia corners Ghanima alone after dismissing the trembling attendants. "
            "News of unrest in the northern erg has scraped Alia's nerves raw, and the Baron's voice inside her skull insists the nine-year-old girl hides a living brother behind her glassy calm. "
            "Alia lowers her chin, draws a deep prana-bindu breath, and drives full Reverend Mother Voice straight against Ghanima's post-hypnotic seal."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Anchor Ghanima's conscious mind inside Chani's fierce desert grief so the Voice finds only true mourning.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima absorbs the crushing acoustic compulsion without breaking, pouring genuine sorrow for a lost twin into her tears until Alia recoils, baffled by truth that tastes utterly unfeigned.",
                        "next": "b3_a08_e22",
                    },
                    {
                        "text": "Alia escalates the pitch until crystal wine-goblets vibrate along the sideboard, leaving Ghanima dizzy and bleeding faintly from one nostril as the hypnotic barrier strains near rupture.",
                        "next": "b3_a08_e23",
                    },
                    {
                        "text": "Beneath the relentless hammering of Alia's Voice, Ghanima senses a ragged crack in her aunt's own tone—proof that Baron Harkonnen's gross cadence is actively corrupting Alia's Sisterhood mastery.",
                        "next": "b3_a08_e24",
                    },
                ],
            },
            {
                "text": "Redirect Alia's probing commands toward hatred of Wensicia and Farad'n so she abandons hunting for Leto.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima spits Corrino names with venomous clarity, feeding the Baron's vindictive delight inside Alia until the Regent drops her interrogation and turns eagerly back to her wedding traps.",
                        "next": "b3_a08_e23",
                    },
                    {
                        "text": "The fierce outburst pleases Alia momentarily, yet prompts her to place a cold finger beneath Ghanima's chin and promise that a bride who hates too eagerly must be watched at the altar.",
                        "next": "b3_a08_e24",
                    },
                    {
                        "text": "Listening to Alia laugh at the prospect of Corrino blood confirms Irulan's silent fear from the doorway: the Regent intends to watch both Farad'n and Ghanima fall at the banquet.",
                        "next": "b3_a08_e22",
                    },
                ],
            },
            {
                "text": "Counter with rigid Fremen stillness and ask Alia directly why she fears a dead nine-year-old boy.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The quiet question strikes Alia like cold desert wind, breaking her hypnotic rhythm for two stunned seconds as sudden terror flashes behind her spice-saturated blue eyes.",
                        "next": "b3_a08_e24",
                    },
                    {
                        "text": "Stung to white rage, Alia strikes the armrest hard enough to splinter gilded cedar and orders Ghanima confined under triple guard until the Corrino wedding drums begin.",
                        "next": "b3_a08_e22",
                    },
                    {
                        "text": "Alia's violent overreaction exposes a truth she never meant to confess: desert reports of an impossibly fast sand-demon smashing her qanats have already reached the Keep and terrified the Baron.",
                        "next": "b3_a08_e23",
                    },
                ],
            },
            {
                "text": "[VOICE] Mirror Alia's exact harmonic frequency back through a Bene Gesserit null-tone to shatter her psychic probe harmlessly.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Ghanima replies on an inverted resonant pitch that cancels Alia's compulsion mid-air, sending the startled Regent stumbling half a pace backward while the girl's hypnotic seal stays pristine.",
                        "next": "b3_a08_e22",
                    },
                    {
                        "text": "Deflecting the Voice so skillfully convinces Alia that Lady Jessica trained Ghanima deeper than reported, tightening the net of Qizarate surveillance around Irulan and the nursery wing.",
                        "next": "b3_a08_e24",
                    },
                    {
                        "text": "The acoustic rebound briefly jars Alia's fractured mind, letting a raw Harkonnen curse slip out of her own mouth in front of two wide-eyed palace attendants peering through the silk screen.",
                        "next": "b3_a08_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e15",
        "title": "The Poisoned Goblet for Prince Farad'n",
        "prose": (
            "Deep inside the Keep's marble service pantry, silver wedding flagons gleam under cold suspensor lamps while Alia leans close over a shivering Qizarate cupbearer. "
            "Between her jeweled fingers rests an amber ampoule brewed from Baron Harkonnen's resurrected apothecary lore—a tasteless delayed chaumas designed to pass beneath every Landsraad poison-snooper until spiced Corrino wine unlocks it in Prince Farad'n's stomach. "
            "Beyond the arched scullery screen, Princess Irulan's soft footsteps pause beside a stack of brass trays."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_alia",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Have Irulan memorize the cupbearer's exact marking gesture so the poisoned goblet can be switched at the table.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "From the shadowed lattice, Irulan notes the faint nail-scratch Alia's servant etches beneath the lion-crested silver rim, securing an unmistakable visual key for the high table tomorrow.",
                        "next": "b3_a08_e23",
                    },
                    {
                        "text": "A stray copper ladle shifts beneath Irulan's hem with a dull clink, forcing her to retreat swiftly into the corridor before seeing which secondary flagon receives the backup dose.",
                        "next": "b3_a08_e24",
                    },
                    {
                        "text": "Watching Alia's hands carefully reveals a chilling twist: she coats the rim of Ghanima's betrothal cup too, planning to blame Corrino assassins for killing Paul's last heir.",
                        "next": "b3_a08_e17",
                    },
                ],
            },
            {
                "text": "Sabotage the pantry spice-wine vintage right now so Alia's delayed toxin spoils before the feast begins.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Once Alia sweeps out in gilded robes, Irulan slips a pinch of bitter desert alkali into the bridal flagon, neutralizing the Harkonnen reagent without altering the deep red color of the wine.",
                        "next": "b3_a08_e24",
                    },
                    {
                        "text": "The nervous cupbearer returns unexpectedly for his silver stopper and spots white froth on the wine's edge, sending him racing in terror to alert Alia's senior poison-master.",
                        "next": "b3_a08_e17",
                    },
                    {
                        "text": "Testing one neutralized drop on her own Bene Gesserit tongue tells Irulan the compound contains a rare Ixian tracer—meaning Alia intended the poison to mimic an old Corrino house signature.",
                        "next": "b3_a08_e23",
                    },
                ],
            },
            {
                "text": "Let Alia complete her dark preparation undisturbed so her overconfidence blinds her to the rebellion gathering outside.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Absorbed in the Baron's petty triumph over wedding cups, Alia dismisses three urgent desert dispatches unread, leaving Stilgar's rising rebel host an unobstructed night to organize.",
                        "next": "b3_a08_e17",
                    },
                    {
                        "text": "Allowing the poisoned silver onto the banquet racks sharpens the razor hanging over Farad'n and Ghanima, leaving Irulan praying that warning ciphers reach Jessica's agents in time.",
                        "next": "b3_a08_e23",
                    },
                    {
                        "text": "As Alia leaves the pantry humming an old Giedi Prime drinking tune, even her faithful Qizarate cupbearer crosses himself in dread—showing terror of Abomination now rots her palace from within.",
                        "next": "b3_a08_e24",
                    },
                ],
            },
            {
                "text": "[MENTAT] Trace the dual-reagent catalyst inside the silver flagon and map an exact antidote schedule for both bride and groom.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "From the faint almond vapor and oil sheen alone, Irulan deduces the exact metabolic window of the dual toxin, preparing tiny counter-agent lozenges to slip into both bridal napkin folds.",
                        "next": "b3_a08_e23",
                    },
                    {
                        "text": "The meticulous chemical deduction reveals no clean antidote exists for anyone without Bene Gesserit body-chemistry, confirming Farad'n's newly learned prana-bindu training from Jessica may save his life.",
                        "next": "b3_a08_e17",
                    },
                    {
                        "text": "Tracking the cupbearer's courier manifest unveils an astonishing link: the very smugglers who sold Alia this Harkonnen compound are quietly selling her palace guard-rotations to Stilgar's rebels.",
                        "next": "b3_a08_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e16",
        "title": "Ghanima's Cold Vow of Vengeance",
        "prose": (
            "Before a tall bronze mirror in the bridal dressing chamber, Ghanima sits straight-backed while Princess Irulan weaves gold Corrino wire through her copper-dark braids. "
            "Beneath the airtight hypnotic certainty that Leto perished beneath Wensicia's Laza tigers, Ghanima's nine-year-old eyes burn with the cold, ancient resolve of a thousand Fremen ancestors. "
            "She presses a secret crysknife sheath snugly against her ribs under the cream wedding silk, calmly promising Irulan that Prince Farad'n will not survive his marriage night."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_irulan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Urge Ghanima to judge Farad'n's own eyes at the altar rather than killing him blindly for Wensicia's crime.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima's flinty gaze softens by a fraction as she considers Irulan's quiet counsel, agreeing to study Lady Jessica's new Corrino pupil carefully before deciding whether his throat deserves her knife.",
                        "next": "b3_a08_e24",
                    },
                    {
                        "text": "The child answers with terrifying Fremen rigidity that kanly does not ask whether the lion's cub personally unlatched the cage, tightening her slender fingers over the concealed crysknife hilt.",
                        "next": "b3_a08_e17",
                    },
                    {
                        "text": "While arguing for blood-vengeance, Ghanima suddenly hesitates over a single desert word—showing her buried subconscious already senses that slaying Farad'n would wreck the very future Leto built.",
                        "next": "b3_a08_e18",
                    },
                ],
            },
            {
                "text": "Warn Ghanima plainly that Alia laced the bridal feast with poison meant to kill both House Corrino and herself.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Instead of panicking, Ghanima nods with chilling precocious composure, shifting her murderous vigilance away from Farad'n alone and squarely onto the possessed aunt waiting in the Grand Hall.",
                        "next": "b3_a08_e17",
                    },
                    {
                        "text": "The revelation wakes a dangerous tremor of rage in Ghanima's chest that nearly trips her fragile self-hypnosis, forcing Irulan to grip her small shoulders until steady breathing returns.",
                        "next": "b3_a08_e18",
                    },
                    {
                        "text": "Hearing of Alia's double treachery draws a wintry smile across Ghanima's lips: if the Regent expects a docile poisoned lamb at the high table, Alia has utterly forgotten whose blood fills her niece.",
                        "next": "b3_a08_e24",
                    },
                ],
            },
            {
                "text": "Honor Ghanima's Fremen blood-oath while slipping a discreet Bene Gesserit signal-ring onto her left thumb.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima inspects the subtle poison-indicator stone set inside the golden band with quiet gratitude, forging an unspoken battle alliance between Paul's widow and Chani's fiercely proud daughter.",
                        "next": "b3_a08_e18",
                    },
                    {
                        "text": "A sharp knock from Alia's bridal mistresses interrupts their whispered pact, forcing Ghanima to hide the ring beneath her cuff before the smiling temple women inspect her ceremonial robe.",
                        "next": "b3_a08_e24",
                    },
                    {
                        "text": "When the bridal mistresses lift Ghanima's veil, Irulan sees that their eyes are glassy with cheap temple spice—revealing how few clear-headed allies Alia still commands inside her own Keep.",
                        "next": "b3_a08_e17",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Invoke Chani's steady desert counsel inside Ghanima's ancestral chorus to keep vengeance subordinate to survival.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's cool protective voice rises cleanly above the clamor of ancient war-mothers inside Ghanima's mind, steadying her pulse into lethal patience while preserving the hypnotic lock against Alia.",
                        "next": "b3_a08_e24",
                    },
                    {
                        "text": "Reaching deeply into ancestral memory sends a brief shudder through the barrier concealing Leto's survival, warning Ghanima never to press that inner door until the true key is spoken.",
                        "next": "b3_a08_e18",
                    },
                    {
                        "text": "Through Chani's lucid calm, Ghanima looks into the bronze mirror and sees Alia's ruin written plainly: unlike her aunt, Paul's daughter holds her inner multitude under a single unshakeable will.",
                        "next": "b3_a08_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e17",
        "title": "Water Taken Without Prayer",
        "prose": (
            "Inside Sietch Tabr's cold stone deathstill chamber, bronze condenser coils hum softly above Duncan Idaho's shrouded form while Javid's corpse lies dumped unceremoniously beside the refuse chute. "
            "Stilgar stands barefoot upon the wet basalt, tearing the gilded Regency badge of state from his stillsuit collar and crushing the soft metal beneath his heel. "
            "No Qizarate priest dares chant over the dead tonight; the water of Paul's swordmaster returns directly to the tribe's cistern, and with it returns the fierce, ungovernable spirit of the old Fremen."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Speak the ancient desert water-blessing over Duncan alone and cast Javid's body dry to the jackals outside.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar weeps open tears—giving water to the dead in old desert awe—before ordering Javid's unclean flesh flung beyond the windtrap rocks, uniting every Tabr witness in irreversible tribal defiance.",
                        "next": "b3_a09_e01",
                    },
                    {
                        "text": "Leaving Javid unharvested outrages two conservative water-masters who mutter that wasting thirty liters invites Shai-Hulud's disfavor even when the dead man was a cursed Jacurutu traitor.",
                        "next": "b3_a09_e02",
                    },
                    {
                        "text": "As Stilgar binds Duncan's death-shroud, he notices faint salt-crust along the ghola's boots—reminding him of the wild deep-erg rumors whispering that Leto Atreides still lives out in the dunes.",
                        "next": "b3_a05_e01",
                    },
                ],
            },
            {
                "text": "Claim Duncan's silver-hilted blade for Stilgar's own sash and swear blood-feud against Alia's temple hierarchy.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tucking the Ginaz steel beside his crysknife, Stilgar raises both hands above the cistern and vows never to sheath either blade until Baron Harkonnen's ghost is burned out of Arrakeen.",
                        "next": "b3_a09_e02",
                    },
                    {
                        "text": "The fierce oath thrills the young fighters yet draws grim warnings from older mothers who remember how bitterly civil wars drain a sietch's hidden catchbasins once imperial thopters arrive.",
                        "next": "b3_a05_e01",
                    },
                    {
                        "text": "Holding Duncan's balanced hilt makes Stilgar pause in quiet realization: the weapon's grip is worn smooth only on the defensive parry-side, proving Duncan came to Tabr never intending to survive.",
                        "next": "b3_a09_e01",
                    },
                ],
            },
            {
                "text": "Seal the deathstill registers against Arrakeen auditors and distribute emergency desert water-rings to every household.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Water-clerks smash the imperial census crystals and pour pure reserve measures into travelers' literjons, transforming Sietch Tabr from a soft provincial town back into a lean desert war-camp within an hour.",
                        "next": "b3_a05_e01",
                    },
                    {
                        "text": "Rationing the ornamental garden canals sparks immediate panic among city-born Fremen clerks who grew accustomed to open fountains and now dread marching back into the dry erg.",
                        "next": "b3_a09_e01",
                    },
                    {
                        "text": "Auditing the cistern ledgers reveals an ugly surprise: Alia's water-stewards had quietly siphoned twelve percent of Tabr's emergency stores all year to weaken the tribe before any revolt could begin.",
                        "next": "b3_a09_e02",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Perform the forgotten pre-Jihad sand-walk rite over Duncan's cairn to summon Tabr's veterans back to the deep bled.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar stamps the irregular broken rhythm of old dune-walkers across the cold stone floor; gray-bearded Fedaykin fall into step behind him with tears in their eyes, shedding ten years of imperial sloth.",
                        "next": "b3_a09_e01",
                    },
                    {
                        "text": "The austere archaic ritual alienates younger museum Fremen who barely know how to cinch a stillsuit seal, forcing Stilgar to pair each green recruit with a scarred veteran before departure.",
                        "next": "b3_a05_e01",
                    },
                    {
                        "text": "Listening to the rhythmic cadence echo out the moisture vent, Stilgar catches a distant drumming vibration from the far salt pan—as though the desert itself welcomes its prodigal Naib home.",
                        "next": "b3_a09_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e18",
        "title": "The Horn of Sietch Tabr Sounds",
        "prose": (
            "\"When the deep horns of Tabr blow at midnight, no gilded decree from Arrakeen weighs heavier than one liter of honest water.\" "
            "—from Reflections on the Regency. "
            "Brass war-horns reverberate down the vaulted moisture-trap shafts of Sietch Tabr, rattling the imported Caladan chandeliers Alia gifted to soften the tribe. "
            "Stilgar slashes the crimson Regency banners from the basalt pillars with his crysknife as hundreds of Fremen buckle on patched stillsuits, hoist maker-hooks, and ready for the forced march into the deep desert."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Lead the entire sietch into the open erg tonight before Alia's retaliation ornithopters can seal the rock rim.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Columns of muffled riders pour through Tabr's hidden eastern chimney under starlight, leaving nothing behind for Alia's shock-troopers except stripped rock chambers and Javid's cold warning.",
                        "next": "b3_a09_e02",
                    },
                    {
                        "text": "Evacuating children and elders at dead sprint strains the softer city-raised households, forcing Stilgar's rearguard to haul stragglers across the scree while distant thopter lights blink on the horizon.",
                        "next": "b3_a09_e03",
                    },
                    {
                        "text": "Abandoning the lush irrigated terraces unexpectedly delights the oldest desert grandmothers, who laugh toothlessly into the dry night wind and swear Arrakis smells clean again for the first time in years.",
                        "next": "b3_a05_e02",
                    },
                ],
            },
            {
                "text": "Leave a concealed Fedaykin ambush along Tabr's upper moisture seals to bleed Alia's first punitive raid.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Forty picked veterans vanish into the basalt crevices with lasguns and wire-garrotes, turning Sietch Tabr's narrow approaches into a lethal funnel that will shatter Alia's vanguard at dawn.",
                        "next": "b3_a09_e03",
                    },
                    {
                        "text": "Committing seasoned fighters to a rear ambush sparks sharp protest from tribal counselors who warn Stilgar he will need every veteran alive once the march on Arrakeen begins.",
                        "next": "b3_a05_e02",
                    },
                    {
                        "text": "While planting seismic mines along the landing ledge, Stilgar's scouts uncover fresh Regency listening spikes already drilled into the cliff—proving Alia planned to storm Tabr even if Javid had lived.",
                        "next": "b3_a09_e02",
                    },
                ],
            },
            {
                "text": "Summon the dissenting Naibs directly to Red Chasm to form a unified war council under traditional desert law.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Blue signal-flares blink from three neighboring rock ridges within ten minutes, confirming that Tabr's horn merely loosed an avalanche of desert resentment building since Paul walked into the dunes.",
                        "next": "b3_a05_e02",
                    },
                    {
                        "text": "Two rival sietch leaders answer cautiously, demanding proof that Stilgar intends true restoration of Fremen autonomy rather than trading Alia's throne for Lady Jessica's Bene Gesserit leash.",
                        "next": "b3_a09_e02",
                    },
                    {
                        "text": "Convening the Red Chasm council reveals a startling rumor shared by every southern tribe: a tireless shadow-figure has been smashing Alia's greening qanats bare-handed across the deep erg.",
                        "next": "b3_a09_e03",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Drill the raw young fighters through a lightning prana-bindu blade-sequence on the apron before lifting the cavern seals.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Crisp silent footwork and lethal crysknife angles snap fear out of the recruits' limbs, reminding them why a single Weirding-trained Fremen once broke whole companies of Imperial Sardaukar.",
                        "next": "b3_a09_e02",
                    },
                    {
                        "text": "The punishing pre-march drill pushes two unconditioned youths to exhaustion, drawing sharp glares from their mothers even as the hardened Fedaykin nod grimly at the regained edge.",
                        "next": "b3_a05_e02",
                    },
                    {
                        "text": "Watching the boys copy the exact combat rhythms Lady Jessica taught his tribe twenty years ago makes Stilgar smile darkly: Alia's own mother forged the blades now turning toward Arrakeen.",
                        "next": "b3_a09_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e19",
        "title": "Desert Couriers to the Rebel Naibs",
        "prose": (
            "In a wind-whipped rock saddle two kilometers outside Tabr's moisture seals, Stilgar kneels beside wicker cages of desert distrans bats and lean barefoot sand-runners smeared with dust. "
            "Every wavering Naib between the Shield Wall and the deep erg must learn the truth before Alia's temple propaganda twists Javid's death into petty murder: Duncan Idaho died willingly to unmask an Abomination wearing Muad'Dib's sacred crown. "
            "Pale moon-glow paints the dunes silver as the first courier awaits Stilgar's seal."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Imprint the distrans bats with Duncan's exact dying indictment of Baron Harkonnen's voice inside Alia.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dozens of leather-winged couriers scatter silently across the starlit erg, carrying an undeniable Fremen testament that turns fence-sitting Naibs cold with horror at the Harkonnen taint in Arrakeen.",
                        "next": "b3_a09_e03",
                    },
                    {
                        "text": "Two highland sietches shoot down the bats on sight, fearing Qizarate heresy-hunters will purge any cavern caught sheltering whispered charges of Abomination against Saint Alia of the Knife.",
                        "next": "b3_a09_e04",
                    },
                    {
                        "text": "One returning bat carries an unexpected reply from a southern smuggler enclave: Gurney Halleck and Lady Jessica's retainers have already moved heavy weapons toward the edge of the Shield Wall.",
                        "next": "b3_a05_e03",
                    },
                ],
            },
            {
                "text": "Send the fastest human runners straight to Arrakeen's dry-ditch slums to rally disillusioned city Fremen.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Lean runners slip inside Arrakeen's outer wind-walls before dawn, igniting fierce whispered assemblies among veteran water-sellers who have watched Alia's priests grow fat while old Fedaykin starve.",
                        "next": "b3_a09_e04",
                    },
                    {
                        "text": "Temple patrols intercept one courier near the spice-gate, putting Alia's city garrison on hair-trigger alert hours before the Corrino bridal procession reaches the Keep's bronze doors.",
                        "next": "b3_a05_e03",
                    },
                    {
                        "text": "The surviving slum couriers report back a chilling phenomenon: crowds in Arrakeen are no longer shouting Stilgar's name alone—they whisper of the blind Preacher returning from the dunes to condemn Alia.",
                        "next": "b3_a09_e03",
                    },
                ],
            },
            {
                "text": "Dispatch an encrypted water-ring directly to Lady Jessica's safehouse proposing a coordinated strike during the wedding.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Setting aside old Fremen distrust of Sisterhood plots, Stilgar sends his personal ten-liter ring to Jessica, forging the exact steel alliance Duncan gave his life to hammer together.",
                        "next": "b3_a05_e03",
                    },
                    {
                        "text": "Several proud Naibs scowl openly at bowing beside an off-world Bene Gesserit witch again, warning Stilgar that any victory won with Jessica's hand risks trading one imperial collar for another.",
                        "next": "b3_a09_e03",
                    },
                    {
                        "text": "Jessica's courier answers with stunning speed from a hidden rock cleft scarcely five miles away—proving she anticipated Duncan's blood-sacrifice in Tabr even before Stilgar drew his crysknife.",
                        "next": "b3_a09_e04",
                    },
                ],
            },
            {
                "text": "[MENTAT] Stagger false courier vectors along three decoy passes so Alia's Qizarate interceptors bleed fuel chasing ghosts.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Applying Duncan's own tactical playbook, Stilgar baits Alia's gunships into the empty northern salt pans while his genuine battle-dispatches glide safely southward into every loyal sietch.",
                        "next": "b3_a09_e03",
                    },
                    {
                        "text": "The intricate deception sacrifices three swift decoy ornithopters to Qizarate lasgun fire, drawing somber murmurs from riders who hate watching good desert machines burn for a ruse.",
                        "next": "b3_a05_e03",
                    },
                    {
                        "text": "Watching Alia's whole air-wing plunge blindly onto the false beacon confirms Duncan's final assessment: without her ghola-Mentat husband beside the throne, the Regent's military judgment is crumbling fast.",
                        "next": "b3_a09_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e20",
        "title": "Alia Learns of Javid and Duncan",
        "prose": (
            "On the polished green porphyry floor of Arrakeen Keep's audience hall, a dust-choked Qizarate courier sobs out the catastrophe at Sietch Tabr: Javid lies slaughtered on neutral carpets, Duncan Idaho provoked Stilgar's own blade to force his death, and Tabr's war-horns are already rousing the erg. "
            "Silence drops like a guillotine over the gilded court. "
            "Alia's lovely face twists violently between weeping widow and snarling Baron Harkonnen as golden rings dig blood from her palms."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Let Alia's raw grief for Duncan surface briefly before the Baron turns her rage against Sietch Tabr.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "One agonizing human cry escapes Alia's throat—\"Duncan, why?\"—reminding Irulan and every stunned priest that a terrified, lonely woman still drowns beneath the monster wearing her crown.",
                        "next": "b3_a09_e04",
                    },
                    {
                        "text": "Baron Harkonnen's sneering mockery crushes that tender instant within three seconds, forcing Alia to hurl a heavy spice-ewer across the dais and scream for every surviving Tabr hostage to die.",
                        "next": "b3_a09_e05",
                    },
                    {
                        "text": "Even through her weeping fury, Alia grasps Duncan's terrible trick too late: he did not kill Javid out of mere jealousy—he spent his own blood to wrench Stilgar free from her grip.",
                        "next": "b3_a05_e04",
                    },
                ],
            },
            {
                "text": "Unleash full Harkonnen vengeance by dispatching extermination squads toward the northern sietches and doubling the wedding poison.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's eyes burn with cruel yellow triumph as she signs scorched-earth warrants against Tabr and orders the Corrino marriage rushed forward tonight so no rebel army can interrupt her blood-feast.",
                        "next": "b3_a09_e05",
                    },
                    {
                        "text": "Two veteran Fremen temple captains refuse to salute the extermination order and drop their staffs onto the porphyry tiles, exposing open mutiny right beneath the Regent's high throne.",
                        "next": "b3_a05_e04",
                    },
                    {
                        "text": "Stripping Arrakeen's garrison to chase Stilgar across empty dunes leaves the Keep's own outer walls perilously thin—handing both Farad'n's Sardaukar escort and desert infiltrators an open door.",
                        "next": "b3_a09_e04",
                    },
                ],
            },
            {
                "text": "Suppress the Tabr disaster behind total palace censorship so Prince Farad'n walks blindly into the bridal hall.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia orders the courier sealed in the deep cells and forces her face into serene saintly composure, keeping the Corrino delegation completely ignorant that civil war already burns outside the Shield Wall.",
                        "next": "b3_a05_e04",
                    },
                    {
                        "text": "Gagging the courier cannot hide the frantic clatter of departing strike-thopters overhead, causing Landsraad observers in the courtyard to whisper darkly that the Regency is losing control of Dune.",
                        "next": "b3_a09_e04",
                    },
                    {
                        "text": "Princess Irulan watches Alia silence the messenger without shedding a single tear for Javid, recognizing that only the Baron's cold survival instinct now governs the Keep.",
                        "next": "b3_a09_e05",
                    },
                ],
            },
            {
                "text": "[VOICE] Command the terrified court into stone silence with a booming harmonic before rumor fractures the wedding guard.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "A resonant thunderclap of Voice pins thirty nobles and priests motionless against the porphyry columns, buying Alia fragile absolute command through the chaotic hours before Farad'n's trumpets sound.",
                        "next": "b3_a09_e04",
                    },
                    {
                        "text": "Halfway through the command her soprano splits into a harsh, unmistakable male bellow that sends two Qizarate high priests stumbling backward in revulsion at the demon speaking through their saint.",
                        "next": "b3_a05_e04",
                    },
                    {
                        "text": "Locked rigid under the acoustic blast, Irulan still notices Ghanima watching from the upper balcony completely unmoved—already measuring how swiftly Alia's stolen power is tearing itself to pieces.",
                        "next": "b3_a09_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e21",
        "title": "Irulan's Cipher to the Rebel Rim",
        "prose": (
            "Behind locked cedar shutters overlooking Arrakeen's moonlit spice-canal, Princess Irulan steadies a stylus no thicker than a desert thorn above a strip of waxed oil-paper. "
            "Alia's screaming fury over Duncan and Javid still vibrates through the Keep's marble floors, yet Irulan's Bene Gesserit pulse stays steady at fifty beats a minute. "
            "One narrow cipher must leave this tower before midnight—warning Jessica, Stilgar, and Farad'n's advance scouts about the poisoned wedding cups and Ghanima's concealed knife."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Send the complete poison-cup schematic and antidote timing straight to Farad'n's Corrino chamberlain at the gate.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Using old imperial palace laundry codes, Irulan drops the wax pellet into a Corrino baggage cart, arming her cousin Farad'n against Alia's delayed chaumas before he touches a single chalice.",
                        "next": "b3_a09_e05",
                    },
                    {
                        "text": "Farad'n's wary Salusan retainers initially suspect an Atreides counter-trap and delay opening the strip, costing vital minutes as the wedding horns summon the court into the Grand Hall.",
                        "next": "b3_a09_e06",
                    },
                    {
                        "text": "Warning Farad'n privately also alerts Tyekanik and his Sardaukar escort, who quietly shift hidden spring-blades beneath their dress tunics—turning the ceremonial marriage into a powder keg.",
                        "next": "b3_a05_e05",
                    },
                ],
            },
            {
                "text": "Route the warning to Stilgar's rebel rim so desert shock-troops know the exact blind hour of the feast.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A loyal water-vendor carries Irulan's coded bead past the sleepy south gate, placing the Keep's guard-passwords and bridal schedule squarely into Stilgar's calloused hands before sunrise.",
                        "next": "b3_a09_e06",
                    },
                    {
                        "text": "Qizarate gate-wardens arrest two innocent canal haulers during a sweep near the bridge, narrowly missing Irulan's courier while tightening lockdown patrols around the palace gardens.",
                        "next": "b3_a05_e05",
                    },
                    {
                        "text": "Entrusting palace secrets to Stilgar marks Irulan's final break with imperial caution: once a Corrino pawn, she now acts wholeheartedly as guardian of Paul and Chani's surviving child.",
                        "next": "b3_a09_e05",
                    },
                ],
            },
            {
                "text": "Include a discreet query about the mysterious desert rumor of a sand-armored boy striking Alia's qanats.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan adds three cryptic Bene Gesserit glyphs referencing Jacurutu and the twins' oath, inviting Jessica to confirm whether Ghanima's hypnotic grief hides the single miracle that can save Dune.",
                        "next": "b3_a05_e05",
                    },
                    {
                        "text": "Writing that forbidden suspicion onto paper sends a chill down Irulan's spine, knowing that if Alia's agents intercept the strip, Ghanima's hypnotic protection will be torn open by torture.",
                        "next": "b3_a09_e05",
                    },
                    {
                        "text": "Even before sealing the capsule, Irulan recalls how fiercely Leto once studied the Golden Path in the nursery—suddenly certain that the desert phantom smashing qanats is no stranger at all.",
                        "next": "b3_a09_e06",
                    },
                ],
            },
            {
                "text": "[MENTAT] Weave dual-layer steganography into a mundane wedding inventory so Alia's censors stamp and carry the cipher themselves.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "By spacing silver plate counts along an ancient Sisterhood cipher grid, Irulan gets Alia's own smug temple clerks to deliver both the poison blueprint and gate-key straight to Jessica's eyes.",
                        "next": "b3_a09_e05",
                    },
                    {
                        "text": "One alert clerk pauses over an odd tally of crystal salt-cellars, forcing Irulan to bluff smoothly about archaic Corrino table etiquette until the suspicious priest grudgingly affixes his wax seal.",
                        "next": "b3_a05_e05",
                    },
                    {
                        "text": "Checking the counter-stamped palace ledger reveals another hidden message already threaded into the wine list by an unknown ally—confirming silent resistance now reaches inside Alia's own household staff.",
                        "next": "b3_a09_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e22",
        "title": "The Corrino Procession at the Keep Gates",
        "prose": (
            "Hot afternoon wind whips golden lion banners across Arrakeen's colossal plaza as Prince Farad'n Corrino steps from his shimmering groundcar beneath the bronze doors of Alia's Keep. "
            "Sardaukar honor guards in muted gray-and-gold flank the Salusan heir, their eyes darting warily toward the Qizarate spearmen lining the parapet above. "
            "At the top of the porphyry stairs, Alia extends jewel-laden hands in radiant welcome while Ghanima stands beside her like a carved desert blade wrapped in bridal silk."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Receive Farad'n with lavish imperial pomp to lull his Sardaukar escort before herding them from the banquet floor.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's honeyed court ceremony charms the lesser Landsraad envoys into applause, smoothly parting Farad'n from half his Salusan bodyguards under the polite ancient etiquette of royal betrothal.",
                        "next": "b3_a09_e06",
                    },
                    {
                        "text": "Farad'n bows with newly learned Bene Gesserit stillness, declining to surrender his personal dagger and letting his Sardaukar captain note every sniper perch along the bronze colonnade.",
                        "next": "b3_a09_e07",
                    },
                    {
                        "text": "As Alia embraces the young Corrino prince, she catches the unmistakable scent of Lady Jessica's spice-discipline on his breath—realizing with sudden dread that her mother has remade Farad'n into an adept.",
                        "next": "b3_a05_e06",
                    },
                ],
            },
            {
                "text": "Let Ghanima step forward unbidden to lock eyes with Farad'n and measure the Salusan heir on desert terms.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Instead of Wensicia's spoiled tyrant, Ghanima sees quiet sorrow and hard prana-bindu discipline in Farad'n's gaze—stirring the first hairline fracture inside her rigid vow to kill him tonight.",
                        "next": "b3_a09_e07",
                    },
                    {
                        "text": "Ghanima's icy stare and hand resting subtly near her concealed sheath spark instant tension among the Sardaukar guards, drawing a sharp hiss of warning from Alia's painted lips.",
                        "next": "b3_a05_e06",
                    },
                    {
                        "text": "Farad'n greets Ghanima in flawless old Chakobsa desert courtesy, startling both Alia and the temple priests while making Irulan exhale slowly in quiet gratitude beside the marble column.",
                        "next": "b3_a09_e06",
                    },
                ],
            },
            {
                "text": "Have Irulan whisper a sharp diplomatic warning as she presents the traditional Corrino salt-and-bread tray.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Beneath a stiff ceremonial blessing, Irulan murmurs two words—\"Silver rim\"—into Farad'n's ear, watching her young cousin's eyes register the warning without flickering a single muscle.",
                        "next": "b3_a05_e06",
                    },
                    {
                        "text": "Alia catches the lingering slant of Irulan's head and immediately inserts herself between the cousins, banishing Irulan to the far wing of the bridal dais for the rest of the procession.",
                        "next": "b3_a09_e06",
                    },
                    {
                        "text": "While passing the salt tray, Irulan notices Farad'n's gloved fingers press a secret Bene Gesserit counter-sign onto her palm—proof he arrived in Arrakeen already working under Jessica's strategic design.",
                        "next": "b3_a09_e07",
                    },
                ],
            },
            {
                "text": "[VOICE] Project a subtle Sisterhood recognition cadence across the steps that binds Farad'n and Ghanima into silent truce.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "The delicate harmonic slides straight past Alia's raging inner chorus, alerting both Farad'n and Ghanima that the real predator stands on the Regent's dais rather than across the bridal veil.",
                        "next": "b3_a09_e06",
                    },
                    {
                        "text": "Alia senses an alien Sisterhood vibration brush the plaza air and snaps her head sharply toward Irulan, her knuckles turning white around the ceremonial marriage rod.",
                        "next": "b3_a05_e06",
                    },
                    {
                        "text": "Even the Sardaukar veteran Tyekanik relaxes a fraction of an inch at the disciplined poise between bride and groom, sensing an alliance deeper than court marriage taking root on the steps.",
                        "next": "b3_a09_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e23",
        "title": "The Poison-Snooper Above the Bridal Table",
        "prose": (
            "Under the soaring basalt vaults of the Grand Hall, three hundred Landsraad envoys and temple priests watch in hushed ceremony as a floating brass poison-snooper dips over the royal bridal table. "
            "Its emerald crystal stays placidly green above the spice-glazed meat and the twin silver goblets set for Farad'n and Ghanima—just as Baron Harkonnen promised his delayed dual-compound would fool every imperial sensor. "
            "Beside the throne, Alia raises her golden chalice to seal the poisoned Corrino wedding toast."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Trigger a subtle wrist-jolt during the seating bow that rotates Farad'n's marked silver goblet straight toward Alia's cupbearer.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "With dazzling sleight of silk and silver, the scratched lion-goblet glides seamlessly out of Farad'n's reach, leaving Alia's pale cupbearer sweating coldly beneath the chandelier vaults as the toast begins.",
                        "next": "b3_a09_e07",
                    },
                    {
                        "text": "Alia's predator-sharp gaze catches the slight flash of shifting silverware, freezing her toast mid-breath as she signals two armed Qizarate wardens to step closer behind the high table.",
                        "next": "b3_a09_e08",
                    },
                    {
                        "text": "As the marked cup moves away, Ghanima catches Farad'n's steady nod across the linen—proving both bride and groom know Alia set a death-trap and neither intends to die obediently.",
                        "next": "b3_a05_e07",
                    },
                ],
            },
            {
                "text": "Demand the ancient Fremen custom of shared water-cups so Alia herself must drink first from the bridal flagon.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invoking Paul Muad'Dib's sacred desert hospitality traps Alia before three hundred cheering envoys; her smile goes brittle as stone while she frantically tries to stall lifting the poisoned silver.",
                        "next": "b3_a09_e08",
                    },
                    {
                        "text": "Alia recovers with Baron-born audacity, declaring that a Reverend Mother laughs at every toxin and inviting Farad'n to prove his Corrino courage by drinking alongside her at once.",
                        "next": "b3_a05_e07",
                    },
                    {
                        "text": "The sudden silence around the high table reveals how thinly Alia's sanctity now holds: even her own temple bishops hesitate to lift their wine until they see whether the Regent survives a sip.",
                        "next": "b3_a09_e07",
                    },
                ],
            },
            {
                "text": "Spill the bridal chalice dramatically across the white linen the moment thunderous pounding shakes the outer bronze doors.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Crimson wine floods across the cloth, hissing faintly where the delayed chaumas meets lemon-salt—exposing Alia's treachery to every gaping envoy right as desert war-cries erupt outside the hall.",
                        "next": "b3_a05_e07",
                    },
                    {
                        "text": "Alia shrieks treason and summons her Qizarate blades to seal the banquet exits, plunging the great candlelit chamber into wild pandemonium between Sardaukar steel and temple spears.",
                        "next": "b3_a09_e07",
                    },
                    {
                        "text": "Amid the falling crystal and shouting nobles, Ghanima's eyes suddenly snap wide toward the great bronze doors—hearing a familiar voice from the deep desert echo above the storm.",
                        "next": "b3_a09_e08",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Flick a tiny neutralized salt-crystal into the snooper's air-intake to force its emerald sensor to scream crimson poison.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "At blinding prana-bindu velocity, one microscopic salt-grain catalyzes the latent toxin vapor right under the brass nozzle; the snooper erupts in a shrill crimson alarm that shatters Alia's poised mask.",
                        "next": "b3_a09_e07",
                    },
                    {
                        "text": "The ear-splitting alarm triggers Alia's cornered fury faster than anticipated, sending her diving across the high dais with a hidden dagger aimed straight at Princess Irulan's throat.",
                        "next": "b3_a05_e07",
                    },
                    {
                        "text": "Exposed in front of the entire Landsraad council, Alia laughs with Baron Harkonnen's unmistakable bass rattle—stripping away the last shred of illusion before the hall explodes into open revolt.",
                        "next": "b3_a09_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a08_e24",
        "title": "Two Storms Converging on Arrakeen",
        "prose": (
            "\"One storm rises from the blood of loyal friends forced to break their oaths; the second strides bare-skinned out of the deep dunes, wearing the future itself.\" "
            "—from The Sayings of Muad'Dib. "
            "Atop the wind-scoured rim above Red Chasm, Stilgar lowers his oil-lens binoculars as Arrakeen's wedding searchlights stab upward through swirling cinnamon dust. "
            "Behind him stand three thousand rebel Fremen roused by Duncan Idaho's sacrifice—while a breathless scout sprints up the scree crying that a tireless boy clad in living sandtrout armor approaches the Shield Wall."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_atreides",
        "options": [
            {
                "text": "Unfurl Sietch Tabr's black-and-green desert banner and launch Stilgar's rebel host straight toward Arrakeen's gates.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three thousand crysknives flash beneath the twin moons as Stilgar leads the charge down Red Chasm, honoring Duncan Idaho's blood-price by carrying free Fremen steel straight to Alia's poisoned wedding.",
                        "next": "b3_a09_e08",
                    },
                    {
                        "text": "Charging immediately outpaces the southern sietch reinforcements still crossing the salt basin, forcing Stilgar's vanguard to brave Alia's outer artillery batteries with thin reserves and sheer desert fury.",
                        "next": "b3_a09_e01",
                    },
                    {
                        "text": "Riding at the front of the storm, Stilgar hears the roaring boom of a collapsing imperial qanat miles to the south—confirming another far stranger Atreides power already marches beside his rebellion.",
                        "next": "b3_a05_e08",
                    },
                ],
            },
            {
                "text": "Hold the ridge for one vital quarter-hour to meet the impossible sand-armored figure striding out of the erg.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar raises a steady fist, silencing the impatient Naibs as a silver-sheathed silhouette leaps thirty meters up the basalt cliff in one effortless bound—revealing Paul's living son returned to judge Arrakeen.",
                        "next": "b3_a05_e08",
                    },
                    {
                        "text": "Delaying the assault draws anxious shouts from couriers who fear Alia's wedding poison will kill Ghanima and Farad'n before Stilgar's warriors ever breach the Shield Wall.",
                        "next": "b3_a09_e08",
                    },
                    {
                        "text": "Looking into the pearl-gray armor and ancient golden-flecked eyes of the approaching boy, Stilgar drops to one knee in sudden terror—knowing Duncan's rebellion has awakened something older than any empire.",
                        "next": "b3_a09_e01",
                    },
                ],
            },
            {
                "text": "Split the desert host so elite infiltrators slip inside the Keep while Stilgar's main force pins Alia's garrison.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Honoring Duncan Idaho's last Mentat lesson, Stilgar sends silent water-guild climbers toward the banquet galleries while his main desert riders ignite diversionary fires across the outer spice-fields.",
                        "next": "b3_a09_e01",
                    },
                    {
                        "text": "Dividing the rebel tribes angers proud traditionalist Naibs who demand a single glorious storm-charge rather than sly palace stealth, costing precious moments of heated argument on the ridge.",
                        "next": "b3_a05_e08",
                    },
                    {
                        "text": "As the stealth squads vanish toward Arrakeen's darkened canals, Stilgar touches Duncan's silver blade at his sash and smiles grimly: the old swordmaster's final gambit has broken Alia's world wide open.",
                        "next": "b3_a09_e08",
                    },
                ],
            },
        ],
    },
]
