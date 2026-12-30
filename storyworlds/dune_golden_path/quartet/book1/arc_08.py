"""Book I (Dune) · Arc 08: Lady Fenring's Seduction of Feyd, Count Fenring's Blind Spot, Guild Orbital Bribe & Rabban's Squeeze.

24 bespoke SweepWeave 0.1.9 encounters (b1_a08_e01 .. b1_a08_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b1_a08_e01",
        "title": "The Velvet Cage of Giedi Prime",
        "prose": (
            "\"Never mistake the Sisterhood's silk for surrender; where blades fail to prune a bloodline, a single whispered evening harvests the seed.\" "
            "—from In My Father's House by the Princess Irulan. "
            "Inside the cool stone chamber beneath Sietch Tabr, Lady Jessica spreads a micro-dot Bene Gesserit dispatch smuggled off a Guild lighter from Giedi Prime. "
            "Beneath Barony oil-lamps, Lady Margot Fenring has entered Baron Vladimir Harkonnen's private gallery to seduce Feyd-Rautha after his arena bout, harvesting the Harkonnen line before Kanly destroys it."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Demand Jessica decode every Bene Gesserit breeding notation concealed in Lady Fenring's Giedi Prime mission cipher.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica traces each coded puncture across the ridulian sheet without flinching, confirming Wallach IX fears losing both Atreides and Harkonnen genes in one desert blood-feud.",
                        "next": "b1_a08_e09",
                    },
                    {
                        "text": "Her mouth tightens as she folds the dispatch behind her sleeve, warning that demanding Sisterhood secrets aloud inside a Fremen sietch invites dangerous tribal misinterpretation.",
                        "next": "b1_a08_e10",
                    },
                    {
                        "text": "Between her measured phrases you catch a sudden stillness in her pulse: Jessica still grieves that you were meant to be born a girl wed to Feyd-Rautha.",
                        "next": "b1_a08_e11",
                    },
                ],
            },
            {
                "text": "Treat Lady Fenring's seduction as a useful distraction keeping Baron Harkonnen blind to our desert build-up.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You map the Barony's vanity across the spice-scented rock wall, recognizing that an aging Baron obsessed with genetic blackmail will misread every raid along the Shield Wall.",
                        "next": "b1_a08_e10",
                    },
                    {
                        "text": "Jessica counters sharply that a woman trained on Wallach IX never merely distracts; wherever Margot Fenring kneels, an imperial snare closes around an unsuspecting throat.",
                        "next": "b1_a08_e11",
                    },
                    {
                        "text": "Even as you dismiss the Giedi Prime tryst, an unsettling suspicion surfaces that Princess Irulan's spies leaked this cipher precisely to test how deeply you still resent Wallach IX.",
                        "next": "b1_a08_e09",
                    },
                ],
            },
            {
                "text": "Dispatch a false smuggler rumor to Kaitain suggesting House Atreides died utterly in the Coriolis storm.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your fabricated obituary slides cleanly through Guild courier channels, convincing Wallach IX and Kaitain alike that preserving Feyd-Rautha's bloodline is their final genetic refuge.",
                        "next": "b1_a08_e11",
                    },
                    {
                        "text": "The forged report draws skeptical scrutiny from Imperial archivists who notice the spice-paper grain belongs to Arrakeen smugglers rather than genuine Landsraad death-verifiers.",
                        "next": "b1_a08_e09",
                    },
                    {
                        "text": "Burying your own name buys tactical calm in the erg, yet Jessica notes wryly that ghosts freed from political records become twice as terrifying to Bene Gesserit planners.",
                        "next": "b1_a08_e10",
                    },
                ],
            },
            {
                "text": "[VOICE] Lock onto Jessica's hidden cadence and compel her to name the exact trigger Margot plants in Feyd.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your resonant pitch slices cleanly beneath her Reverend Mother defenses; before pride can catch her breath, Jessica names the hypno-ligation discipline designed to paralyze Feyd mid-strike.",
                        "next": "b1_a08_e09",
                    },
                    {
                        "text": "Jessica snaps back with an answering sub-harmonic that bruises your sternum, reminding you coldly never to turn the Voice against the woman who sculpted your larynx.",
                        "next": "b1_a08_e10",
                    },
                    {
                        "text": "Though her lips release the Sisterhood's protocol under compulsion, the flash of horror in her eyes reveals she suddenly sees her son becoming the very tool Wallach IX feared.",
                        "next": "b1_a08_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e02",
        "title": "Perfume of the Imprinter",
        "prose": (
            "Through a spice-fed dream layered over Thufir Hawat's coded intelligence, you witness Giedi Prime's amber-lit receiving room after the triangle arena falls silent. "
            "Feyd-Rautha's dark curls still glisten with gladiator sweat and stale blood-wine as Lady Margot Fenring glides past Baron Harkonnen's suspensor bulk. "
            "Her fingers brush the boy's bruised wrist in an age-old prana-bindu rhythm, planting both a child and a verbal leash deep within his nervous system while the Baron chuckles behind thick tapestries."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Study Margot's subtle pulse-touch in the vision to learn how Bene Gesserit imprinters bind violent men.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every tilt of Lady Fenring's chin resolves into pure muscular geometry, showing how desire and vanity open a warrior's mind wider than any torture needle ever could.",
                        "next": "b1_a08_e10",
                    },
                    {
                        "text": "Feyd's sudden predatory grin shatters the clinical rhythm of the trance, reminding you that a cornered Harkonnen blade strikes even the hand that flatters his vanity.",
                        "next": "b1_a08_e11",
                    },
                    {
                        "text": "Watching Margot seduce your cousin exposes a chill kinship beneath the skin: the same Sisterhood conditioning that shapes Feyd's obedience was first rehearsed in your own nursery.",
                        "next": "b1_a08_e12",
                    },
                ],
            },
            {
                "text": "Track Baron Vladimir Harkonnen's hidden breathing behind the tapestry to measure his true leverage over Wallach IX.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Baron's wheezing pride reveals his whole calculation: he believes trading Feyd's company for Bene Gesserit neutrality buys him immunity from the Reverend Mothers' subtle poisons.",
                        "next": "b1_a08_e11",
                    },
                    {
                        "text": "Thick suspensor hum blurs the acoustic echo in your trance, leaving you uncertain whether the Baron truly dominates the room or merely plays the fool for Margot's husband.",
                        "next": "b1_a08_e12",
                    },
                    {
                        "text": "A bitter irony rises from the shadows behind the drapes: the Baron gloats over trapping a witch while surrendering his nephew's reflexes to a silent command word.",
                        "next": "b1_a08_e10",
                    },
                ],
            },
            {
                "text": "Sever the Giedi Prime spice-vision sharply before Harkonnen appetites bleed into your own awakened blood-memory.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You draw clean desert air through your noseplugs and clamp the ancestral corridor shut, keeping the Baron's perfumed cruelty strictly outside the fortress of your own ego.",
                        "next": "b1_a08_e12",
                    },
                    {
                        "text": "Cutting the vision early leaves your pulse jagged and your strategic picture incomplete, forcing Jessica to reprimand you for flinching from intelligence merely because it tastes foul.",
                        "next": "b1_a08_e10",
                    },
                    {
                        "text": "Even after the amber lounge dissolves into cave rock, a lingering trace of Baron Vladimir's dry laughter reminds you that half your own chromosomes carry Giedi Prime's shadow.",
                        "next": "b1_a08_e11",
                    },
                ],
            },
            {
                "text": "[VOICE] Rehearse the exact hypnotic syllable Margot breathes into Feyd's ear until your own throat masters its lock.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You shape the soft glottal catch against your palate until the cavern air hums; if Feyd-Rautha ever faces your crysknife, his own sinews will betray him at a breath.",
                        "next": "b1_a08_e10",
                    },
                    {
                        "text": "Jessica halts the rehearsal with a sharp palm raised, warning that an uncalibrated trigger word spoken in combat could jar Feyd into berserk fury instead of paralysis.",
                        "next": "b1_a08_e12",
                    },
                    {
                        "text": "As the stolen syllable vibrates across your tongue, you realize an unsettling truth: defeating Feyd by Bene Gesserit hypnosis would prove you never outgrew the Sisterhood's leash.",
                        "next": "b1_a08_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e03",
        "title": "A Smear Where No Future Forms",
        "prose": (
            "Above Sietch Tabr's quiet water-catchment basins, raw melange opens the golden corridor of coming seasons before your inner eye. "
            "You trace Emperor Shaddam's nervous pacing on Kaitain, Baron Harkonnen's bloated schemes, and the silver glint of Sardaukar troop carriers. "
            "Then your oracle sight strikes a cold, oily smudge drifting through the Imperial throne room—a slender figure humming broken syllables between sentences, utterly absent from every timeline yet bending every thread he touches."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Trace the surrounding ripples around the prescient void to deduce the hidden man's name and station.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "By mapping where Shaddam's courtier reports abruptly stop and resume, you identify Count Hasimir Fenring—Imperial Spice Minister, assassin, and genetic dead-end of the Sisterhood's bloodline.",
                        "next": "b1_a08_e11",
                    },
                    {
                        "text": "Every time your Mentat lattice tries to pin Fenring's exact footsteps, the surrounding timelines wobble like desert mirage, leaving your temples throbbing with dry spice-burn.",
                        "next": "b1_a08_e12",
                    },
                    {
                        "text": "The blank contour reveals a sobering mirror: Fenring was almost the Kwisatz Haderach, spared your terrible trap only because a genetic flaw made him sterile and free.",
                        "next": "b1_a08_e13",
                    },
                ],
            },
            {
                "text": "Force more melange focus straight into the dark smudge to shatter whatever shield conceals the stranger.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pressing hard against the void yields a fleeting shimmer of narrow ferreting eyes and a poised poison blade before the blind spot seals shut again in silence.",
                        "next": "b1_a08_e12",
                    },
                    {
                        "text": "The oracle nexus rebounds like struck plasteel, blinding you for three breathless minutes while spice-blood coats your throat and Chani rushes forward with cool cistern water.",
                        "next": "b1_a08_e13",
                    },
                    {
                        "text": "Your violent probe exposes the deepest flaw of absolute foresight: any man shielded from prophecy can walk straight through an emperor's guards wearing an open smile.",
                        "next": "b1_a08_e11",
                    },
                ],
            },
            {
                "text": "Record the exact dimensions of the blind spot so Fremen lookouts rely on flesh-and-blood scouting over prophecy.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You mark dry charcoal warnings on the sietch map, grounding your Fedaykin in physical scent, dust-sign, and night-watch discipline wherever oracle sight falls blind.",
                        "next": "b1_a08_e13",
                    },
                    {
                        "text": "Several young zealots murmur uneasily at the notion that anything in the universe escapes Muad'Dib's vision, fearing doubt might cool the sacred fire of the desert.",
                        "next": "b1_a08_e11",
                    },
                    {
                        "text": "Admitting blindness in front of Stilgar's captains wins quiet respect from Jessica, who knows a prophet who doubts his own perfection survives longer than one who worships it.",
                        "next": "b1_a08_e12",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Measure the negative shadow cast by Count Fenring across Princess Irulan's future chronicles.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Where Fenring cannot be seen directly, Irulan's future paragraphs bend around his absence like dunes around buried bedrock, warning you he will stand beside the Emperor at the end.",
                        "next": "b1_a08_e11",
                    },
                    {
                        "text": "Irulan's braided courtly prose blurs under your gaze, masking whether Fenring serves Shaddam out of fierce boyhood devotion or quiet Bene Gesserit calculation through his wife.",
                        "next": "b1_a08_e12",
                    },
                    {
                        "text": "The indirect silhouette uncovers a staggering mercy buried in the void: Fenring is invisible precisely because he possesses the rare compassion to refuse an Emperor's command to kill.",
                        "next": "b1_a08_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e04",
        "title": "The Humming Assassin's Ledger",
        "prose": (
            "By blue glowglobe light, you unroll smuggled duplicates of Count Hasimir Fenring's diplomatic dispatches sent between Kaitain, Giedi Prime, and the Arrakeen Residency. "
            "On the surface, every page reads like foppish Imperial gossip riddled with hesitant humming pauses—\"mm-m-m, ah-h-h\"—and trivial complaints about spice vintage. "
            "Yet beneath the courtier's theatrical stutter lies the cold accounting of the Emperor's deadliest friend, tallying Sardaukar losses, Harkonnen greed, and the silent terror spreading through the Landsraad."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Strip away Fenring's affected humming cadences to reconstruct his exact estimate of Harkonnen spice shortfalls.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Removing the foppish flourishes exposes stark Imperial arithmetic: Arrakeen's spice exports have plunged below CHOAM treaty minimums, pushing Emperor Shaddam toward direct military intervention.",
                        "next": "b1_a08_e12",
                    },
                    {
                        "text": "Several tonnage columns deliberately contradict one another, proving Fenring salted his own dispatches with false figures to trap whichever Landsraad spy dared intercept them.",
                        "next": "b1_a08_e13",
                    },
                    {
                        "text": "Beneath the numbers lies a quiet warning intended for Shaddam alone: Fenring already suspects the Fremen are no scattered desert rabble, though he hides the thought from Baron Harkonnen.",
                        "next": "b1_a08_e14",
                    },
                ],
            },
            {
                "text": "Compare Fenring's margin marks against Princess Irulan's court commentary to expose fractures inside House Corrino.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Side-by-side comparison reveals Shaddam trusts Fenring far more than his own Reverend Mother or eldest daughter, isolating the Emperor inside an echo chamber of two aging friends.",
                        "next": "b1_a08_e13",
                    },
                    {
                        "text": "Irulan's polished chronicle conceals more than it confesses, guarding her father's private anxieties behind formal historiography that yields few usable openings today.",
                        "next": "b1_a08_e14",
                    },
                    {
                        "text": "A tiny cipher tucked beside Irulan's royal seal hints she has already begun hedging against her father's fall, studying how a throne survives when an Emperor miscalculates Dune.",
                        "next": "b1_a08_e12",
                    },
                ],
            },
            {
                "text": "Use Fenring's contempt for Baron Harkonnen to feed a rival rumor directly into Carthag's informer network.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your planted whisper reaches Carthag before dawn, convincing Harkonnen security captains that Kaitain's secret assassin is hunting their officers as ruthlessly as the desert raiders.",
                        "next": "b1_a08_e14",
                    },
                    {
                        "text": "Baron Harkonnen's paranoid counter-sweep immediately tightens armored checkpoints across Arrakeen, catching two innocent water-couriers in the net before your Fedaykin extraction team can pull them clear.",
                        "next": "b1_a08_e12",
                    },
                    {
                        "text": "The rumor succeeds too cleanly: instead of weakening Carthag, fear drives Beast Rabban to double his brutal reprisals against the helpless townspeople of the graben.",
                        "next": "b1_a08_e13",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-index Fenring's rhythmic pauses against Imperial assassination dossiers to map his lethal hand-speed.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your computation snaps into crystalline relief: the hesitant stutter is a predatory feint that lowers a target's guard by half a heartbeat before a poisoned needle lands.",
                        "next": "b1_a08_e12",
                    },
                    {
                        "text": "Even full Mentat projection leaves an unquantifiable remainder; no mathematical tree can bound a duelist's reflexes when the opponent carries no prescient echo at all.",
                        "next": "b1_a08_e13",
                    },
                    {
                        "text": "The dossier reveals an astonishing pattern across twelve Corrino removals: Fenring strikes swiftly for throne survival, yet has never once murdered a man out of mere spite.",
                        "next": "b1_a08_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e05",
        "title": "Tribute to a Blind Orbit",
        "prose": (
            "\"He who buys the sky with spice owns the silence beneath it, though every gram paid into orbit reminds the buyer who holds the higher ground.\" "
            "—from Guild Accounting Gloss, Sietch Tabr Ledger. "
            "At twilight beneath a sandstone arch south of the Shield Wall, a featureless Guild drop-cylinder settles on whisper-jets without a single beacon ping. "
            "Stilgar's water-disciplined carriers heave bulging sacks of raw, dark melange toward the hatch—the Fremen bribe that keeps Arrakis's skies forever free of weather satellites."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Verify the melange purity and tonnage personally so the Spacing Guild never claims short weight over our skies.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You test the pungent indigo dust between thumb and forefinger, sealing the exact tally so the Guild's orbital silence over the southern palmaries holds unbroken another season.",
                        "next": "b1_a08_e13",
                    },
                    {
                        "text": "The Guild drop-factor demands an extra ten percent surcharge for high-orbit masking, souring Stilgar's jaw as the Fremen carriers reluctantly drag two more canisters across the gravel.",
                        "next": "b1_a08_e14",
                    },
                    {
                        "text": "Checking the drop-cylinder's hull dust reveals fresh volcanic grit from Salusa Secundus, silently proving the same Guild lighters ferry Imperial troops while pocketing Fremen bribes.",
                        "next": "b1_a08_e15",
                    },
                ],
            },
            {
                "text": "Argue before Stilgar's elders to reduce the orbital tribute and hoard melange as leverage over the Imperium.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sharp framing stirs the younger Naibs, who resent feeding off-world parasites when a sudden spice famine could bring every Great House crawling to Arrakis's threshold.",
                        "next": "b1_a08_e14",
                    },
                    {
                        "text": "Stilgar slaps his stillsuit thigh in rare anger, reminding you that one Harkonnen weather satellite orbiting the south pole would expose every green basin and kill ten thousand children.",
                        "next": "b1_a08_e15",
                    },
                    {
                        "text": "Even as the elders overrule the cut, the Guild factor's tiny acoustic lens lingers an extra second on your face—registering that a new mind now weighs the desert's ransom.",
                        "next": "b1_a08_e13",
                    },
                ],
            },
            {
                "text": "Slip an unsealed grain of southern palm-pollen inside the Guild sample vial to test how closely Navigators inspect.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The micro-probe goes unnoticed by the hurried smuggler crew yet will whisper directly to the Steersman's spice tank, testing whether the Guild dares question its quietest supplier.",
                        "next": "b1_a08_e15",
                    },
                    {
                        "text": "Stilgar catches your wrist before the canister snaps shut, his eyes flint-hard at the risk of alerting off-worlders to Liet-Kynes's fragile southern ecology.",
                        "next": "b1_a08_e13",
                    },
                    {
                        "text": "Later that night a tiny return glint flashes from high orbit—telling you the Guild already knows green leaves grow south of the erg and chooses blindness solely for profit.",
                        "next": "b1_a08_e14",
                    },
                ],
            },
            {
                "text": "[MENTAT] Calculate the exact spice-to-orbit curve proving the Guild is far more enslaved to Dune than Fremen are.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every number falls into ruthless alignment: without Arrakis's melange, Heighliners drift blind between stars within weeks—meaning the briber already holds the knife at the recipient's jugular.",
                        "next": "b1_a08_e13",
                    },
                    {
                        "text": "Stilgar listens intently yet cautions that mathematical certainty means little until the desert tribes possess enough power to destroy the spice cycle rather than merely threaten it.",
                        "next": "b1_a08_e15",
                    },
                    {
                        "text": "The deduction chills your own breath: the Spacing Guild forbids weather satellites not merely for Fremen gold, but because its Navigators tremble at whatever future waits in the southern dunes.",
                        "next": "b1_a08_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e06",
        "title": "Negotiation in the Cinnamon Fog",
        "prose": (
            "Inside a shielded smuggler lighter anchored in a blind canyon, an acoustic whisper-tube links your hooded figure to a Spacing Guild envoy seated aboard an orbiting Heighliner. "
            "Through the filtered relay drifts the muffled hiss of cinnamon-saturated tank gas and the flat, sexless voice of a Guild factor demanding steeper melange payments. "
            "Rumor of organized raids and unaccounted water reserves has unsettled the Navigators' narrow corridor of foresight, and they want the desert silenced before CHOAM notices."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Match the Guild's rising price calmly to keep orbital skies completely blind while Fedaykin armies train.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Guild envoy clicks assent into the cinnamon-scented relay, locking orbital survey prohibitions for another full cycle while your northern raid squads move unseen beneath starlight.",
                        "next": "b1_a08_e14",
                    },
                    {
                        "text": "Acquiescing too swiftly whets the Guild's appetite; the envoy immediately adds a demand for Harkonnen flight manifests, pressing to squeeze both sides of the desert conflict.",
                        "next": "b1_a08_e15",
                    },
                    {
                        "text": "Even as the factor accepts your sacks of spice, the faint tremor behind his rehearsed cadence betrays that the Navigators no longer see past next winter on Arrakis.",
                        "next": "b1_a08_e16",
                    },
                ],
            },
            {
                "text": "Threaten to halt all smuggler melange deliveries unless the Guild doubles transport tariffs on Harkonnen troop ships.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A long hiss of pressurized spice-gas answers from orbit before the factor agrees to quietly inflate Baron Harkonnen's military freight fees to punishing imperial heights.",
                        "next": "b1_a08_e15",
                    },
                    {
                        "text": "The envoy warns icily that the Spacing Guild never bends to desert brigands, cutting the channel short and leaving orbital reconnaissance bans hanging by a fraying thread.",
                        "next": "b1_a08_e16",
                    },
                    {
                        "text": "Your ultimatum jolts the smuggler pilot listening beside you, forcing him to realize the ragged desert exile beneath the hood speaks with the cadence of a Landsraad Duke.",
                        "next": "b1_a08_e14",
                    },
                ],
            },
            {
                "text": "Offer the Guild quiet intelligence on Beast Rabban's collapsing quotas in exchange for free courier passage.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Trading Rabban's true production losses buys you sealed Guild courier pouches, letting Atreides dispatches slip straight past Harkonnen censors into Landsraad hands.",
                        "next": "b1_a08_e16",
                    },
                    {
                        "text": "The Guild factor dismisses your desert field tallies as partisan exaggeration, insisting only verified CHOAM customs seals earn private courier favors aboard an orbiting Heighliner.",
                        "next": "b1_a08_e14",
                    },
                    {
                        "text": "Handing the Guild accurate proof of Rabban's failure quietly accelerates Emperor Shaddam's fury—bringing Imperial Sardaukar to Arrakis months sooner than your sietches expected.",
                        "next": "b1_a08_e15",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Project your own narrow spice-sight up the whisper-tube until the orbiting Navigator feels a rival oracle.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Far above the atmosphere, the Steersman's narrow thread snaps taut against your blazing nexus; panicked silence follows, then hasty confirmation that no satellite will ever orbit Dune.",
                        "next": "b1_a08_e14",
                    },
                    {
                        "text": "Two prescient gazes colliding across vacuum scatter every clear probability into blinding white mist, rattling the Navigator into reporting an unknown anomaly to the Guild Council.",
                        "next": "b1_a08_e15",
                    },
                    {
                        "text": "Touching the Navigator's fear-soaked mind lays bare their pathetic secret: the Spacing Guild is not master of the stars at all, merely a trembling addict terrified of withdrawal.",
                        "next": "b1_a08_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e07",
        "title": "The Whip Over Carthag",
        "prose": (
            "Three dust-caked couriers limp through the moisture seals from Carthag, their palms blistered from Harkonnen thermal rods and their tongues gray with thirst. "
            "Glossu \"Beast\" Rabban has obeyed his uncle's coldest decree to the letter: squeeze every drop of solari and sweat out of the fief. "
            "Water taxes have tripled overnight, dock foremen hang from rusting spice-cranes along Carthag's basalt promenade, and starving families trade heirloom knives for cups of brackish well-water."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Smuggle Fremen cistern water into Carthag's poor quarters under Muad'Dib's hawk-and-moon mark to steal Rabban's city.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Skin-bags of cold desert water slip past drunken Harkonnen pickets by midnight, turning Carthag's tenements into a whispering net of lookouts loyal to the desert prophet.",
                        "next": "b1_a08_e15",
                    },
                    {
                        "text": "Stilgar objects sharply to pouring sacred sietch water into soft town-dwellers' cups, warning that Carthag's frightened merchants will still sell names the moment Rabban's whips crack.",
                        "next": "b1_a08_e16",
                    },
                    {
                        "text": "Every liter poured into Carthag's dry bowls deepens the townsfolk's messianic fervor, fanning a fanatic gratitude that already feels uncomfortably close to the Jihad's first spark.",
                        "next": "b1_a08_e09",
                    },
                ],
            },
            {
                "text": "Leave Carthag's suffering untouched so Rabban's cruelty hollows out Harkonnen rule without risking a single Fedaykin.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cold restraint preserves every desert fighter and water liter while Carthag's hatred rots Rabban's supply depots from the inside out without costing you one blade.",
                        "next": "b1_a08_e16",
                    },
                    {
                        "text": "The wounded couriers stare down at their burned hands in stunned disbelief, realizing the legend they risked death to reach calculates human agony like spice tonnage.",
                        "next": "b1_a08_e09",
                    },
                    {
                        "text": "Standing back reveals the Baron's own trap waiting behind the smoke: letting Rabban break Carthag prepares the exact theatrical stage Feyd-Rautha needs to arrive as savior.",
                        "next": "b1_a08_e15",
                    },
                ],
            },
            {
                "text": "Order covert night-strikes strictly against Rabban's tax collectors and crane-guards to shatter his aura of impunity.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silent crysknives clear three Carthag tax posts before sunrise, leaving Harkonnen officers terrified to walk unarmored beneath the city's black basalt arches.",
                        "next": "b1_a08_e09",
                    },
                    {
                        "text": "Enraged by the vanished patrols, Beast Rabban burns an entire water-sellers' row in blind reprisal, driving half the quarter toward the open desert without stillsuits.",
                        "next": "b1_a08_e15",
                    },
                    {
                        "text": "When your raiders strip the dead tax captains, they uncover imperial scrip stamped on Giedi Prime—showing Baron Harkonnen himself audits every drop of blood Rabban squeezes.",
                        "next": "b1_a08_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e08",
        "title": "Thirst at the Arrakeen Cisterns",
        "prose": (
            "From the shadowed parapet of a ruined spice-warehouse in Arrakeen, you look down on the cracked plaster plaza where Atreides banners once stirred in the dry wind. "
            "Beast Rabban's black-armored troopers are shattering clay dew-catchers with iron truncheons while terrified graben families scramble for muddy runoff. "
            "Every confiscated liter disappears into the Citadel's fortified water-vaults, proving Baron Harkonnen intends to break the old ducal capital's spirit until it kneels to whoever replaces the Beast."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_harkonnen",
        "ally": "char_chani",
        "options": [
            {
                "text": "Drop into the shadowed alley with Chani to sever the trooper patrol's water-hose and vanish before alarms sound.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You and Chani move like desert wind across the cobbles, disabling four black-armored troopers in three heartbeats while grateful mothers catch the spilling water in cupped shawls.",
                        "next": "b1_a08_e16",
                    },
                    {
                        "text": "A trooper's belt-horn shrieks across the market quarter before your blade can mute it, forcing a breathless rooftop dash as ornithopter searchlights rake the dust.",
                        "next": "b1_a08_e09",
                    },
                    {
                        "text": "As you melt back into the dry alley, Chani grips your sleeve in quiet alarm—a toothless beggar recognized your Atreides eyes and dropped to his knees whispering Mahdi.",
                        "next": "b1_a08_e10",
                    },
                ],
            },
            {
                "text": "Observe the Citadel's water-vault guard shifts silently and map every pipe feeding Rabban's garrison barracks.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Patient stillness yields every valve, patrol interval, and blind culvert beneath Arrakeen's western wall—a surgical blueprint that will turn Rabban's thirst weapon back upon his garrison.",
                        "next": "b1_a08_e09",
                    },
                    {
                        "text": "Watching children beaten beside shattered clay jars tests even your prana-bindu discipline, leaving Chani tense beside you as another water-seller collapses in the scorching street.",
                        "next": "b1_a08_e10",
                    },
                    {
                        "text": "Tracing the garrison's supply ledger exposes a deeper cruelty: half the seized water is not even drunk by troopers, merely poured into ornamental baths inside Rabban's Residency.",
                        "next": "b1_a08_e16",
                    },
                ],
            },
            {
                "text": "Slip a coded charcoal sigil to Arrakeen's surviving water-merchants promising passage to southern desert sanctuaries.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "By dusk, three skilled irrigation mechanics slip through the dry drain-tunnels with their brass gauges intact, bringing town craft straight into Liet-Kynes's hidden ecological work.",
                        "next": "b1_a08_e10",
                    },
                    {
                        "text": "Suspicious merchants fear a Harkonnen provocation and burn your charcoal sigil on the spot, refusing to trust shadows when informers hang from every archway.",
                        "next": "b1_a08_e16",
                    },
                    {
                        "text": "One water-merchant who accepts evacuation turns out to carry a tiny Bene Gesserit recognition ring—revealing the Sisterhood already maintains quiet eyes inside Rabban's starving capital.",
                        "next": "b1_a08_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e09",
        "title": "The Baron's Spies Behind the Tapestry",
        "prose": (
            "\"The tyrant who eavesdrops through a keyhole always congratulates himself on the whispers he catches, never noticing the silent door opening behind his chair.\" "
            "—from Conversations with Muad'Dib by the Princess Irulan. "
            "Thufir Hawat's covert courier-wire from Giedi Prime confirms Baron Vladimir Harkonnen watched Margot Fenring's seduction of Feyd-Rautha through concealed audio-slits, convinced he has trapped the Bene Gesserit in debt. "
            "Jessica listens with cold amusement, knowing Margot's velvet fingers already implanted a deeper hook than the Baron imagines."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Exploit Baron Harkonnen's smug belief that Wallach IX owes him favors to drive a wedge between Barony and Throne.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You leak subtle hints of Harkonnen arrogance toward Kaitain's Truthsayers, encouraging the Baron to overplay his Imperial ambitions until Shaddam views Giedi Prime with deadly suspicion.",
                        "next": "b1_a08_e17",
                    },
                    {
                        "text": "Baron Harkonnen's own Mentat instincts catch the clumsy timing of the whisper, prompting him to tighten his circle of confidants and clamp down on Hawat's covert wires.",
                        "next": "b1_a08_e18",
                    },
                    {
                        "text": "While you steer the Baron toward Imperial hubris, Jessica observes quietly that Wallach IX probably encouraged his vanity from the beginning so Count Fenring could audit him closely.",
                        "next": "b1_a08_e19",
                    },
                ],
            },
            {
                "text": "Warn Thufir Hawat through blind courier channels not to underestimate Lady Fenring's silent influence over Feyd-Rautha.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cryptic Atreides cadence reaches the captive Mentat intact, sharpening Hawat's private counter-plots inside Barony Keep without betraying your survival to Harkonnen listeners.",
                        "next": "b1_a08_e18",
                    },
                    {
                        "text": "The relay courier is intercepted outside Carthag's customs ring, forcing you to burn two clean smuggler dead-drops before Harkonnen interrogation squads can trace the ink.",
                        "next": "b1_a08_e19",
                    },
                    {
                        "text": "Sending aid to Hawat stirs an old wound across Jessica's cheek—your father's Mentat still believes she was the traitor who lowered Arrakeen's shields, even now.",
                        "next": "b1_a08_e17",
                    },
                ],
            },
            {
                "text": "Accept that Lady Fenring's manipulation of Feyd runs parallel to our war and save your strength for Arrakis.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Setting aside Giedi Prime's parlor intrigue frees your captains to concentrate wholly on desert logistics, where real power flows through water-rings and maker hooks.",
                        "next": "b1_a08_e19",
                    },
                    {
                        "text": "Jessica disapproves of turning your back on Landsraad breeding politics, reminding you that thrones are won in bedrooms and treaty tents long before blades meet.",
                        "next": "b1_a08_e17",
                    },
                    {
                        "text": "Ignoring Margot's parlor triumph leaves an unanswered riddle echoing behind your ears: why did Count Fenring smile calmly while his own wife walked into Feyd-Rautha's chamber?",
                        "next": "b1_a08_e18",
                    },
                ],
            },
            {
                "text": "[MENTAT] Reconstruct the exact audio-slit transcript to isolate what Baron Harkonnen missed in Margot's farewell whisper.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Acoustic reconstruction reveals the Baron's heavy suspensor whine masked Margot's sub-audible hypno-key—confirming Wallach IX now owns an invisible off-switch inside House Harkonnen's heir.",
                        "next": "b1_a08_e17",
                    },
                    {
                        "text": "Fragments of the Baron's chuckling overwrite two critical consonants, leaving your Mentat tree with three competing syllables rather than one guaranteed paralyzing word.",
                        "next": "b1_a08_e18",
                    },
                    {
                        "text": "Your analysis isolates a second chilling voice outside the tapestry door—Count Fenring himself humming gently in the hallway, standing guard while his wife secured the bloodline.",
                        "next": "b1_a08_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e10",
        "title": "The Unborn Daughter of Two Houses",
        "prose": (
            "In the dry hush of her spice-scented quarters, Lady Jessica lays out a charcoal genealogy chart beside her water-rings. "
            "Lady Margot Fenring has conceived a daughter by Feyd-Rautha Harkonnen—the Sisterhood's deliberate insurance policy to salvage Harkonnen vigor should your bloodline perish in the erg. "
            "Watching the intersecting chalk lines link Caladan, Giedi Prime, and Wallach IX, you feel nine hundred generations of selective breeding closing like iron tweezers around your own pulse."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Vow to break the Sisterhood's breeding ledger forever so no child is forged as an imperial instrument.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet oath chills the glowglobe air as Jessica slowly bows her head, recognizing that the son she bore out of love now claims sovereignty above Wallach IX.",
                        "next": "b1_a08_e18",
                    },
                    {
                        "text": "Jessica challenges your defiance bluntly, asking whether a boy who rides desert fanaticism to an imperial throne is truly freer from destiny than Margot's unborn child.",
                        "next": "b1_a08_e19",
                    },
                    {
                        "text": "Swearing to smash the breeding chart triggers a cold echo inside your blood—you already sense that preserving humanity will someday demand an even sterner genetic crucible.",
                        "next": "b1_a08_e20",
                    },
                ],
            },
            {
                "text": "Acknowledge the Sisterhood's ruthless prudence in preserving genetic lines across violent dynastic wars.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica exhales a rare breath of relief, grateful that her son grasps the long cold patience of Reverend Mothers instead of mistaking strategy for petty malice.",
                        "next": "b1_a08_e19",
                    },
                    {
                        "text": "Your calm endorsement jars Chani when she enters carrying spice-tea; to a daughter of the desert, treating unborn children like harvested seed feels deeply obscene.",
                        "next": "b1_a08_e20",
                    },
                    {
                        "text": "Even as you validate Wallach IX's foresight, a stray line on Jessica's chart reveals that Princess Irulan's own barren marriage contract was drafted in the very same hand.",
                        "next": "b1_a08_e18",
                    },
                ],
            },
            {
                "text": "Erase the chalk bloodline chart and focus solely on your living alliance with Chani and the desert tribes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your palm wipes the slate to gray dust, rooting your identity in living sietch water-bonds rather than parchment pedigrees guarded by veiled women across light-years.",
                        "next": "b1_a08_e20",
                    },
                    {
                        "text": "Jessica watches the chalk dust fall without protest, yet her stillness warns that wiping a chart clean never erases the blood already flowing through living veins.",
                        "next": "b1_a08_e18",
                    },
                    {
                        "text": "Turning toward desert purity brings quiet warmth, though you know your mother secretly recopies every line from memory before the glowglobe dims for the night.",
                        "next": "b1_a08_e19",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Reach down the shared Harkonnen-Atreides corridor to sense how Margot's unborn daughter echoes in blood.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Across the howling chasm of male and female ancestry, you feel the fierce resonance of Baron Vladimir's line twisted into disciplined Bene Gesserit steel—a cousin forged in shadow.",
                        "next": "b1_a08_e18",
                    },
                    {
                        "text": "The ancestral swarm surges violently at the scent of Harkonnen blood, forcing you to slam mental shutters shut before your grandfather's sneer leaks across your own lips.",
                        "next": "b1_a08_e19",
                    },
                    {
                        "text": "Reaching into shared blood delivers an unexpected tremor of compassion: the unborn girl carries neither the Baron's rot nor Atreides pride, only Count Fenring's quiet protective shadow.",
                        "next": "b1_a08_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e11",
        "title": "Fenring Among the Palm Trees",
        "prose": (
            "Perched high on a wind-scoured ledge above Arrakeen's outskirts, you peer through oiled Fremen binoculars into the walled conservatory of your father's former Residency. "
            "Twenty ancient date palms drink water meant for a hundred men while Count Hasimir Fenring strolls beneath their fronds in pale Imperial silk. "
            "He pauses beside the very stone bench where Jessica once stood, humming softly as his gloved fingertip touches a dusty thorn—and though your eyes see him clearly, your prescience registers empty air."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Study Fenring's every unguarded gesture through the oiled lenses since flesh-and-blood observation outsees oracle blindness.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Watching with plain human eyes reveals his subtle shift of balance onto his right toe—the posture of a master knife-fighter measuring every exit and sniper sightline in the garden.",
                        "next": "b1_a08_e19",
                    },
                    {
                        "text": "A sudden dust-devil sweeps across the Residency glass, blurring Fenring's face just as he tilts his chin oddly toward the exact ridge where your binoculars catch the sun.",
                        "next": "b1_a08_e20",
                    },
                    {
                        "text": "Through the clear glass you spot a startling detail: Fenring quietly turns down a leaking drip-valve beneath the palms, showing unexpected respect for desert water even inside an enemy palace.",
                        "next": "b1_a08_e21",
                    },
                ],
            },
            {
                "text": "Signal your sniper pair to test Fenring's guard perimeter with a harmless stone-skip across the conservatory tiles.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Before the pebble even strikes the patio stone, Fenring pivots smoothly behind a palm trunk with a gleaming stiletto already balanced in his fingers, confirming his reflexes rival Weirding speed.",
                        "next": "b1_a08_e20",
                    },
                    {
                        "text": "The pebble triggers hidden Corrino perimeter sensors; within thirty seconds Sardaukar scout-thopters rise from the landing apron, forcing your scouts into a grueling dry-gully retreat.",
                        "next": "b1_a08_e21",
                    },
                    {
                        "text": "Instead of summoning guards immediately, Fenring picks up your desert flint pebble, rolls it between thumb and index finger, and drops it into his pocket with a knowing crooked smile.",
                        "next": "b1_a08_e19",
                    },
                ],
            },
            {
                "text": "Withdraw quietly into the ridge shadow before the Imperial assassin senses eyes resting on the back of his neck.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You slide backward off the limestone lip without dislodging a grain of shale, preserving your ridge post intact while leaving Fenring nothing to report to Kaitain.",
                        "next": "b1_a08_e21",
                    },
                    {
                        "text": "Your Fedaykin spotter grumbles quietly at backing away from an unescorted Imperial noble, eager to spill Corrino blood beneath the very palm trees stolen from Duke Leto.",
                        "next": "b1_a08_e19",
                    },
                    {
                        "text": "Even as you retreat beneath the overhang, you realize Fenring lingered in the open conservatory solely to confirm whether Lady Jessica's ghost still watched over Arrakeen's palms.",
                        "next": "b1_a08_e20",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Hold your gaze on the twenty date palms rather than Fenring, reading his movements solely by disturbed fronds.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "By watching the swaying shadows of leaves instead of the man himself, you track his exact arc across time—discovering how an oracle hunts a blind spot through secondary ripples.",
                        "next": "b1_a08_e19",
                    },
                    {
                        "text": "The indirect sight fractures as soon as Fenring steps onto bare stone beyond the foliage, reminding you that indirect tricks collapse the moment an invisible enemy enters clean marble halls.",
                        "next": "b1_a08_e20",
                    },
                    {
                        "text": "Reading the palms' trembling shadows unlocks a staggering realization for centuries yet unborn: if one genetic line can hide from prescience, humanity itself might someday be shielded from extinction.",
                        "next": "b1_a08_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e12",
        "title": "The Almost-Oracle's Blind Spot",
        "prose": (
            "Far across the foldspace dark on damp Giedi Prime, Count Hasimir Fenring visits Baron Vladimir Harkonnen's sunken amphitheater bearing Emperor Shaddam's veiled warning over Arrakis's plummeting spice yield. "
            "Whenever your spice-trance brushes that meeting, Baron Harkonnen's oily terror shines brightly as a beacon—yet beside him stands a howling jagged blank where Fenring speaks. "
            "Every time the Count tilts his head and hums, whole branches of your imperial foresight vanish into snow-white static."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_harkonnen",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Read Baron Harkonnen's sweating facial contractions to infer every threat Count Fenring delivers from the Lion Throne.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Baron's panicked swallow and darting eye-ticks translate Fenring's silent menace cleanly: Shaddam suspects Harkonnen treason and demands immediate restoration of spice output or forfeit of fief.",
                        "next": "b1_a08_e20",
                    },
                    {
                        "text": "Baron Vladimir's veteran courtier mask hardens mid-sentence, masking whether Fenring threatened military seizure of Arrakis or offered a private bargain over Feyd-Rautha's succession.",
                        "next": "b1_a08_e21",
                    },
                    {
                        "text": "Watching the Baron flinch from an unarmed diplomat confirms Fenring's terrifying stature across the Imperium—a shadow who frightens even Giedi Prime's deadliest schemer without raising his voice.",
                        "next": "b1_a08_e22",
                    },
                ],
            },
            {
                "text": "Build triple redundancies into every Fremen command structure assuming an unseen Corrino killer can strike you anywhere.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You decentralize Fedaykin cells under Stilgar, Chani, and Gurney so no single concealed blade—not even Count Fenring's—can sever the desert uprising by killing one prophet.",
                        "next": "b1_a08_e21",
                    },
                    {
                        "text": "Dividing command authority slows your tactical reaction time across the northern dunes, allowing a Harkonnen armored convoy to slip past two hesitating raid bands unscathed.",
                        "next": "b1_a08_e22",
                    },
                    {
                        "text": "Preparing for your own possible assassination forces a grim clarity upon your inner circle: Jessica quietly wonders whether the Jihad would burn even hotter over a martyred Muad'Dib.",
                        "next": "b1_a08_e20",
                    },
                ],
            },
            {
                "text": "Study the blank noise itself with calm humility rather than fighting to force every mortal into your sight.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Releasing your iron grip on certainty brings sudden astonishing relief; inside the silence of Fenring's blind spot, the universe breathes again like wild unmapped wind.",
                        "next": "b1_a08_e22",
                    },
                    {
                        "text": "Surrendering prescient vigilance leaves you momentarily exposed to a sharp nightmare of Baron Harkonnen laughing beside your father's signet ring, jarring you awake in cold sweat.",
                        "next": "b1_a08_e20",
                    },
                    {
                        "text": "Welcoming uncertainty reveals why Count Fenring troubles you less than he should: part of your weary soul secretly wishes a clean peer might release you from the Jihad.",
                        "next": "b1_a08_e21",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Pin the jagged static rim around Count Fenring to see where his blind spot intersects the Lion Throne.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Along the torn seam of foresight you glimpse a roaring metallic hutment beneath storm clouds—where every blade freezes and your survival hinges entirely on Fenring's unseeable mercy.",
                        "next": "b1_a08_e20",
                    },
                    {
                        "text": "The storm-bright nexus snaps shut with violent migraine fire, leaving only the hollow ringing of Shaddam's voice commanding someone invisible to draw steel and finish you.",
                        "next": "b1_a08_e21",
                    },
                    {
                        "text": "Mapping the edge of the void plants the first quiet seed of the Golden Path: total oracle sight is a prison, and only a hidden bloodline can outlive the hunter.",
                        "next": "b1_a08_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e13",
        "title": "The Price of Cloudless Skies",
        "prose": (
            "\"To keep heaven empty of watching eyes, the Fremen paid a king's ransom in melange every season—buying invisibility from the only power in the galaxy too addicted to betray its dealer.\" "
            "—from Arrakis Awakening by the Princess Irulan. "
            "Inside Sietch Tabr's high vault, Stilgar unrolls the year's tribute tallies while blue-within-blue eyes glint angrily across the council circle. "
            "Keeping weather satellites off Arrakis's orbit drains vast stores of refined spice that could buy off-world rifles or hold the southern cisterns through drought."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Defend Liet-Kynes's ancient orbital compact before the council so the southern green basins stay hidden from space.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar nods deeply as the restless young warriors quiet down, honoring Kynes's dream that an unseen southern paradise is worth far more than a crate of off-world lasguns.",
                        "next": "b1_a08_e21",
                    },
                    {
                        "text": "Several Fedaykin captains mutter bitterly that Kynes is dead in the erg while Rabban's floggers bleed Carthag alive—demanding steel and fire instead of endless bribes.",
                        "next": "b1_a08_e22",
                    },
                    {
                        "text": "Supporting the Guild payout wins Stilgar's steady trust, yet your own Mentat tally quietly flags a grim irony: the greener the south grows, the smaller Shai-Hulud's domain becomes.",
                        "next": "b1_a08_e23",
                    },
                ],
            },
            {
                "text": "Restructure the Guild payout into staggered weekly drops so Navigators feel the choke-collar tightening with every delay.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Splitting the annual mountain of spice into short rations teaches the Guild's factors instant obedience; within two drops, orbital lighters refuse even routine Harkonnen high-altitude scans.",
                        "next": "b1_a08_e22",
                    },
                    {
                        "text": "The Guild's smugglers retaliate by delaying medical spare parts and water-seal valves bound for the desert, forcing harsher rationing across three outlying southern sietches.",
                        "next": "b1_a08_e23",
                    },
                    {
                        "text": "Watching the Naibs cheer your tightening grip on the Guild's throat reveals how effortlessly desert freedom transforms into the cold monopoly of an interstellar empire.",
                        "next": "b1_a08_e21",
                    },
                ],
            },
            {
                "text": "Propose paying half the orbital bribe in captured Harkonnen melange seized directly from Rabban's wrecked harvesters.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A fierce roar shakes the moisture seals as warriors embrace the grim humor of forcing Baron Harkonnen to finance the very orbital blindness that hides his own doom.",
                        "next": "b1_a08_e23",
                    },
                    {
                        "text": "Guild inspectors sneer at the scorched Harkonnen grading seals on the stolen drums, warning that openly fenced CHOAM stock risks dragging Imperial auditors straight into orbit.",
                        "next": "b1_a08_e21",
                    },
                    {
                        "text": "Paying the Guild in raided Harkonnen spice silently forces the Navigators to become co-conspirators in your war—binding their survival to Muad'Dib whether they admit it or not.",
                        "next": "b1_a08_e22",
                    },
                ],
            },
            {
                "text": "[MENTAT] Audit the Guild's transport pricing tables to prove Fremen bribes already exceed CHOAM's official imperial royalties.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your crisp recitation stuns the council into breathless silence: the desert tribes are not begging orbit for secrecy—they are already the hidden financiers keeping spacefold commerce alive.",
                        "next": "b1_a08_e21",
                    },
                    {
                        "text": "Stilgar frowns over the abstract imperial arithmetic, cautioning that off-world ledgers mean nothing if a single angry Navigator drops Sardaukar legions onto Sietch Tabr tomorrow.",
                        "next": "b1_a08_e22",
                    },
                    {
                        "text": "The financial audit uncovers an explosive anomaly hidden inside the Guild's slush ledger: part of the Fremen spice-bribe is secretly resold at triple margin to Wallach IX.",
                        "next": "b1_a08_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e14",
        "title": "Smuggler Contraband in Orbit's Shadow",
        "prose": (
            "Beneath the bruised violet sky of a dry salt-pan canyon, two unmarked smuggler carryalls unload off-world steel and plaz beside a Guild drop-beacon while wind hisses through crusted alkali. "
            "No satellite sweeps this basin, and no Imperial customs officer dares land without paying Guild hazard rates. "
            "Among the crates, your scouts seize a sealed CHOAM shipping manifest bearing Baron Harkonnen's private cipher—showing quiet reserve transfers preparing for Arrakis's collapse."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Confront the smuggler captain directly and bind his contraband route under Fremen protection in return for orbital schedules.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your commanding desert cadence convinces the grizzled pilot that Muad'Dib owns the dark sands now, earning you every Guild landing window across the northern shield perimeter.",
                        "next": "b1_a08_e22",
                    },
                    {
                        "text": "The smuggler captain spits on the alkali salt and threatens to pull his Guild transponder entirely, reminding you that free traders serve solari rather than hooded desert warlords.",
                        "next": "b1_a08_e23",
                    },
                    {
                        "text": "Studying the captain's trembling crew while he bargains reveals Gurney Halleck's old baliset call-marks scratched inside a fuel hatch—reminding you scattered Atreides loyalists still drift among smugglers.",
                        "next": "b1_a08_e24",
                    },
                ],
            },
            {
                "text": "Copy Baron Harkonnen's CHOAM manifest silently and let the cargo fly on so Giedi Prime never suspects a leak.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your filmbook clicks once in the shadowed gully before the carryalls lift cleanly, gifting you exact coordinates for four secret Harkonnen spice hoards stockpiled off the books.",
                        "next": "b1_a08_e23",
                    },
                    {
                        "text": "Allowing off-world munitions to pass uncontested chafes your Fedaykin scouts, who watch black crates of Harkonnen nerve-gas vanish toward Carthag's armor depots.",
                        "next": "b1_a08_e24",
                    },
                    {
                        "text": "Decoding the copied manifest later exposes a staggering betrayal: Baron Harkonnen is hoarding illicit melange on Giedi Prime specifically to buy Landsraad votes against Emperor Shaddam.",
                        "next": "b1_a08_e22",
                    },
                ],
            },
            {
                "text": "Confiscate the illicit Harkonnen water-condensers and torch the salt-pan beacon to choke off Carthag's black market.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Flames gut the smuggler transponder while your raiders haul precious industrial condensers into the rock caves, starving Rabban's private luxury network of off-world luxuries.",
                        "next": "b1_a08_e24",
                    },
                    {
                        "text": "Destroying a Guild-cleared drop beacon draws instant retaliation from orbit; the Guild freezes three neutral barter posts along the graben until reparations are paid in spice.",
                        "next": "b1_a08_e22",
                    },
                    {
                        "text": "When the crates crack open in the firelight, half the smuggled gear bears Ixian stamps paid for by Staban Tuek—meaning your strike just wounded an ally who once sheltered your people.",
                        "next": "b1_a08_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e15",
        "title": "Rabban's Quota of Blood",
        "prose": (
            "Intercepted tight-beam transmissions from Carthag's subterranean command bunker crackle with Glossu \"Beast\" Rabban's hoarse rage as he hurls crystal goblets against damp stone. "
            "Fedaykin strikes have cut Harkonnen spice quotas below half while Baron Vladimir coldly refuses every frantic plea for fresh regiments or spare ornithopters. "
            "Trapped between his uncle's freezing arithmetic and a desert he cannot see, Rabban lashes the city's guilds, water-shippers, and minor merchants with savage terror."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Target Rabban's remaining carryall repair hangars so his desperation pushes Baron Harkonnen into open panic.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three surgical raids cripple Carthag's maintenance cranes in one moonless week, driving Rabban's frantic dispatches to Giedi Prime into shrill hysteria that delights every watcher on Kaitain.",
                        "next": "b1_a08_e23",
                    },
                    {
                        "text": "Cornered like a wounded predator, Rabban sweeps Carthag's artisan districts with flame-guns in blind revenge, doubling the toll of civilian dead beneath the basalt walls.",
                        "next": "b1_a08_e24",
                    },
                    {
                        "text": "Listening to Baron Vladimir's icy replies from Giedi Prime reveals the Baron welcomes every crippled carryall—using Rabban's misery as proof his nephew must soon be sacrificed.",
                        "next": "b1_a08_e17",
                    },
                ],
            },
            {
                "text": "Broadcast edited recordings of Baron Harkonnen refusing Rabban's pleas across Carthag's garrison frequencies.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Harkonnen conscripts listening in dark barracks hear their Baron writing them off as disposable meat, triggering a quiet wave of desertions along the Shield Wall outposts.",
                        "next": "b1_a08_e24",
                    },
                    {
                        "text": "Rabban's signal officers trace the pirate broadcast ridge within an hour, saturating two empty Fremen watch-caves with high-explosive rockets that rattle dust miles across the erg.",
                        "next": "b1_a08_e17",
                    },
                    {
                        "text": "The broadcast unhinges Rabban far less than expected—deep down the Beast already knew his uncle never loved him, making his hatred of Arrakis twice as reckless and suicidal.",
                        "next": "b1_a08_e23",
                    },
                ],
            },
            {
                "text": "Feed Rabban's panicked intelligence officers inflated rumors of ten thousand raiders to lock his troops behind city walls.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Terrified of losing Carthag outright, Rabban pulls every patrol back inside fortified gates, surrendering the entire deep erg and southern basin to Fremen freedom without bloodshed.",
                        "next": "b1_a08_e17",
                    },
                    {
                        "text": "Concentrating all Harkonnen battalions inside Arrakeen and Carthag turns both cities into brutal prison camps where civilian hostages now shield Rabban's commanders.",
                        "next": "b1_a08_e23",
                    },
                    {
                        "text": "Your exaggerated numbers accidentally reach Imperial intelligence on Kaitain, convincing Emperor Shaddam that Baron Harkonnen is secretly raising an army rivaling the Sardaukar.",
                        "next": "b1_a08_e24",
                    },
                ],
            },
            {
                "text": "[MENTAT] Model the exact collapse date of Carthag's spice quota to synchronize our strikes with CHOAM's forfeiture clock.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every tonnage line converges onto one autumn quarter: strike two refineries at that exact hinge and CHOAM's Great Houses will force Emperor Shaddam to land personally on Dune.",
                        "next": "b1_a08_e23",
                    },
                    {
                        "text": "Guild off-book smuggling injects enough unpredictable melange reserves into the open imperial market to blur your CHOAM forfeiture threshold by nearly four tense months.",
                        "next": "b1_a08_e24",
                    },
                    {
                        "text": "The completed Mentat projection confronts you with a freezing paradox: forcing Shaddam onto Arrakis wins your father's vengeance while unlocking the very interstellar Jihad you dread.",
                        "next": "b1_a08_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e16",
        "title": "Hanging Gardens of the Beast",
        "prose": (
            "Above Arrakeen's western spaceport gate, iron cages sway in the baking noon wind beside cracked ceramic water-jars—Beast Rabban's spectacle for captured smuggler pilots and suspected Fremen sympathizers. "
            "Crouched inside a dry drainage culvert twenty paces from the trooper barricade, your Fedaykin vanguard watches the square fill with silent, sun-cracked townsfolk. "
            "Chani's hand rests lightly on her crysknife hilt, waiting to learn whether tonight belongs to cold mercy or terrible legend."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_harkonnen",
        "ally": "char_chani",
        "options": [
            {
                "text": "Lead a lightning culvert ambush after sundown to cut down the smuggler pilots without sparking a citywide massacre.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Four silent blades drop the gate sentries under moonless dust; within five minutes the rescued pilots vanish down the culvert carrying lifelong gratitude to Muad'Dib's sanctuary.",
                        "next": "b1_a08_e24",
                    },
                    {
                        "text": "One iron cage shrieks loudly on rusted chains as it lowers, drawing heavy lasgun fire from the spaceport tower that grazes Chani's shoulder before smoke covers your retreat.",
                        "next": "b1_a08_e17",
                    },
                    {
                        "text": "Among the rescued prisoners sits an Imperial spice-inspector in smuggler rags who whispers that Count Fenring personally ordered Rabban's atrocities photographed for Emperor Shaddam.",
                        "next": "b1_a08_e18",
                    },
                ],
            },
            {
                "text": "Order your desert drummers hidden in the rooftops to beat Muad'Dib's call, turning the silent crowd into a roaring wave.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Deep rhythmic drumming rolls across the plaza until five hundred desperate citizens rush the terrified guards, ripping open the iron cages while Rabban's captain flees behind armor doors.",
                        "next": "b1_a08_e17",
                    },
                    {
                        "text": "Rabban's armored skimmer sweeps low over the square firing stunning sonic bursts, scattering the unarmed crowd across broken clay jars while dozens lie trampled in the dust.",
                        "next": "b1_a08_e18",
                    },
                    {
                        "text": "Hearing starving Arrakeen laborers scream your desert name like madmen chills Chani's cheek beside yours—the riot shows how easily righteous fury turns into blind bloodlust.",
                        "next": "b1_a08_e24",
                    },
                ],
            },
            {
                "text": "Hold the culvert strictly silent and record every Harkonnen officer's face for the day the Shield Wall falls.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cold discipline keeps the entire covert cell undetected inside Arrakeen, committing every executioner's name, shift, and barracks insignia to cold Mentat recall for final reckoning.",
                        "next": "b1_a08_e18",
                    },
                    {
                        "text": "Listening to a dying pilot beg for water ten meters above your head strains every nerve in the culvert, testing whether your fighters see iron strategy or heartless calculation.",
                        "next": "b1_a08_e24",
                    },
                    {
                        "text": "Enduring the brutal spectacle unbroken reveals a stark imperial truth: Rabban believes fear chains men forever, blind to the fact that despair eventually strips away every fear of death.",
                        "next": "b1_a08_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e17",
        "title": "The Hypno-Word in Feyd's Throat",
        "prose": (
            "\"We do not build monsters without crafting a tether; even a blade sharpened on Giedi Prime carries a notch where the Sisterhood's thumb may lock it still.\" "
            "—from The Azhar Book, Restricted Folio. "
            "By midnight glowglobe, Jessica finishes breaking Lady Margot Fenring's final coded pulse sent before her frigate departed Giedi Prime. "
            "The message confirms a single Bene Gesserit hypno-ligation word now sleeps inside Feyd-Rautha Harkonnen's spine—ready to freeze his muscles solid if Wallach IX ever needs him silenced."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Swear to Jessica you will never speak a stolen paralysis word in a Kanly duel of honor.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica studies your steady jaw in quiet wonder, recognizing Duke Leto's stubborn pride alive beneath Fremen robes—refusing to win a throne by tricking an adversary's hypnotized sinews.",
                        "next": "b1_a09_e01",
                    },
                    {
                        "text": "Your mother shakes her head sharply, warning that chivalry against a Harkonnen poison-master who rigs arena blades with drugged needles is romantic vanity masquerading as courage.",
                        "next": "b1_a09_e02",
                    },
                    {
                        "text": "Renouncing the hypnotic leash feels noble beside the cave wall, yet your prescient nerve whispers that refusing Wallach IX's shortcut will someday bring Feyd's needle within a millimeter of your throat.",
                        "next": "b1_a05_e01",
                    },
                ],
            },
            {
                "text": "Memorize the exact phonetic stress of Margot's trigger word as a cold insurance card against Harkonnen treachery.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You file the soft two-syllable key beside your Mentat combat forms without boast or shame—knowing a true Duke preserves every weapon even when hoping never to draw it.",
                        "next": "b1_a09_e02",
                    },
                    {
                        "text": "Jessica cautions that Margot calibrated the trigger specifically for a female Reverend Mother's overtone; a man's voice pitched poorly could shatter the hypnotic lock altogether.",
                        "next": "b1_a05_e01",
                    },
                    {
                        "text": "Keeping the Sisterhood's secret trigger tucked behind your teeth confirms a dry irony: even while rebelling against Wallach IX, you still reach first for the weapons Reverend Mothers forge.",
                        "next": "b1_a09_e01",
                    },
                ],
            },
            {
                "text": "Burn the decoded ridulian strip in the spice-lamp so neither Fremen zealots nor spies ever glimpse Sisterhood hypnosis.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Blue flame curls the strip into harmless cinnamon ash, sealing away off-world witchery before the superstitious warriors of Sietch Tabr can whisper against your mother's counsel.",
                        "next": "b1_a05_e01",
                    },
                    {
                        "text": "Jessica watches six hours of painstaking cryptographic extraction turn to soot, her tight silence revealing how keenly she fears your growing contempt for Bene Gesserit craft.",
                        "next": "b1_a09_e01",
                    },
                    {
                        "text": "Destroying the cipher satisfies desert honor, yet the charred scent triggers a swift realization: burning paper never alters the fact that Reverend Mother Mohiam still owns that word.",
                        "next": "b1_a09_e02",
                    },
                ],
            },
            {
                "text": "[VOICE] Test the harmonic resonance of Lady Fenring's key against the damp cavern air until it rings cleanly.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your tuned overtone strikes the stone chamber with razor-pure precision; Jessica flinches involuntarily in her seat, stunned that a male throat can wield an Imprinter's exact paralytic pitch.",
                        "next": "b1_a09_e01",
                    },
                    {
                        "text": "The resonant syllable bounces off the rough cave sandstone in a ragged echo, rattling the clay water-lamps and drawing an anxious crysknife guard to the curtained doorway.",
                        "next": "b1_a09_e02",
                    },
                    {
                        "text": "Mastering Margot's pitch unlocks a chilling mirror in your mother's gaze: you now command every dark instrument of the Sisterhood without answering to a single Reverend Mother alive.",
                        "next": "b1_a05_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e18",
        "title": "Count Fenring's Silent Inspection",
        "prose": (
            "Dawn paints the Shield Wall rim in bruised copper as Count Hasimir Fenring prepares to board his Imperial ornithopter for Kaitain. "
            "Before stepping up the boarding ramp beside Lady Margot, the slender Count halts on the open tarmac and turns his narrow, hooded eyes directly toward the sun-blasted boulder ridge where your desert spotters lie motionless beneath camo-cloth. "
            "Nothing glints in your glass, no prescient pulse reaches him—yet Fenring hums once beneath his breath as if greeting an equal predator across half a kilometer of heat haze."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Remain motionless as desert bedrock and return Count Fenring's gaze across the heat shimmer without blinking.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your breathing slows to one cycle per minute beneath the hot rock; after three eternal heartbeats, Fenring offers the faintest ironic tilt of his head and climbs aboard alone.",
                        "next": "b1_a09_e02",
                    },
                    {
                        "text": "Holding position lets Lady Margot's sharp Bene Gesserit gaze sweep the exact rock cleft where your heat-mirage ripples, leaving her whispering urgently at her husband's elbow.",
                        "next": "b1_a09_e03",
                    },
                    {
                        "text": "Meeting Fenring's quiet inspection across half a kilometer leaves an eerie fellowship burning in your chest—two products of the same secret garden recognizing one another without a word.",
                        "next": "b1_a05_e02",
                    },
                ],
            },
            {
                "text": "Flash a single veiled glinting stroke off your crysknife blade so Kaitain knows House Atreides still breathes on Dune.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A razor-thin needle of sunlight kisses Fenring's lapel; the Count freezes half a second, his sharp predator smile widening slightly as he realizes the Duke's son owns the desert now.",
                        "next": "b1_a09_e03",
                    },
                    {
                        "text": "The metallic glint triggers his Corrino escort wing immediately; two twin-wing gunships peel off the tarmac firing fragmentation bursts across your ridge while you sprint for dry fissures.",
                        "next": "b1_a05_e02",
                    },
                    {
                        "text": "Signaling Fenring hands him private knowledge he will not even share fully with Shaddam—giving the Emperor's deadliest friend a personal riddle to carry straight back to Kaitain.",
                        "next": "b1_a09_e02",
                    },
                ],
            },
            {
                "text": "Watch Lady Margot's posture beside the Count instead, reading what she conceals behind her serene imperial veil.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Margot's left hand rests protectively over her flat silk waist for half a breath—confirming to your Mentat eye that Feyd-Rautha's child is already safely growing under imperial escort.",
                        "next": "b1_a05_e02",
                    },
                    {
                        "text": "Focusing on Margot pulls your gaze off Count Fenring for two crucial seconds, during which he smoothly notes the exact windward approach path leading back toward your southern caves.",
                        "next": "b1_a09_e02",
                    },
                    {
                        "text": "Reading the silent tenderness passing between husband and wife breaks every caricature of Kaitain's court—these two killers genuinely love one another beyond Emperor, Baron, or Sisterhood.",
                        "next": "b1_a09_e03",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Release all effort to perceive Count Fenring directly and read the empty pocket where his departing thopter vanishes.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "As the ornithopter lifts into copper light, the dark pocket drags trailing threads from Kaitain's throne room—showing Fenring will warn Shaddam of Fremen strength only after it is too late.",
                        "next": "b1_a09_e02",
                    },
                    {
                        "text": "Even releasing effort cannot pierce the sterile silence wrapped around Hasimir Fenring; the void lifts into the clouds leaving your spice-vision tingling with cold vertigo.",
                        "next": "b1_a09_e03",
                    },
                    {
                        "text": "Watching the blind spot rise toward orbit reveals an intoxicating gift hidden in his flaw: wherever Fenring walks, the smothering certainty of your own oracle loosens its grip.",
                        "next": "b1_a05_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e19",
        "title": "The Blind Spot in the Golden Loom",
        "prose": (
            "After the Corrino ornithopter dissolves into northern glare, you sit cross-legged inside the shaded limestone alcove while dry wind whistles through the fissures. "
            "Jessica watches silently as you lay desert pebbles on the flat stone floor, mapping every visible faction—Harkonnen, Guild, Bene Gesserit, Sardaukar—around one smooth black stone representing Count Hasimir Fenring. "
            "For the first time since drinking raw melange, your Mentat intellect confronts a terrifying boundary: absolute prophecy cannot guarantee survival against an unseeable hand."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Incorporate Fenring's blind spot into your tactical doctrine by training your body to outfight any unseen assassin.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You rise into crisp Weirding kata on the gritty limestone, anchoring your survival in muscle memory and blade speed rather than leaning lazily upon the crutch of spice visions.",
                        "next": "b1_a09_e03",
                    },
                    {
                        "text": "Jessica warns that raw physical speed alone cannot save a leader from courtly poison or hidden politics; you must still outthink the Emperor who unleashes Fenring's blade.",
                        "next": "b1_a09_e04",
                    },
                    {
                        "text": "Drilling blind against an imagined invisible adversary awakens an unexpected joy inside your sinews—reminding you what it felt like to live in the present moment on Caladan.",
                        "next": "b1_a05_e03",
                    },
                ],
            },
            {
                "text": "Question Jessica sharply about how many other failed Kwisatz Haderach candidates Wallach IX keeps hidden across the Imperium.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica admits quietly that Fenring is unique—an almost-perfect genetic near-miss whose sterility spared the Sisterhood a male oracle they could never have collared.",
                        "next": "b1_a09_e04",
                    },
                    {
                        "text": "Her Reverend Mother composure locks into marble silence; some archives on Wallach IX remain sealed even from daughters who broke the breeding schedule out of love.",
                        "next": "b1_a05_e03",
                    },
                    {
                        "text": "Pushing for hidden rivals uncovers an older shadow: if Wallach IX accidentally bred one blind spot in Fenring, they could deliberately breed an invisible killer against your children.",
                        "next": "b1_a09_e03",
                    },
                ],
            },
            {
                "text": "Sweep the tactical pebbles aside and trust that Fremen unity under the desert sun outweighs Kaitain's secret daggers.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The pebbles clatter down the dry slope as you choose the living brotherhood of the sietches over paranoid palace diagrams, steadying your Fedaykin scouts waiting at the cave mouth.",
                        "next": "b1_a05_e03",
                    },
                    {
                        "text": "Jessica retrieves the single black pebble calmly from the shale, warning that tossing away a dangerous variable never removes it from the board when the Emperor lands.",
                        "next": "b1_a09_e03",
                    },
                    {
                        "text": "Dismissing Kaitain's shadow games feels cleansing in the open wind, though you sense Princess Irulan's future histories already recording how blind faith narrows a conqueror's sight.",
                        "next": "b1_a09_e04",
                    },
                ],
            },
            {
                "text": "[MENTAT] Compute a game-theoretic payoff matrix for Count Fenring's loyalty when Shaddam's throne finally fractures.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Pure Mentat deduction bridges what oracle sight cannot pierce: Fenring loves Shaddam enough to protect his life, yet values human dignity too deeply to butcher a rightful peer for spite.",
                        "next": "b1_a09_e03",
                    },
                    {
                        "text": "The game matrix splits down a knife-edge fifty-fifty ridge; one word of insult to Lady Margot or Shaddam could tip Fenring from restraint into instant fatal lunge.",
                        "next": "b1_a09_e04",
                    },
                    {
                        "text": "Finishing the calculation reveals a breathtaking strategic irony: when prescience fails at the climax, plain human empathy and Mentat logic will save your life where prophecy goes blind.",
                        "next": "b1_a05_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e20",
        "title": "Breaking the Guild's Weather Ultimatum",
        "prose": (
            "Panic inside Carthag finally boils into orbital recklessness: a desperate Harkonnen commander under Beast Rabban attempts to contract a rogue Ixian weather satellite to map Fremen bases south of the great erg. "
            "Within six hours, Spacing Guild Navigators freeze three Harkonnen troop-hauler slots in high orbit until Baron Vladimir grovels and cancels the launch. "
            "Receiving the encrypted intercept in your desert command cave, you see the Guild's hidden panic laid bare—and a rare chance to twist the knife."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Send a quiet confirming spice bonus to the Guild so Navigators permanently blacklist every Harkonnen orbital sensor request.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your extra canisters lock the Spacing Guild's orbital embargo in tempered steel; Baron Harkonnen is left utterly deaf and blind above the clouds while southern palmaries flourish untouched.",
                        "next": "b1_a09_e04",
                    },
                    {
                        "text": "Rewarding the Guild immediately teaches their factors that staging minor satellite scares extracts fresh melange bonuses, inflating your seasonal desert tribute by another fifth.",
                        "next": "b1_a09_e05",
                    },
                    {
                        "text": "The bonus seal reaches a Guild Steersman who quietly whispers back through smuggler lines that Baron Harkonnen is already desperate enough to petition the Emperor for Sardaukar drop-ships.",
                        "next": "b1_a05_e04",
                    },
                ],
            },
            {
                "text": "Leak the Baron's unauthorized Ixian satellite contract to Landsraad shipping guilds to embarrass House Harkonnen in CHOAM.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Great House directors recoil at Baron Vladimir's clumsy breach of Guild orbital monopoly, quietly dumping Harkonnen CHOAM futures and starving Rabban's already bleeding treasury.",
                        "next": "b1_a09_e05",
                    },
                    {
                        "text": "Guild censors intercept your courier packet before it clears the Heighliner bay, furious that desert agents dared meddle in public Landsraad commerce without permission.",
                        "next": "b1_a05_e04",
                    },
                    {
                        "text": "Publicizing the satellite scare forces Baron Harkonnen to execute his own Carthag captain within hours—confirming to every observer that Giedi Prime is losing grip on Dune.",
                        "next": "b1_a09_e04",
                    },
                ],
            },
            {
                "text": "Prepare decoy dust-plumes across the northern basins so even an accidental orbital glance reads only dead erg.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your windtrap engineers camouflage every southern qanat intake beneath painted silica nets, ensuring Fremen survival no longer depends solely upon the Spacing Guild's fickle greed.",
                        "next": "b1_a05_e04",
                    },
                    {
                        "text": "Diverting scarce labor to sky-camouflage delays three water-catchment repairs before the dry equinox, drawing stiff complaints from the water-masters of the deep southern sietches.",
                        "next": "b1_a09_e04",
                    },
                    {
                        "text": "While draping silica nets over green seedlings, your builders find fresh Sardaukar brass casing fragments along the high ridge—proving eyes on the ground are already closer than satellites.",
                        "next": "b1_a09_e05",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the Guild Navigators' narrow spice-nexus to discover why one weather satellite terrifies them more than Harkonnen armies.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Inside the Guild's trembling foresight you behold their deepest dread: any orbital scan that exposes the southern qanats triggers an immediate imperial siege that could poison the spice cycle forever.",
                        "next": "b1_a09_e04",
                    },
                    {
                        "text": "Peering straight into three overlapping Steersman minds floods your vision with suffocating amber gas, leaving you gasping on the cave floor before the nexus clarifies.",
                        "next": "b1_a09_e05",
                    },
                    {
                        "text": "The shared vision hands you the ultimate key to the Imperium: whoever holds the power to destroy the melange chain owns the Spacing Guild body and soul.",
                        "next": "b1_a05_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e21",
        "title": "The Spice-Bribe Vault at Jacurutu's Rim",
        "prose": (
            "Carved beneath wind-fluted granite near the forbidden edge of the deep erg lies an ancient smugglers' transfer vault where Fremen water-bearers stack sealed drums of refined melange for Guild pickup. "
            "Cinnamon dust hangs thick in the cool dark as Stilgar opens the final brass lock-box awaiting the midnight shuttle. "
            "Standing beside the towering pile of dark treasure, you weigh whether tonight's bribe stays an anonymous tribal tribute—or carries the unmistakable voice of Muad'Dib up into space."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Stamp the Atreides hawk beside the desert mouse sigil on the lead spice drum so the Guild knows who commands Dune.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "When the Guild shuttle lifts, the crimson-and-indigo mark carries a shockwave straight into the Navigators' spice-tanks: House Atreides did not die, and the desert now obeys its Duke.",
                        "next": "b1_a09_e05",
                    },
                    {
                        "text": "Stilgar grips your forearm hard as the wax cools, warning that boasting an off-world house crest over sietch spice risks summoning Imperial vengeance before the southern tribes are ready.",
                        "next": "b1_a09_e06",
                    },
                    {
                        "text": "Branding the tribute binds Fremen identity to ducal ambition in one hot stroke—silently shifting your desert refuge from hidden sanctuary into the staging ground of a galactic coup.",
                        "next": "b1_a05_e05",
                    },
                ],
            },
            {
                "text": "Keep the spice drums utterly unmarked, preserving the illusion of mindless desert nomads paying humble sky-tax.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar exhales with deep approval as the plain hide seals snap shut; letting off-world giants mistake lions for sand-mice buys priceless months to finish training the Fedaykin.",
                        "next": "b1_a09_e06",
                    },
                    {
                        "text": "Younger warriors loading the shuttle mutter quietly in the dark, chafing under another season of bowing to bloated Guild factors while Rabban hangs townsfolk in Arrakeen.",
                        "next": "b1_a05_e05",
                    },
                    {
                        "text": "Even with unmarked drums, the Guild factor notices the newly disciplined formation of your silent guards—sensing an alien military hand beneath the timeless cloak of Fremen custom.",
                        "next": "b1_a09_e05",
                    },
                ],
            },
            {
                "text": "Skim a tenth of the refined melange back into Sietch Tabr's emergency stores to sustain our growing pre-born and acolytes.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three heavy canisters vanish quietly into Jessica's cavern stores, strengthening your sietch's spice-essence reserves while leaving the Guild shuttle too rushed to weigh the short load.",
                        "next": "b1_a05_e05",
                    },
                    {
                        "text": "Orbital scales catch the exact shortfall within twelve hours; an icy Guild beam warns that one more short shipment will open the southern hemisphere to Harkonnen orbital imaging.",
                        "next": "b1_a09_e05",
                    },
                    {
                        "text": "Hoarding raw essence eases Sietch Tabr's hunger yet draws young Alia's uncanny blue eyes straight to the spice-vault—reminding you how dangerously fast the pre-born awaken.",
                        "next": "b1_a09_e06",
                    },
                ],
            },
            {
                "text": "[VOICE] Step into the shuttle bay's shadow and speak one binding command directly into the Guild factor's recording collar.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your low, iron-pitched cadence drops the off-world factor to one knee in the cinnamon dust, imprinting his Guild superiors with cold certainty that a living sovereign now rules Arrakis's skies.",
                        "next": "b1_a09_e05",
                    },
                    {
                        "text": "The factor's panic triggers his emergency beacon-cut; the lighter blasts off half-loaded in swirling grit, leaving Stilgar furious that an imperial trick endangered twenty years of silent peace.",
                        "next": "b1_a09_e06",
                    },
                    {
                        "text": "Even the hardened Fedaykin flanking the cave mouth flinch at the unnatural command in your voice—forcing you to see how terrifyingly close prophecy sits to pure tyranny.",
                        "next": "b1_a05_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e22",
        "title": "Carthag Under the Iron Squeeze",
        "prose": (
            "\"When Baron Harkonnen told his nephew simply to squeeze, he forgot that pressing dry sand too hard does not yield oil—it grinds glass sharp enough to slash the fist.\" "
            "—from Analysis: The Arrakeen Crisis by the Princess Irulan. "
            "Black oil-smoke smears the twilight sky above Carthag as Beast Rabban's enforcers strip the last grain barges and water-barons bare to pay Giedi Prime's impossible tribute. "
            "Coded desert-drumming from underground cells begs Muad'Dib for immediate relief before winter cisterns run completely dry."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Open secret smuggling tunnels beneath Carthag's dry aqueducts to bleed Rabban's seized water back into starving neighborhoods.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Night after night, cool water trickles up through cracked basement drains under Atreides marks, keeping hundreds of families alive while Rabban's quartermasters rage at phantom leaks.",
                        "next": "b1_a09_e06",
                    },
                    {
                        "text": "Harkonnen sapper teams detect the pressure drop within four days and flood the eastern culvert with choking nerve-smoke, costing you two brave town guides.",
                        "next": "b1_a09_e07",
                    },
                    {
                        "text": "Rescuing Carthag's poor builds an underground devotion so fierce that merchants begin smuggling weapons into mosques—turning a mercy mission into an armed urban insurrection.",
                        "next": "b1_a05_e06",
                    },
                ],
            },
            {
                "text": "Strike Carthag's outer spice silos instead so Rabban's financial ruin forces Emperor Shaddam to intervene directly.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Controlled incendiary charges crack three reinforced storage domes without touching homes; cinnamon smoke rolls across the basalt towers while CHOAM's crisis alarms shriek on Kaitain.",
                        "next": "b1_a09_e07",
                    },
                    {
                        "text": "Rabban seals every gate in Carthag and cuts civilian rations in half to pay for the burned melange, turning desperate mothers against the shadowy raiders who sparked his wrath.",
                        "next": "b1_a05_e06",
                    },
                    {
                        "text": "Torching the silos accomplishes what Baron Harkonnen feared most: Princess Irulan's dispatches note her father finally summoning Sardaukar marshals to inspect Arrakis personally.",
                        "next": "b1_a09_e06",
                    },
                ],
            },
            {
                "text": "Evacuate Carthag's compromised resistance cells southward into the deep erg before Rabban's reprisals wipe them out.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your desert guides lead sixty skilled mechanics, scribes, and children through the moonlit dunes to safe caves, preserving living talent instead of feeding Rabban's gallows.",
                        "next": "b1_a05_e06",
                    },
                    {
                        "text": "Pulling your eyes out of Carthag leaves you blind inside the Harkonnen stronghold for weeks while fresh off-world mercenaries quietly reinforce Rabban's inner citadel.",
                        "next": "b1_a09_e06",
                    },
                    {
                        "text": "Once the city refugees taste sietch water-discipline, their awe at your green southern dreams spreads faster than any propaganda leaflet—binding town and desert into one fierce nation.",
                        "next": "b1_a09_e07",
                    },
                ],
            },
            {
                "text": "[MENTAT] Pinpoint the single corrupt quartermaster laundering Rabban's water-tax and turn his greed against Carthag's garrison.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Blackmailing the panicked Harkonnen clerk opens three side cisterns and delivers full garrison patrol rosters into your lap—breaking Rabban's iron squeeze without spilling a drop of innocent blood.",
                        "next": "b1_a09_e06",
                    },
                    {
                        "text": "The terrified quartermaster tries to buy clemency by confessing straight to Beast Rabban, triggering a frantic midnight purge that forces your city agents deep underground.",
                        "next": "b1_a09_e07",
                    },
                    {
                        "text": "Examining the quartermaster's stolen side-ledgers reveals an unexpected twist: Baron Vladimir himself has been skimming Rabban's tax pool to fund Feyd-Rautha's triumphal arrival.",
                        "next": "b1_a05_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e23",
        "title": "The Baron's Trap of the Beloved Nephew",
        "prose": (
            "Inside the rock-walled strategy room, you lay Beast Rabban's frantic dispatches beside Baron Vladimir Harkonnen's freezing denials and Lady Fenring's Giedi Prime cipher. "
            "Slowly, every dark puzzle piece clicks together before Jessica and your Fedaykin captains: the Baron deliberately starves Rabban so Arrakeen and Carthag will weep for mercy, setting the stage for handsome Feyd-Rautha to descend as a golden savior—unless Muad'Dib shatters the theater first."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Expose Baron Harkonnen's savior theater across every Arrakeen market whisper-network so Feyd finds hatred waiting instead of cheers.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Within ten days, mocking ballads about the Baron's two puppets drift through every spice-tavern in Arrakeen and Carthag, poisoning Feyd-Rautha's planned arrival before his lighter even boards.",
                        "next": "b1_a09_e07",
                    },
                    {
                        "text": "Exhausted townsfolk starving for water care little for subtle dynastic plots; half of them still pray any new governor who hangs Beast Rabban will bring brief relief.",
                        "next": "b1_a09_e08",
                    },
                    {
                        "text": "Jessica listens to your counter-propaganda with sharp pride yet warns softly that every tyrant's savior-myth looks hauntingly like the Missionaria Protectiva legend you yourself now wear.",
                        "next": "b1_a05_e07",
                    },
                ],
            },
            {
                "text": "Accelerate Fedaykin raids across every northern spice flat so Harkonnen rule collapses before Feyd ever reaches Arrakis.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Lightning worm-borne strikes shatter four fortified harvesters in seven nights, ripping the initiative permanently out of Baron Vladimir's plump hands and driving CHOAM toward total panic.",
                        "next": "b1_a09_e08",
                    },
                    {
                        "text": "Pushing the raid tempo too fiercely bleeds precious water-discipline and exposes two northern staging caves to brutal Harkonnen hunter-killer sweeps at dawn.",
                        "next": "b1_a05_e07",
                    },
                    {
                        "text": "Crushing Harkonnen extraction ahead of schedule forces Emperor Shaddam's hand far faster than Baron Vladimir planned—pulling the entire Imperial court directly into your desert snare.",
                        "next": "b1_a09_e07",
                    },
                ],
            },
            {
                "text": "Keep our main force hidden in the southern qanat basins and let Baron Harkonnen waste fortunes trying to replace Rabban.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Patience bleeds Giedi Prime's treasury dry while your southern water caches swell untouched beneath the Guild's satellite-free sky, preparing an unbreakable desert sanctuary.",
                        "next": "b1_a05_e07",
                    },
                    {
                        "text": "Restless Naibs slam their crysknife hilts against the rock ledge, warning that waiting politely while Baron Harkonnen reshuffles governors makes Muad'Dib look timid before the tribes.",
                        "next": "b1_a09_e07",
                    },
                    {
                        "text": "Holding back reveals a cold calculation in Jessica's eyes: the longer the Harkonnens bleed themselves white, the fewer Sardaukar legions survive to contest the Lion Throne later.",
                        "next": "b1_a09_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a08_e24",
        "title": "The Starless Horizon Over Arrakeen",
        "prose": (
            "Standing upon the wind-sliced lip of the Shield Wall at midnight, you gaze down across Arrakeen's trembling sodium floodlights while high overhead not a single satellite dares disturb the dark stars. "
            "Every net woven across the Imperium now pulls taut at once: Margot Fenring's seduced bloodline, Count Fenring's unseeable shadow, the Spacing Guild's purchased sky, and Beast Rabban's bleeding cities. "
            "Behind you, the deep southern dunes hum with approaching war—demanding which thread you sever first as Arrakis tips beyond return."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_irulan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Turn southward toward the Missionaria codex and hidden qanats to weld Fremen faith and desert ecology into one weapon.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You seal your stillsuit hood and descend toward the southern basins, ready to test the Sisterhood's ancient myths against the living water-vaults Kynes dreamed into the dunes.",
                        "next": "b1_a09_e08",
                    },
                    {
                        "text": "Cold night wind whips grit across your cheeks as scouts bring urgent word of Sardaukar drop-plumes probing southward—warning that your secret basins may already be hunted.",
                        "next": "b1_a09_e01",
                    },
                    {
                        "text": "Choosing the southern qanats brings fierce clarity beneath the starless sky: whoever controls water and worm-blood on Dune commands every emperor, Guildsman, and Reverend Mother alike.",
                        "next": "b1_a05_e08",
                    },
                ],
            },
            {
                "text": "Tighten the spice-choke over Arrakeen's floodlights until Guild, CHOAM, and Emperor Shaddam all kneel at Dune's border.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cold strategic decree radiates down the Fedaykin relay chain; from tonight onward, not one kilo of melange leaves Arrakeen without paying Muad'Dib's iron toll.",
                        "next": "b1_a09_e01",
                    },
                    {
                        "text": "Strangling the imperial lifeline draws immediate fury from Kaitain's high command, accelerating the bloody clash that will soon spill over both northern cities and southern sietches.",
                        "next": "b1_a05_e08",
                    },
                    {
                        "text": "Watching the distant city lights flicker beneath your thumb, you sense Princess Irulan's unborn chronicles already naming this midnight the true funeral hour of the Padishah Imperium.",
                        "next": "b1_a09_e08",
                    },
                ],
            },
            {
                "text": "Return inward to Sietch Tabr's austere discipline first, anchoring your humanity before unleashing the desert storm.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You step back from the cliff edge toward Chani's quiet fire and Stilgar's steady voice, grounding your conscience before power hardens every mortal tenderness into sandstone.",
                        "next": "b1_a05_e08",
                    },
                    {
                        "text": "Pausing for inner stillness while Rabban's gallows creak below costs precious momentum, allowing Imperial agents another week to probe the southern rim unopposed.",
                        "next": "b1_a09_e08",
                    },
                    {
                        "text": "Walking back into the sietch dark reveals a heartbreaking paradox: the harder you fight to stay merely human, the more fiercely your followers worship your restraint as divine.",
                        "next": "b1_a09_e01",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Hold all four imperial threads—Feyd, Fenring, Guild, and Rabban—inside one razor-still nexus until the narrow path shines.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "The four converging nets lock into incandescent clarity above the darkened city: one narrow corridor survives both Feyd's poison blade and Count Fenring's blind spot without surrendering Dune.",
                        "next": "b1_a09_e08",
                    },
                    {
                        "text": "Holding so many tangled futures burns through your spice reserves like dry brush, snapping you back to the windy cliff with red-streaked vision and roaring storm-waves in your ears.",
                        "next": "b1_a09_e01",
                    },
                    {
                        "text": "At the very far rim of that shining corridor you catch a sobering warning: conquering the Lion Throne is only the first gate—escaping prescient tyranny will take millennia.",
                        "next": "b1_a05_e08",
                    },
                ],
            },
        ],
    },
]
