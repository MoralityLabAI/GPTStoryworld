#!/usr/bin/env python3
"""Book III: Children of Dune (Part 2 — Act II-B: Alia's Regency & Act III: The Preacher's Fall & The Worm-King).

16 bespoke SweepWeave 0.1.9 encounter specs covering:
  - spool_b3_act2_regency (9 encounters)
  - spool_b3_act3_climax (7 encounters, including the Book III Hinge on b3_golden_path_oath)
"""

from __future__ import annotations

from typing import Any, Dict, List

from schema_dsl import des_linear

BOOK3_PART2_SPECS: List[Dict[str, Any]] = [
    # =========================================================================
    # ACT II-B: ALIA'S REGENCY & SALUSA SECUNDUS (9 encounters)
    # =========================================================================
    {
        "id": "b3_jessica_abduction",
        "title": "The Abduction of Lady Jessica",
        "prose": (
            "\"When a daughter turns into a cage, a Bene Gesserit mother must let herself be stolen "
            "across the stars to break the lock.\" — Lady Jessica, Cipher Dispatch to Wallach IX.\n\n"
            "Smoke coils across the palm-lined courtyard of Alia's Keep as a staged Qizarate disturbance "
            "draws the palace watch toward the outer gates. Out of the jasmine shadows steps Duncan Idaho, "
            "his steel-bright Tleilaxu eyes cold with Mentat urgency, seizing Lady Jessica's elbow with "
            "calculated roughness. An unmarked smugglers' ornithopter drops onto the terrace behind them. "
            "Alia's poison-maids close in from the arcade—for this is no loyal escort, but a desperate "
            "flight to turn House Corrino itself against an Abomination."
        ),
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_jessica",
        "ally_npc": "char_duncan",
        "graph_x": 2800,
        "graph_y": 320,
        "options": [
            {
                "text": "Play the helpless hostage so Duncan can smuggle Jessica onto a Salusa Secundus courier.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Jessica lets out a flawlessly pitched cry of indignation as Duncan thrusts her "
                            "into the beating ornithopter. Clearing the Shield Wall ahead of interceptor "
                            "fire, they board a Guild liner bound directly for Salusa Secundus."
                        ),
                        "next": "b3_faradn_awakening",
                    },
                    {
                        "text": (
                            "The bold escape works, yet Alia's secret favorite Javid intercepts the ground "
                            "spotter's coded report before dust settles on the courtyard—spinning Jessica's "
                            "flight into treason inside the Regent's darkening inner chamber."
                        ),
                        "next": "b3_javid_conspiracy",
                    },
                    {
                        "text": (
                            "Duncan's Mentat theater fools every Qizarate captain on the parapet, convincing "
                            "House Corrino's spies that civil war has shattered House Atreides. On storm-swept "
                            "Salusa Secundus, young Farad'n opens his gates to the Reverend Mother."
                        ),
                        "next": "b3_faradn_awakening",
                    },
                ],
            },
            {
                "text": "Strike Alia's poison-maids with Voice and leave a blunt warning for the Regent.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Two jagged syllables of the Voice freeze the assassins mid-lunge with stun-needles "
                            "clattering on tile. Yet Alia's courtier Javid turns the humiliation into poison, "
                            "whispering through the Baron's grin inside the Keep."
                        ),
                        "next": "b3_javid_conspiracy",
                    },
                    {
                        "text": (
                            "Leaving stunned palace guards behind forces Duncan to burn every stealth reserve "
                            "lifting off the terrace. Even bruised and pursued, Jessica reaches Salusa Secundus "
                            "with her fierce Sisterhood authority intact."
                        ),
                        "next": "b3_faradn_awakening",
                    },
                    {
                        "text": (
                            "Alia watches the holorecord of her mother's Voice strike and trembles between "
                            "terror and glee as the ancestral Baron urges her to hand the palace's secret "
                            "police entirely to smooth-tongued Javid."
                        ),
                        "next": "b3_javid_conspiracy",
                    },
                ],
            },
            {
                "text": "Command Duncan to remain behind in Arrakeen to watch Alia and provoke Stilgar awake.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Jessica boards the waiting Guild shuttle alone while Duncan drops back into "
                            "Arrakeen's simmering night, already weighing the terrible sacrifice required "
                            "to break Stilgar free from Alia's tainted Regency."
                        ),
                        "next": "b3_javid_conspiracy",
                    },
                    {
                        "text": (
                            "Duncan honors the suicidal assignment with a tight Caladan salute before his "
                            "eyes darken with love for his ruined wife. Across the stars, Jessica steps "
                            "onto Salusa's wet stone to remake Farad'n."
                        ),
                        "next": "b3_faradn_awakening",
                    },
                    {
                        "text": (
                            "Without Duncan's blade at her side, Jessica relies purely on Bene Gesserit "
                            "nerve when Corrino Sardaukar surround her shuttle on Salusa Secundus—turning "
                            "captivity into a masterclass before young Farad'n's eyes."
                        ),
                        "next": "b3_faradn_awakening",
                    },
                ],
            },
            {
                "text": "Plant a forged Wallach IX briefing in Alia's alcove to bait the hidden Baron into overreach.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "The false parchment hints that the Sisterhood knows Vladimir Harkonnen sits "
                            "behind Alia's eyes. Panicked fury drives Alia straight into Javid's treacherous "
                            "arms, exposing the Jacurutu conspirator's hidden palace network."
                        ),
                        "next": "b3_javid_conspiracy",
                    },
                    {
                        "text": (
                            "While Alia wastes three brigades hunting phantom Bene Gesserit Truthsayers "
                            "across Arrakeen, Jessica crosses the folded dark smoothly and begins reshaping "
                            "Castle Corrino's heir into a lethal counterweight."
                        ),
                        "next": "b3_faradn_awakening",
                    },
                    {
                        "text": (
                            "Javid smells the planted trap within an hour and laughs softly behind Alia's "
                            "shoulder, using the forged document to justify arresting moderate Fremen "
                            "councillors and tightening his grip upon the Keep."
                        ),
                        "next": "b3_javid_conspiracy",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_faradn_awakening",
        "title": "The Awakening of Farad'n",
        "prose": (
            "Inside the drafty basalt hall of Castle Corrino on Salusa Secundus, rain hammers the "
            "leaded glass while Princess Wensicia fumes behind an imperial screen. Seated upright on "
            "a bare wooden stool before Lady Jessica, young Farad'n breathes through his first true "
            "Prana-Bindu nerve audit, sweat pearling on his temple as he masters a single trembling "
            "eyelid. With surgical Bene Gesserit clarity, Jessica lays bare his mother's botched "
            "Laza tiger plot and offers him a stark choice: remain a bitter exile's puppet, or forge "
            "himself into a ruler worthy of the coming Imperial wreck."
        ),
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Tyranny_Scattering",
        "focal_npc": "char_jessica",
        "ally_npc": "char_irulan",
        "graph_x": 2900,
        "graph_y": 220,
        "options": [
            {
                "text": "Drive Farad'n to exile Wensicia and submit wholly to rigorous Bene Gesserit discipline.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Stepping from the stool with cold new composure, Farad'n strips his shrieking "
                            "mother of the Corrino seal and banishes her from court. Meanwhile on Arrakis, "
                            "word of Jessica's Corrino alliance pushes Stilgar toward open revolt."
                        ),
                        "next": "b3_stilgar_rebellion",
                    },
                    {
                        "text": (
                            "Farad'n obeys the brutal Prana-Bindu drills, yet resents how smoothly Jessica "
                            "bends his house toward Atreides survival. Across the dark on Dune, Duncan "
                            "Idaho decides words have failed and marches toward Stilgar's hearth."
                        ),
                        "next": "b3_duncan_goads_stilgar",
                    },
                    {
                        "text": (
                            "Irulan's coded letters from Sietch Tabr praise her nephew's sudden clarity, "
                            "urging him to hold his Sardaukar legions ready until Stilgar's divided tribes "
                            "break free from Alia's collapsing Regency."
                        ),
                        "next": "b3_stilgar_rebellion",
                    },
                ],
            },
            {
                "text": "Teach Farad'n to read history critically rather than kneel to either Sisterhood or Throne.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Farad'n's scholarly eyes kindle as he grasps how myths like Muad'Dib's Jihad "
                            "turn living men into stone idols. Back on Arrakis, Duncan Idaho prepares an "
                            "irreversible blow to wake Naib Stilgar from that exact blind loyalty."
                        ),
                        "next": "b3_duncan_goads_stilgar",
                    },
                    {
                        "text": (
                            "Encouraging independent skepticism makes Farad'n question Jessica's hidden "
                            "motives too, slowing the Corrino pact. Without off-world troops yet committed, "
                            "Stilgar faces Alia's warrant squads alone inside Sietch Tabr."
                        ),
                        "next": "b3_stilgar_rebellion",
                    },
                    {
                        "text": (
                            "Farad'n quietly drafts his first philosophical fragments under the future pen "
                            "name Harq al-Ada—sensing that the true battle over Dune is being fought right "
                            "now in Sietch Tabr's smoke-filled cavern."
                        ),
                        "next": "b3_duncan_goads_stilgar",
                    },
                ],
            },
            {
                "text": "Broker a secret dynastic betrothal between Farad'n and Ghanima to split the Regency.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": (
                            "Farad'n seals the secret marriage compact with cool statesmanlike grace, offering "
                            "House Corrino's name as a shield over Ghanima. When rumor leaks onto Arrakis, "
                            "Stilgar realizes he must flee Tabr or surrender the girl."
                        ),
                        "next": "b3_stilgar_rebellion",
                    },
                    {
                        "text": (
                            "The dynastic bargain inflames Duncan Idaho's old Atreides suspicion that Sisterhood "
                            "schemes will sell out Paul's children. Grimly determined to force a clean desert "
                            "revolt first, Duncan enters Sietch Tabr armed for provocation."
                        ),
                        "next": "b3_duncan_goads_stilgar",
                    },
                    {
                        "text": (
                            "Even Wensicia's loyal Sardaukar bashars salute Farad'n once the prospect of "
                            "peaceful reunion with the Atreides throne shines before them—leaving Arrakis's "
                            "rebel sietches racing to organize before Corrino dropships arrive."
                        ),
                        "next": "b3_stilgar_rebellion",
                    },
                ],
            },
            {
                "text": "Drill Farad'n in Sardaukar restraint so his legions arrive on Arrakis as liberators, not butchers.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "LTE",
                "gate_threshold": 0.15,
                "reactions": [
                    {
                        "text": (
                            "Standing in freezing rain before four scarred battalions, Farad'n replaces "
                            "vengeance drills with strict peacekeeping codes. Meanwhile on Arrakis, Duncan "
                            "Idaho pays the ultimate price to force Stilgar into the open desert."
                        ),
                        "next": "b3_duncan_goads_stilgar",
                    },
                    {
                        "text": (
                            "Hard-bitten Sardaukar captains grumble at gentle discipline until Farad'n beats "
                            "their champion bare-handed using Jessica's weirding nerve-strikes. Word flashes "
                            "to Arrakis just as Stilgar convenes the rebel Naibs."
                        ),
                        "next": "b3_stilgar_rebellion",
                    },
                    {
                        "text": (
                            "Jessica watches the transformed prince with rare approval, yet knows no off-world "
                            "fleet can topple Alia while Fremen honor still guards her Temple—a knot Duncan "
                            "is already cutting with blood in Tabr."
                        ),
                        "next": "b3_duncan_goads_stilgar",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_javid_conspiracy",
        "title": "Javid and the Secret Priesthood",
        "prose": (
            "Behind heavy gilded shutters high in Alia's Keep, spice-incense fails to mask the sharp "
            "copper smell of palace fear. Smooth-voiced Javid—child of the banished Jacurutu bloodline, "
            "high Qizarate official, and Alia's secret lover—unrolls forged water-ledgers across the "
            "Regent's onyx table. Every ledger implicates Naib Stilgar and the southern sietches in "
            "treasonous spice hoarding. Beside Alia's ear, Baron Vladimir Harkonnen's ancestral voice "
            "purrs with delighted malice, urging her to sign the execution writs and let Javid reshape "
            "the priesthood into a private Harkonnen empire."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_alia",
        "ally_npc": "char_harkonnen",
        "graph_x": 2900,
        "graph_y": 420,
        "options": [
            {
                "text": "Sign Javid's arrest warrants against Sietch Tabr and loose the Qizarate secret police.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Alia's hand moves with the Baron's brisk, voluptuous slash across the wax seal. "
                            "Armed Qizarate transports lift off for Sietch Tabr before midnight—forcing "
                            "Naib Stilgar to choose between his water-oath and open desert war."
                        ),
                        "next": "b3_stilgar_rebellion",
                    },
                    {
                        "text": (
                            "Javid bows too smoothly as he pockets the blood-warrants, failing to notice "
                            "Duncan Idaho watching from the shadowed archway with glittering metal eyes "
                            "and a lethal Mentat plan already snapped into focus."
                        ),
                        "next": "b3_duncan_goads_stilgar",
                    },
                    {
                        "text": (
                            "Bribed water-clerks leak the warrants three hours early to Stilgar's cousins in "
                            "the bazaar, ensuring Sietch Tabr wakes to drawn crysknives and furious desert "
                            "defiance rather than quiet surrender."
                        ),
                        "next": "b3_stilgar_rebellion",
                    },
                ],
            },
            {
                "text": "Expose Javid's Jacurutu origins and interrogate him about the missing twin in the erg.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "For one ferocious moment Alia's true Atreides steel pins Javid against the "
                            "tapestries by his velvet throat. Before he can confess Shuloch's secrets, "
                            "Duncan bursts in and turns his cold gaze straight toward Sietch Tabr."
                        ),
                        "next": "b3_duncan_goads_stilgar",
                    },
                    {
                        "text": (
                            "The Baron's inner thunder floods Alia's skull to rescue his favorite flatterer; "
                            "Javid slips free panting, convincing the trembling Regent that only Stilgar's "
                            "rebel sietches stand between her and total peace."
                        ),
                        "next": "b3_stilgar_rebellion",
                    },
                    {
                        "text": (
                            "Javid's momentary panic betrays his secret allegiance to Duncan's watchful "
                            "listening post. Knowing his wife's lover is a Jacurutu snake, Duncan resolves "
                            "to strike Javid dead right in front of Stilgar."
                        ),
                        "next": "b3_duncan_goads_stilgar",
                    },
                ],
            },
            {
                "text": "Use Javid's corrupted ledgers to purge the Qizarate fanatics while hoarding melange privately.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": (
                            "With the Baron's greedy brilliance guiding every pen-stroke, Alia siphons half "
                            "the Temple's reserve melange into private vaults—igniting immediate fury among "
                            "traditionalist Fremen loyal to Naib Stilgar."
                        ),
                        "next": "b3_stilgar_rebellion",
                    },
                    {
                        "text": (
                            "Seeing his wife dismantle Paul's last vestige of honor alongside a smirking "
                            "courtier breaks Duncan Idaho's final hesitation. He cleans his crysknife and "
                            "flights an ornithopter straight toward Tabr."
                        ),
                        "next": "b3_duncan_goads_stilgar",
                    },
                    {
                        "text": (
                            "The Guild smells the sudden spice choke and secretly funds anti-Regency desert "
                            "clans, feeding arms and water-rings directly into Stilgar's underground sietch "
                            "council before week's end."
                        ),
                        "next": "b3_stilgar_rebellion",
                    },
                ],
            },
            {
                "text": "Slip an encoded warning past Javid's spies to Princess Irulan inside Sietch Tabr.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Irulan decodes the hurried warning scratched onto a spice-sack seal and wakes "
                            "Stilgar before dawn. Forewarned of Alia's treachery, the old Naib gathers his "
                            "loyal Fedaykin around young Ghanima."
                        ),
                        "next": "b3_stilgar_rebellion",
                    },
                    {
                        "text": (
                            "Javid intercepts the runner outside the Shield Wall and laughs as he feeds "
                            "the parchment to an oil brazier—unaware Duncan Idaho has already traced his "
                            "route straight to Sietch Tabr's hearth."
                        ),
                        "next": "b3_duncan_goads_stilgar",
                    },
                    {
                        "text": (
                            "Even half-broken, Alia's buried love for her brother's children buys Duncan "
                            "one clear corridor into Tabr, where he prepares the harsh, bloody key that "
                            "will unlock Stilgar's conscience."
                        ),
                        "next": "b3_duncan_goads_stilgar",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_stilgar_rebellion",
        "title": "Stilgar's Desert Rebellion",
        "prose": (
            "Torchlight flickers against the carved water-cisterns of Sietch Tabr, throwing gaunt "
            "shadows across forty scarred Fedaykin veterans. At the center stands Naib Stilgar, "
            "his beard streaked silver, staring down at Alia's hawk-sealed decree ordering Princess "
            "Ghanima surrendered to the Temple in Arrakeen. Around him murmur younger city-born "
            "Fremen soft from green canals and imperial stipends, while old desert fighters hiss "
            "for immediate revolt. Beside the hanging rugs, Irulan holds Ghanima's cold hand; every "
            "man in the cave knows Stilgar's next word will decide whether Fremen honor dies tonight."
        ),
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Jihad_Restraint",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_irulan",
        "graph_x": 3000,
        "graph_y": 220,
        "options": [
            {
                "text": "Tear up Alia's hawk-seal and lead the faithful tribes into open rebellion across the bled.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "A fierce cry rises from the cavern roof as Stilgar slashes the imperial writ "
                            "in half with his crysknife. Before his tribes can vanish southward, however, "
                            "Regency stun-troops corner Ghanima for Alia's terrifying interrogation."
                        ),
                        "next": "b3_ghanima_hypnosis_trial",
                    },
                    {
                        "text": (
                            "News of Sietch Tabr's defiance races into Arrakeen Square like desert lightning, "
                            "swelling the raging multitude pressed around the blind Preacher as he shouts "
                            "heresy against Alia's golden Temple."
                        ),
                        "next": "b3_preacher_heresy_crowd",
                    },
                    {
                        "text": (
                            "Rebel couriers flash Stilgar's battle-signal upward into orbit, giving Farad'n "
                            "Corrino and Lady Jessica the exact Fremen anchor needed to seal their covert "
                            "Sardaukar landing compact."
                        ),
                        "next": "b3_sardaukar_pact",
                    },
                ],
            },
            {
                "text": "Negotiate a temporary truce with Arrakeen to shield Ghanima without igniting civil war.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Hoping to spare Fremen blood, Stilgar agrees to a guarded audience in Arrakeen—walking "
                            "Ghanima straight into Alia's mirrored interrogation chamber where only self-hypnosis "
                            "keeps Leto's survival hidden."
                        ),
                        "next": "b3_ghanima_hypnosis_trial",
                    },
                    {
                        "text": (
                            "Outraged by Stilgar's cautious hesitation, younger Fedaykin slip past Tabr's heavy "
                            "moisture seals anyway and pour into Arrakeen's dusty plaza, rallying shoulder-to-shoulder "
                            "behind the blind Preacher's blazing heresy."
                        ),
                        "next": "b3_preacher_heresy_crowd",
                    },
                    {
                        "text": (
                            "Irulan reads the fatal weakness in Stilgar's compromise and dispatches an urgent "
                            "shigawire plea to Lady Jessica aloft, accelerating the secret Sardaukar pact "
                            "with her nephew Farad'n."
                        ),
                        "next": "b3_sardaukar_pact",
                    },
                ],
            },
            {
                "text": "Hide Ghanima inside a sealed desert redoubt and send Irulan to parley with Salusa's fleet.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": (
                            "Irulan reaches the orbiting Corrino frigate under encrypted diplomatic cipher, "
                            "forging a fragile, unlikely bridge between Stilgar's desert fighters, Lady Jessica, "
                            "and Farad'n's newly disciplined Sardaukar legions."
                        ),
                        "next": "b3_sardaukar_pact",
                    },
                    {
                        "text": (
                            "An informer among the soft city-Fremen betrays the rock hideout within hours; "
                            "Alia's Qizarate guards seize Ghanima intact and haul her before the Regent's "
                            "merciless Truthsayer gaze."
                        ),
                        "next": "b3_ghanima_hypnosis_trial",
                    },
                    {
                        "text": (
                            "Stilgar's sudden secrecy convinces Arrakeen's bazaars that Alia has murdered "
                            "both royal twins. Ten thousand furious pilgrims surge around the blind Preacher "
                            "beneath the Temple's bronze hawk."
                        ),
                        "next": "b3_preacher_heresy_crowd",
                    },
                ],
            },
            {
                "text": "Appeal to the old water-laws of Liet-Kynes to unite desert traditionalists and smugglers.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Invoking Kynes's original discipline turns the revolt from palace intrigue into "
                            "a planetary reckoning. In Arrakeen Square, the blind Preacher catches the exact "
                            "chant and ignites the weeping ten thousand."
                        ),
                        "next": "b3_preacher_heresy_crowd",
                    },
                    {
                        "text": (
                            "Guild smuggler captains carry Stilgar's ecological ultimatum straight to Farad'n's "
                            "command deck, warning House Corrino that unless Alia falls swiftly, Dune itself "
                            "will choke off every Heighliner."
                        ),
                        "next": "b3_sardaukar_pact",
                    },
                    {
                        "text": (
                            "Before the united tribes can march, Ghanima insists on facing Alia alone inside "
                            "the Keep to keep the Baron looking north while her buried twin-memory waits "
                            "for the secret word."
                        ),
                        "next": "b3_ghanima_hypnosis_trial",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_duncan_goads_stilgar",
        "title": "Duncan's Fatal Provocation",
        "prose": (
            "Silence falls like a dropped guillotine across the neutral sanctuary of Sietch Tabr "
            "as Duncan Idaho strides straight through the woven hangings. Moments ago he drove his "
            "blade through Javid's deceitful chest in cold blood inside Stilgar's protected hall—an "
            "unforgiveable violation of desert hospitality. Now the ghola-Mentat steps nose-to-nose "
            "with the trembling Naib, strikes Stilgar sharply across the mouth, and calls him Alia's "
            "tame dog before his own warriors. Tears shine in Duncan's metal eyes: he knows only his "
            "own death on Stilgar's crysknife can shatter the old Fremen's paralysis and drive him "
            "into open desert revolt."
        ),
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_duncan",
        "ally_npc": "char_stilgar",
        "graph_x": 3000,
        "graph_y": 420,
        "options": [
            {
                "text": "Accept Duncan's agonizing gift: let Stilgar's blade fall and ignite total desert rebellion.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Duncan leans calmly into Stilgar's instinctive thrust and whispers 'Run, old "
                            "friend' as his blood darkens the stone. Broken free of Alia's spell forever, "
                            "Stilgar flees into revolt while Arrakeen's square erupts around the Preacher."
                        ),
                        "next": "b3_preacher_heresy_crowd",
                    },
                    {
                        "text": (
                            "With Duncan dead on Tabr's floor, Stilgar has crossed the point of no return "
                            "against the Regency. Yet in the frantic flight south, Alia's palace detachment "
                            "cuts off Ghanima and drags her to the Keep."
                        ),
                        "next": "b3_ghanima_hypnosis_trial",
                    },
                    {
                        "text": (
                            "Duncan's final Mentat cipher drops from his cooling fist into Irulan's hand—mapping "
                            "every gap in Alia's orbital sensors so Farad'n Corrino and Lady Jessica can "
                            "finalize the Sardaukar landing pact."
                        ),
                        "next": "b3_sardaukar_pact",
                    },
                ],
            },
            {
                "text": "Halt Stilgar's hand mid-strike and refuse to let Duncan purchase rebellion with suicide.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Stilgar catches his crysknife a hair's breadth from Duncan's sternum, roaring "
                            "that no Mentat will choreograph his honor. Even spared, Javid's corpse forces "
                            "Tabr to evacuate as Ghanima is cornered by Alia's searchers."
                        ),
                        "next": "b3_ghanima_hypnosis_trial",
                    },
                    {
                        "text": (
                            "Bitterly impressed by Stilgar's iron self-command, Duncan lowers his stained "
                            "crysknife and shares Jessica's secret Corrino relay codes instead—opening direct "
                            "encrypted terms with Farad'n's approaching Sardaukar flagship."
                        ),
                        "next": "b3_sardaukar_pact",
                    },
                    {
                        "text": (
                            "News that Alia's favorite Javid died on Tabr's hearth sweeps Arrakeen by noon, "
                            "turning the crowded Temple square into a boiling cauldron where the blind "
                            "Preacher cries doom over the Regency."
                        ),
                        "next": "b3_preacher_heresy_crowd",
                    },
                ],
            },
            {
                "text": "Honor Duncan's sacrifice under ancient Fremen blood-law and swear Alia's fall over his water.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Stilgar weeps open moisture onto Duncan's brow—the rarest Fremen benediction—before "
                            "rallying twelve desert sietches to march on Arrakeen, where the blind Preacher "
                            "already shakes the Temple plaza."
                        ),
                        "next": "b3_preacher_heresy_crowd",
                    },
                    {
                        "text": (
                            "Recognizing the depth of Duncan's Atreides devotion, Farad'n Corrino lowers "
                            "his own guard aboard the imperial frigate and signs Jessica's joint Sardaukar "
                            "accord to topple the Baron's puppet."
                        ),
                        "next": "b3_sardaukar_pact",
                    },
                    {
                        "text": (
                            "Alia's grief over Duncan's death cracks her brittle mask completely; screaming "
                            "in both her own voice and the Baron's snarl, she orders Ghanima dragged into "
                            "her mirrored hall for interrogation."
                        ),
                        "next": "b3_ghanima_hypnosis_trial",
                    },
                ],
            },
            {
                "text": "Turn Duncan's Mentat analysis onto Alia's inner Baron before the blood on the floor dries.",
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
                            "Before his breath fades, Duncan names the unmistakable Harkonnen tics governing "
                            "Alia's council—giving Jessica and Farad'n the exact psychological lever needed "
                            "to bind House Corrino's legions to the rescue."
                        ),
                        "next": "b3_sardaukar_pact",
                    },
                    {
                        "text": (
                            "Armed with Duncan's clinical dossier on Abomination, Ghanima braces her deep "
                            "hypnotic fortress tightly as Alia's guards escort her into the Regent's "
                            "cold obsidian audience room."
                        ),
                        "next": "b3_ghanima_hypnosis_trial",
                    },
                    {
                        "text": (
                            "Word that an ancestral Harkonnen rides inside St. Alia of the Knife leaks from "
                            "Tabr into Arrakeen's spice alleys, turning the blind Preacher's waiting crowd "
                            "into an unstoppable roar of righteous dread."
                        ),
                        "next": "b3_preacher_heresy_crowd",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_ghanima_hypnosis_trial",
        "title": "Ghanima's Self-Hypnosis",
        "prose": (
            "Inside the pale-lit interrogation chamber of the Keep, nine-year-old Ghanima sits "
            "small and motionless on a high bronze chair while Alia paces in tight, predatory circles. "
            "Every muscle in the girl's face holds the absolute, hollowed truth of grief: she genuinely "
            "believes Laza tigers tore her brother apart in the red arroyo, because she buried the "
            "living reality beneath a self-forged Bene Gesserit hypnotic lock. Beside the door, "
            "Princess Irulan watches with concealed dread as Alia leans close—her nostrils flaring with "
            "the Baron's suspicious cunning, testing every pulsebeat for a hidden lie."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_alia",
        "ally_npc": "char_irulan",
        "graph_x": 3100,
        "graph_y": 200,
        "options": [
            {
                "text": "Hold the hypnotic wall seamless so Alia accepts Leto's death and lowers her guard.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Not one heartbeat skips beneath Alia's Truthsayer gaze; even the suspicious "
                            "Baron inside her laughs with relief, declaring the boy worm-meat and leaving "
                            "the Keep unready as siege night closes in."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                    {
                        "text": (
                            "Convinced Leto is truly dead, Alia flaunts Ghanima as her compliant heir on "
                            "the Temple terrace the next morning—placing the girl in plain sight when "
                            "the blind Preacher mounts the fatal basalt stairs."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Irulan exhales softly as the interrogation ends without broken glass or poison, "
                            "quietly noting that Alia's vanity now blinds her to the rebel Fremen torches "
                            "gathering around Arrakeen's walls."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                ],
            },
            {
                "text": "Bait Alia's hidden Baron with oblique Harkonnen taunts to expose her Abomination to Irulan.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Ghanima drops a single mocking Giedi Prime idiom into her weeping answer; Alia "
                            "snarls back in Vladimir Harkonnen's exact baritone before clamping a hand over "
                            "her own lips, sealing the siege of her Keep."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                    {
                        "text": (
                            "The slip drives Alia into frantic haste to cement her dynasty through Farad'n's "
                            "marriage ceremony before noon—dragging court and priests alike straight onto "
                            "the plaza where the blind Preacher waits."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Irulan's silver stylus records every jagged, possessed cadence of Alia's breakdown, "
                            "securing unassailable Bene Gesserit witness as Stilgar's rebel desert brigades "
                            "close around Arrakeen's outer shield-wall approaches."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                ],
            },
            {
                "text": "Channel Chani's remembered fierceness beneath the hypnosis to demand dignity before the court.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Ghanima lifts her chin with Chani's unmistakable desert flame, shaming three "
                            "Qizarate guards into lowering their eyes. Unsettled by the sudden desert echo, "
                            "Alia retreats to fortify the Keep before twilight."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                    {
                        "text": (
                            "Alia recoils from Chani's ghost as though scalded, yet drags Ghanima out "
                            "toward the public nave to prove her authority—directly into the thunder of "
                            "the blind Preacher's final approach."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "The fierce poise nearly cracks Ghanima's own hypnotic seal, sending a piercing "
                            "flash of pale desert sand behind her eyes right before Alia terminates the "
                            "trial and seals the bronze shutters."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                ],
            },
            {
                "text": "Whisper a coded Sisterhood plea to Irulan to verify Farad'n's arrival before sunrise.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.15,
                "reactions": [
                    {
                        "text": (
                            "Irulan answers with a barely perceptible flicker of her ringed thumb: Corrino "
                            "frigates are already dropping into Arrakis's upper haze, timing their descent "
                            "to the Preacher's noon sermon on the steps."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Alia catches the silent glance between foster-mother and child, confining both "
                            "to the high gallery under heavy guard as crimson dusk gathers over an Arrakeen "
                            "bracing for siege."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                    {
                        "text": (
                            "Knowing Farad'n brings Jessica back to Arrakeen steady as a honed knife lets "
                            "Ghanima endure Alia's cold laughter through the night until drums thunder "
                            "around the sunlit Temple steps."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_preacher_heresy_crowd",
        "title": "Heresy Before the Ten Thousand",
        "prose": (
            "Afternoon heat hammers Arrakeen Square until the basalt paving stones shimmer like "
            "molten copper. Ten thousand pilgrims, canal laborers, and disguised Fedaykin pack the "
            "avenues elbow-to-elbow around the blind Preacher. Guided to an overturned water-cart "
            "by young Assan Tariq, the gaunt old man tears open the myths of the Qizarate—crying "
            "that Muad'Dib's priesthood has traded the living desert for tax rolls, lush mud, and "
            "an Abomination wearing stolen saintly robes. Along the Temple's high arcade, Alia's "
            "black-armored guards edge through the press with poison-tipped short blades concealed "
            "beneath ceremonial sleeves."
        ),
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Ecology_Spice",
        "focal_npc": "char_alia",
        "ally_npc": "char_stilgar",
        "graph_x": 3100,
        "graph_y": 320,
        "options": [
            {
                "text": "Let the Preacher's blistering heresy shatter Qizarate legitimacy before the whole city.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Priests drop their golden collection bowls and flee as ten thousand voices take "
                            "up the Preacher's dry desert lament. By sundown, Alia's Keep stands isolated "
                            "like a besieged citadel amid hostile avenues."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                    {
                        "text": (
                            "The roaring crowd carries the blind prophet straight toward the great basalt "
                            "staircase of the Temple itself, where a wild-eyed Qizarate zealot breaks "
                            "from the colonnade with naked steel."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Stilgar's hidden desert fighters slip rings of quiet protection around the "
                            "Preacher's flank, turning religious awe into disciplined insurrection as night "
                            "falls over Arrakeen's threatened Keep."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                ],
            },
            {
                "text": "Order Alia's guards to disperse the square with force and arrest the blind agitator.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Stun-batons crack and screams tear the midday air, yet the crowd refuses to "
                            "break—surging relentlessly upward toward the Temple colonnade where blood "
                            "waits upon the sunlit steps."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "The brutal crackdown strips away Alia's last pretense of holiness. When dusk "
                            "settles over overturned market stalls, half the city garrison defects toward "
                            "Stilgar's waiting siege lines."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                    {
                        "text": (
                            "A veteran captain recognizes the blind prophet's unforgettable voice mid-charge, "
                            "freezes in weeping shock, and throws down his stun-lance—clearing the path "
                            "straight to the Temple steps."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
            {
                "text": "Have Stilgar's veterans chant the old Fremen litany of Shai-Hulud to drown out the priests.",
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
                            "The deep desert invocation rolls across the square like thunder before a "
                            "Coriolis storm, reminding city-soft Fremen of dry rock and true water. By "
                            "nightfall, the entire metropolis rings Alia's walls."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                    {
                        "text": (
                            "Moved by the ancient song of his youth, the blind Preacher lifts his scarred "
                            "face toward Alia's balcony and begins his final, unhurried climb up the "
                            "sun-baked steps of judgment."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Even the Qizarate hymn-singers fall silent before the older, truer cadence "
                            "of the bled. Inside the Keep, the Baron's voice hisses nervously in Alia's "
                            "ears as shadows lengthen."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                ],
            },
            {
                "text": "Send a quiet warning to Assan Tariq that a fanatic assassin lurks behind the third pillar.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Assan Tariq whispers the warning into his master's ear, yet the blind Preacher "
                            "only smiles faintly and climbs toward the colonnade anyway—choosing the exact "
                            "moment his death will break Alia's myth."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Tariq deflects the first lunging blade in the press, buying one last evening "
                            "for Stilgar's rebels and Corrino ships to tighten their iron ring around "
                            "the doomed Temple."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                    {
                        "text": (
                            "No mortal warning can pull Paul Atreides off his chosen sacrifice. Stepping "
                            "gently past his terrified guide, he mounts the warm basalt stairs straight "
                            "toward the gleaming priest's knife."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_sardaukar_pact",
        "title": "The Sardaukar Compact",
        "prose": (
            "Suspended in silent silver orbit above Arrakis's red-and-green crescent, the imperial "
            "frigate carrying Farad'n Corrino and Lady Jessica vibrates softly with deceleration "
            "thrusters. Across the polished map table sits a tight-lipped Guild liaison monitoring "
            "collapsing spice reserves alongside four grim Sardaukar bashars awaiting landing orders. "
            "Jessica lays out the razor terms: House Corrino's legions descend as sworn protectors of "
            "Ghanima and the ecological truce, never as conquerors—yet every Guild eye in the cabin "
            "calculates whether Arrakis is finally weak enough to fall back into off-world hands."
        ),
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Tyranny_Scattering",
        "focal_npc": "char_jessica",
        "ally_npc": "char_guild_tleilax",
        "graph_x": 3100,
        "graph_y": 440,
        "options": [
            {
                "text": "Bind Farad'n and the Guild to a strict non-conquest oath protecting Fremen autonomy.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Farad'n signs the parchment with calm Prana-Bindu steadiness, curbing both "
                            "his bashars and the greedy Guild factor. As night drapes Arrakeen below, "
                            "Corrino lighters drop cleanly onto the outer plain."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                    {
                        "text": (
                            "The landing clearance flashes green just as Arrakeen's radio bands explode "
                            "with screaming crowds; Farad'n's shuttle touches down beside the Temple "
                            "precisely as the blind Preacher ascends the steps."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Stilgar receives Jessica's sealed non-conquest guarantee by heliograph and "
                            "orders his rebel artillery to hold fire as Corrino's banners form an uneasy "
                            "crescent around Alia's darkening Keep."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                ],
            },
            {
                "text": "Grant the Guild emergency spice concessions in exchange for rapid orbital drop support.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "The Guild liaison's pale face relaxes as Heighliner drop-bays swing open "
                            "ahead of schedule, delivering Farad'n's legions straight to Arrakeen's "
                            "plaza in time to witness the Preacher's final stand."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Buying Guild speed costs Fremen trust; Jessica's jaw tightens as she sees "
                            "old CHOAM vultures already circling above the besieged Keep while red twilight "
                            "engulfs the Shield Wall."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                    {
                        "text": (
                            "Guild Steersmen peer ahead to lock the landing vector and suddenly recoil "
                            "inside their spice tanks—sensing an incomprehensible golden storm rising "
                            "above the Temple steps below."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
            {
                "text": "Hold the Sardaukar legions in orbital reserve and send Farad'n down unarmed beside Jessica.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": (
                            "Farad'n unbuckles his ceremonial sword and steps aboard the single diplomatic "
                            "shuttle beside Jessica—an act of cool nerve that disarms Fremen suspicion "
                            "as siege night settles over Arrakeen."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                    {
                        "text": (
                            "Arriving without armored escorts forces Farad'n and Jessica to push on foot "
                            "through the boiling pilgrim avenues, reaching the Temple colonnade just as "
                            "a priest's knife flashes on the stairs."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "The veteran Sardaukar bashars salute their young prince with quiet, fierce "
                            "reverence, locking orbit above the dust-red basin while Alia's watchers mistake "
                            "his restraint for imperial cowardice."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                ],
            },
            {
                "text": "Warn Farad'n privately that whoever rules tomorrow will answer to a force beyond House Corrino.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Jessica drops her cool diplomatic mask for one solemn second, hinting that "
                            "Gurney's desert report from Shuloch means the game is far stranger than "
                            "Alia imagines as they descend into Arrakeen."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Farad'n absorbs the warning without flinching, realizing his true role may "
                            "be scribe and survivor rather than Emperor. Below them, signal fires ignite "
                            "along the Shield Wall for the siege."
                        ),
                        "next": "b3_temple_siege_eve",
                    },
                    {
                        "text": (
                            "The Guild envoy overhears Jessica's cryptic whisper and signals urgent alarm "
                            "to Tupile and Ix, even as Farad'n's lighter flares down toward the howling "
                            "Temple square."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_temple_siege_eve",
        "title": "Eve of the Temple Siege",
        "prose": (
            "Crimson dusk drains off the Shield Wall, leaving Arrakeen ringed by twin horizons of "
            "steel. Along the dry eastern ridges burn the watchfires of Stilgar's rebel sietches, "
            "their green-and-black Atreides pennants snapping in the desert wind; overhead, House "
            "Corrino's troopships hang like cold silver needles across the violet dark. Inside the "
            "cavernous bronze Keep, Alia paces before her high stained windows, Baron Vladimir "
            "Harkonnen's triumphant laugh booming inside her skull as she orders Ghanima brought "
            "down to the Great Hall for tomorrow's wedding spectacle—blind to the blind prophet "
            "already sleeping at the foot of her stairs."
        ),
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_alia",
        "ally_npc": "char_harkonnen",
        "graph_x": 3220,
        "graph_y": 320,
        "options": [
            {
                "text": "Tighten the Fremen and Corrino perimeter quietly so Alia cannot flee before dawn.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Stilgar's scouts plug every subterranean qanat tunnel and escape ornithopter "
                            "pad around the Keep. When white morning breaks over Arrakeen, the entire "
                            "city converges upon the Temple steps."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Alia's desperate midnight sortie clashes briefly with outer pickets, spilling "
                            "nervous blood along the irrigation ditches before dawn pulls every eye back "
                            "toward the blind Preacher in the square."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Pinned inside her golden monument, the Baron urges Alia to open the plaza "
                            "gates anyway and stage an overwhelming display of priestly awe—walking "
                            "straight into the Preacher's final indictment."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
            {
                "text": "Offer Alia one last private midnight parley to surrender the Regency and accept Bene Gesserit trial.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "For a single shivering minute beside the dark embrasure, Alia nearly begs "
                            "her mother for mercy—before the Baron's booming scorn slams the door shut "
                            "and sends her marching toward the morning crowd."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Alia answers the envoy by flinging the sealed scroll into a brazier and "
                            "screaming that St. Alia of the Knife kneels to no witch. Dawn rises over "
                            "the basalt stairs thick with doom."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Even rejected, the mercy offer fractures Alia's own guard officers, half of "
                            "whom stand frozen with doubt when the blind Preacher walks unopposed toward "
                            "her bronze doors at sunrise."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
            {
                "text": "Let the Baron's overconfidence swell inside Alia until she mistakes madness for victory.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": (
                            "Drunk on Giedi Prime arrogance and spice-wine, Alia commands the Temple bells "
                            "rung for Farad'n's betrothal feast—inviting ten thousand angry witnesses to "
                            "crowd the steps at noon."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "The Baron's cruel cunning still has sharp teeth: he positions six hidden "
                            "Qizarate assassins along the marble pillars with explicit orders to silence "
                            "the blind heretic before he speaks."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Irulan slips past the distracted palace banquet guards to unlock an eastern "
                            "side postern, sensing an electric wind blowing off the erg as dawn reaches "
                            "the basalt steps."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
            {
                "text": "Listen to the southern desert wind for rumors of an armored boy outrunning ornithopters.",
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
                            "Breathless scouts tumble into Stilgar's camp swearing Shuloch's qanats lie "
                            "in ruins and a pale-skinned phantom speeds northward from the deep erg—racing "
                            "the rising sun toward the Temple steps."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Stilgar grips his crysknife tightly, refusing to believe hope can walk back "
                            "from Laza claws, yet he positions his bravest Fedaykin beside the sunlit "
                            "stairs where the Preacher wakes."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                    {
                        "text": (
                            "Inside the Keep's high gallery, sleeping Ghanima suddenly cries out a single "
                            "forgotten desert word in her dreams—hours before blood spills on the steps "
                            "and shakes the city awake."
                        ),
                        "next": "b3_preacher_steps_death",
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # ACT III: THE PREACHER'S FALL & THE WORM-KING (7 encounters)
    # =========================================================================
    {
        "id": "b3_preacher_steps_death",
        "title": "Blood on the Temple Steps",
        "prose": (
            "\"Here lies a toppled god—his fall was not a small one. We did but build his pedestal, "
            "a narrow and a tall one.\" — Harq al-Ada, The Book of the Preacher.\n\n"
            "Noon sunlight blazes off the vast basalt staircase of Alia's Temple as ten thousand "
            "hushed witnesses pack Arrakeen Square. Leaning once more on Assan Tariq's shoulder, the "
            "blind Preacher climbs toward the golden doorway, turns his scarred sockets toward Alia's "
            "trembling balcony, and condemns her Abomination and her bloated priesthood in a voice "
            "that splits memory open. From behind a porphyry column lunges a fanatic Qizarate priest. "
            "Steel drives deep beneath the Preacher's ribs—and as Paul Muad'Dib sinks onto the warm "
            "stone, his dying breath breaks the spell of ten imperial years."
        ),
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Golden_Path",
        "focal_npc": "char_alia",
        "ally_npc": "char_stilgar",
        "graph_x": 3340,
        "graph_y": 0,
        "options": [
            {
                "text": "Tear open the Temple's bronze doors and reveal Leto II's sandtrout majesty to the weeping plaza.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Catching his dying father's hand for one quiet heartbeat, Leto rises in "
                            "gleaming pale armor and blasts the massive bronze doors off their hinges—"
                            "striding into the stunned Great Hall to wake Ghanima."
                        ),
                        "next": "b3_secher_nbiw_reveal",
                    },
                    {
                        "text": (
                            "Shocked screams shred the Qizarate ranks as Paul's true name breaks across "
                            "ten thousand throats. Vaulting straight up the sheer stone facade like a "
                            "leaping desert hawk, Leto corners Alia upon the high balcony."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                    {
                        "text": (
                            "Assan Tariq wails in sudden, devastating realization as Leto gently closes "
                            "Muad'Dib's scarred lids and turns toward the Keep—proclaiming Secher Nbiw "
                            "before every Fremen and Corrino witness."
                        ),
                        "next": "b3_secher_nbiw_reveal",
                    },
                ],
            },
            {
                "text": "Hold Stilgar's furious Fedaykin back from slaughtering the Qizarate and ascend straight to Alia.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Leto's Voice rings like struck bronze over the boiling plaza, freezing every "
                            "drawn crysknife before a massacre begins. Leaving the trembling assassin "
                            "to Fremen justice, he climbs directly to confront Alia."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                    {
                        "text": (
                            "Stilgar drops to both knees beside Paul's cooling body, sobbing openly before "
                            "lifting his gaze to the armored son who now enters the Great Hall to shatter "
                            "Ghanima's hypnotic grief."
                        ),
                        "next": "b3_secher_nbiw_reveal",
                    },
                    {
                        "text": (
                            "Mercy on the steps cuts deeper than vengeance: Qizarate priests fling down "
                            "their gilded robes in shame while Leto mounts the marble stair toward his "
                            "cornered, shrieking aunt."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                ],
            },
            {
                "text": "Proclaim the dead Preacher's real identity aloud to shatter the false priesthood forever.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "'Behold Muad'Dib, slain by his own church!' The cry knocks ten thousand "
                            "pilgrims flat to the flagstones, clearing a thunderous aisle as Leto steps "
                            "inside the Great Hall to name the Golden Path."
                        ),
                        "next": "b3_secher_nbiw_reveal",
                    },
                    {
                        "text": (
                            "Hearing her brother's true name roll up from ten thousand horror-struck "
                            "throats shatters Alia's fragile poise on the balcony. Screaming in grief "
                            "and rage, she retreats toward the high parapet."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                    {
                        "text": (
                            "Even Farad'n's watching Sardaukar salute the fallen Emperor in silent awe "
                            "as Leto strides past them into the luminous Keep, his sandtrout skin "
                            "shimmering beneath dust and noon fire."
                        ),
                        "next": "b3_secher_nbiw_reveal",
                    },
                ],
            },
            {
                "text": "Catch the last whispered warning from Paul's lips before facing the monster inside the Keep.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.15,
                "reactions": [
                    {
                        "text": (
                            "'Do not let them make a god of your grief,' Paul breathes into his son's ear "
                            "before stillness takes him. Rising with dry eyes, Leto climbs to deliver "
                            "Alia her final mercy."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                    {
                        "text": (
                            "Paul's dying grip releases the last shadow between father and son. Carrying "
                            "that terrible benediction through the shattered portals, Leto faces Jessica, "
                            "Farad'n, and awakened Ghanima in the Great Hall."
                        ),
                        "next": "b3_secher_nbiw_reveal",
                    },
                    {
                        "text": (
                            "Alia sees the boy kneeling over her dead brother and feels the Baron's "
                            "ancestral terror spike inside her chest—realizing too late that the Laza "
                            "tigers never ate Leto Atreides."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_secher_nbiw_reveal",
        "title": "Secher Nbiw: The Revelation of Leto II",
        "prose": (
            "Splintered bronze dust hangs in shafts of amber sun across the Great Hall of Alia's "
            "Keep. Standing before the startled court—Lady Jessica pale with sudden comprehension, "
            "Farad'n Corrino rigid beside his unarmed escort, Stilgar's scarred warriors ringing "
            "the colonnade—Leto II throws back his ragged desert cloak. Translucent sandtrout "
            "plates gleam faintly over his small, impossible shoulders. Looking straight into his "
            "sister's hollow eyes, he speaks the single secret desert syllable that breaks her "
            "self-hypnosis. Ghanima gasps, tears bursting free as memory returns—and in one effortless "
            "twenty-meter bound, Leto lands upon the high dais and names Secher Nbiw aloud."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Tyranny_Scattering",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_jessica",
        "graph_x": 3430,
        "graph_y": -110,
        "options": [
            {
                "text": "Declare the Golden Path openly: I will rule for millennia to teach humanity survival.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "The vast hall freezes in primal awe as the nine-year-old voice carries the "
                            "unmistakable weight of geologic time. Above on the gallery, Alia shrieks "
                            "in both terror and Harkonnen fury as Leto ascends."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                    {
                        "text": (
                            "Lady Jessica grips Farad'n's sleeve in horrified silence, recognizing a "
                            "Kwisatz Haderach no Bene Gesserit leash will ever touch. Up on the high "
                            "balcony, Alia backs wildly against the stone rail."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                    {
                        "text": (
                            "Stilgar bows his grizzled head to the marble floor without hesitation, "
                            "naming Leto Mahdi and Master of the Water—while Alia realizes her final "
                            "hour has arrived above the sunlit parapet."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                ],
            },
            {
                "text": "Embrace awakened Ghanima first and honor her courage in guarding the secret alone.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Ghanima touches her cheek to his cool alien shoulder without flinching, "
                            "whispering 'One of us had to accept the agony, and it was you.' Turning "
                            "together, the twins face Alia on the balcony."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                    {
                        "text": (
                            "The tender moment melts the terror of watching Fremen into fierce devotion, "
                            "leaving Alia utterly friendless as the Baron's panic claws at her throat "
                            "beside the open gallery windows."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                    {
                        "text": (
                            "Farad'n studies the extraordinary bond between twin brother and sister and "
                            "bows quietly to Ghanima—before every gaze lifts toward the trembling Regent "
                            "backed against the sunlit parapet."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                ],
            },
            {
                "text": "Strip away every priestly illusion by shattering the gilded throne beneath bare sandtrout palms.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Tyranny_Scattering",
                "gate_cmp": "GTE",
                "gate_threshold": -0.35,
                "reactions": [
                    {
                        "text": (
                            "Gold leaf and carved basalt explode into powder beneath a casual downward "
                            "sweep of Leto's hand. Trembling Qizarate hierarchs crawl backward as the "
                            "boy leaps effortlessly up to Alia's balcony."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                    {
                        "text": (
                            "Jessica flinches from the raw display of superhuman violence, warning herself "
                            "that power without humility breeds fresh monsters—even as Leto turns that "
                            "terrible clarity upon Alia's possession."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                    {
                        "text": (
                            "The smashed throne silences every Landsraad and Guild agent in the room: "
                            "the old Imperium just ended in dust. Only one poisoned relic remains on "
                            "the high gallery above."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                ],
            },
            {
                "text": "Speak gently to Jessica and Farad'n, inviting them to witness the end of Abomination.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.15,
                "reactions": [
                    {
                        "text": (
                            "Leto acknowledges Jessica's harsh Jacurutu test without hatred, nodding once "
                            "to Farad'n's new discipline before climbing the curved staircase to give "
                            "his tormented aunt her final reckoning."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                    {
                        "text": (
                            "Jessica follows two paces behind with Truthsayer tears shining in her eyes, "
                            "knowing no Sisterhood penance can wash away the tragedy waiting beside "
                            "Alia's open balcony window."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                    {
                        "text": (
                            "Farad'n takes out a small stylus and begins noting every syllable in crisp "
                            "shorthand—already becoming the chronicler who will witness St. Alia of "
                            "the Knife's final choice."
                        ),
                        "next": "b3_alia_final_fall",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_alia_final_fall",
        "title": "The Fall of St. Alia of the Knife",
        "prose": (
            "Wind rushes hot off the Arrakeen plaza through the tall arched gallery high above the "
            "basalt steps. Backed against the carved parapet stands St. Alia of the Knife, her emerald "
            "robes torn, her pupils blown wide as two personalities wrestle violently for her throat. "
            "One instant Baron Vladimir Harkonnen's gloating bass snarls threats of poison and ruin; "
            "the next, a terrified young woman claws back her own voice and begs her mother for air. "
            "Leto II steps forward untouched by her flailing crysknife and offers the only stark "
            "mercy left: submit to the Bene Gesserit Trial of Possession, or step free of the monster "
            "into the sunlit abyss below."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_alia",
        "ally_npc": "char_harkonnen",
        "graph_x": 3510,
        "graph_y": 0,
        "options": [
            {
                "text": "Offer Alia silent compassion so she can reclaim one final heartbeat of self at the parapet.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Fighting past the Baron's shrieking panic, Alia sobs 'Help me, Mother!' and "
                            "hurls herself cleanly over the stone rail—dying as Alia Atreides at last. "
                            "In the hushed hall below, Jessica waits with horrified grief."
                        ),
                        "next": "b3_jessica_horrified_blessing",
                    },
                    {
                        "text": (
                            "Alia's final leap breaks the Baron's grip on House Atreides in one cruel "
                            "second on the plaza flagstones. Turning from the silent wind, Leto summons "
                            "Farad'n Corrino to seal the dynastic future."
                        ),
                        "next": "b3_faradn_scribe_compact",
                    },
                    {
                        "text": (
                            "As Alia falls free of her grandfather's shadow, Jessica covers her face in "
                            "shattering maternal agony—unable to forgive herself or look easily upon "
                            "the living worm-armor covering her grandson."
                        ),
                        "next": "b3_jessica_horrified_blessing",
                    },
                ],
            },
            {
                "text": "Press the hidden Baron ruthlessly with ancestral authority until Alia's fragile defenses snap.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Leto strips away every Harkonnen boast in icy, omniscient cadence until the "
                            "parasite recoils howling and Alia plunges off the balcony. Stepping down "
                            "into the stunned hall, Leto claims Farad'n as his Royal Scribe."
                        ),
                        "next": "b3_faradn_scribe_compact",
                    },
                    {
                        "text": (
                            "Witnessing a nine-year-old execute psychological surgery mercilessly enough "
                            "to shatter her own daughter chills Lady Jessica to the marrow, setting up "
                            "a bleak reckoning between grandmother and Worm-King."
                        ),
                        "next": "b3_jessica_horrified_blessing",
                    },
                    {
                        "text": (
                            "Before Alia strikes the flagstones far below, the Baron's final venomous curse "
                            "echoes faintly through Other Memory—warning Leto that every tyrant eventually "
                            "becomes the ghost he despised."
                        ),
                        "next": "b3_faradn_scribe_compact",
                    },
                ],
            },
            {
                "text": "Bind Alia alive for the Bene Gesserit Trial of Possession rather than let her leap.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": (
                            "Leto catches Alia's wrist with effortless sandtrout strength, yet she twists "
                            "wildly against the Baron's roaring terror and tears free into empty air "
                            "anyway—leaving Jessica weeping in helpless, shaken silence."
                        ),
                        "next": "b3_jessica_horrified_blessing",
                    },
                    {
                        "text": (
                            "Restraining the writhing Regent spares her life only briefly; sealed under "
                            "Sisterhood sedation, Alia leaves a vacuum that forces Leto immediately to "
                            "settle terms with Farad'n Corrino."
                        ),
                        "next": "b3_faradn_scribe_compact",
                    },
                    {
                        "text": (
                            "Even pinned beneath Prana-Bindu nerve-locks, the Baron's sly voice still "
                            "whispers through Alia's bruised lips—taunting Jessica that Abomination "
                            "never dies cleanly once a lineage tastes absolute power."
                        ),
                        "next": "b3_jessica_horrified_blessing",
                    },
                ],
            },
            {
                "text": "Allow Alia a quiet moment with Jessica before the ancestral struggle reaches its end.",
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
                            "Jessica reaches out trembling palms and whispers Alia's childhood lullaby "
                            "from Sietch Tabr; weeping freely, Alia smiles once and chooses the sunlit "
                            "plunge—freeing Jessica to face Leto's terrible future."
                        ),
                        "next": "b3_jessica_horrified_blessing",
                    },
                    {
                        "text": (
                            "The Baron lunges viciously at Jessica's exposed throat through Alia's hand, "
                            "forcing Leto to intervene with blinding speed. After the tragic fall, Leto "
                            "turns with cool finality to Farad'n Corrino."
                        ),
                        "next": "b3_faradn_scribe_compact",
                    },
                    {
                        "text": (
                            "Farad'n bows his head silently as the terrible curtain drops on Muad'Dib's "
                            "sister, understanding now why Leto needs a calm historian's witness beside "
                            "the throne of the coming millennia."
                        ),
                        "next": "b3_faradn_scribe_compact",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_faradn_scribe_compact",
        "title": "Harq al-Ada: The Scribe's Compact",
        "prose": (
            "Dust motes drift through the shattered splendor of the audience chamber where Alia's "
            "throne once stood. Standing calmly before Leto II and Ghanima, Farad'n Corrino offers "
            "the heavy gold signet of House Corrino along with command of his four disciplined "
            "Sardaukar legions. Princess Irulan watches with misty pride from the colonnade as Leto "
            "refuses the crown of iron yet lifts a plain ridulian stylus into Farad'n's hand: stripped "
            "of empire yet granted Ghanima's companionship as royal consort and founder of the future "
            "Atreides breeding line, Farad'n receives his new desert name—Harq al-Ada, Breaking of the Habit."
        ),
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Tyranny_Scattering",
        "focal_npc": "char_irulan",
        "ally_npc": "char_jessica",
        "graph_x": 3590,
        "graph_y": -110,
        "options": [
            {
                "text": "Appoint Farad'n Royal Scribe and consort to Ghanima, planting the long genetic seed.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Farad'n accepts the ridulian stylus with quiet grace while Ghanima clasps "
                            "his hand in wry, genuine warmth. Together they follow Leto onto the high "
                            "wall to witness the last great sandworms retreating."
                        ),
                        "next": "b3_sandworms_retreat",
                    },
                    {
                        "text": (
                            "Irulan weeps softly at the healing of the blood feud between House Corrino "
                            "and House Atreides, even as Leto steps onto the basalt terrace to swear "
                            "the binding oath of the Golden Path."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "By folding Sardaukar discipline into his own peacekeepers while breeding "
                            "Farad'n's human line beside Ghanima, Leto locks the first quiet cornerstone "
                            "of Siona's invisible future three millennia ahead."
                        ),
                        "next": "b3_sandworms_retreat",
                    },
                ],
            },
            {
                "text": "Dissolve the Sardaukar entirely and remind House Corrino that all old armies are obsolete.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Farad'n yields his bashars' standards without rancor, recognizing that no "
                            "legion of men can stand against a living pre-worm. Outside the walls, dry "
                            "wind whistles over the shrinking erg of Shai-Hulud."
                        ),
                        "next": "b3_sandworms_retreat",
                    },
                    {
                        "text": (
                            "Stripping House Corrino of every weapon ruffles Irulan's courtly instincts "
                            "and stirs quiet Bene Gesserit resentment—yet leaves Leto completely unopposed "
                            "as he ascends the terrace for his crowning oath."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "Without swords to polish, Farad'n turns his keen Prana-Bindu intellect wholly "
                            "to history, becoming Harq al-Ada—the witness who records the twilight of the "
                            "wild desert worms."
                        ),
                        "next": "b3_sandworms_retreat",
                    },
                ],
            },
            {
                "text": "Charge Farad'n with preserving honest history even when future priests call Leto a god.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.35,
                "reactions": [
                    {
                        "text": (
                            "Farad'n's eyes brighten at the ironical mandate: record every lie of power "
                            "so humanity never forgets its cage. Ready to bear that strange trust, he "
                            "escorts Leto toward the final terrace oath."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "Irulan smiles sadly, noting that chroniclers always outlive emperors—even "
                            "immortal ones. Ahead on the Shield Wall, dust lifts where the last wild "
                            "Makers pull deep below the moistened dunes."
                        ),
                        "next": "b3_sandworms_retreat",
                    },
                    {
                        "text": (
                            "Ghanima whispers to Farad'n that her brother's greatest mercy is hiring a "
                            "skeptic to write his scripture. Together they stand behind Leto as the "
                            "great oath of the Golden Path beckons."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                ],
            },
            {
                "text": "Warn Jessica and Irulan that the Bene Gesserit breeding program now belongs exclusively to Leto.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Ninety generations of secret Sisterhood charts pass silently into the hands "
                            "of an armored boy. Irulan bows with grave clarity as Leto climbs toward "
                            "the terrace to seal three thousand years."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "Jessica stiffens at the blunt usurpation of Wallach IX's ancient craft, yet "
                            "cannot deny that Leto already commands Arrakis's dying melange reserves "
                            "where the last sandworms slip beneath the sand."
                        ),
                        "next": "b3_sandworms_retreat",
                    },
                    {
                        "text": (
                            "Farad'n realizes he has traded one Sisterhood leash for a far vaster design—"
                            "and chooses curiosity over despair as he walks behind the young Tyrant "
                            "toward the sunlit basalt balcony."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_jessica_horrified_blessing",
        "title": "Jessica's Horrified Blessing",
        "prose": (
            "In a quiet limestone cloister away from the cheering Fremen and weeping priests, "
            "Lady Jessica stands face-to-face with her nine-year-old grandson. Slowly she lifts two "
            "steady Bene Gesserit fingers and presses them against the pale, faintly pulsing sandtrout "
            "membrane sealing his forearm. She pulls back as though scorched by dry ice. For ninety "
            "generations her Sisterhood bred humanity to harvest a controllable Kwisatz Haderach; "
            "instead her own rebellion for love of Duke Leto has culminated in an immortal, nonhuman "
            "predator who asks her neither for affection nor forgiveness—only clear-eyed witness."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_jessica",
        "ally_npc": "char_stilgar",
        "graph_x": 3590,
        "graph_y": 110,
        "options": [
            {
                "text": "Explain the terrifying mercy of the Golden Path and release Jessica to return to Caladan.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Jessica listens until her composure breaks into quiet, dignified tears. "
                            "'Go back to the sea, Grandmother,' Leto murmurs gently, leaving her in "
                            "peace as he climbs the wall to watch the worms retreat."
                        ),
                        "next": "b3_sandworms_retreat",
                    },
                    {
                        "text": (
                            "Even grasping the cold arithmetic of Kralizec, Jessica refuses to call "
                            "three millennia of tyranny merciful. Still, she inclines her silver head "
                            "in grave farewell as Leto approaches his crowning oath."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "Leaving Caladan's daughter free rather than caged inside his new court "
                            "proves to Stilgar that Atreides grace still breathes beneath the pale hide "
                            "as dusk settles over the dying southern erg."
                        ),
                        "next": "b3_sandworms_retreat",
                    },
                ],
            },
            {
                "text": "Demand that Jessica carry Leto's harsh ecological ultimatum straight back to Wallach IX.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Leto tells her plainly: the Sisterhood will survive only as his cautious "
                            "students, rationed on dwindling melange. Stung yet fiercely proud of her "
                            "line's power, Jessica watches him ascend to his oath."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "Jessica warns sharply that Wallach IX will fight any god who tries to break "
                            "its ancient independence—even an Atreides. Turning silently from the cloister, "
                            "Leto walks out to inspect the retreating Makers."
                        ),
                        "next": "b3_sandworms_retreat",
                    },
                    {
                        "text": (
                            "Stilgar overhears the stark imperial notice delivered to a Reverend Mother "
                            "and shivers with desert awe, realizing the boy already speaks across "
                            "centuries rather than mortal reigns."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                ],
            },
            {
                "text": "Acknowledge the painful wound of Alia and swear that Abomination will never own the throne.",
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
                            "Jessica exhales a long, shuddering breath as she tests his pulse one final "
                            "time and finds sovereign stillness rather than the Baron's fever. She blesses "
                            "him softly before he climbs toward the shrinking dunes."
                        ),
                        "next": "b3_sandworms_retreat",
                    },
                    {
                        "text": (
                            "Grief for both Paul and Alia hangs unbearable between them; Jessica whispers "
                            "that no sane mind stays human for three thousand years, yet lets her grandson "
                            "step onto the basalt terrace."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "Touching Jessica's cool hand one last time, Leto seals the warm memory of "
                            "his grandmother alongside Chani and Sabiha—a final mortal talisman before "
                            "the last sandworms fade from sight."
                        ),
                        "next": "b3_sandworms_retreat",
                    },
                ],
            },
            {
                "text": "Confess to Jessica that the true horror is not becoming a worm, but surviving alone.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "LTE",
                "gate_threshold": 0.15,
                "reactions": [
                    {
                        "text": (
                            "For one luminous instant the monstrous boy vanishes and Jessica sees only "
                            "a nine-year-old child terrified of eternity. Holding him close despite the "
                            "alien hide, she weeps before releasing him to his oath."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "Vulnerability alarms Jessica even more than iron confidence—for a lonely "
                            "immortal might crack under the weight of ages. She urges him to look once "
                            "more at the dying desert before swearing anything."
                        ),
                        "next": "b3_sandworms_retreat",
                    },
                    {
                        "text": (
                            "Stilgar stands guard outside the limestone arch, sensing from the sudden "
                            "quiet within that two eras of House Atreides have just passed the heavy "
                            "burden across the threshold of eternity."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_sandworms_retreat",
        "title": "The Retreat of Shai-Hulud",
        "prose": (
            "Dawn pours pale amber over the jagged crest of the Shield Wall, where Leto II stands "
            "beside Naib Stilgar and a silent, sweating Guild envoy. Far below, lush tamarisk belts "
            "and gleaming qanat canals march south into the bleached bones of the great erg. Through "
            "his fused sandtrout skin, Leto feels the sub-audible planetary silence: only a handful "
            "of stunted Makers still stir deep beneath the equatorial sink, fleeing water like poison. "
            "The ecological transformation Liet-Kynes dreamed has passed the point of no return—soon "
            "every wild worm on Arrakis will perish, leaving only one living Tyrant holding the "
            "last melange hoard on earth."
        ),
        "primary_axis": "Ecology_Spice",
        "secondary_axis": "Golden_Path",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_guild_tleilax",
        "graph_x": 3670,
        "graph_y": 0,
        "options": [
            {
                "text": "Reserve a single sacred desert sanctuary—the Sareer—and hoard the surviving spice vaults.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Leto traces a strict perimeter across the dry southern basin: here the "
                            "desert's memory will sleep until his own body one day returns sandtrout "
                            "to the dunes. Turning back, he steps toward his final oath."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "Stilgar stares at the vanishing erg with dry desert grief, realizing his "
                            "grandsons will become museum keepers of water-customs rather than sandriders—"
                            "yet he walks faithfully behind Leto toward the basalt terrace."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "The Guild envoy's knees buckle as the arithmetic sinks in: when the last "
                            "wild worm dies, one immortal boy controls every folded star-lane across "
                            "the Known Universe."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                ],
            },
            {
                "text": "Use the dying worms to break the Guild's orbital pride and ration melange by imperial decree.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Leto names the exact dwindling gram-weight of the Guild's secret caches, "
                            "reducing the haughty envoy to stammering submission. With the stars firmly "
                            "leashed, the young Tyrant turns toward his coronation terrace."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "The Guild emissary bows low yet already memorizes secret notes for Ixian "
                            "engineers and Tleilaxu tank-masters—seeding the very technological hunger "
                            "Leto intends to harness over the coming millennia."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "Stilgar frowns at seeing sacred Shai-Hulud reduced to a CHOAM choke-chain, "
                            "yet cannot argue with the green moisture creeping across the basin below "
                            "as they climb toward the high terrace."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                ],
            },
            {
                "text": "Promise Stilgar that when the Tyrant finally dissolves, the worms will rise again across Rakis.",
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
                            "'Every pearl of my skin carries their return,' Leto tells the old Naib "
                            "softly. Peace settles into Stilgar's weathered bones as he lifts his "
                            "crysknife in final salute before the crowning oath."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "Stilgar shakes his head slowly, knowing he will not live to see sand "
                            "swallow the canals again, yet trusting Paul's son enough to stand beside "
                            "him on the basalt balcony."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "Overhearing the strange promise of resurrection, the Guild spy shudders—"
                            "realizing this child thinks of planetary ecology not in decades, but in "
                            "the slow breathing of geological ages."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                ],
            },
            {
                "text": "Listen to the last Maker diving deep beneath the dunes and accept the loneliness of being its heir.",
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
                            "Through miles of dry sandstone, one final giant worm answers Leto's pulse "
                            "before sinking forever into the dark. Shouldering the silence of an entire "
                            "species, Leto turns to swear the Golden Path."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "The passing of Shai-Hulud leaves a hollow ache behind Leto's pale sternum—the "
                            "exact grief that will keep his human heart alive through three and a half "
                            "millennia of imperial stillness."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                    {
                        "text": (
                            "Wind scours the Shield Wall clean as dawn brightens to furnace white; "
                            "below on the sunlit terrace, Fremen, Corrino, and Guild await the single "
                            "oath that will bend human history."
                        ),
                        "next": "b3_golden_path_oath",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_golden_path_oath",
        "title": "The Oath of the Golden Path",
        "prose": (
            "\"I am the predator who teaches the flock to scatter beyond the reach of every net.\" "
            "— Leto II, First Proclamation from the Sareer.\n\n"
            "High upon the basalt terrace overlooking Arrakeen's dust-red basin, the young Worm-King "
            "stands at the razor edge of three thousand five hundred years. Below him wait Stilgar's "
            "hushed tribes, Farad'n Corrino holding the scribe's stylus beside Ghanima, and trembling "
            "Guild envoys counting the last grains of wild melange. The sandtrout membrane already "
            "tightens across Leto's ribs with irreversible permanence—yet inside the dark mirror of "
            "Other Memory, the Baron's velvet whisper and Alia's shattered Regency still offer a "
            "softer, gilded surrender before the long night begins."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_alia",
        "ally_npc": "char_harkonnen",
        "graph_x": 3760,
        "graph_y": 0,
        "options": [
            {
                "text": "Swear the Oath of Secher Nbiw and step into the three-thousand-five-hundred-year metamorphosis.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Leto lifts his shimmering forearms to the copper sky and claims the Lion "
                            "Throne not for an emperor's lifetime, but for an age of stone. Centuries "
                            "fall away like blowing grit until the Citadel towers over green Rakis."
                        ),
                        "next": "b4_citadel_3500",
                    },
                    {
                        "text": (
                            "A low groan of awe and dread rises from Fremen and off-worlders alike as "
                            "the child seals humanity inside his long peace. Millennia turn swiftly "
                            "toward the high Sareer where the God Emperor waits."
                        ),
                        "next": "b4_citadel_3500",
                    },
                    {
                        "text": (
                            "Farad'n's stylus scratches steadily beside weeping Ghanima as Leto begins "
                            "the slow shedding of human shape—leaving behind boyhood forever to wake "
                            "three and a half millennia later inside his great Citadel."
                        ),
                        "next": "b4_citadel_3500",
                    },
                ],
            },
            {
                "text": "Bind the Imperium to desert discipline and lock the final spice vaults under the Sareer.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Sealing the great spice silos beneath bedrock and curbing every Guild "
                            "Navigator's appetite, Leto turns water-discipline into cosmic law. Three "
                            "thousand five hundred years later, his vast Citadel still guards the Sareer."
                        ),
                        "next": "b4_citadel_3500",
                    },
                    {
                        "text": (
                            "Old Fremen ways fossilize gently into ritual while the green planet blooms "
                            "around his lone desert reserve. Time rushes onward across generations until "
                            "the armored Worm-Emperor stirs inside his lofty tower."
                        ),
                        "next": "b4_citadel_3500",
                    },
                    {
                        "text": (
                            "By gripping melange and ecology with one immovable fist, Leto forces every "
                            "House and Guildsman to dream of escape—setting the stage across three "
                            "millennia for the Citadel above the Sareer."
                        ),
                        "next": "b4_citadel_3500",
                    },
                ],
            },
            {
                "text": "Yield to Alia's Abomination Regency and let the Baron's cunning rule the gilded ruins.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "LTE",
                "gate_threshold": 0.15,
                "reactions": [
                    {
                        "text": (
                            "The inner council fractures beneath a roaring tide of ancestral hunger; "
                            "Baron Vladimir Harkonnen's velvety chuckle floods the terrace as Leto "
                            "flinches from the worm-skin and Alia's dark Regency closes over Arrakis."
                        ),
                        "next": "page_end_b3_abomination_reign",
                        "desirability": des_linear(
                            [
                                ("char_atreides", "Ancestral_Self", -1.1),
                                ("char_alia", "Ancestral_Self", -0.6),
                                ("char_harkonnen", "pAncestral_Self", -0.5),
                            ],
                            bias=-0.05,
                        ),
                        "extra_effects": [
                            ("char_atreides", "Ancestral_Self", -0.18),
                            ("char_alia", "Ancestral_Self", -0.15),
                            ("char_harkonnen", "pAncestral_Self", -0.14),
                        ],
                    },
                    {
                        "text": (
                            "Even as the Baron's gilded temptation pulls at his trembling will, Ghanima "
                            "seizes his wrists and Stilgar's crysknife rings against stone—snapping Leto "
                            "back onto the hard road toward his millennia-old Citadel."
                        ),
                        "next": "b4_citadel_3500",
                    },
                    {
                        "text": (
                            "Inside the abyss of Other Memory, ancient Pharaoh Harum slams the bronze "
                            "doors across the Baron's throat, hijacking surrender into stern imperial "
                            "resolve that carries the living Worm-King forward three thousand five hundred years."
                        ),
                        "next": "b4_citadel_3500",
                    },
                ],
            },
            {
                "text": "Vow in secret to breed a human bloodline wholly invisible to every future oracle's gaze.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Golden_Path",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "While priests cheer an undying Emperor, Leto secretly blesses Ghanima and "
                            "Farad'n as the first hidden root of an unmapped humanity—advancing swiftly "
                            "across thirty-five centuries to Siona's daring raid beneath the Citadel."
                        ),
                        "next": "b4_citadel_3500",
                    },
                    {
                        "text": (
                            "Not even Lady Jessica guesses that his tyrannical peace exists solely to "
                            "shatter prescience forever. Generations turn like spice-dust on wind until "
                            "the God Emperor watches from his Sareer Citadel."
                        ),
                        "next": "b4_citadel_3500",
                    },
                    {
                        "text": (
                            "Locking his own mind into the dark corridor so future children may walk "
                            "blind and free, Leto seals the terrible oath—and wakes three thousand five "
                            "hundred years later upon the armored crest of Rakis."
                        ),
                        "next": "b4_citadel_3500",
                    },
                ],
            },
        ],
    },
]
