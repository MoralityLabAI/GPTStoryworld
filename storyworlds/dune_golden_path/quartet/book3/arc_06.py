"""Book III (Children of Dune) · Arc 06: Abduction to Salusa Secundus, Farad'n's Prana-Bindu, Wensicia's Banishment & Harq al-Ada.

24 bespoke SweepWeave 0.1.9 encounters (b3_a06_e01 .. b3_a06_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b3_a06_e01",
        "title": "Ornithopter at the Spice-Gate",
        "prose": (
            "\"When loyalty splits between the living flesh and the haunted name it wears, a swordmaster must wound the throne to preserve the house.\" "
            "—from the Mentat Notebooks of Duncan Idaho. "
            "Red dust lashes the Keep's eastern landing apron while Qizarate bells clamor through the darkened alleys of Arrakeen. "
            "Duncan Idaho steps from behind an idling courier ornithopter in Alia's own crimson guard-cloak, steel-gray eyes locked upon Lady Jessica's escort. "
            "His hand hovers near his crysknife sheath as two temple wardens hurry down the steps behind her."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Signal Duncan with the old Caladan battle-cant to seize the shuttle before the wardens close.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan catches the subtle finger-sign instantly, felling both temple wardens with blunt hilt strikes before guiding Jessica cleanly into the roaring ornithopter hold.",
                        "next": "b3_a06_e09",
                    },
                    {
                        "text": "One warden recognizes the antique gesture and triggers a belt-beacon, forcing Duncan to shear the mooring line under stinging dart-fire as the wings beat upward.",
                        "next": "b3_a06_e10",
                    },
                    {
                        "text": "Mid-sprint toward the hatch, Jessica notices Duncan's eyes never once flicker back toward Alia's tower, proving his grief over his wife has already calcified into cold resolve.",
                        "next": "b3_a06_e11",
                    },
                ],
            },
            {
                "text": "Stage a loud public abduction so Alia's priests blame rogue Corrino raiders instead of treason.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica cries out in calculated outrage while Duncan plays the ruthless kidnapper, leaving stunned witnesses convinced a foreign House stole the Reverend Mother from under Alia's nose.",
                        "next": "b3_a06_e10",
                    },
                    {
                        "text": "A zealous priest charges recklessly to claim martyrdom, and Duncan must break the man's collarbone in the grit before Jessica can scramble past the closing bulkhead.",
                        "next": "b3_a06_e11",
                    },
                    {
                        "text": "Even while feigning terror for the spies along the parapet, Jessica senses Duncan's grip tremble once, betraying how bitterly he hates wearing a traitor's mask before Fremen eyes.",
                        "next": "b3_a06_e09",
                    },
                ],
            },
            {
                "text": "Confront Duncan on the tarmac and demand proof that Alia truly signed an execution warrant.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan thrusts a scorched ridulian strip bearing Alia's private wax seal into Jessica's palm, his clipped Zensunni breathing silencing every lingering maternal doubt she tried to shelter.",
                        "next": "b3_a06_e11",
                    },
                    {
                        "text": "Those precious heartbeats of argument allow temple guards to ring the apron with maula pistols, turning an orderly escape into a breathless corkscrew climb through blowing grit.",
                        "next": "b3_a06_e09",
                    },
                    {
                        "text": "Examining the warrant beneath cockpit amber light, Jessica recognizes an archaic Harkonnen syntax coiled beneath Alia's handwriting, confirming the Baron already speaks through her daughter's pen.",
                        "next": "b3_a06_e10",
                    },
                ],
            },
            {
                "text": "[MENTAT] Calculate guard rotation blind spots and reroute the ornithopter's transponder through smugglers' corridors.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Locking onto a four-minute radar shadow between watchtowers, you feed false spice-freight codes to the tower while Duncan lifts off without a single alarm bell sounding.",
                        "next": "b3_a06_e09",
                    },
                    {
                        "text": "An unscheduled Qizarate patrol crosses the windward dune, forcing Duncan to drop low along the rock wall until hot sand scours the belly plates in a blinding hiss.",
                        "next": "b3_a06_e10",
                    },
                    {
                        "text": "The smuggler frequencies answer suspiciously fast, hinting that a hidden hand inside the Regency itself cleared your vector out of Arrakeen to keep Jessica alive off-world.",
                        "next": "b3_a06_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e02",
        "title": "The Stolen Signet of the Mentat",
        "prose": (
            "Above the amber dust-plume of Arrakeen, the cabin shudders as Duncan banks the stolen ornithopter toward the northern smugglers' escarpment. "
            "Ozone and heated oil thicken the cramped air between the seats. "
            "Without turning from the quivering horizon instruments, Duncan drops a deadened communication cylinder into Jessica's lap alongside Alia's own onyx signet ring. "
            "His voice emerges flat and metallic, stripped of comfort: he explains that House Corrino waits beyond orbit, and that Alia's bedroom now echoes with a dead Baron's laughter."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Accept Salusa Secundus as the sharpest anvil and begin drafting leverage over House Corrino.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan nods once with grim relief, laying out Wensicia's weakness and young Farad'n's hunger for discipline while the stratosphere deepens to bruised violet overhead.",
                        "next": "b3_a06_e10",
                    },
                    {
                        "text": "Jessica bristles at surrendering Arrakis to Alia's madness even briefly, and her sharp rebuttal sparks a raw flare of wounded loyalty across Duncan's Mentat stillness.",
                        "next": "b3_a06_e11",
                    },
                    {
                        "text": "Turning the onyx signet between her thumb and forefinger, Jessica catches a trace of sweet narcotic oil from Javid's censers, realizing Alia's court is being steered from within.",
                        "next": "b3_a06_e12",
                    },
                ],
            },
            {
                "text": "Order Duncan to veer back toward Sietch Tabr to snatch Ghanima and Leto from danger.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan lays bare Stilgar's locked wards and the twins' own terrifying vigilance, convincing Jessica that returning tonight would only hand Alia three hostages instead of none.",
                        "next": "b3_a06_e11",
                    },
                    {
                        "text": "He refuses flatly with hands braced on the control yoke, warning that sentimentality over grandchildren will shatter the only counter-move left against Corrino assassins.",
                        "next": "b3_a06_e12",
                    },
                    {
                        "text": "A strange hush falls over the cockpit when Duncan mutters that the twins already foresaw this flight, suggesting Jessica is moving along a board nine-year-old minds arranged.",
                        "next": "b3_a06_e10",
                    },
                ],
            },
            {
                "text": "Probe Duncan's Zensunni reserve to test whether Tleilaxu conditioning still tugs at his loyalty.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan meets your clinical gaze without flinching, reciting the exact instant Hayt died inside Sietch Tabr and proving his treason against Alia springs purely from Atreides honor.",
                        "next": "b3_a06_e12",
                    },
                    {
                        "text": "His jawline hardens against Bene Gesserit scrutiny, snapping that a ghola who chose mortality twice owes no witch a tour through his scars while interceptor wings hunt them.",
                        "next": "b3_a06_e10",
                    },
                    {
                        "text": "Beneath his immaculate calm, a fleeting tremor in his left temple betrays lingering love for the girl Alia used to be—a fracture enemies could yet exploit.",
                        "next": "b3_a06_e11",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Counter the interceptor lock by seizing the auxiliary trim with prana-bindu reflex precision.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your hands move faster than the mechanical damper, snapping the wings into a knife-edge slipstream dive that leaves Alia's pursuit craft blinded inside a thermal shear.",
                        "next": "b3_a06_e10",
                    },
                    {
                        "text": "The brutal negative-gee turn strains the riveted spar to a metallic shriek, bruising Jessica's shoulder against the harness while Duncan fights to level the quivering tail.",
                        "next": "b3_a06_e11",
                    },
                    {
                        "text": "In the stunned heartbeat after clearing the interceptors, Duncan realizes the chasing pilot held fire deliberately—proof that half the Regency air-wing already doubts St. Alia's decrees.",
                        "next": "b3_a06_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e03",
        "title": "Smuggler's Berth in Orbit",
        "prose": (
            "Far beyond Arrakis's rust-colored limb, the smuggler lighter docks inside a rust-streaked Spacing Guild courier cradle where chilled air smells of melange vapor and hydraulic grease. "
            "A tall Guild factor with pale blue-rimmed eyes inspects the forged diplomatic seal while two silent Steersman aides hover near the hatch controls. "
            "Every minute spent haggling over spice tariffs risks a Regency orbital picket tracing your beacon. "
            "Duncan stands one pace behind Jessica's shoulder, thumbs tucked casually inside his sash where steel sleeps."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Offer the Guild factor discreet intelligence on Alia's unstable spice-quotas in trade for immediate fold-space.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The factor's pupils dilate at the prospect of unstable Arrakeen shipments, stamping your Salusan transit chit immediately and sealing the berth doors against imperial patrols.",
                        "next": "b3_a06_e11",
                    },
                    {
                        "text": "He sneers at rumors from an exiled concubine and demands double standard melange weight, forcing Duncan to part with his emergency spice-pouch before the clamps unlock.",
                        "next": "b3_a06_e12",
                    },
                    {
                        "text": "Watching the aides exchange micro-nods, you realize the Guild already knows Arrakis's desert is shrinking—and hopes House Corrino can crack the Atreides monopoly.",
                        "next": "b3_a06_e13",
                    },
                ],
            },
            {
                "text": "Invoke the ancient Bene Gesserit hospitality covenant to claim sealed passage without registry logs.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Recognizing the Wallach IX cant phrase, the factor bows stiffly and clears an unlogged berth aboard the next heighliner bound for Gamma Waiping and Salusa Secundus.",
                        "next": "b3_a06_e12",
                    },
                    {
                        "text": "The Guild official coldly reminds Jessica that Sisterhood privileges withered under Muad'Dib's throne, delaying clearance until an armed picket sweeps ominously close to the hull.",
                        "next": "b3_a06_e13",
                    },
                    {
                        "text": "Your use of the secret Sisterhood rubric triggers a subtle blink from a deck clerk, proving Wallach IX already maintains watchers along the Salusan courier route.",
                        "next": "b3_a06_e11",
                    },
                ],
            },
            {
                "text": "Let Duncan intimidate the berth crew with cold Mentat certainty while you watch the Steersman aides.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan names the exact smuggler captain who owes him blood-debt on Tupile, cowing the berth handlers into dropping the privacy curtain and engaging the transfer tug.",
                        "next": "b3_a06_e13",
                    },
                    {
                        "text": "Steel threats draw two silent Guild security stunners from the recessed bulkheads, forcing Jessica to step between them and talk down a fatal orbital standoff.",
                        "next": "b3_a06_e11",
                    },
                    {
                        "text": "While Duncan draws every eye, you notice the Steersman aides flinch at the mere mention of Arrakis's children—the navigators can no longer see clearly around the twins.",
                        "next": "b3_a06_e12",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch a razor-thin harmonic into the factor's inner ear to compel immediate unlogged clearance.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "A single low-register command slips beneath the factor's bureaucratic poise; his hand stamps the blind transit wafer and signals launch before his conscious mind registers obedience.",
                        "next": "b3_a06_e11",
                    },
                    {
                        "text": "Trained against courtly manipulation, the factor jerks backward with watering eyes and triples the security escort, though he still clears departure to rid his deck of a witch.",
                        "next": "b3_a06_e12",
                    },
                    {
                        "text": "The Voice bites cleanly, yet the factor whispers an unprompted warning about a blind Preacher shaking Arrakeen—a rumor already unsettling Guild spice futures across ten sectors.",
                        "next": "b3_a06_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e04",
        "title": "Folded Space and the Mother's Silence",
        "prose": (
            "Inside the windowless belly of the Guild heighliner, gravity settles into a sterile hum while star-distances fold without sound. "
            "Lady Jessica sits cross-legged on a steel bunk, her fingers resting over an empty brass tea-cup as Duncan paces three measured steps between bulkhead and hatch. "
            "Neither speaks Alia's name aloud, yet the girl's laughter seems to cling to the recycled air like burnt spice. "
            "For the first time since Caladan, Jessica must confront what her own ambition and the Bene Gesserit breeding plan left behind on Dune."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Acknowledge aloud to Duncan that your own Water of Life ordeal doomed Alia before birth.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan stops pacing and lowers his gaze in quiet respect, answering that shared guilt can either paralyze them or forge the discipline needed to save Alia's nephew and niece.",
                        "next": "b3_a06_e12",
                    },
                    {
                        "text": "His grief snaps sharper than expected; he reminds Jessica that she fled back to Caladan's green rains while Alia stood alone against a roaring chorus of ancestors.",
                        "next": "b3_a06_e13",
                    },
                    {
                        "text": "Admitting the wound unlocks a quiet realization between them: Jessica intends to train Farad'n not merely as a political check, but as penance for every Atreides ruin.",
                        "next": "b3_a06_e14",
                    },
                ],
            },
            {
                "text": "Enforce cold Bene Gesserit detachment and steer Duncan back to Salusan court dossiers.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Discipline seals the breach in the cabin air; Duncan recites Wensicia's tax shortfalls and Farad'n's reading habits until both minds sharpen back into statecraft tools.",
                        "next": "b3_a06_e13",
                    },
                    {
                        "text": "Duncan's jaw tightens at the Sisterhood chill, muttering that a mother who reduces her own daughter to a ledger column risks breeding another monster on Salusa Secundus.",
                        "next": "b3_a06_e14",
                    },
                    {
                        "text": "Even while reviewing Corrino genealogies with icy poise, Jessica catches her left hand silently tracing the prayer-gesture Chani once taught the twins in Sietch Tabr.",
                        "next": "b3_a06_e12",
                    },
                ],
            },
            {
                "text": "Ask Duncan honestly whether he intends to die on Arrakis once Jessica is safe on Salusa.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A faint, tragic smile touches Duncan's mouth as he admits a ghola's life only matters when spent to break a stalemate too stiff for living men to bend.",
                        "next": "b3_a06_e14",
                    },
                    {
                        "text": "He brushes the question aside with brisk swordsman humor, insisting he has survived Harkonnen blades and Tleilaxu tanks without taking suicide advice from his Duke's lady.",
                        "next": "b3_a06_e12",
                    },
                    {
                        "text": "The half-second pause before Duncan answers confirms Jessica's bleak suspicion: he has already calculated the exact insult required to make Stilgar draw steel upon him.",
                        "next": "b3_a06_e13",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Walk the quiet corridors of ancestral memory to separate Reverend Mother wisdom from Harkonnen dread.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Anchored by Ramallo's arid stillness, you shut the door on ancestral clamor and surface with crystal clarity on how to inoculate Farad'n against dynastic delusion.",
                        "next": "b3_a06_e12",
                    },
                    {
                        "text": "A mocking echo of Baron Vladimir Harkonnen brushes the fringe of your maternal line, leaving cold sweat along Jessica's spine before prana-bindu breath restores silence.",
                        "next": "b3_a06_e13",
                    },
                    {
                        "text": "Deep in the dark archive of past Reverend Mothers, you uncover an older Sisterhood warning: a Corrino heir taught true balance might outgrow Wallach IX entirely.",
                        "next": "b3_a06_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e05",
        "title": "Iron Skies of Salusa Secundus",
        "prose": (
            "\"Salusa Secundus was never meant to be forgiven; it was forged to remind emperors how easily luxury softens bone.\" "
            "—from Princess Irulan's Salusan Notebooks. "
            "Sulfurous sleet streaks the viewport as the Corrino shuttle drops through bruised cloud-decks toward black basalt cliffs. "
            "Below, House Corrino's ancestral citadel crouches amid cinder plains where Sardaukar platoons march in grey rain without cloaks. "
            "On the landing apron, Princess Wensicia's gilded banners snap against wind that smells of wet iron and crushed slate, while armed honor-guards close a tight crescent around the ramp."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Descend the ramp with serene Bene Gesserit poise as though inspecting a vassal estate.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica's unhurried grace unsettles the Sardaukar line more deeply than bluster, turning Wensicia's triumphal reception into an awkward salute before a living legend of Dune.",
                        "next": "b3_a06_e13",
                    },
                    {
                        "text": "A sharp-tongued Corrino herald shouts an insolent reminder of Shaddam's exile, trying to bait Jessica into breaking composure beneath the stinging rain.",
                        "next": "b3_a06_e14",
                    },
                    {
                        "text": "From the upper parapet, a slender young man in plain wool watches every step Jessica takes—Farad'n already studying the weapon his mother foolishly imported.",
                        "next": "b3_a06_e15",
                    },
                ],
            },
            {
                "text": "Walk beside Duncan in open desert bearing so the Sardaukar feel Fremen contempt in their bones.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The older legionnaires stiffen at the unmistakable stride of Arrakis veterans, remembering in their sinews how Fremen blades broke three legions on the plain of Arrakeen.",
                        "next": "b3_a06_e14",
                    },
                    {
                        "text": "Younger Sardaukar officers sneer and tighten grips on bronze sword-hilts, escalating courtyard tension until Bashar Tyekanik barks a harsh order to hold formation.",
                        "next": "b3_a06_e15",
                    },
                    {
                        "text": "Across the slick flagstones, you spot subtle wear patterns on the Sardaukar boots—these troops train relentlessly, yet their ceremonial armor hides shrinking off-world supply budgets.",
                        "next": "b3_a06_e13",
                    },
                ],
            },
            {
                "text": "Deliver Irulan's sealed private courtesy note to the Corrino steward before greeting Wensicia.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The elder steward's eyes widen at Irulan's childhood cipher; he bows low and quietly routes Jessica's baggage away from Wensicia's most intrusive inspection clerks.",
                        "next": "b3_a06_e15",
                    },
                    {
                        "text": "Wensicia's watchful chamberlain intercepts the wax envelope with chilly palace efficiency, insisting every private communication arriving from Arrakis must pass through the Regent-mother's personal scrutiny first.",
                        "next": "b3_a06_e13",
                    },
                    {
                        "text": "The steward's nervous glance toward the high gallery reveals a fractured household: half the old Corrino retainers still revere Irulan's judgment far above her younger sister's schemes.",
                        "next": "b3_a06_e14",
                    },
                ],
            },
            {
                "text": "[MENTAT] Audit the citadel's defensive sightlines, legion headcount, and storm-drain acoustics during the courtyard march.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "By the time you reach the basalt portico, you have mapped every sniper slit, measured Tyekanik's true active strength, and noted three neglected sally ports along the cliff.",
                        "next": "b3_a06_e13",
                    },
                    {
                        "text": "Tyekanik catches your rapid eye-sweep over his gun placements and deliberately alters the escort path through a windowless corridor to deny further reconnaissance.",
                        "next": "b3_a06_e14",
                    },
                    {
                        "text": "Your headcount uncovers a glaring discrepancy in the barracks smoke-plumes: Wensicia is bleeding Sardaukar stipends to fund secret off-world mercenaries and exotic beasts.",
                        "next": "b3_a06_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e06",
        "title": "Wensicia's Velvet Gallery",
        "prose": (
            "Gold lion tapestries and heated braziers banish the Salusan chill inside Princess Wensicia's private gallery, where spiced wine gleams in crystal ewers. "
            "Wensicia lounges beneath a portrait of Shaddam IV, diamonds trembling at her throat as she greets Jessica with theatrical warmth. "
            "She speaks casually of hospitality, dynastic reconciliation, and the unfortunate instability gripping Arrakeen—all while watching Jessica's hands for any flicker of fear. "
            "Beside the hearth stands Farad'n, silent in dark unadorned tunic, observing his mother's performance with uneasy intensity."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Accept the role of Farad'n's tutor on the explicit condition of unbroken private instruction.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Wensicia smiles greedily, mistaking your condition for prideful vanity, and grants you exclusive hours with her son while Farad'n's gaze sharpens with sudden quiet interest.",
                        "next": "b3_a06_e14",
                    },
                    {
                        "text": "Wensicia balks at excluding her own spies from the training rooms, sparking a sharp duel of courtly barbs before Farad'n himself speaks up to endorse your terms.",
                        "next": "b3_a06_e15",
                    },
                    {
                        "text": "As Wensicia signs the tutor's writ, Jessica notices her glance smugly toward a bronze lion-sconce—confirmation that listening tubes already honeycomb the stone ceilings above.",
                        "next": "b3_a06_e16",
                    },
                ],
            },
            {
                "text": "Needle Wensicia gently about the foolishness of sending crude jungle predators against Atreides children.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Color drains from Wensicia's cheeks for half a heartbeat before court makeup hides it, while Farad'n goes utterly still beside the hearth, his suspicion newly ignited.",
                        "next": "b3_a06_e15",
                    },
                    {
                        "text": "Stung by the veiled accusation, Wensicia snaps her fingers for guards to restrict Jessica's quarters, warning that prisoners on Salusa Secundus earn every breath they draw.",
                        "next": "b3_a06_e16",
                    },
                    {
                        "text": "Wensicia's hasty denial proves far too rehearsed; Jessica reads in the woman's fluttering throat-pulse that the Laza tigers are already aboard a shuttle bound for Dune.",
                        "next": "b3_a06_e14",
                    },
                ],
            },
            {
                "text": "Ignore Wensicia's barbs and address Farad'n directly about Irulan's historical chronicles of power.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n steps away from the fire with genuine curiosity, quoting a passage from his aunt's banned essays that leaves Wensicia fuming at being eclipsed in her own hall.",
                        "next": "b3_a06_e16",
                    },
                    {
                        "text": "Wensicia slices across the conversation with brittle laughter, reminding her son that historians merely sweep up dust left behind by rulers willing to seize crowns.",
                        "next": "b3_a06_e14",
                    },
                    {
                        "text": "In the brief glance Farad'n shares with Jessica, she sees no thirst for Shaddam's gilded throne—only a scholar's quiet dread of repeating his family's bloody errors.",
                        "next": "b3_a06_e15",
                    },
                ],
            },
            {
                "text": "[VOICE] Slip a velvet undertone of maternal shame beneath your courtesy to expose Wensicia's vanity before Farad'n.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Touched by the calibrated resonance, Wensicia blurts a boast about restoring Corrino supremacy by any blade necessary, stripping away her polished mask right in front of her son.",
                        "next": "b3_a06_e14",
                    },
                    {
                        "text": "Wensicia's Bene Gesserit-trained sisterhood instincts catch the subtle pitch-shift late; she slams down her goblet and orders you escorted out before another syllable lands.",
                        "next": "b3_a06_e15",
                    },
                    {
                        "text": "While Wensicia bristles at the invisible hook, Farad'n leans slightly forward—not hypnotized, but fascinated by the exact vocal mechanics you just deployed across the room.",
                        "next": "b3_a06_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e07",
        "title": "Tyekanik at the Basalt Gate",
        "prose": (
            "Storm-lamps hiss in the wet courtyard outside the barracks where Bashar Tyekanik bars Duncan Idaho's path with four silent Sardaukar subalterns. "
            "Rain beads along Tyekanik's scarred cheeks and the unadorned silver insignia at his collar. "
            "Between two career soldiers, courtly fictions melt fast: Tyekanik asks bluntly why an Atreides swordmaster delivered Paul Muad'Dib's mother into Corrino hands like a sack of trade-spice, and whether Duncan expects to walk off Salusa Secundus alive."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Speak swordsman to swordsman and admit that Alia's madness threatens both Houses equally.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tyekanik's hand eases off his pommel by half an inch; soldierly candor cuts deeper than diplomacy, earning Duncan grudging freedom of the outer parapet walks.",
                        "next": "b3_a06_e15",
                    },
                    {
                        "text": "The Bashar scoffs at Atreides internal rot, insisting a disciplined Sardaukar cares nothing for witch-feuds except how quickly they reopen the road back to Kaitain.",
                        "next": "b3_a06_e16",
                    },
                    {
                        "text": "As Tyekanik grunts dismissal, his eyes betray uneasy respect for Jessica's arrival—the Bashar already distrusts Wensicia's parlor assassins and hungers for a real commander.",
                        "next": "b3_a06_e09",
                    },
                ],
            },
            {
                "text": "Bait Tyekanik's Sardaukar pride to gauge how quickly the legion responds to Wensicia's private orders.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Provoked into sharp candor, Tyekanik declares his oath belongs to the Corrino heir rather than a scheming widow, revealing the exact fault line inside the garrison.",
                        "next": "b3_a06_e16",
                    },
                    {
                        "text": "Two subalterns snap steel half out of scabbards before Duncan shifts weight, leaving the courtyard humming with lethal hostility that forces a terse retreat.",
                        "next": "b3_a06_e09",
                    },
                    {
                        "text": "Tyekanik's restraint under insult reveals unexpected discipline: Farad'n has quietly cultivated a veteran general who will not spill blood merely to flatter Wensicia's pride.",
                        "next": "b3_a06_e15",
                    },
                ],
            },
            {
                "text": "Hand Tyekanik a sealed training schedule signed by Farad'n to assert your protected courier status.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Recognizing his prince's stark, unembellished cipher beneath the storm-lamp, Bashar Tyekanik salutes curtly and parts his Sardaukar ranks, silently acknowledging that Farad'n's authority already outweighs palace gossip.",
                        "next": "b3_a06_e09",
                    },
                    {
                        "text": "The Bashar inspects the wax seal twice with narrow suspicion, warning Duncan that one unannounced step near the armory will end this truce in red rain.",
                        "next": "b3_a06_e15",
                    },
                    {
                        "text": "Tyekanik folds the parchment with surprising reverence, proving the prince has been quietly building an independent chain of command right beneath Wensicia's gilded nose.",
                        "next": "b3_a06_e16",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Deflect a testing subaltern's lunging hilt-check in a blur without drawing steel.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your palm redirects the guard's wrist and drops his balance into the wet gravel in a single heartbeat, drawing a stunned, appreciative whistle from Bashar Tyekanik himself.",
                        "next": "b3_a06_e15",
                    },
                    {
                        "text": "The sudden display of Weirding velocity brings four las-carbines up to shoulder height, forcing Duncan to freeze in the rain until Tyekanik lowers the weapons by hand.",
                        "next": "b3_a06_e16",
                    },
                    {
                        "text": "Helping the bruised subaltern rise, Tyekanik quietly asks whether Lady Jessica intends to teach Farad'n that exact speed—confirming the Bashar welcomes a sharper master.",
                        "next": "b3_a06_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e08",
        "title": "The Hostage Who Reads the Room",
        "prose": (
            "Midnight wind scrapes the narrow lancet windows of Jessica's Corrino guest-suite, rattling brass lamp-chains across pale stone. "
            "With practiced Bene Gesserit fingertips she glides along the mortar behind an embroidered tapestry, locating two hairline shigawire microphones implanted inside the plaster. "
            "On the cedar writing desk sits blank Corrino stationery beside a tiny micro-dot stylus hidden inside her hair-clasp. "
            "Every word she leaves behind tonight will be read twice: first by Wensicia's eavesdroppers, and later by Irulan's keen eyes on Dune."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Leave the hidden microphones intact and feed Wensicia carefully sweetened half-truths about Arrakeen.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Murmuring aloud as though composing a private diary, you plant subtle exaggerations of Alia's military readiness that keep Wensicia hesitant while buying Farad'n quiet weeks to train.",
                        "next": "b3_a06_e16",
                    },
                    {
                        "text": "Wensicia's cryptographers catch the overly tidy cadence of your decoy remarks and tighten courier inspections across the citadel, delaying Irulan's incoming mail by days.",
                        "next": "b3_a06_e09",
                    },
                    {
                        "text": "By leaving the bugs humming undisturbed, you hear a faint acoustic click whenever an upstairs listener switches rooms—quietly revealing that Farad'n himself monitors a second line.",
                        "next": "b3_a06_e10",
                    },
                ],
            },
            {
                "text": "Encode a dense Sisterhood dispatch to Irulan warning her to shield Ghanima from Alia's priests.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Buried inside a bland botanical critique of Salusan moss, your Wallach IX cipher slips smoothly past Wensicia's censors straight toward Princess Irulan's library in Sietch Tabr.",
                        "next": "b3_a06_e09",
                    },
                    {
                        "text": "A meticulous Corrino clerk holds the letter over steaming vinegar to hunt invisible inks, scorching the margin and forcing you to resend vital fragments through Duncan's smugglers.",
                        "next": "b3_a06_e10",
                    },
                    {
                        "text": "Drafting the warning for Irulan forces an unexpected truce across old wounds: the neglected royal wife has become the twins' steadiest guardian inside Paul's crumbling house.",
                        "next": "b3_a06_e16",
                    },
                ],
            },
            {
                "text": "Sever the shigawire pins cleanly and lay them on the breakfast tray as an unspoken warning.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The coiled hair-wires resting beside an untouched silver spoon send a shiver through Wensicia's staff, establishing overnight that no amateur trap can hold a Reverend Mother.",
                        "next": "b3_a06_e10",
                    },
                    {
                        "text": "Wensicia answers the silent taunt by posting two stony-faced maids inside Jessica's sitting room around the clock, turning routine privacy into a battle of iron nerves.",
                        "next": "b3_a06_e16",
                    },
                    {
                        "text": "When the tray disappears downstairs, it is Farad'n—not Wensicia—who returns the clipped wires with a dry apology and a key to the high unbugged solar.",
                        "next": "b3_a06_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e09",
        "title": "First Breath of Prana-Bindu",
        "prose": (
            "\"Before a prince commands a single legion, he must first overthrow the petty tyrant rattling inside his own ribcage.\" "
            "—from The Sayings of Harq al-Ada. "
            "Cold dawn light slants across the bare granite floor of the high training loft where Jessica stands motionless in simple black homespun. "
            "Prince Farad'n arrives in scarlet Corrino velvet, his breathing shallow from climbing four flights to prove his vigor. "
            "Without a word of greeting, Jessica points at the cold stone and commands him to strip off his jeweled sash and silence every tremor in his left hand."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Hold Farad'n in silent posture until the courtier's impatience burns down to bare nerve-awareness.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "After an agonizing hour his shoulders drop half an inch and his breath lengthens cleanly, revealing the rare, stubborn clarity hidden beneath twenty years of Corrino pampering.",
                        "next": "b3_a06_e17",
                    },
                    {
                        "text": "Cramping calves break Farad'n's temper into a brief royal snap before shame silences him, showing Jessica how much imperial reflex still must be pared away.",
                        "next": "b3_a06_e18",
                    },
                    {
                        "text": "As sweat chills along his collar, Farad'n quietly remarks that Aunt Irulan tried to teach him this stillness once—only for Wensicia to dismiss it as womanish mysticism.",
                        "next": "b3_a06_e19",
                    },
                ],
            },
            {
                "text": "Drill his breath against a metronome of political questions to prove emotion ruins statecraft.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Forced to analyze CHOAM grain tariffs while holding an impossible balance stance, Farad'n discovers his intellect sharpens the instant pride stops defending his posture.",
                        "next": "b3_a06_e18",
                    },
                    {
                        "text": "Tripped by a pointed question about his grandfather Shaddam's humiliation on Dune, Farad'n loses breath control and stumbles sideways against the stone pillar.",
                        "next": "b3_a06_e19",
                    },
                    {
                        "text": "Mid-answer, Farad'n catches himself mimicking Wensicia's grievances verbatim and halts in sudden distaste, realizing how deeply his mother's voice has colonized his thoughts.",
                        "next": "b3_a06_e17",
                    },
                ],
            },
            {
                "text": "Warn him starkly that Bene Gesserit training creates tools unless the student claims his own will.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n meets Jessica's gray-green eyes with solemn gratitude, accepting the discipline not to become a Sisterhood puppet, but to stop being anyone's instrument at all.",
                        "next": "b3_a06_e19",
                    },
                    {
                        "text": "Suspecting a layered Bene Gesserit mind-game, the prince narrows his gaze and guards every syllable, slowing the first week of somatic instruction to a cautious crawl.",
                        "next": "b3_a06_e17",
                    },
                    {
                        "text": "Your candid warning plants a dangerous seed of autonomy that would horrify Wallach IX—yet Jessica realizes only an unbound mind can meet Paul's children as an equal.",
                        "next": "b3_a06_e18",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Trace a single nerve-tap along his forearm to awaken isolated tendon control on contact.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "A feather-light touch along the radial nerve makes Farad'n's cramped fingers uncurl effortlessly, opening a doorway into prana-bindu mastery that accelerates his training by months.",
                        "next": "b3_a06_e17",
                    },
                    {
                        "text": "The jolt of sudden somatic power leaves Farad'n dizzy against the cold wall, reminding Jessica that rushing an untrained Corrino nervous system risks brittle overconfidence.",
                        "next": "b3_a06_e18",
                    },
                    {
                        "text": "Feeling his own muscle fibers answer conscious thought for the first time, Farad'n whispers a stunned realization: this was how a handful of Fremen broke Shaddam's legions.",
                        "next": "b3_a06_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e10",
        "title": "The Grammar of Subtle Pitch",
        "prose": (
            "Rain drums steadily against the slate eaves while Jessica pours bitter Salusan herb-tea into two chipped stoneware cups. "
            "An anxious Sardaukar orderly lingers by the corridor door, eyes darting between the Atreides witch and his prince. "
            "Jessica murmurs four ordinary words about closing the shutter—nothing loud, nothing theatrical—yet the hardened soldier obeys before his conscious mind finishes parsing the sentence. "
            "Turning back to Farad'n, she asks him to dissect the exact syllable that unlocked the man's spine."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Teach Farad'n first to hear the hidden fear inside a listener before attempting any vocal command.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n studies the orderly's retreating shoulders and correctly names the veteran's dread of idle garrison decay, earning Jessica's rare, tight-lipped nod of approval.",
                        "next": "b3_a06_e18",
                    },
                    {
                        "text": "Eager to taste power quickly, Farad'n tries mimicking Jessica's tone on a passing page and gets only a puzzled blink, stinging his prince's pride into deeper focus.",
                        "next": "b3_a06_e19",
                    },
                    {
                        "text": "Listening closely to his own heartbeat, Farad'n realizes that hearing fear in others strips away the romance of rulership—leaving governance looking starkly like clinical surgery.",
                        "next": "b3_a06_e20",
                    },
                ],
            },
            {
                "text": "Have Duncan enter as an immunized sparring partner so Farad'n sees how Voice fails against discipline.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan shrugs off Farad'n's clumsy pitch-shifts with dry humor, demonstrating how Zensunni awareness turns vocal coercion into a harmless breeze against a grounded mind.",
                        "next": "b3_a06_e19",
                    },
                    {
                        "text": "The friction between Corrino heir and Atreides ghola flares hot when Duncan mocks courtly diction, forcing Jessica to freeze both men with a single clipped chord.",
                        "next": "b3_a06_e20",
                    },
                    {
                        "text": "Watching Duncan's subtle facial cues, Farad'n notices the ghola flinch only when Jessica uses a cadence echoing Alia's voice—revealing a private ache Duncan hides from everyone.",
                        "next": "b3_a06_e18",
                    },
                ],
            },
            {
                "text": "Forbid Farad'n from ever using coercive Voice on his own Sardaukar officers lest trust rot away.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n absorbs the ethic immediately, recognizing that compelled soldiers obey once and resent forever, whereas persuaded comrades hold the line when no witch stands nearby.",
                        "next": "b3_a06_e20",
                    },
                    {
                        "text": "He challenges Jessica's restraint sharply, asking whether Duke Paul spared the Landsraad or the Guild from Voice when an empire hung on a single breath.",
                        "next": "b3_a06_e18",
                    },
                    {
                        "text": "Your prohibition quietly distinguishes Farad'n's emerging style from Wallach IX doctrine: he begins shaping a gentler, uncoerced clarity that no truth-register reads as manipulation.",
                        "next": "b3_a06_e19",
                    },
                ],
            },
            {
                "text": "[VOICE] Layer three simultaneous tonal cues over tea to show Farad'n how Truthsayers fracture a lie.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The tri-layered resonance vibrates straight through Farad'n's sternum; he maps each harmonic shift in breathless awe, grasping in one morning what acolytes study for three years.",
                        "next": "b3_a06_e18",
                    },
                    {
                        "text": "The precision chord hits too close to an old childhood terror instilled by Wensicia, leaving Farad'n pale and guarded until he steadies his breathing by sheer willpower.",
                        "next": "b3_a06_e19",
                    },
                    {
                        "text": "Recovering his poise, Farad'n asks softly whether Jessica ever used that exact chord on Duke Leto—a quiet barb that proves the student is already reading his teacher.",
                        "next": "b3_a06_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e11",
        "title": "Cages of the Laza Tigers",
        "prose": (
            "Beneath the windward bastion, iron-barred beast pens stand newly scrubbed with lye, though the sharp musk of jungle felines and burned wire still lingers in the damp chill. "
            "Farad'n guides Jessica past an empty conditioning harness wired with remote neural leads and a forgotten scrap of Fremen stillsuit fabric used for scent-imprinting. "
            "His jaw sits rigid as volcanic stone. "
            "Without needing a single Reverend Mother whisper, he now sees exactly what his mother built in the cellar—and whose nine-year-old children the beasts were keyed to hunt."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Examine the scent-imprinting scrap calmly and trace how Harkonnen-style brutality destroys every dynasty that adopts it.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n lifts the ragged stillsuit cloth with cold disgust, vowing aloud that House Corrino will never claw back relevance through coward's claws aimed at children.",
                        "next": "b3_a06_e19",
                    },
                    {
                        "text": "Grief for her imperiled grandchildren cracks Jessica's calm for a razor-thin instant, letting Farad'n glimpse the fierce Atreides lioness beneath the composed tutor.",
                        "next": "b3_a06_e20",
                    },
                    {
                        "text": "Inspecting the stitching on the decoy robe, Jessica realizes the fabric is too fresh to be stolen from old trophies—someone inside Sietch Tabr sold Wensicia the twins' garments.",
                        "next": "b3_a06_e21",
                    },
                ],
            },
            {
                "text": "Demand Farad'n summon the beast-master immediately and verify when the shuttle departed for Arrakis.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The frightened handler confesses the exact transit window and drop coordinates near Sietch Tabr, handing Jessica urgent details to flash back through Duncan's courier chain.",
                        "next": "b3_a06_e20",
                    },
                    {
                        "text": "The trainer has already been paid off and vanished to a southern port, leaving Farad'n furious at discovering how little control he currently holds over his own household.",
                        "next": "b3_a06_e21",
                    },
                    {
                        "text": "Under questioning, a kennel boy lets slip that the neural controller bore a second override frequency—someone outside House Corrino may be waiting to hijack Wensicia's ambush.",
                        "next": "b3_a06_e19",
                    },
                ],
            },
            {
                "text": "Leave the evidence untouched for now so Wensicia remains blind while Farad'n builds his silent coup.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n locks the cellar grate with chilling self-command, sealing his outrage inside a patient Mentat ledger until the hour comes to strip his mother publicly.",
                        "next": "b3_a06_e21",
                    },
                    {
                        "text": "Suppressing fury over children hunted in the dunes weighs heavily on Jessica's nerves, straining the fragile trust between tutor and heir throughout the week.",
                        "next": "b3_a06_e19",
                    },
                    {
                        "text": "Walking back up the damp stair, Farad'n silently pockets a single brass neural tag—already preparing the undeniable exhibit that will break Wensicia before the Corrino council.",
                        "next": "b3_a06_e20",
                    },
                ],
            },
            {
                "text": "[MENTAT] Reconstruct the remote trigger circuitry and cross-index its supplier against Ixian and Tleilaxu ledgers.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Reading the micro-solder signature on the collar clamp, you pinpoint the exact smuggler broker who funded Wensicia's credit line and map every courier receipt in minutes.",
                        "next": "b3_a06_e19",
                    },
                    {
                        "text": "The relay casing has been acid-scrubbed clean of guild marks, yielding only partial data while alerting a lingering kennel spy that someone inspected the locked pens.",
                        "next": "b3_a06_e20",
                    },
                    {
                        "text": "Your reconstruction exposes a bleak irony: the tiger-controller uses obsolete signal frequencies that Leto and Ghanima's keen desert hearing will detect long before the beasts strike.",
                        "next": "b3_a06_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e12",
        "title": "Duncan's Sword in the Rain",
        "prose": (
            "Sleet rattles against slate flagstones in the sunken fencing yard where Duncan Idaho tosses a blunted practice foil across the puddles to Prince Farad'n. "
            "No Sardaukar retainers stand within earshot; only Lady Jessica watches from the sheltered arcade, wrapped in a dark storm-cloak. "
            "Duncan sets his boots into the old Ginaz stance and smiles without warmth. "
            "He promises the Corrino heir ten honest minutes to discover what lies beyond fencing-master etiquette when death moves at Atreides speed."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Press Farad'n with relentless Ginaz combinations until courtly form shatters into honest survival instinct.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bruised twice across the ribs and drenched in freezing mire, Farad'n finally stops parrying by rote and deflects Duncan's third lunge with a startled, luminous laugh.",
                        "next": "b3_a06_e20",
                    },
                    {
                        "text": "Duncan's stinging welt across the prince's shoulder draws a dark flash of Corrino temper, ending the bout early before blood spoils the unspoken truce.",
                        "next": "b3_a06_e21",
                    },
                    {
                        "text": "Between breaths, Duncan notices Farad'n's footwork subtly shift toward Jessica's prana-bindu rhythm—proof the student is already fusing Bene Gesserit nerve-control with steel.",
                        "next": "b3_a06_e22",
                    },
                ],
            },
            {
                "text": "Slow the bout into a Zensunni dialogue on why Sardaukar fanaticism crumbled against desert water-discipline.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Steel pauses mid-arc as Farad'n grasps Duncan's brutal lesson: armies forged by cruelty break the instant they meet warriors united by survival and shared water.",
                        "next": "b3_a06_e21",
                    },
                    {
                        "text": "Defensive over his grandfather's fallen legions, Farad'n drives forward recklessly and earns a sharp flat-blade slap to the forearm that cools his pride in the sleet.",
                        "next": "b3_a06_e22",
                    },
                    {
                        "text": "Listening from the arcade, Jessica senses Duncan warming to the boy despite himself—seeing in Farad'n's earnest eyes a ghostly echo of young Paul on Caladan.",
                        "next": "b3_a06_e20",
                    },
                ],
            },
            {
                "text": "Yield one deliberate opening so Farad'n faces the temptation to strike a defenseless rival.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n checks his blade a finger-breadth from Duncan's ribs and steps back cleanly, demonstrating restraint that earns the old swordmaster's first genuine bow.",
                        "next": "b3_a06_e22",
                    },
                    {
                        "text": "Conditioned by Sardaukar drill to punish every lapse, Farad'n drives the blunted tip hard into Duncan's chest before regretting the reflex under Jessica's quiet stare.",
                        "next": "b3_a06_e20",
                    },
                    {
                        "text": "Holding his sword lowered in the rain, Farad'n asks quietly whether Duncan ever regretted coming back from death—exposing a philosophical kinship neither man expected.",
                        "next": "b3_a06_e21",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Disarm Farad'n's counter-thrust in one micro-step and guide his wrist through the true balance-point.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Moving inside the gap between raindrop and heartbeat, you lift Farad'n's foil effortlessly from his grip and reset his center of gravity until he feels motion without effort.",
                        "next": "b3_a06_e20",
                    },
                    {
                        "text": "The blinding display momentarily intimidates the prince into stiff caution, forcing Duncan to spend twenty quiet minutes coaxing fluidity back into his chilled shoulders.",
                        "next": "b3_a06_e21",
                    },
                    {
                        "text": "From an upper casement, Tyekanik watches the effortless disarm through rain-blurred glass and quietly cancels his standing order to shadow the ghola on citadel grounds.",
                        "next": "b3_a06_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e13",
        "title": "Aunt Irulan's Ciphered Folio",
        "prose": (
            "\"History is seldom altered by loud manifestos; it bends in the margins of private letters smuggled past impatient guards.\" "
            "—from the Secret Letters of Princess Irulan. "
            "Beneath a flickering oil lamp in the scriptorium, Jessica magnifies a fingernail-sized micro-dot carried from Sietch Tabr inside a spice-merchant's thimble. "
            "Irulan's neat, urgent hand fills the viewer with dreadful news: Leto is reported lost in the deep erg after the Laza tiger attack, Ghanima lies locked in protective self-hypnosis, and Alia now takes black-robed Javid's counsel while purges hollow out the Naibs."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Share Irulan's full unedited dispatch with Farad'n so he confronts the blood cost of Corrino plots.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n reads his aunt's sorrowful lines twice in stony silence, then lays his palm over the projection—hardening his resolve to dismantle Wensicia's faction forever.",
                        "next": "b3_a06_e21",
                    },
                    {
                        "text": "Horrified by the report of young Leto's death, Farad'n recoils from the viewer and accuses Jessica of testing whether guilt can turn him into an Atreides apologist.",
                        "next": "b3_a06_e22",
                    },
                    {
                        "text": "Reading closely between Irulan's careful, diplomatic paragraphs, Farad'n spots a cryptic reference to Ghanima's untouched memory-lock—convincing him that young Leto's reported death in the erg smells subtly staged.",
                        "next": "b3_a06_e23",
                    },
                ],
            },
            {
                "text": "Withhold the darkest lines about Leto and focus Farad'n strictly on Alia's destabilizing Regency.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shielded from raw family grief, Farad'n studies Alia's purge of the Naibs with lucid detachment and maps how a sane Corrino compact could stabilize the Imperium.",
                        "next": "b3_a06_e22",
                    },
                    {
                        "text": "Detecting Jessica's edited omissions from the micro-dot line spacing, Farad'n grows coolly wary, reminding her that partial truths breed the very rot she condemns in Wensicia.",
                        "next": "b3_a06_e23",
                    },
                    {
                        "text": "Keeping Irulan's personal postscript private lets Jessica absorb a stunning confession: Irulan now loves Chani's orphaned children more fiercely than any Corrino crown.",
                        "next": "b3_a06_e21",
                    },
                ],
            },
            {
                "text": "Draft an encrypted reply instructing Irulan to trust Stilgar's caves and prepare Ghanima for a truce.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your brisk Sisterhood reply seals an unseen bridge between Salusa Secundus and Sietch Tabr, aligning Irulan's quiet courage with Jessica's long-range surgical strike against Alia.",
                        "next": "b3_a06_e23",
                    },
                    {
                        "text": "The courier balks at carrying fresh cyphers back through Alia's tightened port checkpoints, demanding double gold and delaying your warning by three perilous days.",
                        "next": "b3_a06_e21",
                    },
                    {
                        "text": "As Jessica seals the thimble, she realizes how completely the old imperial enemies have traded places: two Bene Gesserit women now stand between Paul's bloodline and annihilation.",
                        "next": "b3_a06_e22",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-reference Irulan's dates against the tiger transit logs to expose the hidden gap in Leto's disappearance.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Comparing wind reports, tiger collar pings, and Ghanima's swift hypnosis, your computation flashes a breathtaking truth: Leto was not devoured—he vanished into the deep erg deliberately.",
                        "next": "b3_a06_e21",
                    },
                    {
                        "text": "Missing desert telemetry frustrates clean deduction, leaving a troubling margin of error that gnaws at Jessica's composure throughout the cold Salusan night.",
                        "next": "b3_a06_e22",
                    },
                    {
                        "text": "Sharing the timeline discrepancy with Farad'n opens his eyes to a terrifying possibility: whoever returns from Arrakis's forbidden south may no longer be a mere boy.",
                        "next": "b3_a06_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e14",
        "title": "Nerve, Bone, and the Litany",
        "prose": (
            "Midnight rain hisses against the cloister cistern while a single tallow candle throws long jittering shadows up the damp volcanic arches. "
            "Farad'n sits barefoot on cold stone as Jessica raises a fire-warmed silver bodkin a hair's breadth from his unblinking right eyelid. "
            "No poisoned box awaits him here, only the brutal Bene Gesserit truth that panic kills faster than poison. "
            "Jessica whispers the opening cadence of the Litany Against Fear and listens closely to the faint thrumming in his carotid artery."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Hold the warm needle steady until Farad'n slows his own heartbeat below forty beats per minute.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sweat beads across his brow without making a single eyelid muscle twitch; his pulse drops into a deep, resonant calm that marks him unmistakably as an adept.",
                        "next": "b3_a06_e22",
                    },
                    {
                        "text": "At the third minute his throat catches sharply against instinctive terror, forcing him to exhale hard and restart the exercise from zero until dawn grays the cloister.",
                        "next": "b3_a06_e23",
                    },
                    {
                        "text": "When Jessica lowers the needle, Farad'n murmurs that fear felt curiously like his mother's ambition—loud, urgent, and utterly hollow once looked straight in the face.",
                        "next": "b3_a06_e24",
                    },
                ],
            },
            {
                "text": "Interrupt his concentration with sudden shouted Corrino titles to test whether ego breaks his trance.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every pompous honorific slides off his stillness like rain off basalt; Farad'n smiles faintly without moving his chin, proving titles have lost their hook in his blood.",
                        "next": "b3_a06_e23",
                    },
                    {
                        "text": "The harsh echo of Padishah Emperor jolts a flicker of ancestral pride behind his eyes, drawing Jessica's swift rebuke that vanity leaves every nerve exposed to poison.",
                        "next": "b3_a06_e24",
                    },
                    {
                        "text": "Watching silently from the archway, Duncan nods once—recognizing that Jessica is forging something rarer than a rival claimant: a prince immune to imperial flattery.",
                        "next": "b3_a06_e22",
                    },
                ],
            },
            {
                "text": "Replace the needle ordeal with a quiet lecture on how Paul endured the Gom Jabbar on Caladan.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hearing the true cost of Paul's triumph strips away Corrino caricature; Farad'n absorbs the lesson that human sovereignty begins by refusing animal panic.",
                        "next": "b3_a06_e24",
                    },
                    {
                        "text": "Farad'n stiffens slightly at being measured against the legendary cousin who broke his grandfather's empire, reminding Jessica that ghosts make heavy instructors.",
                        "next": "b3_a06_e22",
                    },
                    {
                        "text": "As Jessica speaks of Caladan's rainy library, she notices her own voice soften—realizing this Salusan vigil has quietly healed part of her bitterness toward House Corrino.",
                        "next": "b3_a06_e23",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Synchronize your own slowed respiration with his diaphragm until both heartbeats fall into single stillness.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Matched breath for breath across the candlelight, Farad'n slips cleanly past conscious panic into pure prana-bindu equilibrium, emerging from the cloister fundamentally remade.",
                        "next": "b3_a06_e22",
                    },
                    {
                        "text": "The intimate somatic resonance overwhelms Farad'n's guarded boundaries for a moment, sending a shudder down his spine before he regains independent command of his chest.",
                        "next": "b3_a06_e23",
                    },
                    {
                        "text": "In the quiet afterglow, Farad'n observes softly that Jessica carries the same stillness she fears in her grandchildren—hinting he has already pierced the mystery of the Atreides burden.",
                        "next": "b3_a06_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e15",
        "title": "The Mother's Spy in the Cloister",
        "prose": (
            "Near dusk, a dry cough betrays Wensicia's trusted chamberlain crouching behind a latticed cedar screen outside the lesson chamber, wax stylus poised over a slate. "
            "Farad'n halts mid-sentence, his newly honed prana-bindu ears catching the exact tremor of the old courtier's frightened knees before Jessica even turns her head. "
            "For months Wensicia has cloaked her plots in sweet maternal solicitude. "
            "Now her clumsy spy kneels exposed on the flagstones, clutching half a page of distorted notes meant to paint Jessica as a traitor corrupting the heir."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Step back and let Farad'n conduct the interrogation alone to claim full mastery of his house.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Without raising his tone above library pitch, Farad'n dismantles the chamberlain's excuses until the man surrenders Wensicia's cipher book and begs only for quiet retirement.",
                        "next": "b3_a06_e23",
                    },
                    {
                        "text": "Old loyalty to Wensicia makes the chamberlain balk at first, forcing Farad'n to summon two Sardaukar guards before the intimidated clerk unlocks his private dispatch case.",
                        "next": "b3_a06_e24",
                    },
                    {
                        "text": "Reading the clerk's stolen ledger, Farad'n discovers Wensicia wasn't merely spying on Jessica—she kept a dossier tracking Farad'n's own private letters to Aunt Irulan for years.",
                        "next": "b3_a06_e17",
                    },
                ],
            },
            {
                "text": "Turn the chamberlain cleanly into a double agent feeding Wensicia false confidence until the council meets.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Terrified yet grateful to keep his pension, the clerk carries back glowing reports of a docile, easily steered prince—lulling Wensicia straight into her son's trap.",
                        "next": "b3_a06_e24",
                    },
                    {
                        "text": "The trembling servant overacts his false reassurance in Wensicia's salon, sparking her sharp suspicion and accelerating her frantic attempt to rally loyal household guards.",
                        "next": "b3_a06_e17",
                    },
                    {
                        "text": "Watching the clerk scurry down the stairwell, Farad'n remarks with sudden sadness how easily dynastic courts rot decent men into frightened ears pressed against wood.",
                        "next": "b3_a06_e23",
                    },
                ],
            },
            {
                "text": "Dismiss the frightened servant untouched so Wensicia knows her veil of maternal deception has fallen.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Returning empty-handed with Farad'n's cold mercy ringing in his ears, the chamberlain shatters Wensicia's illusion that her son remains a compliant boy.",
                        "next": "b3_a06_e17",
                    },
                    {
                        "text": "Mistaking leniency for weakness, Wensicia immediately locks the citadel archives and orders Tyekanik to confine Jessica—triggering an abrupt showdown with her own Bashar.",
                        "next": "b3_a06_e23",
                    },
                    {
                        "text": "Farad'n's refusal to punish a cornered underling spreads swiftly through the servant halls, turning palace whispers overwhelmingly toward the calm young heir before dawn.",
                        "next": "b3_a06_e24",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop a single cold Truthsayer cadence onto the kneeling clerk to extract Wensicia's full Arrakis contact list.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Unable to hold back a syllable against the pitch-locked command, the chamberlain recites three Guild smugglers and a corrupt Arrakeen priest taking Corrino gold.",
                        "next": "b3_a06_e23",
                    },
                    {
                        "text": "The raw compulsion leaves the aging servant weeping on the stone, unsettling Farad'n's conscience even as he transcribes every damning name onto his wax tablet.",
                        "next": "b3_a06_e24",
                    },
                    {
                        "text": "Among the priest-agents rattled off under Voice stands Javid's own courier—proving Wensicia's clumsy intrigues were being harvested silently by Alia's corrupt inner circle.",
                        "next": "b3_a06_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e16",
        "title": "The Ghola's Final Assignment",
        "prose": (
            "Before the midnight courier lighter warms its thrusters for the jump back to Arrakis, Jessica and Duncan Idaho stand alone beside a frosted parapet overlooking Salusa's cinder plain. "
            "Duncan wears plain desert wool beneath a traveling burnoose, his Mentat calculations already settled behind calm, shadowed eyes. "
            "Both know Naib Stilgar still clings to his sacred oath of neutrality while Alia's madness tightens around Sietch Tabr. "
            "Only a shock so unthinkable that it cracks Fremen law itself will shake Stilgar awake—and Duncan has already chosen who must pay the price."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Approve Duncan's brutal Mentat gambit to provoke Stilgar into open rebellion against Alia's Temple.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica clasps Duncan's forearm in silent Atreides farewell, accepting the terrible equation that his blood on Tabr's floor may be the sole price that buys the twins' survival.",
                        "next": "b3_a06_e24",
                    },
                    {
                        "text": "Even as she nods consent, Jessica's throat tightens against the waste of Paul's truest friend, and Duncan has to turn away quickly lest grief blunt his edge.",
                        "next": "b3_a06_e17",
                    },
                    {
                        "text": "Before stepping down the stair, Duncan murmurs that he will kill Javid first—ensuring Alia's darkest whisperer falls before Stilgar's crysknife ever leaves its sheath.",
                        "next": "b3_a06_e18",
                    },
                ],
            },
            {
                "text": "Order Duncan to seek diplomacy with Stilgar and the southern Naibs instead of courting a blood-duel.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan listens with bowed head and promises to try words first, though his grave eyes remind Jessica that Fremen water-oaths rarely bend to polite letters.",
                        "next": "b3_a06_e17",
                    },
                    {
                        "text": "He rejects the softer course outright, warning that while elders debate desert custom, Alia's priests will drag Ghanima to a poisoned wedding altar in Arrakeen.",
                        "next": "b3_a06_e18",
                    },
                    {
                        "text": "His quiet refusal confirms a poignant truth: the ghola built by Tleilaxu masters now guards Atreides children with fiercer autonomy than any living councilor.",
                        "next": "b3_a06_e24",
                    },
                ],
            },
            {
                "text": "Entrust Duncan with Farad'n's personal signet as proof to Stilgar that House Corrino seeks peace.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Slipping the unadorned bronze ring into his stillsuit belt, Duncan concedes that a sane Corrino prince gives rebellious sietches an alternative to endless civil war.",
                        "next": "b3_a06_e18",
                    },
                    {
                        "text": "Duncan scowls at the Corrino metal, warning that showing Shaddam's grandson's emblem inside Sietch Tabr could turn suspicious Fedaykin blades against the messenger before he finishes speaking.",
                        "next": "b3_a06_e24",
                    },
                    {
                        "text": "Weighing the plain ring against his palm, Duncan notices Farad'n already stripped the imperial lion crest from his personal seal—a tiny detail louder than any treaty.",
                        "next": "b3_a06_e17",
                    },
                ],
            },
            {
                "text": "[MENTAT] Run a three-branch probability tree with Duncan timing Stilgar's break against Farad'n's Salusan coup.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Aligning courier windows, Guild jump schedules, and Temple feast days, you synchronize Stilgar's revolt with Farad'n's arrival so Alia's guard splits fatally across two fronts.",
                        "next": "b3_a06_e24",
                    },
                    {
                        "text": "Every clean Mentat projection trips over one wild, uncomputable variable roaming the southern erg—the tattered blind Preacher whose heresy sermons shatter predictable faction loyalties across Arrakeen overnight.",
                        "next": "b3_a06_e17",
                    },
                    {
                        "text": "Completing the grim calculus together, Duncan smiles once in the sleet: even the finest Mentat tree shows his own survival probability dropping cleanly to zero, and he still boards.",
                        "next": "b3_a06_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e17",
        "title": "The Sardaukar Banner Lowered",
        "prose": (
            "\"An army does not change masters when flags are traded; it turns the morning a quieter voice names what every veteran already feels.\" "
            "—from the Corrino Exile Chronicles. "
            "Grey dawn breaks over the volcanic parade square where four Sardaukar legion commanders stand at rigid attention beside Bashar Tyekanik. "
            "No gold trumpets sound, and Wensicia's crimson pennant hangs conspicuously absent from the mast. "
            "Farad'n walks across the wet basalt alone in plain grey wool, stopping ten paces before the steel ranks to issue his first direct command without his mother's seal."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Speak in stripped, unhurried candor and ask the legions whether they serve House Corrino or parlor intrigues.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A deep murmur ripples down the ranks before Tyekanik drives his fist over his heart in salute, swearing all four legions exclusively to Prince Farad'n's direct writ.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "One senior colonel loyal to Wensicia's stipends challenges the irregular muster, forcing Tyekanik to strip the officer's tabs on the flagstones before discipline settles.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "Watching from the gallery, Jessica recognizes that Farad'n needed zero vocal trickery to turn the square—only the shock of honesty inside a court drowned in vanity.",
                        "next": "b3_a11_e03",
                    },
                ],
            },
            {
                "text": "Invoke strict military law and freeze every off-world shuttle clearance until the household audit concludes.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Airfield crews immediately lock down Wensicia's private yacht and seal the courier towers, cutting off every emergency plea she might flash to off-world creditors.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "The abrupt lockdown alarms Guild handlers on the outer pads, requiring swift diplomatic assurances before trade freighters threaten to suspend Salusan supply drops.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "During the hasty hangar lockdown, Sardaukar scouts intercept a packed jewel trunk Wensicia had already staged near the launch rail—proof she feared her son's awakening.",
                        "next": "b3_a11_e01",
                    },
                ],
            },
            {
                "text": "Order the ceremonial Imperial lion banners lowered until House Corrino earns honor through restraint.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "As the gilded silk slides down the wet halyards, stunned veterans watch a decade of nostalgic self-pity drop with it, embracing a starker, leaner Corrino identity.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "Several gray-haired guardsmen grit their teeth at seeing Shaddam's ancient emblem folded away, muttering darkly that the Atreides witch has shamed their forefathers' standards.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Folding the lion cloth himself with calm prana-bindu economy, Farad'n signals that his coming journey to Arrakis will not be a nostalgic war of reconquest.",
                        "next": "b3_a11_e02",
                    },
                ],
            },
            {
                "text": "[VOICE] Anchor the square with a low, iron-steady register that locks every hesitant commander into immediate obedience.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "The dry, resonant command strikes the courtyard like struck bronze; heels snap together in unison without a single hand touching hilt, completing a bloodless military transfer.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Tyekanik obeys instantaneously, yet afterward asks Farad'n privately never to lean on witch-tones when honest steel would suffice—keeping the Bashar's fierce pride intact.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "Feeling the whole legion bow to three measured sentences, Farad'n experiences a chill of sober clarity: now he truly understands the terrifying seduction Paul fought on Dune.",
                        "next": "b3_a11_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e18",
        "title": "Inventory of the Tiger-Plot",
        "prose": (
            "Inside the oak-paneled household council hall, sunlight cuts dimly through rain-streaked glass onto a long obsidian table. "
            "Princess Wensicia arrives late in emerald silk, smiling dismissively until she sees the brass neural collar, scent-imprinted stillsuit scraps, and forged requisition vouchers arranged in clinical rows before her chair. "
            "Every senior Corrino steward sits rigid along the wall while Jessica watches silently from the rear alcove. "
            "Farad'n does not shout; he simply turns the first ledger page and asks his mother to explain the cost."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Read every expenditure aloud with Mentat coldness so the council sees Wensicia bankrupted honor for folly.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Each voucher strips another shred of imperial glamour from Wensicia's defense until even her oldest apologists stare down at the polished obsidian in stony, irreversible shame.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "Wensicia leaps to her feet and sweeps a silver inkwell across the ledgers, screaming that Farad'n has been poisoned by the very woman who ruined his grandfather.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "As the treasurer confirms the empty garrison accounts, the stewards realize Farad'n isn't acting out of Atreides sympathy—he is saving House Corrino from utter ruin.",
                        "next": "b3_a11_e04",
                    },
                ],
            },
            {
                "text": "Place Aunt Irulan's sworn account beside the collar to confront Wensicia with her own sister's judgment.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hearing Irulan's cool, devastating indictment of child-murder breaks Wensicia's theatrical outrage into bitter silence, uniting the divided Corrino household behind Farad'n's reform.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "Wensicia spits bitter venom at her elder sister's name before the shocked council, branding Princess Irulan a barren turncoat whose sentimentality for Fremen orphans betrayed Emperor Shaddam's memory.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "Mentioning Irulan publicly seals an unspoken alliance across star-systems: every Corrino elder now knows the exiled princess on Dune backs her nephew's coup.",
                        "next": "b3_a11_e02",
                    },
                ],
            },
            {
                "text": "Offer Wensicia one dignified chance to sign her own abdication of regency powers before witnesses.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cornered by Tyekanik's guards at the oak doors, Wensicia's hand trembles over the parchment before spite snaps her quill—handing Farad'n unassailable cause to banish her.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "She exploits the brief pause to appeal directly to conservative nobles along the wall, forcing Farad'n to cut her off sharply before faction whispers gain traction.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "Observing Farad'n extend mercy without expecting gratitude, Jessica silently acknowledges he has surpassed every cynical calculation Wallach IX ever sketched for a Corrino heir.",
                        "next": "b3_a11_e03",
                    },
                ],
            },
            {
                "text": "[MENTAT] Trace the tiger broker's back-channel straight to Alia's corrupt priests to prove Wensicia was played.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Laying out the coded relay receipts, you demonstrate that Javid's Arrakeen agents intentionally fed Wensicia false intelligence so Corrino blame would mask Alia's own purge.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "Humiliated beyond speech at being proved a pawn rather than a mastermind, Wensicia turns chalk-white and collapses back into her high-backed lion chair.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "The council gasps as the larger pattern snaps into focus: Alia's Regency wanted House Corrino discredited before the Landsraad so no sane counterweight could challenge Arrakeen.",
                        "next": "b3_a11_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e19",
        "title": "Decree of the Outer Barrens",
        "prose": (
            "Torches hiss along the high granite nave of the audience chamber where Shaddam IV once brooded over lost galaxies. "
            "Farad'n stands before the empty lion dais rather than sitting upon it, holding the heavy gold Corrino signet ring he has just reclaimed from his mother's steward. "
            "Princess Wensicia waits between two silent Sardaukar escorts, chin lifted in brittle fury while household scribes poise their styluses. "
            "One sentence now separates House Corrino's bitter past from whatever future Farad'n dares to claim."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Pronounce formal banishment stripping Wensicia's seals, guard, and off-world contact while sparing her life.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n's voice carries cleanly to the rafters without tremor or cruelty, assigning Wensicia a solitary estate in the cold outer barrens where plots cannot reach the stars.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "Wensicia curses him with choking venom until Tyekanik's troopers escort her gently but immovably toward the rain-slick terrace, leaving heavy silence across the nave.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "As the scribe stamps the exile decree, Jessica notices Farad'n's fingers remain completely steady—he has severed maternal tyranny without inheriting its vindictive hunger.",
                        "next": "b3_a11_e05",
                    },
                ],
            },
            {
                "text": "Publish the full text of the banishment to the Landsraad to distance House Corrino from the tiger ambush.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Within hours Guild couriers carry Farad'n's clean repudiation of assassination across Great Houses, transforming a disgraced exile prince into a sudden moral benchmark.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "Proud Corrino traditionalists wince at airing family treason before rival Houses, warning Farad'n that moral candor rarely buys charity in the Landsraad.",
                        "next": "b3_a11_e05",
                    },
                    {
                        "text": "The open Landsraad decree strips St. Alia of her cleanest propaganda pretext for invading Salusa Secundus, throwing the Temple Regency's eager war-party sharply off balance overnight.",
                        "next": "b3_a11_e03",
                    },
                ],
            },
            {
                "text": "Keep the exile quiet as a medical seclusion so House Corrino's internal fracture stays veiled from rivals.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Wensicia vanishes behind discreet diplomatic bulletins of frail health, preserving outward Corrino unity while Farad'n consolidates total control over every garrison and vault.",
                        "next": "b3_a11_e05",
                    },
                    {
                        "text": "Whispers of a palace coup leak anyway through dismissed maids, breeding nervous speculation on Arrakis until Jessica sends Irulan an authenticated private explanation.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "Choosing silence over spectacle spares Farad'n's mother public humiliation—yet Jessica notes wryly that hiding rot behind velvet was always Corrino's oldest habit.",
                        "next": "b3_a11_e04",
                    },
                ],
            },
            {
                "text": "[VOICE] Deliver the decree in a serene, unanswerable cadence that drains the last venom from Wensicia's loyalists.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Every syllable settles like heavy snow across the nave; would-be objectors lower their eyes before a single protest leaves their throats, sealing the decree unanimously.",
                        "next": "b3_a11_e03",
                    },
                    {
                        "text": "Wensicia flinches violently at hearing Bene Gesserit mastery ring from her own son's throat, realizing too late that she imported the one tutor capable of unmaking her.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "In the echoing hush afterward, Farad'n sets down the gold signet ring beside the lectern—quietly deciding he will never again speak with a borrowed imperial register.",
                        "next": "b3_a11_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e20",
        "title": "Wensicia's Last Poisoned Blessing",
        "prose": (
            "Cold wind whips sleet across the windward landing pad where an unmarked ground-car idles to carry Princess Wensicia into the basalt wastes. "
            "Stripped of her diamonds and retinue, she pauses on the steel step and catches Farad'n's damp wool sleeve with ice-cold fingers. "
            "Her dark eyes gleam with fierce, ruined pride as she hisses that Lady Jessica has hollowed out the last Corrino lion only to hand Arrakis a compliant royal clerk. "
            "Rain runs down Farad'n's cheek as he weighs what answer, if any, a son owes an unrepentant mother."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Answer gently that surviving with honor requires burying the Corrino thirst for revenge.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n unclasps her fingers with quiet tenderness and steps back without hatred, leaving Wensicia staring into the sleet at a son she can no longer recognize or manipulate.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "She laughs bitterly as the armored door seals shut, promising through the glass that Atreides gratitude will pay him in chains before the year turns.",
                        "next": "b3_a11_e05",
                    },
                    {
                        "text": "Watching the ground-car's tail-lamps shrink into volcanic mist, Jessica feels a sharp, unexpected pang of kinship—remembering how mercilessly dynastic blood consumes mothers and children alike.",
                        "next": "b3_a11_e06",
                    },
                ],
            },
            {
                "text": "Tell her bluntly that Harkonnen methods doomed Shaddam's house long before Jessica ever landed.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Naming the rot plainly strips away her last martyr's pose; Wensicia stiffens, releases his cloak, and climbs into the cabin without another word.",
                        "next": "b3_a11_e05",
                    },
                    {
                        "text": "The harsh truth strikes too raw; Wensicia slaps Farad'n's cheek before guards intervene, leaving a stinging crimson imprint that he absorbs without blinking or raising a hand.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "Even through Wensicia's fury, one warning lingers in Farad'n's mind like cold grit: Wallach IX never gives prana-bindu lessons without eventually presenting a breeding invoice.",
                        "next": "b3_a11_e04",
                    },
                ],
            },
            {
                "text": "Offer no debate—bow once in silent farewell and let the howling Salusan wind close the chapter.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silence robs Wensicia's parting venom of any stage; she searches his unmoved eyes for anger or guilt, finds neither, and sinks back behind the frosted glass.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "Standing mute under the driving sleet chills Farad'n's bones long after the car disappears, testing whether Bene Gesserit composure has carved away too much human warmth.",
                        "next": "b3_a11_e04",
                    },
                    {
                        "text": "Returning inside, Farad'n finds Jessica waiting with dry towels and no smugness—only quiet respect for the price a ruler pays when breaking ancestral chains.",
                        "next": "b3_a11_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e21",
        "title": "The Breaking of the Habit",
        "prose": (
            "\"To speak without the hunger to conquer is to hear the universe reply in its own unhurried tongue.\" "
            "—Harq al-Ada, Reflections on the Quiet Voice. "
            "Where gilded portraits of Padishah Emperors once crowded the library walls, pale rectangles of bare basalt now breathe quietly in the lamp-glow. "
            "Farad'n sits beside a stack of Aunt Irulan's manuscripts with a single reed pen resting across fresh vellum. "
            "Stripped of Wensicia's ambitions and imperial theater, he tests an unfamiliar name in the old desert tongue—Harq al-Ada, the Breaking of the Habit—and listens to how calmly it settles in his chest."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Commit the name Harq al-Ada to vellum as a vow to record truth rather than chase thrones.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ink dries across the page with stark, unhurried elegance; Farad'n feels ten thousand years of Corrino grasping slip off his shoulders like wet iron armor.",
                        "next": "b3_a11_e05",
                    },
                    {
                        "text": "Jessica studies the spare penmanship with mixed admiration and unease, warning that scribes who chronicle living gods rarely enjoy quiet retirement on Arrakis.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "Looking up from his first maxim, Farad'n wonders aloud whether Aunt Irulan once discovered this same quiet refuge inside Paul's towering shadow—and smiles with sudden clarity.",
                        "next": "b3_a11_e07",
                    },
                ],
            },
            {
                "text": "Test this stripped-down philosophy against Jessica's Bene Gesserit doctrine of controlled destiny.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Their midnight debate sharpens both minds: Jessica concedes that breeding programs fail when they forget human choice, while Farad'n accepts that wisdom still needs steel at the gate.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "Stung by his gentle dissection of Sisterhood hubris, Jessica answers with cool edge, reminding him that detached philosophers seldom survive the knives of religious fanatics.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "Halfway through the exchange, Jessica realizes she is no longer tutoring a Corrino boy—she is debating a mind strong enough to stand beside Ghanima without vanishing.",
                        "next": "b3_a11_e05",
                    },
                ],
            },
            {
                "text": "Draft a quiet open epistle to the Fremen Naibs acknowledging Corrino guilt without begging mercy.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Written in lean, water-spare phrasing devoid of courtly flourishes, the letter carries an austerity desert tribes can respect when rumor precedes Farad'n onto Dune.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "Tyekanik reads a draft over Farad'n's shoulder and winces visibly, fearing proud Sardaukar veterans will mistake candid remorse for abject surrender to Fremen conquerors.",
                        "next": "b3_a11_e05",
                    },
                    {
                        "text": "Jessica seals a copy beside Irulan's archive notes, sensing that this spare desert cadence will echo centuries after the gilded decrees of emperors crumble to dust.",
                        "next": "b3_a11_e06",
                    },
                ],
            },
            {
                "text": "[VOICE] Speak the first epigraph of Harq al-Ada aloud in pure, unforced resonance stripped of coercion.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Without a shred of Bene Gesserit compulsion, the quiet timbre stills the whole room through sheer alignment of meaning and breath—a higher instrument than Voice itself.",
                        "next": "b3_a11_e05",
                    },
                    {
                        "text": "Jessica shivers briefly at the unfamiliar stillness in his voice, recognizing an authority Wallach IX has neither codified nor learned how to bend to its own ends.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "Hearing his own stripped voice echo lightly off bare stone, Farad'n knows his true weapon on Arrakis will not be Sardaukar legions, but unblinkered witness.",
                        "next": "b3_a11_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e22",
        "title": "The Betrothal Drafted in Ash",
        "prose": (
            "Steam curls from a tin kettle of plain black tea between Jessica and Farad'n as maps of Arrakeen and Sietch Tabr lie weighted down with basalt pebbles. "
            "Neither pretends romance governs great houses; the parchment before them outlines a constitutional marriage-compact uniting Prince Farad'n with Ghanima Atreides. "
            "Wallach IX covets the merged bloodlines, Alia's Temple fears the alliance, and the Sardaukar legions represent Farad'n's last true bargaining chip. "
            "Jessica dips her stylus and asks what price the new Corrino head demands."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Draft a sober compact placing Sardaukar steel under joint constitutional restraint rather than imperial conquest.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n signs cleanly beside the clause guaranteeing Fremen sietch autonomy, forging a rare dynastic instrument aimed at halting civil slaughter rather than crowning a conqueror.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "Jessica presses hard for tighter Sisterhood oversight of future heirs, sparking a brisk, unyielding clash until Farad'n insists Ghanima herself must hold veto over every term.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "Sealing the compact, Jessica suddenly recalls how Irulan's loveless marriage to Paul poisoned a throne—and prays silently that Ghanima's sharper eyes will spare Farad'n that exile.",
                        "next": "b3_a11_e08",
                    },
                ],
            },
            {
                "text": "Guarantee Ghanima absolute personal sovereignty and refuse Wallach IX any hidden breeding clauses.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n smiles warmly and strikes out two veiled Sisterhood codicils with a single bold ink-stroke, proving he honors the girl he has never met as a sovereign equal.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "Defying Wallach IX on formal parchment chills Jessica's old Sisterhood instincts, though she knows the Reverend Mothers' fury matters little compared to surviving Alia's madness.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "By stripping away every hidden genetic leash, you leave room for an improbable truth: whatever child emerges from this compact will belong to humanity rather than a breeding ledger.",
                        "next": "b3_a11_e06",
                    },
                ],
            },
            {
                "text": "Keep the Sardaukar handover deliberately ambiguous until Farad'n sees Alia's Temple with his own eyes.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Both negotiators nod at the tactical wisdom of withholding final military concessions until Arrakeen's dust clears and they learn whether Leto truly walks the dunes.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "Leaving the legions uncommitted deepens a quiet reserve between Jessica and Farad'n, reminding each that centuries of blood-feud cannot vanish over one pot of tea.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "Leaving that clause open hands Farad'n a subtle final test on Dune: whether he clings to his remaining swords when confronted by a power beyond all armies.",
                        "next": "b3_a11_e07",
                    },
                ],
            },
            {
                "text": "[MENTAT] Build a tri-party fallback treaty linking Farad'n, Irulan, and rebel Fremen Naibs if Alia locks the Keep.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "With contingency clauses keyed to Stilgar's revolt and Guild spice levies, your compact survives even a total collapse of Alia's Regency without plunging the Imperium into anarchy.",
                        "next": "b3_a11_e06",
                    },
                    {
                        "text": "The labyrinthine fallback clauses leave Farad'n rubbing his temples, warning that an overly clever treaty invites clever betrayals unless backed by visible courage on Arrakis.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "Reviewing the finished pages, Jessica notices every contingency subtly converges toward one unspoken office for Farad'n—not emperor of a broken realm, but its Royal Scribe.",
                        "next": "b3_a11_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e23",
        "title": "Tyekanik's Oath Without a Throne",
        "prose": (
            "Lantern-light gleams along racks of oiled Sardaukar short-blades inside the vaulted basalt armory as rain hammers the skylight overhead. "
            "Bashar Tyekanik kneels unbidden on the scarred flagstones before Farad'n, offering his ceremonial baton across both palms. "
            "The veteran commander speaks with quiet soldierly bluntness: he has followed Farad'n through Wensicia's banishment and the lowering of the lion banners, yet before they board for Arrakis he asks plainly whether Sardaukar steel now marches for an emperor or a scholar."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Raise Tyekanik by the shoulders and swear that disciplined restraint outlives every vainglorious throne.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tyekanik rises with fierce, steady pride in his scarred face, accepting that guarding a sane peace demands sharper nerve than dying in a nostalgic desert massacre.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "The old Bashar accepts his baton back stiffly, unable to hide a flicker of warrior's grief for the lost terror that once made every Great House tremble at his boots.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "From the shadowed doorway, Jessica sees Tyekanik's loyalty cross an invisible threshold: even if Farad'n surrenders his legions on Dune, this Bashar will still stand at his side.",
                        "next": "b3_a11_e01",
                    },
                ],
            },
            {
                "text": "Leave Tyekanik in command of Salusa Secundus's garrison while taking only an unarmed diplomatic honor guard.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Entrusted with safeguarding Salusa Secundus against Wensicia's lingering sympathizers, Tyekanik snaps a crisp salute, proud that Farad'n walks onto Arrakis relying on spine rather than bayonets.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "Tyekanik protests vehemently against letting his prince enter Alia's viper-pit without full Sardaukar escorts, yielding only when Farad'n repeats the order in dry, absolute finality.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Arriving on Dune with an unarmed honor guard will stun Fremen watchers far more deeply than landing battalions—stripping Alia of every excuse to cry Corrino invasion.",
                        "next": "b3_a11_e07",
                    },
                ],
            },
            {
                "text": "Bring Tyekanik beside you to Arrakeen and challenge him to judge the new Fremen with open eyes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tyekanik's eyes kindle with grim readiness; walking onto Arrakis beside Duncan's absent ghost and Jessica's calm gaze turns old hatred into sharp battlefield realism.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Jessica quietly warns Prince Farad'n that bringing Emperor Shaddam's famous Sardaukar Bashar openly into Arrakeen risks igniting veteran Fedaykin tempers across the crowded Temple square.",
                        "next": "b3_a11_e07",
                    },
                    {
                        "text": "Inspecting his own ceremonial crysknife trophy before packing, Tyekanik quietly leaves the relic behind in the armory—signaling he journeys to Dune without old grudges.",
                        "next": "b3_a11_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a06_e24",
        "title": "Course Laid for Arrakeen",
        "prose": (
            "Inside the quiet observation cabin of the Corrino diplomatic lighter, the violet shimmer of Guild fold-space dissolves to reveal Arrakis hanging like a bruised amber coin below. "
            "Green irrigation scars now streak the northern hemisphere where wind-traps and qanats choke the shrinking erg, while dust-storms boil above Arrakeen's bronze Temple. "
            "Across the chart table, Farad'n folds Aunt Irulan's maps with calm prana-bindu economy. "
            "Wensicia's pawn never boarded this ship; beside Lady Jessica descends Harq al-Ada, carrying a compact forged for the storm ahead."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Prepare Farad'n for the spiritual terror of Arrakeen's square where the blind Preacher shakes the priesthood.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n listens intently as Jessica describes the tattered blind prophet speaking in Paul's cadence, bracing his nerves for a confrontation beyond ordinary Landsraad statecraft.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "Dismissing desert mystics as symptoms of Alia's decay, Farad'n underestimates the Preacher's hold on the square until Jessica's sharp look checks his cool Salusan rationalism.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Gazing down at the boiling dust-plume over Arrakeen, Jessica feels an icy certainty pierce her composure: the blind voice in the square belongs to the son she mourned.",
                        "next": "b3_a11_e02",
                    },
                ],
            },
            {
                "text": "Review the ecological crisis below so Farad'n sees how greening canals threaten Shai-Hulud and spice alike.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tracing the spreading green bands across the orbital viewer, Farad'n grasps why rebel Fremen smash Alia's qanats—and why any lasting peace must respect the living desert.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Raised on wet volcanic Salusa Secundus, Farad'n momentarily struggles to fathom why anyone would mourn the death of scorching dunes until Jessica names the cost of extinct melange.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "Zooming the orbital optics over the southern Shield Wall, Farad'n spots fresh breach-lines along three shattered qanats—the work of something moving faster than any human saboteur.",
                        "next": "b3_a11_e08",
                    },
                ],
            },
            {
                "text": "Signal Irulan's coded landing frequency to synchronize your arrival with Stilgar's rebel sietches.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A tight-beam reply flashes back from Tabr's hidden relay within seconds, confirming Irulan and Ghanima wait safely behind loyal spears as the lighter enters upper atmosphere.",
                        "next": "b3_a11_e02",
                    },
                    {
                        "text": "Regency orbital pickets intercept the encrypted ping and lock tracking beams onto your hull, turning diplomatic descent into a tense gauntlet past Alia's gunboats.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "Irulan's terse coded reply carries one devastating three-word postscript—Duncan fell bravely—silencing the cramped observation cabin as Jessica closes her eyes in dry, tearless Atreides grief.",
                        "next": "b3_a11_e01",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Pierce the dusty convergence ahead to glimpse the twin crossroads awaiting beneath Alia's bronze doors.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Through stinging spice-haze you sense a vast, inhuman velocity rushing northward across the erg—not doom, but a terrifying metamorphosis that will test every vow Farad'n just swore.",
                        "next": "b3_a11_e08",
                    },
                    {
                        "text": "The nexus ahead fractures into blinding interference where two pre-born wills collide, forcing you back into mortal sight with a metallic taste of melange on your tongue.",
                        "next": "b3_a11_e01",
                    },
                    {
                        "text": "Opening your eyes to meet Farad'n's steady gaze, you realize the calm young Corrino is one of the few anchor-stones capable of surviving the coming worm-king's shadow.",
                        "next": "b3_a11_e02",
                    },
                ],
            },
        ],
    },
]
