"""Book I (Dune) · Arc 11: Council of the Naibs, Breaking the Shield Wall, Coriolis Worm-Charge, and Alia Slaying Baron Harkonnen.

24 bespoke SweepWeave 0.1.9 encounters (b1_a11_e01 .. b1_a11_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b1_a11_e01",
        "title": "The Circle of Naibs Below the Rim",
        "prose": (
            "\"Greatness is a transitory experience. It is never consistent, and it depends in part upon the myth-making imagination of humankind.\" "
            "—from Collected Sayings of Muad'Dib by the Princess Irulan. "
            "Beneath a wind-carved overhang facing the granite spine of the Shield Wall, every sietch Naib from the southern erg sits cross-legged in blue-on-blue silence. "
            "Stilgar rests one scarred palm upon his crysknife hilt while spice-coffee vapor curls past battle-worn stillsuit hoods. "
            "Above the canyon rim, dust thickens to brass; tonight your desert council decides whether Arrakis strikes like an empire or like the storm itself."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Bind the council to ancient desert water-law, declaring this battle a blood-raid for Arrakis alone.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hard-eyed Naibs strike their breastplates in dry unison as Stilgar bows low, reassured that the Duke's son still breathes the old sietch discipline rather than off-world court ambition.",
                        "next": "b1_a11_e09",
                    },
                    {
                        "text": "Younger Fedaykin commanders mutter behind their catchpockets, impatient with modest desert vengeance when Imperial troopships already crowd the northern basin waiting to be broken forever.",
                        "next": "b1_a11_e10",
                    },
                    {
                        "text": "Your restraint pleases Jessica in the shadows, yet you catch Stilgar whispering the Lisan al-Gaib liturgy anyway, proving the myth now outruns every modest boundary you draw.",
                        "next": "b1_a11_e11",
                    },
                ],
            },
            {
                "text": "Claim the Padishah Throne openly before the Naibs so every troop fights for absolute rule.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A fierce roar shakes red sand from the cavern roof as thirty sietch leaders lift naked crysknives, swearing to carry Muad'Dib's green-and-black standard past the stars themselves.",
                        "next": "b1_a11_e10",
                    },
                    {
                        "text": "Grey-bearded desert chiefs trade uneasy glances across the glowglobes, sensing that an Emperor's throne will eventually drink more Fremen water than all the Harkonnens ever wasted.",
                        "next": "b1_a11_e11",
                    },
                    {
                        "text": "Stilgar drops instantly to one knee with blinding fervor, and the chill down your spine confirms you just traded a frank warrior counselor for an unquestioning zealot.",
                        "next": "b1_a11_e09",
                    },
                ],
            },
            {
                "text": "Lay bare the Sardaukar troop counts and demand disciplined silence until the storm front peaks.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold figures cut straight through ecstatic chanting; every Naib bends over your sand-table to memorize ridge bearings, blast timings, and escape corridors before the wind rises.",
                        "next": "b1_a11_e11",
                    },
                    {
                        "text": "Several southern firebrands resent being lectured like Landsraad cadets, snapping that Shai-Hulud grants victory to faithful blades rather than dry arithmetic traced in stone dust.",
                        "next": "b1_a11_e09",
                    },
                    {
                        "text": "While the Naibs study your tactical map, Jessica notes two silent couriers memorizing your phrasing word for word, already turning battle orders into tomorrow's sacred scripture.",
                        "next": "b1_a11_e10",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the blinding nexus ahead and name which Naibs live only if they hold formation.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Hushed awe seals the circle as you name three unseen Sardaukar ambushes before dawn, locking every troop leader into razor obedience beneath the weight of your sight.",
                        "next": "b1_a11_e09",
                    },
                    {
                        "text": "Old Tabr veterans flinch away from your unblinking blue gaze, whispering under their breath that knowing the hour of one's death steals the wild grace from combat.",
                        "next": "b1_a11_e11",
                    },
                    {
                        "text": "Even as the Naibs submit, your oracle vision hits a smeared blind spot beside the Emperor's dais, warning that one unseen killer stands outside every branch you predicted.",
                        "next": "b1_a11_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e02",
        "title": "Refusal of the Call-Out",
        "prose": (
            "Before the glowing brazier of the war council, older Naibs demand you invoke ancient sietch law and call out Stilgar to single combat for undisputed leadership. "
            "Stilgar rises without hesitation, slipping his robe off one weathered shoulder to bare his chest to your blade, ready to spill his water so custom remains unbroken. "
            "Chani watches from the tunnel arch with clenched fists; to kill your truest friend would buy legal purity at the price of your own humanity, yet refusing custom invites tribal fracture."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Shatter the old call-out custom publicly, declaring Stilgar's counsel worth ten Imperial legions.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Astonished murmurs ripple through the cavern before Stilgar clasps your forearm in fierce gratitude, and the younger Fedaykin accept a new Duke's law forged above blood-ritual.",
                        "next": "b1_a11_e10",
                    },
                    {
                        "text": "Grey-haired traditionalists spit dryly beside their boots, warning that a leader who bends sietch law for fondness will soon bend the desert itself for imperial convenience.",
                        "next": "b1_a11_e11",
                    },
                    {
                        "text": "You spare Stilgar's body, yet his bowed neck reveals the deeper casualty: by elevating him through mercy alone, you make him your creature rather than your equal.",
                        "next": "b1_a11_e12",
                    },
                ],
            },
            {
                "text": "Draw your crysknife to test Stilgar's guard to first blood and honor custom without slaying him.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Milk-white blades ring thrice in blistering blur until a neat crimson line parts Stilgar's sleeve; satisfied elders nod while Chani exhales slowly beside the moisture seal.",
                        "next": "b1_a11_e11",
                    },
                    {
                        "text": "Stilgar intentionally drops his parry to give you his throat, forcing you to yank your stroke wide amid mocking chuckles from rival sietch chiefs watching for softness.",
                        "next": "b1_a11_e12",
                    },
                    {
                        "text": "Blood meets ritual cleanly enough to hush dissent, yet Chani's narrowed stare tells you Stilgar will never again argue freely when your eyes turn hard in council.",
                        "next": "b1_a11_e10",
                    },
                ],
            },
            {
                "text": "Turn the challenge back onto any loud-mouthed Naib who dares question Stilgar's right hand.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Not one Naib lifts a blade against Muad'Dib's bare stare; the circle snaps back into iron discipline with Stilgar standing unchallenged at your left shoulder.",
                        "next": "b1_a11_e12",
                    },
                    {
                        "text": "A scarred desert veteran from False Wall South steps forward half a pace before cooler kin haul him down, leaving a bitter seam beneath the northern flank.",
                        "next": "b1_a11_e10",
                    },
                    {
                        "text": "Fear settles the dispute faster than law ever could, and Chani touches her stillsuit collar quietly, recognizing the first glint of Harkonnen menace inside an Atreides command.",
                        "next": "b1_a11_e11",
                    },
                ],
            },
            {
                "text": "[VOICE] Command the entire council to hear why a Duke commands Naibs without stealing their water.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your low harmonic pitch locks every spine upright in the room; no man reaches for steel as your authority absorbs Fremen custom into House Atreides law cleanly.",
                        "next": "b1_a11_e10",
                    },
                    {
                        "text": "Two seasoned Reverend Mother acolytes in the rear recognize Bene Gesserit vocal compulsion and stiffen angrily, whispering that witch-tricks have no place in a Naib circle.",
                        "next": "b1_a11_e12",
                    },
                    {
                        "text": "The compulsion works so completely that Stilgar smiles like a dreaming boy, proving your Voice can bend desert loyalty far more thoroughly than any knife ever could.",
                        "next": "b1_a11_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e03",
        "title": "Seals of the Family Atomics",
        "prose": (
            "Deep inside a blast-baffled limestone vault, Fedaykin engineers roll back waxed plaz cloths to bare the dark Atreides cylinders salvaged from Caladan's armory. "
            "Under the Great Convention, turning atomics against human flesh invites immediate planetary obliteration by every Great House in the Landsraad. "
            "Yet the Shield Wall towering between your riders and Arrakeen is lifeless granite, not men. "
            "Stilgar runs a dry thumb over the radiation seal while Guild freighters drift silently above the storm clouds, calculating whether the Landsraad will honor a lawyer's distinction."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_stilgar",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Authorize the atomics strictly against the barren Shield Wall rock, keeping every blast miles from men.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sappers calibrate directional bore charges into the fault seams of the Old Gap, preserving the letter of the Great Convention while opening a storm-highway straight into Arrakeen.",
                        "next": "b1_a11_e11",
                    },
                    {
                        "text": "Old Fremen scouts grumble at off-world poison stones near sacred dunes, warning that melted glass lingers longer in desert wind than any Landsraad treaty ever lasted.",
                        "next": "b1_a11_e12",
                    },
                    {
                        "text": "Stilgar obeys without question, yet you know the Landsraad will care less about legal niceties than whether you hold the spice fields by throat once the smoke clears.",
                        "next": "b1_a11_e13",
                    },
                ],
            },
            {
                "text": "Double the yield to shatter the entire western ridge and bury the Sardaukar forward pickets.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fedaykin demolition teams rig twin cascades deep inside the basalt roots, promising a shockwave strong enough to blind every Imperial sensor across the northern basin.",
                        "next": "b1_a11_e12",
                    },
                    {
                        "text": "Stilgar catches your wrist beside the primers, warning harshly that slaying troops with forbidden fire hands the Guild and Great Houses an excuse to glass Arrakis whole.",
                        "next": "b1_a11_e13",
                    },
                    {
                        "text": "Even the fiercest raiders hush as the casings arm; by choosing overwhelming terror over precision, you announce that House Atreides now fights by Harkonnen arithmetic.",
                        "next": "b1_a11_e11",
                    },
                ],
            },
            {
                "text": "Use conventional shaped charges along the passes and keep the Family Atomics sealed as leverage.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Desert sappers nod approvingly and pack high-explosive satchels along narrow cliff stairs, keeping the basin's air clean while preserving your nuclear deterrent intact for tomorrow's parley.",
                        "next": "b1_a11_e13",
                    },
                    {
                        "text": "Your storm-scouts protest urgently that narrow passes cannot admit the giant sandworms; without a wide breach, the Coriolis gale will die before your riders reach the plain.",
                        "next": "b1_a11_e11",
                    },
                    {
                        "text": "Keeping the canisters locked satisfies Landsraad legality, yet Stilgar wonders quietly whether the Duke's son still hesitates to break Imperial rules when survival demands heresy.",
                        "next": "b1_a11_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Calculate exact seismic shear vectors to drop the Shield Wall cleanly without radioactive fallout.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You mark four deep stress fractures on the survey slate; a single low-fallout pocket blast will collapse a kilometer of granite while leaving the storm wind unpoisoned.",
                        "next": "b1_a11_e11",
                    },
                    {
                        "text": "A tense sapphire gleam in your eyes unsettles the veteran sappers, who marvel at the precision yet recoil from how effortlessly you weigh mountains and lives like numbers.",
                        "next": "b1_a11_e13",
                    },
                    {
                        "text": "The seismic projection also exposes a buried truth: the Guild already suspects you possess atomics and keeps orbital frigates high only because spice holds their throat hostage.",
                        "next": "b1_a11_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e04",
        "title": "The Guild's Silent Heighliners Overhead",
        "prose": (
            "Above the copper dusk, fifty Landsraad battle-frigates hang docked inside Spacing Guild Heighliners, their decks packed with Great House levies eager to carve Arrakis into fresh fiefs. "
            "No drop-ship descends, however, because the Navigators have stared into the melange nexus and glimpsed a black cliff where spice ends forever. "
            "In the observation cleft, an intercepted Guild comm-burst crackles with sterile panic while Baron Harkonnen's ground relays plead vainly for orbital bombardment over the desert rim."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Broadcast a brief encrypted spice-threat upward, daring the Guild to land a single Great House troop.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Orbital transponder traffic freezes instantly; the Navigators lock every Heighliner bay tight, stranding Emperor Shaddam's allies in cold vacuum while your storm rolls unopposed.",
                        "next": "b1_a11_e12",
                    },
                    {
                        "text": "Your open taunt alerts Harkonnen listening posts along the plain, giving the Baron's gunners precious minutes to shift anti-air batteries toward the southern rock rim.",
                        "next": "b1_a11_e13",
                    },
                    {
                        "text": "Holding the melange hostage proves effective, yet the Guild's terrified silence teaches them a dangerous lesson: whoever controls the Water of Death owns every empire that breathes.",
                        "next": "b1_a11_e14",
                    },
                ],
            },
            {
                "text": "Maintain total radio silence so the Navigators choke on uncertainty while the storm blinds orbit.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Without a single signal to triangulate, Guild agents aboard Shaddam's lighter panic into paralysis, refusing landing clearance even as Imperial marshals hammer their brass doors.",
                        "next": "b1_a11_e13",
                    },
                    {
                        "text": "Silence emboldens two impatient Landsraad dukes to dispatch low-orbit spy pods, forcing your picket runners to burn precious battery cells shooting down falling cameras.",
                        "next": "b1_a11_e14",
                    },
                    {
                        "text": "Leaving the sky unreadable protects your strike today, yet the absence of visible warning ensures the Great Houses will never forgive being trapped in orbit like blind cattle.",
                        "next": "b1_a11_e12",
                    },
                ],
            },
            {
                "text": "Feed false harvester-riot coordinates onto Harkonnen frequencies to pull Sardaukar reserves east of Arrakeen.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Harkonnen dispatchers swallow the bait whole; two armored troop-carriers lift off toward the eastern bled, thinning the perimeter shielding the Emperor's metallic lighter.",
                        "next": "b1_a11_e14",
                    },
                    {
                        "text": "Imperial Mentats spot the mismatched cipher cadence within minutes and tighten the central Sardaukar ring around Shaddam's camp rather than scattering across the erg.",
                        "next": "b1_a11_e12",
                    },
                    {
                        "text": "The decoy splits Harkonnen officers from Sardaukar commanders cleanly, yet the Guild intercepts both channels and recognizes Atreides cunning behind what they hoped was mere tribal chaos.",
                        "next": "b1_a11_e13",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Lock gazes across the spice-trance with the orbiting Navigators to trap them inside your nexus.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You feel the Guild minds recoil like scalded sea-creatures inside their amber gas; every Heighliner holds station in numb submission, conceding the surface of Arrakis to you.",
                        "next": "b1_a11_e12",
                    },
                    {
                        "text": "Brushing alien Navigator consciousness tears a white migraine behind your temples, reminding you that staring too hard into shared futures blurs your footing in the present storm.",
                        "next": "b1_a11_e14",
                    },
                    {
                        "text": "Within their terrified retreat you glimpse a deeper horror: the Guild already dreams of breeding a blind oracle of their own to hide tomorrow's conspiracies from Atreides eyes.",
                        "next": "b1_a11_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e05",
        "title": "Chani's Dry Grief Before the Banners",
        "prose": (
            "\"How often it is that the angry man rages denial of what his inner self is telling him.\" "
            "—from The Collected Sayings of Muad'Dib by the Princess Irulan. "
            "Inside the darkened ready-cave, Chani knots the desert sash over your stillsuit with dry, steady fingers. "
            "Your firstborn son Leto lies slain from the Sardaukar raid on the southern sietch, and four-year-old Alia sits captive in the Emperor's camp beyond the Shield Wall. "
            "Chani sheds no tears upon the stone; instead her eyes burn with clean Fremen fury as she offers your father's signet ring."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Golden_Path",
        "power": "Power_Weirding",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Hold Chani's hands in quiet grief and swear you will not let vengeance consume your mercy.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani presses her forehead briefly to yours behind the mask seal, drawing steadiness from Usul the man even as the drums of Muad'Dib thunder along the ridge.",
                        "next": "b1_a11_e13",
                    },
                    {
                        "text": "Her grip tightens until her knuckles pale; she reminds you fiercely that mercy shown to Shaddam's killers only leaves fresh Sardaukar blades waiting for tomorrow's children.",
                        "next": "b1_a11_e14",
                    },
                    {
                        "text": "Your gentle oath soothes Chani for a heartbeat, yet both of you hear the iron resonance in your voice knowing the Jihad waits just past the fallen wall.",
                        "next": "b1_a11_e15",
                    },
                ],
            },
            {
                "text": "Slip Duke Leto's hawk signet onto your thumb and vow the Sardaukar will pay tenfold in blood.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fierce desert pride flares in Chani's eyes as she fastens your crysknife sheath tight, uniting the blood-debt of Sietch Tabr with the fallen honor of House Atreides.",
                        "next": "b1_a11_e14",
                    },
                    {
                        "text": "Nearby Fedaykin hear your vow and erupt into ragged war-chants that rattle the moisture curtain, turning disciplined shock troops into ecstatic zealots craving slaughter over capture.",
                        "next": "b1_a11_e15",
                    },
                    {
                        "text": "Chani welcomes your wrath tonight, yet her fingers hesitate against the hawk ring, sensing that the avenging Duke already shares less and less with the lover of Sietch Tabr.",
                        "next": "b1_a11_e13",
                    },
                ],
            },
            {
                "text": "Speak softly of Alia's survival and focus Chani's wrath on securing the Emperor alive for leverage.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani steadies her breathing at the thought of rescuing Alia whole, shifting cleanly from raw bereavement into the lethal surgical calm of a Fedaykin flank leader.",
                        "next": "b1_a11_e15",
                    },
                    {
                        "text": "The mention of Alia's eerie calm makes Chani shiver once; even loving your sister, she doubts any four-year-old who welcomes capture still thinks like a mortal child.",
                        "next": "b1_a11_e13",
                    },
                    {
                        "text": "You promise Chani that Shaddam must live to sign away his crown, yet the cold calculation behind your consolation leaves an icy distance hanging between you.",
                        "next": "b1_a11_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e06",
        "title": "Alia's Message from the Emperor's Keep",
        "prose": (
            "A dust-caked smuggler prisoner released under Imperial flag staggers into the outpost clutching a crumpled ribbon of spice-paper bearing your sister's childlike yet terrifyingly steady script. "
            "Alia writes that she let the Sardaukar carry her straight into Emperor Shaddam's metallic lighter so she might see her brother's enemies eye to eye. "
            "Jessica turns chalk-pale reading the postscript—a sly Bene Gesserit cipher promising that the Baron's flesh sits within reach of a small, patient needle."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Trust Alia's pre-born cunning and coordinate your storm-breach to strike right as she rattles the court.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You align the demolition clock to the hour of Shaddam's afternoon audience, turning your captured four-year-old sister into a dagger already planted inside the Imperial bridge.",
                        "next": "b1_a11_e14",
                    },
                    {
                        "text": "Jessica seizes your shoulder in rare maternal terror, warning that encouraging Alia's ancestral bravado invites the roaring chorus inside her skull to swallow the child alive.",
                        "next": "b1_a11_e15",
                    },
                    {
                        "text": "The courier shivers as he recalls Alia laughing softly over dead Sardaukar, confirming that your sharpest weapon inside the hutment terrifies friend and foe alike.",
                        "next": "b1_a11_e16",
                    },
                ],
            },
            {
                "text": "Order an elite Fedaykin wedge to cut straight for the Emperor's lighter and pull Alia out first.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica releases a trembling breath as you assign twenty veteran death-commandos solely to Alia's rescue, reminding your sister she remains an Atreides child rather than an unguarded oracle.",
                        "next": "b1_a11_e15",
                    },
                    {
                        "text": "Stilgar objects brusquely that diverting your finest blade-fighters toward a single captive weakens the flank meant to crush the Sardaukar artillery before shields can reboot.",
                        "next": "b1_a11_e16",
                    },
                    {
                        "text": "Your protective resolve honors bloodline loyalty, yet reading Alia's mocking flourish again makes you wonder whether she wants rescuing at all—or already hunts the Baron alone.",
                        "next": "b1_a11_e14",
                    },
                ],
            },
            {
                "text": "Interrogate the released courier closely to test whether Baron Harkonnen planted the note as bait.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cross-checking his dry terror and the microscopic Bene Gesserit pin-pricks in the parchment proves the message genuine while yielding a clean floorplan of Shaddam's outer deck.",
                        "next": "b1_a11_e16",
                    },
                    {
                        "text": "Harsh questioning breaks the exhausted courier into incoherent babbling, wasting precious minutes while the leading edge of the Coriolis dust wall swallows the southern dunes.",
                        "next": "b1_a11_e14",
                    },
                    {
                        "text": "You confirm the note is truly Alia's, yet Jessica quietly notices an old Harkonnen cadence hidden inside the child's irony—a dark ancestral shadow stirring far too early.",
                        "next": "b1_a11_e15",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Brush Alia's pre-born awareness across the shared ancestral choir to steady her nerve.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Across forty kilometers of howling grit a silver chord answers back; Alia's laughter steadies into crisp focus, assuring you the Emperor's dome is blind to the coming blast.",
                        "next": "b1_a11_e14",
                    },
                    {
                        "text": "A tidal roar of ancient voices crashes through the link before you sever it, leaving cold sweat across your neck and Jessica gripping your elbow in alarmed silence.",
                        "next": "b1_a11_e16",
                    },
                    {
                        "text": "For half a heartbeat inside Alia's mind you taste not Reverend Mother calm, but a fat, familiar malice waiting patiently behind her childish glee like a wolf behind lace.",
                        "next": "b1_a11_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e07",
        "title": "Weather-Scouts of the Great Flat",
        "prose": (
            "Out on the wind-scoured lip of the rock ridge, Fremen weather-scouts unroll taut drum-skins and watch mercury plunge inside brass tubes. "
            "Southward across the Great Flat, a violet-brown Coriolis wall climbs three kilometers into the sky, churning sand fast enough to flay steel plate down to bright mirror. "
            "Stilgar wipes grit from his goggles and shouts over the rising whine: if you ride too early, Imperial lasguns burn the worms; too late, and even Shai-Hulud buries himself deep."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Launch the thumpers inside the storm's blinding vanguard so static strips Imperial shields first.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar grins fiercely beneath his face-flap; timing the breach to peak electrostatic charge turns Arrakis itself into your vanguard, grounding every ornithopter before a worm surfaces.",
                        "next": "b1_a11_e15",
                    },
                    {
                        "text": "Younger riders stumble in the sudden zero-visibility gust, losing two precious maker-hook rigs down the scree before veteran sandriders haul them back into formation.",
                        "next": "b1_a11_e16",
                    },
                    {
                        "text": "Chani notes quietly that using the Coriolis gale as a battering ram breaks the ancient Fremen taboo against inviting Grandfather into man-made rock ruins.",
                        "next": "b1_a11_e09",
                    },
                ],
            },
            {
                "text": "Strike ahead of the main sand-wall while visibility still lets your rocket teams pick targets.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Clear sightlines let your artillery spotters zero every grounded Sardaukar carrier before the sky closes, trading partial storm cover for surgical opening salvos.",
                        "next": "b1_a11_e16",
                    },
                    {
                        "text": "Two Imperial scout thopters escape the dust margin long enough to spot your massed riders, alerting Shaddam's outer pickets to brace before the granite falls.",
                        "next": "b1_a11_e09",
                    },
                    {
                        "text": "Stilgar accepts your off-world artillery timing without protest, yet his narrowed glance toward Chani shows he misses when Fremen trusted wind more than rangefinders.",
                        "next": "b1_a11_e15",
                    },
                ],
            },
            {
                "text": "Split the legions so Chani's hill-runners flank the cliffs while heavy worms ride the gale.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Both forces lock together like scissor blades; Chani's scouts vanish into the upper crevices to cut down fleeing officers while your riders prepare to hammer the basin floor.",
                        "next": "b1_a11_e09",
                    },
                    {
                        "text": "Dividing command across screaming static stretches runner relays thin, leaving Stilgar tense over whether the cliff troops will clear the blast rim in time.",
                        "next": "b1_a11_e15",
                    },
                    {
                        "text": "Your layered plan impresses every veteran Naib, yet placing Chani on the high granite ridge subtly shields her from the bloodiest center—a favor she notices instantly.",
                        "next": "b1_a11_e16",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Taste the copper grit and barometer drop to pinpoint the exact dead-air pocket for the worms.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Reading wind-shear by nostrils and cheekbone alone, you pick the precise twelve-minute lull inside the tempest where giant Makers answer thumpers without retreating underground.",
                        "next": "b1_a11_e15",
                    },
                    {
                        "text": "Even weathered storm-watchers blink at your certainty, testing your wind-bearing twice against their drums before admitting the off-worlder reads the erg deeper than they do.",
                        "next": "b1_a11_e09",
                    },
                    {
                        "text": "Stilgar laughs softly through his mask in fierce pride, yet Chani hears the eerie double note: your desert instinct now fuses effortlessly with inhuman prescient timing.",
                        "next": "b1_a11_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e08",
        "title": "The Baron's Suspensors Above the Basin",
        "prose": (
            "Through a long-glass lens hidden behind basalt boulders, you watch the Arrakeen plain shimmer beneath afternoon glare before the storm hits. "
            "At the center of five concentric Sardaukar perimeters rises Emperor Shaddam IV's towering silver lighter, surrounded by tethered assault frigates. "
            "A captured Guild dispatch confirms Baron Vladimir Harkonnen floats inside that metallic dome right now—fattened on treachery, displaying Beast Rabban's severed head while whispering poison into the Emperor's ear."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_harkonnen",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Mark the Baron for personal Atreides Kanly once the lighter's blast-doors yield to your sappers.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold focus steadies your pulse as you trace the main hatch bearings; every Fedaykin captain memorizes the order that Vladimir Harkonnen's neck belongs to House Atreides alone.",
                        "next": "b1_a11_e16",
                    },
                    {
                        "text": "Gurney Halleck's inkvine scar pulses dark purple beside your shoulder; he growls low that no single man owns exclusive claim to Harkonnen blood after Caladan's ruin.",
                        "next": "b1_a11_e09",
                    },
                    {
                        "text": "Claiming the Baron for yourself feels righteous, yet an uneasy prescient shimmer whispers that smaller, sharper hands inside that silver dome will reach him before you do.",
                        "next": "b1_a11_e10",
                    },
                ],
            },
            {
                "text": "Treat the Baron as bait—let his arrogance blind Emperor Shaddam while you target the troopships.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cold strategic detachment wins grim respect along the ridge; while the Baron boasts inside the pavilion, your gunners lock coordinates onto every frigate's nose-cone.",
                        "next": "b1_a11_e09",
                    },
                    {
                        "text": "Bitter Atreides survivors and desert raiders bristle at sparing the Butcher of Arrakeen even a moment's priority over metal hulls and Guild fuel manifolds.",
                        "next": "b1_a11_e10",
                    },
                    {
                        "text": "Using your grandfather's own vanity as a tactical lens proves brilliantly ruthless, though it chills your blood to see how smoothly you read Harkonnen minds from within.",
                        "next": "b1_a11_e16",
                    },
                ],
            },
            {
                "text": "Expose the Baron's secret CHOAM smuggling ledgers to the Guild agents flanking the Imperial camp.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Burned courier slips dropped by kite-glider fracture Imperial morale minutes before impact; Guild observers withdraw coolly from the Baron's side as trust curdles inside the dome.",
                        "next": "b1_a11_e10",
                    },
                    {
                        "text": "Shaddam's security chiefs intercept the drop and burn the strips unread, laughing that desert savages still imagine parchment scandals can halt five legions of Sardaukar.",
                        "next": "b1_a11_e16",
                    },
                    {
                        "text": "Even where the ledgers land, the Guild already knew every gram Harkonnen skimmed; your revelation simply tells them House Atreides intends to audit the entire Imperium next.",
                        "next": "b1_a11_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e09",
        "title": "Detonation of the Shield Wall",
        "prose": (
            "\"At the moment of the great blowing of the Shield Wall, the Fremen knew they had crossed a rim from which no caravan ever turns back into simple desert anonymity.\" "
            "—from Arrakis Awakening by the Princess Irulan. "
            "You stand masked behind an observation crag as the Coriolis darkness swallows the southern sky. "
            "Your thumb rests over the coded detonator wired down into the Old Gap's granite spine. "
            "One pulse will unleash House Atreides' Family Atomics against ancient stone, tearing a glowing wound straight through the mountain barrier guarding Emperor Shaddam IV's legions."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Trigger the blast cleanly and invoke Duke Leto's name as white fire splits the granite wall.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Blinding purple-white flame heaves the Old Gap skyward; before the shockwave even clears the ridge, howling dust pours through the glowing cleft straight onto Imperial banners.",
                        "next": "b1_a11_e17",
                    },
                    {
                        "text": "The monstrous concussion knocks two Fremen lookouts sprawling into scree, and Stilgar shields his goggles with a terse oath at the unnatural thunder of off-world fire.",
                        "next": "b1_a11_e18",
                    },
                    {
                        "text": "As the mushroom plume curls into the gale, every Guild observer in orbit records the flash, sealing the end of the ten-thousand-year truce over atomic taboo.",
                        "next": "b1_a11_e19",
                    },
                ],
            },
            {
                "text": "Fire a tight low-yield cascade so the storm itself finishes tearing the fractured cliff face open.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Granite shears cleanly along your calculated fault line; wind-borne grit floods the breach in seconds without scorching the downwind dunes or blinding your approaching sandriders.",
                        "next": "b1_a11_e18",
                    },
                    {
                        "text": "A stubborn basalt spur survives the restrained blast, narrowing the storm funnel and forcing your lead worms to shoulder violently through falling boulders.",
                        "next": "b1_a11_e19",
                    },
                    {
                        "text": "Your surgical restraint preserves the legal fiction of the Great Convention, yet Stilgar mutters that half-measures against an Emperor's stone rarely leave an enemy truly humbled.",
                        "next": "b1_a11_e17",
                    },
                ],
            },
            {
                "text": "Hold the trigger three heartbeats longer until Imperial spy-drones peak overhead, then blind them all.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The electromagnetic flash fries every low-altitude Imperial relay in one white blink, plunging Shaddam's war room into total static blindness at the exact instant the wall falls.",
                        "next": "b1_a11_e19",
                    },
                    {
                        "text": "Waiting those extra heartbeats lets a rogue crosswind whip radioactive dust sideways across your eastern vanguard, forcing riders to seal hoods tight and choke on hot grit.",
                        "next": "b1_a11_e17",
                    },
                    {
                        "text": "Your gamble strips the Emperor's eyes cleanly, yet the sudden silence on Guild relays proves someone inside the metallic lighter anticipated a breach before the flash cleared.",
                        "next": "b1_a11_e18",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Sync the detonation to the exact heartbeat a Sardaukar shield-wall cycles its capacitor grid.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You press the key at the razor instant Shaddam's generators shift phase; blast heat and Coriolis static cascade together, collapsing every perimeter shield across the plain simultaneously.",
                        "next": "b1_a11_e17",
                    },
                    {
                        "text": "Holding both timelines steady bleeds a sharp tremor through your wrist, and Stilgar catches your cloak in alarm as the blinding glare turns the dunes white.",
                        "next": "b1_a11_e19",
                    },
                    {
                        "text": "Even in triumph your oracle eye catches a dark echo across the shattered stone: once a prophet breaks the mountain barrier, nothing stops his followers from breaking worlds.",
                        "next": "b1_a11_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e10",
        "title": "Static Lightning Across the Imperial Shields",
        "prose": (
            "Through the smoking throat of the shattered Shield Wall roars a billion tons of silica wind charged like a living capacitor. "
            "Down on the Arrakeen plain, blue lightning leaps in jagged webs between Emperor Shaddam's towering lighter and the five rings of Sardaukar field generators. "
            "Holtzman barriers shriek, flicker violet, and collapse one by one as grounded Guild agents stare in horror through tinted ports while desert darkness swallows the noon sun."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_guild_tleilax",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Order lasgun teams to sweep the dying shield relays now that static discharge prevents atomic feedback.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Crimson beams slice cleanly through the grit-storm, vaporizing Shaddam's backup power pylons before Imperial engineers can throw manual switches or raise fresh canopy screens.",
                        "next": "b1_a11_e18",
                    },
                    {
                        "text": "One stubborn Sardaukar battery still hums behind an auxiliary field, forcing your gunners to snap beams dark a fraction of a second before fatal Holtzman detonation.",
                        "next": "b1_a11_e19",
                    },
                    {
                        "text": "Your cold exploitation of physics breaks Imperial doctrine cleanly, yet Harkonnen tacticians inside the hutment instantly recognize Mentat training rather than wild desert luck.",
                        "next": "b1_a11_e20",
                    },
                ],
            },
            {
                "text": "Hold all energy weapons dark and advance on foot and worm with crysknives and maula pistols.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Unburdened by glowing barrels or betrayed muzzle heat, your Fedaykin dissolve into the roaring yellow haze like desert ghosts closing unseen around blind Imperial rifles.",
                        "next": "b1_a11_e19",
                    },
                    {
                        "text": "Without heavy covering fire, the outer Sardaukar mortar pits manage three blind salvos into the gap, kicking up flaming shale across your forward flank.",
                        "next": "b1_a11_e20",
                    },
                    {
                        "text": "Fighting purely by desert steel honors the old ways completely, yet Guild observers note grimly that Fremen discipline outmatches off-world technology even inside a blind gale.",
                        "next": "b1_a11_e18",
                    },
                ],
            },
            {
                "text": "Send storm-kites towing copper wire down the wind to short-circuit the Emperor's landing deck.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Trailing filaments whip straight across the lighter's upper hull, grounding megavolts of Coriolis static through the Imperial communications mast in a shower of blue sparks.",
                        "next": "b1_a11_e20",
                    },
                    {
                        "text": "Shear gusts snap half the tethers against jagged rock teeth, sending whipping metal lines singing perilously close to your own advance scouts along the rim.",
                        "next": "b1_a11_e18",
                    },
                    {
                        "text": "The improvised lightning strike blinds Shaddam's bridge beautifully, though Baron Harkonnen's paranoid officers mistake the blue arcs for an orbital betrayal by the Spacing Guild.",
                        "next": "b1_a11_e19",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Ride the conductive grit-stream straight through the dying arc zone before backup coils recover.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Reading the ozone smell and crackling hair beneath your hood, you guide your column down the exact grounded lee where static arcs skip harmlessly over your stillsuits.",
                        "next": "b1_a11_e18",
                    },
                    {
                        "text": "A stray bolt leaps off a shattered pylon and scorches the sand beside your boot, leaving bitter copper smoke stinging inside your nose-plugs as you press forward.",
                        "next": "b1_a11_e20",
                    },
                    {
                        "text": "Passing unharmed through lightning that crippled Imperial armor cements a terrifying certainty among watching Sardaukar prisoners: the desert itself now fights under Muad'Dib's banner.",
                        "next": "b1_a11_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e11",
        "title": "Summoning the Grandfathers of the Erg",
        "prose": (
            "Behind the blasted mountain lip, the sand trembles with twenty staggered thumpers driven deep into the leeward dunes. "
            "Cinnamon ozone blasts up from the flats as colossal subterranean wakes converge out of the storm curtain—sandworms four hundred meters long, ancient kings of the deep bled. "
            "Stilgar signals the three assault wings while Chani checks the maker-hook lashings; calling Shai-Hulud to break an Emperor's army tests every ounce of desert craft you possess."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Space the thumpers in wide staggered beats so five massive Makers surface without clashing.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Five cathedral-sized rings breach the yellow dunes in clean echelon; each Fremen boarding crew plants hooks cleanly without provoking territorial worm-rage in the storm.",
                        "next": "b1_a11_e19",
                    },
                    {
                        "text": "Crosswind muffles the outer drum rhythm, delaying the western worm by critical minutes while Sardaukar star-shells begin illuminating the smoking breach ahead.",
                        "next": "b1_a11_e20",
                    },
                    {
                        "text": "Stilgar salutes your discipline with dry pride, yet Chani senses how easily sacred desert communion has become a choreographed weapon of imperial conquest.",
                        "next": "b1_a11_e21",
                    },
                ],
            },
            {
                "text": "Cluster every thumper together to drag the single largest grandfather worm out of the deep erg.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The desert splits like a breaking sea beneath a titan half a league long, inspiring ecstatic cries among the Fedaykin as green banners whip atop its towering flank.",
                        "next": "b1_a11_e20",
                    },
                    {
                        "text": "Two rival worms answer the deafening pulse together and thrash violently in the dust, hurling sand-geysers that nearly swamp your staging ledge before one yields.",
                        "next": "b1_a11_e21",
                    },
                    {
                        "text": "Summoning a leviathan purely for spectacle thrills the zealots, yet Stilgar mutters a quiet water-prayer as the sacred beast is forced toward scorched basalt.",
                        "next": "b1_a11_e19",
                    },
                ],
            },
            {
                "text": "Mount rocket-crews atop the first two worms and hold lighter scouts behind in reserve.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Heavy weapons lock tightly into woven howdah slings along the ridges of the lead Makers, turning living desert gods into unstoppable storm-screened siege platforms.",
                        "next": "b1_a11_e21",
                    },
                    {
                        "text": "Extra ordnance weight makes the boarding sprint treacherous in ankle-deep scree, bruising two veteran loaders before Stilgar's squad drags them up the moving scales.",
                        "next": "b1_a11_e19",
                    },
                    {
                        "text": "Chani checks the rocket fuses in stony silence, recognizing that strapping off-world artillery onto Shai-Hulud marks the hour Dune's wild desert begins bending to empire.",
                        "next": "b1_a11_e20",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Step down to the open sand yourself and call the lead grandfather worm by heel-cadence.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your rhythmic boot-beats ring clean through the howling gale; a colossal silver-rimmed Maker rises directly beneath your banner, answering Muad'Dib as true son of the deep desert.",
                        "next": "b1_a11_e19",
                    },
                    {
                        "text": "Sand-spray blinds your mask as the giant mouth rolls barely ten paces past your ribs, forcing a desperate prana-bindu sidestep before you catch the flank.",
                        "next": "b1_a11_e21",
                    },
                    {
                        "text": "Witnessing their Duke summon Shai-Hulud bare-footed seals the Fedaykin into fanatical unity, though Chani grips her crysknife tighter fearing how little of mortal Paul remains.",
                        "next": "b1_a11_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e12",
        "title": "Hooks into Living Cinnamon Thunder",
        "prose": (
            "Granite dust still hangs molten orange in the Old Gap as the giant sandworm surges beside your sprint line, furnace-heat radiating off its crystal-lined maw. "
            "With both fists gripping steel maker hooks, you leap into the stinging slipstream, catch the rim of a rising armor ring, and pry open the tender pink flesh beneath. "
            "Wind hammers your cheeks as the colossal body rolls upward, carrying you and Stilgar's war-banner straight into the roaring breach above Arrakeen."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Pry the ring high and steer hard into the wind's heart to hit the Sardaukar center.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The great worm tilts willingly away from grit-irritation, plowing directly through the blasted pass like a living battering ram with your green hawk pennant snapping overhead.",
                        "next": "b1_a11_e20",
                    },
                    {
                        "text": "Sharp rock-spurs torn by the atomics scrape the worm's lower belly, whipping the crest sideways so you must haul hard on both reins to hold your riders upright.",
                        "next": "b1_a11_e21",
                    },
                    {
                        "text": "Driving straight through the throat of the storm guarantees shock dominance, yet even riding Shai-Hulud you hear Alia's eerie laughter pulsing faintly from the plain ahead.",
                        "next": "b1_a11_e22",
                    },
                ],
            },
            {
                "text": "Angle along the high dune shoulder to outflank the artillery before dropping into the basin.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your flanking sweep glides past the blinded mortar pits untouched, letting your Fedaykin drop straight onto the rear lines where Imperial officers least expect desert steel.",
                        "next": "b1_a11_e21",
                    },
                    {
                        "text": "The steep rim turn stretches the worm's stride too shallow, costing momentum while two surviving Imperial assault-boats scramble to rotate their nose cannons toward your ridge.",
                        "next": "b1_a11_e22",
                    },
                    {
                        "text": "Stilgar applauds the crafty maneuver through hand-signs, yet the detour stretches the gap between you and Alia's peril inside the Emperor's metallic hutment.",
                        "next": "b1_a11_e20",
                    },
                ],
            },
            {
                "text": "Signal Stilgar to take lead reins while you stand atop the crest reading the whole battlefront.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Balanced effortlessly against hurricane gusts, you direct four flanking worm-wings by bright hand-flares, stitching the chaotic plain into a single closing snare around Shaddam.",
                        "next": "b1_a11_e22",
                    },
                    {
                        "text": "A stray Imperial shrapnel burst shreds the pennant beside your shoulder, forcing Stilgar to yank you low behind a chitin ridge before another blind salvo sweeps past.",
                        "next": "b1_a11_e20",
                    },
                    {
                        "text": "Standing high like a living statue feeds the ecstatic devotion of every rider behind you, turning battlefield command irreversibly into religious theater.",
                        "next": "b1_a11_e21",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Shift hook-tension in subtle prana-bindu rhythm to drive the worm through scorched rock unimpeded.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Every micro-shift of your wrists guides the titan smoothly around jagged glass-slabs, pouring four hundred meters of thunder straight across the Imperial camp's outer trench.",
                        "next": "b1_a11_e20",
                    },
                    {
                        "text": "The intense strain tears calluses raw beneath your gloves as the worm shudders at blast-heated stone, demanding every drop of desert balance to keep it from diving.",
                        "next": "b1_a11_e22",
                    },
                    {
                        "text": "Mastering even Shai-Hulud's instinctive terror of melted granite stuns Stilgar behind you, whispering a future where Atreides blood commands the desert's biology itself.",
                        "next": "b1_a11_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e13",
        "title": "Sardaukar Lines Under Worm-Tide",
        "prose": (
            "\"They met the Emperor's terror-troops not as rebels begging justice, but as a storm meeting dry reeds.\" "
            "—from Analysis: The Arrakeen Crisis by the Princess Irulan. "
            "Out of the blasted Shield Wall spill giant sandworms streaming green-and-black banners across the Arrakeen basin. "
            "Emperor Shaddam's vaunted Sardaukar legions whirl blindly in stinging orange dust, their Holtzman shields dead to Coriolis static while Fedaykin leap from the moving ridges crysknife-first. "
            "Stilgar's battle-cry pierces the howling sand as grey-and-gold ranks buckle before your vanguard."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Order the Fedaykin to accept Sardaukar surrenders cleanly and break their legend without wanton butchery.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stunned Bashars drop their short-swords when Fremen bind their wrists instead of slitting throats, shattering the ten-thousand-year myth of Sardaukar invincibility in living witnesses before the Landsraad.",
                        "next": "b1_a11_e21",
                    },
                    {
                        "text": "Two cornered Salusan veterans feign surrender and slash a young Tabr water-bearer across the visor, forcing Stilgar to snarl that mercy on open sand buys betrayal.",
                        "next": "b1_a11_e22",
                    },
                    {
                        "text": "Spared officers stare in hollow awe at your restraint, realizing too late that an Atreides conqueror who keeps prisoners plans to rule the Imperium rather than merely raid it.",
                        "next": "b1_a11_e23",
                    },
                ],
            },
            {
                "text": "Drive the worms straight over the center trenches so not one Sardaukar legion reforms its shield-square.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Colossal chitin segments crush armored troop-sleds into flat ribbon while Fremen raiders pour through the shattered seam, turning five Imperial legions into fleeing knots inside twenty minutes.",
                        "next": "b1_a11_e22",
                    },
                    {
                        "text": "The merciless avalanche swallows Harkonnen supply tents and Imperial med-posts alike, thickening the storm air with burning fuel and driving your flanking worms wide from the stench.",
                        "next": "b1_a11_e23",
                    },
                    {
                        "text": "Watching the Emperor's finest die like desert hares ignites wild religious frenzy across your column; Stilgar shouts Muad'Dib's name with tears running freely inside his mask.",
                        "next": "b1_a11_e21",
                    },
                ],
            },
            {
                "text": "Pin the Sardaukar flanks with staggered crysknife wedges while carving a dry corridor toward Shaddam's lighter.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your desert shock-teams lock the outer legions into brutal close-quarters duels while your personal wedge sprints unhindered down the lee of the blast trench toward the Emperor.",
                        "next": "b1_a11_e23",
                    },
                    {
                        "text": "Hard-bitten Sardaukar captains read the narrowed corridor fast and throw a ring of flame-projectors across the middle sand, scorching two lead squads before you break clear.",
                        "next": "b1_a11_e21",
                    },
                    {
                        "text": "Separating the Emperor from his legions proves tactically immaculate, yet leaving Baron Harkonnen's irregulars trapped behind the perimeter turns their panic inward toward the silver dome.",
                        "next": "b1_a11_e22",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Drop off the worm flank at blur-speed and dismantle the Sardaukar command square single-handedly.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Moving faster than sand-blind eyes can track, you sever command standards and disarm three Bursegs in seven heartbeats, collapsing the entire forward flank in contagious terror.",
                        "next": "b1_a11_e21",
                    },
                    {
                        "text": "A desperate Salusan veteran lunges blindly through your after-image and lays a hot burn across your forearm seam before Stilgar's knife ends his counterstroke.",
                        "next": "b1_a11_e23",
                    },
                    {
                        "text": "Watching their Duke ghost through elite Imperial guards turns even veteran Fedaykin pale with reverent dread; legends born from that single sprint will burn across a thousand worlds.",
                        "next": "b1_a11_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e14",
        "title": "The Sand-Blind Artillery Batteries",
        "prose": (
            "Across the churning basin floor sit the noses of twelve Imperial troop-carriers and Baron Harkonnen's heavy siege frigates, vents choked with Coriolis grit yet still trying to spin up lift-thrusters. "
            "If even one cruiser rises above the dust layer, orbital bombardment could still flatten your sietch ridges. "
            "Perched on swaying worm-crest howdahs, Fremen rocket crews await your flare to turn Shaddam's proud escape ships into glowing slag before the Baron can flee to Giedi Prime."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_harkonnen",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Fire staggered rocket salvos into every ship's nose-cone so no Imperial or Harkonnen vessel leaves Dune.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "White-hot warheads shear cleanly through twelve armored prows in rolling thunder; trapped inside grounded hulks, the Padishah Emperor and Baron Harkonnen lose their last road off Arrakis.",
                        "next": "b1_a11_e22",
                    },
                    {
                        "text": "Backblast from an exploding fuel cell blinds your eastern worm-crew, kicking up molten hull-shards that force nearby Fedaykin flat beneath their burnooses.",
                        "next": "b1_a11_e23",
                    },
                    {
                        "text": "Crippling the Imperial fleet seals Shaddam's surrender cleanly, yet the Guild agents watching from orbit record how ruthlessly House Atreides traps royal blood on barren stone.",
                        "next": "b1_a11_e24",
                    },
                ],
            },
            {
                "text": "Spare the Guild-chartered courier hulls and target only Harkonnen gunships and Sardaukar siege crawlers.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Precision strikes incinerate Harkonnen artillery while leaving Guild brass markings intact, signaling the Navigators that Muad'Dib deals in controlled leverage rather than mindless ruin.",
                        "next": "b1_a11_e23",
                    },
                    {
                        "text": "Two cunning Harkonnen gun-crews shelter directly beneath an undamaged Guild lighter, pouring rapid dart-fire into your flanking riders until sappers storm their blind side.",
                        "next": "b1_a11_e24",
                    },
                    {
                        "text": "Sparing Guild property earns cool relief in orbit, yet Fremen loaders spit angrily at sparing any metal hull that carried the Emperor's raiders onto their desert.",
                        "next": "b1_a11_e22",
                    },
                ],
            },
            {
                "text": "Direct storm-smoke canisters into the thruster intakes to choke engines intact for Fremen seizure.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Coarse mineral grit packed with resin slams into screaming turbines; every lifter shudders dead without explosion, preserving pristine starships for whatever empire rises at dusk.",
                        "next": "b1_a11_e24",
                    },
                    {
                        "text": "One Sardaukar pilot forces emergency burn anyway, roaring twenty meters skyward before stalling hard onto a supply berm and scattering burning wreckage across your flank.",
                        "next": "b1_a11_e22",
                    },
                    {
                        "text": "Capturing intact Imperial troop-carriers dazzles your officers, yet the unspoken question hangs heavy: why does a desert liberator suddenly need twelve star-going assault hulls?",
                        "next": "b1_a11_e23",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Sprint across the storm-swept apron yourself and sever the Harkonnen flagship's ignition umbilicals.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ducking beneath roaring turbine wash at inhuman speed, you slice three armored power conduits with your crysknife and leave the Baron's personal frigate dead on its struts.",
                        "next": "b1_a11_e22",
                    },
                    {
                        "text": "Superheated exhaust blisters the shoulder of your stillsuit as you roll beneath the landing skids, costing precious water-vapor before you clear the tarmac.",
                        "next": "b1_a11_e24",
                    },
                    {
                        "text": "Grounded Harkonnen deck-crews freeze in superstition at the blurred black silhouette cutting steel in hurricane sand, whispering that Duke Leto's ghost walks the basin.",
                        "next": "b1_a11_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e15",
        "title": "Weirding Blade in the Blind Gale",
        "prose": (
            "Your exhausted sandworm peels away toward the deep southern flats as you drop cleanly into a waist-deep trench ringed by grey-armored Sardaukar elite. "
            "Visibility barely stretches three arm-lengths through stinging saffron grit; no personal shield works here, leaving only nerve speed, breath discipline, and milk-white blade. "
            "Behind you Chani and Stilgar form a back-to-back wedge while six Salusan sword-masters close silently with poisoned kindjals drawn."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Step smoothly inside the lead Bashar's reach with prana-bindu economy and kill cleanly without rage.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your body moves like desert water pouring through stone; three surgical strikes drop the vanguard before the storm wind even carries away their startled breath.",
                        "next": "b1_a11_e23",
                    },
                    {
                        "text": "A seasoned Salusan captain anticipates your low pivot and clips your cheek-guard with a steel buckler before Chani drives him back with a ruthless hamstring slash.",
                        "next": "b1_a11_e24",
                    },
                    {
                        "text": "Killing so effortlessly cools your pulse to ice, and Stilgar glances once at your untroubled eyes, awed yet faintly chilled by how serene slaughter looks on Muad'Dib.",
                        "next": "b1_a11_e17",
                    },
                ],
            },
            {
                "text": "Use the whipping dust-eddying gusts to bait the Sardaukar into crossing blades with one another.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tossing dry gravel upwind mimics footsteps at their flank; blinded off-worlders lunge into empty gusts while your Fremen pair harvests them cleanly from the leeward dark.",
                        "next": "b1_a11_e24",
                    },
                    {
                        "text": "A disciplined Salusan sergeant barks a tight wheel-formation that refuses your feint, forcing a grinding blade-lock until Stilgar's reserve squad slams their rear.",
                        "next": "b1_a11_e17",
                    },
                    {
                        "text": "Chani laughs fierce approval over the fallen elite, yet you sense the storm already thinning toward the silver lighter—time is running short before Alia acts alone.",
                        "next": "b1_a11_e23",
                    },
                ],
            },
            {
                "text": "Pitch a sharp Voice command into the senior captain's chest to freeze his strike and claim his prisoners.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Two clipped syllables cut straight through the howling gale; the Sardaukar officer locks rigidly mid-lunge, letting your Fedaykin strip every blade from his bewildered squad untouched.",
                        "next": "b1_a11_e17",
                    },
                    {
                        "text": "Wind-roar fractures the top overtone of your register; the officer only staggers half a beat, forcing you to parry his desperate overhead chop inches from your brow.",
                        "next": "b1_a11_e23",
                    },
                    {
                        "text": "Capturing Salusan veterans without blood delights your tactical mind, yet Stilgar mutters low that witch-words cheat the desert dead of an honest crysknife reckoning.",
                        "next": "b1_a11_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e16",
        "title": "Guild Eyes Behind the Orbiting Haze",
        "prose": (
            "Kneeling behind a toppled Sardaukar command sled to catch your breath, you feel the air snap thin with prescient interference. "
            "Inside Emperor Shaddam's metallic hutment barely three hundred paces ahead, two Spacing Guild agents stare wildly across fractured timelines, terrified by the blinding wall of your presence. "
            "Beside them stands Princess Irulan taking dry mental notes for history—and somewhere inside that bright sphere of blindness crouches an unseen blade even your spice-trance cannot resolve."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Accept the blind spot with humility and advance by sharp Mentat terrain-reading rather than prophecy.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dropping oracle pride clears your vision immediately; you map blast-craters, guard vents, and dead firing lanes across the courtyard with crisp, unshakeable mortal clarity.",
                        "next": "b1_a11_e24",
                    },
                    {
                        "text": "Relying purely on sight leaves you half a beat slow to spot a sniping post atop the lighter's upper fin, pinning your escort behind cracked plaz for precious seconds.",
                        "next": "b1_a11_e17",
                    },
                    {
                        "text": "Walking voluntarily into an unmapped future frees you from the Guild's panic, yet it also confirms an unsettling truth: other hidden players stand immune to your gaze.",
                        "next": "b1_a11_e18",
                    },
                ],
            },
            {
                "text": "Press straight toward the metallic hutment now while the Navigators' fear paralyzes Imperial command.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your relentless pace denies Shaddam's advisors a single minute to regroup; Guild couriers scream contradictory orders over the intercom as your vanguard reaches the blast-apron.",
                        "next": "b1_a11_e17",
                    },
                    {
                        "text": "Charging straight across open tarmac draws concentrated stunner bursts from the inner guard posts, forcing two Fedaykin veterans to sacrifice their cloaks covering your sprint.",
                        "next": "b1_a11_e18",
                    },
                    {
                        "text": "Through the upper viewport you catch Irulan's cool golden gaze meeting yours without flinching, realizing the Emperor's eldest daughter already sees which crown survives tonight.",
                        "next": "b1_a11_e24",
                    },
                ],
            },
            {
                "text": "Signal your spice-bombers in the deep erg to stand ready so the Guild smells total melange ruin.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The coded pulse triggers immediate dread inside the hutment; Guild representatives physically grip Shaddam's marshals, demanding ceasefire before Muad'Dib poisons the Water of Life forever.",
                        "next": "b1_a11_e18",
                    },
                    {
                        "text": "Even Stilgar pauses sharply at your willingness to threaten Shai-Hulud's sacred breeding beds, warning through grim hand-signs that destroying spice kills Dune alongside the Guild.",
                        "next": "b1_a11_e24",
                    },
                    {
                        "text": "You prove you hold the supreme lever over civilization itself—yet wielding annihilation as currency binds you to the darkest logic of empire before you even claim the throne.",
                        "next": "b1_a11_e17",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Pierce the Guild's muddy fog to locate the exact timeline where Alia lives and Shaddam yields.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Through a narrow silver seam in the fog you witness Alia standing unharmed over a collapsing suspensor harness, fixing your exact entry angle into the Imperial lighter.",
                        "next": "b1_a11_e24",
                    },
                    {
                        "text": "Forcing the trance against two Guild minds sears iron salt across your palate and drops you to one knee for a jagged breath before you wrench free.",
                        "next": "b1_a11_e18",
                    },
                    {
                        "text": "The narrow path you lock onto saves your sister and delivers the Lion Throne, yet behind its silver lip stretches an ocean of green banners drowning billions in blood.",
                        "next": "b1_a11_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e17",
        "title": "The Emperor's Metallic Hutment",
        "prose": (
            "\"Never mistake gilded bulkheads for shelter when the desert itself leans against the outer hatch.\" "
            "—from Manual of Muad'Dib by the Princess Irulan. "
            "Out of the scouring ochre gloom rises Emperor Shaddam IV's ten-story silver lighter, its mirror hull pitted matte by Coriolis sand. "
            "Golden lion standards whip to tatters above the blast ramp while Guild agents huddle behind thick crystal ports and Princess Irulan stands calm beside her father's dais. "
            "Every surviving Sardaukar company is dead or broken; only armored alloy and royal pride still separate Muad'Dib from the Padishah Throne."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_DesertWay",
        "npc": "char_irulan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Ring the silver lighter in silent Fedaykin squads and summon Shaddam to walk out beneath the desert wind.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your amplified challenge cuts cleanly over the dying gale; inside the metallic shell, courtiers realize their fortress has become an iron coffin awaiting Muad'Dib's pleasure.",
                        "next": "b1_a12_e01",
                    },
                    {
                        "text": "Shaddam refuses to step onto desert sand like a common petitioner, buying inner-ring guards precious minutes to weld secondary bulkheads across the audience chamber.",
                        "next": "b1_a12_e02",
                    },
                    {
                        "text": "Princess Irulan watches your silent perimeter from the upper gallery and whispers softly to the Guild spies that House Corrino's reign ended the instant the wind struck.",
                        "next": "b1_a12_e03",
                    },
                ],
            },
            {
                "text": "Blow the primary pressure ramp inward with shaped charges to shatter Imperial ceremony at the threshold.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shattered gold-plated hinges crash inward into the reception deck, letting desert dust pour straight across the Emperor's woven Caladan carpets ahead of your drawn crysknives.",
                        "next": "b1_a12_e02",
                    },
                    {
                        "text": "Flying alloy splinters wound two flanking scouts and send startled Guild envoys scrambling behind diplomatic barriers, hardening Imperial resolve to fight over every corridor.",
                        "next": "b1_a12_e03",
                    },
                    {
                        "text": "Smashing the royal hatch strips Shaddam of every shred of majesty, though Irulan's cool gaze records the violence as the first brutal omen of an Atreides dynasty.",
                        "next": "b1_a12_e01",
                    },
                ],
            },
            {
                "text": "Send forward a captured Sardaukar officer carrying your father's ducal terms of parley.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Honoring Landsraad form shocks Shaddam's trembling court into immediate compliance; the Guild spokesmen compel the Emperor to unseal the outer lock before dusk falls.",
                        "next": "b1_a12_e03",
                    },
                    {
                        "text": "Desert Naibs growl darkly behind your cloak that sending noble parchment to the butcher of Duke Leto smells too faintly of old Great House softness.",
                        "next": "b1_a12_e01",
                    },
                    {
                        "text": "Irulan reads your formal clauses with sharp professional intrigue, immediately recognizing the legal architecture for a dynastic marriage bargain hidden inside your mercy.",
                        "next": "b1_a12_e02",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Cut the lighter's sand-choked atmospheric intakes so the sealed dome sweats dry desert heat inside.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Within minutes the gilded audience chamber turns airless and sweltering; pampered courtiers gasp for water while the Emperor's own engineers beg him to drop the main ramp.",
                        "next": "b1_a12_e01",
                    },
                    {
                        "text": "Scaling the pitted alloy hull in fifty-knot gusts nearly tears your cloak loose before you wedge dry sand-clogs deep into the starboard condenser louvers.",
                        "next": "b1_a12_e03",
                    },
                    {
                        "text": "Bringing Arrakis's raw thirst straight into Shaddam's throne room thrills your Fedaykin while proving to the Guild that off-world steel offers zero refuge on Dune.",
                        "next": "b1_a12_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e18",
        "title": "The Child Before the Lion Throne",
        "prose": (
            "Inside the echoing gold-trimmed dome of the metallic hutment, four-year-old Alia stands bare-headed in black Fremen aba before Emperor Shaddam IV, Princess Irulan, Reverend Mother Mohiam, and the bloated, suspensor-borne bulk of Baron Vladimir Harkonnen. "
            "Sardaukar guards flank her with nervous hands on hilts, unnerved by a toddler whose eyes burn with the ruthless ancient lucidity of a hundred Reverend Mothers. "
            "As the blast-rumble of your approaching worms shakes the floor-plates, Alia smiles sweetly and addresses the Padishah Emperor as an equal."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Let Alia speak Paul's warning in full Bene Gesserit poise, rattling the Emperor's nerve before your breach.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's crystalline child-voice delivers Muad'Dib's ultimatum with terrifying court cadence, draining color from Shaddam's cheeks and leaving Baron Harkonnen sweating heavily beneath his suspensors.",
                        "next": "b1_a12_e02",
                    },
                    {
                        "text": "Her fearless mockery pushes Reverend Mother Mohiam past icy restraint into shrill fury, drawing Sardaukar blades inches from Alia's small throat before the deck trembles again.",
                        "next": "b1_a12_e03",
                    },
                    {
                        "text": "Standing serene among killers proves Alia's brilliance, yet Jessica's distant ache inside her mind recognizes how dangerously much the child enjoys wearing a monster's mask.",
                        "next": "b1_a12_e04",
                    },
                ],
            },
            {
                "text": "Have Alia feign bewildered childish fear so Baron Harkonnen drifts closer to gloat within arm's length.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dropping her shoulders in flawless theatrical innocence lures the greedy Baron humming forward over the polished floor, bringing his bloated thigh directly within reach of her hidden sleeve.",
                        "next": "b1_a12_e03",
                    },
                    {
                        "text": "Reverend Mother Mohiam sees straight through the childish pantomime and snaps a sharp warning to Shaddam's guards, keeping the Baron hovering two paces further back.",
                        "next": "b1_a12_e04",
                    },
                    {
                        "text": "Watching a four-year-old weaponize innocence with cold theatrical precision chills even Princess Irulan, who senses an inhuman abyss opening inside the Atreides bloodline.",
                        "next": "b1_a12_e02",
                    },
                ],
            },
            {
                "text": "Have Alia confront Mohiam openly over the Sisterhood's broken breeding plan and Jessica's defiance.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Speaking secret Sisterhood cant before the entire court strips away Mohiam's stoic veil, exposing Bene Gesserit manipulation directly in front of a furious, humiliated Padishah Emperor.",
                        "next": "b1_a12_e04",
                    },
                    {
                        "text": "Mohiam slashes back with the Voice, forcing Alia to brace her tiny frame against a crushing harmonic wave that nearly buckles her knees on the steel tiles.",
                        "next": "b1_a12_e02",
                    },
                    {
                        "text": "Exposing the Sisterhood fractures Shaddam's alliance with his Truthsayer completely, though the ancient chorus inside Alia cheers a little too loudly at her mother's vindication.",
                        "next": "b1_a12_e03",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Have Alia shift into prana-bindu stillness, palming the poisoned gom jabbar unseen inside her aba.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Slowing her heartbeat to a desert viper's rhythm, Alia glides the dark needle between small fingers without a single muscle twitch betraying her to Mohiam's Truthsense.",
                        "next": "b1_a12_e02",
                    },
                    {
                        "text": "A razor-sharp Guild observer notes the sudden unnatural stillness in Alia's wrists and murmurs urgently to Shaddam, tightening the ring of armored guards around the dais.",
                        "next": "b1_a12_e04",
                    },
                    {
                        "text": "Such effortless nerve mastery in a four-year-old body seals her terrible legend forever: neither human toddler nor ordinary Reverend Mother, St. Alia of the Knife awakens whole.",
                        "next": "b1_a12_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e19",
        "title": "Mohiam's Cry of Abomination",
        "prose": (
            "Reverend Mother Gaius Helen Mohiam staggers a step back from the black-robed child, her weathered face twisted in a terror no courtier has ever witnessed upon an Imperial Truthsayer. "
            "\"Abomination!\" she shrieks into the gilded chamber, demanding Emperor Shaddam execute the pre-born Atreides immediately before the universe pays the price. "
            "Above the startled guards, Baron Vladimir Harkonnen chuckles wetly through his suspensor hum, leaning greedily toward the tiny girl to savor another Atreides ruin—unaware of what waits inside her sleeve."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Answer Mohiam's terror with calm ancestral authority, reminding the court that Paul already holds the plain.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia names the exact minute the outer hatch will buckle; Shaddam stays his executioners' blades in sudden dread, leaving Mohiam trembling and unheard beside the throne.",
                        "next": "b1_a12_e03",
                    },
                    {
                        "text": "Mohiam refuses to yield and hurls a stinging rebuke at the Emperor's spine, nearly provoking a nervous Sardaukar sergeant into striking before the floor violently lurches.",
                        "next": "b1_a12_e04",
                    },
                    {
                        "text": "Defying the ancient word 'Abomination' publicly thrills Alia's pride, yet deep behind her borrowed memories a cold warning chimes: Mohiam's terror was not entirely groundless.",
                        "next": "b1_a12_e05",
                    },
                ],
            },
            {
                "text": "Turn Alia's mockery sharply onto Baron Harkonnen's gross vanity to draw him ahead of the guards.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Naming him 'Grandfather' in a bright, poisonous trill stings the Baron's pride raw; furious and purple-faced, he floats straight across the guard line to cuff her quiet.",
                        "next": "b1_a12_e04",
                    },
                    {
                        "text": "The Baron freezes mid-glide at the impossible kinship revealed before Emperor Shaddam, his cunning Mentat instincts screaming trap just as the outer corridor sirens wail.",
                        "next": "b1_a12_e05",
                    },
                    {
                        "text": "Taunting Vladimir Harkonnen with shared blood works like bait on a hook, yet Alia feels an unsettling dark familiarity echoing inside her own skull at his voice.",
                        "next": "b1_a12_e03",
                    },
                ],
            },
            {
                "text": "Hold silent and let the concussion of Paul's assault shatter the room's discipline for you.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Without wasting a syllable, Alia waits three calm breaths until a rocket blast shakes the hull; panicked courtiers scatter, leaving the Baron stranded and undefended in her path.",
                        "next": "b1_a12_e05",
                    },
                    {
                        "text": "Silent patience gives two suspicious Imperial guards time to catch Alia by her robe shoulders, forcing a lightning prana-bindu twist to slip their iron grip cleanly.",
                        "next": "b1_a12_e03",
                    },
                    {
                        "text": "Trusting the desert storm outside over court rhetoric aligns Alia seamlessly with her brother's timing, uniting both Atreides heirs in one closing vise around House Corrino.",
                        "next": "b1_a12_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e20",
        "title": "The Gom Jabbar Beneath the Baron's Ribs",
        "prose": (
            "Alarms scream crimson through Emperor Shaddam's hutment as your Fedaykin rockets jar the ten-story frame and blow the power conduits dark into flickering amber. "
            "Sardaukar guards stumble across tilted deck-plates while Baron Vladimir Harkonnen barks frantic curses on whining suspensors. "
            "Through the chaos darts a tiny black shadow—Alia presses right beneath the Baron's gilded tunic, whispers \"Meet my grandfather,\" and snaps the Bene Gesserit gom jabbar needle straight into his flesh."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Drive the meta-cyanide needle home cleanly and vault straight past the staggered guards toward the breach.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Baron's eyes bulge wide in mute shock before his shriek rips the dome; Alia rolls smoothly beneath two wild Sardaukar swings and vanishes cleanly into the smoking corridor.",
                        "next": "b1_a12_e04",
                    },
                    {
                        "text": "A dying swipe from the Baron's jeweled fist grazes Alia's temple as his bulk pitches downward, drawing a bright crimson streak across her cheek before she breaks clear.",
                        "next": "b1_a12_e05",
                    },
                    {
                        "text": "Avenging Duke Leto with the Sisterhood's own test-needle carries cruel symmetry, yet watching Vladimir Harkonnen die eye-to-eye stamps his dying grin deep inside Alia's impressionable mind.",
                        "next": "b1_a12_e06",
                    },
                ],
            },
            {
                "text": "Twist the needle to force the Baron to hear the Atreides name as poison locks his throat.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia holds his terrified stare while whispering House Atreides' blood-reckoning, letting the entire Imperial court witness the Butcher of Arrakeen felled by the smallest hand in the room.",
                        "next": "b1_a12_e05",
                    },
                    {
                        "text": "Lingering those extra heartbeats lets a frantic Sardaukar captain hurl a stun-baton that clips Alia's shoulder, forcing her to slash free with her concealed crysknife.",
                        "next": "b1_a12_e06",
                    },
                    {
                        "text": "Savoring cruelty over clean dispatch answers Harkonnen blood with Harkonnen appetite, planting a quiet venomous seed inside Alia's ancestral chorus that years will not easily uproot.",
                        "next": "b1_a12_e04",
                    },
                ],
            },
            {
                "text": "Declare the Baron slain by the Gom Jabbar of humanity, sparing Shaddam's courtiers to freeze them in awe.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Calling the poison 'the test that kills only animals' turns Bene Gesserit doctrine inside out before Mohiam's horrified face, freezing every noble witness in superstitious paralysis.",
                        "next": "b1_a12_e06",
                    },
                    {
                        "text": "Reverend Mother Mohiam shouts furiously that a pre-born child has desecrated sacred Sisterhood ritual, rallying two loyal guards to chase Alia through the blasted airlock.",
                        "next": "b1_a12_e04",
                    },
                    {
                        "text": "Princess Irulan records every word mentally behind pale lips, grasping instantly that House Atreides now commands both the desert's terror and the Sisterhood's darkest symbols.",
                        "next": "b1_a12_e05",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Execute a blinding double-beat strike: pierce the Baron's vein and sever his suspensor belt simultaneously.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Needle and belt-wire flash in a single blurred breath; Vladimir Harkonnen crashes deadweight onto Imperial steel as his harness sparks out, leaving Alia already ten paces clear.",
                        "next": "b1_a12_e04",
                    },
                    {
                        "text": "Shorting the overloaded suspensor pack snaps a sharp violet shock up Alia's sleeve, numbing her left fingers as she sprints out through the buckling blast-doors.",
                        "next": "b1_a12_e06",
                    },
                    {
                        "text": "The sheer economy of that lethal twin stroke leaves Feyd-Rautha staring down at his dead uncle with cold, hungry realization: the Baron's throne just fell open before the duel.",
                        "next": "b1_a12_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e21",
        "title": "Death of the Baron on Failing Suspensors",
        "prose": (
            "\"In the moment the Baron fell, the glittering court of Kaitain discovered how swiftly ancient malice collapses into mere heavy meat when the desert enters the room.\" "
            "—from Conversations with Muad'Dib by the Princess Irulan. "
            "Meta-cyanide burns violet through Baron Vladimir Harkonnen's veins; his whining suspensors spit sparks and slam his enormous body face-down onto Emperor Shaddam's brass inlay. "
            "Count Fenring steps carefully clear of the spreading shadow while Feyd-Rautha's dark eyes narrow with sudden cold inheritance—and through the howling smoke outside, your sappers breach the outer lock."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Acknowledge the Baron's end without triumph and seal the Kanly blood-debt over his corpse.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Quiet gravity steadies the storm-filled threshold as you look down upon your grandfather's dead face, refusing to let Duke Leto's murder twist your victory into vulgar cruelty.",
                        "next": "b1_a12_e05",
                    },
                    {
                        "text": "Gurney Halleck spits bitterly near the dead Baron's boots, growling that clean parchment restraint cannot scrub away ten thousand dead Caladan men or Alia's stolen childhood.",
                        "next": "b1_a12_e06",
                    },
                    {
                        "text": "Closing the blood-feud calmly impresses Princess Irulan, yet across the room Feyd-Rautha smiles like a sleek hunting cat—the Harkonnen heir still demands steel.",
                        "next": "b1_a12_e07",
                    },
                ],
            },
            {
                "text": "Claim House Harkonnen's ruined assets and CHOAM shares immediately over the fallen Baron's signet.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your crisp Mentat recitation of Great House forfeiture law sends Guild bankers reaching instantly for their wax seals, stripping Giedi Prime's wealth before the corpse even cools.",
                        "next": "b1_a12_e06",
                    },
                    {
                        "text": "Feyd-Rautha steps forward with naked blade-hand trembling in fury, shouting that the Landsraad still recognizes blood-inheritance and Kanly challenge over legal robbery.",
                        "next": "b1_a12_e07",
                    },
                    {
                        "text": "Seizing Harkonnen shares secures tomorrow's treasury cleanly, yet Stilgar watches your hands over the dead tyrant's gold and wonders how fast a Prophet learns imperial accounting.",
                        "next": "b1_a12_e05",
                    },
                ],
            },
            {
                "text": "Order the Baron's body dragged into the open sand so Arrakis drinks the last water of its oppressor.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fedaykin cheer fiercely as two desert troopers haul the heavy tyrant out through the smoking breach, fulfilling every bitter sietch song sung during eighty Harkonnen years.",
                        "next": "b1_a12_e07",
                    },
                    {
                        "text": "Shaddam's noble retainers blanch in visceral horror at desert disrespect for Great House dead, hardening Landsraad fears that Fremen rule will devour every civilized convention.",
                        "next": "b1_a12_e05",
                    },
                    {
                        "text": "Giving the Baron's water to the wind delights the tribes, yet Alia tilts her small head oddly, whispering that dead tyrants rarely stay quiet merely because sand covers them.",
                        "next": "b1_a12_e06",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the shadow rising off the Baron's corpse and warn Alia against the ancestral voice inside.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Catching a cold glimpse of future decades, you grip Alia's small shoulders and seal a quiet prana-bindu ward against Harkonnen blood-echoes before she can laugh again.",
                        "next": "b1_a12_e05",
                    },
                    {
                        "text": "Alia bristles fiercely at your touch, snapping in a surprisingly deep cadence that she slays Barons rather than fearing ghosts—a flare that leaves ice along your spine.",
                        "next": "b1_a12_e07",
                    },
                    {
                        "text": "Your warning buys Alia precious years of self-command, yet the oracle sight still flickers darkly around her future Regency, hinting that blood memory sleeps lightly.",
                        "next": "b1_a12_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e22",
        "title": "Lasgun Breachers at the Imperial Hatch",
        "prose": (
            "On the scorched apron outside the Emperor's lighter, Fedaykin breachers slice glowing orange furrows around the jammed security bulkhead while howling dust dies into a gritty twilight hiss. "
            "Inside the smoking gap waits the final inner cordon of twenty golden-crested Sardaukar—veterans sworn to die on the steps of the Lion Throne rather than surrender. "
            "Stilgar grips his stained crysknife beside you while Princess Irulan's voice carries faint and steady through the slit, urging her father to lower his guards before the last blood spills."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Step first into the glowing breach alone and invite the last Sardaukar ring to lay down steel.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Seeing Duke Paul Atreides walk calm and unshielded through slag-smoke shames the exhausted Burseg into saluting once and dropping his sword, opening the throne room cleanly.",
                        "next": "b1_a12_e06",
                    },
                    {
                        "text": "Two fanatical palace guards lunge forward anyway in suicidal honor, forcing Stilgar to dive across your flank and end them sharply before their comrades surrender.",
                        "next": "b1_a12_e07",
                    },
                    {
                        "text": "Irulan exhales softly as the last blades fall, recognizing a conqueror shrewd enough to save surviving Sardaukar as future witnesses to his legitimate accession.",
                        "next": "b1_a12_e08",
                    },
                ],
            },
            {
                "text": "Unleash Stilgar's Fedaykin through the cut bulkhead to sweep the final corridor in merciless silence.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Twenty blue-eyed death-commandos pour through the molten rim like mercury; within twelve brutal heartbeats the last guard wall falls silent and Shaddam's gilded dais lies bare.",
                        "next": "b1_a12_e07",
                    },
                    {
                        "text": "Desperate close-quarters crossfire inside the narrow steel vestibule wounds three veteran Tabr fighters before Stilgar finishes the last Sardaukar officer against a golden pillar.",
                        "next": "b1_a12_e08",
                    },
                    {
                        "text": "Stepping over fresh Imperial dead announces your ruthlessness unmistakably to every courtier inside, though Irulan's chilled silence warns how deeply House Corrino will resent this hour.",
                        "next": "b1_a12_e06",
                    },
                ],
            },
            {
                "text": "Flood the inner vestibule with spice-smoke grenades to blind the guards and take them alive.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Thick cinnamon haze rolls across the gilded tiles, choking off-world lungs unused to raw desert air while your masked Fremen disarm every coughing guard without a fatal cut.",
                        "next": "b1_a12_e08",
                    },
                    {
                        "text": "The lighter's emergency scrubbers vent half the cloud back out the breach, stinging your own flankers' eyes while two armored officers slip deeper behind Shaddam's dais.",
                        "next": "b1_a12_e06",
                    },
                    {
                        "text": "Subduing the Emperor's elite with choking spice fumes carries delicious desert irony—and leaves the Guild emissaries coughing behind their veils at your mastery of melange.",
                        "next": "b1_a12_e07",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Blink through the molten doorframe ahead of the smoke and knock the Burseg's blade flying.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Before the glowing steel plate even hits the carpet, your palm strikes the commander's wrist and catches his falling sword mid-air, stunning every remaining Sardaukar into instant stillness.",
                        "next": "b1_a12_e06",
                    },
                    {
                        "text": "Radiant slag from the cut rim scorches your cloak hem as you leap clear, forcing a sharp shoulder roll across glass splinters before you rise inside their line.",
                        "next": "b1_a12_e08",
                    },
                    {
                        "text": "Stilgar halts in hushed wonder at the threshold while Princess Irulan clasps her hands tightly—neither Fremen nor Imperial legend ever prepared them for such inhuman speed.",
                        "next": "b1_a12_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e23",
        "title": "Alia Walking Out of the Sand-Smoke",
        "prose": (
            "Out of the breached hatchway drifts hot ozone and cinnamon haze—and through it walks four-year-old Alia alone, black aba dusted white with plaster, a slender crysknife tucked beside her empty gom jabbar needle. "
            "She reports Baron Vladimir Harkonnen's death in bright, matter-of-fact sentences that make hardened Fedaykin quietly touch their amulets. "
            "Stilgar bows deeply with a shiver he tries to hide; your sister saved herself and avenged your father, yet her ancient eyes look straight through mortal affection."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Kneel down to Alia's height and hold her close as your little sister before entering the throne room.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For one fragile breath the centuries lift from Alia's small shoulders; she buries her face against your dusty stillsuit neck, grateful someone still remembers she is four years old.",
                        "next": "b1_a12_e07",
                    },
                    {
                        "text": "Alia stiffens almost instantly inside your embrace and pushes gently back, scolding you in an old woman's crisp tone that the Emperor waits inside without patience.",
                        "next": "b1_a12_e08",
                    },
                    {
                        "text": "Stilgar watches your tenderness with quiet relief, yet he notices Alia's left hand never once releases the crysknife hilt while resting against your shoulder.",
                        "next": "b1_a12_e01",
                    },
                ],
            },
            {
                "text": "Greet Alia solemnly as St. Alia of the Knife, honoring her victory openly before the gathered Naibs.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A hushed roar of religious awe sweeps the Fedaykin ranks as Naibs kneel to the small blood-speckled child, weaving your sister permanently into the living liturgy of Muad'Dib.",
                        "next": "b1_a12_e08",
                    },
                    {
                        "text": "Stilgar hesitates a heartbeat before bending his knee, troubled by how swiftly desert respect for a brave girl mutates into fearful worship of an uncanny saint.",
                        "next": "b1_a12_e01",
                    },
                    {
                        "text": "Alia drinks in the warriors' terror with sparkling eyes, and a cold prescient twinge tells you that crowning a pre-born child with temple titles invites catastrophe years ahead.",
                        "next": "b1_a12_e07",
                    },
                ],
            },
            {
                "text": "Ask Alia crisply who still stands beside Shaddam inside—especially the Guild agents and Count Fenring.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia ticks off every player in crisp Mentat inventory—the trembling Emperor, furious Mohiam, hungry Feyd-Rautha, two terrified Guildsmen, and one quiet deadly man your sight missed.",
                        "next": "b1_a12_e01",
                    },
                    {
                        "text": "Her tiny chin lifts in faint hurt at being debriefed like a scout rather than greeted as kin, leaving a cool briskness in her clipped final warnings.",
                        "next": "b1_a12_e07",
                    },
                    {
                        "text": "Treating Alia as an adult tactician yields priceless intelligence about Count Fenring's silent presence, confirming the unmapped blind spot waiting just beyond the smoking doors.",
                        "next": "b1_a12_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a11_e24",
        "title": "Threshold of the Padishah Throne Room",
        "prose": (
            "Grit settles softly across Baron Harkonnen's upturned face as you, Stilgar, and your Fedaykin vanguard cross the broken threshold of Emperor Shaddam IV's metallic pavilion. "
            "At the top of five hammered-gold steps sits the Padishah Emperor in grey Sardaukar dress uniform, flanked by pale Princess Irulan, snarling Reverend Mother Mohiam, sleek Feyd-Rautha, and two Spacing Guild representatives whose spice-veiled eyes widen in mortal dread. "
            "The battle for Arrakeen is won; the duel for the entire Imperium begins with your first step forward."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Fix your first glare upon the two Guild agents, announcing your absolute power to destroy the spice.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Both Guild emissaries flinch violently as their concealed spice-lenses flash pale; they know before Shaddam even speaks that Muad'Dib holds the ultimate leash around human star-travel.",
                        "next": "b1_a12_e08",
                    },
                    {
                        "text": "Emperor Shaddam rises crimson-faced at being ignored in favor of mere navigators, snapping furiously that a desert rebel still answers to Imperial majesty and Landsraad steel.",
                        "next": "b1_a12_e01",
                    },
                    {
                        "text": "By addressing the true masters of the Imperium first, you strip away ten millennia of Corrino illusion—and Irulan silently takes her measure of the new Emperor.",
                        "next": "b1_a12_e02",
                    },
                ],
            },
            {
                "text": "Salute Emperor Shaddam IV with grave ducal irony and offer the terms that spare his bloodline.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your measured Atreides formality echoes hauntingly like Duke Leto's voice across the smoky dome, cracking Shaddam's proud composure and pulling Irulan's keen attention straight to you.",
                        "next": "b1_a12_e01",
                    },
                    {
                        "text": "Feyd-Rautha lets out a sharp, mocking laugh beside the golden steps, deriding noble pleasantries while his hand inches toward the poisoned twin blades beneath his tunic.",
                        "next": "b1_a12_e02",
                    },
                    {
                        "text": "Offering mercy cloaked in court protocol buys legitimacy before the Great Houses, yet Stilgar grips his crysknife behind you wondering whether Dune's prophet just became a Corrino.",
                        "next": "b1_a12_e08",
                    },
                ],
            },
            {
                "text": "Scan every witness in cold silence—especially the quiet nobleman standing outside your prescient vision.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unhurried silence stretches across the hall until nerves snap; Count Hasimir Fenring meets your gaze with an assassin's polite nod, confirming the hidden blind spot at last.",
                        "next": "b1_a12_e02",
                    },
                    {
                        "text": "Reverend Mother Mohiam seizes the pause to hiss a bitter curse across the carpet, forcing you to brace your vocal control before she rallies the faltering court.",
                        "next": "b1_a12_e08",
                    },
                    {
                        "text": "Seeing clearly what prophecy hid steadies your nerve for the final reckoning ahead: between the Guild, Mohiam, Feyd-Rautha, and Fenring, the knife-edge of history still waits.",
                        "next": "b1_a12_e01",
                    },
                ],
            },
        ],
    },
]

