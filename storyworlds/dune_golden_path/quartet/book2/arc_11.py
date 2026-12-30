"""Book II (Dune Messiah) · Arc 11: The Birth-Chamber in Sietch Tabr, Chani's Death, Total Blindness & Hayt's Murder Compulsion.

24 bespoke SweepWeave 0.1.9 encounters (b2_a11_e01 .. b2_a11_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b2_a11_e01",
        "title": "The Moisture-Seal Threshold of Tabr",
        "prose": (
            "\"A prophet walks inside a corridor of glass; when the glass shatters, only the naked foot remembers how sharp the desert floor remains.\" "
            "—from the Sayings of Muad'Dib, Recorded by Princess Irulan. "
            "You pass beneath the triple moisture seals of Sietch Tabr on memorized footsteps, blind sockets turning toward the cinnamon-heavy draft of the birthing cave. "
            "Spice-oil lamps hiss against rough sandstone where Harah's midwives move between woven hangings. "
            "Beyond the inner curtain, Chani's ragged breath rides the furnace heat of an accelerated melange labor while Stilgar watches your every stride."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Weirding",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Dismiss the imperial guard at the outer seal and step alone into Chani's birthing alcove.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar salutes with two dry knuckles to his brow and seals the outer hang-cloth, honoring Usul's right to meet family blood-debt without court priests crowding the threshold.",
                        "next": "b2_a11_e09",
                    },
                    {
                        "text": "Stilgar's palm catches your forearm in harsh caution, insisting that Tleilaxu assassins still prowl the southern erg and an eyeless Emperor cannot cross a birth-room unguarded.",
                        "next": "b2_a11_e10",
                    },
                    {
                        "text": "As the Fedaykin withdraw along the stone gallery, a bare foot shifts behind the spice-oil brazier too quietly for any Tabr midwife, exposing an uninvited listener inside the seals.",
                        "next": "b2_a11_e11",
                    },
                ],
            },
            {
                "text": "Order Stilgar to lock every water-gate in Tabr and hold the Qizarate couriers outside the cavern.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar barks crisp hand-signals down the torchlit passage; heavy plasteel baffles groan shut across the rock throat, sealing the birthing sanctuary from Arrakeen's prying priests and guild spies.",
                        "next": "b2_a11_e10",
                    },
                    {
                        "text": "Chani calls hoarsely through the curtains that iron locks smell of Arrakeen's Keep rather than Tabr, chiding you for turning her childbed into a besieged fortress of paranoia.",
                        "next": "b2_a11_e11",
                    },
                    {
                        "text": "Stilgar obeys without question, yet his clipped intake of breath betrays that a dwarf prisoner in a Guild litter was already admitted through the lower service shaft before dawn.",
                        "next": "b2_a11_e09",
                    },
                ],
            },
            {
                "text": "Pause by the hanging rugs and speak softly to Chani so your voice steadies her cadence.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's harsh panting softens into the measured sietch chant of endurance, her fingers reaching blind past the tapestry fringe to curl around your wrist like warm desert stone.",
                        "next": "b2_a11_e11",
                    },
                    {
                        "text": "Harah mutters tartly beneath her breath that sweet whispers cannot cool melange-scorched blood, elbowing past your shoulder with fresh cool-cloths and bitter herb poultices for the pallet.",
                        "next": "b2_a11_e09",
                    },
                    {
                        "text": "Even as your endearment reaches Chani's ear, the timber of her answering sigh breaks a half-beat off your remembered vision, sending a cold needle through your darkened temples.",
                        "next": "b2_a11_e10",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Attune your prana-bindu ear to every footstep, breath, and cloth-whisper inside the sealed rock chamber.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your nerve-sheaths drink the acoustic geometry of the cavern: three midwives, Stilgar's steady pulse, and Chani's racing heart map cleanly in space without a single ray of light.",
                        "next": "b2_a11_e10",
                    },
                    {
                        "text": "Overloading your auditory focus pulls a searing lance across your burned optic nerves, forcing you to brace one palm against the damp rock wall while Stilgar steadies your elbow.",
                        "next": "b2_a11_e09",
                    },
                    {
                        "text": "Beneath the loud rhythm of Chani's labor your prana-bindu hearing isolates two distinct fetal heartbeats and a third cold respiratory cadence belonging to someone wearing a stolen veil.",
                        "next": "b2_a11_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e02",
        "title": "The Midwife's Ledger of Accelerated Blood",
        "prose": (
            "Inside the warm incense of the inner cave, the elder midwife presses damp linen against Chani's brow and recites the clinical wreckage in flat Fremen syllables. "
            "Years of Princess Irulan's secret contraceptives starved Chani's womb until the desert fertility diet drove her melange metabolism into a runaway furnace. "
            "Every heartbeat burns flesh faster than broth or water can mend it. "
            "From the shadowed archway, Irulan's guilt lingers like sour perfume while Chani glares fiercely at anyone who speaks of surrender."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_chani",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Order the midwives to cut all spice infusions immediately and hold Chani on pure catchment water.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The elder healer bows to your swift diagnostic command, pouring out the amber spice-tea and wetting Chani's cracked lips with cool qanat water to slow the metabolic storm.",
                        "next": "b2_a11_e10",
                    },
                    {
                        "text": "Chani knocks the clay cup aside with fierce fevered strength, warning that abrupt spice withdrawal would kill both mother and unborn child before the next contraction crests.",
                        "next": "b2_a11_e11",
                    },
                    {
                        "text": "As the midwife measures fresh water from the brass ewer, you catch the faint almond bite of a Bene Gesserit coagulant someone quietly slipped into the birthing basins.",
                        "next": "b2_a11_e12",
                    },
                ],
            },
            {
                "text": "Swear to Chani that Irulan will answer in blood once the child draws its first breath.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A grim spark flares in the midwives' hushed murmurs, recognizing the old Kanly wrath of House Atreides burning beneath the Emperor's blind composure as Chani exhales slowly.",
                        "next": "b2_a11_e11",
                    },
                    {
                        "text": "Chani tightens her fingers around yours and shakes her head, forbidding you to stain the child's birth-hour with vengeance against a barren princess who already broke herself in shame.",
                        "next": "b2_a11_e12",
                    },
                    {
                        "text": "Your oath hangs bitter in the lamp-smoke because you already know the truth Chani spares you: your own prescient silence let Irulan's poison run to delay this very hour.",
                        "next": "b2_a11_e10",
                    },
                ],
            },
            {
                "text": "Confess plainly that you foresaw this price and chose months of love over a safer void.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's dry lips curve into a fierce, tender smile against your knuckles, answering that a Fremen woman chooses her own water-debt and would walk the same dunes twice.",
                        "next": "b2_a11_e12",
                    },
                    {
                        "text": "A younger midwife gasps behind the curtain, recoiling from an oracle who knowingly let his beloved drink poison just to purchase twelve more seasons of mortal warmth.",
                        "next": "b2_a11_e10",
                    },
                    {
                        "text": "Even while Chani forgives you, a silent shift in the room tells you Irulan stood close enough outside the rugs to hear that her treachery was your chosen clock.",
                        "next": "b2_a11_e11",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-check the pulse cadence, fever curve, and melange saturation to compute how many minutes remain.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold Mentat projection snaps every vital sign into a razor ledger: Chani's heart holds enough reserve to deliver life, then collapses within four minutes unless external intervention arrests bleeding.",
                        "next": "b2_a11_e11",
                    },
                    {
                        "text": "Your detached clinical tally chills the birthing cave; Chani hears the calculating flat tone in your questions and demands Usul back instead of a human thinking machine.",
                        "next": "b2_a11_e10",
                    },
                    {
                        "text": "The metabolic equation refuses to close for a single fetus—the caloric burn is almost double your model, proving your prescient vision omitted a second living heir in the womb.",
                        "next": "b2_a11_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e03",
        "title": "Two Heartbeats Where the Vision Saw One",
        "prose": (
            "You kneel beside the low woven pallet where Chani's hand guides your palm over the taut ridge of her belly. "
            "Every vision you endured since the Stone Burner etched a single daughter into granite—one child, one grief, one narrow corridor out of Arrakeen. "
            "Yet beneath your calloused fingers, flesh stirs with a doubled, uncanny rhythm, and an ancient awareness presses back against your skin like static before a Coriolis storm. "
            "Beside the curtain, Alia freezes as if struck by lightning."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Cling to the locked prescient script and treat the second tremor as an echo of exhaustion.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You force your breathing back onto the iron rail of memory, steadying the midwives with serene imperial certainty even while the inner vision hums like an overstressed wire.",
                        "next": "b2_a11_e11",
                    },
                    {
                        "text": "Alia steps forward with white knuckles, whispering fiercely that your oracle is lying to itself because two conscious minds are already answering her from inside Chani's womb.",
                        "next": "b2_a11_e12",
                    },
                    {
                        "text": "Refusing to name the second pulse buys ten seconds of brittle sight, yet every step you trace across the carpet now drags half a handbreadth off true rock.",
                        "next": "b2_a11_e13",
                    },
                ],
            },
            {
                "text": "Tell Chani aloud that she carries twins, welcoming the unseen miracle that broke your cage.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Wonder breaks across Chani's sweat-slick face as she laughs once through her pain, rejoicing that the desert still holds secrets wild enough to surprise Muad'Dib's iron sight.",
                        "next": "b2_a11_e12",
                    },
                    {
                        "text": "Harah murmurs a frightened charm against twin-omens in a fevered birth, warning that two hungry heirs will drink what little water remains in Chani's fading veins.",
                        "next": "b2_a11_e13",
                    },
                    {
                        "text": "Speaking the unforeseen truth aloud snaps a silent thread behind your brows, and somewhere beyond the alcove a Face Dancer's breath hitches because Tleilaxu plans counted on one hostage.",
                        "next": "b2_a11_e11",
                    },
                ],
            },
            {
                "text": "Beckon Alia to lay her palm beside yours and test whether the unborn are already awake.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's cool fingers meet yours over the taut linen; her sharp gasp confirms twin pre-born minds coiled in spice-saturated wakefulness, both listening intently to every word spoken in Tabr.",
                        "next": "b2_a11_e13",
                    },
                    {
                        "text": "Chani flinches from Alia's cold touch, muttering that the Temple's strange saintly aura brings ancestral ghosts too close to infants who have not yet tasted clean desert air.",
                        "next": "b2_a11_e11",
                    },
                    {
                        "text": "The instant Alia touches the womb, her pulse spikes with a sly unfamiliar cadence—not the twins' fear, but a dead grandfather's voice waking greedily inside her own skull.",
                        "next": "b2_a11_e12",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Reach through shared Atreides blood-memory to greet the unseen consciousness sheltering beside the daughter.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "An astonishing clarity answers across the blood-bridge: an unborn son already old with desert kings greets you without fear, proving why your solitary oracle could never pin him down.",
                        "next": "b2_a11_e12",
                    },
                    {
                        "text": "The ancestral tide slams back through your nerve-roots with blinding force, throwing you onto one knee as a million dead voices roar over Chani's faint, human call for help.",
                        "next": "b2_a11_e11",
                    },
                    {
                        "text": "Through that brief pre-born link you glimpse a chilling flash of silver-green skin and three thousand years of solitude—a path you recoiled from, yet your unborn son already embraces.",
                        "next": "b2_a11_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e04",
        "title": "Alia's Resonance at the Hanging Rugs",
        "prose": (
            "Just beyond the crimson birthing curtain, Saint Alia of the Knife presses her spine against cold Tabr basalt, teeth clenched until her jaw trembles. "
            "Born pre-born herself in the spice-agony of the Water of Life, she cannot shut out the roaring psychic chime radiating from Chani's pallet. "
            "Millennia of dead Reverend Mothers and darker male shadows press against the frail dam of her adolescent ego. "
            "Hayt stands two paces away, his silver Tleilaxu eyes tracking every tremor in her hands."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Anchor Alia with the Bene Gesserit litany against fear until her breathing slows to human cadence.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia catches the familiar cadence of Jessica's discipline and exhales slowly, locking the clamoring inner choir behind iron mental shutters so only your sister stands in the lamplight.",
                        "next": "b2_a11_e12",
                    },
                    {
                        "text": "Alia snaps that the Sisterhood's nursery prayer is too thin for a mind carrying ten thousand dead tongues, brushing your guiding hand away with fierce, wounded pride.",
                        "next": "b2_a11_e13",
                    },
                    {
                        "text": "Even as her shoulders relax, Hayt notes a fleeting baritone inflection under Alia's whispered thanks—a vocal register belonging to no Atreides woman living or dead.",
                        "next": "b2_a11_e14",
                    },
                ],
            },
            {
                "text": "Assign Hayt to stand directly beside Alia and watch her posture for any foreign speech.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt steps smoothly to Alia's shoulder, his calm Zensunni presence grounding her racing pulse while his Mentat eye catalogs every micro-expression for signs of ancestral trespass.",
                        "next": "b2_a11_e13",
                    },
                    {
                        "text": "Alia flushes in sudden fury at being placed under a Tleilaxu ghola's clinical watch, demanding to know whether you trust a flesh-puppet more than your own womb-awakened blood.",
                        "next": "b2_a11_e14",
                    },
                    {
                        "text": "As Hayt steadies Alia's elbow, his steel eyes flicker once toward the shadowed arch behind the oil lamps, betraying that another voice in the corridor is pulling harder at his nerves.",
                        "next": "b2_a11_e12",
                    },
                ],
            },
            {
                "text": "Order Alia away from the birthing chamber to seal the outer temple ward against intruders.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duty steadies Alia where sympathy could not; she draws her crysknife cleanly and strides toward the outer seal, trading inner chaos for the sharp clarity of a perimeter watch.",
                        "next": "b2_a11_e14",
                    },
                    {
                        "text": "Alia refuses to move a single step, protesting that when your oracle fails in the next heartbeats, only she understands what awaits two infants born with open ancestral eyes.",
                        "next": "b2_a11_e12",
                    },
                    {
                        "text": "Sending Alia down the gallery leaves the birthing threshold thinner than you planned, and a soft chime of copper bells down the tunnel tells you Bijaz is already closer than reported.",
                        "next": "b2_a11_e13",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Share the weight of the inner chorus briefly so Alia can wall off the waking shadows.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You open a disciplined Atreides resonance between brother and sister; drawn toward your steadier masculine memory-pole, the screeching phantoms recede and leave Alia weeping in quiet relief.",
                        "next": "b2_a11_e12",
                    },
                    {
                        "text": "The shared channel backfires with sulfurous heat, flooding your own blind mind with Giedi Prime laughter before Alia wrenches back, horrified at what she almost dragged into you.",
                        "next": "b2_a11_e14",
                    },
                    {
                        "text": "In the split-second overlap you recognize the exact silhouette waiting inside Alia's basement memories—Baron Harkonnen patient as a fat spider—while Hayt watches your jaw go stone-hard.",
                        "next": "b2_a11_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e05",
        "title": "Hayt's Metal Eyes in the Lamplight",
        "prose": (
            "Where the main gallery bends into Sietch Tabr's domestic caves, Hayt stands erect in dark Fremen weave, his polished Tleilaxu metal eyes catching the amber wobble of spice lamps. "
            "Neither fully Duncan Idaho nor merely a Bene Tleilax construct, the ghola carries a Mentat dossier of courier times and sealed manifests from Arrakeen. "
            "His voice drops low as you pass: three Qizarate guards were reassigned at dusk, and the singing dwarf Bijaz has vanished from his iron cage in the Keep."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Press Hayt to run a full Mentat probability tree on why Bijaz was moved here.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt folds his hands in crisp Mentat posture and deduces aloud that the Tleilaxu never waste a courier; Bijaz was placed near the birth-chamber specifically to strike at grief.",
                        "next": "b2_a11_e13",
                    },
                    {
                        "text": "Hayt's metal irises narrow with cold irony as he reminds you that an analytical weapon crafted by the Bene Tleilax cannot reliably audit the blind spots carved into his own skull.",
                        "next": "b2_a11_e14",
                    },
                    {
                        "text": "Mid-syllogism, Hayt skips a single rhythmic word and massages his left wrist—proof that even speaking Bijaz's name brushes a buried hypnotic circuit wired beneath his Mentat logic.",
                        "next": "b2_a11_e15",
                    },
                ],
            },
            {
                "text": "Order Hayt to disarm himself now and surrender his blade before entering the family caves.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt unbuckles his baldric without hesitation and lays the sheathed knife across your blind palm, accepting your suspicion with the dry grace of a Zensunni student accepting rain.",
                        "next": "b2_a11_e14",
                    },
                    {
                        "text": "Hayt refuses to drop his guard, pointing out softly that if a Face Dancer already stands inside Tabr's moisture seals, disarming your only Mentat swordsman serves Scytale's blade directly.",
                        "next": "b2_a11_e15",
                    },
                    {
                        "text": "Though Hayt yields his waist-knife politely, your fingertips brush a cold metallic warmth along his forearm sleeve where Tleilaxu reflexes still remember half a dozen unarmed killing strokes.",
                        "next": "b2_a11_e13",
                    },
                ],
            },
            {
                "text": "Speak to the dead Duncan Idaho inside him, reminding Hayt of Caladan's sea-wind and old oaths.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A sharp tremor crosses Hayt's cheekbones at the mention of Caladan's rain; for one startled heartbeat his posture shifts into the easy stance of the boy's swordmaster before stiffening again.",
                        "next": "b2_a11_e15",
                    },
                    {
                        "text": "Hayt answers with crisp, wounded detachment that invoking ghosts is cruel theater, insisting Duncan Idaho died in a rocky cave and only an alien flesh-copy answers your voice.",
                        "next": "b2_a11_e13",
                    },
                    {
                        "text": "Your appeal stirs deep cellular memory, yet it also accelerates the exact emotional tension Scytale engineered—making the ghola's buried conditioning hum like a taut wire waiting for a word.",
                        "next": "b2_a11_e14",
                    },
                ],
            },
            {
                "text": "[MENTAT] Audit the altered guard rosters against Qizarate shift logs to locate the hidden Tleilaxu handler.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pattern-locks click into place across your mental ledger: the missing courier seal matches Lichna's dead-drop rhythm, pinpointing a Face Dancer already stationed within twenty paces of the cradle.",
                        "next": "b2_a11_e13",
                    },
                    {
                        "text": "Running the Mentat deduction while Chani cries out down the hall splits your attention dangerously, drawing a grim rebuke from Hayt that numbers cannot hold a dying wife's hand.",
                        "next": "b2_a11_e14",
                    },
                    {
                        "text": "The discrepancy reveals something worse than a lone infiltrator: Korba's disgraced priesthood signed the transfer slip enabling Bijaz's arrival inside Tabr before Stilgar ever sealed the cavern.",
                        "next": "b2_a11_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e06",
        "title": "The Firstborn Son Named for the Dead",
        "prose": (
            "\"We carry our dead inside our names so the desert cannot erase what water once shaped.\" "
            "—from the Oral History of Sietch Tabr. "
            "With a ragged cry that tears through the spice-heavy stillness, Chani delivers the first child into Harah's waiting cloths. "
            "The midwife's astonished voice cracks—a boy, sturdy and silent, turning deep-set eyes toward your blind face without a newborn's aimless squint. "
            "No vision ever showed this son. "
            "As Stilgar murmurs blessings at the rug-edge, Chani whispers weakly that he must bear your murdered firstborn's name: Leto."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Lift the boy into your arms and proclaim him Leto Atreides before the gathered sietch.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar strikes his crysknife hilt against his breast in fierce traditional acclaim while the newborn's tiny fist closes around your thumb with startling, purposeful Atreides grip.",
                        "next": "b2_a11_e14",
                    },
                    {
                        "text": "Harah warns in a tight whisper that naming a living child after a Sardaukar-slain brother invites the desert's dark symmetry, even as Chani's pale lips insist on the name.",
                        "next": "b2_a11_e15",
                    },
                    {
                        "text": "The moment you speak the name Leto, the last bright corridor of your prescient memory frays into static smoke—your own son has become the fulcrum that shatters the oracle.",
                        "next": "b2_a11_e16",
                    },
                ],
            },
            {
                "text": "Give the infant immediately to Harah and keep both hands locked around Chani's cooling wrists.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani presses her damp forehead to your forearm in fierce gratitude, taking strength from Usul's undivided warmth as the second wave of labor begins tearing through her tired frame.",
                        "next": "b2_a11_e15",
                    },
                    {
                        "text": "Stilgar clears his throat uneasily from the doorway, reminding you that Fremen custom expects the father to test the firstborn's lungs and claim the water-bond before witnesses.",
                        "next": "b2_a11_e16",
                    },
                    {
                        "text": "Handing Leto across the pallet brushes your sleeve against the assistant midwife's wrist—her pulse runs cold, smooth, and wholly un-Fremen beneath the dyed black aba.",
                        "next": "b2_a11_e14",
                    },
                ],
            },
            {
                "text": "Demand that Stilgar clear every outsider except Harah from the birthing alcove before the second birth.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar sweeps the inner hangings clear with ruthless Naib authority, driving hovering attendants back into the main hall so only trusted Tabr water-kin surround Chani's pallet.",
                        "next": "b2_a11_e16",
                    },
                    {
                        "text": "One veiled attendant hesitates near the swaddling basket, pleading that Chani's hemorrhage needs every pair of trained hands, causing precious seconds of friction beside the lamps.",
                        "next": "b2_a11_e14",
                    },
                    {
                        "text": "While Stilgar herds the attendants outward, a dry rhythmic hum rises from the adjoining stone chamber, telling you the enemy outside the curtain already knows an heir was born.",
                        "next": "b2_a11_e15",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Meet infant Leto's silent pre-born gaze across the ancestral gulf to judge what awakened inside him.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A calm, terrible intelligence meets yours without flinching—an entire pharaoh-line of human survival coiled inside newborn bones, already bearing the sorrow you could not bring yourself to accept.",
                        "next": "b2_a11_e14",
                    },
                    {
                        "text": "Reaching into your son's fresh memory-well drags up the agonizing echo of your first slain Leto, buckling your breathing until Stilgar has to catch the infant safely.",
                        "next": "b2_a11_e15",
                    },
                    {
                        "text": "Through that instant of silent contact you realize Leto sees your darkened world clearly through newborn eyes—an eerie bridge neither Bene Gesserit nor Tleilaxu could ever anticipate.",
                        "next": "b2_a11_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e07",
        "title": "Ghanima, Spoil of War",
        "prose": (
            "Before the cave's echoes settle, a final shudder wracks Chani's slender frame and the daughter enters the lamplight with a fierce, ringing wail. "
            "Harah wraps the second infant beside her brother as blood darkens the woven rugs beneath the pallet. "
            "You name the girl Ghanima—Spoil of War, in the ancient desert tongue—while every edge of your memorized prescient map peels away like burnt parchment. "
            "Beside the swaddling basket, Alia's breath catches as two ancient wills settle into the room."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Whisper the traditional Fremen water-blessing over Ghanima so the tribe honors both twins equally.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The midwives echo your desert benediction with wet lashes, sealing Ghanima into Tabr's water-bond while Chani's faint squeeze approves the warrior-name you chose for her daughter.",
                        "next": "b2_a11_e15",
                    },
                    {
                        "text": "Alia murmurs tightly that calling the child a spoil of war sounds too much like the Jihad's blood-reckoning, begging you to speak gentleness while Chani still hears.",
                        "next": "b2_a11_e16",
                    },
                    {
                        "text": "Ghanima's wail cuts off abruptly the instant your blessing ends, leaving an eerie adult stillness in the basket that makes the hardened midwives cross their fingers against demons.",
                        "next": "b2_a11_e09",
                    },
                ],
            },
            {
                "text": "Turn instantly to stem Chani's bleeding yourself, commanding the midwives to bring cautery herbs.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your trained prana-bindu fingers find the arterial pressure points in total ease, slowing the crimson tide long enough for Chani to reclaim one clear, lucid breath beside you.",
                        "next": "b2_a11_e16",
                    },
                    {
                        "text": "Harah gently pulls your stained hands back, weeping openly as she tells Muad'Dib that no blade-craft or nerve-discipline can call water back once the desert claims it.",
                        "next": "b2_a11_e09",
                    },
                    {
                        "text": "While your hands press against the cooling pulse, the glowing afterimage of the chamber suddenly shears off into absolute blackness—the vision has died seconds before Chani does.",
                        "next": "b2_a11_e15",
                    },
                ],
            },
            {
                "text": "Entrust both newborn baskets to Alia immediately and warn her not to look away from them.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Responsibility steels Alia's trembling stance; she gathers the twin baskets against her hips like sacred reliquaries, interposing her crysknife between the infants and every shadowed corner.",
                        "next": "b2_a11_e09",
                    },
                    {
                        "text": "Alia whispers in terror that holding two blazing pre-born souls triples the uproar inside her own mind, begging you not to leave her alone with the ancestral storm.",
                        "next": "b2_a11_e15",
                    },
                    {
                        "text": "As Alia bends over the swaddling wool, a quiet rustle slides behind the opposite curtain—someone wearing a midwife's veil just moved between you and the infants' exit.",
                        "next": "b2_a11_e16",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Map every shifting weight and concealed weapon across the alcove before your oracle sight fails completely.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Muscle memory burns an exact tactile blueprint into your nervous system—door-post, brazier, twin basket, and the unnatural crouched balance of an impostor two strides left of the lamps.",
                        "next": "b2_a11_e16",
                    },
                    {
                        "text": "Jerking into combat readiness jostles the birthing pallet; Chani's weak sigh rebukes your warrior reflex in her dying minute while Alia stares at your clenched fists in dismay.",
                        "next": "b2_a11_e15",
                    },
                    {
                        "text": "Your sharpened tactile sweep registers an unmistakable double-edged Tleilaxu needle concealed inside a midwife's cuff—just as the last luminous shard of your prescience blinks permanently out.",
                        "next": "b2_a11_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e08",
        "title": "The Last Breath of Sihaya",
        "prose": (
            "The clamor of birth recedes into a hush thick with blood, cinnamon, and cooling sweat. "
            "Chani lies weightless against the embroidered Tabr cushions, her desert-blue eyes fixed on your scarred, eyeless face with a tenderness no imperial chronicle will ever understand. "
            "She murmurs your secret sietch name—Usul, strength of the base of the pillar—and begs you not to mourn the spring that bloomed between you in the deep erg. "
            "At the doorway, Hayt bows his head as her fingers slacken."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Give water to the dead openly, letting grief strip away the Emperor until only Usul kneels.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears cut wet tracks across your dust-dry cheeks as Fremen midwives lower their veils in awe—Muad'Dib weeps salt water for his beloved, restoring mortal truth inside a god's tomb.",
                        "next": "b2_a11_e09",
                    },
                    {
                        "text": "Hayt's low voice warns urgently from the curtain that open weeping signals weakness to enemies waiting beyond the archway, yet you cannot force your choked throat into imperial stone.",
                        "next": "b2_a11_e10",
                    },
                    {
                        "text": "As your grief pours out unchecked, the faint nursery hum down the corridor swells louder—your raw sorrow is the exact emotional key Bijaz waited to strike against Hayt.",
                        "next": "b2_a11_e16",
                    },
                ],
            },
            {
                "text": "Lock your grief behind prana-bindu stillness and close Chani's eyes with dry, steady fingers.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Discipline holds your sinews upright while your fingers gently smooth Chani's eyelids shut, denying the waiting conspirators any tremor of panic to exploit inside the darkened cave.",
                        "next": "b2_a11_e10",
                    },
                    {
                        "text": "Harah sobs aloud and calls your tearless face stone-hearted, unable to comprehend how a man can watch Sihaya depart without shedding a single sacred drop for her water-debt.",
                        "next": "b2_a11_e16",
                    },
                    {
                        "text": "Behind your iron calm, Hayt observes your sudden stillness with puzzled metallic eyes—he cannot tell whether you are mastering sorrow or whether your sight just went dark forever.",
                        "next": "b2_a11_e09",
                    },
                ],
            },
            {
                "text": "Call Hayt forward to witness Chani's passing and swear to guard the newborn twins with his life.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt kneels beside the cushions with unexpected reverence, his gloved hand touching the edge of the twins' basket as an old, half-remembered Atreides loyalty flickers beneath his ghola frost.",
                        "next": "b2_a11_e16",
                    },
                    {
                        "text": "Hayt recoils half a pace from the death-pallet, confessing darkly that bringing a Tleilaxu weapon this close to raw bereavement tempts the very trap his makers buried in him.",
                        "next": "b2_a11_e09",
                    },
                    {
                        "text": "Standing directly over Chani's still form floods Hayt's posture with rigid tension—every cellular memory of loss is straining toward a breaking point just as footsteps near the arch.",
                        "next": "b2_a11_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e09",
        "title": "When the Golden Track Snaps",
        "prose": (
            "\"To lose one's eyes is an injury; to lose the vision that replaced them is to fall out of time into naked flesh.\" "
            "—from the Commentary of the Blind Oracle, Collected by Harq al-Ada. "
            "With Chani's final exhalation and the unexpected cry of a male twin, the luminous memory-lattice behind your burned sockets collapses without warning. "
            "No ghost-lamps shimmer in your skull; no prescient footpath marks the floor. "
            "For the first time since the Stone Burner blinded you, absolute, suffocating black seals every horizon while Alia calls your name from somewhere unseen."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Admit aloud to Alia that the vision has ended and you stand wholly blind in the dark.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia catches your hand instantly without flinching, whispering that honesty breaks the oracle's last lie as she guides your shoulder clear of the bronze spice-lamp stand.",
                        "next": "b2_a11_e17",
                    },
                    {
                        "text": "A sharp murmur of dread ripples through the Fremen attendants; desert law demands the blind be given to Shai-Hulud, and your confession strips the miracle from Muad'Dib's brow.",
                        "next": "b2_a11_e18",
                    },
                    {
                        "text": "Your admission carries just past the tapestry fringe, where Bijaz chuckles softly—the conspirators now know the Emperor walks naked without a single thread of foresight left.",
                        "next": "b2_a11_e19",
                    },
                ],
            },
            {
                "text": "Mask the collapse behind imperial posture and stride toward the doorway by remembered room dimensions.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Calculated paces carry you smoothly past the low cushions without a single stumble, preserving the terrifying aura of the seeing blind man before every watcher in the cave.",
                        "next": "b2_a11_e18",
                    },
                    {
                        "text": "Your boot clips an unforeseen brass water-basin set down by a midwife, sending metal ringing loudly across the stone while every head turns toward your sudden rigid freeze.",
                        "next": "b2_a11_e19",
                    },
                    {
                        "text": "Though the Fremen guards remain fooled by your poise, Hayt's Mentat ear catches the tiny compensatory drag of your heel and realizes the oracle has snapped clean in two.",
                        "next": "b2_a11_e17",
                    },
                ],
            },
            {
                "text": "Stand motionless beside Chani's cooling body and let the unmapped silence settle around you.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Strange mercy steals into the black void: for the first time in twelve haunted years, tomorrow is unwritten, and the oppressive machinery of the Jihad releases its iron grip.",
                        "next": "b2_a11_e19",
                    },
                    {
                        "text": "Alia shakes your sleeve in frantic urgency, crying that surrender to darkness while assassins close around the cradle will cost both twins before their first hour finishes.",
                        "next": "b2_a11_e17",
                    },
                    {
                        "text": "In that quiet surrender you hear the soft slide of steel being loosened in the archway—your enemies mistook spiritual release for defeat and stepped into striking range.",
                        "next": "b2_a11_e18",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Force one last spice-burned sweep across the ruined time-horizons to see what severed the line.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "No future corridor returns, yet the jagged edge of the break blazes with meaning: your newborn son's own prescient wake shields this room just as Edric's tank once hid conspirators.",
                        "next": "b2_a11_e18",
                    },
                    {
                        "text": "Straining against dead time-streams floods your skull with blinding white migraines and bitter copper blood at your nostrils, leaving you gasping against Alia's slender shoulder.",
                        "next": "b2_a11_e17",
                    },
                    {
                        "text": "Before the oracle dies completely it flashes one sharp fragment—not your future, but Hayt's uplifted hand poised above your heart while a dwarf sings in the stone arch.",
                        "next": "b2_a11_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e10",
        "title": "Counting Footsteps in Pitch Darkness",
        "prose": (
            "Without the inner script, Sietch Tabr shrinks to odors, drafts, and vibrations climbing through your desert boots. "
            "Warm cinnamon spice drifts from the birthing pallet; stale iron sweat marks Stilgar's Fedaykin near the hangings; dry oil smells of freshly honed steel somewhere to your left. "
            "Naib Stilgar clears his throat in watchful silence, bound by desert custom that refuses to let a blind man rule if his sight truly fails. "
            "Hayt shifts half a stride closer in the gloom."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Command Stilgar to announce every person entering or crossing the alcove by clan name.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar obeys at once, his gruff Naib challenge echoing off the rock ceiling and forcing every attendant to step forward and declare lineage under Fedaykin eyes.",
                        "next": "b2_a11_e18",
                    },
                    {
                        "text": "Stilgar's hesitation lasts one telling heartbeat; demanding a roll call in a familiar cave confirms to the old warrior that Muad'Dib's uncanny sight has faltered at last.",
                        "next": "b2_a11_e19",
                    },
                    {
                        "text": "Three midwives answer swiftly in authentic Tabr dialect, yet a fourth voice beside the water-jars speaks with polished Imperial cadence too smooth for a desert woman.",
                        "next": "b2_a11_e20",
                    },
                ],
            },
            {
                "text": "Ask Hayt to serve as your spoken eyes while keeping your back pressed against solid rock.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt's calm Mentat cadence paints the room in spare angles and distances—cradle three paces right, doorway six ahead—giving your blind stance clean tactical geometry.",
                        "next": "b2_a11_e19",
                    },
                    {
                        "text": "Stilgar bristles loudly at watching a Tleilaxu creature stand inside the Emperor's blind arc, warning that entrusting your shadow to a ghola mocks every Fedaykin vow.",
                        "next": "b2_a11_e20",
                    },
                    {
                        "text": "As Hayt reports the doorway clear, his voice snags abruptly on a sudden high-pitched whistle echoing from the stone arch—the Tleilaxu trigger is already entering the hall.",
                        "next": "b2_a11_e18",
                    },
                ],
            },
            {
                "text": "Invoke the old desert custom aloud, telling Stilgar you know what the bled requires of the blind.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Grief cracks Stilgar's weathered voice as he drops to one knee, swearing that while enemies stand within Tabr's seals he will defend his blind Naib before asking for desert law.",
                        "next": "b2_a11_e20",
                    },
                    {
                        "text": "Stilgar's hand settles somberly upon his crysknife pommel, admitting that even his love for Usul cannot forever bend the ancient law that gives sightless flesh back to Shai-Hulud.",
                        "next": "b2_a11_e18",
                    },
                    {
                        "text": "Speaking of the blind walk unsettles Hayt far more than Stilgar; beneath the ghola's disciplined mask, a raw flash of Duncan's protectiveness collides violently with Tleilaxu obedience.",
                        "next": "b2_a11_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Read floor-tremors, lamp-heat, and air displacement through bare sensory discipline to track every threat.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your soles drink every vibration through the woven rug, pinning Stilgar's heavy boots, Hayt's coiled balance, and the light crouched shuffle of a hidden stranger near the swaddling basket.",
                        "next": "b2_a11_e18",
                    },
                    {
                        "text": "Over-relying on faint stone currents tricks you when a hanging rug billows in the wind-trap draft, making you pivot defensively toward empty linen while Stilgar watches in uneasy pity.",
                        "next": "b2_a11_e19",
                    },
                    {
                        "text": "The micro-tremors reveal a lethal pincer forming in total silence: someone behind the curtains just drew metal while Hayt's stance shifts from guard into a killer's launch.",
                        "next": "b2_a11_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e11",
        "title": "The Water-Shroud and the Silent Crysknife",
        "prose": (
            "Midwives fold clean white desert linen over Chani's slight frame to prepare her body for Sietch Tabr's deathstills, where her water will rejoin the tribal cisterns. "
            "In the corridor beyond, whispers travel faster than lamp-smoke: some Fedaykin swear Muad'Dib saw every step, while others saw his shoulder graze a rock pillar like an unseeing elder. "
            "Stilgar stands rigid between grief and law, hand resting on his crysknife as the chamber's air cools around the dead woman."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Order Chani's body taken swiftly to the deathstills by Tabr law, refusing any imperial mausoleum.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar bows deeply with shining eyes, affirming that returning Chani's moisture to the tribe strips Qizarate idolaters of a shrine and honors the wild woman she always remained.",
                        "next": "b2_a11_e19",
                    },
                    {
                        "text": "An imperial scribe protests from the doorway that the Padishah consort's remains belong in Arrakeen's marble vault, sparking harsh Fremen growls across the hushed birth-chamber.",
                        "next": "b2_a11_e20",
                    },
                    {
                        "text": "Even as the bearers lift the linen shroud, a silky voice from the dark alcove whispers that dead cells need only a single scraped vial to regrow Chani whole in a tank.",
                        "next": "b2_a11_e21",
                    },
                ],
            },
            {
                "text": "Forbid anyone to touch Chani's shroud until every stranger inside Tabr has been stripped and searched.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar nods grimly and signals his veteran Fedaykin to fan along the tapestries, catching a pale-skinned interloper backing quietly toward the twin infants' basket.",
                        "next": "b2_a11_e20",
                    },
                    {
                        "text": "Harah bristles with quiet dignity, reminding you that delaying a dead woman's water-rites to hunt court shadows insults Chani's spirit and stains Sietch Tabr's oldest sanctuary.",
                        "next": "b2_a11_e21",
                    },
                    {
                        "text": "Ordering the sweep pulls Stilgar's blade two strides toward the outer seal—leaving the inner arch wide open for Bijaz to step into earshot of Hayt.",
                        "next": "b2_a11_e19",
                    },
                ],
            },
            {
                "text": "Press Chani's water-rings into Stilgar's palm as a solemn pledge that her twins belong to Tabr.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The silver water-rings clink solemnly into Stilgar's scarred hand; bound by blood and water-law, the Naib swears no Guildsman, priest, or Face Dancer will lay a finger on the heirs.",
                        "next": "b2_a11_e21",
                    },
                    {
                        "text": "Stilgar's fingers close reluctantly over the rings, warning softly that giving him Chani's tribal measure sounds like a farewell from a father already preparing to walk into the sand.",
                        "next": "b2_a11_e19",
                    },
                    {
                        "text": "While metal rings chime in Stilgar's palm, the faint silver clink triggers a strange twitch in Hayt's jawline—a Tleilaxu conditioned response stirring near the threshold.",
                        "next": "b2_a11_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e12",
        "title": "Pre-Born Eyes in the Swaddling Basket",
        "prose": (
            "Alia bends over the woven rush basket where Leto and Ghanima lie wrapped in dark desert wool, and a cold shudder runs straight through her spine. "
            "Neither newborn cries now; instead, two pairs of lucid, ancient eyes track the swinging oil lamps and turn simultaneously toward your scarred sockets. "
            "Chani's spice-saturated womb awakened them before their first breath, pouring millennia of Atreides, Harkonnen, and Fremen memory into infant skulls that have no personal walls to guard them."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_chani",
        "options": [
            {
                "text": "Instruct Alia to speak their own names repeatedly so infant egos form before ancestors crowd in.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia murmurs Leto and Ghanima in a steady, tender rhythm; the newborn boy blinks slowly in calm comprehension, anchoring a fragile boundary around his own breathing flesh.",
                        "next": "b2_a11_e20",
                    },
                    {
                        "text": "Alia laughs bitterly through wet eyes, reminding you that no chant ever spared her from being called Abomination by the Bene Gesserit Sisterhood before she could even walk.",
                        "next": "b2_a11_e21",
                    },
                    {
                        "text": "Repeating the names calms the twins, yet speaking aloud of inner voices rattles Alia's own shield—somewhere deep in her throat, an older, hungrier cadence echoes your syllable.",
                        "next": "b2_a11_e22",
                    },
                ],
            },
            {
                "text": "Warn Alia fiercely to keep Bene Gesserit truthsayers and Qizarate priests far from the cradle.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fierce protectiveness flares through Alia's voice as she vows no Wallach IX witch will ever pronounce her niece and nephew Abomination or harvest Atreides bloodlines again.",
                        "next": "b2_a11_e21",
                    },
                    {
                        "text": "Alia warns sharply that shutting out every outside order leaves the Regency alone against Guild Navigators, Tleilaxu masters, and a desert priesthood already muttering against twins.",
                        "next": "b2_a11_e22",
                    },
                    {
                        "text": "Your stern command draws a quiet chuckle from the shadows beyond the rush basket—not from a Bene Gesserit envoy, but from a Face Dancer already standing inside your guard.",
                        "next": "b2_a11_e20",
                    },
                ],
            },
            {
                "text": "Touch both tiny foreheads in silence, forgiving the universe for leaving them your unfinished burden.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Warm infant skin rests beneath your scarred knuckles, and an unspoken flood of Fremen gentleness passes from Chani's blood into your dark, aching hands without a word spoken.",
                        "next": "b2_a11_e22",
                    },
                    {
                        "text": "Alia pulls your hand gently aside, warning that pity will break the twins' nerve; children born old into a blood-feud need cold iron clarity rather than a father's remorse.",
                        "next": "b2_a11_e20",
                    },
                    {
                        "text": "The moment your thumb leaves Leto's brow, an uncanny flash of lamplight and hanging tapestry blooms inside your blind skull—you briefly see your own outstretched hand through his eyes.",
                        "next": "b2_a11_e21",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Weave a silent ancestral ward around the twins' open minds while testing the link with Leto.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Like an elder sandrider guiding a wild maker, your disciplined Other Memory calms the roaring genetic surf inside the cradle, establishing a clean luminous bridge straight to infant Leto.",
                        "next": "b2_a11_e22",
                    },
                    {
                        "text": "The psychic bridge draws down a roaring gale of ancient kings and blood-hungry shadows, staggering your balance until Alia catches your arm to break the dangerous current.",
                        "next": "b2_a11_e21",
                    },
                    {
                        "text": "Through the quiet opening you hear Leto's wordless awareness locking onto a gleaming needle hidden in a midwife's sleeve—your infant son has already spotted the assassin you cannot see.",
                        "next": "b2_a11_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e13",
        "title": "The Face Dancer Behind the Midwife's Veil",
        "prose": (
            "\"We do not kill gods with cannon; we offer them back the single mortal thing their godhood failed to save.\" "
            "—from the Secret Chronicles of Bene Tleilax. "
            "Beside the swaddling basket, an attendant's voice drops two registers into cultured, silky malice. "
            "You hear the soft wet pop of reshaped facial cartilage as Scytale peels off Lichna's stolen desert features inside your own birthing chamber. "
            "Steel whispers out of a dyed cuff right beside your newborn twins while the Face Dancer bows politely toward your eyeless face and speaks of axolotl tanks."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_chani",
        "options": [
            {
                "text": "Keep your hands open and let Scytale speak so his cadence reveals his exact distance.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every silky syllable bounces off Tabr's rough sandstone ceiling, letting your blind ear triangulate Scytale's throat two paces left of the rush basket and half a stride clear of Leto.",
                        "next": "b2_a11_e21",
                    },
                    {
                        "text": "Scytale laughs softly at your stillness and shifts two silent steps sideways on bare heels, mocking an eyeless Emperor who tries to measure a Face Dancer by echoes alone.",
                        "next": "b2_a11_e22",
                    },
                    {
                        "text": "Drawing out the parley exposes why Scytale did not stab immediately: his blade hovers over the cradle solely to keep you standing still until Bijaz reaches the hall.",
                        "next": "b2_a11_e23",
                    },
                ],
            },
            {
                "text": "Denounce the Tleilaxu bargain as foul flesh-sorcery that would desecrate Chani's desert water.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your fierce sietch scorn rings off the stone walls and stiffens every Fremen nerve in the doorway, stripping Scytale's smooth temptation of any pious illusion before the tribe.",
                        "next": "b2_a11_e22",
                    },
                    {
                        "text": "Scytale lowers his needle-point an inch closer to Ghanima's wool wrap, purring that high-minded water-law sounds noble until a father watches twin throats bleed beside their dead mother.",
                        "next": "b2_a11_e23",
                    },
                    {
                        "text": "Even while you spit refusal, a sudden tremor in your own chest betrays the bitter hunger Scytale read accurately—part of Usul still aches to hear Sihaya laugh again.",
                        "next": "b2_a11_e21",
                    },
                ],
            },
            {
                "text": "Demand to know how Tleilaxu tanks could restore Chani's true memories rather than an empty shell.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pride loosens Scytale's cautious tongue; he boasts that Hayt himself is the living proof-of-concept—one psychological crucible away from shattering ghola amnesia into full cellular rebirth.",
                        "next": "b2_a11_e23",
                    },
                    {
                        "text": "Harah gasps in horror from the pallet-side, accusing you of bargaining with soulless tank-masters over Chani's warm corpse while desert law forbids trafficking with the dead.",
                        "next": "b2_a11_e21",
                    },
                    {
                        "text": "Scytale's gloating confession hands you the deadliest clue in the chamber: the Tleilaxu never meant Hayt's ghola conditioning merely to kill you—they need murder to awaken Duncan first.",
                        "next": "b2_a11_e22",
                    },
                ],
            },
            {
                "text": "[MENTAT] Dissect Scytale's posture, breathing rhythm, and timing to map the entire Tleilaxu trap around Tabr.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your Mentat matrix locks every variable cleanly: Scytale cannot kill the infants without losing his CHOAM ransom, meaning his true lever is forcing you to pause while Bijaz fires Hayt.",
                        "next": "b2_a11_e22",
                    },
                    {
                        "text": "Scytale catches the flat Mentat chill in your questioning and drops all polite veneer, pressing the steel tip flush against the woven rush beside infant Leto's cheek.",
                        "next": "b2_a11_e21",
                    },
                    {
                        "text": "Running the probabilities reveals an astonishing counter-angle: Scytale knows nothing of the twins' pre-born wakefulness and assumes both infants are deaf, blind lumps of bargaining meat.",
                        "next": "b2_a11_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e14",
        "title": "The Price of a Resurrected Beloved",
        "prose": (
            "In the suffocating dark of Sietch Tabr, Scytale unspools the Tleilaxu contract like silk across a knife-edge. "
            "Sign over House Atreides's CHOAM directorships, yield the Lion Throne to a Guild-brokered regency, and depart for the sanctuary planet of Tupile with Irulan's quiet blessing. "
            "In return, Bene Tleilax masters will harvest fresh cells from Chani's cooling flesh before the deathstills claim her—and return Sihaya breathing to your exile bed, awakened through the same secret shock wired into Hayt."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Feign hesitation over the CHOAM shares to buy time for Alia or Stilgar to flank the alcove.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Scytale leans eagerly forward to recite Guild transfer clauses, his greedy focus blinding him to the faint rustle of cloth as Alia creeps along the outer wall.",
                        "next": "b2_a11_e22",
                    },
                    {
                        "text": "Scytale snaps his fingers sharply beside the cradle, mocking your transparent delay and warning that every wasted minute lets Chani's living tissue degrade past cellular recovery.",
                        "next": "b2_a11_e23",
                    },
                    {
                        "text": "Your pretended bargaining chills Irulan's watching shadow outside the rugs; she realizes in horror that even her penitent silence never stopped the conspirators from using her name.",
                        "next": "b2_a11_e24",
                    },
                ],
            },
            {
                "text": "Refuse Tupile outright, declaring that an Atreides never trades his children's birthright for a puppet.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Unbroken imperial pride cracks through the gloom like a thumper in dry sand, robbing Scytale of the broken widower he expected to herd onto a Guild frigate.",
                        "next": "b2_a11_e23",
                    },
                    {
                        "text": "Scytale's voice turns razor-cold as he promises to slice both infants open and still claim your dead wife's cells once your ghola friend finishes carving your ribs.",
                        "next": "b2_a11_e24",
                    },
                    {
                        "text": "Defying the Face Dancer closes the last soft doorway out of history—leaving only blood, the twins' awakening, and the deep erg waiting beyond Sietch Tabr's seals.",
                        "next": "b2_a11_e22",
                    },
                ],
            },
            {
                "text": "Ask quietly what happened to the real Lichna and every Fremen soul Scytale wore on his face.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Naming Otheym's murdered daughter freezes Scytale's theatrical polish for one telling beat, proving the Face Dancer's arrogance still fears desert blood-debt inside Sietch Tabr.",
                        "next": "b2_a11_e24",
                    },
                    {
                        "text": "Scytale chuckles without remorse that Lichna became dust days ago so a blind messiah could finally hear an honest offer without Qizarate priests filtering every syllable.",
                        "next": "b2_a11_e22",
                    },
                    {
                        "text": "Mentioning Lichna draws an audible metallic click from the gallery—Stilgar's Fedaykin just understood that the veiled midwife by the basket is the monster who butchered Otheym's child.",
                        "next": "b2_a11_e23",
                    },
                ],
            },
            {
                "text": "[VOICE] Strike the exact sub-harmonic of Tleilaxu servitude to make Scytale's knife-hand hesitate beside the basket.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Pitch-calibrated Bene Gesserit compulsion slams straight through Scytale's protean nerves; his wrist jerks two inches back from the swaddling wool before his startled tongue can curse.",
                        "next": "b2_a11_e22",
                    },
                    {
                        "text": "Face Dancer physiology bends fluidly around your vocal hook, leaving Scytale grinning wickedly as he informs you that Tleilaxu masters breed servants specifically to resist witch-commands.",
                        "next": "b2_a11_e23",
                    },
                    {
                        "text": "Though Scytale shakes off the Voice within two heartbeats, your harsh command carries straight out to the archway—accelerating Bijaz's hurried footsteps toward Hayt's ear.",
                        "next": "b2_a11_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e15",
        "title": "Alia's Trembling Grip on the Abomination Door",
        "prose": (
            "The twin shock of Chani's death and two awakened pre-born infants rips straight through the fragile masonry of Alia's mind. "
            "Crouched behind the outer tapestry with her crysknife drawn, your sister shakes violently as hundreds of dead voices clamor to seize her throat and solve the ambush for her. "
            "Deep beneath the Reverend Mothers' weeping rises one oily, amused masculine chuckle from Giedi Prime. "
            "Beside her, Hayt grips her trembling wrist, metal eyes fixed on the sudden alien glint in her stare."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Call Alia sharply by her childhood desert name and bind her attention to guarding the doorway.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The intimate memory of Sietch Tabr's childhood dunes cuts cleanly through the inner static; Alia gasps, wipes her damp cheeks, and plants both heels solidly beside the curtain.",
                        "next": "b2_a11_e23",
                    },
                    {
                        "text": "Alia's answer comes half a pitch too deep, snapping that childhood names cannot hold back a storm of ten thousand ancestors when her blind brother is walking into knives.",
                        "next": "b2_a11_e24",
                    },
                    {
                        "text": "Hearing your sister's cracked voice drives a sharp spike of protective anguish through Hayt—bending his Tleilaxu-wired mind toward the exact crisis Bijaz is approaching to exploit.",
                        "next": "b2_a11_e17",
                    },
                ],
            },
            {
                "text": "Tell Hayt to draw Alia away from the twins' psychic broadcast before the swarm breaks her.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt gathers Alia's shuddering shoulders steadily against his chest, guiding her three paces back along the cool stone where the roaring pre-born resonance dulls to a manageable hum.",
                        "next": "b2_a11_e24",
                    },
                    {
                        "text": "Alia wrenches free of Hayt's grip with blade flashing, swearing she will not abandon Chani's newborns to a Face Dancer even if every ghost in her skull devours her alive.",
                        "next": "b2_a11_e17",
                    },
                    {
                        "text": "Moving Hayt back toward the main corridor places his ears directly beside the ventilation arch—where Bijaz's soft whistling suddenly breaks into clear, deadly cadence.",
                        "next": "b2_a11_e23",
                    },
                ],
            },
            {
                "text": "Warn Alia fiercely never to bargain with any inner voice offering tactical cunning or blood-courage.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia shivers at how cleanly you guessed the whispered offer inside her skull, biting her lip hard enough to taste iron as she slams the dark mental vault shut.",
                        "next": "b2_a11_e17",
                    },
                    {
                        "text": "A bitter, alien laugh escapes Alia's teeth before she clamps a hand over her mouth, admitting she no longer knows where her own terror ends and the old voices begin.",
                        "next": "b2_a11_e23",
                    },
                    {
                        "text": "Hayt watches Alia's mouth twitch with cold Mentat alarm, realizing that if your Regency passes to your sister tonight, a hidden predator may eventually sit behind her eyes.",
                        "next": "b2_a11_e24",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Project a stark Atreides memory of Duke Leto's courage directly across Alia's trembling inner wall.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your father's quiet honor sweeps through the shared blood-line like clean Caladan salt air, driving the leering Harkonnen shadow back into the cellar and restoring Alia's fierce clarity.",
                        "next": "b2_a11_e24",
                    },
                    {
                        "text": "The dark weight inside Alia's memory snaps back like oil-slicked claws, leaving your blind temples throbbing with phantom disgust while Hayt steadies your staggering frame.",
                        "next": "b2_a11_e23",
                    },
                    {
                        "text": "Duke Leto's resonant echo does more than steady Alia—it brushes Hayt's shoulder inches away, making the ghola inhale sharply as a forgotten memory of serving the Red Duke surfaces.",
                        "next": "b2_a11_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e16",
        "title": "The Dwarf's Corridor of Echoes",
        "prose": (
            "Down the narrow rock passage connecting Sietch Tabr's cisterns to the birthing caves drifts a singsong hum pitched like a child's copper toy. "
            "Bijaz—the Tleilaxu master-instrument once caged inside Otheym's house—has been smuggled past Tabr's outer ward under forged Qizarate seals. "
            "His bright, mocking voice bounces off basalt walls straight toward Hayt, weaving sly rhymes of death, grief, and obedience designed to trip the hypnotic lock inside the ghola's brain."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Command Hayt to clamp his palms over his ears and retreat out of Bijaz's acoustic range.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt moves with swift swordsman discipline, backing two paces behind the thick wool baffle to muffle the dwarf's creeping rhymes while his jaw locks against rising nausea.",
                        "next": "b2_a11_e17",
                    },
                    {
                        "text": "Hayt shakes his head grimly and holds his ground, warning that deserting your blind flank right now leaves you alone between Bijaz's song and Scytale's hidden knife.",
                        "next": "b2_a11_e18",
                    },
                    {
                        "text": "Even behind thick woven wool, Tabr's curved rock acoustics carry the resonant overtone of Bijaz's hum straight into Hayt's skull—his fingers twitch involuntarily toward his knife-pommel.",
                        "next": "b2_a11_e24",
                    },
                ],
            },
            {
                "text": "Call Bijaz straight into the lamplit doorway so his tricks unfold where every Fedaykin hears them.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bijaz waddles smoothly into the amber glow with mocking bows, forced out of hiding into the open where Stilgar's watching guards can seal the corridor behind his heels.",
                        "next": "b2_a11_e18",
                    },
                    {
                        "text": "Inviting the dwarf inside the chamber horrifies Hayt, whose metal eyes flash in sudden alarm as Bijaz beams wickedly and draws a deep breath to speak the key.",
                        "next": "b2_a11_e24",
                    },
                    {
                        "text": "Stepping into the doorway gives Bijaz an unobstructed line of sight to Chani's shrouded pallet—giving the little man the exact grief-stricken tableau he needs to detonate his phrase.",
                        "next": "b2_a11_e17",
                    },
                ],
            },
            {
                "text": "Shout to Stilgar's perimeter guard to gag the dwarf on sight before he utters another syllable.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Heavy Fedaykin boots pound down the stone throat as warriors lunge toward the singing shadow, rattling Bijaz's smug poise and cutting short his preparatory nursery cadence.",
                        "next": "b2_a11_e24",
                    },
                    {
                        "text": "A sharp chime of scuffling bronze echoes from the passage—one of Korba's bribed ward-clerks stalled Stilgar's men just long enough for Bijaz to duck under the curtain.",
                        "next": "b2_a11_e17",
                    },
                    {
                        "text": "Shouting for violence splits your concentration from the alcove behind you, letting Scytale step noiselessly around the spice-brazier while Bijaz darts straight beneath Hayt's chin.",
                        "next": "b2_a11_e18",
                    },
                ],
            },
            {
                "text": "[MENTAT] Match Bijaz's rising tonal intervals against Hayt's respiration to anticipate the exact trigger syllable.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your Mentat ear decodes the hypnotic ladder three notes early: the key is not a secret Tleilaxu code-word at all, but an ordinary sentence naming Chani's death aloud.",
                        "next": "b2_a11_e17",
                    },
                    {
                        "text": "Tracking the musical intervals splits your guard as the eerie sing-song reverberates off wet stone, hiding how fast Bijaz's tiny slippers closed the last four paces.",
                        "next": "b2_a11_e18",
                    },
                    {
                        "text": "Once you crack the acoustic pattern, a cold certainty hits: Bijaz is not merely triggering a murderer—he is pulling a detonator designed to crack Duncan Idaho out of Hayt's shell.",
                        "next": "b2_a11_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e17",
        "title": "The Phrase That Unlocks the Ghola",
        "prose": (
            "\"A knife does not hate the hand that honed it until the moment it is ordered to cut its own hilt.\" "
            "—from the Zensunni Parables of Hayt the Ghola. "
            "Bijaz pops beneath the woven hanging like a grinning cave-sprite, eyes gleaming at Chani's covered pallet. "
            "Before anyone can choke his throat, the dwarf sings out the plain, devastating Tleilaxu trigger words—'She is gone!'—and snaps his fingers in the cinnamon-scented air. "
            "Beside you, Hayt stiffens with a hideous metallic click behind his breath as programmed compulsion floods every muscle."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Hold your blind stance completely motionless and speak Duncan Idaho's true name into the storm.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your steady, unafraid utterance of Duncan's name hits Hayt like cold Caladan surf; his convulsing shoulders stutter mid-lunge as two conflicting selves slam violently together inside his skull.",
                        "next": "b2_a12_e01",
                    },
                    {
                        "text": "Bijaz cackles in shrill delight that sentimental ghosts only sharpen the knife, while Hayt's hijacked right hand snaps down toward his waist-sheath with terrifying mechanical certainty.",
                        "next": "b2_a12_e02",
                    },
                    {
                        "text": "Calling out Duncan's true name makes Hayt's breath tear out in a ragged human sob—proof that the Tleilaxu's own murder trigger is fracturing their hold faster than Bijaz calculated.",
                        "next": "b2_a12_e03",
                    },
                ],
            },
            {
                "text": "Drop immediately into a low Weirding combat crouch and pivot your blind face toward Hayt's boots.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Years of prana-bindu drill settle your weight cleanly over the balls of your feet, turning blind survival into pure kinetic readiness before the ghola clears leather.",
                        "next": "b2_a12_e02",
                    },
                    {
                        "text": "Your defensive drop tells Hayt's conditioned nerves to treat you as a live combat target rather than a friend, accelerating the smooth Ginaz killing arc aimed at your throat.",
                        "next": "b2_a12_e03",
                    },
                    {
                        "text": "Crouching clears your shoulder from the oil-lamp's glare—and accidentally aligns your skull directly with newborn Leto's wide staring gaze inside the woven rush basket.",
                        "next": "b2_a12_e01",
                    },
                ],
            },
            {
                "text": "Turn your wrath directly on Bijaz and order Alia to cut the dwarf down immediately.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia lunges past the spice-brazier with crysknife singing, driving Bijaz scrambling backward against the rock wall before he can layer a second hypnotic command atop the first.",
                        "next": "b2_a12_e03",
                    },
                    {
                        "text": "Bijaz dances nimbly behind Hayt's rigid shoulder like a monkey behind an iron shield, mocking that no sister's blade can silence a trigger already blazing inside the ghola's veins.",
                        "next": "b2_a12_e01",
                    },
                    {
                        "text": "Sending Alia toward Bijaz opens a sudden unguarded lane beside the rush cradle—forcing you to sense Scytale's crouched intake of breath right beside your newborn children.",
                        "next": "b2_a12_e02",
                    },
                ],
            },
            {
                "text": "[MENTAT] Feed Hayt an immediate Zensunni paradox about killing a master who already chose to die.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your razor Mentat counter-syllogism jams straight into Hayt's analytical cortex; caught between Tleilaxu compulsion and logical absurdity, his sword-arm freezes quivering an inch above the hilt.",
                        "next": "b2_a12_e01",
                    },
                    {
                        "text": "Bijaz claps his small hands gleefully and whistles a sharp discord that shears right across your paradox, snapping Hayt's wrist back into lethal motion toward your blind ribs.",
                        "next": "b2_a12_e02",
                    },
                    {
                        "text": "The intellectual paradox does not calm Hayt—it ignites a roaring memory flash of Caladan's training hall, burning Tleilaxu scar-tissue away from Duncan Idaho's waking consciousness.",
                        "next": "b2_a12_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e18",
        "title": "Steel Drawn in the Darkened Alcove",
        "prose": (
            "The unmistakable rasp of Ginaz-forged steel clearing a leather sheath splits the heavy hush of Sietch Tabr. "
            "Inside your absolute blackness, that whisper of metal is sharper than any shout: Hayt is moving across the carpets with the exact lethal footwork Duncan Idaho once taught you on Caladan. "
            "Every muscle in his frame obeys Bijaz's implanted murder compulsion, yet his breath comes in agonized, tearing gasps. "
            "Beside the hanging rugs, Alia cries out as metal glints through lamp-smoke."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Leave your own crysknife sheathed and spread both palms wide to face the advancing blade.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your defenseless trust tears straight into Hayt's agonized mind; his boots skid half an inch short across the woven wool as Duncan's deepest oath rebels against striking an unarmed boy.",
                        "next": "b2_a12_e02",
                    },
                    {
                        "text": "Alia screams in terror as the silver blade continues creeping toward your sternum, warning that hypnotic conditioning cares nothing for noble gestures once Tleilaxu nerves take hold.",
                        "next": "b2_a12_e03",
                    },
                    {
                        "text": "Standing completely open forces Hayt's hand to tremble violently at chest height—while over his shoulder Scytale misreads your calm as despair and creeps closer to the infants.",
                        "next": "b2_a12_e04",
                    },
                ],
            },
            {
                "text": "Draw your crysknife cleanly and warn Hayt you will break his wrist before letting him finish.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Milky sandworm-tooth whistles free in your right hand; the familiar Fremen challenge steadies Alia's nerve and forces Hayt's advancing footwork into a measured, readable duel angle.",
                        "next": "b2_a12_e03",
                    },
                    {
                        "text": "Meeting steel with steel feeds the exact martial reflex wired into the ghola's body; Hayt's elbow snaps into an automatic Ginaz feint far too fast for blind guesses alone.",
                        "next": "b2_a12_e04",
                    },
                    {
                        "text": "The instant your fingers close around the warm crysknife hilt, a sudden crystalline image of the room snaps behind your blind brows—not your eyes, but infant Leto watching the blade.",
                        "next": "b2_a12_e02",
                    },
                ],
            },
            {
                "text": "Call out the old Ginaz sparring counter-sequence Duncan drilled into your wrists years ago.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Speaking the exact Caladan training numbers shocks Hayt's forearm into an involuntary parry-guard—ancient muscle memory overriding Bijaz's fresh trigger for two priceless heartbeats.",
                        "next": "b2_a12_e04",
                    },
                    {
                        "text": "Hayt groans hoarsely that dead lessons cannot stop a living blade, forcing his wrist downward through sheer Tleilaxu spasm even as tears spill over his gleaming metal eyes.",
                        "next": "b2_a12_e02",
                    },
                    {
                        "text": "Reciting the old sparring drill rattles Alia into stunned realization: the man straining against his own blade is no longer a ghola puppet—Duncan Idaho is breaking through.",
                        "next": "b2_a12_e03",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Slip inside Hayt's blind blade arc by sound alone to lock his striking elbow without drawing blood.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Pure Bene Gesserit speed carries your shoulder cleanly inside the killing radius; your left hand traps Hayt's trembling wrist in mid-air while your palm rests safely over his racing heart.",
                        "next": "b2_a12_e02",
                    },
                    {
                        "text": "Hayt's own Ginaz speed matches your lunge beat for beat—steel slices a burning red ribbon across your sleeve before Alia slams her boot into the side of his knee.",
                        "next": "b2_a12_e03",
                    },
                    {
                        "text": "Locking wrists skin-to-skin jolts a fierce electric tremor straight up Hayt's arm; feeling the scarred calluses of Paul's training grip shatters the last wall holding Duncan's memory down.",
                        "next": "b2_a12_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e19",
        "title": "The Paradox Inside the Metal Eyes",
        "prose": (
            "Three paces away in the hot spice-gloom, Hayt fights an invisible war inside his own cranium. "
            "His silver Tleilaxu eyes gleam wetly as veins bulge along his neck, blade hovering at throat height while every syllable tears out between clenched teeth. "
            "The Mentat inside him sees the monstrous design clearly: Bijaz did not merely command a murder—the Bene Tleilax weaponized Duncan Idaho's deepest loyalty against itself, knowing only unbearable agony can shatter ghola amnesia."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Remind Hayt aloud that Bijaz only wants a marketable awakening, not his freedom or his soul.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Furious Zensunni pride ignites across Hayt's straining features; realizing he is a Tleilaxu laboratory specimen turns his rage straight against the dwarf grinning behind the lamps.",
                        "next": "b2_a12_e03",
                    },
                    {
                        "text": "Bijaz laughs merrily from the doorway that knowing the mechanism never breaks the spring, snapping his fingers once more to wrench Hayt's blade-tip half an inch nearer your throat.",
                        "next": "b2_a12_e04",
                    },
                    {
                        "text": "Exposing the Tleilaxu experiment aloud forces Hayt's Mentat mind into a fatal spiral—he suddenly calculates that to defeat his makers he must either break through to Duncan or die trying.",
                        "next": "b2_a12_e05",
                    },
                ],
            },
            {
                "text": "Tell Hayt softly that Paul Atreides releases him from every oath if he chooses to strike.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet absolution strikes deeper than any parry; Hayt drops to one knee with an agonized roar as the false servant dissolves beneath the fierce devotion of the original swordmaster.",
                        "next": "b2_a12_e04",
                    },
                    {
                        "text": "Hayt snarls through gritted teeth that he will not accept easy martyrdom from a tired Emperor, fighting both your pity and Bijaz's command as sweat rains down his brow.",
                        "next": "b2_a12_e05",
                    },
                    {
                        "text": "Releasing him from service breaks the exact logical contradiction the Tleilaxu counted on—leaving Bijaz staring in sudden panic as Hayt's silver pupils widen with unprogrammed memory.",
                        "next": "b2_a12_e03",
                    },
                ],
            },
            {
                "text": "Challenge Hayt to look past you at the swaddling basket where a Face Dancer threatens Atreides infants.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt's metallic eyes snap sharply left toward the rush cradle; seeing Scytale's needle poised over Paul's helpless children floods his warrior spine with an older, unbreakable instinct.",
                        "next": "b2_a12_e05",
                    },
                    {
                        "text": "Bijaz whistles furiously to yank Hayt's gaze back onto your chest, screaming that the twins belong to the Guild's bargain while his blade belongs only to Paul Muad'Dib.",
                        "next": "b2_a12_e03",
                    },
                    {
                        "text": "Forcing Hayt to see the endangered heirs splits the room's tension wide open—Scytale curses softly and shifts his stance because the ghola's blade just drifted two degrees toward him.",
                        "next": "b2_a12_e04",
                    },
                ],
            },
            {
                "text": "[MENTAT] Drive the contradiction to breaking point by mapping Duncan's death at the Sardaukar barrier onto this room.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Each crisp detail—nineteen Sardaukar dead, an ecological testing station door sealed behind Paul—hammers like a forge-sledge until Hayt cries out and the ghola shell cracks from crown to sole.",
                        "next": "b2_a12_e03",
                    },
                    {
                        "text": "Overloading Hayt's Mentat circuits triggers a violent spasm; his steel slices blindly across the hanging rug inches from your chin before he collapses gasping against the stone pillar.",
                        "next": "b2_a12_e04",
                    },
                    {
                        "text": "Even Bijaz steps back in genuine terror as your cold reconstruction works too well—the waking man staggering upright no longer answers any Tleilaxu master on any world.",
                        "next": "b2_a12_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e20",
        "title": "Bijaz's Bargaining Song Over the Cradle",
        "prose": (
            "Perched beside the fluttering curtains like an iron-toothed courier of doom, Bijaz weaves his high mocking chant over the breathless standoff. "
            "Hayt's knife trembles inches from your ribs; Scytale's needle gleams right beside Leto and Ghanima's tiny throats. "
            "The dwarf giggles that one spoken signature—yielding CHOAM, Empire, and exile to Tupile—will call off both blades and deliver a living ghola of Chani straight from Bene Tleilax tanks before the sand cools."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Mock Bijaz as a broken Guild-parrot whose masters never understood the fire inside a Fremen sietch.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your scorn strips the comic glaze right off Bijaz's painted smile; stung by contempt, the dwarf snaps off-rhythm and momentarily loses his hypnotic grip over Hayt's straining arm.",
                        "next": "b2_a12_e04",
                    },
                    {
                        "text": "Bijaz answers with venomous poise, humming a fresh descending chime that makes Hayt's knuckles whiten around the hilt while Scytale taps his needle lightly against the cradle rim.",
                        "next": "b2_a12_e05",
                    },
                    {
                        "text": "Provoking Bijaz reveals a subtle hierarchy inside the room: the dwarf glances anxiously toward Scytale before speaking, exposing friction between the Tleilaxu master and his Face Dancer.",
                        "next": "b2_a12_e06",
                    },
                ],
            },
            {
                "text": "Ask Bijaz coldly what happens to Hayt once the Tleilaxu prove their ghola-awakening method works.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bijaz's gleeful boast—that awakened gholas will be mass-harvested across every Great House—hits Hayt's ear like boiling oil, burning away his last shreds of passive obedience.",
                        "next": "b2_a12_e05",
                    },
                    {
                        "text": "Bijaz waves a plump hand dismissively and tells you dead men do not audit imperial patents, pressing you to accept Scytale's terms before your infants pay for your stubbornness.",
                        "next": "b2_a12_e06",
                    },
                    {
                        "text": "As Bijaz gloats over future ghola merchandise, Hayt's breathing shifts from ragged struggle into dead-calm Ginaz stillness—the exact silence before a master strikes his own handler.",
                        "next": "b2_a12_e04",
                    },
                ],
            },
            {
                "text": "Whisper softly toward the swaddling basket, trusting the awakened twins to hear your calm refusal.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your serene whisper defies every knife in the cave; inside the rush basket newborn Leto lifts his tiny head in astonishing focus, anchoring an impossible spark of vision behind your dark brow.",
                        "next": "b2_a12_e06",
                    },
                    {
                        "text": "Bijaz bursts into shrill laughter at a blind father babbling to day-old infants, taunting that Chani's bloodline will end on the carpets unless you bow right now.",
                        "next": "b2_a12_e04",
                    },
                    {
                        "text": "Ignoring Bijaz completely breaks the dwarf's theatrical tempo—and in that split second of bruised vanity, Scytale leans forward over the basket right into newborn Leto's clear line of sight.",
                        "next": "b2_a12_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e21",
        "title": "Alia Between the Blade and the Infants",
        "prose": (
            "Alia bursts cleanly through the crimson tapestry with her milky crysknife leveled, hair flying wild across her damp temples. "
            "In one sweeping glance she weighs the impossible geometry of the death-room: Scytale's Face Dancer needle hovering above newborn Leto and Ghanima, Bijaz crowing near the arch, and Hayt's drawn steel shivering inches from your blind chest. "
            "Torn between the man she has begun to love and the helpless heirs she swore to shield, your sister locks eyes with Hayt."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Order Alia to ignore Hayt completely and throw every ounce of speed toward shielding the cradle.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia obeys without blinking, whipping into a low Bene Gesserit guard directly across the cradle path so Scytale must risk losing his knife-hand if he lunges at the twins.",
                        "next": "b2_a12_e05",
                    },
                    {
                        "text": "Alia hesitates half a heartbeat between you and the basket, agonized that leaving you eyeless before Hayt's steel means surrendering her brother to save his children.",
                        "next": "b2_a12_e06",
                    },
                    {
                        "text": "Watching Alia put the twins ahead of her own skin jolts Hayt violently—his metal eyes widen in sudden, searing tenderness that cracks straight through Bijaz's cold programming.",
                        "next": "b2_a12_e07",
                    },
                ],
            },
            {
                "text": "Tell Alia to speak directly to Hayt's heart, using the bond they forged in Arrakeen's temple.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia lowers her point half a handbreadth and calls Hayt's name with raw, human anguish—reaching past Mentat walls straight to the grieving swordsman trapped inside Tleilaxu flesh.",
                        "next": "b2_a12_e06",
                    },
                    {
                        "text": "Bijaz shrieks a mocking parody of Alia's temple sighs, trying to turn her vulnerability into disgust while Hayt's blade shudders dangerously close to your collar.",
                        "next": "b2_a12_e07",
                    },
                    {
                        "text": "Alia's trembling plea opens her own defenses for an instant—and behind her tear-filled eyes you sense an ancient, sly presence watching Hayt with hungry amusement.",
                        "next": "b2_a12_e05",
                    },
                ],
            },
            {
                "text": "Signal Alia to cut the hanging spice-lamps down and plunge the entire chamber into equal darkness.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia slashes the braided suspension cord cleanly; amber oil splatters out in hissing smoke, stripping Scytale of visual advantage while your blind Weirding senses claim the dark.",
                        "next": "b2_a12_e07",
                    },
                    {
                        "text": "Alia refuses to kill the lamps beside infants wrapped in dry desert wool, warning that one spilled wick could turn the birthing chamber into a screaming furnace.",
                        "next": "b2_a12_e05",
                    },
                    {
                        "text": "As the swinging brazier throws wild shadows across basalt rock, Hayt's metallic Tleilaxu lenses flare silver—the ghola sees in near-darkness far better than Scytale expected.",
                        "next": "b2_a12_e06",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Coordinate a silent prana-bindu cross-step with Alia to pin both Scytale and Bijaz in a single breath.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Brother and sister move like two halves of one Desert-trained shadow; your synchronized feint forces Scytale to recoil off-balance while pinning Bijaz cleanly against the stone arch.",
                        "next": "b2_a12_e05",
                    },
                    {
                        "text": "Without eyes to confirm Alia's exact step over the low pallet, your crossed arc nearly clips her hip, forcing both of you to check momentum while Scytale regains his guard.",
                        "next": "b2_a12_e06",
                    },
                    {
                        "text": "The sheer Bene Gesserit artistry of your joint step freezes Hayt mid-strike—the exact Caladan footwork Jessica once taught you snaps Duncan Idaho's living memory wide awake.",
                        "next": "b2_a12_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e22",
        "title": "The Twin Link in the Abyss",
        "prose": (
            "\"My father walked in absolute night until he remembered that blood does not end at the edge of one's skin.\" "
            "—from the Journals of Leto II, Sietch Tabr Fragment. "
            "Pitch blackness wraps your seared sockets while Hayt's labored breath and Scytale's whispered threats close from opposite corners. "
            "Then an impossible flare of warm amber light cuts through the void inside your skull—low-angled, crisp, framed by woven rush walls. "
            "You are looking upward out of the swaddling basket through newborn Leto's eyes, staring straight at Scytale's lifted hand."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_chani",
        "options": [
            {
                "text": "Surrender all resistance and anchor calmly inside infant Leto's clear, living line of sight.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every shadow in the alcove snaps into crystalline relief from cradle-height: Scytale's exposed throat, the tilted brass lamp, and the exact trajectory required for a blind crysknife throw.",
                        "next": "b2_a12_e06",
                    },
                    {
                        "text": "The unfamiliar upside-down perspective lurches through your inner ear with violent vertigo, making your heel slip slightly across the woven rug while Alia gasps in alarm.",
                        "next": "b2_a12_e07",
                    },
                    {
                        "text": "Sharing Leto's gaze reveals a chilling price behind the miracle: your son already perceives you from the outside as a tragic relic stepping willingly off history's stage.",
                        "next": "b2_a12_e08",
                    },
                ],
            },
            {
                "text": "Test the fragile optical bridge by shifting your blind chin to see if Scytale flinches.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "As your scarred sockets track Scytale's silent sidestep inch for inch, raw superstition flashes across the Face Dancer's borrowed features—he thinks Muad'Dib's miracle never truly died.",
                        "next": "b2_a12_e07",
                    },
                    {
                        "text": "Scytale narrows his eyes in sharp suspicion and leans closer over the rush basket to block the lamplight, inadvertently shadowing Leto's view right when you need clarity most.",
                        "next": "b2_a12_e08",
                    },
                    {
                        "text": "Watching Scytale recoil through newborn eyes lets you catch something else in the room's edge—Alia staring at you in awe because she felt the psychic bridge arc past her.",
                        "next": "b2_a12_e06",
                    },
                ],
            },
            {
                "text": "Pull back gently from your son's mind lest your adult grief bruise his fragile first hour.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even as you withdraw with tender restraint, Leto's quiet pre-born awareness lingers at the margin like a steady beacon—proving Chani's son is already far stronger than mortal pity.",
                        "next": "b2_a12_e08",
                    },
                    {
                        "text": "Dropping the link plunges you straight back into suffocating velvet dark just as Scytale shifts his needle, leaving Alia shouting frantic distances across the smoke.",
                        "next": "b2_a12_e06",
                    },
                    {
                        "text": "Letting go teaches you an eerie lesson: you did not initiate the optical bridge at all—newborn Leto reached out voluntarily to put a weapon back into his blind father's hand.",
                        "next": "b2_a12_e07",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Synchronize both twins' awakened awareness with your crysknife hand to lock Scytale's exact center of mass.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Two pre-born vantage points merge into stereoscopic perfection inside your skull; Scytale's smug smile freezes in pure amber clarity down to the exact pulse beating beneath his collarbone.",
                        "next": "b2_a12_e06",
                    },
                    {
                        "text": "Pulling both newborn minds together briefly opens a roaring ancestral torrent that makes Ghanima wail aloud, shaking Scytale's poise while jarring your own blind balance.",
                        "next": "b2_a12_e07",
                    },
                    {
                        "text": "Locked inside that blazing three-way focus, you glimpse not only Scytale's imminent death but the vast worm-shadow waiting centuries ahead for the boy lending you his eyes.",
                        "next": "b2_a12_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e23",
        "title": "Crucible of the Dead Swordmaster",
        "prose": (
            "The air inside Sietch Tabr turns tight as a drawn bowstring. "
            "Sweat streams past Hayt's gleaming Tleilaxu sockets as his blade arcs forward under Bijaz's remorseless compulsion—yet every millimeter costs the ghola sheer physical agony. "
            "Inside his skull, two irreconcilable truths collide like tectonic plates: the Bene Tleilax imperative to slay Paul Muad'Dib, and the buried, howling memory of Duncan Idaho dying gladly on an Arrakis corridor floor to save that same boy."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Step forward half a pace into the blade's path and whisper, 'Welcome back, Duncan.'",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A shattering cry rips from Hayt's chest as the blade jerks sharply skyward, trembling inches past your brow while Duncan Idaho's living soul floods violently back into his bones.",
                        "next": "b2_a12_e07",
                    },
                    {
                        "text": "The sheer forward momentum carries steel hard against your stillsuit shoulder, slicing cloth and drawing warm blood before Hayt wrenches his own arm sideways with a strangled sob.",
                        "next": "b2_a12_e08",
                    },
                    {
                        "text": "Hearing you greet Duncan breaks Bijaz's grin into wide-eyed dread—the dwarf suddenly realizes the Tleilaxu awakening succeeded without leaving a single leash intact.",
                        "next": "b2_a12_e01",
                    },
                ],
            },
            {
                "text": "Pivot sharply sideways with desert footwork to let the compelled thrust spend itself against empty air.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your hip rotates cleanly along the old Tabr knife-dance line; Hayt's steel cuts harmless lamp-smoke while the sudden void shocks his over-wound sinews into a staggering halt.",
                        "next": "b2_a12_e08",
                    },
                    {
                        "text": "Slipping sideways concedes the direct line between Scytale and the outer curtain, drawing a sharp warning hiss from Alia as the Face Dancer shifts toward the rush cradle.",
                        "next": "b2_a12_e01",
                    },
                    {
                        "text": "Missing his target by a finger-width gives Hayt's straining Mentat brain the one breathless second it needed—his shoulders drop into Duncan's effortless swordmaster stance.",
                        "next": "b2_a12_e07",
                    },
                ],
            },
            {
                "text": "Command Hayt in stern Duke's authority to turn his steel upon the dwarf who dares command an Atreides.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The old feudal ring of House Atreides overrides every whisper from Bene Tleilax; Hayt pivots on one heel with blazing fury, leveling his blade straight at Bijaz's trembling throat.",
                        "next": "b2_a12_e01",
                    },
                    {
                        "text": "Bijaz squeals a rapid counter-rhyme that locks Hayt's knees for a cruel heartbeat, proving raw command alone cannot finish what only Duncan's own heart can shatter.",
                        "next": "b2_a12_e07",
                    },
                    {
                        "text": "Using your father's aristocratic tone wakes Duncan cleanly, yet a fleeting shadow crosses his reborn face—he remembers the gentle boy of Caladan now wearing a terrible Emperor's voice.",
                        "next": "b2_a12_e08",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Catch the flat of Hayt's descending blade between both scarred palms and hold him until memory breaks through.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Prana-bindu timing clamps both palms across the speeding flat of Ginaz steel; locked iron-to-flesh with your blind gaze, Hayt trembles once and whispers 'My young lord' in Duncan's true voice.",
                        "next": "b2_a12_e07",
                    },
                    {
                        "text": "The razor edge bites deeply across your left heel-palm before your grip locks solid, staining the blade with Atreides blood as Alia screams and lunges between you both.",
                        "next": "b2_a12_e08",
                    },
                    {
                        "text": "Watching a blind man trap a Ginaz thrust bare-handed shatters Scytale's calm across the room—his Face Dancer mask ripples involuntarily right as Leto's gaze sharpens your aim.",
                        "next": "b2_a12_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a11_e24",
        "title": "Edge of the Unwritten Moment",
        "prose": (
            "Everything inside Sietch Tabr hangs suspended on the width of a single breath. "
            "Chani lies still beneath white linen; the pre-born twins watch from woven rush with ancient, calm eyes; Scytale's blade hovers beside their blanket while Bijaz lifts one smug finger to seal the trap. "
            "Across from you, hot human tears spill suddenly over Hayt's silver Tleilaxu eyes as the ghola's grip shifts from assassin back to Atreides swordmaster—and for the first time in twelve years, no oracle owns the next heartbeat."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Trust Duncan's awakening completely and turn your blind crysknife arm straight toward Scytale's stance.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan exhales a fierce laugh of recognition and sweeps his blade cleanly toward Bijaz, leaving your balanced crysknife aligned with infant Leto's bright sight straight at Scytale's brow.",
                        "next": "b2_a12_e01",
                    },
                    {
                        "text": "Alia gasps as you pivot your exposed back toward the trembling ghola, praying with white knuckles that Duncan's reborn memory holds firm through the bloody second ahead.",
                        "next": "b2_a12_e02",
                    },
                    {
                        "text": "Turning away from Hayt without hesitation proves something deeper than courage—in the black ruin of your vision, you have finally chosen faith over prescient certainty.",
                        "next": "b2_a12_e08",
                    },
                ],
            },
            {
                "text": "Hold your ground beside Alia and speak the old Atreides battle-call to rally Tabr's hearth.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your ringing cry welds Alia's crysknife, Duncan's waking blade, and Stilgar's charging Fedaykin into one unstoppable household tide closing around the stunned Tleilaxu conspirators.",
                        "next": "b2_a12_e02",
                    },
                    {
                        "text": "Scytale snarls and draws his poisoned needle tightly across the swaddling wool, screaming that one forward step from your household will cost both infants before any blade lands.",
                        "next": "b2_a12_e08",
                    },
                    {
                        "text": "Even as the household answers your call, a bitter stillness settles inside your ribs: winning this chamber will save the twins, yet Chani's death already sealed your walk into the deep erg.",
                        "next": "b2_a12_e01",
                    },
                ],
            },
            {
                "text": "Draw one slow breath of spice-dark air and welcome the freedom of an unmapped future.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Twelve years of iron prescience fall away like shedding crust; weightless and deadly as a young Fremen warrior again, you feel Duncan lock eyes with Alia and move into the breach.",
                        "next": "b2_a12_e08",
                    },
                    {
                        "text": "Alia catches the serene finality in your sigh and cries out silently against what comes after—knowing that a Paul Muad'Dib freed from his oracle will not linger on the Lion Throne.",
                        "next": "b2_a12_e01",
                    },
                    {
                        "text": "Standing wholly free inside the dark, you sense newborn Leto quietly taking up the burden you just laid down—two eyes open in the rush cradle where yours have forever closed.",
                        "next": "b2_a12_e02",
                    },
                ],
            },
        ],
    },
]
