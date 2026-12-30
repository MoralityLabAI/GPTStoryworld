"""Book II (Dune Messiah) · Arc 10: Crucible of the Blind Oracle.

24 bespoke SweepWeave 0.1.9 encounters (b2_a10_e01 .. b2_a10_e24).
Wielding Voice without eyes, Mentat cross-examination with Hayt, Alia's Other Memory
discipline against Abomination, and desert-way navigation inside total darkness.
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b2_a10_e01",
        "title": "The Resonance of Burned Sockets",
        "prose": (
            "\"Sight is the laziest sentinel of a ruler; when fire takes the eyes, every untruth still trembles in the throat.\" "
            "—from Private Glosses on Muad'Dib by Princess Irulan. "
            "Dry spice-ash lingers in your darkened audience room where J-rays scorched away the lamps of your face. "
            "Across the flagstones, Hayt shifts his booted heel by half a millimeter, testing whether you track him by inner vision or sound. "
            "Behind the woven drapery, Alia holds her breath, waiting to hear how an eyeless sovereign commands a room."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Name the exact stone beneath Hayt's boot and speak flatly from memory rather than vocal command.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt freezes on the cold basalt joint, his steel Tleilaxu eyes narrowing with quiet respect as your burned face turns toward his exact pulse without hesitation.",
                        "next": "b2_a10_e09",
                    },
                    {
                        "text": "Hayt exhales a clipped Mentat sigh, reminding you sharply that reciting remembered floor tiles traps a monarch inside his own script faster than any assassin's blade.",
                        "next": "b2_a10_e10",
                    },
                    {
                        "text": "Alia's silent step behind the curtain slips an inch off your recalled map, proving her restless presence already bends the fixed timeline you swore never moved.",
                        "next": "b2_a10_e11",
                    },
                ],
            },
            {
                "text": "Dismiss the memory-map entirely and ask Hayt to walk the room until your ears learn his stride.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt paces the chamber in deliberate desert silence, allowing dry drafts and faint leather creaks to rebuild your spatial sense from honest flesh rather than oracle memory.",
                        "next": "b2_a10_e10",
                    },
                    {
                        "text": "Alia steps through the drapery in frustration, protesting that an Emperor who advertises genuine blindness invites every Qizarate faction and Landsraad spy to strike before sunset.",
                        "next": "b2_a10_e11",
                    },
                    {
                        "text": "Listening without prescient overlays reveals a faint metallic click inside Hayt's left wrist, exposing a subtle Tleilaxu tension habit even his own Mentat discipline overlooked.",
                        "next": "b2_a10_e09",
                    },
                ],
            },
            {
                "text": "Invite Alia from the drapery to test whether her breathing matches the rhythm of an untroubled guard.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia emerges without defiance, matching her breath to your quiet count until the tremor in her diaphragm settles into clean, watchful stillness beside the basalt pillar.",
                        "next": "b2_a10_e11",
                    },
                    {
                        "text": "Alia bristles at being audited like an unstable acolyte, snapping that she did not hide behind tapestries to be diagnosed by a brother who refuses metal eyes.",
                        "next": "b2_a10_e09",
                    },
                    {
                        "text": "Hayt notes how Alia's pulse quickens only when your hand nears her shoulder, quietly logging that your sister fears your blind touch more than any conspirator's knife.",
                        "next": "b2_a10_e10",
                    },
                ],
            },
            {
                "text": "[VOICE] Read the dry rasp in Hayt's breath and pitch one low syllable to lock his stance.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Without needing a glance at his pupil or jaw, your tuned overtone catches the Tleilaxu nerve-lattice cleanly, halting Hayt mid-stride in taut, astonished stillness across the stones.",
                        "next": "b2_a10_e09",
                    },
                    {
                        "text": "Hayt's ghola conditioning twists against the harmonic hook, his jaw clenching until blood flecks his lip while he forces one stubborn step forward through your command.",
                        "next": "b2_a10_e11",
                    },
                    {
                        "text": "As the blind Voice strikes Hayt, Alia recoils with an involuntary gasp, betraying that the very same tonal register stirred a darker, older hunger inside her mind.",
                        "next": "b2_a10_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e02",
        "title": "Steel Eyes in the Acoustic Hall",
        "prose": (
            "Inside the Keep's sound-baffle gallery, carved basalt ribs swallow every court rumor so only dry breath and wool survive. "
            "Hayt sits opposite you across an unvarnished spice-wood table, his bright metallic eyes reflecting no warmth back into your empty sockets. "
            "He spreads three wax-sealed intelligence dispatches from the Guild enclave and begins a formal Mentat cross-examination, probing whether the blind Emperor still separates inference from prophecy. "
            "Every pause between his syllogisms smells faintly of Tleilaxu preservative oil."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Accept Hayt's full Mentat audit and answer every premise strictly from observable evidence.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt's cadence sharpens with genuine admiration as your blind deductions strip three forged Guild spice ledgers down to a single impossible shipping date off Wallach IX.",
                        "next": "b2_a10_e10",
                    },
                    {
                        "text": "Hayt overturns your fourth inference with icy Tleilaxu precision, exposing where an unexamined prophetic memory crept into your chain of proof disguised as plain fact.",
                        "next": "b2_a10_e11",
                    },
                    {
                        "text": "Midway through the cross-examination, you notice Hayt deliberately skips one Guild seal, revealing his own creators left a blind corridor inside his analytic instructions.",
                        "next": "b2_a10_e12",
                    },
                ],
            },
            {
                "text": "Reverse the table and cross-examine Hayt on why Tleilaxu masters gifted a Mentat weapon to Atreides.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt meets your interrogation without flinching, laying bare his own suspect provenance with brutal Zensunni honesty that honors the dead Duncan Idaho he cannot yet remember.",
                        "next": "b2_a10_e11",
                    },
                    {
                        "text": "His metallic eyes glint colder as he answers in sterile logical shells, warning that an Emperor who interrogates his sole honest counselor soon hears only priests.",
                        "next": "b2_a10_e12",
                    },
                    {
                        "text": "Pressing his origins causes a sudden double beat in Hayt's carotid pulse, betraying that the name of your father stirs buried muscle memory beneath his conditioning.",
                        "next": "b2_a10_e10",
                    },
                ],
            },
            {
                "text": "Crack the wax seals by touch alone and dictate a counter-dispatch to bait the Guild enclave.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your fingertips read the embossed Guild glyphs like desert tracks, dictating a tight spice-tariff feint that forces Navigator Edric's couriers onto the defensive before nightfall.",
                        "next": "b2_a10_e12",
                    },
                    {
                        "text": "Hayt objects quietly that sending blind countermeasures without full probability trees hands the Tleilaxu exact telemetry on how much vision survived the Stone Burner blast.",
                        "next": "b2_a10_e10",
                    },
                    {
                        "text": "As wax flakes onto your knuckles, you catch a micro-dust of sapho-bitter residue on the third seal, proving a hidden Face Dancer handled it inside your own Keep.",
                        "next": "b2_a10_e11",
                    },
                ],
            },
            {
                "text": "[MENTAT] Enter trance calculation to map Hayt's hidden axiom tree from the silence between his clauses.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Pure Mentat geometry blooms across your darkness, isolating the exact recursive paradox Tleilaxu conditioners planted in Hayt so you can speak around its lethal trigger cleanly.",
                        "next": "b2_a10_e10",
                    },
                    {
                        "text": "Hayt recognizes your Mentat lock instantly and floods the channel with nested Zensunni counter-riddles, straining your temples until dried blood crusts along your scarred brow.",
                        "next": "b2_a10_e12",
                    },
                    {
                        "text": "Your deepest calculation uncovers an astonishing corollary: the Tleilaxu did not build Hayt merely to kill you, but to break his own conditioning through unbearable grief.",
                        "next": "b2_a10_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e03",
        "title": "The Choir Beneath Alia's Skin",
        "prose": (
            "Incense of burned melange and bitter myrrh hangs thick inside Alia's private prayer-cell high in the Temple spire. "
            "Without sight, every sound magnifies: the click of her silver spice-beads, the tight catch behind her collarbone, and a strange split cadence whenever she murmurs prayers of the pre-born. "
            "She presses a warm ceramic cup into your blind palms while a second, older inflection briefly rides the back of her laugh. "
            "Ancestral memory crowds the small room like uninvited petitioners pressing against thin glass."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Hold Alia's wrists steady and walk her through the Bene Gesserit litany of singular breath.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's trembling fingers grip yours tightly as the shared prana-bindu cadence pushes the murmuring ancestors back behind an ordered inner wall of quiet, singular resolve.",
                        "next": "b2_a10_e11",
                    },
                    {
                        "text": "Alia yanks her wrists free with a harsh hiss, snapping that Sisterhood litanies were written for women who never woke inside a mother's poisoned womb.",
                        "next": "b2_a10_e12",
                    },
                    {
                        "text": "Even as her outward pulse slows, a sly wheezing cadence lingers beneath her soft exhale—an unmistakable echo of Baron Harkonnen's amusement waiting behind her composure.",
                        "next": "b2_a10_e13",
                    },
                ],
            },
            {
                "text": "Pour the spiced infusion onto the stone hearth and forbid her further melange trances alone.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Steam rises sharply from the basalt floor; Alia lowers her chin in grudging obedience, admitting the raw spice essence had begun blurring which memories belonged to her.",
                        "next": "b2_a10_e12",
                    },
                    {
                        "text": "Alia laughs bitterly in the steam, reminding you that while you cling to locked vision, someone must still watch the Temple priests and the Guild horizon.",
                        "next": "b2_a10_e13",
                    },
                    {
                        "text": "The spilled essence smells unexpectedly sweet with crushed night-bloom, revealing one of Alia's Qizarate attendants has been spiking her trance draught to loosen her psychic defenses.",
                        "next": "b2_a10_e11",
                    },
                ],
            },
            {
                "text": "Sit beside her in silence and ask which specific ancestral voice has grown loudest since the blast.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Touched by your unjudging darkness, Alia whispers about a cunning grandfather who offers ruthless tactics for surviving the Qizarate, naming the shadow before it claims her.",
                        "next": "b2_a10_e13",
                    },
                    {
                        "text": "Silence freezes between you as Alia retreats behind imperial formality, insisting that St. Alia of the Knife needs no confessor when her brother cannot even see her face.",
                        "next": "b2_a10_e11",
                    },
                    {
                        "text": "When Alia swears the voices obey her utterly, the subtle tremor in her throat mirrors a practiced court lie, showing she already bargains privately with the dead.",
                        "next": "b2_a10_e12",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Open your own ancestral corridor to stand beside Alia and seal the Harkonnen gate.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Male and female memory-lines lock in fierce harmony; together you thrust the bloated Harkonnen phantom back into deep shadow, leaving Alia weeping with clean, sovereign relief.",
                        "next": "b2_a10_e11",
                    },
                    {
                        "text": "Opening the ancestral abyss drains your remaining nerve-balance, letting the Baron's venomous mirth wash over both your minds before you slam the psychic bulkhead shut.",
                        "next": "b2_a10_e13",
                    },
                    {
                        "text": "Inside the shared corridor you glimpse a terrifying truth: the Baron does not fight Alia by brute seizure, but by imitating your own cold Atreides statecraft.",
                        "next": "b2_a10_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e04",
        "title": "Wind-Grain on the Blind Ridge",
        "prose": (
            "Dusk chills the wind-scoured spur beyond Arrakeen's outer catchbasins where basalt sinks into restless slip-face dunes. "
            "Stilgar stands three paces leeward in battered stillsuit leather, refusing imperial guards so the desert can judge you alone. "
            "Old Fremen custom leaves no throne for the blind, demanding their water return to Shai-Hulud; only Chani's quiet footstep beside the rock lip softens Stilgar's solemn gaze. "
            "Fine quartz grit stings your scarred lids as wind shifts off the southern erg."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Walk the ridge crest unguided, reading wind-shear and drum-sand vibration strictly through your soles.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sand-walk breaks rhythm over a hollow drum-sand pocket without a single misstep, drawing a fierce nod of vindicated pride from Stilgar's weathered throat.",
                        "next": "b2_a10_e12",
                    },
                    {
                        "text": "A sudden cross-gust shifts the loose cornice beneath your boot; Stilgar catches your cloak-hem grimly, muttering that courage alone cannot rewrite the hard law of the erg.",
                        "next": "b2_a10_e13",
                    },
                    {
                        "text": "Crossing the ridge blindly reveals how wet the dusk wind has turned from Arrakeen's canals, making Chani realize the dying desert itself betrays old Fremen footing.",
                        "next": "b2_a10_e14",
                    },
                ],
            },
            {
                "text": "Invoke imperial sovereignty and order Stilgar to silence any Naib citing the custom of the blind.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar bows stiffly beneath the imperial seal, swearing his Fedaykin will hold the council line even while grief hardens behind his disciplined silence.",
                        "next": "b2_a10_e13",
                    },
                    {
                        "text": "Chani steps between you and Stilgar with cold anger, warning that commanding a Naib to forget desert law turns your last honest brother into another court clerk.",
                        "next": "b2_a10_e14",
                    },
                    {
                        "text": "Stilgar's immediate obedience carries a hollow, ceremonial cadence, confirming that the old Tabr companion has begun retreating behind the stiff mask of an imperial minister.",
                        "next": "b2_a10_e12",
                    },
                ],
            },
            {
                "text": "Kneel beside Chani and ask Stilgar to judge you by Sietch Tabr's water-discipline right here.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar unhooks his stillsuit seal and checks your nose-plugs by harsh lanternlight, honoring the humility of Usul who still submits his body to sietch law.",
                        "next": "b2_a10_e14",
                    },
                    {
                        "text": "Stilgar shakes his head heavily in the dusk wind, declaring that submitting to Tabr's rule requires accepting its final sentence whenever vision truly fails.",
                        "next": "b2_a10_e12",
                    },
                    {
                        "text": "While Stilgar inspects your seals, Chani whispers that three southern Naibs already wait in Arrakeen's bazaars hoping you declare yourself exempt from Fremen blood-law.",
                        "next": "b2_a10_e13",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the low-frequency sand-hum and name the hidden worm track and wind-hollow below.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through heel-bone and breath you trace a distant Maker turning four kilometers south around a wet qanat; Stilgar whispers a quiet prayer of awe to Shai-Hulud.",
                        "next": "b2_a10_e12",
                    },
                    {
                        "text": "The desert-sense burns crystal clear, yet Stilgar grips his crysknife tightly, frightened that a blind man who reads dunes like Scripture may never step free of godhood.",
                        "next": "b2_a10_e14",
                    },
                    {
                        "text": "Beneath the worm's distant sweep your soles catch an unnatural rhythmic thrum—an unauthorized Guild weather-probe buried deep under the dune crest watching Sietch movements.",
                        "next": "b2_a10_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e05",
        "title": "The Face Dancer's Borrowed Pulse",
        "prose": (
            "\"Skin can be sculpted to the last scar; only the muscle's terror remembers who owns the skeleton.\" "
            "—from the Bene Gesserit Azhar Book. "
            "A messenger wearing the livery of the CHOAM spice-factors kneels before your black stone chair, offering a sealed metallic cylinder that smells faintly of wet clay and cinnamon. "
            "Without eyes to detect the subtle dermal lag around the courier's eyelids, you rely on air-current, warmth, and heartbeat. "
            "Beside the doorway, Hayt's hand rests lightly near his belt, waiting for your smallest signal."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Weirding",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Extend an unguarded palm for the cylinder while listening closely to the courier's swallow and pulse.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The messenger's heartbeat stays too steady—like practiced water—confirming a Tleilaxu Face Dancer; your calm reception denies the spy any leverage or panic to exploit.",
                        "next": "b2_a10_e13",
                    },
                    {
                        "text": "As your blind fingers brush the cylinder's seam, a needle-fine venom ridge grazes your callus; Hayt surges forward furiously to hurl the courier against the pillars.",
                        "next": "b2_a10_e14",
                    },
                    {
                        "text": "Even while playing the humble clerk, the Face Dancer deliberately lets Scytale's familiar nasal drawl slip for half a syllable, signaling the conspirators want you aware.",
                        "next": "b2_a10_e15",
                    },
                ],
            },
            {
                "text": "Order Hayt to seize and unseal the courier's face before another breath crosses the threshold.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt pins the kneeling spy in two clean strides, wrenching the canister clear while the courier's borrowed features melt briefly into wax-pale Tleilaxu putty.",
                        "next": "b2_a10_e14",
                    },
                    {
                        "text": "Before Hayt's grip closes, the courier bites a molar capsule and dissolves into grey foam, leaving your guards shaken and the message charred unreadable inside its tube.",
                        "next": "b2_a10_e15",
                    },
                    {
                        "text": "Strangely, Hayt pauses a fraction of a second before striking the Face Dancer, exposing a buried Tleilaxu inhibition against harming his makers' living servants.",
                        "next": "b2_a10_e13",
                    },
                ],
            },
            {
                "text": "Question the courier politely about CHOAM quotas to study how his borrowed larynx handles surprise.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Caught off-script by an obscure Caladan rice-tariff figure, the envoy's throat clicks twice before adapting, handing you a clean acoustic signature for every future disguise.",
                        "next": "b2_a10_e15",
                    },
                    {
                        "text": "The spy recovers smoothly and turns your polite delay into an insult, accusing the blind Emperor of hoarding spice while minor Landsraad houses starve for melange.",
                        "next": "b2_a10_e13",
                    },
                    {
                        "text": "Listening to his flawless mimicry of a dead CHOAM clerk tells you the real factor was murdered three days ago inside Arrakeen's guarded diplomatic quarter.",
                        "next": "b2_a10_e14",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Shift inside prana-bindu stillness to disarm the canister and read the spy's hidden nerve-tone.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moving faster than a sighted blink, your bare wrist traps the spy's elbow and lifts the poison catch harmlessly free, leaving the Face Dancer trembling in blind awe.",
                        "next": "b2_a10_e13",
                    },
                    {
                        "text": "The Face Dancer twists his cartilage out of joint like wet rubber, ripping free across the flagstones while leaving only torn livery and bitter ozone in your fingers.",
                        "next": "b2_a10_e15",
                    },
                    {
                        "text": "At contact range your prana-bindu senses feel the spy carrying no lethal blade at all—only an empty axolotl-vial meant to plant dread about Chani's fate.",
                        "next": "b2_a10_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e06",
        "title": "Choral Cadence of the Blind Throne",
        "prose": (
            "Morning court echoes beneath the vaulted basalt dome where twelve Qizarate prelates chant praises that taste of dry brass. "
            "Three high-priests step forward together, reciting loyalty oaths in deliberate unison to mask which voice trembles with Korba's secret conspiracy. "
            "Your empty sockets face the glare of the high clerestory while Stilgar stands rigid beside the hawk-banner, hand resting over his crysknife. "
            "Alia listens from the side gallery, her robes rustling sharply as the chorus swells."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Separate the three chanting voices by breath-lag and confront the priest whose throat dries on your name.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your blind accusation singles out the junior prelate from twelve echoing throats, snapping his choral mask apart so he drops to his knees babbling Korba's courier codes.",
                        "next": "b2_a10_e14",
                    },
                    {
                        "text": "The accused prelate turns your blind gaze against you, crying to the packed nave that a sightless Messiah mistakes pious trembling for treason against the Mahdi.",
                        "next": "b2_a10_e15",
                    },
                    {
                        "text": "As the chorus fractures, Stilgar notices Alia smiling faintly from the gallery, realizing your sister already knew the traitor's name and left him loose as bait.",
                        "next": "b2_a10_e16",
                    },
                ],
            },
            {
                "text": "Command Stilgar to clear the Qizarate choir and hear only desert-born Fedaykin veterans today.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's sharp desert whistle empties the silk-robed priests in seconds, restoring the spare leather smell and blunt honesty of old sietch councils beneath the dome.",
                        "next": "b2_a10_e15",
                    },
                    {
                        "text": "Banishing the choir sparks immediate low muttering along the pilgrim arcade, where off-world fanatics whisper that blind Muad'Dib now turns against his own priesthood.",
                        "next": "b2_a10_e16",
                    },
                    {
                        "text": "Among the Fedaykin who stay behind, one veteran breathes with a tight, guarded catch, warning Stilgar that Korba's purse reaches deeper than gilded Temple robes.",
                        "next": "b2_a10_e14",
                    },
                ],
            },
            {
                "text": "Let the full liturgy run uninterrupted so Alia can map which faction leads the hidden cadence.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Patient darkness rewards your restraint: Alia descends afterward with three exact temple ledger numbers linking the choir's hymn-masters to illicit water-baron stipends.",
                        "next": "b2_a10_e16",
                    },
                    {
                        "text": "Stilgar watches in bitter disgust as pompous priests swell with arrogance before your silent throne, convinced the blind Emperor can no longer rein in his own church.",
                        "next": "b2_a10_e14",
                    },
                    {
                        "text": "Listening through the whole chant reveals a subtle liturgical shift—the priests now praise Alia's mercy in higher cadence than your own living name.",
                        "next": "b2_a10_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e07",
        "title": "The Navigator's Muddy Horizon",
        "prose": (
            "Orange melange vapor bleeds beneath the double doors of the Guild ambassadorial gallery, carrying the sweet, suffocating tang of Navigator Edric's suspension tank. "
            "Whenever Edric floats nearby, your locked prescient image collapses into gray static, plunging you from remembered sight into true, unassisted blackness. "
            "Princess Irulan's silk hem whispers along the corridor beside the Guild attendants, her quill-case clicking softly against her wrist. "
            "To cross this chamber is to surrender the last prosthetic of the oracle."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Step directly into Edric's prescient murk and negotiate spice shipments solely through blind hearing.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Edric's webbed hands splash nervously inside his tank when your unguided stride stops cleanly before the plaz glass, proving blindness strips away neither poise nor command.",
                        "next": "b2_a10_e15",
                    },
                    {
                        "text": "Without prescient sight your boot clips a bronze censer; Edric trills high mock sympathy through the speaker-grille while Guild clerks record every stumble with glee.",
                        "next": "b2_a10_e16",
                    },
                    {
                        "text": "Inside the static fog, Irulan steps half a pace closer to Edric's breathing console than protocol permits, exposing the secret axis binding Consort and Navigator.",
                        "next": "b2_a10_e09",
                    },
                ],
            },
            {
                "text": "Keep outside the tank's fog radius and dictate an ultimatum cutting Guild melange reserves by a third.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The threat of spice famine strips away Edric's languid banter instantly; his aquatic voice drops an octave as Guild factors scramble to pledge full planetary compliance.",
                        "next": "b2_a10_e16",
                    },
                    {
                        "text": "Edric laughs through bubbling spice-gas, warning sharply that starving the Navigators collapses interstellar grain transport and turns sixty loyal worlds against House Atreides.",
                        "next": "b2_a10_e09",
                    },
                    {
                        "text": "Standing at the edge of the static, you hear Irulan's stylus scratch three rapid cipher strokes, confirming she relays your spice posture straight to Wallach IX.",
                        "next": "b2_a10_e15",
                    },
                ],
            },
            {
                "text": "Address Princess Irulan directly across the spice vapor and ask why she guards a Guild beast.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's voice tightens with wounded dignity as she defends her historian's privilege, yet her guarded cadence gives away the exact hour of her next private meeting.",
                        "next": "b2_a10_e09",
                    },
                    {
                        "text": "Irulan turns your sharp challenge back with cool Bene Gesserit poise, asking why an Emperor who locked his wife out of his bed complains about her company.",
                        "next": "b2_a10_e15",
                    },
                    {
                        "text": "Edric intervenes a heartbeat too quickly on Irulan's behalf, revealing that the conspiracy fears her sudden conscience far more than your remaining Fedaykin guards.",
                        "next": "b2_a10_e16",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the crisp rim of Edric's blind spot to deduce what the murk is built to hide.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Instead of forcing sight through the fog, you read the tension lines bending around its perimeter—revealing a tight conspiracy triangle linking Edric, Scytale, and Wallach IX.",
                        "next": "b2_a10_e15",
                    },
                    {
                        "text": "Pushing prescience against another oracle's cloud triggers a blinding migraine behind your empty sockets, forcing you to brace one palm on the cold gallery wall.",
                        "next": "b2_a10_e09",
                    },
                    {
                        "text": "At the fog's furthest edge you feel a second, unfamiliar blind shadow—not Guild-made at all, hinting that something born of your own blood will soon elude sight.",
                        "next": "b2_a10_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e08",
        "title": "Blade-Hum in the Darkened Training Pit",
        "prose": (
            "Below the Keep's terraced gardens, Alia drives a bare practice blade against a level-eleven combat dummy in total dark, refusing even glowglobes. "
            "Steel screams against plasteel joints while droplets of sweat hiss across heated floor-plates. "
            "Hayt watches from the stone rim with crossed arms and cold silver eyes, measuring how closely Alia's murderous tempo edges toward self-destruction. "
            "You descend the steps eyeless, feeling the rapid pressure-waves of her strikes slap against your cheeks."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Call out the dummy's reset cadence from the rim and coach Alia back into measured defense.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia hooks her rhythm onto your calm verbal count, slowing her frantic lunges until clean prana-bindu economy replaces the wild rage rattling inside her chest.",
                        "next": "b2_a10_e16",
                    },
                    {
                        "text": "Alia snaps a fierce parry inches from the dummy's neck and shouts that she will not be lectured on safety by a brother trapped inside his own doom.",
                        "next": "b2_a10_e09",
                    },
                    {
                        "text": "Hayt observes softly from the rim that Alia obeys your voice only when it sounds like her dead father's drillmaster, never when it echoes the Emperor.",
                        "next": "b2_a10_e10",
                    },
                ],
            },
            {
                "text": "Ask Hayt to step into the pit and match Alia blade-for-blade with old Atreides swordmaster form.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt drops lightly onto the floor-plates; his ancient Ginaz footwork meets Alia's fury with steady warmth, grounding her breathing in human skill rather than mechanical slaughter.",
                        "next": "b2_a10_e09",
                    },
                    {
                        "text": "Alia drives Hayt hard against the basalt wall, mocking his Tleilaxu flesh until sparks fly from locked crossguards and your guards rush halfway down the stairs.",
                        "next": "b2_a10_e10",
                    },
                    {
                        "text": "Listening to their clashing steel, you hear Alia's breathing soften each time Hayt guards her flank, recognizing a perilous hunger forming between pre-born priestess and ghola.",
                        "next": "b2_a10_e16",
                    },
                ],
            },
            {
                "text": "Kill the pit's servo-power at the wall switch and force Alia to face the sudden silence.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The dummy's whirring dies abruptly; panting in the dark, Alia lowers her point and confesses that noise and pain are the only shields quieting the voices.",
                        "next": "b2_a10_e10",
                    },
                    {
                        "text": "Cutting the power triggers instant fury—Alia hurls her practice knife ringing across the basalt floor, swearing you understand nothing of the crowd clawing behind her eyes.",
                        "next": "b2_a10_e16",
                    },
                    {
                        "text": "In the abrupt quiet you hear Hayt catch the flying practice blade bare-handed without a gasp, displaying reflexes sharper than any standard Tleilaxu Mentat dossier admits.",
                        "next": "b2_a10_e09",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Enter the unlit pit blind and turn Alia's lethal blade aside by displaced air alone.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Reading the razor-draft of her blade across your forearm, you pivot inside her guard and tap her wrist open, startling Alia back into clear, astonished presence.",
                        "next": "b2_a10_e16",
                    },
                    {
                        "text": "Alia's pre-born reflexes snap faster than expected; her flat edge slices your sleeve to the elbow before Hayt intervenes to separate two breathing storms in the dark.",
                        "next": "b2_a10_e10",
                    },
                    {
                        "text": "Feeling her strike's exact angle reveals a sinister twist: Alia did not learn that downward kidney-feint from Duncan or Gurney, but from Harkonnen arena memories.",
                        "next": "b2_a10_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e09",
        "title": "The Zensunni Syllogism of the Knife",
        "prose": (
            "\"To know every step before it is taken is to walk inside a coffin shaped like tomorrow.\" "
            "—Zensunni Wandering Aphorism cited by Hayt. "
            "In the quiet spice-lamp study above the cisterns, Hayt places an unsheathed crysknife squarely between his elbows and yours. "
            "The milky tooth-blade radiates a faint dry static against your fingertips while he presses his sharpest Zensunni challenge: "
            "if Muad'Dib's vision fixes every heartbeat, then neither traitor nor loyalist owns a free choice. "
            "Alia listens from the window alcove, her fingers worrying the stone sill."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Concede Hayt's paradox and admit that perfect foresight devours the very freedom it seeks to guard.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt bows his dark head slowly, acknowledging that only an oracle willing to confess his cage can ever recognize the single unexpected act capable of breaking it.",
                        "next": "b2_a10_e17",
                    },
                    {
                        "text": "Alia steps furiously from the alcove, warning that philosophical surrender hands the Imperium straight to Wallach IX while sixty billion ghosts already weigh on your name.",
                        "next": "b2_a10_e18",
                    },
                    {
                        "text": "Your confession makes Hayt's breathing hitch with strange tenderness, revealing his Zensunni questions were never mere Tleilaxu sabotage—he desperately needs to know if he is free.",
                        "next": "b2_a10_e19",
                    },
                ],
            },
            {
                "text": "Refute the ghola sharply: foresight only maps the abyss so a ruler can choose the least ruinous ledge.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia affirms your iron logic immediately, noting that without your austere compass the Qizarate and Guild would tear Arrakis into bloody pieces before winter.",
                        "next": "b2_a10_e18",
                    },
                    {
                        "text": "Hayt taps the flat of the crysknife twice, countering coldly that every tyrant in human archives justified his cage as the narrowest surviving ledge.",
                        "next": "b2_a10_e19",
                    },
                    {
                        "text": "Defending necessity feels disturbingly effortless on your tongue, reminding you that the trap of prescience works precisely by making each cruel choice sound compassionate.",
                        "next": "b2_a10_e17",
                    },
                ],
            },
            {
                "text": "Slide the crysknife back toward Hayt's hand and dare him to prove his will is his own.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt lays his palm flat beside the hilt without lifting it, answering quietly that refusing an offered provocation is the oldest freedom known to a warrior.",
                        "next": "b2_a10_e19",
                    },
                    {
                        "text": "Alia draws her own blade half out of its sheath in alarm, furious that you would push a Tleilaxu-engineered assassin toward steel while completely blind.",
                        "next": "b2_a10_e17",
                    },
                    {
                        "text": "As the hilt touches Hayt's fingers, his pulse jumps erratically—proof that some buried command inside his flesh genuinely hungered for the crysknife's weight.",
                        "next": "b2_a10_e18",
                    },
                ],
            },
            {
                "text": "[MENTAT] Dissect Hayt's syllogism into three hidden premises to expose where Tleilaxu conditioning wrote his conclusion.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your relentless analytic decomposition isolates the exact synthetic axiom planted by the masters of Bene Tleilax; Hayt stares down at his hands in stunned, grateful clarity.",
                        "next": "b2_a10_e17",
                    },
                    {
                        "text": "Hayt resists your logical surgery fiercely, accusing you of reducing every honest moral question to enemy programming so you never have to doubt Muad'Dib.",
                        "next": "b2_a10_e19",
                    },
                    {
                        "text": "Unraveling his Zensunni proof reveals a haunting twist: the conditioning was designed to force Hayt to love Atreides deeply enough that betrayal would shatter his psyche.",
                        "next": "b2_a10_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e10",
        "title": "The Whisper in the Spice-Lamp Vault",
        "prose": (
            "Three stories beneath the Temple plaza, cold condensation beads along sealed melange casks while a single amber oil-wick flickers beside Alia's bare knees. "
            "She summoned you here in darkness because she cannot bear sighted priests witnessing her hands shake. "
            "In a ragged whisper she confesses to taking a double dose of raw spice essence to pierce Edric's fog—and hearing Baron Vladimir Harkonnen answer clearly inside her blood. "
            "His offered counsel sounded horribly calm, practical, and patient."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Seal the spice vault together and bind Alia to a strict fasting regimen overseen by Chani.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia presses the cold bronze vault-key into your blind palm with a shuddering sigh, accepting Fremen austerity as an anchor against the gilded rot inside her head.",
                        "next": "b2_a10_e18",
                    },
                    {
                        "text": "Alia recoils from the thought of Chani's plain scrutiny, insisting that a mortal desert woman could never comprehend the roaring ocean trapped behind pre-born lids.",
                        "next": "b2_a10_e19",
                    },
                    {
                        "text": "Even as you turn the iron vault latch, your knuckles detect fresh wax crumbs around a hidden rear vent—someone already delivers uncut essence to Alia's bedchamber.",
                        "next": "b2_a10_e20",
                    },
                ],
            },
            {
                "text": "Ask Alia to repeat the Baron's tactical warning word for word so you can evaluate its truth.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia recites the Baron's cold assessment of Qizarate greed and Korba's finances, handing you an ugly strategic map that proves uncomfortably accurate in every detail.",
                        "next": "b2_a10_e19",
                    },
                    {
                        "text": "Mid-sentence Alia's tone slips into a purring Harkonnen drawl before she clamps both palms over her mouth, horrified at how willingly you invited the predator to speak.",
                        "next": "b2_a10_e20",
                    },
                    {
                        "text": "Listening closely, you realize the Baron's tip omits Scytale entirely—proof the phantom deliberately feeds Alia half-truths to make her depend on his next whisper.",
                        "next": "b2_a10_e18",
                    },
                ],
            },
            {
                "text": "Warn Alia fiercely that listening once to an ancestor's bargain opens the gate of Abomination forever.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your stark gravity cuts through her spice-haze like desert cold; Alia straightens her spine and vows never again to trade a single question with Harkonnen blood.",
                        "next": "b2_a10_e20",
                    },
                    {
                        "text": "Tears hiss against her hot cheeks as she retorts that you will leave her holding a fracturing Empire alone while preaching purity from behind burned eyes.",
                        "next": "b2_a10_e18",
                    },
                    {
                        "text": "Beneath her wounded protest, a cold amused stillness settles over her heart-rate—as though the hidden voice inside her welcomes every rift widening between brother and sister.",
                        "next": "b2_a10_e19",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Anchor Alia's consciousness inside Atreides ancestral resolve and name the Baron powerless.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Drawing upon Duke Leto's quiet integrity across shared memory, you build an inner rampart beside Alia that leaves the Harkonnen shadow starved of oxygen and echo.",
                        "next": "b2_a10_e18",
                    },
                    {
                        "text": "The ancestral weight nearly drags you both under; Alia gasps as rival centuries collide in the vault, leaving nosebleeds dark on her collar and ice in her veins.",
                        "next": "b2_a10_e20",
                    },
                    {
                        "text": "Inside the memory-lock you sense a terrible premonition: your sister can hold the Baron back only while your living hand anchors her—never once you walk into sand.",
                        "next": "b2_a10_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e11",
        "title": "Water-Law for the Sightless Naib",
        "prose": (
            "Moisture seals hiss shut behind you at the upper rock-gate of Sietch Tabr, wrapping your skin in the familiar scents of recycled water, spice fiber, and dry cave dust. "
            "Five scarred troop elders block the narrow stone throat, citing the ancient Book of the Desert that gives every blind Fremen directly to Shai-Hulud. "
            "Stilgar stands shoulder-to-shoulder between their drawn crysknives and your dark face, torn raw by loyalty to Usul and reverence for law. "
            "Behind you, Hayt waits silently in the airlock shadow."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Honor the elders' ancient law aloud and prove your vision still reads every blade in the tunnel.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You name the nicked edge on each elder's crysknife and the old battle-scar on his knuckles; stunned silence sweeps the tunnel as the five Fremen sheathe their blades.",
                        "next": "b2_a10_e19",
                    },
                    {
                        "text": "The eldest Fedaykin spits dryly on the cavern rock, declaring that devil-tricks of prophecy violate desert law even worse than clinging to a blind Emperor's robes.",
                        "next": "b2_a10_e20",
                    },
                    {
                        "text": "Stilgar lowers his shoulders in fierce relief, yet Hayt notes softly that displaying supernatural sight only deepens the elders' fear that Usul is no longer human.",
                        "next": "b2_a10_e21",
                    },
                ],
            },
            {
                "text": "Tell Stilgar to hold his blade and accept the desert's sentence the hour your sight truly fails.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your solemn oath binds throne and sietch under one roof of honor; Stilgar touches forehead to fist while even the fiercest elder inclines his hooded head in respect.",
                        "next": "b2_a10_e20",
                    },
                    {
                        "text": "Stilgar's voice cracks with quiet anguish as he begs you never to speak of the deep-desert walk while enemies still circle Sietch Tabr and Chani's unborn child.",
                        "next": "b2_a10_e21",
                    },
                    {
                        "text": "Hearing your promise to surrender to sand sends a strange tremor through Hayt's Mentat breathing, as if that single mortal pledge broke one of his Tleilaxu forecasts.",
                        "next": "b2_a10_e19",
                    },
                ],
            },
            {
                "text": "Have Hayt step forward to challenge the elders' logic as a witness of old Atreides blood-debt.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt reminds the elders cleanly how Duncan Idaho died guarding Paul's water in the southern caves, shaming their faction into opening the moisture seals without bloodshed.",
                        "next": "b2_a10_e21",
                    },
                    {
                        "text": "The elders hiss at the ghola's metallic eyes, roaring that an unclean Tleilaxu corpse has no standing inside Tabr's sacred water-halls to lecture true Fremen.",
                        "next": "b2_a10_e19",
                    },
                    {
                        "text": "Stilgar watches the ghola invoke old Sietch honor with wary dread, realizing the elders were quietly primed by Korba's runners to test your grip on Tabr.",
                        "next": "b2_a10_e20",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read each elder's stillsuit leak and desert rank by scent and airflow alone.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Without invoking prophecy once, you point straight to a loose catchpocket valve and three dry salt-seams, proving Usul's desert mastery outlives his burned eyes utterly.",
                        "next": "b2_a10_e19",
                    },
                    {
                        "text": "Embarrassed before their own Naib, two proud veterans bristle darkly at your correction, retreating down the corridor muttering that imperial arrogance hides behind desert craft.",
                        "next": "b2_a10_e21",
                    },
                    {
                        "text": "Your keen smell catches sweet Arrakeen bath-soap beneath the loudest challenger's robes, exposing him as a soft city water-baron masquerading as an austere cave traditionalist.",
                        "next": "b2_a10_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e12",
        "title": "Tleilaxu Metal Offered on Silk",
        "prose": (
            "Inside the shaded conservatory where rare Caladan ferns struggle against dry Arrakeen air, a Tleilaxu master surgeon unrolls a square of dark oiled silk. "
            "Two bright steel eyes rest in velvet sockets, humming with microscopic piezo-nerves calibrated to graft directly onto scarred optic stalks. "
            "The Master speaks in soothing, oily cadence, promising painless sight in return for quiet flexibility on spice reserves and axolotl research. "
            "Chani stands motionless beside the lattice door, her knuckles white around her stillsuit clasp."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_chani",
        "options": [
            {
                "text": "Refuse the Tleilaxu eyes coldly and order the velvet case removed from House Atreides halls.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani lets out a quiet, fierce breath of relief as you reject flesh-merchants' chains, preserving your desert sovereignty even at the cost of enduring darkness.",
                        "next": "b2_a10_e20",
                    },
                    {
                        "text": "The Tleilaxu surgeon snaps his case closed with silky malice, murmuring that every proud monarch who scorns modest bargains eventually begs for impossible resurrections.",
                        "next": "b2_a10_e21",
                    },
                    {
                        "text": "As the surgeon bows away, you catch the soft chime of two metal spheres shifting heavier than optics should—the case hides listening nodes tuned to your private rooms.",
                        "next": "b2_a10_e22",
                    },
                ],
            },
            {
                "text": "String the Tleilaxu along with technical questions to discover what hidden tether rides inside the optics.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your relentless anatomical queries force the surgeon onto thin ice, revealing the metal optics carry an encoded neural governor capable of blinding the wearer on command.",
                        "next": "b2_a10_e21",
                    },
                    {
                        "text": "Chani interrupts sharply from the doorway, disgusted that you would even barter over unclean metal while Fremen blood still stains the rubble of Otheym's alley.",
                        "next": "b2_a10_e22",
                    },
                    {
                        "text": "During the technical parry, the Master subtly shifts from surgeon's jargon into Scytale's dry theatrical phrasing, showing how closely the conspiracy's inner ring watches this room.",
                        "next": "b2_a10_e20",
                    },
                ],
            },
            {
                "text": "Demand the Master swear before Chani why his masters brought both metal eyes and Hayt to Dune.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Caught off balance by Chani's fierce desert stare and your blunt pairing, the surgeon slips and admits both gifts test how much humanity Muad'Dib will trade.",
                        "next": "b2_a10_e22",
                    },
                    {
                        "text": "The Master spreads pale hands in mock innocence, insisting Tleilaxu artisans merely serve imperial need while insinuating your own court requested contingency spares.",
                        "next": "b2_a10_e20",
                    },
                    {
                        "text": "At the mention of contingency spares, Chani's breath catches beside the fern-bed, sensing for the first time what obscene bargain the Tleilaxu intend to offer over her life.",
                        "next": "b2_a10_e21",
                    },
                ],
            },
            {
                "text": "[VOICE] Lock onto the Master's oily wheeze and compel him to name who commissioned the neural snare.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your blind Voice slices cleanly beneath his practiced poise; the surgeon drops his silk bundle and stammers out Scytale's safe-house coordinates in Arrakeen's spice quarter.",
                        "next": "b2_a10_e20",
                    },
                    {
                        "text": "Tleilaxu mental baffles slam shut inside the Master's skull, leaving him foaming softly on the tiles while giving away nothing beyond a bruised, mocking smile.",
                        "next": "b2_a10_e22",
                    },
                    {
                        "text": "Even broken by the Voice, the surgeon whispers a chilling revelation before passing out: the eyes were never intended for Paul—only as a measure of his refusal.",
                        "next": "b2_a10_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e13",
        "title": "The Hummed Trigger in the Scriptorium",
        "prose": (
            "\"A sleeper carries his assassin's blade folded inside an innocent nursery rhyme.\" "
            "—from the Mentat Inquiry Logs of Hayt. "
            "Inside the cedar-lined archival vault, an Ixian playback spool spins softly, replaying Bijaz's sing-song cadence captured from Otheym's cellar. "
            "Hayt sits rigid with steel eyes closed, letting each rhythmic syllable strike his Tleilaxu nerves while your blind ear tracks every minute flutter in his breathing. "
            "Somewhere between two playful rhymes sleeps a compulsion wired straight into Atreides grief."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Slow the spool to half-speed and isolate the exact consonant cluster that spikes Hayt's pulse.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your blind ear pinpoints a triple sibilant humming beneath Bijaz's laugh; Hayt exhales shakily as Mentat awareness drags the buried Tleilaxu snare into clean daylight.",
                        "next": "b2_a10_e21",
                    },
                    {
                        "text": "Dragging the chime slower only amplifies its hypnotic resonance; Hayt's fingers claw deep grooves into the cedar table before you slam the Ixian stop-bar flat.",
                        "next": "b2_a10_e22",
                    },
                    {
                        "text": "Between Bijaz's warped vowels you catch a subtle sub-audible harmonic tuned specifically to the frequency of weeping, proving the trigger waits for Chani's death.",
                        "next": "b2_a10_e23",
                    },
                ],
            },
            {
                "text": "Smash the Ixian spool against the basalt hearth so Bijaz's voice cannot echo inside the Keep again.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shards of shigawire skitter across the tiles; Hayt unclenches his bruised jaw with quiet gratitude that you trusted his honor over surgical tinkering with his skull.",
                        "next": "b2_a10_e22",
                    },
                    {
                        "text": "Hayt protests grimly from across the cedar table that smashing a mirror never cures the poison inside the reflection—Bijaz himself still carries the living key.",
                        "next": "b2_a10_e23",
                    },
                    {
                        "text": "As the broken spool cools, you smell faint lavender oil baked into the casing, warning that someone in the archive staff already copied the recording twice.",
                        "next": "b2_a10_e21",
                    },
                ],
            },
            {
                "text": "Recite an old Caladan sea-ballad over Bijaz's hum to test whether Duncan's original flesh answers.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "At the second salt-worn stanza, Hayt's metallic eyes sheen with involuntary moisture, proving the dead swordmaster still endures beneath every Tleilaxu lock and wire.",
                        "next": "b2_a10_e23",
                    },
                    {
                        "text": "Hayt recoils sharply from the song, warning in harsh Mentat monotone that feeding nostalgia to a Tleilaxu construct risks shattering his sanity rather than freeing it.",
                        "next": "b2_a10_e21",
                    },
                    {
                        "text": "Mid-verse, Hayt unconsciously taps the exact four-beat drum pattern of your father's guard—yet freezes in terror when he realizes his hand moved without permission.",
                        "next": "b2_a10_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e14",
        "title": "The Crack in the Iron Script",
        "prose": (
            "Cool midnight air slips through high slatted vents into your private sleeping quarters where Chani rests her back against woven Tabr rugs. "
            "She takes your blind fingers and lays them lightly across the swell beneath her ribs, letting you feel the swift double-thrum of life answering your palm. "
            "For one vertiginous heartbeat your locked oracle vision shudders like cracked plaz: you expected a single daughter's fate, yet a second hidden presence presses against the blind border. "
            "Beyond the curtain, Irulan's soft pace halts in the corridor."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Keep your palm gentle on Chani's warmth and refuse to let terror cloud her quiet desert peace.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani covers your hand with her dry, calloused palm, smiling softly in the dark as Usul chooses mortal tenderness over the cold iron ledger of tomorrow.",
                        "next": "b2_a10_e22",
                    },
                    {
                        "text": "Chani feels the slight tremor in your knuckles despite your calm voice, pressing sharply to know why your breath hitched the instant you touched our child.",
                        "next": "b2_a10_e23",
                    },
                    {
                        "text": "Outside the woven curtain, Irulan's footsteps linger two seconds longer than courtesy allows, confirming the Consort now realizes her covert contraceptive herbs have utterly failed.",
                        "next": "b2_a10_e24",
                    },
                ],
            },
            {
                "text": "Confess to Chani that your prescient vision just fractured and no longer owns the birth-hour.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Instead of despairing, Chani laughs low and fiercely in the shadow, declaring that a child who escapes the prophet's trap is already blessed by Shai-Hulud.",
                        "next": "b2_a10_e23",
                    },
                    {
                        "text": "Dread tightens Chani's fingers around your wrist as she realizes that if the oracle breaks in labor, you will stand truly eyeless inside a room of knives.",
                        "next": "b2_a10_e24",
                    },
                    {
                        "text": "Your whispered admission sends a faint rustle across the corridor drapery—Irulan retreats hastily toward the scriptorium, startled to learn Muad'Dib's iron cage has cracked.",
                        "next": "b2_a10_e22",
                    },
                ],
            },
            {
                "text": "Call Princess Irulan inside from the hallway and demand the complete ledger of Chani's diet.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan steps across the threshold pale and cornered, her guarded pride cracking enough to confess the Sisterhood's fear of an uncontrolled Atreides heir.",
                        "next": "b2_a10_e24",
                    },
                    {
                        "text": "Chani flares with quiet fury beside you, refusing to let the Corrino Princess darken her sleeping mat while she carries the desert's child.",
                        "next": "b2_a10_e22",
                    },
                    {
                        "text": "Listening to Irulan's rapid breath beside Chani reveals a shocking undertone: the Princess carries genuine remorse beneath her guilt, ready to turn against Wallach IX.",
                        "next": "b2_a10_e23",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the sharp fault-line in your vision down to the unseen twin heartbeat beneath your palm.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Lightning splits the dark behind your eyes: two pre-born flames answer together, shattering your narrow script into a horizon vast enough to outlive every conspirator's snare.",
                        "next": "b2_a10_e22",
                    },
                    {
                        "text": "Staring straight into the twin glare sears your optic nerves white-hot; you sway back against the pillows while Chani catches your shoulders in urgent alarm.",
                        "next": "b2_a10_e24",
                    },
                    {
                        "text": "Within that split-second flash you see a terrible price waiting beyond the twins' birth: one of them will shoulder the 3,500-year Golden Path you refused to wear.",
                        "next": "b2_a10_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e15",
        "title": "Steps Along the Starless Erg",
        "prose": (
            "Far beyond Arrakeen's concrete water-canals, a dry moonless wind combs low star-dunes into shifting razor crests. "
            "No prescient map reaches clearly through the rising dust-static; only the gritty hiss of blown quartz, the faint cooling glow of hidden basalt outcrops, and the deep subterranean pulse of a distant Maker guide your boots. "
            "Stilgar walks three lengths behind in silent stillsuit readiness, while Chani watches from the rock cairn as you test true desert navigation inside total darkness."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Drop to one knee and measure the cooling thermal draft off hidden rock ridges by cheek alone.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Warm stone-breath brushes your scarred cheekbone from the northeast, guiding you cleanly past a soft dust-sink straight to the wind-sheltered rock lip without a stumble.",
                        "next": "b2_a10_e23",
                    },
                    {
                        "text": "A sudden dust-devil swirls the thermal trail into confusion; Stilgar calls a terse warning from behind as your boot sinks ankle-deep into loose slip-face sand.",
                        "next": "b2_a10_e24",
                    },
                    {
                        "text": "Kneeling close to the cold sand exposes faint moisture crust where none existed ten years ago, showing how swiftly imperial terraforming starves the old erg.",
                        "next": "b2_a10_e17",
                    },
                ],
            },
            {
                "text": "Walk upright through the dust-static on unbroken Fedaykin cadence and let Stilgar follow your lead.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your steady broken-step rhythm carries calm authority across the dark flats, reminding Stilgar of the young Muad'Dib who once led cave troops through Coriolis fury.",
                        "next": "b2_a10_e24",
                    },
                    {
                        "text": "Walking too fast in rising grit draws a sharp hiss from Chani at the cairn—reckless pride in the deep erg wastes water and invites Shai-Hulud early.",
                        "next": "b2_a10_e17",
                    },
                    {
                        "text": "Listening backward to Stilgar's stride, you realize your loyal Naib secretly paces half a step closer than custom allows, bracing to catch you if vision dies.",
                        "next": "b2_a10_e23",
                    },
                ],
            },
            {
                "text": "Halt in the open flat and ask Stilgar honestly whether Arrakis still has room for old Fremen.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Darkness strips court rank between you; Stilgar speaks with aching honesty about green canals turning desert warriors into soft tax-collectors while the wild worms retreat.",
                        "next": "b2_a10_e17",
                    },
                    {
                        "text": "Stilgar answers stiffly that an Emperor does not ask a servant whether the Mahdi's dream of paradise was a mistake—only where the next battle stands.",
                        "next": "b2_a10_e23",
                    },
                    {
                        "text": "As Stilgar speaks of dying dunes, Chani's quiet footstep draws beside yours, sharing the unspoken grief that saving the planet's water may kill the soul of Dune.",
                        "next": "b2_a10_e24",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Attune heel and nostril to ozone, spice-bloom, and worm-sign to chart a blind desert crossing.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The dark erg unfolds like a living body beneath your soles—spice blow, rock-shelf, and Maker course align so cleanly that Stilgar whispers Usul has conquered blindness.",
                        "next": "b2_a10_e23",
                    },
                    {
                        "text": "Stretching desert-sense across leagues of storm-static drains your stillsuit balance hard, leaving dry salt cracking along your lips as Chani hands you the catchtube.",
                        "next": "b2_a10_e17",
                    },
                    {
                        "text": "Far beyond the worm-track your ears pick up low shielded thopters running dark without lights—smugglers and Qizarate renegades ferrying weapons toward Sietch Tabr's perimeter.",
                        "next": "b2_a10_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e16",
        "title": "Mirror of the Mother's Silence",
        "prose": (
            "In the vaulted chamber hung with Caladan kelp-tapestries, Alia breaks the black-wax seal of a long-delayed message capsule sent from Lady Jessica across the Guild foldspace lanes. "
            "She reads the dense Bene Gesserit cipher aloud while your fingertips trace the raised wax crest of the Atreides hawk. "
            "Every measured paragraph carries Jessica's icy warning about pre-born Abomination—and a glaring absence of maternal warmth. "
            "Alia's voice drops tighter with each line, anger and longing colliding beneath her priestly poise."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Defend Jessica's hard warning calmly and remind Alia that Sisterhood fear carries real diagnostic wisdom.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia sets the ridulian strip down with cool, reluctant discipline, acknowledging that even an estranged mother may speak sharp truth about the crowded abyss inside pre-born minds.",
                        "next": "b2_a10_e24",
                    },
                    {
                        "text": "Alia laughs harshly in the dark chamber, accusing you of taking Caladan's side while Jessica hid safely beside ocean waves and left her daughter to rule a religion.",
                        "next": "b2_a10_e17",
                    },
                    {
                        "text": "Studying the phrasing Jessica chose, you hear Reverend Mother Mohiam's rigid syntax bled through the margins—evidence Wallach IX pressures your mother even across light-years.",
                        "next": "b2_a10_e18",
                    },
                ],
            },
            {
                "text": "Break the seal clean in half and declare that House Atreides owes Wallach IX no account of its blood.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia exhales a fierce, grateful breath as the wax snaps, standing taller beside your blind shoulder knowing her brother will never surrender her to Sisterhood judges.",
                        "next": "b2_a10_e17",
                    },
                    {
                        "text": "A quiet tremor in Alia's palm betrays that shattering the dispatch did not erase the dread it named—she still longs for a mother's steady hand on her brow.",
                        "next": "b2_a10_e18",
                    },
                    {
                        "text": "Snapping the wax capsule releases a faint scent of Caladan pine-resin mixed with Bene Gesserit truth-ink, revealing a second hidden micro-note folded inside the liner.",
                        "next": "b2_a10_e24",
                    },
                ],
            },
            {
                "text": "Dictate a frank blind reply inviting Jessica back to Arrakis to see her children's struggle firsthand.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia transcribes your stripped, honest words without adding court ornament, admitting quietly that facing Jessica in flesh would hurt less than fighting her ghost in Other Memory.",
                        "next": "b2_a10_e18",
                    },
                    {
                        "text": "Alia slams the stylus down across the slate, insisting that bringing a Bene Gesserit Reverend Mother back into the Keep will hand the Qizarate priests fresh heresy.",
                        "next": "b2_a10_e24",
                    },
                    {
                        "text": "As you speak your mother's name aloud, Alia's heartbeat briefly matches Jessica's exact resting cadence, showing how deeply ancestral echoes already overwrite her separate self.",
                        "next": "b2_a10_e17",
                    },
                ],
            },
            {
                "text": "[VOICE] Speak through Jessica's exact Bene Gesserit tonal register to shatter the phantom guilt haunting Alia.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your blind mastery weaves maternal cadence without manipulation, untying the barbed knot inside Alia's chest so she weeps cleanly and regains full command of her voice.",
                        "next": "b2_a10_e24",
                    },
                    {
                        "text": "Alia whips back as if struck by fire, roaring in a counter-octave of Voice that cracks a glass oil-vessel and leaves both of you breathless in the dark.",
                        "next": "b2_a10_e18",
                    },
                    {
                        "text": "Matching your mother's harmonic register exposes a secret buried in the dispatch itself—Jessica wrote the cold reprimand as cover to warn you that Mohiam is already en route.",
                        "next": "b2_a10_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e17",
        "title": "Cross-Examination by Heartbeat Alone",
        "prose": (
            "\"Every conspiracy believes darkness hides its servants until it meets a judge who listens to sweat.\" "
            "—from Analysis of History: Muad'Dib by Bronso of Ix. "
            "Inside the windowless interrogation cell beneath the Keep, a captured Qizarate courier linked to Korba's inner circle sits chained to an iron stool. "
            "You extinguish every glowglobe so sighted advantage vanishes equally for captor and prisoner. "
            "Across the stone slab, Hayt opens a rapid Mentat cross-examination while your blind ears measure gulp intervals, salt-tang, and micro-pauses between lies."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Let Hayt build the logical trap silently while you call out each lie solely from breathing shifts.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Blind ear and Mentat logic interlock like desert millstones; within twelve questions the terrified courier collapses, naming Korba's secret accounts and Bijaz's cellar transfer.",
                        "next": "b2_a05_e01",
                    },
                    {
                        "text": "The prisoner clings to Qizarate fanaticism and mocks your burned sockets, forcing Hayt to spend an exhausting hour dismantling rehearsed scripture line by stubborn line.",
                        "next": "b2_a06_e01",
                    },
                    {
                        "text": "When Hayt asks about a Tleilaxu master named Scytale, the prisoner's heartbeat does not spike—instead he glances toward your dark face, hinting Scytale already spoke to Irulan.",
                        "next": "b2_a09_e01",
                    },
                ],
            },
            {
                "text": "Offer the courier clemency under Fremen water-law if he hands over the full conspirator cipher.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Unexpected mercy cracks the courier's braced terror instantly; sobbing in the pitch dark, he recites the entire temple-bazaar smuggling ring and begs for sanctuary from Korba.",
                        "next": "b2_a06_e01",
                    },
                    {
                        "text": "Hayt objects quietly after the cell door shuts that showing leniency to a traitor emboldens Qizarate priests who already whisper that blind Muad'Dib has gone soft.",
                        "next": "b2_a05_e01",
                    },
                    {
                        "text": "In exchange for clemency the courier whispers a rumor far darker than Korba's plot—someone inside the palace gardens bargained with Face Dancers over Chani's bloodline.",
                        "next": "b2_a09_e01",
                    },
                ],
            },
            {
                "text": "Press the courier directly on who financed the Stone Burner smuggling into Otheym's alley.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your ruthless focus pins the prisoner against the basalt wall of truth; he confesses the exact CHOAM barge manifest and Fedaykin deserters who moved the atomic weapon.",
                        "next": "b2_a05_e01",
                    },
                    {
                        "text": "Pushed too hard without an exit, the fanatic bites down on a hidden tooth-spike, dying in rasping silence before Hayt can pry his jaw apart.",
                        "next": "b2_a09_e01",
                    },
                    {
                        "text": "Before collapsing, the courier gasps that the Stone Burner was meant to trigger a Qizarate martyrdom—turning your own Temple plaza into an armed schism.",
                        "next": "b2_a06_e01",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-index the prisoner's micro-pauses with Hayt's timeline to map every silent sponsor behind Korba.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Two Mentat minds operating in total darkness construct an airtight indictment linking Korba, Bijaz, and Reverend Mother Mohiam without needing a single scrap of prescience.",
                        "next": "b2_a05_e01",
                    },
                    {
                        "text": "Driving the cross-examination past endurance fractures the courier's coherence into feverish nonsense, leaving Hayt frowning at the widening gaps inside the Qizarate ledger.",
                        "next": "b2_a06_e01",
                    },
                    {
                        "text": "The deepest contradiction tree points straight out of the dungeon toward the Empress's wing, revealing how Irulan's secret remorse now threatens to split the entire conspiracy open.",
                        "next": "b2_a09_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e18",
        "title": "The Barricade Against the Horde",
        "prose": (
            "Bare stone chills the soles of Alia's feet inside the sealed meditation crypt while thunder from distant sandstorms vibrates down the basalt shafts. "
            "Thousands of ancestral personalities press simultaneously against the thin membrane of her waking ego, and loudest among them rises Baron Harkonnen's velvety coaxing. "
            "She grips your blind hands across the dark circle, begging you not to look away even though you have no eyes left to avert. "
            "Either she builds an inner court tonight, or the swarm claims St. Alia."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Teach Alia to appoint firm ancestral guardians inside her mind rather than trying to silence every ghost.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia builds a disciplined inner assembly anchored by Atreides honor; her breathing deepens into clean sovereignty as the clamoring ghosts subside into orderly, distant witnesses.",
                        "next": "b2_a06_e02",
                    },
                    {
                        "text": "Forming an inner council gives the sharpest voices speaking turns—and Baron Harkonnen immediately tries to out-argue every gentler ancestor until Alia breaks contact gasping.",
                        "next": "b2_a05_e02",
                    },
                    {
                        "text": "Through the ordered barrier Alia catches a startling future whisper: whatever barricade holds today will be tested twice as fiercely by the twin children soon to wake.",
                        "next": "b2_a09_e02",
                    },
                ],
            },
            {
                "text": "Pull Alia sharply out of the crypt and into live council duty so action crowds out the dead.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Thrust back into crisp administrative urgency, Alia locks her robes and steps upward toward the Temple galleries with steady eyes, trading ghost-terror for hard daylight work.",
                        "next": "b2_a05_e02",
                    },
                    {
                        "text": "Dragging her out unfinished leaves a frayed tremor beneath her ribs; she snaps bitterly that you bury every family wound beneath another mountain of imperial paperwork.",
                        "next": "b2_a06_e02",
                    },
                    {
                        "text": "As you climb the dark stairs together, Alia whispers that she felt an unfamiliar male warmth brush her thoughts—a pre-born twin echo answering from Chani's chambers.",
                        "next": "b2_a09_e02",
                    },
                ],
            },
            {
                "text": "Have Alia confront the Harkonnen voice head-on while you guard her pulse from the dark floor.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "With your steady grip anchoring her flesh, Alia stares down the bloated phantom and laughs once in pure desert defiance, starving the Baron of his chief weapon—her dread.",
                        "next": "b2_a09_e02",
                    },
                    {
                        "text": "The Baron's mocking chuckle surges briefly straight through Alia's throat, leaving her shaking with cold sweat and horrified at how familiar his cruelty felt on her tongue.",
                        "next": "b2_a06_e02",
                    },
                    {
                        "text": "During the confrontation the Baron drops one venomous hint about Reverend Mother Mohiam's true breeding bargain, pointing straight toward the interrogation awaiting in the Keep.",
                        "next": "b2_a05_e02",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Walk deep into the pre-born storm beside Alia and bind the ancestral tide under Atreides sovereignty.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Standing back-to-back inside the howling abyss of ten thousand lifetimes, brother and sister forge an iron silence around Alia's core that shuts out Abomination cleanly.",
                        "next": "b2_a06_e02",
                    },
                    {
                        "text": "Holding back centuries of predatory ghosts bleeds both of your stamina dry, leaving Alia slumped weeping against your knees while dark veins throb along your scarred brow.",
                        "next": "b2_a05_e02",
                    },
                    {
                        "text": "Inside the sealed abyss you glimpse why Bene Gesserit mothers fear pre-born children above all else—the same storm now gathers silently around Chani's coming birth.",
                        "next": "b2_a09_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e19",
        "title": "Voice Across the Unlit Nave",
        "prose": (
            "Grit-choked wind shears across the Temple of Alia's power relays, plunging the vast amber nave into sudden, roaring blackness. "
            "Three thousand off-world pilgrims and desert Fedaykin press shoulder to shoulder beneath towering bronze doors, scenting treachery as Qizarate zealots shout that the Mahdi's enemies have struck. "
            "Alia stands beside you on the high rail while Stilgar draws his crysknife at the stairs to hold back a stampede. "
            "Without sight, you feel the rising heat of three thousand panicking throats."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Step bare-handed to the rail and calm the nave in plain Fremen cadence without vocal compulsion.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unforced desert cadence cuts cleanly across the blackout; old Fedaykin echo your sand-shelter commands through the press until pilgrims kneel safely without a drop of spilled blood.",
                        "next": "b2_a06_e03",
                    },
                    {
                        "text": "Without Voice to snap through hysteria, frantic Qizarate bannermen drown out your gentle words, forcing Stilgar's guards to bruise ribs holding the bronze doors shut.",
                        "next": "b2_a05_e03",
                    },
                    {
                        "text": "Listening across the settling crowd, you hear two quiet whispers near the side colonnade coordinating the relay sabotage in slick Tleilaxu cadence before slipping away.",
                        "next": "b2_a09_e03",
                    },
                ],
            },
            {
                "text": "Let Alia address the darkened Temple as Priestess while Stilgar seals the exits to trap the saboteurs.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's blazing soprano commands the unlit cathedral like thunder over dunes; Stilgar's squads lock every archway and haul three Korba saboteurs straight from the relay gallery.",
                        "next": "b2_a05_e03",
                    },
                    {
                        "text": "Alia leans hard into terrifying divine wrath, silencing the riot instantly yet leaving Stilgar grimly unsettled by how hungrily the crowd worshiped her merciless tone.",
                        "next": "b2_a06_e03",
                    },
                    {
                        "text": "While Alia holds the nave spellbound, you realize the blackout lasted exactly ninety seconds—long enough for someone to deliver an unmarked message right to your private quarters.",
                        "next": "b2_a09_e03",
                    },
                ],
            },
            {
                "text": "Order Stilgar to open the desert storm-shutters so natural wind and sand strip away Temple hysteria.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dry dusk grit sweeps through the incense-heavy hall; shocked into plain reality by raw Arrakis air, pilgrims fall hushed while old Fremen salute the living desert.",
                        "next": "b2_a06_e03",
                    },
                    {
                        "text": "Gilded Qizarate prelates shriek as sand scars their velvet tapestries, cursing Stilgar openly for desecrating St. Alia's sanctuary on an eyeless Emperor's whim.",
                        "next": "b2_a05_e03",
                    },
                    {
                        "text": "Through the open shutters the evening breeze brings a sharp smell of ozone and axolotl-tank spice, alerting your blind senses that Scytale now moves openly inside Arrakeen.",
                        "next": "b2_a09_e03",
                    },
                ],
            },
            {
                "text": "[VOICE] Project a single tuned harmonic across the dark vaulted ceiling to arrest three thousand panicked lungs.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "One blind syllable ricochets off the basalt arches in flawless pitch; three thousand hearts drop into reverent hush at once, proving the eyeless Emperor still commands every stone.",
                        "next": "b2_a06_e03",
                    },
                    {
                        "text": "The raw acoustic load tears your throat hoarse with copper taste, and Stilgar catches your swaying elbow as awestruck pilgrims mistake mortal exhaustion for divine trance.",
                        "next": "b2_a05_e03",
                    },
                    {
                        "text": "In the absolute silence after your Voice fades, only one pair of shoes keeps moving calmly near the rear door—someone trained in Bene Gesserit deafness slipping toward Irulan's wing.",
                        "next": "b2_a09_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e20",
        "title": "The Unwritten Margin of Irulan's Chronicle",
        "prose": (
            "Princess Irulan enters your blind study carrying fresh ridulian sheets and a silver stylus, trusting the dark sockets of your face to shield the guilt etched across her brow. "
            "She begins reading a polished chapter on Muad'Dib's statecraft, unaware that Hayt stands silently in the embrasure auditing every tiny pause between her ink-strokes. "
            "Between courteous Corrino phrases you hear the scratch of withheld tears and the tight breathing of a woman trapped between Sisterhood vows and conscience."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Interrupt Irulan's polished chronicle gently and ask what she omitted from the margin about Chani.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The silver stylus clatters onto the basalt desk; stripped of her court armor by quiet truth, Irulan breaks down and confesses the conspiracy's reach with trembling honesty.",
                        "next": "b2_a09_e04",
                    },
                    {
                        "text": "Irulan snaps her ledger shut with icy Corrino pride, warning sharply that a husband who starved his Empress of every touch has no moral license to judge her chronicle.",
                        "next": "b2_a05_e04",
                    },
                    {
                        "text": "Hayt observes softly from the window that Irulan's pulse slowed rather than spiked when you spoke Chani's name—meaning she already decided to protect your children.",
                        "next": "b2_a06_e04",
                    },
                ],
            },
            {
                "text": "Have Hayt lay out the exact Mentat proof of her Wallach IX correspondence without raising your voice.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt's clinical recitation of cipher dates and Navigator couriers leaves Irulan pale and cornered, forcing her to surrender Reverend Mother Mohiam's secret contact protocols.",
                        "next": "b2_a05_e04",
                    },
                    {
                        "text": "Furious at being cross-examined by a Tleilaxu ghola, Irulan sweeps past Hayt toward the door, daring you to arrest the Emperor's legal consort before the Landsraad.",
                        "next": "b2_a06_e04",
                    },
                    {
                        "text": "Confronted with Hayt's proof, Irulan looks straight at his metallic eyes and murmurs a warning: Scytale plans to use your own ghola against you the hour Chani falls.",
                        "next": "b2_a09_e04",
                    },
                ],
            },
            {
                "text": "Dictate a harsh new opening paragraph for her history naming the blindness of prophets and courts alike.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's stylus races across the crystal sheet in hushed awe, recognizing that this stark confession of imperial ruin is the truest page she will ever write.",
                        "next": "b2_a09_e04",
                    },
                    {
                        "text": "Irulan hesitates over the bitter lines, protesting that publishing such self-indictment will ignite open rebellion among Qizarate fanatics and battered Fremen alike.",
                        "next": "b2_a06_e04",
                    },
                    {
                        "text": "As her quill scratches your dark epigraph, Hayt notes a tiny tremor in her wrist—she realizes you are writing your own epitaph before entering Korba's trial.",
                        "next": "b2_a05_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e21",
        "title": "Pulse of the Grandfather Maker",
        "prose": (
            "\"Eyes deceive a rider on the slip-face; only the vibrating bone knows when Shai-Hulud rises.\" "
            "—Fremen Desert Saying of Sietch Tabr. "
            "Kneeling barefoot on a wind-swept dune crest far south of the Shield Wall, you drive a bone thumper cleanly into dry sand without eyes or sight-guides. "
            "Stilgar grips two maker hooks beside you, breath held tight as rhythmic drumbeats travel outward through the deep erg. "
            "Far beneath the hot horizon, a colossal half-kilometer worm answers with the roar of rolling surf while a hidden Guild orbital spy-glint drifts overhead."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Read the approaching bow-wave by knee and ear, leaping onto the Maker's ring-segments blind.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your hooks bite deep beneath a smoking ring-scale on the first leap; Stilgar lets out a wild Fremen war-cry as the blind Emperor turns Shai-Hulud into the wind.",
                        "next": "b2_a06_e05",
                    },
                    {
                        "text": "The charging sand-wave catches your ankle half a beat early, flinging you hard across the slip-face until Stilgar drags you clear of the roaring cinnamon wake.",
                        "next": "b2_a05_e05",
                    },
                    {
                        "text": "Riding the great beast blind confirms a grim ecological shift—the worm swings abruptly away from Arrakeen's damp northern edge, proving the living desert shrinks every season.",
                        "next": "b2_a09_e05",
                    },
                ],
            },
            {
                "text": "Pull the thumper pin before arrival and let the Grandfather Maker pass untouched in reverence.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silence settles back over the dune while Shai-Hulud glides past fifty paces below like an ancient god; Stilgar bows his forehead to sand in hushed understanding.",
                        "next": "b2_a09_e05",
                    },
                    {
                        "text": "Stilgar frowns tightly beside you as the worm retreats, fearing the desert tribes will hear that Muad'Dib called a Maker only to step back from its scales.",
                        "next": "b2_a06_e05",
                    },
                    {
                        "text": "Stopping short in sudden silence reveals a quiet metallic buzz far upwind—a covert Tleilaxu spice-poacher drone shadowing the worm-track to sample wild sandtrout off Arrakis.",
                        "next": "b2_a05_e05",
                    },
                ],
            },
            {
                "text": "Hand the maker hooks to Stilgar and steer the crossing together as blind counselor and sighted Naib.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shoulder to shoulder against flying quartz, you read sand-depth while Stilgar sets the hooks—reclaiming the unbreakable bond of two desert brothers above any throne.",
                        "next": "b2_a06_e05",
                    },
                    {
                        "text": "Stilgar accepts the hooks with aching grief, muttering that a true Fremen Naib cannot lean forever on another man's eyes when desert law demands solitude.",
                        "next": "b2_a09_e05",
                    },
                    {
                        "text": "Mounted high on the roaring worm, Stilgar spots a covert Qizarate caravan crossing the prohibited southern flats, linking Korba's priests straight to illicit Guild spice drops.",
                        "next": "b2_a05_e05",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Ride the roaring cinnamon vortex blind and turn the half-kilometer Maker strictly by pressure and song.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Cinnamon gale lashes your bare cheeks as you lock hooks by roaring air-pressure alone; Stilgar weeps unashamed water-tribute watching the blind legend command Shai-Hulud across open erg.",
                        "next": "b2_a06_e05",
                    },
                    {
                        "text": "The monstrous beast rolls hard against your hooks, wrenching your shoulder near dislocation before brute Weirding balance forces the great ring-plates upright again.",
                        "next": "b2_a05_e05",
                    },
                    {
                        "text": "High on the living worm's back, a flash of future clarity cuts through the wind—someone of your blood will one day merge flesh directly with these sandtrout scales.",
                        "next": "b2_a09_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e22",
        "title": "Prana-Bindu in the Black Corridor",
        "prose": (
            "Midnight hangs breathless in the narrow service gallery linking your quarters to the council wing, where someone quietly pulled every glowglobe crystal from its socket. "
            "No footstep scrapes the basalt, yet your skin reads the sudden warm eddy of a lung exhaling three paces ahead—followed by the whisper-thin click of a Tleilaxu poison needle arming. "
            "Stilgar's patrol lies two heavy doors back, too far to intervene. "
            "Inside absolute blackness, only prana-bindu economy separates sovereign blood from silent assassination."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Drop flat beneath the needle line and sweep the assassin's trailing ankle against the basalt wall.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The poisoned dart kisses empty air above your collarbone while your heel cracks the intruder's shin; Stilgar's patrol bursts in to haul a gasping Face Dancer into chains.",
                        "next": "b2_a05_e06",
                    },
                    {
                        "text": "The killer pivots with supple Tleilaxu joints, slicing your shoulder leather as he vaults away down the maintenance shaft before Stilgar's men can seal the gallery.",
                        "next": "b2_a06_e06",
                    },
                    {
                        "text": "Pinned beneath your knee, the dying Face Dancer laughs wetly, whispering that the real target tonight was never your heart—only proving how quickly the Keep bleeds.",
                        "next": "b2_a09_e06",
                    },
                ],
            },
            {
                "text": "Speak one sharp Bene Gesserit halt-command into the dark to freeze the killer's trigger finger.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Guided solely by the assassin's shallow breath, your tuned command snaps his wrist rigid long enough for you to wrench the dart-tube clean out of his fingers.",
                        "next": "b2_a05_e06",
                    },
                    {
                        "text": "Wax ear-plugs blunt your Voice; only a frantic backward sidestep saves your ribs as the silent dart shatters against the masonry behind you.",
                        "next": "b2_a09_e06",
                    },
                    {
                        "text": "Capturing the intruder alive reveals a Qizarate temple signet sewn inside his lining, confirming Korba's zealous factions now cooperate openly with Tleilaxu killers.",
                        "next": "b2_a06_e06",
                    },
                ],
            },
            {
                "text": "Retreat noiselessly behind the stone rib and lure the killer straight into Stilgar's approaching guard.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Refusing blind heroics pays cleanly: the stalker overreaches into the archway just as Stilgar's Fedaykin swing twin crysknives across his throat and capture his cipher pouch.",
                        "next": "b2_a06_e06",
                    },
                    {
                        "text": "Sensing the trap too soon, the assassin drops an acrid smoke bead and vanishes through the service vent, leaving Stilgar furious that an enemy walked inside your Keep.",
                        "next": "b2_a05_e06",
                    },
                    {
                        "text": "Inspecting the abandoned dart-tube afterward reveals no fatal venom at all—only an inducing drug meant to drag you unconscious into a private audience with Scytale.",
                        "next": "b2_a09_e06",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Explode across three dark paces at prana-bindu velocity to neutralize the killer before he exhales.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Moving like a struck bowstring through total blackness, your bare palm shatters the killer's nerve-plexus in one silent heartbeat, leaving Stilgar staring in hushed awe at the fallen spy.",
                        "next": "b2_a05_e06",
                    },
                    {
                        "text": "Blinding speed slams you both hard into the basalt pillar; you crush the weapon flat yet tear fresh stitches across your ribs as alarms erupt along the corridor.",
                        "next": "b2_a06_e06",
                    },
                    {
                        "text": "Feeling the unconscious killer's morphing skull beneath your fingertips proves he wore the exact facial build of one of Chani's Sietch Tabr attendants—exposing the conspiracy's next infiltration.",
                        "next": "b2_a09_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e23",
        "title": "Two Shadows Behind One Veil",
        "prose": (
            "Before dawn chills the basalt balcony above Arrakeen, your rigid prescient vision hardens like cooling volcanic glass around the approaching hours at Sietch Tabr. "
            "Every word you will speak, every turn of the corridor, lies etched in merciless clarity—except one razor-thin blind rim where Chani's final breath splits into two unseen futures. "
            "Hayt stands beside the parapet watching your scarred face twitch in the cool air, his steel eyes catching the exact instant the prophet confronts the unknown. "
            "Inside the curtained room behind you, Chani stirs lightly in sleep."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_duncan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Welcome the blind rim openly and tell Hayt that freedom begins where the oracle finally goes dark.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt rests a steady hand briefly on the stone balustrade, smiling softly as the blind Emperor finally releases his iron fist from tomorrow's throat.",
                        "next": "b2_a09_e07",
                    },
                    {
                        "text": "Hayt warns soberly that surrendering foresight on the eve of a palace conspiracy invites Scytale and Korba to write the missing ending in Atreides blood.",
                        "next": "b2_a05_e07",
                    },
                    {
                        "text": "Behind the curtain Chani exhales peacefully in her sleep, as if releasing the suffocating weight of prophecy eased the very air inside her lungs.",
                        "next": "b2_a06_e07",
                    },
                ],
            },
            {
                "text": "Cling to the locked vision and order Hayt to seal Sietch Tabr against every outside envoy.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt bows and dispatches Fedaykin runners immediately, locking down airlocks and spice-routes so neither Qizarate priests nor Tleilaxu masters can cross unchecked.",
                        "next": "b2_a05_e07",
                    },
                    {
                        "text": "Hayt reminds you quietly that sealing the fortress never kept a Tleilaxu ghola outside—your deadliest variable already stands two paces from your elbow.",
                        "next": "b2_a09_e07",
                    },
                    {
                        "text": "Your harsh lockdown ripples straight through Arrakeen's bazaars by sunrise, convincing restive Fedaykin and pilgrims alike that civil war now brews inside the Keep.",
                        "next": "b2_a06_e07",
                    },
                ],
            },
            {
                "text": "Step back through the curtains to hold Chani's waking hand rather than stare into empty dawns.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani pulls your dark face against her warm throat without asking what you saw, giving Usul one unscripted morning no conspiracy or priest can ever steal.",
                        "next": "b2_a09_e07",
                    },
                    {
                        "text": "Hayt remains alone on the cold balcony watching orange sun climb over a restless Temple plaza, bearing the sentinel watch you just laid down.",
                        "next": "b2_a06_e07",
                    },
                    {
                        "text": "Holding Chani close reveals her feverish spice-scent sharpening rapidly—the accelerated melange diet has pushed the birth-hour closer than any tribunal schedule allowed.",
                        "next": "b2_a05_e07",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Stare unflinchingly past the shattered rim to measure both futures waiting behind Chani's veil.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Past the breaking glass you behold the blinding fork clearly: your own sight will die completely, yet an infant son's borrowed eyes will steady your blade in the final room.",
                        "next": "b2_a09_e07",
                    },
                    {
                        "text": "Forcing the shattered oracle burns like molten lead across your temples; Hayt catches you before your knees strike basalt, demanding why you keep drinking poison.",
                        "next": "b2_a05_e07",
                    },
                    {
                        "text": "At the furthest edge of the vision you see the Temple schism and desert walk collide, realizing every mercy you spare today shapes who survives to hold Regency.",
                        "next": "b2_a06_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a10_e24",
        "title": "The Threshold Beyond Sight",
        "prose": (
            "Dawn light pours through the arched colonnade at the crossroads of the Keep, warming the scarred bridge of your nose while three converging duties summon you at once. "
            "To the left wait the chained conspirators and the Naibs' tribunal; ahead swells the fractured roar of Alia's Temple plaza; and down the quiet inner stair waits the final reckoning of Irulan, Scytale, and Chani's peril. "
            "Stilgar clasps your forearm in desert iron while Alia stands tall beside you, steadied by the crucible of darkness you just endured together."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Turn first toward the judgment hall with Stilgar to strip Korba and Bijaz bare before the Naibs.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar strikes the basalt flagstones with his crysknife pommel and leads you cleanly into the tribunal, where blind clarity cuts deeper than any sighted magistrate's gaze.",
                        "next": "b2_a05_e08",
                    },
                    {
                        "text": "Alia hesitates at the archway as you turn toward the courtrooms, warning sharply that while you prosecute priests, Scytale's quiet blade draws closer to Sietch Tabr.",
                        "next": "b2_a09_e08",
                    },
                    {
                        "text": "Even as the tribunal doors boom shut behind you, distant chanting from the Temple plaza climbs an octave higher, proving the Qizarate schism will not wait for legal verdicts.",
                        "next": "b2_a06_e08",
                    },
                ],
            },
            {
                "text": "Walk beside Alia straight out onto the Temple plaza to confront the schism tearing Fremen from pilgrims.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Brother and sister step into the blazing Arrakeen glare shoulder to shoulder, confronting fanatics and old Fedaykin alike before the church consumes the desert's soul.",
                        "next": "b2_a06_e08",
                    },
                    {
                        "text": "Stilgar follows reluctantly with drawn blade, muttering that facing ten thousand fevered pilgrims blind puts the entire House Atreides lineage within one fanatic's reach.",
                        "next": "b2_a05_e08",
                    },
                    {
                        "text": "Crossing the bright steps, Alia grips your wrist lightly and whispers that Irulan has sent an urgent secret plea from the gardens—the final bargain can wait no longer.",
                        "next": "b2_a09_e08",
                    },
                ],
            },
            {
                "text": "Descend the quiet stair toward Irulan and the coming birth before the last remembered light fades.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Leaving the roar of courts behind, you enter the intimate labyrinth of conscience, twin destiny, and Tleilaxu temptation armed with every discipline forged inside darkness.",
                        "next": "b2_a09_e08",
                    },
                    {
                        "text": "Stilgar bows deeply as you descend, swearing he and Alia will hold both tribunal and Temple plaza intact until Muad'Dib returns from his private ordeal.",
                        "next": "b2_a06_e08",
                    },
                    {
                        "text": "On the lower landing a runner intercepts you with Mohiam's sealed protest from the prison wing, tying your private confrontation straight back to the conspiracy's judges.",
                        "next": "b2_a05_e08",
                    },
                ],
            },
        ],
    },
]
