#!/usr/bin/env python3
"""Dune Messiah · Book II of The Golden Path (10,205–10,207 AG) — Arc 06.

24 bespoke SweepWeave 0.1.9 encounters (b2_a06_e01 .. b2_a06_e24):
Schism across the Temple Plaza of Alia, off-world Qizarate pilgrims clashing with
old desert Fedaykin, water-barons abandoning stillsuits, and Stilgar grieving the
erosion of Fremen honor.
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    # ------------------------------------------------------------------
    # TIER 1 (e01..e08): Pilgrims, Water-Barons & Alia's Temple Plaza
    # ------------------------------------------------------------------
    {
        "id": "b2_a06_e01",
        "title": "The Bare-Faced Procession at Alia's Steps",
        "prose": (
            "\"When religion and politics travel in the same cart, the riders believe nothing can stand in their way.\" "
            "— Princess Irulan, Chronicle of the Qizarate. Beneath the two-kilometer shadow of Alia's basalt Temple, "
            "off-world pilgrims in gold-stitched robes splash chilled canal water from brass bowls onto baking flagstones. "
            "Scarred Fedaykin veterans hiss behind sealed nose-plugs along the parapet while Alia leans from the obsidian "
            "balcony and Stilgar's knuckles whiten over his hidden crysknife."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Order the pilgrims' water-bowls confiscated and drained directly into Arrakeen's public emergency cisterns.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar's desert marshals move through the startled choir with calm efficiency, tipping every "
                            "gilded basin into sealed literjons. Old Fedaykin tap their chests in fierce gratitude as "
                            "water-discipline briefly reclaims the plaza's scorching stone."
                        ),
                        "next": "b2_a06_e09",
                    },
                    {
                        "text": (
                            "Alia stiffens beside the balustrade, reminding you sharply that off-world donors paid for "
                            "that moisture in CHOAM silver. Pilgrim elders wail against desert barbarism while Qizarate "
                            "preachers turn your thrift into proof of imperial austerity."
                        ),
                        "next": "b2_a06_e10",
                    },
                    {
                        "text": (
                            "Before sunset, sly temple clerks bottle the confiscated cistern-drip as 'Water Touched by "
                            "Muad'Dib's Rebuke,' selling thimblefuls for twice the original coin. Even your sternest "
                            "Fremen decree feeds the very relic-market you despised."
                        ),
                        "next": "b2_a06_e11",
                    },
                ],
            },
            {
                "text": "Permit the Qizarate water-blessing to proceed so off-world provinces remain loyal to Alia's Temple.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia raises both palms to the roaring multitude, her silver collar catching the white Arrakis "
                            "noon. Pilgrim banners dip in ecstatic submission, confirming to distant planetary governors "
                            "that the Throne still sanctifies their tributary faith."
                        ),
                        "next": "b2_a06_e10",
                    },
                    {
                        "text": (
                            "Stilgar turns his weathered face away from the steaming flagstones, jaw locked until a tendon "
                            "ticks beneath his beard. Three grizzled Fedaykin break rank along the colonnade, spitting "
                            "once into the dry gutter before disappearing."
                        ),
                        "next": "b2_a06_e11",
                    },
                    {
                        "text": (
                            "Through locked prescient memory you sense Alia's pulse quickening—not from pious triumph, "
                            "but from the intoxicating roar of ten thousand throats obeying her hand. Your concession "
                            "strengthened her congregation while hollowing out her solitude."
                        ),
                        "next": "b2_a06_e09",
                    },
                ],
            },
            {
                "text": "Summon both the chief pilgrim deacon and a Fedaykin troop-leader to share one dry canteen publicly.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The deacon coughs on warm recycled water while the veteran steadies his trembling elbow. "
                            "Silence ripples across the plaza as pilgrims witness an older, harsher covenant beneath "
                            "the gilded pageantry of the Temple."
                        ),
                        "next": "b2_a06_e11",
                    },
                    {
                        "text": (
                            "Neither faction appreciates theatrical compromise. The deacon mutters of humiliating dirt "
                            "before off-world nobles, while the veteran wipes his mouthpiece afterward with ostentatious "
                            "disgust, leaving Alia smirking at your brittle diplomacy."
                        ),
                        "next": "b2_a06_e09",
                    },
                    {
                        "text": (
                            "Later, Stilgar admits the gesture calmed the plaza yet warns you what the crowd truly "
                            "saw: an eyeless Emperor staging parables instead of ruling by water-right, leaving every "
                            "sect free to invent its own meaning."
                        ),
                        "next": "b2_a06_e10",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch a cold Bene Gesserit command across the plaza ordering every pilgrim to seal their robes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your modulated bass cuts through hymn and brass alike, striking primal nerve centers across "
                            "the square. Hundreds of bare-faced zealots fumble instantly for desert hoods and catch-seals, "
                            "leaving Stilgar stunned by the terrible hush."
                        ),
                        "next": "b2_a06_e09",
                    },
                    {
                        "text": (
                            "Alia answers your resonance with an overlapping harmonic of her own, softening your harsh "
                            "compulsion into maternal benediction. The pilgrims kneel confused between two royal Voices, "
                            "revealing the fracture inside House Atreides itself."
                        ),
                        "next": "b2_a06_e11",
                    },
                    {
                        "text": (
                            "Compulsion wins instant stillness, yet you taste bitter copper on your tongue: men forced "
                            "into stillsuits by vocal dominance do not learn desert honor. Beneath their sealed hoods, "
                            "they now worship your voice as sorcery."
                        ),
                        "next": "b2_a06_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e02",
        "title": "Stillsuits Discarded in the Spice Bazaar",
        "prose": (
            "Beneath the shaded arches west of the Great Keep, cinnamon-sweet melange dust mingles with imported "
            "Caladan rosewater. Sons of newly enriched Fremen water-barons toss grey catchpocket stillsuits into "
            "a merchant's scrap-cart, laughing as tailors drape their bare shoulders in unsealed azure silk. "
            "Chani stops beside a heap of slashed nose-tubes and cracked heel-pumps, her blue-within-blue gaze "
            "hardening into desert flint while Stilgar waits silently for your judgment."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Declare every discarded stillsuit forfeit to Sietch Tabr's armory and fine the silk-tailors heavily.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani lifts an intact desert hood from the cart and hands it to a young guard, her chin "
                            "rising with fierce Tabr pride. The embarrassed water-heirs back away under the quiet "
                            "scorn of scarred veterans."
                        ),
                        "next": "b2_a06_e10",
                    },
                    {
                        "text": (
                            "One silk-draped youth sneers that the southern qanats already hold enough water to drown "
                            "ten tribes, asking why conquerors must dress like scavengers. Stilgar nearly draws steel "
                            "before Chani catches his wrist."
                        ),
                        "next": "b2_a06_e11",
                    },
                    {
                        "text": (
                            "That night the bazaar's tailors simply raise prices and sew hidden golden linings inside "
                            "ornamental stillsuits that leak every drop of sweat. Your edict preserved the uniform "
                            "of the desert while emptying its discipline."
                        ),
                        "next": "b2_a06_e12",
                    },
                ],
            },
            {
                "text": "Tell Chani that greening Arrakis inevitably softens city-born tribes and leave the merchants undisturbed.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The bazaar exhales as your retinue moves past, merchants bowing deeply toward your eyeless "
                            "profile. Even Stilgar concedes grimly that Liet-Kynes promised open water someday, though "
                            "nobody imagined it would smell of perfume."
                        ),
                        "next": "b2_a06_e11",
                    },
                    {
                        "text": (
                            "Chani walks three paces ahead of you, shoulders rigid beneath her worn catchpockets. She "
                            "whispers bitterly that your Empire bought green gardens with the spine of her people, "
                            "and you barely flinch at the cost."
                        ),
                        "next": "b2_a06_e12",
                    },
                    {
                        "text": (
                            "Watching the heirs swagger away in shimmering azure, you recognize an older prophecy closing "
                            "its jaws: comfort breeds amnesia faster than any Harkonnen raid ever could, preparing "
                            "Arrakis for parasites disguised as priests."
                        ),
                        "next": "b2_a06_e10",
                    },
                ],
            },
            {
                "text": "Draft the silk-clad youths into a three-day open-erg patrol under Stilgar's driest veterans.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar's rare, wolfish grin splits his grey beard as he claps a hand onto the loudest "
                            "heir's perfumed collarbone. Chani approves silently, knowing seventy hours beyond the "
                            "Shield Wall teaches truths no edict can preach."
                        ),
                        "next": "b2_a06_e12",
                    },
                    {
                        "text": (
                            "Within the hour, four water-barons petition Alia's Temple claiming you are punishing loyal "
                            "taxpayers with archaic blood-hazing. Chani warns you that fathers who lost their fear "
                            "of sand now hoard political grudges instead."
                        ),
                        "next": "b2_a06_e10",
                    },
                    {
                        "text": (
                            "Two of the conscripted boys quietly bribe a Qizarate scribe to buy medical exemptions "
                            "before dawn. Stilgar brings you the forged wax seals with hollow eyes, realizing money "
                            "now outranks a Naib's word."
                        ),
                        "next": "b2_a06_e11",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Slice open a discarded catchpocket blind, naming each dry salt-stain and worn desert seam.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your fingertips read every patched sand-abrasion aloud—south wall ridge, Habbanya salt-crust, "
                            "old sietch stitching. The laughing youths fall abruptly silent, shamed before Chani and "
                            "the crowd as they realize whose grandfather wore that suit."
                        ),
                        "next": "b2_a06_e10",
                    },
                    {
                        "text": (
                            "A merchant protests weakly that dead men's rags cannot clothe an Imperial capital, though "
                            "his voice quavers under Chani's glare. Several bystanders applaud your desert mastery "
                            "while nervously guarding their own bare throats."
                        ),
                        "next": "b2_a06_e12",
                    },
                    {
                        "text": (
                            "Chani touches your sleeve in fierce tenderness, yet whispers afterward that performing "
                            "blind miracles over torn fabric only deepened the bazaar's superstitious awe. They feared "
                            "Muad'Dib's sorcery rather than reclaiming their fathers' honor."
                        ),
                        "next": "b2_a06_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e03",
        "title": "The Pilgrim-Bartered Crysknife",
        "prose": (
            "Beneath blue-silk pilgrim canopies flanking Alia's southern obelisk, a sleek off-world relic-broker "
            "spreads milky-white sandworm teeth across velvet, promising Giedi Prime merchants immunity from fever. "
            "An aged Fedaykin spear-carrier—half his ear missing from the battle of Arrakeen—steps forward with "
            "a live, unfixed crysknife already humming in his palm, demanding blood-forfeit under ancient Sietch "
            "law as Alia's gilded Temple Guards raise silver stunners."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Uphold the ancient Sietch taboo: shatter the broker's velvet table and seize every contraband tooth.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar steps between the stunners and the old Fedaykin, sweeping the ivory curios into a "
                            "canvas shroud while the veteran slowly sheaths his bloodless blade. Around the obelisk, "
                            "desert-born guards breathe easier."
                        ),
                        "next": "b2_a06_e11",
                    },
                    {
                        "text": (
                            "The broker flashes a Qizarate merchant charter signed in Alia's secretariat, protesting "
                            "that half his profits pay for Temple lamp-oil. Alia's guards hesitate, caught between "
                            "their regent's treasury and their Emperor's law."
                        ),
                        "next": "b2_a06_e12",
                    },
                    {
                        "text": (
                            "Stilgar examines the seized blades in private and curses softly: every single one is "
                            "Tleilaxu-grown porcelain coated in spice-lacquer. The old taboo was broken not by "
                            "pilgrims alone, but by smuggler-priests inside your own walls."
                        ),
                        "next": "b2_a06_e13",
                    },
                ],
            },
            {
                "text": "Order the Fedaykin disarmed and jailed before a public blood-forfeit sparks a pilgrim massacre.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia's guards close ranks briskly, steering the protesting veteran out of sight before "
                            "panicked off-worlders trample the stalls. Commerce resumes beneath the obelisk, preserving "
                            "fragile municipal peace across the Pilgrim Quarter."
                        ),
                        "next": "b2_a06_e12",
                    },
                    {
                        "text": (
                            "Stilgar stands motionless until the clatter of boots dies away, then asks in a flat "
                            "register when defending Shai-Hulud's tooth became a felony in Muad'Dib's capital. His "
                            "loyalty holds, yet something ancient fractures."
                        ),
                        "next": "b2_a06_e13",
                    },
                    {
                        "text": (
                            "By dusk, Alia quietly pardons the jailed veteran and recruits him into her personal "
                            "Temple Watch—binding his injured pride to her altar rather than your throne while "
                            "making you look soft to the sietches."
                        ),
                        "next": "b2_a06_e11",
                    },
                ],
            },
            {
                "text": "Draw blood gently from the broker's thumb onto the veteran's blade to fulfill law without murder.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "A single crimson bead satisfies the crysknife's ancient hunger before the blade slides "
                            "silently home. The veteran bows to your blind accuracy while the pale broker vows never "
                            "again to peddle worm-bone."
                        ),
                        "next": "b2_a06_e13",
                    },
                    {
                        "text": (
                            "The broker shrieks loud enough to draw three Qizarate chroniclers, framing your ritual "
                            "prick as imperial tyranny against foreign merchants. Stilgar shakes his head, annoyed "
                            "that half-measures satisfy neither blood-law nor market."
                        ),
                        "next": "b2_a06_e11",
                    },
                    {
                        "text": (
                            "Alia smiles thinly from the arcade shadow, noting how swiftly the pilgrims knelt to "
                            "dip handkerchiefs in the broker's spilled drop. You averted a killing only to mint "
                            "a fresh blood-relic on the spot."
                        ),
                        "next": "b2_a06_e12",
                    },
                ],
            },
            {
                "text": "[VOICE] Command the stunner-squad to ground arms and force the relic-broker to confess his Temple supplier.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Stunners clatter onto basalt in unison as the sweating merchant blurts out the names "
                            "of two Qizarate cellar-masters who traded counterfeit teeth for tithe-gold. Stilgar "
                            "seizes the ledgers with grim satisfaction."
                        ),
                        "next": "b2_a06_e11",
                    },
                    {
                        "text": (
                            "Alia intercepts your interrogation mid-breath, warning loudly that public Voice-trials "
                            "in the bazaar invite Guild assassins to study your cadence. The broker collapses sobbing "
                            "before naming the highest conspirator."
                        ),
                        "next": "b2_a06_e13",
                    },
                    {
                        "text": (
                            "Though the confession cleanses the stall, Stilgar later murmurs that the cellar-masters "
                            "worked directly under Korba's surviving acolytes—and Alia knew of their trade weeks "
                            "before she let you walk into that square."
                        ),
                        "next": "b2_a06_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e04",
        "title": "Fountains of the Water-Baron's Villa",
        "prose": (
            "\"Rich men buy water to prove they no longer remember thirst; wise men count how many graves "
            "each fountain digs.\" — Bronso of Ix, Analysis of History. Inside Naib-turned-magnate Tamir's "
            "sunken marble courtyard, twenty open spouts arc stolen qanat water over imported Caladan ferns, "
            "misting the hot Arrakeen breeze with scandalous extravagance. Stilgar refuses to cross the damp "
            "threshold, while Chani watches Tamir dab his bare, soft cheeks with a wet linen towel."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Cap Tamir's twenty fountains on the spot and redirect his qanat line to dry outer-wall tenements.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar finally steps onto the wet marble to wrench the bronze master-valve shut himself. "
                            "The roaring spouts choke to silence as Chani smiles fiercely at the sudden return of "
                            "honest desert stillness."
                        ),
                        "next": "b2_a06_e12",
                    },
                    {
                        "text": (
                            "Tamir drops his linen towel, reminding you coldly that he fought beside you at the "
                            "Shield Wall breach and earned this comfort with three dead sons. His bitter accusation "
                            "lingers heavily across the silent ferns."
                        ),
                        "next": "b2_a06_e13",
                    },
                    {
                        "text": (
                            "Before morning, Tamir transfers his spice-credit reserves into an anonymous Guild escrow "
                            "account, quietly starving two outer-district grain depots in retaliation. Breaking one "
                            "water-baron exposes how deeply luxury has entangled the capital's supply."
                        ),
                        "next": "b2_a06_e14",
                    },
                ],
            },
            {
                "text": "Tax Tamir's open fountains at triple water-rates to finance Liet-Kynes's southern dune-planting stations.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Tamir bows smoothly, delighted to pay triple silver so long as his ferns stay damp "
                            "for visiting Landsraad factors. Your ecological stewards gain crucial funds without "
                            "igniting a bloody purge among veteran naibs."
                        ),
                        "next": "b2_a06_e13",
                    },
                    {
                        "text": (
                            "Chani mutters that taxing an abomination merely makes the Emperor Tamir's partner in "
                            "waste. Stilgar agrees darkly, refusing the cool goblet a house-servant extends toward "
                            "his dry, cracked fingers."
                        ),
                        "next": "b2_a06_e14",
                    },
                    {
                        "text": (
                            "Tamir promptly doubles the price of domestic water piped to his Fedaykin tenants, "
                            "passing your ecological surcharge straight onto the poorest veterans while boasting "
                            "he holds an imperial license for his paradise."
                        ),
                        "next": "b2_a06_e12",
                    },
                ],
            },
            {
                "text": "Walk through Tamir's damp garden in complete silence, letting your blind gaze weigh his conscience.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Unnerved by your steady, sightless turn toward each dripping spout, Tamir orders his "
                            "servants to cover the lower basins with waxed canvas. Chani recognizes the old Usul "
                            "wielding shame sharper than any warrant."
                        ),
                        "next": "b2_a06_e14",
                    },
                    {
                        "text": (
                            "Tamir endures the quiet scrutiny with stubborn pride, insisting that a dead desert "
                            "needs living gardens if Fremen children are ever to know peace. Stilgar walks out "
                            "before the magnate finishes speaking."
                        ),
                        "next": "b2_a06_e12",
                    },
                    {
                        "text": (
                            "Walking past the misting fronds, you catch the metallic tang of Tleilaxu preservative "
                            "in the pond water—Tamir isn't merely soft, he has been entertaining off-world agents "
                            "inside this humid sanctuary."
                        ),
                        "next": "b2_a06_e13",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Taste the fountain spray and expose the unsealed sandtrout rot poisoning Tamir's stolen qanat.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "One drop on your tongue reveals brackish alkaline seepage drawing living sandtrout toward "
                            "the villa's foundations. Tamir pales as Stilgar drags up a dying leathery cyst from the "
                            "grate, shattering the magnate's arrogance instantly."
                        ),
                        "next": "b2_a06_e12",
                    },
                    {
                        "text": (
                            "Tamir blames southern sabotaging tribes rather than his own greed, demanding troops "
                            "to cleanse the aqueducts. Chani steps close, reminding him fiercely that Arrakis always "
                            "reclaims stolen moisture from fools."
                        ),
                        "next": "b2_a06_e14",
                    },
                    {
                        "text": (
                            "Chani watches the dying sandtrout curl in the sun and whispers a darker truth: every "
                            "green fountain in Arrakeen pushes Shai-Hulud closer to extinction, fulfilling the very "
                            "trap your enemies set without firing a shot."
                        ),
                        "next": "b2_a06_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e05",
        "title": "Alia's Litany of the Thousand Tongues",
        "prose": (
            "Inside the soaring amber dome of Alia's Temple, teenage priestesses weave polyphonic hymns in "
            "thirty planetary dialects, drowning the sparse Chakobsa water-chants beneath silver chimes and "
            "cinnamon smoke. Alia descends the crystal dais toward your blind silhouette, her pre-born eyes "
            "glittering with wry amusement. She observes softly that sixty billion worshippers need grander "
            "music than dry cave-proverbs—while Chani stands rigid beside the bronze pillar, hating every note."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_chani",
        "options": [
            {
                "text": "Restore the spare Chakobsa desert litany and strip thirty-world pageantry from Alia's daily services.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The silver chimes fall abruptly mute, leaving only three elders chanting the old wind-verse "
                            "in resonant unison. Chani's tight mouth softens as the vast dome briefly remembers the "
                            "spare dignity of Sietch Tabr."
                        ),
                        "next": "b2_a06_e13",
                    },
                    {
                        "text": (
                            "Alia folds her arms with chilly poise, asking if you intend to govern five hundred worlds "
                            "from a goat-hair tent. Off-world choir-masters murmur indignantly as their gilded scores "
                            "are gathered from the lecterns."
                        ),
                        "next": "b2_a06_e14",
                    },
                    {
                        "text": (
                            "Chani later notes that the priestesses simply translated Chakobsa syllables into hypnotic "
                            "cadences none of the pilgrims understand—turning desert grief into exotic mysticism "
                            "that makes Alia appear even more remote and divine."
                        ),
                        "next": "b2_a06_e15",
                    },
                ],
            },
            {
                "text": "Back Alia's polyphonic choir so distant pilgrim provinces feel bound directly to the Arrakeen altar.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia inclines her dark head in crisp triumph, signaling the priestesses to swell the "
                            "chorus into shimmering harmony. Visiting emissaries from Caladan and Kaitain weep openly "
                            "beneath the amber ceiling."
                        ),
                        "next": "b2_a06_e14",
                    },
                    {
                        "text": (
                            "Chani slips away before the final cadence, refusing to stand beneath incense that masks "
                            "the scent of desert dust. You hear her clipped footfalls echo across the nave like "
                            "a closing door."
                        ),
                        "next": "b2_a06_e15",
                    },
                    {
                        "text": (
                            "Beneath the soaring harmonies, you catch Alia mouthing an archaic Harkonnen drinking "
                            "cadence no living choir-master taught her. The music is not only absorbing thirty worlds; "
                            "it is masking the voices crowding inside her skull."
                        ),
                        "next": "b2_a06_e13",
                    },
                ],
            },
            {
                "text": "Question Alia privately on why she amplifies the hymns whenever her inner ancestral voices grow loud.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia's regal mask cracks for half a heartbeat, revealing the lonely girl burdened by "
                            "centuries of dead tongues. She clasps your sleeve tightly, thanking you for hearing "
                            "her terror beneath the bronze bells."
                        ),
                        "next": "b2_a06_e15",
                    },
                    {
                        "text": (
                            "She flinches backward as though scalded, accusing you of repeating Mother Jessica's "
                            "cold Bene Gesserit slurs about Abomination. The choir swells louder on her sharp gesture, "
                            "building a wall of sound between you."
                        ),
                        "next": "b2_a06_e13",
                    },
                    {
                        "text": (
                            "Chani watches from the pillar, mistaking your whispered sibling grief for secret "
                            "oracular plotting between two god-born beings. Your attempt to guard Alia's sanity "
                            "widens the gulf separating you from mortal love."
                        ),
                        "next": "b2_a06_e14",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the choir's future schism aloud, naming the exact provinces that will burn over these verses.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "You recite three future heresies verbatim—word for fatal word—before the ink dries on "
                            "the choir's parchment. Alia turns chalk-white and immediately orders the contested "
                            "stanzas struck from the Qizarate canon."
                        ),
                        "next": "b2_a06_e13",
                    },
                    {
                        "text": (
                            "Alia lifts her chin stubbornly, challenging whether even Muad'Dib can choke off heresy "
                            "by editing songs once men decide he is a god. The priestesses tremble, clutching their "
                            "scrolls like shields."
                        ),
                        "next": "b2_a06_e15",
                    },
                    {
                        "text": (
                            "Even as your prophecy silences the nave, a junior deacon scribbles your exact warning "
                            "down as a new secret revelation. Speaking a future schism aloud just planted the seed "
                            "of the very sect you foresaw."
                        ),
                        "next": "b2_a06_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e06",
        "title": "The Blind Veteran's Debt of Water",
        "prose": (
            "Outside the Pilgrim Gate, hot wind sweeps saffron dust across the knees of a legless Fedaykin "
            "who lost both calves storming a Wallachian bastion in your name. He holds out a dented tin "
            "cup while perfumed Qizarate deacons step carefully around him toward a velvet palanquin. "
            "Under old desert law, the maimed walked alone into Shai-Hulud's embrace; in your gilded "
            "capital, charity turns proud fighters into roadside spectacles while Chani grips your arm."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Kneel beside the crippled Fedaykin, empty your royal water-flask into his cup, and command a pension.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Tears cut pale tracks through the veteran's dust-crusted cheeks as he drinks from your "
                            "own flask. Chani softens beside you, acknowledging that an Emperor who conquered stars "
                            "cannot abandon the broken men who carried his banner."
                        ),
                        "next": "b2_a06_e14",
                    },
                    {
                        "text": (
                            "The veteran knocks the tin cup aside in fierce humiliation, rasping that he did not "
                            "bleed across three worlds to become a kept pet on palace stipends. Stilgar lowers his "
                            "eyes, unable to contradict him."
                        ),
                        "next": "b2_a06_e15",
                    },
                    {
                        "text": (
                            "Within minutes, a dozen Qizarate artists sketch your kneeling posture for devotional "
                            "banners—turning the crippled warrior's shame into imperial propaganda while the deacons' "
                            "velvet litter glides cleanly onward."
                        ),
                        "next": "b2_a06_e16",
                    },
                ],
            },
            {
                "text": "Offer the veteran a clean crysknife and unescorted passage to the open erg per old desert custom.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The old commando straightens his scarred back, saluting you with the sharp Fedaykin "
                            "fist-strike he used on Arrakeen's wall. Stilgar pledges to carry him personally past "
                            "the Shield Wall at dusk so his water returns cleanly."
                        ),
                        "next": "b2_a06_e15",
                    },
                    {
                        "text": (
                            "Chani catches your wrist with sudden fierceness, asking whether you mean to send "
                            "yourself into the same deep dunes now that your own eyes are ash. The deacons gasp "
                            "at such ruthless desert piety."
                        ),
                        "next": "b2_a06_e16",
                    },
                    {
                        "text": (
                            "Hearing your cold adherence to the desert law for the blind and maimed, three young "
                            "Fedaykin guards glance uneasily at your own empty sockets. Honoring the old code just "
                            "reminded them that their Emperor violates it daily."
                        ),
                        "next": "b2_a06_e14",
                    },
                ],
            },
            {
                "text": "Appoint the veteran master-instructor of the Keep's tactical map-room where his mind still commands.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "A fierce spark lights the warrior's sunken eyes as he realizes you demand his hard-won "
                            "cunning rather than pity. Chani and Stilgar both approve, watching dignity return without "
                            "wasting a living mind."
                        ),
                        "next": "b2_a06_e16",
                    },
                    {
                        "text": (
                            "Palace chamberlains complain quietly that putting bitter Jihad veterans near war-tables "
                            "frightens diplomatic envoys. Even the crippled fighter mutters that clerks will bury "
                            "his counsel under parchment."
                        ),
                        "next": "b2_a06_e14",
                    },
                    {
                        "text": (
                            "That evening, the veteran whispers to Stilgar that he only accepted the post to count "
                            "how many Fedaykin officers are quietly plotting against Alia's priests. Your mercy just "
                            "brought a seasoned conspirator inside the citadel."
                        ),
                        "next": "b2_a06_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e07",
        "title": "Guild Pilgrim Vessels Over the Polar Sink",
        "prose": (
            "Silver contrails lacerate the pale dawn above the Polar Sink as Spacing Guild lighters disgorge "
            "ten thousand off-world zealots bearing stamped brass medallions. Princess Irulan enters your "
            "wind-cooled gallery with fresh shipping manifests, her Bene Gesserit composure masking razor-sharp "
            "calculation. Qizarate tithe-gold carried aboard those liners is funding rival temple prefects "
            "faster than Stilgar's desert marshals can inspect a single manifest, while Alia defends the traffic."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_irulan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Throttle Guild pilgrim landing-quotas by half and inspect every chest of incoming tithe-silver.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan inclines her golden head in cool acknowledgment as imperial seals freeze six "
                            "orbital berths. Arrakeen's overburdened cisterns gain immediate relief, and desert "
                            "inspectors uncover hidden crates of illicit off-world luxury goods."
                        ),
                        "next": "b2_a06_e15",
                    },
                    {
                        "text": (
                            "Alia storms into the gallery before noon, warning that Guild factors are threatening "
                            "to raise spice-freight tariffs across twelve sectors. Turning pilgrims away from their "
                            "living Messiah risks igniting fury across outer worlds."
                        ),
                        "next": "b2_a06_e16",
                    },
                    {
                        "text": (
                            "Checking Irulan's manifest totals afterward, you notice she omitted three Guild diplomatic "
                            "couriers carrying Bene Gesserit cipher-pouches. Her civic warning about pilgrim gold "
                            "doubled as camouflage for her Sisterhood's own smuggling."
                        ),
                        "next": "b2_a06_e09",
                    },
                ],
            },
            {
                "text": "Keep the landing fields open and let Alia's treasury absorb the incoming gold under imperial audit.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia's clerks quickly log the tide of pilgrim silver, funding new grain imports and "
                            "cementing the Guild's profitable stake in Arrakeen's stability. Irulan folds her slates "
                            "smoothly, concealing her private assessment."
                        ),
                        "next": "b2_a06_e16",
                    },
                    {
                        "text": (
                            "Desert marshals report within hours that bare-faced pilgrims have spilled past the "
                            "outer checkpoints, trampling windtrap gardens and mocking Fedaykin sentries. Abundance "
                            "from orbit is drowning the city's last restraint."
                        ),
                        "next": "b2_a06_e09",
                    },
                    {
                        "text": (
                            "Through subtle shifts in Guild tariff schedules, you detect Navigator Edric's hidden "
                            "hand behind the pilgrim surge: crowding Arrakeen with unvetted zealots provides infinite "
                            "cover for Tleilaxu Face Dancers."
                        ),
                        "next": "b2_a06_e15",
                    },
                ],
            },
            {
                "text": "Require every off-world pilgrim liner to bring one metric ton of raw desert grass-seed as entry toll.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan smiles with genuine intellectual pleasure at a levy no priest can call impious. "
                            "Guild supercargoes grumble, yet southern dune-fixing stations receive a sudden windfall "
                            "of hardy drought-grasses."
                        ),
                        "next": "b2_a06_e09",
                    },
                    {
                        "text": (
                            "Old Fedaykin purists scowl at the seed-barges, muttering that greening the bled faster "
                            "kills the giant Makers while enriching the same off-worlders who never shed blood for "
                            "Arrakis."
                        ),
                        "next": "b2_a06_e15",
                    },
                    {
                        "text": (
                            "Alia whispers slyly that Guild captains are mixing cheap sterile chaff into the seed "
                            "sacks while charging pilgrims tenfold for 'blessed soil.' Even ecological discipline "
                            "bends quickly into mercenary theater."
                        ),
                        "next": "b2_a06_e16",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Pinpoint the exact Guild lighter carrying a hidden Face Dancer envoy and ground it mid-descent.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "You call out hull-number four-nine before its retro-flares pierce the dust haze. Guards "
                            "storm the ramp and uncover coded Tleilaxu poison ampules beneath false pilgrim relics, "
                            "leaving Irulan visibly shaken."
                        ),
                        "next": "b2_a06_e15",
                    },
                    {
                        "text": (
                            "The Guild factor lodges a furious diplomatic protest claiming sanctuary violations, and "
                            "the suspected courier slips away in the panicked pilgrim crush. Your sight caught the "
                            "vessel yet missed the shapeshifter's face."
                        ),
                        "next": "b2_a06_e09",
                    },
                    {
                        "text": (
                            "Alia notes with chilling insight that exposing one conspiracy shuttle merely confirmed "
                            "to Edric's hidden circle how accurately your blind sight still works—forcing your enemies "
                            "to rely even deeper on prescient blind spots."
                        ),
                        "next": "b2_a06_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e08",
        "title": "Stilgar's Unbuckled Water-Rings",
        "prose": (
            "In a quiet, spice-scented alcove behind the High Council chamber, Stilgar lays twelve worn "
            "silver water-rings upon a polished plaz desk—his lifetime pledge-tally from Sietch Tabr. "
            "His weathered hands tremble slightly as he admits that younger council clerks sneer at the "
            "metal rings behind his back, trading imaginary water-futures on CHOAM slates instead. "
            "Chani watches from the doorway, her dark eyes grieving as Arrakis's proudest Naib wonders "
            "whether he has outlived his own people."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Lift Stilgar's water-rings and decree that no council budget passes without physical ring-tally verification.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Color returns to Stilgar's lean cheeks as he clasps the cool metal back onto his braided "
                            "cord. Chani touches his elbow affectionately, grateful you refused to let clerks reduce "
                            "sacred water to ink."
                        ),
                        "next": "b2_a06_e16",
                    },
                    {
                        "text": (
                            "Treasury scribes protest that planetary shipping across ten thousand worlds cannot run "
                            "on pockets of stamped metal. Stilgar catches their contemptuous glances and murmurs "
                            "that an edict cannot restore lost reverence."
                        ),
                        "next": "b2_a06_e09",
                    },
                    {
                        "text": (
                            "Within three days, enterprising water-barons mint ornate ceremonial rings encrusted with "
                            "diamonds to wear at banquets—turning Sietch Tabr's harsh token of survival into the "
                            "capital's newest jewelry fad."
                        ),
                        "next": "b2_a06_e10",
                    },
                ],
            },
            {
                "text": "Tell Stilgar honestly that Empire has outgrown sietch rings, yet his integrity remains its sole anchor.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar absorbs the bitter honesty like a desert wind, nodding once with grave dignity. "
                            "He pockets the twelve rings beside his heart, swearing he will guard your children "
                            "even in a city of strangers."
                        ),
                        "next": "b2_a06_e09",
                    },
                    {
                        "text": (
                            "Chani interrupts fiercely, warning you never to speak of Tabr's old ways as dead relics "
                            "while she still draws breath. Stilgar bows stiffly, wounded by how easily Usul speaks "
                            "like an off-world Duke."
                        ),
                        "next": "b2_a06_e10",
                    },
                    {
                        "text": (
                            "Left alone with his silver rings, Stilgar realizes you just praised him as a loyal "
                            "museum-piece—faithful enough to trust with regency, yet too archaic to reshape the "
                            "bureaucracy swallowing his tribe."
                        ),
                        "next": "b2_a06_e16",
                    },
                ],
            },
            {
                "text": "Invite Stilgar to resign his council desk and lead a renewed desert brotherhood beyond the Shield Wall.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Longing flares across Stilgar's tired face as he remembers clean starlight over the "
                            "erg and the thunder of Shai-Hulud. Chani urges him to take the open sand while "
                            "true Fremen still remember how to ride."
                        ),
                        "next": "b2_a06_e10",
                    },
                    {
                        "text": (
                            "Stilgar shakes his head grimly, refusing to abandon your blind shoulder to priests "
                            "and off-world schemers. A Naib does not desert his troop simply because the air inside "
                            "the fortress turns foul."
                        ),
                        "next": "b2_a06_e16",
                    },
                    {
                        "text": (
                            "Later, Chani asks quietly whether you offered Stilgar the desert out of love—or because "
                            "even your blind sight dreads watching your noblest friend bend further beneath the "
                            "weight of your throne."
                        ),
                        "next": "b2_a06_e09",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Weight each of Stilgar's twelve rings in your blind palm and recite the fallen comrade behind each.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Name by fallen name—Jamis, Harah's kin, the Shield Wall riders—flows from your dry lips "
                            "without hesitation. Tears finally glisten in Stilgar's fierce eyes as he clasps your "
                            "forearm, reminded that Usul still lives beneath the crown."
                        ),
                        "next": "b2_a06_e16",
                    },
                    {
                        "text": (
                            "Stilgar bows his grey head, whispering hoarsely that remembering dead heroes only sharpens "
                            "the shame of watching their sons trade crysknives for satin robes. Even Chani weeps "
                            "silently beside the door."
                        ),
                        "next": "b2_a06_e10",
                    },
                    {
                        "text": (
                            "When Stilgar departs renewed in devotion, Chani remarks softly on the cruel paradox: "
                            "by binding the Naib so deeply to dead desert memory, you have made him incapable of "
                            "ever challenging Alia when madness comes."
                        ),
                        "next": "b2_a06_e09",
                    },
                ],
            },
        ],
    },
    # ------------------------------------------------------------------
    # TIER 2 (e09..e16): Blood on the Plaza — Riot, Heresy & Eroding Honor
    # ------------------------------------------------------------------
    {
        "id": "b2_a06_e09",
        "title": "Stones at the Shrine of the Knife",
        "prose": (
            "\"Beware the crowd that carries your face upon a golden banner; tomorrow they will stone "
            "the man who fails to match the paint.\" — Sayings of Muad'Dib, Suppressed Margin. "
            "Copper twilight ignites Alia's Temple Plaza as two hundred desert Fedaykin block a jeweled "
            "palanquin bearing Alia's effigy, flinging wind-carved flint against the priests' bronze "
            "censers. Acrid spice-incense smoke coils across the pavement while Alia urges you to "
            "unleash her Temple phalanx and break the mutinous veterans cleanly."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Walk unarmed between the flint-throwers and the effigy, ordering Alia's phalanx to lower their lances.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The flint-hail freezes mid-arc as grizzled fighters recognize your calm, unguarded "
                            "stride through stinging smoke. Stilgar steps seamlessly beside your elbow, dispersing "
                            "his old comrades without a single blade drawn."
                        ),
                        "next": "b2_a06_e17",
                    },
                    {
                        "text": (
                            "Alia hisses at your back that stepping between zealots and rebels makes her Temple "
                            "guard look impotent. Pilgrim elders shriek indignantly as the gilded effigy tilts "
                            "unceremoniously onto cracked basalt."
                        ),
                        "next": "b2_a06_e18",
                    },
                    {
                        "text": (
                            "One Fedaykin stone clips your shoulder before the square quiets—and instead of recoiling, "
                            "three pilgrims scramble to snatch the blood-flecked flint as a miracle relic, proving "
                            "neither violence nor restraint escapes idolatry."
                        ),
                        "next": "b2_a06_e19",
                    },
                ],
            },
            {
                "text": "Authorize Alia's Temple phalanx to sweep the plaza and arrest the Fedaykin ringleaders immediately.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Bronze shields lock into a gleaming wedge, driving the rock-throwers backward into "
                            "narrow alleys with brutal efficiency. Alia lifts her chin triumphantly as pilgrims "
                            "chant her holy title over the retreating veterans."
                        ),
                        "next": "b2_a06_e18",
                    },
                    {
                        "text": (
                            "Stilgar refuses to draw his blade against men who rode giant worms beside him at "
                            "Arrakeen, standing bare-handed while Temple lances bruise old comrades. Blood smears "
                            "the flagstones beneath the shrinking sun."
                        ),
                        "next": "b2_a06_e19",
                    },
                    {
                        "text": (
                            "Afterward, Stilgar discovers the loudest stone-thrower carried freshly minted off-world "
                            "silver in his boot—an agitator hired to bait Alia's phalanx into shedding genuine "
                            "Fedaykin blood before the entire city."
                        ),
                        "next": "b2_a06_e17",
                    },
                ],
            },
            {
                "text": "Order the gilded effigy dismantled on the spot, declaring House Atreides tolerates no graven idols.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Fedaykin veterans roar approval as gilded plaster cracks open onto the steps, revealing "
                            "hollow resin beneath gold leaf. Even Stilgar nods grimly at the sudden deflation of "
                            "Qizarate vanity."
                        ),
                        "next": "b2_a06_e19",
                    },
                    {
                        "text": (
                            "Alia turns icy, reminding you that smashing images of St. Alia of the Knife invites "
                            "pilgrims to doubt the entire dynasty's sacred mandate. Weeping devotees scramble to "
                            "salvage broken gilt shards."
                        ),
                        "next": "b2_a06_e17",
                    },
                    {
                        "text": (
                            "That very night, Qizarate preachers proclaim the shattered statue a prophetic sign "
                            "that Muad'Dib demands purer living vessels—turning your iconoclasm into fresh fervor "
                            "centered directly upon Alia's own body."
                        ),
                        "next": "b2_a06_e18",
                    },
                ],
            },
            {
                "text": "[VOICE] Shatter the riot's fury with a dual-register command freezing Fedaykin and priests alike.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Your layered tone strikes soldier and priest in separate registers simultaneously—steel "
                            "for the fighters, liturgical awe for the choir. Stones drop from open hands and lances "
                            "ground in eerie, bloodless obedience."
                        ),
                        "next": "b2_a06_e17",
                    },
                    {
                        "text": (
                            "Alia narrows her eyes as she feels the subtle Bene Gesserit harmonics brush her own "
                            "nerves, resenting being included among the disciplined herd. Stilgar exhales slowly, "
                            "troubled by how easily speech became a whip."
                        ),
                        "next": "b2_a06_e19",
                    },
                    {
                        "text": (
                            "Silence saves thirty lives tonight, yet you feel the hidden tremor in Stilgar's stance: "
                            "men compelled into peace without justice carry twice the poison back into their dark "
                            "barracks after curfew."
                        ),
                        "next": "b2_a06_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e10",
        "title": "The Dry-Canal Sabotage",
        "prose": (
            "Before dawn, masked traditionalists blew the pressure-valves along the water-barons' northern "
            "ornamental canal, sending grey mist hissing over the parched gravel below the Shield Wall. "
            "Beside the blackened brass valve-housing, Chani crouches in the damp grit and lifts a twisted "
            "detonator pin stamped with the old hammer-mark of Sietch Tabr's smiths. Stilgar stares down "
            "at the familiar sigil, torn between swearing out arrest warrants and shielding his own blood-kin."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Pocket the Tabr detonator pin silently and declare the rupture an accidental valve-fatigue failure.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani seals the blackened metal inside her catchpocket without meeting anyone's gaze, "
                            "while Stilgar breathes a heavy sigh of relief. Sietch Tabr avoids an open treason trial "
                            "before Alia's hungry tribunals."
                        ),
                        "next": "b2_a06_e18",
                    },
                    {
                        "text": (
                            "Canal engineers inspect the scorched brass and whisper openly about imperial cover-ups. "
                            "Water-barons immediately hire private off-world mercenaries to patrol their aqueducts, "
                            "deepening Arrakeen's armed divide."
                        ),
                        "next": "b2_a06_e19",
                    },
                    {
                        "text": (
                            "Stilgar later admits the sabotage wasted ten thousand liters into empty air—the worst "
                            "crime in old desert law. Covering for traditionalists who spill water out of spite "
                            "means even the purists have forgotten Fremen honor."
                        ),
                        "next": "b2_a06_e20",
                    },
                ],
            },
            {
                "text": "Charge the Tabr saboteurs publicly under water-waste law so no faction mistakes nostalgia for virtue.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar squares his shoulders and affirms the harsh desert verdict: spilling water onto "
                            "bare gravel is treason against the tribe regardless of motive. Even skeptical city "
                            "magistrates respect your unbending impartiality."
                        ),
                        "next": "b2_a06_e19",
                    },
                    {
                        "text": (
                            "Chani flares in sudden anger, accusing you of handing desperate Fedaykin boys over to "
                            "the very fat water-barons who drove them mad. The southern sietches hum with sullen "
                            "resentment by nightfall."
                        ),
                        "next": "b2_a06_e20",
                    },
                    {
                        "text": (
                            "During questioning, the arrested smith swears he sold that detonator batch to a veiled "
                            "buyer carrying Korba's old seal—hinting your public prosecution just closed the trap "
                            "a deeper conspirator laid for Tabr."
                        ),
                        "next": "b2_a06_e18",
                    },
                ],
            },
            {
                "text": "Drain the ornamental canal permanently into underground rock cisterns and leave the surface bed dry.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani nods with fierce approval as pumping crews divert the remaining flow into sealed "
                            "subterranean stone where no sun steals it. Both water-waste and vandal targets vanish "
                            "beneath a single desert remedy."
                        ),
                        "next": "b2_a06_e20",
                    },
                    {
                        "text": (
                            "The villa-owners clamor that stripping Arrakeen's open waterways ruins the capital's "
                            "grandeur for Landsraad guests. Stilgar ignores their complaints, though Qizarate "
                            "preachers decry your abrupt reversal."
                        ),
                        "next": "b2_a06_e18",
                    },
                    {
                        "text": (
                            "As the concrete channel dries to cracked white silt, desert children scramble down "
                            "to chalk rebellious slogans along its walls—turning your water-saving trench into "
                            "the plaza's favorite bulletin board for heresy."
                        ),
                        "next": "b2_a06_e19",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the blast-grit and footprints to track the true bomber past the forged Tabr sigil.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Your fingertips trace heel-strikes spaced in smooth off-world rhythm—not the broken "
                            "sand-walk of any sietch fighter. Chani catches her breath as Stilgar realizes outsiders "
                            "planted Tabr's smith-mark to ignite civil war."
                        ),
                        "next": "b2_a06_e18",
                    },
                    {
                        "text": (
                            "The off-world stride vanishes onto paved pilgrim avenues where ten thousand sandals "
                            "erase every clue. Chani praises your tracking yet warns that suspicion alone will "
                            "not silence the furious barons."
                        ),
                        "next": "b2_a06_e20",
                    },
                    {
                        "text": (
                            "Following the subtle chemical scent on the detonator pin, you recognize ixian primer "
                            "identical to ordnance stored in Alia's own Temple armory—forcing you to wonder which "
                            "of your sister's priests leaked the charge."
                        ),
                        "next": "b2_a06_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e11",
        "title": "Alia's Audience of the Weeping Barons",
        "prose": (
            "Seven water-barons draped in unsealed indigo robes kneel across Alia's emerald mosaic floor, "
            "their jeweled rings clicking nervously against green stone. They implore the Throne for "
            "summary arrest warrants against every Fedaykin veteran refusing to pay the new urban "
            "moisture-tax. Alia's slender fingers tap the obsidian throne arm with cool relish, watching "
            "proud desert elders grovel while Princess Irulan observes from the shadowed alcove, cataloging "
            "every crack in Fremen solidarity."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Reject the arrest warrants and strip the seven barons of their tax-farming charters before Alia.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The barons scramble backward across the emerald tiles, their indignation collapsing into "
                            "sweaty dread. Irulan lowers her stylus slightly, surprised by the sudden ferocity of "
                            "your desert-born justice."
                        ),
                        "next": "b2_a06_e19",
                    },
                    {
                        "text": (
                            "Alia rises halfway from her seat, objecting sharply that voiding tax-charters mid-quarter "
                            "cripples Temple payrolls across twelve wards. The dismissed magnates linger near her "
                            "guards, sensing royal division."
                        ),
                        "next": "b2_a06_e20",
                    },
                    {
                        "text": (
                            "Within a day, Irulan brings word that the stripped barons have begun funding secret "
                            "Qizarate brotherhoods loyal exclusively to Alia's future regency—trading your lost "
                            "favor for a younger patron."
                        ),
                        "next": "b2_a06_e21",
                    },
                ],
            },
            {
                "text": "Grant limited municipal warrants while placing Irulan's imperial auditors over the barons' water-books.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan accepts the auditing seal with seamless poise, binding the nervous magnates in "
                            "silken legal nets while calming the municipal crisis. Alia lounges back, amused to see "
                            "Corrino statecraft taming desert pride."
                        ),
                        "next": "b2_a06_e20",
                    },
                    {
                        "text": (
                            "Word spreads through the Old Gap barracks that Muad'Dib set Shaddam's daughter to "
                            "police Fedaykin water-debts. Veterans spit at the mention of paper courts, feeling "
                            "betrayed twice in one morning."
                        ),
                        "next": "b2_a06_e21",
                    },
                    {
                        "text": (
                            "Reviewing Irulan's first audit summary, you perceive how neatly she used the tax rolls "
                            "to map every loyalist Fedaykin household in Arrakeen—handing the Wallach IX conspiracy "
                            "a priceless street-by-street census."
                        ),
                        "next": "b2_a06_e19",
                    },
                ],
            },
            {
                "text": "Challenge the seven barons to settle their grievance with the Fedaykin by ancient council debate.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Forced out from behind petitions into open Fremen speech, the barons stammer before "
                            "remembering older courtesies. Even Alia watches curiously as forgotten tribal cadence "
                            "momentarily humbles courtly greed."
                        ),
                        "next": "b2_a06_e21",
                    },
                    {
                        "text": (
                            "The senior magnate laughs nervously, asking whether dry proverbs can mend burst pipes "
                            "or pay Guild grain-brokers. Alia agrees acidly, cutting off the debate before tempers "
                            "boil across her sanctuary."
                        ),
                        "next": "b2_a06_e19",
                    },
                    {
                        "text": (
                            "Irulan observes afterward that your council summons exposed an irreversible truth: "
                            "neither side speaks the same language anymore. What you meant as reconciliation only "
                            "proved to both camps that civil breach is unavoidable."
                        ),
                        "next": "b2_a06_e20",
                    },
                ],
            },
            {
                "text": "[VOICE] Probe the senior baron's terror and force him to reveal who coached their simultaneous petition.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Your razor-pitched inflection unlocks his tight throat before he can bite his lip; "
                            "he confesses that Qizarate emissaries drafted all seven petitions last midnight. Alia "
                            "stiffens coldly as the room absorbs the betrayal."
                        ),
                        "next": "b2_a06_e19",
                    },
                    {
                        "text": (
                            "Alia breaks your vocal lock with a sharp chime of her silver staff, snapping that you "
                            "have no right to interrogate petitioners inside her sanctuary. Irulan watches the "
                            "sibling clash with breathless fascination."
                        ),
                        "next": "b2_a06_e21",
                    },
                    {
                        "text": (
                            "As the baron sobs out the priest's name, you catch a darker flicker behind Alia's "
                            "angry smile—a cruel, grandfatherly chuckle buried in her cadence. She wasn't merely "
                            "protecting her clerks; something inside her relished the barons' fear."
                        ),
                        "next": "b2_a06_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e12",
        "title": "Hayt Among the Screaming Pilgrims",
        "prose": (
            "In the narrow limestone alley linking Alia's cisterns to the spice-stalls, panic erupts when "
            "a fanatic pilgrim hurls a poisoned bone-needle at a barefoot Fedaykin child. Hayt—the Tleilaxu "
            "Mentat-ghola wearing Duncan Idaho's dead face—snatches the spinning dart from midair before "
            "it touches skin. His cold metallic eyes click in mechanical focus upon your blind sockets "
            "as he asks quietly whether a Messiah who tolerates street murder still rules his own myth."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Thank Hayt openly as Duncan and order the fanatic pilgrim exiled from Arrakis on the next lighter.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "A faint tremor crosses Hayt's waxen cheek at the old name, as though buried muscle "
                            "memory stirred beneath Tleilaxu flesh. The grateful child clutches his coat while "
                            "guards haul the raving assassin away."
                        ),
                        "next": "b2_a06_e20",
                    },
                    {
                        "text": (
                            "Hayt corrects you with crisp Zensunni detachment, reminding you that Duncan Idaho died "
                            "protecting a fleeing boy—not an Emperor presiding over burning plazas. Alia frowns "
                            "at his insolent candor."
                        ),
                        "next": "b2_a06_e21",
                    },
                    {
                        "text": (
                            "Examining the needle Hayt caught, your Mentat instinct flags a chilling impossibility: "
                            "the dart carried faint Bene Tleilax nerve-oil. The street fanatic may have been staged "
                            "solely to weave Hayt deeper into your trust."
                        ),
                        "next": "b2_a06_e22",
                    },
                ],
            },
            {
                "text": "Challenge Hayt's Mentat calculus: ask how many worlds would burn if you shattered Alia's faith overnight.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt's silver lenses dim thoughtfully as his projections trace collapsing trade-lanes "
                            "and civil slaughters across sixty galaxies. He bows with sober respect, acknowledging "
                            "the monstrous geometry trapping your throne."
                        ),
                        "next": "b2_a06_e21",
                    },
                    {
                        "text": (
                            "The ghola replies softly that a prison built of probabilities is still a cage you "
                            "chose to lock from the inside. Alia bristles beside him, unwilling to hear her brother's "
                            "oracle reduced to arithmetic."
                        ),
                        "next": "b2_a06_e22",
                    },
                    {
                        "text": (
                            "As Hayt debates ethics beside the bleeding alley wall, you sense Alia gazing at the "
                            "ghola's sculpted hands with unmistakable adolescent hunger—realizing the Tleilaxu gift "
                            "has already slipped inside your sister's guarded heart."
                        ),
                        "next": "b2_a06_e20",
                    },
                ],
            },
            {
                "text": "Hand the trembling Fedaykin child to Alia's protection, forcing her Temple to shelter desert blood.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia kneels immediately to wipe dust from the child's brow, her fierce tenderness "
                            "stunning both pilgrims and watching veterans. Hayt watches approvingly as blood-feud "
                            "gives way to unexpected grace."
                        ),
                        "next": "b2_a06_e22",
                    },
                    {
                        "text": (
                            "The boy's mother pushes through the crowd and wrenches her son back from Alia's robes, "
                            "hissing the old sietch dread of the pre-born. Alia's face freezes into brittle stone "
                            "as Hayt steps gently to her side."
                        ),
                        "next": "b2_a06_e20",
                    },
                    {
                        "text": (
                            "Hayt later murmurs that your gesture exposed the deepest fissure in Arrakeen: old "
                            "Fremen fear St. Alia's haunted womb-memory even more than off-world pilgrims fear "
                            "the dry desert."
                        ),
                        "next": "b2_a06_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e13",
        "title": "Chani's Confrontation at the Moisture-Lock",
        "prose": (
            "\"We carried our dead in dry skins so the living might breathe; now our daughters wash their "
            "ankles in perfume and complain of wind.\" — Words of Chani, Tabr Oral Record. "
            "Outside the Keep's inner garden lock, high-born Fremen matrons linger without face-seals, "
            "fanning damp rose-scented mist over uncovered wrists while mocking desert grime. Chani "
            "steps directly before their spokeswoman—once a sayyadina's fierce daughter—holding out a "
            "creased leather literjon while Alia watches coolly from the upper terrace."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Stand beside Chani and mandate full moisture-seals across every royal garden and outer terrace.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani's dark eyes blaze with sudden warmth as the abashed matrons scramble to pull "
                            "nose-plugs from jeweled reticules. For one crisp hour, the old rigor of Sietch Tabr "
                            "reclaims the heart of the palace."
                        ),
                        "next": "b2_a06_e21",
                    },
                    {
                        "text": (
                            "The spokeswoman lifts her chin, asking coldly why Muad'Dib keeps foreign orchid-pools "
                            "behind his own walls if moisture discipline still binds his court. Alia hides a sly, "
                            "knowing smile behind her fingertips."
                        ),
                        "next": "b2_a06_e22",
                    },
                    {
                        "text": (
                            "Later that evening, Chani discovers the matrons hired palace seamstresses to craft "
                            "sheer lace face-veils that seal nothing at all—mocking her sacred desert custom through "
                            "flawless aristocratic compliance."
                        ),
                        "next": "b2_a06_e23",
                    },
                ],
            },
            {
                "text": "Ease Chani gently past the matrons, reminding her that peacetime wives owe no blood to the erg.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia glides down the terrace steps to soothe the ruffled ladies with gracious imperial "
                            "charm, preventing another bitter feud among Arrakeen's prominent families. Peace holds "
                            "fragilely across the humid colonnade."
                        ),
                        "next": "b2_a06_e22",
                    },
                    {
                        "text": (
                            "Chani pulls her elbow free from your touch, eyes narrowed with hurt that cuts sharper "
                            "than anger. She whispers that you sound more like Princess Irulan's courtier with "
                            "every passing moon."
                        ),
                        "next": "b2_a06_e23",
                    },
                    {
                        "text": (
                            "As the matrons titter behind perfumed fans, you realize why Chani truly struck out: "
                            "her accelerated pregnancy aches for desert stone, and every scented silk cuff in this "
                            "Keep feels like a cage closing around her unborn blood."
                        ),
                        "next": "b2_a06_e21",
                    },
                ],
            },
            {
                "text": "Invite the sayyadina's daughter to pour Chani's raw literjon into the ancient desert hospitality rite.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Muscle memory older than silk wakes in the matron's hands; she pours the tepid water "
                            "without spilling a drop and bows deeply to Chani. Ashamed tears rim her eyes as "
                            "forgotten sietch dignity returns."
                        ),
                        "next": "b2_a06_e23",
                    },
                    {
                        "text": (
                            "The matron's fingers tremble, spilling grey droplets onto the paving stones before "
                            "she flees in humiliated fury. Alia shakes her head, chiding you for turning public "
                            "courtyards into bitter tribal tests."
                        ),
                        "next": "b2_a06_e21",
                    },
                    {
                        "text": (
                            "Alia whispers afterward that watching the older woman falter awakened restless ancestral "
                            "scorn inside her own mind—reminding you how swiftly tribal nostalgia can sour into "
                            "the cruelty of Abomination."
                        ),
                        "next": "b2_a06_e22",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Uncap Chani's literjon and challenge the bare-faced wives to measure its loss in dry wind.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Holding the uncapped neck into the parched draft, you count evaporating thimblefuls "
                            "to the tenth part while Chani watches proudly. Hushed awe settles over the matrons "
                            "as they recall how dearly Arrakis prices breath."
                        ),
                        "next": "b2_a06_e21",
                    },
                    {
                        "text": (
                            "One younger wife mutters beneath her fan that desert tricks cannot bring back dead "
                            "husbands killed on alien worlds. Her raw grief silences even Chani's stern reproach "
                            "along the garden steps."
                        ),
                        "next": "b2_a06_e23",
                    },
                    {
                        "text": (
                            "Alia studies your exact sensory reading with sharp envy—realizing Chani shares an "
                            "earthy desert intimacy with you that all the Temple's ancestral voices and golden "
                            "incense can never purchase."
                        ),
                        "next": "b2_a06_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e14",
        "title": "The Qizarate Census of Pure Blood",
        "prose": (
            "Inside the pale limestone registry beneath Alia's spire, missionary clerks unroll a gleaming "
            "ridulian ledger splitting Arrakeen into 'Citadel Devotees' and 'Unreformed Erg-Tribes.' "
            "Grain stipends and medical spice-rations will pass exclusively to citizens who stamp their "
            "thumbprints beneath Alia's new catechism. Stilgar slams his scarred fist onto the parchment "
            "so hard inkwells leap, swearing no free Fremen begs clerical permission to breathe while "
            "Alia watches calmly from the high gallery."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Burn the sectarian census ledger in the courtyard brazier and restore universal sietch ration-rights.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar drops the heavy ridulian sheets straight onto glowing coals while cheering "
                            "desert guards pack the doorway. Ash swirls across the plaza as honest water-law "
                            "triumphs over bureaucratic loyalty oaths."
                        ),
                        "next": "b2_a06_e22",
                    },
                    {
                        "text": (
                            "Alia descends with glacial displeasure, warning that without verified rolls, rebel "
                            "Fedaykin and Tleilaxu spies alike draw food from your granaries. The pale clerks "
                            "clutch duplicate micro-films against their ribs."
                        ),
                        "next": "b2_a06_e23",
                    },
                    {
                        "text": (
                            "Before sunrise, Stilgar discovers the burned sheet was merely a ceremonial draft—the "
                            "Qizarate's real biometric rolls are already backed up inside Alia's private cellar "
                            "vaults beyond your council's reach."
                        ),
                        "next": "b2_a06_e24",
                    },
                ],
            },
            {
                "text": "Retain the census rolls under imperial seal to track incoming off-world infiltrators cleanly.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia nods crisp appreciation as clerks seal the indexed districts, giving Imperial "
                            "security a razor-clear grid of pilgrim hostels and suspect lodgings. Administrative "
                            "order tightens swiftly across the sprawling capital."
                        ),
                        "next": "b2_a06_e23",
                    },
                    {
                        "text": (
                            "Stilgar stares at his own ink-stained knuckles, realizing his Emperor now prizes "
                            "parchment tallies over the word of a tribe's Naib. He salutes stiffly and leaves "
                            "without looking back."
                        ),
                        "next": "b2_a06_e24",
                    },
                    {
                        "text": (
                            "Within a week, ward-deacons quietly add extra loyalty clauses to the bottom of the "
                            "registration forms—converting your counter-espionage ledger into the exact ideological "
                            "purge Stilgar feared from the beginning."
                        ),
                        "next": "b2_a06_e22",
                    },
                ],
            },
            {
                "text": "Strip the religious catechism from the ledger and let Stilgar's Naibs administer civic rations directly.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar straightens with renewed purpose as the priesthood loses leverage over daily "
                            "bread and cistern stamps. Even moderate off-world merchants welcome honest tribal "
                            "oversight over greedy temple deacons."
                        ),
                        "next": "b2_a06_e24",
                    },
                    {
                        "text": (
                            "Qizarate overseers protest loudly that illiterate desert fighters cannot manage "
                            "interstellar grain ledgers. Alia supports her clerks subtly, predicting famine delays "
                            "that will force you to reverse course."
                        ),
                        "next": "b2_a06_e22",
                    },
                    {
                        "text": (
                            "Handing municipal patronage to the Naibs solves one schism only to breed another: "
                            "within days, younger Fremen commanders begin trading grain-favors with water-barons "
                            "just as corruptly as the priests did."
                        ),
                        "next": "b2_a06_e23",
                    },
                ],
            },
            {
                "text": "[VOICE] Force the chief Qizarate registrar to confess which rebel clans he secretly marked for starvation.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Caught in your velvet-edged vocal vice, the trembling scribe flips to a concealed "
                            "margin listing three veteran Fedaykin wards slated for ration cuts. Stilgar drags "
                            "him from the desk in righteous fury."
                        ),
                        "next": "b2_a06_e22",
                    },
                    {
                        "text": (
                            "Alia slams her brass doors open before the scribe can name his patron, insisting "
                            "the list targeted active Korba conspirators. Stilgar glares between brother and "
                            "sister, unsure whom to believe."
                        ),
                        "next": "b2_a06_e24",
                    },
                    {
                        "text": (
                            "Studying the scribe's terror after the Voice releases him, you recognize the ugly "
                            "truth: he genuinely believed starving dissenting tribes served Muad'Dib's holy will. "
                            "Fanatics never need secret bribes to commit atrocities."
                        ),
                        "next": "b2_a06_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e15",
        "title": "Midnight Vigil Beneath the Great Sun-Bell",
        "prose": (
            "At third moon-rise, hot desert gusts whip across the open belfry high above Alia's smoldering "
            "plaza. Your teenage sister stands alone beneath the colossal bronze Sun-Bell, silk robes "
            "snapping like raven wings while firelight flickers across distant riot barricades below. "
            "Through locked prescient vision you feel the restless ancestral chorus clawing behind her "
            "temples as she whispers that only merciless terror keeps sixty billion subjects obedient—while "
            "Hayt waits quietly on the stone stair."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Anchor Alia's shivering shoulders and recite the Bene Gesserit Litany Against Fear beside her.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia's rapid breathing slows against your shoulder until the harsh, alien cadence "
                            "recedes from her voice. On the stair, Hayt relaxes his guard slightly, watching brother "
                            "and sister briefly share mortal warmth."
                        ),
                        "next": "b2_a06_e23",
                    },
                    {
                        "text": (
                            "She twists away with fierce adolescent pride, snapping that Mother Jessica fled to "
                            "Caladan precisely because the Litany cannot silence a million screaming ancestors "
                            "inside a pre-born skull."
                        ),
                        "next": "b2_a06_e24",
                    },
                    {
                        "text": (
                            "Even as Alia murmurs the familiar words, you hear a faint, mocking wheeze echoing "
                            "inside her sigh—not Jessica's calm, but old Baron Harkonnen's patient appetite waiting "
                            "beneath her exhaustion."
                        ),
                        "next": "b2_a06_e17",
                    },
                ],
            },
            {
                "text": "Warn Alia sternly that ruling by terror invites the exact Abomination our enemies pray for.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The stark word strikes her like cold sand-wind, sobering her gilded euphoria. She "
                            "agrees to halt midnight arrests in the plaza and allow Hayt to remain as her "
                            "Mentat counsel."
                        ),
                        "next": "b2_a06_e24",
                    },
                    {
                        "text": (
                            "Alia's eyes flash dangerously in the moon-glow as she reminds you that you built "
                            "this monstrous Temple and now blame her for keeping its roof from collapsing on "
                            "both your heads."
                        ),
                        "next": "b2_a06_e17",
                    },
                    {
                        "text": (
                            "Hayt watches from the shadow and later observes quietly that shaming a haunted child "
                            "with her own deepest dread never cures possession—it only teaches her to hide the "
                            "voices better from you."
                        ),
                        "next": "b2_a06_e23",
                    },
                ],
            },
            {
                "text": "Entrust Alia's midnight vigil to Hayt's Zensunni steadiness while you attend the restless plaza below.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt steps cleanly into the moonlight, offering Alia a quiet riddle about wind "
                            "and bronze bells that draws a genuine, unguarded laugh from her throat. For once "
                            "she looks her true age."
                        ),
                        "next": "b2_a06_e17",
                    },
                    {
                        "text": (
                            "Alia stares after your retreating back with bruised longing, accusing you of leaving "
                            "her in the keeping of a Tleilaxu construct whenever her inner storm grows inconvenient "
                            "for your oracle."
                        ),
                        "next": "b2_a06_e23",
                    },
                    {
                        "text": (
                            "Descending the spiral stone, you weigh the cruel gamble you just laid: Hayt is the "
                            "only soul who steadies Alia's loneliness, yet he remains a weapon forged by Scytale "
                            "inside an axolotl tank."
                        ),
                        "next": "b2_a06_e24",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Share a guarded sliver of your Golden Path dread so Alia sees why tyranny must eventually break.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "As your voice maps the suffocating centuries of stagnant peace ahead, Alia grips "
                            "the cold bronze parapet in stunned comprehension. For the first time she grasps "
                            "why you despise the very Empire you won."
                        ),
                        "next": "b2_a06_e23",
                    },
                    {
                        "text": (
                            "Alia recoils from the bleak horizon, crying out that she refuses to watch humanity "
                            "shatter or your throne crumble just to satisfy a terrible spice-dream she cannot "
                            "fully see herself."
                        ),
                        "next": "b2_a06_e17",
                    },
                    {
                        "text": (
                            "Hayt listens silently on the stair, his metallic irises whirring: by revealing your "
                            "aversion to absolute stasis, you just confirmed to Alia that you intend to walk "
                            "away and leave her holding the burning crown."
                        ),
                        "next": "b2_a06_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e16",
        "title": "The Last Tahaddi Challenge in Arrakeen",
        "prose": (
            "On sun-baked gravel beside the Temple's dry fountain-court, two Fremen cousins—one a gilded "
            "Qizarate captain, the other a dust-grey Fedaykin scout—strip to loincloths for ancient "
            "Tahaddi al-Burhan knife-judgment. Three thousand off-world pilgrims press against brass "
            "railings, throwing coins and howling as though watching a Giedi Prime slave-arena. "
            "Stilgar stands rigid beside Chani, nauseated to watch sacred desert water-justice degraded "
            "into blood-sport beneath Muad'Dib's silent spire."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Clear the screaming pilgrim spectators from the ring so Tahaddi unfolds in solemn desert silence.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar's marshals sweep the shrieking coin-tossers behind the outer gates until only "
                            "wind and shuffling heels remain. Ashamed before true Fremen silence, the Qizarate "
                            "captain lowers his blade and yields water-debt without bloodshed."
                        ),
                        "next": "b2_a06_e24",
                    },
                    {
                        "text": (
                            "With the roaring crowd gone, the two cousins fight anyway—grimly, swiftly, until "
                            "the scout drives bone through silk-soft ribs. Chani whispers bitterly that honoring "
                            "old law still leaves Fremen bleeding on city stone."
                        ),
                        "next": "b2_a06_e17",
                    },
                    {
                        "text": (
                            "Outside the closed gates, enterprising pilgrims immediately place wagers on which "
                            "body exits under a shroud. Driving off the circus only pushed Arrakeen's rotten "
                            "appetite one wall further from sight."
                        ),
                        "next": "b2_a06_e18",
                    },
                ],
            },
            {
                "text": "Outlaw Tahaddi knife-duels inside Arrakeen's walls forever, binding both cousins to imperial courts.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Guards step between the raised blades before blood stains the gravel, saving two "
                            "seasoned fighters for living service. Visiting Landsraad observers praise your "
                            "civilizing break with archaic desert savagery."
                        ),
                        "next": "b2_a06_e17",
                    },
                    {
                        "text": (
                            "Stilgar looks at you as though a stranger wore your stillsuit, reminding you quietly "
                            "that you yourself won Chani and Tabr's hearth by slaying Jamis in Tahaddi combat. "
                            "Chani turns away in silence."
                        ),
                        "next": "b2_a06_e18",
                    },
                    {
                        "text": (
                            "Denied formal daylight combat, the Fedaykin scout waits until moon-set and slips a "
                            "quiet knife between the captain's ribs in an alley—proving that banning honest duels "
                            "merely breeds city assassins."
                        ),
                        "next": "b2_a06_e24",
                    },
                ],
            },
            {
                "text": "Step into the ring as blind arbiter and force both cousins to answer why their blood turned bitter.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Facing your sightless intensity, both men drop their swagger and speak of lost water "
                            "rights and mocked ancestors. Chani watches the crowd hush as raw grievance replaces "
                            "hollow arena bravado."
                        ),
                        "next": "b2_a06_e18",
                    },
                    {
                        "text": (
                            "The gilded captain mutters that an Emperor should not lecture loyal officers over "
                            "provincial quarrels, while the scout spits dust at his cousin's boots. Your mediation "
                            "exposes wounds too deep for speeches."
                        ),
                        "next": "b2_a06_e24",
                    },
                    {
                        "text": (
                            "Listening closely to their rapid heartbeats, you realize both cousins are reciting "
                            "grievances stoked by rival temple factions—neither fighter noticed how cleanly priests "
                            "and water-barons turned family against family."
                        ),
                        "next": "b2_a06_e17",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Invoke the ancient Water-Burden of Tabr, shaming the spectators with the exact liter-weight of death.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "You chant the dry funeral measure—thirty-eight liters of tribe-moisture owed to the "
                            "cistern—until every laughing pilgrim goes pale and silent. Both cousins weep openly, "
                            "sheathing their blades in shared desert grief."
                        ),
                        "next": "b2_a06_e24",
                    },
                    {
                        "text": (
                            "Stilgar joins your harsh desert chant with booming resonance, yet half the off-world "
                            "spectators mistake the ancient dirge for a Temple blessing and begin clapping along "
                            "in hideous, clueless ecstasy."
                        ),
                        "next": "b2_a06_e18",
                    },
                    {
                        "text": (
                            "Chani touches your cold hand afterward, recognizing the devastating truth your ritual "
                            "unveiled: you can still shame men into remembering the desert for an hour, yet Arrakeen "
                            "forgets before the evening wind cools."
                        ),
                        "next": "b2_a06_e17",
                    },
                ],
            },
        ],
    },
    # ------------------------------------------------------------------
    # TIER 3 (e17..e24): Stilgar's Grief & Departure Toward Sietch Tabr
    # ------------------------------------------------------------------
    {
        "id": "b2_a06_e17",
        "title": "Stilgar's Lament at the Old Windtrap",
        "prose": (
            "\"It is harder to watch a brave people grow fat than to bury them beneath clean sand.\" "
            "— Private Journals of Naib Stilgar. Beyond Arrakeen's western curtain wall, neglected "
            "stone windtraps clatter dryly in the evening gale. Stilgar kneels beside a jammed intake "
            "vane, scraping drifted silt from old bronze louvers with bare calloused fingers. "
            "He confesses quietly that he knew how to kill Harkonnens and Sardaukar, yet owns no "
            "weapon against silk pensions and grandchildren who fear the open bled, while Chani listens."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Kneel beside Stilgar in the drifting grit and repair the broken windtrap vane with your own hands.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your blind palms find the rusted hinge-pin cleanly while Stilgar steadies the stone "
                            "baffle. When the louver turns into the dusk wind with a soft hum, Chani sees the "
                            "Naib's heavy grief ease at last."
                        ),
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": (
                            "Palace guards hover anxiously at the rim, horrified to see the Padishah Emperor "
                            "blackening his robe-cuffs with windtrap grease. Stilgar smiles sadly, noting how even "
                            "simple desert work now shocks imperial attendants."
                        ),
                        "next": "b2_a11_e02",
                    },
                    {
                        "text": (
                            "Scraping silt from the conduit, your fingers brush a concealed Guild listening-bead "
                            "glued inside the louver—even this lonely ruin where Stilgar comes to grieve is "
                            "monitored by unseen imperial rivals."
                        ),
                        "next": "b2_a11_e03",
                    },
                ],
            },
            {
                "text": "Tell Stilgar to prepare Sietch Tabr's old sanctuary immediately—Chani and our heirs belong to the rock.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Fire kindles once more in Stilgar's dark eyes as he rises, swearing that Tabr's "
                            "moisture-seals and Fedaykin guards will be ready before dawn. Chani breathes deeply "
                            "of clean desert night for the first time in weeks."
                        ),
                        "next": "b2_a11_e02",
                    },
                    {
                        "text": (
                            "Stilgar hesitates briefly, warning that removing your household to Tabr leaves Alia "
                            "alone atop a city ready to explode. Still, his desert heart cannot refuse Chani's "
                            "urgent longing for home."
                        ),
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": (
                            "Even as Stilgar strides off to summon Tabr's runners, prescient dread chills your "
                            "spine: returning to the clean stone of your refuge marches Chani straight toward "
                            "the birth-chamber you have long feared."
                        ),
                        "next": "b2_a11_e01",
                    },
                ],
            },
            {
                "text": "Warn Stilgar that Fremen honor cannot survive merely by clinging to stones; it must adapt or vanish.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar closes his weathered hands around the bronze vane, accepting the bitter "
                            "medicine with stoic grace. He vows to teach the younger tribes endurance even if "
                            "the dunes themselves turn green."
                        ),
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": (
                            "Chani answers sharply that adaptation is the word soft men use right before they "
                            "sell their water to strangers. Stilgar nods slowly beside her, unconvinced by "
                            "Mentat realism against a dying soul."
                        ),
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": (
                            "Listening to your own cool statecraft echo across the broken windtrap, you taste "
                            "the cruel irony: you are preaching survival through change while trapped inside "
                            "a prescient script you dare not alter."
                        ),
                        "next": "b2_a11_e02",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Listen to the windtrap's hollow resonance and show Stilgar a dry western dune-trail still untouched.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "You turn your scarred face west where hot spice-wind carries zero canal vapor—proof "
                            "that Shai-Hulud still reigns across the deep southern erg. Stilgar breathes the dry "
                            "gust like water, his posture straightening proudly."
                        ),
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": (
                            "Chani follows your pointing hand toward the distant ridges, reminding both of you "
                            "that every new qanat pushes that clean horizon further south. Hope and grief sit "
                            "tightly together on the evening breeze."
                        ),
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": (
                            "Stilgar clasps your shoulder in wordless reverence, unaware that the untouched western "
                            "erg you just pointed out is the exact dry path your own blind feet will soon walk "
                            "alone without him."
                        ),
                        "next": "b2_a11_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e18",
        "title": "The Guild Broker's Water-Tribute",
        "prose": (
            "Beneath the shadowed basalt colonnade of Alia's treasury, a satin-gloved factor representing "
            "Spacing Guild and Tleilaxu trade-rings bows low over a silver dispatch case. He offers "
            "three million solaris in off-world grain and industrial purifiers—enough to silence Arrakeen's "
            "food riots overnight—if you quietly repeal the last southern water-catchment protections. "
            "Chani stands taut at your blind elbow, catching sour spice-gas and hidden malice beneath "
            "the smooth commercial courtesy."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_chani",
        "options": [
            {
                "text": "Spurn the Guild grain-bribe outright and tighten the embargo on off-world water-prospecting syndicates.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani's hand drops quietly from her hidden crysknife hilt as the startled factor "
                            "snaps his silver case shut. Southern sietches retain sovereign guard over their "
                            "ancient qanats, denying foreign banks a foothold."
                        ),
                        "next": "b2_a11_e02",
                    },
                    {
                        "text": (
                            "The broker warns with silky menace that hungry pilgrim crowds will blame your "
                            "stubbornness when bakery doors bolt tomorrow. Alia's treasury clerks watch him "
                            "depart with nervous, calculating eyes."
                        ),
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": (
                            "As the factor retreats across the marble, Chani detects a faint rhythmic click in "
                            "his heel—a Tleilaxu courier-signal already relaying your refusal to hidden agents "
                            "positioned closer to Sietch Tabr."
                        ),
                        "next": "b2_a11_e04",
                    },
                ],
            },
            {
                "text": "Accept the emergency grain shipment while inserting hidden Mentat sunset-clauses to protect the deep erg.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The Guild factor signs swiftly, overlooking two lethal legal codicils that lock "
                            "his prospectors north of the Shield Wall. Arrakeen's public granaries refill before "
                            "dusk, cooling the plaza's immediate fever."
                        ),
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": (
                            "Chani confronts you in the hallway afterward, furious that you shook hands with "
                            "Edric's merchants while conspirators still walk free in your capital. Clever "
                            "parchment traps taste like surrender to a Fremen woman."
                        ),
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": (
                            "When the first off-world grain barges unload, Stilgar's inspectors find pamphlets "
                            "printed by Bronso of Ix tucked inside the flour sacks—the Guild bought street-calm "
                            "solely to flood Arrakeen with seditious propaganda."
                        ),
                        "next": "b2_a11_e02",
                    },
                ],
            },
            {
                "text": "Seize the broker's dispatch case under Imperial spice-law and threaten to burn the deep melange beds.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "All satin composure melts from the factor's cheeks at the old threat that humbled "
                            "Emperor Shaddam. He surrenders three encrypted Tleilaxu trade-ciphers on the spot "
                            "just to keep Guild Navigators breathing."
                        ),
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": (
                            "Chani catches your elbow warningly: threatening to destroy the spice and the Makers "
                            "frightens loyal Fremen almost as deeply as it terrifies the Guild. Even power has "
                            "phrases too monstrous to repeat often."
                        ),
                        "next": "b2_a11_e02",
                    },
                    {
                        "text": (
                            "Inside the seized dispatch case you find no grain contracts at all—only an empty "
                            "glass vial smelling faintly of ghola amniotic fluid, confirming the broker came "
                            "solely to test your nerves before Scytale moves."
                        ),
                        "next": "b2_a11_e03",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Expose the factor's unspoken Tleilaxu bargain and name the Face Dancer waiting in his shuttle.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "You describe the scarred mime crouching beneath his shuttle's cargo-floor before the "
                            "factor can blink. Guards race toward the pad as the terrified broker collapses onto "
                            "the tiles begging Chani for sanctuary."
                        ),
                        "next": "b2_a11_e02",
                    },
                    {
                        "text": (
                            "By the time your guards breach the shuttle hatch, only shed synthetic skin and "
                            "lingering spice-smoke remain. The broker laughs thinly through bruised lips, boasting "
                            "that Navigator Edric's fog still blinds half your horizon."
                        ),
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": (
                            "Chani studies your pale temple as the vision fades and realizes the terrifying cost: "
                            "every time you force your sight through Edric's blur, the remaining clear paths "
                            "narrow harder toward Sietch Tabr's tragedy."
                        ),
                        "next": "b2_a11_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e19",
        "title": "Alia's Decree of the Silent Courtyard",
        "prose": (
            "Before roaring bronze braziers at the Temple's heart, Alia signs a crisp parchment edict "
            "banning all unarmed Fedaykin veteran assemblies from Arrakeen's central wards so pilgrim "
            "commerce may resume unchecked. Her adolescent voice carries an unsettling, velvet weight—"
            "too mature, too intoxicated with absolute symmetry. Stilgar stands motionless beneath the "
            "smoking pillars, old blue-within-blue eyes fixed squarely upon your blind face to witness "
            "whether blood-sister or desert-brother holds the Emperor's ear."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Veto Alia's exclusion decree before her priests and affirm Fedaykin freedom across every city ward.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar's knotted shoulders uncoil as he lays a protective hand over the torn edict. "
                            "Veterans along the outer archway beat their gauntlets softly against stone, reassured "
                            "that Muad'Dib still honors the men who won his throne."
                        ),
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": (
                            "Alia's dark eyes narrow dangerously in the brazier glare as she warns you that "
                            "humiliating the Temple Regent publicly guarantees pilgrim blood will spill before "
                            "sunset. Her priests gather tightly behind her cloak."
                        ),
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": (
                            "Leaving the hall, Stilgar whispers uneasily that Alia looked less like an angry "
                            "sister than an enraged Great House patriarch stripped of fiefs—forcing both of you "
                            "to dread the hour she holds Regency alone."
                        ),
                        "next": "b2_a11_e05",
                    },
                ],
            },
            {
                "text": "Countersign Alia's curfew decree so pilgrim markets stabilize while Stilgar relocates veterans to Sietch Tabr.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia presses your hawk-ring wax beside her own with sleek satisfaction, calming "
                            "nervous merchants and Qizarate envoys in a single stroke. Order descends swiftly over "
                            "the central avenues beneath gilded Temple banners."
                        ),
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": (
                            "Stilgar bows so deeply his beard brushes his stillsuit seal—the cold, ceremonial "
                            "obedience a broken servant pays a distant sultan rather than the fierce honesty "
                            "a Naib owes his friend."
                        ),
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": (
                            "You catch Alia glancing at Stilgar's bowed back with unmistakable, greedy pleasure: "
                            "your signature didn't merely restore street order; it showed her how easily imperial "
                            "paper can bend even Tabr's iron Naib."
                        ),
                        "next": "b2_a11_e03",
                    },
                ],
            },
            {
                "text": "Make Stilgar and Alia co-sign a joint peace compact requiring both seals before any ward closes.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Neither likes being yoked to the other, yet both respect the necessity of balance "
                            "before Chani's coming labor. Alia tempers her ink while Stilgar commits his marshals "
                            "to guard both pilgrims and veterans."
                        ),
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": (
                            "Alia mocks the joint seal as timid deadlock, predicting riots will burn three wards "
                            "while she and Stilgar argue over signatures. Stilgar mutters grimly that shared "
                            "reins only tear a horse's mouth."
                        ),
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": (
                            "Watching them dip their styluses beside the braziers, you recognize a preview of the "
                            "future Regency: Stilgar's steadfast honor tethered to Alia's fracturing mind once "
                            "you are no longer standing between them."
                        ),
                        "next": "b2_a11_e04",
                    },
                ],
            },
            {
                "text": "[VOICE] Cut beneath Alia's imperial cadence to speak directly to the frightened girl behind her ancestors.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Your gentle, razor-tuned harmonic bypasses every clamoring dead ego inside her head "
                            "until Alia's fingers unclench from the quill. Blinking back startled tears, she "
                            "softly orders the exclusion clauses struck out."
                        ),
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": (
                            "A jarring, alien sneer ripples momentarily across Alia's mouth as she fights your "
                            "vocal probe with ferocious counter-pitch. Stilgar steps half a pace forward, hand "
                            "flying to his knife in sudden chill dread."
                        ),
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": (
                            "Alia yields the decree, yet you sense the silent horror blooming in Stilgar's chest: "
                            "he just heard two voices struggle inside your sister's throat, and neither he nor "
                            "Sietch Tabr possesses a charm against it."
                        ),
                        "next": "b2_a11_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e20",
        "title": "The Unsealed Cup of Sietch Tabr",
        "prose": (
            "Inside your private spice-darkened solar, Chani brews bitter desert coffee without off-world "
            "sugar or cream, pressing the warm clay cup gently into your blind palm. Beyond the shuttered "
            "balcony, Alia's evening Temple bells boom across the quarreling wards. Chani speaks with quiet, "
            "unbreakable resolve: her accelerated pregnancy grows heavy, and she will never deliver Atreides "
            "flesh beneath Qizarate incense, water-barons, and weeping pilgrims. She asks you to fly back "
            "to Sietch Tabr with Stilgar tonight."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Drink Chani's bitter coffee and swear immediately to leave Arrakeen for Sietch Tabr's quiet caves.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani rests her forehead against your shoulder, breathing out months of palace "
                            "suffocation. Stilgar receives your flight order with quiet joy, already summoning "
                            "desert-born pilots untouched by Qizarate gold."
                        ),
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": (
                            "Chani holds your blind face gently, searching your stillness for the secret terror "
                            "you refuse to voice—asking why Usul's pulse jumps whenever she mentions the child "
                            "growing beneath her heart."
                        ),
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": (
                            "Setting down the clay cup, you feel the iron rail of prescience click shut around "
                            "your wrists: granting Chani her one pure desert wish brings you directly to the "
                            "exact rocky chamber where her breath ends."
                        ),
                        "next": "b2_a11_e06",
                    },
                ],
            },
            {
                "text": "Urge Chani to wait three days until Arrakeen's schism cools and Suk physicians secure the Keep.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani yields one reluctant night for your sake, tightening her grip around your "
                            "wrist as though holding back time itself. Stilgar doubles the Fedaykin perimeter "
                            "while city patrols clear the plaza."
                        ),
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": (
                            "She pulls away fiercely, declaring that if Emperor Muad'Dib must stay to referee "
                            "greedy priests and water-barons, Sihaya will ride to Tabr alone under Stilgar's "
                            "guard before dawn breaks."
                        ),
                        "next": "b2_a11_e06",
                    },
                    {
                        "text": (
                            "In the silence between bell-strokes, you admit to yourself why you begged three "
                            "more days—not to calm Arrakeen's streets, but simply to steal seventy-two extra "
                            "hours of Chani's warm voice before the birth."
                        ),
                        "next": "b2_a11_e04",
                    },
                ],
            },
            {
                "text": "Confess to Chani that your prescient vision blurs darkly around Sietch Tabr and ask her counsel.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "A fierce, luminous smile breaks across Chani's face at the thought of a future "
                            "even your terrible oracle cannot cage. She kisses your scarred eyelids, welcoming "
                            "uncertainty as the last gift of freedom."
                        ),
                        "next": "b2_a11_e06",
                    },
                    {
                        "text": (
                            "Stilgar enters with flight coats and freezes at your admission of blurred sight, "
                            "quietly fearing how an eyeless prophet can survive Tabr's harsh custom once the "
                            "protective vision finally breaks."
                        ),
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": (
                            "Chani's brave tenderness pierces deeper than any blade—for inside that dark prescient "
                            "blur you still see only one child, utterly blind to the second twin who will shatter "
                            "your final certainties."
                        ),
                        "next": "b2_a11_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e21",
        "title": "Bonfire of the Gilded Robes",
        "prose": (
            "At the dusty mouth of the Old Gap, a hundred veteran Fedaykin stack captured Qizarate "
            "vestments, perfumed cushions, and porcelain water-ewers into a crackling pyre beneath "
            "copper moon-dust. Embers whirl high toward Alia's two-kilometer spire while her gilded "
            "Temple cavalry halts along the ridge, lances gleaming in firelight. Stilgar waits beside "
            "your shoulder, hand gripping an unfixed crysknife as Alia demands one royal command to "
            "scatter the burning defiance or surrender the streets."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Order Alia's cavalry back to barracks and let the Fedaykin burn the gilded luxury to clean ash.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The lancers wheel away into the night as the veterans' fierce battle-chant softens "
                            "into an ancient sietch mourning hymn. Stilgar breathes the dry woodsmoke gratefully, "
                            "watching pride vent without a single drop of blood."
                        ),
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": (
                            "Alia refuses to move from the ridge until the last silk hem blackens, warning you "
                            "icily that tomorrow pilgrims will burn Fedaykin quarter-houses in return. The fire "
                            "cleansed honor while terrifying the city."
                        ),
                        "next": "b2_a11_e06",
                    },
                    {
                        "text": (
                            "When the embers cool, scouts notice three untouched chests of off-world spice-coin "
                            "vanished before the robes hit the flames—even inside the purest traditionalist "
                            "protest, sticky fingers kept the gold."
                        ),
                        "next": "b2_a11_e07",
                    },
                ],
            },
            {
                "text": "Send Alia's Temple riders forward to douse the bonfire with sand and disperse the armed veterans.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Disciplined Temple troopers smother the pyre beneath shovelfuls of desert grit before "
                            "sparks can catch the timber warehouses. Alia commends your steady nerve as municipal "
                            "peace survives another perilous night."
                        ),
                        "next": "b2_a11_e06",
                    },
                    {
                        "text": (
                            "Old commandos spit at the hooves of Alia's mounts before melting into the shadowed "
                            "rock crevices of the Gap. Stilgar watches them vanish with hollow eyes, murmuring "
                            "that Muad'Dib just lost his oldest brothers."
                        ),
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": (
                            "Hours later, Stilgar brings you a scorched Qizarate pennant pulled from the ash—not "
                            "pilgrim cloth at all, but banners belonging to Korba's surviving cell, who sparked "
                            "the bonfire hoping your cavalry would slaughter loyal veterans."
                        ),
                        "next": "b2_a11_e05",
                    },
                ],
            },
            {
                "text": "Toss your own gold-braided imperial mantle onto the veterans' pyre and stand before both sides in plain desert cloth.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stunned silence sweeps both cavalry ridge and fire-ring as imperial gold curls into "
                            "smoke, leaving only grey stillsuit fabric on your shoulders. Stilgar weeps openly "
                            "while veterans and troopers alike kneel in shared awe."
                        ),
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": (
                            "Alia gasps in sharp anger, accusing you of burning the majesty she must somehow "
                            "wield after you depart for Sietch Tabr. A prophet can play pauper for a night; "
                            "a regent cannot."
                        ),
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": (
                            "Before dawn breaks, Temple acolytes sift the cold Old Gap ash for melted golden "
                            "thread from your burned cloak—selling blackened crumbs to weeping pilgrims as "
                            "sacred fragments of the Prophet's renunciation."
                        ),
                        "next": "b2_a11_e06",
                    },
                ],
            },
            {
                "text": "[VOICE] Summon the old Fedaykin battle-cadence of Arrakeen, commanding every veteran to march south to Tabr.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": (
                            "Your resonant command wakes the exact wind-hardened discipline that shattered the "
                            "Shield Wall twelve years ago. The veterans extinguish the pyre cleanly and fall "
                            "in behind Stilgar's banner for Sietch Tabr."
                        ),
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": (
                            "Alia watches your finest desert fighters march away into the dark erg and asks "
                            "sharply who will protect Arrakeen when only priests and soft merchants remain "
                            "inside the walls."
                        ),
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": (
                            "As the disciplined column files out through the Gap, Stilgar notices the grim "
                            "symmetry: you just drained the capital of its last uncorrupted Fremen warriors—leaving "
                            "Alia's city entirely to the Qizarate."
                        ),
                        "next": "b2_a11_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e22",
        "title": "The Water-Barons' Petition of Sanctuary",
        "prose": (
            "Terrified by the Old Gap bonfire, six of Arrakeen's richest water-barons barricade themselves "
            "inside the turquoise cistern-pavilion, clutching glass phials of bitter industrial dye above "
            "the open municipal intake. They threaten to foul the capital's main aqueduct unless you stamp "
            "an imperial guarantee protecting their estates and private canals forever. Stilgar draws half "
            "a breath beside Princess Irulan, asking dryly whether a true Fremen Naib bargains with men "
            "who hold poison over the tribe's water."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Unleash Stilgar's quiet Fedaykin climbers through the pavilion vents to disarm the cistern-poisoners instantly.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Desert fighters drop silently from the vaulted louvers before a single glass stopper "
                            "turns, seizing all six dye-phials intact. Stilgar binds the trembling magnates in "
                            "coarse rope as the cistern stays crystal clear."
                        ),
                        "next": "b2_a11_e06",
                    },
                    {
                        "text": (
                            "One panicking baron shatters his phial against the parapet during the struggle, "
                            "staining two auxiliary basins bitter cobalt. Irulan remarks drily that force saved "
                            "honor while still forcing ward rationing for days."
                        ),
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": (
                            "Searching the captured magnates' robes, Stilgar uncovers freshly forged off-world "
                            "passports stamped by Guild clerks—the barons never intended to stay in Arrakeen; "
                            "they planned to flee with their fortunes tonight."
                        ),
                        "next": "b2_a11_e08",
                    },
                ],
            },
            {
                "text": "Have Irulan negotiate a face-saving charter that spares their lives while transferring cistern-control to the Crown.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan's measured Corrino diplomacy coaxes the frightened magnates back from the "
                            "water's edge without a spilled drop. The aqueduct passes safely under Imperial "
                            "stewards while Arrakeen avoids another bloody purge."
                        ),
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": (
                            "Stilgar spits angrily onto the courtyard gravel, swearing that in Sietch Tabr a "
                            "water-poisoner would already be drying in the deathstills rather than signing "
                            "polished parchment deeds with an Emperor's wife."
                        ),
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": (
                            "While Irulan dictates the settlement clauses, you notice her subtle phrasing grants "
                            "temporary custody of the water-trusts to Landsraad arbitrators—quietly giving the "
                            "Great Houses legal leverage inside Arrakeen's pipes."
                        ),
                        "next": "b2_a11_e06",
                    },
                ],
            },
            {
                "text": "Cut the main aqueduct gates upstream so their pavilion basin isolates dryly, leaving their threat toothless.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Heavy basalt sluices slam shut upstream, draining the turquoise pool beneath the "
                            "barons' boots until they stand waving poison over dry tile. Stilgar laughs grimly "
                            "at their sudden, deflated surrender."
                        ),
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": (
                            "Shutting the main artery cuts pressure across three pilgrim quarters for six sweltering "
                            "hours, prompting angry mobs to stone cistern stations before engineers restore secondary "
                            "pipes."
                        ),
                        "next": "b2_a11_e06",
                    },
                    {
                        "text": (
                            "Irulan notes afterward that your engineering solution worked flawlessly—yet left the "
                            "humiliated barons alive to nurse quiet hatred until Alia's coming regency offers "
                            "them sweeter revenge."
                        ),
                        "next": "b2_a11_e07",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Walk calmly onto the cistern rim and identify the harmless dye-smell exposing their empty bluff.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "One sharp breath over the damp air reveals cheap indigo berry-tint rather than "
                            "chemical blight. Exposed as soft cowards unwilling to truly poison their own wealth, "
                            "the barons collapse weeping at Stilgar's boots."
                        ),
                        "next": "b2_a11_e06",
                    },
                    {
                        "text": (
                            "Stung by your calm ridicule, the eldest magnate hurls his flask straight at your "
                            "blind face; Stilgar catches the bottle cleanly mid-flight, though purple stain "
                            "splatters across Irulan's ivory hem."
                        ),
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": (
                            "Irulan marvels at your desert nose yet whispers a sobering warning: men who only "
                            "bluffed about poisoning Arrakeen's water today have now learned how easily desperation "
                            "gets an Emperor's full attention."
                        ),
                        "next": "b2_a11_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e23",
        "title": "Chani's Summons to the Deep Rock",
        "prose": (
            "\"At the last, all empires shrink to the width of a single doorway and the warmth of one "
            "hand.\" — Princess Irulan, Letters from the Keep. Pre-dawn gale scours the high ornithopter "
            "pad atop Arrakeen's basalt Keep as Chani fastens a worn desert stillsuit over her swollen "
            "belly, rejecting gilded litters and palace physicians alike. Alia catches your sleeve in "
            "the cold wind, her regal mask abruptly gone—sounding like a frightened girl begging you "
            "not to leave her alone with the Temple's deafening roar."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Hold Alia closely for one quiet moment, then step aboard the waiting ornithopter beside Chani.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia draws strength from your brief embrace before straightening her shoulders against "
                            "the dawn wind. Chani pulls you gently inside the warm cabin, grateful that Usul chose "
                            "their desert hearth over Arrakeen's noise."
                        ),
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": (
                            "As the hatch closes, Alia's fingers fall slowly from the alloy rim, her dark eyes "
                            "suddenly ancient and abandoned against the colossal shadow of her Temple. Chani "
                            "sighs softly, sensing trouble left behind."
                        ),
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": (
                            "Touching Alia's wrist one final time, you feel a faint, triumphant tremor vibrating "
                            "beneath her grief—some ancestral tenant inside her mind is already celebrating your "
                            "departure from the capital."
                        ),
                        "next": "b2_a11_e01",
                    },
                ],
            },
            {
                "text": "Command Alia to accompany you to Sietch Tabr so she escapes the Qizarate pressure during the birth.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Relief floods Alia's pale features as she sheds her heavy silver stole and climbs "
                            "aboard beside Chani. For a fleeting hour, House Atreides flies south unbroken toward "
                            "the shelter of Tabr's rock."
                        ),
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": (
                            "Chani stiffens slightly inside the cramped cabin, uneasy about bringing Alia's "
                            "haunted presence into the birthing cave while Arrakeen's rioting plazas sit empty "
                            "of any Atreides voice."
                        ),
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": (
                            "Left without brother or sister at the Temple helm, Qizarate elders immediately summon "
                            "an emergency council behind your back—accelerating the exact priesthood coup Alia "
                            "fled the roof to forget."
                        ),
                        "next": "b2_a11_e07",
                    },
                ],
            },
            {
                "text": "Place your imperial signet in Alia's palm and charge her openly with Arrakeen's peace until your return.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The heavy hawk-ring steadies Alia's trembling fingers; duty restores her iron poise "
                            "as she bows with crisp solemnity. Chani nods quietly from the cabin door, honoring "
                            "the burden your sister now bears."
                        ),
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": (
                            "Alia stares down at the golden band and whispers bitterly that you are handing her "
                            "a crown of hot iron while retreating to love and clean stone. Her resentful words "
                            "ring over the rising turbine whine."
                        ),
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": (
                            "Closing her fist over the royal hawk, Alia does not realize this temporary stewardship "
                            "is already hardening into permanent Regency—nor that your blind feet will never walk "
                            "back through Arrakeen's gilded gates."
                        ),
                        "next": "b2_a11_e08",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Speak a quiet protective anchor into Alia's mind, naming the exact snare waiting after the birth.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": (
                            "Your whispered warning—guard the ghola's loyalty, beware Korba's ash, trust Stilgar's "
                            "honor—locks cleanly into Alia's memory. She wipes her damp lashes and meets your "
                            "sightless gaze with fierce clarity."
                        ),
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": (
                            "Chani catches the bleak finality beneath your instructions and grips your elbow "
                            "hard, demanding to know why your farewell to Alia sounds like a dying man's "
                            "last testament."
                        ),
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": (
                            "Alia repeats your warning dutifully, yet even your sharpest prescient sight overlooks "
                            "the quietest danger standing behind her—the hollow grief that will drive her to "
                            "overdose on raw spice once you are gone."
                        ),
                        "next": "b2_a11_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a06_e24",
        "title": "Departure Over the Fractured Plaza",
        "prose": (
            "The royal ornithopter's articulated wings beat thunderously into copper morning glare above "
            "Arrakeen. Below the vibrating canopy, Alia's colossal Temple Plaza shrinks into rival dark "
            "currents—gilded pilgrim columns pressed against grey knots of desert Fedaykin around dry "
            "stone basins. Stilgar sits rigid beside the cargo hatch with his bare crysknife laid across "
            "his knees, fierce eyes shining with unspilled tears for a vanishing tribe as Sietch Tabr's "
            "black rock escarpment lifts across the southern heat-haze beside Chani's quiet hand."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Swear to Stilgar above the shrinking spire that our children will learn desert truth before imperial pomp.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar lays his scarred hand over his crysknife hilt and vows he will teach your "
                            "heirs sand-walk and water-law himself. Chani leans peacefully against your shoulder "
                            "as clean erg wind rushes past the vents."
                        ),
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": (
                            "Stilgar nods respectfully yet gazes back once toward Arrakeen's gleaming canals, "
                            "doubting whether even Sietch Tabr's deep caves can keep Empire's rot from climbing "
                            "the southern cliffs after your heirs."
                        ),
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": (
                            "Your oath warms the cabin, yet iron irony grips your chest: the twins awaiting "
                            "birth in Tabr already hold ten thousand desert lifetimes inside their pre-born "
                            "minds—far harsher teachers than Stilgar can imagine."
                        ),
                        "next": "b2_a11_e02",
                    },
                ],
            },
            {
                "text": "Bid the pilot climb higher out of sight of Arrakeen and turn your blind face solely toward Tabr.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The wing-beats level into serene gliding flight as cinnamon-clean desert air scours "
                            "incense from your robes. Chani clasps your fingers tightly, letting Muad'Dib fall "
                            "away until only Usul remains."
                        ),
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": (
                            "Stilgar watches the divided plaza vanish into ochre haze with silent dread, knowing "
                            "that turning away from schism never heals it—it only leaves lesser hands holding "
                            "the blade back in Arrakeen."
                        ),
                        "next": "b2_a11_e02",
                    },
                    {
                        "text": (
                            "Closing your mind against the city's roar buys twenty minutes of mortal peace, yet "
                            "already the locked rail of vision trembles beneath your feet—counting down the final "
                            "heartbeats left before darkness falls completely."
                        ),
                        "next": "b2_a11_e08",
                    },
                ],
            },
            {
                "text": "Dispatch one last coded flight-scroll instructing Stilgar's loyal Naibs to ring Tabr against every outsider.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar signals the escort craft immediately, snapping Fedaykin desert patrols into "
                            "tight perimeter rings along the rock approaches. Chani watches the familiar grey "
                            "cloaks below with fierce relief as Tabr's seal opens."
                        ),
                        "next": "b2_a11_e02",
                    },
                    {
                        "text": (
                            "Chani murmurs that sealing Tabr like a fortress cannot shut out destiny or Tleilaxu "
                            "trickery already carried inside our own retinue. Stilgar glances uneasily toward "
                            "the escort carrying Hayt and Bijaz."
                        ),
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": (
                            "Even as your final ring of desert spears closes securely around the black rock, "
                            "your Mentat sense registers the grim flaw: the deadliest enemy waiting inside "
                            "Sietch Tabr is already wearing a trusted friend's face."
                        ),
                        "next": "b2_a11_e01",
                    },
                ],
            },
        ],
    },
]
