#!/usr/bin/env python3
"""Book III: Children of Dune (Part 1 — Act I & Act II-A: Jacurutu & The Sandtrout Skin).

16 bespoke SweepWeave 0.1.9 encounter specs covering:
  - spool_b3_act1 (7 encounters)
  - spool_b3_act2_jacurutu (9 encounters)
"""

from __future__ import annotations

from typing import Any, Dict, List

BOOK3_PART1_SPECS: List[Dict[str, Any]] = [
    # =========================================================================
    # ACT I: GREEN ARRAKIS & ABOMINATION (7 encounters)
    # =========================================================================
    {
        "id": "b3_twins_sietch_tabr",
        "title": "The Twins of Sietch Tabr",
        "prose": (
            "\"Muad'Dib left us two small mirrors whose glass runs deeper than the oldest water-cache "
            "in Tabr.\" — Princess Irulan, Private Memoranda.\n\n"
            "Nine years after Paul Atreides walked blind into the southern erg, the rock vaults of Sietch Tabr "
            "smell of damp moss, spice coffee, and anxious oil lamps. In the carved alcove, nine-year-old Leto "
            "and Ghanima slip effortlessly into the cadences of their dead parents, debating desert hydrography "
            "with eyes older than the Imperium. At the woven hangings, Princess Irulan steadies her breath while "
            "Naib Stilgar fingers his crysknife, torn between water-oath love and ancient Fremen dread of the pre-born."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_irulan",
        "graph_x": 2400,
        "graph_y": 0,
        "options": [
            {
                "text": "Drop the parental voices and speak to Stilgar in strict desert water-discipline.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Stilgar's knuckles whiten on his crysknife hilt, then relax as Leto recites the old "
                            "windtrap tallies without theatrical echo. Reassured that desert custom still breathes "
                            "inside the boy, he leads the twins onto the damp cliff ledges."
                        ),
                        "next": "b3_green_arrakis_crisis",
                    },
                    {
                        "text": (
                            "Even in unadorned Fremen cadence, the nine-year-old precision rattles Stilgar's spine. "
                            "He bows stiffly, muttering a ward against djinn, while Irulan whispers that Alia's "
                            "spies already report every syllable spoken inside Sietch Tabr's moisture seals."
                        ),
                        "next": "b3_alia_inner_voice",
                    },
                    {
                        "text": (
                            "Irulan catches the micro-pause between Leto's syllables and realizes the twins are "
                            "staging childishness for Stilgar's mercy. Uneasy with their polished mask, she dispatches "
                            "a coded ecological survey toward Arrakeen's irrigated basin before dusk."
                        ),
                        "next": "b3_green_arrakis_crisis",
                    },
                ],
            },
            {
                "text": "Lean into Other Memory to test whether Irulan still shields the twins from Alia.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Ghanima answers in Chani's fierce drawl while Leto echoes Paul's sardonic patience. "
                            "Irulan does not flinch; she seals the stone door and confesses that Alia's midnight "
                            "raptures inside the Temple have begun speaking in a stranger's sneer."
                        ),
                        "next": "b3_alia_inner_voice",
                    },
                    {
                        "text": (
                            "The ancestral resonance slips too close to the surface, flashing with a harsh, "
                            "non-Atreides amusement before Leto slams the inner gate shut. Stilgar backs away "
                            "cross-eyed with superstitious alarm, demanding an immediate inspection of the rim."
                        ),
                        "next": "b3_green_arrakis_crisis",
                    },
                    {
                        "text": (
                            "Irulan reads the subtle Bene Gesserit tension behind the twins' banter and sees "
                            "neither innocence nor madness, only twin sentries holding back an ocean. She hides "
                            "her notebook beneath her robes and warns them of Alia's summons."
                        ),
                        "next": "b3_alia_inner_voice",
                    },
                ],
            },
            {
                "text": "Question Stilgar about the dying dunes and the creeping canals beyond Red Wall Sietch.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Stilgar's weathered face softens with genuine sorrow as he unrolls a parchment map "
                            "of shrinking worm-lines. He lifts his stillsuit hood and guides Leto and Ghanima "
                            "up through the rocky chimney toward the mist-heavy basin."
                        ),
                        "next": "b3_green_arrakis_crisis",
                    },
                    {
                        "text": (
                            "The old Naib bristles, defending Liet-Kynes's paradise dream even as his nose "
                            "twitches at the sour scent of standing mud. Sharp words spark between foster-father "
                            "and heir before both step outside to inspect the qanats."
                        ),
                        "next": "b3_green_arrakis_crisis",
                    },
                    {
                        "text": (
                            "Before Stilgar can answer, Irulan notes that the Regency's water-priests profit "
                            "handsomely from every dead sandworm. The conversation pivots abruptly toward Arrakeen, "
                            "where Alia guards the hydraulic decrees behind curtains of burnt spice."
                        ),
                        "next": "b3_alia_inner_voice",
                    },
                ],
            },
            {
                "text": "Rehearse the secret mental fortress with Ghanima before the ancestral horde can stir.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Palm to palm in silent Prana-Bindu cadence, the twins lock their boundaries against "
                            "the roaring billions within. Yet even through disciplined stillness, they feel the "
                            "distant psychic tremor of their aunt cracking open inside Arrakeen."
                        ),
                        "next": "b3_alia_inner_voice",
                    },
                    {
                        "text": (
                            "The inner barrier holds, though an ancient sardonic murmur scrapes along its mortar "
                            "like windblown grit. Shaken by how fragile nine-year-old bone feels against millennia, "
                            "Leto pulls Ghanima toward the cliff rim for clean dry air."
                        ),
                        "next": "b3_green_arrakis_crisis",
                    },
                    {
                        "text": (
                            "Stilgar mistakes their synchronized breathing for an oracle trance and quietly "
                            "doubles the Fedaykin watch outside the alcove. Meanwhile, courier hawks arrive from "
                            "Arrakeen bearing sealed dispatches inked in Alia's jagged, unsteady hand."
                        ),
                        "next": "b3_alia_inner_voice",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_green_arrakis_crisis",
        "title": "The Greening of Dune",
        "prose": (
            "From the sun-scoured escarpment above Sietch Tabr, the ecological catastrophe looks deceptively "
            "like paradise. Silver qanats slice across what was once unbroken erg; tamarisk, evening primrose, "
            "and irrigated olive groves push moisture-heavy air against the Shield Wall. Young city Fremen "
            "walk bare-headed without noseplugs, laughing at old stillsuit discipline. Below the terraced farms, "
            "Stilgar points to a cracked clay margin where sandtrout lie suffocated in damp loam—while off-world "
            "Guild agents and CHOAM factors tally the plummeting melange tonnage with predatory hunger."
        ),
        "primary_axis": "Ecology_Spice",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_guild_tleilax",
        "graph_x": 2500,
        "graph_y": -140,
        "options": [
            {
                "text": "Warn Stilgar that paradise is killing Shai-Hulud and turning Fremen into soft water-fat.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Stilgar stares at the dead sandtrout husks in silence, his old certainty cracking "
                            "like dry plaster. Just then an incoming Guild lighter glints through the humid haze, "
                            "bringing Lady Jessica home to judge this wet, unrecognizable Arrakis."
                        ),
                        "next": "b3_jessica_returns",
                    },
                    {
                        "text": (
                            "Stilgar refuses to curse the green dream his generation bled for, yet he admits "
                            "the wild blind Preacher in Arrakeen cries the exact same warning daily. His jaw "
                            "set, he orders scouts down into the Temple plaza."
                        ),
                        "next": "b3_preacher_arrakeen",
                    },
                    {
                        "text": (
                            "A CHOAM spotter lurking near the windtrap records Leto's heresy on shigawire and "
                            "sells the whisper upward. Far across the folded dark on Salusa Secundus, House "
                            "Corrino senses cracks inside the Atreides ecological throne."
                        ),
                        "next": "b3_laza_tigers_salusa",
                    },
                ],
            },
            {
                "text": "Audit the Guild's shrinking spice ledgers to exploit their terror over melange scarcity.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "The Guild factor's pale hands tremble over the dwindling tonnage projections; whoever "
                            "rations the last wild worms holds every Heighliner by the throat. Yet Corrino agents "
                            "buy the same ledgers and sharpen deadlier plans on Salusa."
                        ),
                        "next": "b3_laza_tigers_salusa",
                    },
                    {
                        "text": (
                            "Playing spice banker offends Stilgar's desert bones, and the Guild envoy answers "
                            "only with cool evasions about Tleilaxu contingencies. Before Leto can press further, "
                            "horns announce Lady Jessica's imperial landing craft clearing the Shield Wall."
                        ),
                        "next": "b3_jessica_returns",
                    },
                    {
                        "text": (
                            "A smuggling courier mutters that melange prices already double in the back alleys "
                            "of Arrakeen whenever the blind Preacher mocks the Qizarate hoarders. Curiosity "
                            "pulls the twins' gaze straight toward that dangerous desert voice."
                        ),
                        "next": "b3_preacher_arrakeen",
                    },
                ],
            },
            {
                "text": "Trace the subterranean water leakage to expose secret smuggling siphons in the bled.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Measuring pressure drops along three rock aquifers, Leto confirms someone steals "
                            "both water and wild spice far beyond the official dunes. Rumors point toward a "
                            "blind prophet who walks out of that forbidden southern void."
                        ),
                        "next": "b3_preacher_arrakeen",
                    },
                    {
                        "text": (
                            "The hydrographic trail bends abruptly toward imperial palace seals rather than "
                            "rogue tribesmen. Before Stilgar can arrest the canal overseers, a courier cries "
                            "that Lady Jessica's shuttle is touching down on Arrakeen's scorched apron."
                        ),
                        "next": "b3_jessica_returns",
                    },
                    {
                        "text": (
                            "Off-world spies watching the siphon charts realize the Regency no longer commands "
                            "its own deep desert. Within days the intelligence reaches Princess Wensicia's "
                            "kennel yard on Salusa Secundus, accelerating her lethal rehearsal."
                        ),
                        "next": "b3_laza_tigers_salusa",
                    },
                ],
            },
            {
                "text": "Project three centuries forward to weigh whether Arrakis must return to merciless sand.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Through a cold shimmer of prescient frost, Leto sees verdant orchards choking the "
                            "last Makers while humanity grows fat and blind. Only one bitter voice in Arrakeen's "
                            "plaza still screams against that fatal comfort."
                        ),
                        "next": "b3_preacher_arrakeen",
                    },
                    {
                        "text": (
                            "The vision shudders against an unseen knot of interference—someone off-world is "
                            "casting lethal dice in the dark. Leto blinks away desert glare as distant Salusa "
                            "Secundus crystallizes at the rim of his dread."
                        ),
                        "next": "b3_laza_tigers_salusa",
                    },
                    {
                        "text": (
                            "Stilgar catches Leto swaying on the stone rim and grips his small shoulders with "
                            "fierce tenderness. Below them, the silver flare of Jessica's landing thrusters "
                            "cuts across the damp, unfamiliar clouds above Arrakeen."
                        ),
                        "next": "b3_jessica_returns",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_alia_inner_voice",
        "title": "The Parliament of Ghosts",
        "prose": (
            "Inside the cavernous sanctuary of the Temple of Alia, emerald drapes hang motionless in air "
            "thick with burnt melange and sweat. St. Alia of the Knife kneels before her jeweled altar, "
            "trembling as the billion voices of Other Memory surge against her brittle waking mind. "
            "Her fingers dig into carved obsidian; she has grown too dependent on spice-trances that yield "
            "only fractured smoke. Out of the deafening psychic mob steps one cultured, resonant bass—Baron "
            "Vladimir Harkonnen—offering absolute quiet, shrewd counsel, and iron order if she merely opens "
            "the inner lattice a hand's breadth."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_alia",
        "ally_npc": "char_harkonnen",
        "graph_x": 2500,
        "graph_y": 140,
        "options": [
            {
                "text": "Accept the Baron's bargain to silence the screaming chorus and steady the Regency.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Blissful silence floods Alia's skull as the Baron's sleek brutality whips the "
                            "ancestral rabble into line. Her mouth curves into a cruel, unfamiliar smile just "
                            "as priests announce Lady Jessica's ship entering orbit."
                        ),
                        "next": "b3_jessica_returns",
                    },
                    {
                        "text": (
                            "The quiet lasts barely a heartbeat before the Baron demands his first price: "
                            "crush the blind heretic mocking the Temple outside. Alia's temples throb as the "
                            "crowd's chant filters through her bronze shutters."
                        ),
                        "next": "b3_preacher_arrakeen",
                    },
                    {
                        "text": (
                            "Through the newly opened inner door, the Baron gloats over reports of Corrino "
                            "intrigue on Salusa Secundus, whispering that Wensicia's crude assassination schemes "
                            "can be turned neatly against the troublesome Atreides twins."
                        ),
                        "next": "b3_laza_tigers_salusa",
                    },
                ],
            },
            {
                "text": "Barricade Alia's mind with harsh Bene Gesserit litanies and smash the spice chalice.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Jeweled glass shatters across black marble, spilling bitter blue essence. Gasping, "
                            "Alia forces the Baron back behind red darkness—yet she knows her mother's imminent "
                            "landing will expose every tremor in her exhausted nerves."
                        ),
                        "next": "b3_jessica_returns",
                    },
                    {
                        "text": (
                            "Refusing the Baron leaves the full ancestral storm roaring behind her ears. Desperate "
                            "for a single true anchor, Alia stumbles to the balcony and stares down at the blind "
                            "Preacher whose voice sounds unbearably like Paul."
                        ),
                        "next": "b3_preacher_arrakeen",
                    },
                    {
                        "text": (
                            "The effort leaves Alia drained and suspicious of every courtier. Her spies intercept "
                            "garbled shigawire traffic from Salusa Secundus, convincing her that House Corrino "
                            "smells blood inside her divided mind."
                        ),
                        "next": "b3_laza_tigers_salusa",
                    },
                ],
            },
            {
                "text": "Interrogate the Baron's memories for Corrino weaknesses without yielding the throne of self.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "The Baron chuckles softly and unspools half a century of Imperial court secrets, "
                            "predicting Princess Wensicia's beast-handlers down to the poison-stitched cloth. "
                            "Each borrowed insight leaves a greasy residue along Alia's own thoughts."
                        ),
                        "next": "b3_laza_tigers_salusa",
                    },
                    {
                        "text": (
                            "Trading whispers with a monster costs more footing than Alia admits. By the time "
                            "she rises from the obsidian floor, her own gait carries a faint, swaggering tilt "
                            "as she marches out to greet Lady Jessica."
                        ),
                        "next": "b3_jessica_returns",
                    },
                    {
                        "text": (
                            "Rather than Corrino schemes, the Baron insists the true threat stands barefoot in "
                            "Arrakeen's plaza. Alia's hand twitches toward her ceremonial crysknife as the blind "
                            "Preacher's sermon echoes up the Temple steps."
                        ),
                        "next": "b3_preacher_arrakeen",
                    },
                ],
            },
            {
                "text": "Summon Duncan Idaho into the inner sanctum and confess the Abomination creeping closer.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Duncan's metal-glinting Tleilaxu eyes widen with fierce grief as he clasps her cold "
                            "hands, swearing to stand beside her. Together they brace for Lady Jessica's arrival, "
                            "knowing the Reverend Mother brings no easy forgiveness."
                        ),
                        "next": "b3_jessica_returns",
                    },
                    {
                        "text": (
                            "Halfway through her confession, a freezing alien laugh interrupts her throat and "
                            "bites off the plea. Horrified, Duncan steps back while Qizarate runners burst in "
                            "shouting that the blind Preacher has gathered ten thousand."
                        ),
                        "next": "b3_preacher_arrakeen",
                    },
                    {
                        "text": (
                            "Duncan's Mentat calculus locks onto a darker external pattern: whoever weakens Alia "
                            "serves Salusa Secundus. He urges immediate counter-espionage against Wensicia's "
                            "household even as he watches his wife with quiet terror."
                        ),
                        "next": "b3_laza_tigers_salusa",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_jessica_returns",
        "title": "The Return of Lady Jessica",
        "prose": (
            "Heat shimmers across Arrakeen's ferrocrete spaceport, now laced with the alien scent of "
            "irrigated grass from the greenbelt beyond the walls. Lady Jessica descends the lighter's "
            "ramp wrapped in unadorned black aba, her face calm as polished stone after nine years on "
            "Caladan. At the foot of the stairs waits Alia in emerald vestments heavy with gold trim, "
            "flanked by Duncan Idaho's taut stillness and a wall of plumed Qizarate guards. Mother and "
            "daughter embrace—and in that single brush of fingertips, Jessica feels the slick, cold "
            "stranger coiling behind Alia's pulse."
        ),
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_jessica",
        "ally_npc": "char_alia",
        "graph_x": 2600,
        "graph_y": -180,
        "options": [
            {
                "text": "Probe Alia openly with Bene Gesserit Truthsense before the entire assembled spaceport court.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Jessica's subtle cadence strikes like a silver needle; Alia's pupils dilate a "
                            "fraction too wide before a glib courtly quip covers the slip. Confirmed in her "
                            "worst suspicion, Jessica rides straight toward Sietch Tabr to test the twins."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Alia counters with ferocious priestly poise, reminding the crowd that Jessica "
                            "fled Arrakis when Paul walked blind into the sand. The barbed duel leaves Duncan "
                            "paler still as messengers race the warning back to Sietch Tabr."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Behind Alia's painted lips, the Baron's hidden intellect mirrors Jessica's exact "
                            "Prana-Bindu posture, mocking her silently. Unsettled by an enemy who knows Sisterhood "
                            "habits from inside, Jessica demands immediate private counsel with her grandchildren."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                ],
            },
            {
                "text": "Conceal Jessica's horror behind maternal warmth and slip a coded signal to Duncan.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Jessica lets her thumb press twice against Duncan's wrist in an old Caladan battle "
                            "cipher before praising Alia's swollen Temple. Buying precious days of cover, she "
                            "secures swift transport out to the twins at Sietch Tabr."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Alia buys the warmth only halfway, assigning an armed Qizarate escort that looks "
                            "suspiciously like a jailer's guard. Yet Duncan quietly alters the ornithopter flight "
                            "plan so Jessica reaches the twins ahead of Alia's inquisitors."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Alia's spies misread Jessica's restraint as Bene Gesserit submission, feeding the "
                            "Baron's vanity inside her skull. In the quiet shadow of that miscalculation, Jessica "
                            "reaches Sietch Tabr armed with lethal contingency plans."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                ],
            },
            {
                "text": "Demand immediate Bene Gesserit custody of Leto and Ghanima to screen them for Abomination.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": (
                            "The Sisterhood's cold clinical mandate hangs like frost on the spaceport air. "
                            "Alia snarls her refusal, yet Stilgar's watching scouts realize Jessica would "
                            "kill her own grandchildren rather than tolerate a second Abomination."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Duncan intervenes with smooth Mentat diplomacy, deflecting Alia's rage into an "
                            "agreement for a supervised visit at Tabr. Still, word of Jessica's grim mandate "
                            "precedes her, sharpening every nerve inside the twins' cavern."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Jessica's harshness unexpectedly pleases the Baron inside Alia, who imagines "
                            "mother and sister tearing each other apart while he keeps the Regency. At Sietch "
                            "Tabr, Leto and Ghanima weigh the sudden twin peril."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                ],
            },
            {
                "text": "Invoke the memory of Duke Leto and Caladan's rain to reach the daughter buried inside Alia.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "For one incandescent heartbeat, tears rim Alia's blue-within-blue eyes and a "
                            "frightened girl nearly clutches her mother's sleeve. Then the iron mask slams "
                            "down again, leaving Jessica heartbroken as she departs for Sietch Tabr."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "The tender appeal triggers a violent spasm behind Alia's ribs; she snaps at her "
                            "priests to clear the tarmac and vanishes into her armored groundcar. Shaken, "
                            "Jessica realizes only the twins can still save House Atreides."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "A subtle sneer crosses Alia's cheek as the ancestral parasite mocks Caladan's "
                            "gentleness as obsolete sentiment. Duncan's jaw locks in silent grief as he escorts "
                            "Jessica out toward the waiting dunes of Tabr."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_preacher_arrakeen",
        "title": "The Blind Preacher of Arrakeen",
        "prose": (
            "Beneath the bronze awning of Alia's towering Temple, the midday plaza boils with off-world "
            "pilgrims, water-peddlers, and blue-robed Qizarate watchers. Through the pressing throng walks "
            "a gaunt figure in sun-bleached desert rags, one scarred hand resting on the shoulder of a "
            "sharp-eyed youth named Assan Tariq. Where his eyes should be lie twin dark hollows seared "
            "by a Stone Burner. When the Preacher lifts his chin and condemns the golden bureaucracy built "
            "upon Muad'Dib's bones, his dry, resonant voice stops the heartbeat of every veteran Fedaykin "
            "within earshot."
        ),
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_alia",
        "ally_npc": "char_stilgar",
        "graph_x": 2600,
        "graph_y": 0,
        "options": [
            {
                "text": "Stand openly in the crowd and echo the Preacher's indictment of the corrupt Qizarate.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "The Preacher's blind face turns instantly toward the small voice in the press, "
                            "a tremor crossing his weathered cheek before he slips back into the alleyways. "
                            "Stilgar's scouts hurry the twins home as the square erupts."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Temple guards shove through the pilgrims with stun-staves raised, bruising three "
                            "water-sellers before the crowd closes around the twins. Alia watches from the "
                            "high colonnade, her fingernails carving half-moons into gilded stone."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Assan Tariq studies the young speakers with calculating desert eyes, whispering "
                            "to his blind master that the Regency's heirs are sharper than rumor claims. "
                            "That night, secret signs appear scratched upon Sietch Tabr's outer rock."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                ],
            },
            {
                "text": "Order Alia's guards to leave the blind heretic untouched lest martyrdom ignite the tribes.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Reluctantly, the Qizarate captain lowers his staff, letting the Preacher finish "
                            "his blistering sermon on water-discipline and vanish into the bazaar. Yet every "
                            "priest knows Alia's restraint was purchased at unbearable prestige cost."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "The crowd mistakes imperial mercy for guilty terror; pilgrim banners sag and "
                            "Fedaykin veterans spit into the dust before Alia's bronze doors. Back in Tabr, "
                            "Stilgar warns that Arrakeen smells like dry tinder."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "One of Alia's hidden informers tracks the Preacher's escape route not to a city "
                            "slum, but south past the irrigated margin toward legendary Jacurutu—a clue that "
                            "soon lands squarely in Leto's waiting hands."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                ],
            },
            {
                "text": "Send a discreet desert token to Assan Tariq asking whether Muad'Dib still lives.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": (
                            "The youth pockets the carved maker-hook charm without breaking stride, passing "
                            "back a single torn scrap of palm leaf scented with wild cinnamon. No name is "
                            "written, yet Leto knows his father still walks the bled."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Assan Tariq flings the token into the dry gutter with a sharp desert curse, "
                            "warning that dead prophets leave only graves for the living. Stilgar drags the "
                            "twins clear before Temple agents can trace the exchange."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Alia's secret police intercept the messenger boy but find only an empty pouch; "
                            "the Baron's inner voice hisses that Paul Atreides might yet return to steal "
                            "her throne, driving Alia toward reckless purges."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                ],
            },
            {
                "text": "Listen past the Preacher's words for the hidden grief of a prophet who flinched.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Beneath the thunderous denunciation of priests and canals, Leto hears a father's "
                            "broken apology—the sound of a man who saw the worm-skin and chose blindness "
                            "instead. Heavy with quiet resolve, the twins return to Tabr."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "The Preacher falters mid-sentence as if sensing another oracle peering into his "
                            "wound, then pivots sharply into the narrow spice-market lanes. Stilgar marvels "
                            "that a blind beggar could shake the Atreides heirs so deeply."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Ghanima grips Leto's sleeve, whispering that even a living Muad'Dib cannot save "
                            "them from Alia's collapsing sanity or House Corrino's daggers. At Sietch Tabr, "
                            "the twins prepare to split the storm."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_laza_tigers_salusa",
        "title": "The Laza Tigers of Salusa Secundus",
        "prose": (
            "Rain lashes the iron-gray basalt of Salusa Secundus, where exiled House Corrino nurses "
            "its diminished legions and bitter pride. Behind a high plaz viewport overlooking a flooded "
            "courtyard, Princess Wensicia releases two genetically honed Laza tigers—great amber predators "
            "bred for relentless desert pursuit. Across the gravel, remote-guided mannequins clad in royal "
            "Atreides tunics dart behind boulders until the beasts shred them to bright ribbons. Beside his "
            "mother stands young Farad'n, his scholarly eyes darkening with quiet disgust as Wensicia "
            "caresses the matching gift-shirts destined for Sietch Tabr."
        ),
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Golden_Path",
        "focal_npc": "char_irulan",
        "ally_npc": "char_guild_tleilax",
        "graph_x": 2600,
        "graph_y": 180,
        "options": [
            {
                "text": "Trace the Guild smuggler manifest linking Wensicia's gift chest to the embroidered tunics.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Irulan recognizes her sister Wensicia's theatrical cruelty in the overly fine "
                            "weft and hidden micro-transmitters sewn beneath the collar seams. Forewarned, "
                            "Leto smiles thinly and keeps the poisoned garments for a sharper trap."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "The Guild shipper erases the cargo trail behind three shell syndicates, leaving "
                            "only Irulan's grim intuition that her sister's peace offering smells of beast-musk. "
                            "Back at Tabr, Stilgar doubles patrols along the outer dunes."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Corrino spies note that the twins did not burn the royal shirts on arrival and "
                            "report gullible vanity back to Salusa. Wensicia orders the sleeper cage crates "
                            "smuggled onto the next Arrakis spice freighter."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                ],
            },
            {
                "text": "Send a discreet Corrino family warning through Irulan aimed straight at young Farad'n.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Farad'n reads his aunt Irulan's oblique historical gloss on failed assassins "
                            "and realizes his mother is gambling House Corrino's survival on two trained cats. "
                            "Quietly, the young heir begins distancing his Sardaukar officers from Wensicia."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Wensicia's chamberlain intercepts the diplomatic pouch before Farad'n breaks its "
                            "wax seal, mistaking Irulan's caution for Atreides fear. Emboldened, she dispatches "
                            "the tiger-handler toward the dry wadis south of Sietch Tabr."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "The Tleilaxu observer at Salusa's court notes Farad'n's growing distaste for his "
                            "mother's brutality and flags him as an unexpectedly malleable future piece. Meanwhile, "
                            "the twins gather in Tabr to choose their battleground."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                ],
            },
            {
                "text": "Let the Laza trap spring deliberately so Leto can vanish into the deep desert.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Only by dying in the eyes of Alia, the Sisterhood, and House Corrino can Leto "
                            "walk free toward Jacurutu. Ghanima absorbs his cold blueprint with tearless "
                            "courage as both prepare for the bloody desert theater."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Irulan guesses half the reckless stratagem from Leto's calm gaze and begs him "
                            "not to gamble his nine-year-old flesh against clawed killers. Leto answers only "
                            "that monsters fear dead princes least of all."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "A stray prescient ripple warns that Ghanima's survival under Alia's Truthsayer "
                            "scrutiny will require burying her brother's survival beneath true self-hypnosis. "
                            "The price of the ruse sharpens as dusk seals Tabr."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                ],
            },
            {
                "text": "Press the Guild for an embargo on Salusa Secundus until Wensicia surrenders her plot.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "LTE",
                "gate_threshold": 0.15,
                "reactions": [
                    {
                        "text": (
                            "Threatened with thinner melange quotas, Guild factors delay two Corrino supply "
                            "liners in orbit—yet the crated beasts have already slipped onto Arrakis via "
                            "smuggler barges, forcing the twins to face the coming crossroads."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Alia hijacks the diplomatic protest to posture before the Landsraad, turning "
                            "Corrino intrigue into fresh fuel for her paranoid purges. Irulan sighs that "
                            "imperial edicts never stopped a silent predator in the dunes."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                    {
                        "text": (
                            "Guild Steersmen peer through murky spice gas and detect a strange blank shadow "
                            "gathering around the twins—neither Corrino nor Alia will control what rises "
                            "from the coming clash outside Sietch Tabr."
                        ),
                        "next": "b3_twins_crossroads",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_twins_crossroads",
        "title": "The Crossroads of the Twins",
        "prose": (
            "\"Two knives must cut from opposite sides of the hide, or the beast swallows the hand "
            "that holds the single blade.\" — Sietch Tabr Battle Proverb.\n\n"
            "Midnight cools the stone ribs of Sietch Tabr. In the dark spice-locker where no spying "
            "distort-field reaches, Leto and Ghanima spread two maps across a water-skin: the jagged "
            "arroyos beyond the Shield Wall where Wensicia's Laza tigers wait and rumors of hidden "
            "Jacurutu whisper on the south wind; and the bronze labyrinth of Arrakeen, where Alia's "
            "Abomination tightens around Lady Jessica, Duncan Idaho, and Stilgar's divided tribes. "
            "No single path holds both battles. Tonight the Atreides chronicle cleaves in two."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_jessica",
        "ally_npc": "char_stilgar",
        "graph_x": 2700,
        "graph_y": 0,
        "options": [
            {
                "text": "Walk out into the desert arroyos in Wensicia's rigged tunics and hunt the road to Jacurutu.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Leto fastens the embroidered Corrino collar over his stillsuit while Ghanima "
                            "commits the hypnotic trigger-phrase to deep memory. Slipping past Tabr's moisture "
                            "seals before dawn, the twins step straight into the predators' waiting canyon."
                        ),
                        "next": "b3_laza_ambush",
                    },
                    {
                        "text": (
                            "Stilgar catches them near the rock lip, his heart torn between desert pride and "
                            "dread of unseen killers. Still, he yields the trail to their quiet steel, watching "
                            "two small silhouettes vanish toward the red arroyo."
                        ),
                        "next": "b3_laza_ambush",
                    },
                    {
                        "text": (
                            "Before the twins reach the outer rocks, an urgent coded flash erupts from "
                            "Arrakeen: Alia's guards are moving to seize Lady Jessica inside the palace "
                            "gardens, pulling Duncan Idaho into a desperate rescue."
                        ),
                        "next": "b3_jessica_abduction",
                    },
                ],
            },
            {
                "text": "Turn the battle toward Arrakeen's Regency and shield Lady Jessica from Alia's trap.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Word flashes along Stilgar's covert desert relay to Duncan Idaho inside the Keep: "
                            "Alia's inner Baron has marked Jessica for quiet elimination. Before sunrise, "
                            "iron rotors roar over the Regency's walled gardens."
                        ),
                        "next": "b3_jessica_abduction",
                    },
                    {
                        "text": (
                            "Jessica rejects passive refuge and insists on moving the fight onto Salusa "
                            "Secundus itself, leaving Duncan to stage an audacious abduction under the "
                            "very noses of Alia's bewildered Qizarate palace guard."
                        ),
                        "next": "b3_jessica_abduction",
                    },
                    {
                        "text": (
                            "While Arrakeen braces for palace upheaval, Wensicia's sleeper signal triggers "
                            "early in the hills behind Tabr. A dry cough rolls out of the shale cleft as "
                            "two Laza tigers bound onto the twins' trail."
                        ),
                        "next": "b3_laza_ambush",
                    },
                ],
            },
            {
                "text": "Split the twins' destiny deliberately: fake Leto's death in the dunes while Regency intrigues burn.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Ghanima touches her brother's brow in silent farewell, sealing the tragic bargain "
                            "between them. Leto turns southward toward the Laza beasts and hidden Jacurutu, "
                            "ready to surrender his boyhood to the desert."
                        ),
                        "next": "b3_laza_ambush",
                    },
                    {
                        "text": (
                            "The twin gambit depends on Jessica surviving Alia's venom long enough to reshape "
                            "Farad'n Corrino. As Leto slips away, the camera of history swings to Arrakeen's "
                            "garden wall where Duncan draws his blade."
                        ),
                        "next": "b3_jessica_abduction",
                    },
                    {
                        "text": (
                            "Jessica reads the cold precision in Leto's departure and realizes with a chill "
                            "that her grandson has outgrown Bene Gesserit calculation—already striding toward "
                            "the clawed ambush waiting beneath the red dawn."
                        ),
                        "next": "b3_laza_ambush",
                    },
                ],
            },
            {
                "text": "Confront Lady Jessica directly about her secret orders to test the twins' sanity.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Jessica's composure barely flickers when Leto names her hidden Wallach IX mandate, "
                            "yet she lowers her voice and warns that Alia's assassins strike tonight. Duncan's "
                            "ornithopter already hovers dark above Arrakeen's terraced palms."
                        ),
                        "next": "b3_jessica_abduction",
                    },
                    {
                        "text": (
                            "Rather than deny her lethal contingency, Jessica challenges Leto to prove his "
                            "ego in the open bled without Sisterhood crutches. Accepting the gauntlet, Leto "
                            "marches into the arroyo where yellow eyes already gleam."
                        ),
                        "next": "b3_laza_ambush",
                    },
                    {
                        "text": (
                            "Stilgar overhears the icy exchange between grandmother and heir, realizing no "
                            "Atreides is safe under Alia's roof. He dispatches secret riders toward Arrakeen "
                            "just as Duncan breaks into Jessica's pavilion."
                        ),
                        "next": "b3_jessica_abduction",
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # ACT II-A: JACURUTU & THE SANDTROUT SKIN (9 encounters)
    # =========================================================================
    {
        "id": "b3_laza_ambush",
        "title": "Blood on the Dune: The Laza Ambush",
        "prose": (
            "\"To vanish from an oracle's net, a prince must leave behind a corpse his enemies can "
            "weep over with genuine relief.\" — Leto II, Desert Fragments.\n\n"
            "Red morning breaks across the wind-carved arroyo south of Sietch Tabr. Two tawny blurs "
            "explode from behind a ridge of sandstone—Wensicia's Laza tigers, honed on the exact "
            "transmitter pulse stitched into the twins' gilded tunics. Dust erupts in stinging plumes "
            "as a forepaw slashes rock centimeters from Ghanima's throat. Leto whips off his decoy shirt "
            "and sprints up a dry shale chute, drawing the larger killer after him while his sister "
            "dives for a narrow fissure and locks the terrible lie inside her own mind."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Ecology_Spice",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_irulan",
        "graph_x": 2800,
        "graph_y": -320,
        "options": [
            {
                "text": "Lure the lead tiger onto loose scree, leave a bloodied tunic shred, and vanish south.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Leto triggers a rockslide that crushes one hunter's hindquarters, smears his own "
                            "scraped forearm across the torn Corrino silk, and sprints south into the deep erg—straight "
                            "into the waiting ambush of Jacurutu's water-stealers."
                        ),
                        "next": "b3_namri_jacurutu",
                    },
                    {
                        "text": (
                            "The surviving beast grazes Leto's ribs before plunging down the shale drop. "
                            "Feverish from shock and spice-dust, the boy staggers southward across white dunes "
                            "as ancestral voices surge like dark surf inside his skull."
                        ),
                        "next": "b3_spice_trance_abyss",
                    },
                    {
                        "text": (
                            "Stilgar's search party finds only torn silk and wet crimson sand, confirming "
                            "Leto's death to a weeping Irulan. Far south beneath hidden rock, scarred desert "
                            "men haul the breathing boy down into Jacurutu."
                        ),
                        "next": "b3_namri_jacurutu",
                    },
                ],
            },
            {
                "text": "Stand beside Ghanima and kill both Laza beasts with crysknife precision and shale.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Moving in terrifying ancestral combat rhythm, Leto slips under the first beast's "
                            "jaw and drives milky crystal home. Yet the violence wakes a roaring swarm of "
                            "warrior-memories that nearly overwhelms his nine-year-old mind."
                        ),
                        "next": "b3_spice_trance_abyss",
                    },
                    {
                        "text": (
                            "The beasts fall bleeding in the gully, yet Ghanima urges Leto to disappear anyway "
                            "before Alia's ornithopters swoop down. Running blind into the southern erg, he "
                            "walks straight into Namri's camouflaged desert net."
                        ),
                        "next": "b3_namri_jacurutu",
                    },
                    {
                        "text": (
                            "A hidden Corrino spotter sees the tiger die and triggers an emergency poison dart "
                            "from the ridge; Leto ducks half a breath late, stumbling southward in a burning "
                            "spice-fever toward forbidden Jacurutu."
                        ),
                        "next": "b3_spice_trance_abyss",
                    },
                ],
            },
            {
                "text": "Trigger Ghanima's deep hypnotic lock immediately so she survives Alia's merciless Truthsayer eyes.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Leto shouts the cadence as claws rake stone behind him; Ghanima's eyes glaze "
                            "with genuine, devastating grief. Free of anyone knowing he lives, Leto races "
                            "south until Namri's silent raiders drag him beneath the dunes."
                        ),
                        "next": "b3_namri_jacurutu",
                    },
                    {
                        "text": (
                            "Parting from his sister tears a raw wound inside Leto's psyche, leaving him "
                            "dangerously exposed as he treks across the burning erg. Half-delirious by "
                            "nightfall, he falls into a churning spice-vision abyss."
                        ),
                        "next": "b3_spice_trance_abyss",
                    },
                    {
                        "text": (
                            "Stilgar rescues a sobbing Ghanima whose genuine tears fool even Irulan's sharp "
                            "gaze. Miles away, the 'dead' prince lets desert outcasts capture him alive, "
                            "knowing Jacurutu holds the secret of Arrakis's vanished water."
                        ),
                        "next": "b3_namri_jacurutu",
                    },
                ],
            },
            {
                "text": "Strip the transmitter wire and turn the hunter-beast's scent trail back on its handler.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Hurling the stripped transmitter collar toward the ridge bush, Leto sends the "
                            "maddened tiger tearing straight into Wensicia's hidden observer. In the chaos, "
                            "Leto crosses the southern dune crest toward Jacurutu's dark spires."
                        ),
                        "next": "b3_namri_jacurutu",
                    },
                    {
                        "text": (
                            "The handler's dying scream mingles with wild roaring, jolting open ancient "
                            "battle-echoes inside Leto's blood. He flees southward across the open bled, "
                            "struggling to hold his own name against the ancestral surge."
                        ),
                        "next": "b3_spice_trance_abyss",
                    },
                    {
                        "text": (
                            "Desert scavengers tracking the Corrino agent's ornithopter find the boy instead "
                            "and drug his water-tube with heavy melange essence—pitching Leto headlong into "
                            "the abyss of Other Memory beneath Fondak."
                        ),
                        "next": "b3_spice_trance_abyss",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_namri_jacurutu",
        "title": "Captive of Jacurutu",
        "prose": (
            "Far beyond the greening margin where no imperial map dares draw a contour, the mythical "
            "cast-out sietch of Jacurutu—whispered among smugglers as Fondak—hides beneath jagged "
            "black basalt. Bound in a windowless rock cell smelling of stolen cistern water and stale "
            "melange, Leto faces Namri, a lean, scar-cheeked water-stealer whose cold desert eyes betray "
            "no reverence for Muad'Dib's blood. Namri sets a brass vial of concentrated spice essence "
            "upon the stone ledge: someone rich and ruthless has paid him to force the boy into spice "
            "trance—and slay him on the spot if Abomination answers."
        ),
        "primary_axis": "Ecology_Spice",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_guild_tleilax",
        "ally_npc": "char_jessica",
        "graph_x": 2900,
        "graph_y": -420,
        "options": [
            {
                "text": "Drink Namri's concentrated spice essence willingly to master the hidden visions of Jacurutu.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Leto tips the burning blue vial down his throat before Namri's blade can twitch, "
                            "riding the metabolic lightning into deep awareness. Emerging from the vault at "
                            "dusk, he already feels the wet sandtrout calling beneath the crust."
                        ),
                        "next": "b3_sandtrout_symbiosis",
                    },
                    {
                        "text": (
                            "The unrefined essence detonates like liquid fire along Leto's nerves, leaving him "
                            "trembling on the stone pallet while gentle Sabiha cools his forehead with damp "
                            "linen and whispers of an ordinary, peaceful escape."
                        ),
                        "next": "b3_sabiha_temptation",
                    },
                    {
                        "text": (
                            "Namri leans close to hear the boy rave like Alia, only to recoil when Leto speaks "
                            "in calm, terrifying stillness about stolen sandtrout traps. By midnight, Leto slips "
                            "his guards and reaches the moist dunes outside."
                        ),
                        "next": "b3_sandtrout_symbiosis",
                    },
                ],
            },
            {
                "text": "Negotiate with Namri by exposing the smuggler syndicate and Jessica's hidden purse.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Namri's dark eyes narrow when the nine-year-old names the exact off-world Guild "
                            "factors laundering Fondak's illegal spice hoard. Unsure whether he holds a boy "
                            "or a demon, Namri assigns his niece Sabiha to watch him."
                        ),
                        "next": "b3_sabiha_temptation",
                    },
                    {
                        "text": (
                            "Threatened with exposure, Namri snarls and forces the brass flask between Leto's "
                            "teeth anyway, binding his wrists to the iron ring. Only Sabiha's quiet mercy "
                            "spares the boy from choking on the bitter dose."
                        ),
                        "next": "b3_sabiha_temptation",
                    },
                    {
                        "text": (
                            "While Namri confers nervously with his smuggler elders in the cistern hall, Leto "
                            "tests the mortar around the moisture drain, slips through the old qanat shaft, "
                            "and walks barefoot onto the silver desert crust."
                        ),
                        "next": "b3_sandtrout_symbiosis",
                    },
                ],
            },
            {
                "text": "Read the stolen cistern walls to discover how Jacurutu hoards living sandtrout.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Behind the lime-crusted stone seals, Leto hears the faint liquid rustle of captive "
                            "little makers penned away from open dunes. Understanding crashes over him like "
                            "thunder: these slick creatures are the armor of eternity."
                        ),
                        "next": "b3_sandtrout_symbiosis",
                    },
                    {
                        "text": (
                            "Namri catches Leto inspecting the concealed water-locks and laughs darkly, boasting "
                            "that Shuloch will outlast Alia's green folly. Yet his young attendant Sabiha "
                            "gazes at the strange prisoner with troubling tenderness."
                        ),
                        "next": "b3_sabiha_temptation",
                    },
                    {
                        "text": (
                            "The hidden ecology confirms every grim calculation: without intervention, Jacurutu's "
                            "hoarders and Arrakeen's canals will kill every wild worm together. Wait no longer—Leto "
                            "breaks the cistern latch and steps onto the night sand."
                        ),
                        "next": "b3_sandtrout_symbiosis",
                    },
                ],
            },
            {
                "text": "Feign harmless childlike terror to lull Namri's guards and slip the cavern locks.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Playing a frightened nine-year-old tears no cracks in Leto's inner citadel; it "
                            "melts young Sabiha's suspicion first, drawing her close to the cell bars with "
                            "fresh fruit, warm blankets, and unguarded desert talk."
                        ),
                        "next": "b3_sabiha_temptation",
                    },
                    {
                        "text": (
                            "Namri sneers at the boy's apparent fragility, yet refuses to relax his blade "
                            "until the spice-trance finishes. Waiting for the guard shift, Leto picks the "
                            "old latch with a wire rib and flees into the dunes."
                        ),
                        "next": "b3_sandtrout_symbiosis",
                    },
                    {
                        "text": (
                            "Sabiha alone sees the ancient stillness beneath the trembling act, recognizing "
                            "a loneliness vast as the empty bled. She unlocks the chamber not out of folly, "
                            "but hoping to pull him back toward mortal warmth."
                        ),
                        "next": "b3_sabiha_temptation",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_spice_trance_abyss",
        "title": "The Spice-Trance Abyss",
        "prose": (
            "Saturated with raw melange essence inside Jacurutu's black stone cell, Leto plunges past "
            "flesh into the blinding ocean of Other Memory. Billions of ancestral mouths open at once—kings, "
            "butchers, priests, and the greasy chuckling shadow of Baron Vladimir Harkonnen—each ravenous "
            "to wear nine-year-old bones and walk beneath the sun again. Beyond their clamor yawns Kralizec, "
            "the Typhoon Struggle at the end of time, where prescient machines hunt a trapped humanity to "
            "dust. If Leto loses himself here, Alia's doom claims the last Atreides son; if he survives, "
            "he must forge an inner parliament stronger than any single ego."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Golden_Path",
        "focal_npc": "char_harkonnen",
        "ally_npc": "char_alia",
        "graph_x": 2900,
        "graph_y": -220,
        "options": [
            {
                "text": "Forge a covenant with ancient Pharaoh Harum to build an executive treaty inside the mind.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Out of bronze-age dusk steps stern, sunlit Harum, locking arms with Paul's "
                            "lucidity and Leto's fierce will. The mob falls silent behind a constitutional "
                            "inner council—clearing Leto's eyes for the sandtrout metamorphosis ahead."
                        ),
                        "next": "b3_sandtrout_symbiosis",
                    },
                    {
                        "text": (
                            "Harum's iron pact holds the Baron at bay, yet demands Leto pay an appalling "
                            "toll: surrender ordinary mortal youth forever. Gasping back into breath, Leto "
                            "opens his eyes to Sabiha's trembling hand upon his cheek."
                        ),
                        "next": "b3_sabiha_temptation",
                    },
                    {
                        "text": (
                            "The executive harmony stabilizes Leto's pulse so completely that Namri's watchers "
                            "think him dead until he rises with golden-blue calm, already sensing the living "
                            "little makers squirming beneath the damp sand outside."
                        ),
                        "next": "b3_sandtrout_symbiosis",
                    },
                ],
            },
            {
                "text": "Turn away from the monstrous vision of Kralizec and cling to a small, human future.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Flinching from three millennia of solitary scale and dust, Leto anchors his soul "
                            "in simple mortal fragrance—warm bread, laughter, and the dark-eyed girl waiting "
                            "at his bedside in Shuloch's cool shadow."
                        ),
                        "next": "b3_sabiha_temptation",
                    },
                    {
                        "text": (
                            "Even as he flees the terrible corridor, the sight of silent, lifeless human "
                            "worlds burns behind his eyelids like branding iron. He wakes drenched in bitter "
                            "sweat, knowing mercy and extinction now wear the same face."
                        ),
                        "next": "b3_sabiha_temptation",
                    },
                    {
                        "text": (
                            "Refusal invites the Baron's silky whisper inside the trance—promising pleasure, "
                            "palaces, and power without sacrifice. Revolted by that mirror of Alia's ruin, "
                            "Leto hurls himself toward the cold, clean sandtrout dunes."
                        ),
                        "next": "b3_sandtrout_symbiosis",
                    },
                ],
            },
            {
                "text": "Stare straight into the Baron's ancestral grin and strip away his power through laughter.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Recognizing the Baron as nothing grander than a frightened glutton hiding behind "
                            "cruelty shrinks the phantom to dry ash. Sovereign within his own bones, Leto "
                            "walks free of the cell toward the moonlit sandtrout crust."
                        ),
                        "next": "b3_sandtrout_symbiosis",
                    },
                    {
                        "text": (
                            "The Baron's venom retreats spitting curses that Leto will become a far crueler "
                            "tyrant than Giedi Prime ever bred. Shaken by the ugly kernel of truth, Leto "
                            "wakes beside Sabiha's quiet desert tenderness."
                        ),
                        "next": "b3_sabiha_temptation",
                    },
                    {
                        "text": (
                            "Stripping away the Baron's mask exposes the exact trap that swallowed Alia whole. "
                            "Pity and iron duty fuse inside Leto's chest as he steps beyond Shuloch's stone "
                            "walls to summon the little makers."
                        ),
                        "next": "b3_sandtrout_symbiosis",
                    },
                ],
            },
            {
                "text": "Drink deeper of the ancestral tide to learn why Paul Muad'Dib fled the Golden Path.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Inside Paul's remembered agony, Leto tastes Chani's warmth and understands at last "
                            "why his father could never trade love for worm-hide. Weeping silently for both "
                            "of them, Leto commits himself to the symbiosis."
                        ),
                        "next": "b3_sandtrout_symbiosis",
                    },
                    {
                        "text": (
                            "Paul's echoed grief floods Leto's young veins so vividly that Sabiha's presence "
                            "at the alcove doorway glows like Chani reborn. For one perilous hour, the Golden "
                            "Path trembles beside a mortal woman's touch."
                        ),
                        "next": "b3_sabiha_temptation",
                    },
                    {
                        "text": (
                            "Too much ancestral memory blurs the boundary between father and son until ancient "
                            "Harum snaps the thread taut. Leto wakes with blue-black eyes fixed on the deep "
                            "sand—where only one road outruns extinction."
                        ),
                        "next": "b3_sandtrout_symbiosis",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_sabiha_temptation",
        "title": "Sabiha and the Mortal Future",
        "prose": (
            "Cool twilight fills the sandstone chamber above Shuloch's secret cisterns. Sabiha, niece "
            "of the smuggler Muriz, wrings a damp linen cloth over a clay basin and lays it gently "
            "against Leto's spice-fevered brow. Her voice holds no priestly awe, only quick desert humor "
            "and quiet kindness. As her bare fingers brush his collarbone, a luminous prescient branch "
            "unfolds before Leto's inner eye: a modest oasis home, children laughing in red dusk, warm "
            "mortal skin growing gray beside hers—while far beyond their quiet lifetime, uninoculated "
            "humanity drifts peacefully toward absolute erasure."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Tyranny_Scattering",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_jessica",
        "graph_x": 3000,
        "graph_y": -420,
        "options": [
            {
                "text": "Kiss Sabiha's palm in gentle farewell and step out to shatter the water-stealers' qanats.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Sabiha reads the terrible tenderness in his nine-year-old eyes and understands "
                            "before a word is spoken that she cannot keep him. Slipping out beneath the twin "
                            "moons, Leto sprints straight for Shuloch's main canal."
                        ),
                        "next": "b3_shuloch_qanat_smash",
                    },
                    {
                        "text": (
                            "Before Leto can leave the oasis edge, Sabiha whispers that a blind prophet waits "
                            "by the dry rock spire two leagues west—a man whose ragged shadow smells of "
                            "Sietch Tabr and ancient sorrow."
                        ),
                        "next": "b3_preacher_desert_meeting",
                    },
                    {
                        "text": (
                            "At the tunnel mouth, weathered boots scrape the basalt: Gurney Halleck blocks "
                            "the exit with a drawn crysknife and grim orders from Lady Jessica, demanding "
                            "to see whether Abomination walks in Leto's skin."
                        ),
                        "next": "b3_gurney_revelation",
                    },
                ],
            },
            {
                "text": "Linger in Sabiha's warmth and question whether any tyrant has the right to own tomorrow.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "For one precious watch of the stars, Leto lets himself simply be human, listening "
                            "to Sabiha's desert songs. Yet dawn brings Gurney Halleck's stern knock and the "
                            "unforgiving truth behind Lady Jessica's secret test."
                        ),
                        "next": "b3_gurney_revelation",
                    },
                    {
                        "text": (
                            "Sabiha senses the storm gathering in his silence and guides him across the outer "
                            "ridge at first light, where a gaunt blind traveler rests against bleached stone "
                            "with a boy holding his water-tube."
                        ),
                        "next": "b3_preacher_desert_meeting",
                    },
                    {
                        "text": (
                            "The brief mercy only sharpens Leto's horror when he sees Shuloch's pumps bleeding "
                            "the deep erg dry at sunrise. Vaulting the rock wall, he charges the ferrocrete "
                            "sluice gates with furious clarity."
                        ),
                        "next": "b3_shuloch_qanat_smash",
                    },
                ],
            },
            {
                "text": "Ask Sabiha who truly rules Shuloch and where the blind Preacher finds desert shelter.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Lowering her eyes, Sabiha draws a dry wadi mark in the dust where the blind "
                            "Preacher waits for no living Fremen save one. Following her compass line across "
                            "cool dunes, Leto climbs toward that fateful ridge."
                        ),
                        "next": "b3_preacher_desert_meeting",
                    },
                    {
                        "text": (
                            "Her nervous glance toward the smuggler barracks gives away another guest: an "
                            "inkvine-scarred off-world warrior carrying a Caladan baliset. Leto walks straight "
                            "to the stone bunker to confront Gurney Halleck."
                        ),
                        "next": "b3_gurney_revelation",
                    },
                    {
                        "text": (
                            "Sabiha confesses that Shuloch's elders sell stolen water to corrupt Arrakeen "
                            "priests while the southern worms starve. Cold anger sealing his heart, Leto "
                            "turns away toward the roaring headworks of the secret qanat."
                        ),
                        "next": "b3_shuloch_qanat_smash",
                    },
                ],
            },
            {
                "text": "Remember Sabiha's kindness as the final human touch before locking the predator's heart.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Tyranny_Scattering",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "He stores the scent of her spice-soap and warm breath inside a sealed chamber "
                            "of memory that three thousand years will never erase, then unleashes his new "
                            "strength upon Shuloch's despised irrigation locks."
                        ),
                        "next": "b3_shuloch_qanat_smash",
                    },
                    {
                        "text": (
                            "Gurney Halleck intercepts him at the outer cistern with suspicious steel, stunned "
                            "by the ancient grief in a child's gaze as Leto speaks calmly of Jessica's secret "
                            "commission and the hard road ahead."
                        ),
                        "next": "b3_gurney_revelation",
                    },
                    {
                        "text": (
                            "Only one soul on Arrakis can comprehend the cost of surrendering mortal love to "
                            "the desert. Turning his face west toward the rising wind, Leto walks out to "
                            "meet the blind Preacher alone."
                        ),
                        "next": "b3_preacher_desert_meeting",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_sandtrout_symbiosis",
        "title": "The Skin That Is Not My Own",
        "prose": (
            "Under the frost-pale disc of Arrakis's first moon, Leto strips off his torn stillsuit beside "
            "a damp salt-pan beyond Shuloch and plunges both bare arms into the cool grit. Drawn by his "
            "body's moisture and his spice-saturated chemistry, slick pearlescent sandtrout swarm upward—thin, "
            "leathery crescents humming with primal hunger. One by one he presses them along his ribs, "
            "his thighs, his small boyish shoulders. Translucent cilia root into his pores, drinking his "
            "sweat and fusing edge to edge into a gleaming, hyper-dense living membrane. The boy dies "
            "softly inside the armor; the pre-worm rises."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Ecology_Spice",
        "focal_npc": "char_guild_tleilax",
        "ally_npc": "char_harkonnen",
        "graph_x": 3000,
        "graph_y": -220,
        "options": [
            {
                "text": "Surrender completely to the living membrane and test its terrifying speed against the qanats.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Every muscle floods with explosive, hydraulic strength as sandtrout fibers knit "
                            "across his joints. Clearing ten-meter dune crests in effortless bounds, Leto "
                            "descends like a silver storm upon Shuloch's forbidden waterworks."
                        ),
                        "next": "b3_shuloch_qanat_smash",
                    },
                    {
                        "text": (
                            "His first bounding stride carries him miles into the silent erg, straight toward "
                            "a solitary fireless camp where the blind Preacher tilts his empty eye sockets "
                            "and whispers his son's true name."
                        ),
                        "next": "b3_preacher_desert_meeting",
                    },
                    {
                        "text": (
                            "Returning past Shuloch's rock perimeter with sand falling like silk from his "
                            "pale membrane, Leto steps directly into the shocked gun-sight of Gurney Halleck, "
                            "whose hand trembles on his drawn crysknife."
                        ),
                        "next": "b3_gurney_revelation",
                    },
                ],
            },
            {
                "text": "Hold the sandtrout back from the face and hands to preserve a final vestige of human grace.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "By ferocious Prana-Bindu nerve control, Leto forces the creeping cilia to halt "
                            "at his jawline and wrists, keeping his boy's face free. Thus masked and armored, "
                            "he goes to face his blind father in the erg."
                        ),
                        "next": "b3_preacher_desert_meeting",
                    },
                    {
                        "text": (
                            "The unsealed skin burns fiercely where flesh meets alien hide, reminding him "
                            "what centuries of transformation will exact. Gurney Halleck discovers him clutching "
                            "his ribs behind a basalt outcrop and demands answers."
                        ),
                        "next": "b3_gurney_revelation",
                    },
                    {
                        "text": (
                            "Even half-restrained, the symbiosis grants strength enough to crack basalt with "
                            "an open palm. Knowing Arrakis's wet transformation cannot wait, Leto streaks "
                            "toward the gleaming locks of Shuloch's qanat."
                        ),
                        "next": "b3_shuloch_qanat_smash",
                    },
                ],
            },
            {
                "text": "Taste the chemical memory of the little makers to read the dying pulse of Dune's biosphere.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Through a million tiny sensory pores, Leto feels the planet's deep aquifers "
                            "drowning the last wild sandplankton blooms. Fury and grief merge into action as "
                            "he bolts across the ridge toward Shuloch's canal."
                        ),
                        "next": "b3_shuloch_qanat_smash",
                    },
                    {
                        "text": (
                            "The planet's fevered dream carries one sharp, anomalous heartbeat across the "
                            "sand—a blind man walking with old Fremen rhythm. Drawn by blood and prophecy, "
                            "Leto runs westward to confront the Preacher."
                        ),
                        "next": "b3_preacher_desert_meeting",
                    },
                    {
                        "text": (
                            "Tleilaxu and Guild eyes in orbit can never duplicate what just knitted onto "
                            "human bone. Yet when Gurney Halleck intercepts him at Shuloch's rim, the old "
                            "warmaster sees only a terrifying Atreides miracle."
                        ),
                        "next": "b3_gurney_revelation",
                    },
                ],
            },
            {
                "text": "Lock the inner Pharaoh-council tight before the alien metabolism can tilt ego into frenzy.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Harum and the inner council brace against the sudden flood of nonhuman hunger, "
                            "bending worm-instinct beneath sovereign will. Calm as deep sandstone, Leto walks "
                            "into Gurney Halleck's ambush without flinching."
                        ),
                        "next": "b3_gurney_revelation",
                    },
                    {
                        "text": (
                            "The Baron's faint ghost hisses from the locked basement of memory, appalled by "
                            "this fleshly renunciation. Laughing softly into the cold wind, Leto rockets "
                            "across the silver dunes toward Shuloch's sluice gates."
                        ),
                        "next": "b3_shuloch_qanat_smash",
                    },
                    {
                        "text": (
                            "Steady in body and terrifyingly lucid in mind, Leto realizes his father must "
                            "touch this living skin before stepping onto Alia's Temple steps. He races the "
                            "dawn wind toward the Preacher's ridge."
                        ),
                        "next": "b3_preacher_desert_meeting",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_shuloch_qanat_smash",
        "title": "The Breaking of the Qanats",
        "prose": (
            "Moonlight silvers the ferrocrete canal running east from Shuloch's hidden pumping towers, "
            "carrying stolen aquifer water toward the manicured groves of Arrakeen's water-barons. "
            "Moving faster than a stooping hawk, Leto drops from the dune crest in a shimmering pale "
            "skin that sheds lasgun-heat and sand alike. Two drowsy canal guards barely lift their "
            "maula rifles before the nine-year-old silhouette smashes the steel sluice wheel with a "
            "single open palm. Concrete cracks like dry bone; foaming blue water explodes across thirsty "
            "dunes, evaporating into mist as Leto announces war upon Arrakis's false paradise."
        ),
        "primary_axis": "Ecology_Spice",
        "secondary_axis": "Tyranny_Scattering",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_guild_tleilax",
        "graph_x": 3100,
        "graph_y": -440,
        "options": [
            {
                "text": "Wreck the entire pumping station and proclaim the return of the living desert.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Steel turbines scream and buckle beneath impossible fists; mist rises fifty "
                            "meters into the freezing night. Terrified guards flee north shouting that a "
                            "desert djinn walks the erg, heralding Leto's return from the dead."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                    {
                        "text": (
                            "Guild weather satellites record the sudden hydraulic collapse and relay panic "
                            "straight to Arrakeen's Keep. Racing the storm of his own legend, Leto streaks "
                            "north toward the Temple steps where the Preacher awaits."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Traditionalist Fremen patrol riders catch sight of the leaping armored child "
                            "shattering the hated canals and drop to one knee on the dune crest, rallying "
                            "silently behind his unstoppable march toward Arrakeen."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                ],
            },
            {
                "text": "Spare the guards and send them to Arrakeen bearing warning of the Worm-King's arrival.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Leto bends their rifle barrels into neat knots and sets the trembling sentries "
                            "back onto the north trail unharmed. Their breathless testimony races through "
                            "every sietch hours ahead of his startling return."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                    {
                        "text": (
                            "Mercy only makes the legend sharper; Qizarate priests dismiss the guards as "
                            "spice-drunk until the blind Preacher climbs the Temple steps next morning and "
                            "names the coming storm aloud."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "One veteran guard recognizes Stilgar's old water-discipline in the strange boy's "
                            "eyes and slips off to warn Sietch Tabr's rebels instead of Alia, smoothing "
                            "Leto's path out of the erg."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                ],
            },
            {
                "text": "Divert the shattered qanat directly onto buried sandtrout beds to seed a new desert core.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Heaving boulders with effortless grace, Leto channels the dying torrent straight "
                            "into sterile gypsum flats where wild sandtrout will lock the moisture deep. "
                            "The desert sighs beneath his feet as he turns north."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                    {
                        "text": (
                            "The ecological surgery takes precious hours; by the time Leto clears the southern "
                            "Shield Wall, drums already thunder in Arrakeen Square where the blind Preacher "
                            "ascends Alia's fatal basalt staircase."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "CHOAM water-barons wake to dry trenches and hysterical telemetry, sending spice "
                            "futures screaming upward across the Imperium just as Leto breaks cover above "
                            "the northern suburbs of Arrakeen."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                ],
            },
            {
                "text": "Strike in utter silence and vanish before dawn so Alia blames Stilgar's desert rebels.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Tyranny_Scattering",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "When sunrise reveals twisted steel and dry silt, Alia's Baron-ridden mind snaps "
                            "at ghosts, pulling Temple troops away from the plaza just as the blind Preacher "
                            "steps forward for his final sermon."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "The stealth cracks when a young Fremen herder spots the boy bounding effortlessly "
                            "over a forty-meter dune. Half myth, half terror, word of Leto's resurrection "
                            "surges ahead of him toward Tabr."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                    {
                        "text": (
                            "Leaving no witness denies the Guild any rational forecast. Blind in their spice "
                            "tanks, the Navigators watch helplessly as Leto descends straight upon Arrakeen's "
                            "blood-stained Temple steps."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_preacher_desert_meeting",
        "title": "Father and Son in the Erg",
        "prose": (
            "Dawn bleeds copper across a knife-edged rock spire deep in the open erg. Waiting in the "
            "lee of the wind sits the blind Preacher, his frayed aba dusted white with alkaline sand, "
            "Assan Tariq crouched warily ten paces off. When Leto halts before him—nine-year-old face "
            "rising out of a pale, shimmering carapace of fused sandtrout—no courtly title breaks the "
            "silence. Two broken oracles measure one another across the dry air: Paul Muad'Dib, who "
            "glimpsed the Golden Path and fled into blindness to keep his humanity, and the son who "
            "has already put on the monster's skin."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_alia",
        "ally_npc": "char_stilgar",
        "graph_x": 3100,
        "graph_y": -320,
        "options": [
            {
                "text": "Confront Paul gently: you saw Kralizec and flinched, so I must bear the worm-skin.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Paul's scarred hand trembles as he touches the cool, alien membrane along his "
                            "son's forearm. 'My skin is not my own,' Leto whispers; weeping silently, the "
                            "Preacher bows his head and prepares for Arrakeen's steps."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Anger flares in Paul's dry voice—warning that three thousand years of tyranny "
                            "will make humanity loathe the Atreides name forever. Leto answers softly that "
                            "hatred is the lesson, and starts north from the dunes."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                    {
                        "text": (
                            "Assan Tariq freezes in sudden awe, realizing the blind old man he guided for "
                            "years is Muad'Dib himself—and that the strange armored boy beside him is far "
                            "more terrible than any prophet."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                ],
            },
            {
                "text": "Beg the Preacher to return to Arrakeen and reclaim Alia before Abomination devours her.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Paul's hollow sockets darken with brotherly grief; he knows Alia cannot survive "
                            "his denunciation, yet only his public sacrifice can break the Qizarate spell. "
                            "Resting his hand on Tariq's shoulder, he turns toward the Temple."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Paul refuses to mount the Lion Throne again, warning that a resurrected Messiah "
                            "would only rekindle the Jihad across ten thousand worlds. Accepting the burden "
                            "alone, Leto rises and races toward Arrakeen."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                    {
                        "text": (
                            "Both father and son hear the same silent verdict in the wind: Paul will draw "
                            "the priests' steel upon the steps, while Leto breaks open the bronze doors "
                            "behind him to confront their fallen aunt."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
            {
                "text": "Compare prescient horizons with Paul to test whether any kinder path escapes extinction.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": (
                            "For an hour they trade dark vistas no mortal mind could endure without cracking—every "
                            "gentler corridor ending in silent human ash. Finally Paul lays his dry palm "
                            "against Leto's cheek and releases him north."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                    {
                        "text": (
                            "Paul insists a tiny unmapped shadow still flickers beyond his blind vision—perhaps "
                            "a mercy neither oracle can measure. Clinging to that fierce humility, he marches "
                            "toward Arrakeen Square to speak his last truth."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Two oracles standing face to face cancel each other's sight into dazzling white "
                            "static. For one breathless instant both are free men under an open sky before "
                            "duty drags them back toward Arrakeen."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
            {
                "text": "Promise Paul that his human honor and Chani's love will endure inside the coming dark.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Tyranny_Scattering",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "A rare, fragile smile softens Paul's wind-cracked lips as Leto speaks with "
                            "Chani's remembered warmth—not a ghost speaking through him, but a son honoring "
                            "his mother before marching back out of the dead."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                    {
                        "text": (
                            "Paul whispers that the desert never forgives sentiment, yet his shoulders lift "
                            "as if a decade of iron fell away. Together, father and son set their stride "
                            "toward the waiting blood of the Temple steps."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Knowing he leaves his son to an unbearable solitude, Paul gives Leto one final "
                            "gift: the secret Fremen signal that will rally Stilgar's waverers when the "
                            "boy emerges from the southern dunes."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_gurney_revelation",
        "title": "Gurney Halleck's Hidden Orders",
        "prose": (
            "Inside a grit-dusted rock bunker at the rim of Shuloch, Gurney Halleck lowers his nine-string "
            "baliset onto an ammunition crate and draws a scarred crysknife. The inkvine welt across his "
            "jaw pulses crimson as his battle-hardened eyes measure the gleaming, alien sheen beneath "
            "Leto's dusty tunic. With blunt warrior candor, Gurney confesses the bitter secret behind "
            "Namri's prison: Lady Jessica herself hired the outcasts of Jacurutu to force Leto into spice "
            "trance—and charged Gurney to cut the boy's throat if the Baron's Abomination spoke through "
            "his grandson's mouth."
        ),
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_jessica",
        "ally_npc": "char_duncan",
        "graph_x": 3100,
        "graph_y": -200,
        "options": [
            {
                "text": "Prove ego sovereignty calmly to Gurney and send word back to Jessica that he is no Abomination.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Leto quotes an obscure Caladan ballad only Duke Leto and Gurney ever sang after "
                            "midnight, yet speaks with his own steady, unpossessed voice. Relief breaks over "
                            "Gurney's rough face as he sheaths his knife and clears the road north."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                    {
                        "text": (
                            "Gurney accepts Leto's sanity, yet stares grimly at the living sandtrout armor "
                            "sealing the boy's wrists. 'Your grandmother feared a ghost,' he mutters, 'not "
                            "a god,' as couriers report riots erupting around Arrakeen's Temple."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Realizing Duncan Idaho risked everything to get Jessica safely onto Salusa "
                            "Secundus, Gurney offers his smuggler ornithopter to speed Leto back toward the "
                            "northern Shield Wall before Alia seals the city."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                ],
            },
            {
                "text": "Condemn Jessica's cold Sisterhood ruthlessness and strip Gurney's crysknife with blinding sandtrout speed.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Faster than Gurney's veteran reflexes can track, Leto plucks the crysknife from "
                            "his fingers and lays it gently across the baliset strings. Humiliated yet awed, "
                            "Gurney realizes no Bene Gesserit leash will ever hold this heir."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                    {
                        "text": (
                            "Gurney refuses to kneel even disarmed, barking that Jessica did her duty to "
                            "prevent another Alia. Their harsh truce breaks when static-laced radio news "
                            "cries that the blind Preacher is marching on the Temple steps."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "The effortless display convinces Shuloch's watching smugglers that Muad'Dib's "
                            "son is invulnerable; abandoning Namri's contract on the spot, they open their "
                            "hidden desert tracks to speed Leto north."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                ],
            },
            {
                "text": "Forgive Jessica's test as necessary harshness and recruit Gurney to rally loyal Fremen.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Leto tells the stunned warmaster that he would have given Jessica the exact same "
                            "order in her place. Tears prick Gurney's scarred eyelids; clasping his shoulder, "
                            "he rides ahead to warn Stilgar's rebel sietches."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                    {
                        "text": (
                            "Gurney accepts the mission with gruff loyalty, yet warns that Duncan Idaho's "
                            "gambit inside Sietch Tabr has already spilled terrible blood. Every hour lost "
                            "pushes Arrakeen closer to the Preacher's final stand."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "By refusing bitterness, Leto wins Gurney's entire smuggler intelligence net, "
                            "gaining exact schedules for Alia's Temple guard rotations just before the blind "
                            "Preacher enters Arrakeen Square."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
            {
                "text": "Warn Gurney that Jessica's true work lies with Farad'n, not hunting ghosts in Shuloch.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Gurney blinks as the boy outlines Corrino's quiet transformation on Salusa "
                            "Secundus as though reading yesterday's ledger. Convinced he stands before a "
                            "true Atreides vision, Gurney bows and sends him north."
                        ),
                        "next": "b3_return_from_the_dead",
                    },
                    {
                        "text": (
                            "Uncanny foresight chills Gurney's Caladan heart—reminding him too sharply of "
                            "Paul's loneliest nights before the Jihad. He lets Leto depart unimpeded, praying "
                            "silently as Arrakeen's drums rise on the horizon."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Before parting, Gurney slips Duncan's old signet ring into Leto's palm with "
                            "a tight nod—a grim token that the swordmaster has paid his own blood-price "
                            "to break open the Regency."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_return_from_the_dead",
        "title": "Out of the Erg: Return from the Dead",
        "prose": (
            "Like a pale dust-devil skimming the razor crests of the northern erg, Leto II closes "
            "upon the Shield Wall at dawn. Behind him lie the shattered sluices of Shuloch and the "
            "buried bones of his childhood; ahead rises Arrakeen, choked with damp orchards, terrified "
            "Qizarate priests, and ten thousand restless Fremen waiting for a sign. When his bounding "
            "silhouette clears an outer picket trench without breaking stride, hardened Fedaykin sentries "
            "drop their maula pistols and press bare palms to the sand—whispering that the slain prince "
            "has walked back from Shai-Hulud's mouth to claim the Regency."
        ),
        "primary_axis": "Tyranny_Scattering",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_alia",
        "graph_x": 3220,
        "graph_y": -320,
        "options": [
            {
                "text": "Race straight through the outer suburbs toward the Temple plaza before the Preacher falls.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Vaulting irrigation walls like low hedges, Leto bursts across Arrakeen's dusty "
                            "avenues in a wake of stunned silence. Ahead, the bronze roof of Alia's Temple "
                            "blazes gold above the surging roar of the crowd."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Panic-stricken Qizarate patrols throw up a hasty barricade of armored groundcars, "
                            "delaying him by five agonizing heartbeats—just long enough for a fanatic priest "
                            "to push close to the blind Preacher on the stairs."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Pilgrims part before the shimmering, superhuman boy crying 'Shai-Hulud!' as "
                            "though a living Maker had entered the city. Leto arrives at the plaza edge "
                            "just as his father raises his voice for the last time."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
            {
                "text": "Pause at Stilgar's rebel lines to command Fremen discipline rather than blind vengeance.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Stilgar stares at the risen boy as tears cut white tracks through desert grit "
                            "on his cheeks. Swearing fresh water-allegiance, the Naib orders his tribes to "
                            "seal the Temple avenues without slaughtering unarmed pilgrims."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Half of Stilgar's young Fedaykin recoil from the pearlescent sheen beneath "
                            "Leto's cloak, muttering of witchery until Stilgar strikes the rock with his "
                            "staff and leads the charge toward Arrakeen Square."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Leto whispers a single instruction to Stilgar: protect Ghanima inside the Great "
                            "Hall when the bronze doors shatter. Turning together, old Naib and young "
                            "Worm-King stride toward the Temple steps."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
            {
                "text": "Unleash an awe-inspiring display of superhuman strength to cow Alia's Qizarate legions.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "gate_axis": "Tyranny_Scattering",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Leto flips an armored Regency scout-car onto its flank with one bare shoulder "
                            "and walks untouched through flashing stunner bolts. Entire Qizarate companies "
                            "throw down their lances and flee before he reaches the plaza."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "The terrifying spectacle fractures Alia's outer garrison, yet leaves watching "
                            "Fremen trembling with an icy premonition: this child is not Muad'Dib returned, "
                            "but a merciless predator marching straight for the Temple."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Alia's balcony watchers shriek incoherently over the comm-net, throwing the "
                            "Baron's careful defense into howling disarray just as the blind Preacher ascends "
                            "the sunlit basalt stairs below."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
            {
                "text": "Slip into Arrakeen cloaked like a common desert youth to read the crowd's true heart.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.15,
                "reactions": [
                    {
                        "text": (
                            "Pulling a frayed burnoose over his gleaming forearms, Leto weaves unseen among "
                            "sweating pilgrims and bitter water-merchants—measuring how deeply Alia's corruption "
                            "has rotted the Imperium before stepping toward the steps."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Even hooded, his ancient blue-on-blue stare makes veteran smugglers stumble "
                            "aside in hushed dread. He reaches the foot of the basalt colonnade just as "
                            "the blind Preacher lifts his scarred hands."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Listening in anonymity, Leto hears not devotion to the Qizarate, but a desperate "
                            "hunger for someone bold enough to smash the gilded lie. Throwing back his hood, "
                            "he advances toward the Temple stairs."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
        ],
    },
]
