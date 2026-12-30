"""Book IV (God Emperor of Dune) · Arc 01: Citadel Over the Sareer, Siona's Raid, D-Wolves & Moneo's Watch.

24 bespoke SweepWeave 0.1.9 encounters (b4_a01_e01 .. b4_a01_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b4_a01_e01",
        "title": "Seven Meters Above the Sareer",
        "prose": (
            "\"Every tyranny sleeps upon the patience of its prey, yet I have taught humanity to dream of teeth in the dark.\" "
            "—The Stolen Journals. "
            "Dusk stains the sheer granite crest of the Citadel while seven meters of ribbed pre-worm flesh rest upon your armored Ixian cart. "
            "Below the high perimeter wall stretches the walled Sareer, the last dry ember of old Arrakis kept arid by orbital satellites. "
            "Beyond the Idaho River, wet cedar forests murmur in evening wind as Majordomo Moneo approaches, watching every silver tremor along your flanks."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Hold the royal cart immobile and let Moneo feel the full gravity of three millennia.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo bows with practiced discipline, recognizing the deliberate hush you impose before storm-work, and quietly unfolds the perimeter dispatches from the Forbidden Forest without trembling.",
                        "next": "b4_a01_e02",
                    },
                    {
                        "text": "The long silence frays Moneo's carefully rehearsed poise; his knuckles whiten around his ridulian slate as he stiffens against the oppressive stillness of your colossal frame.",
                        "next": "b4_a01_e03",
                    },
                    {
                        "text": "Beneath his courtly stillness, Moneo's pulse spikes toward the dark treeline below, betraying that he already suspects whose footprints crossed the outer wall tonight.",
                        "next": "b4_a01_e04",
                    },
                ],
            },
            {
                "text": "Speak gently of the cool cedar wind to test whether Moneo hides fresh panic.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unexpected warmth disarms Moneo's court armor; he exhales softly and admits that odd lantern signals have been glimpsed along the embankment beneath the archive vaults.",
                        "next": "b4_a01_e04",
                    },
                    {
                        "text": "Moneo distrusts gentleness in the Tyrant far more than fury, answering in clipped administrative prose that treats your remark as a prelude to sudden execution.",
                        "next": "b4_a01_e03",
                    },
                    {
                        "text": "Your mild tone tricks Moneo into glancing toward the Forbidden Forest for half a heartbeat, unintentionally exposing the exact sector where his daughter's rebels move.",
                        "next": "b4_a01_e02",
                    },
                ],
            },
            {
                "text": "Turn your cowl toward the dry Sareer and question how much old sand remains.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo recites the satellite humidity margins from memory, honoring your desert nostalgia while dry grit from the Sareer drifts across the granite coping between you.",
                        "next": "b4_a01_e03",
                    },
                    {
                        "text": "Moneo gently protests that river seepage along the lower embankments threatens the perimeter drains, urging you to worry about human trespassers before mourning lost ergs.",
                        "next": "b4_a01_e04",
                    },
                    {
                        "text": "Speaking of desert memory shifts Moneo's guard off his daughter, leaving him blind to the faint flicker of Ixian wire-cutters glinting near the base wall.",
                        "next": "b4_a01_e02",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your spice-steeped awareness across the treeline to weigh tonight's trespass before Moneo speaks.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Probability streams crystallize into silver threads over the pines: six intruders approach the outer vault, yet one burning silhouette slips clean through your oracular mesh.",
                        "next": "b4_a01_e02",
                    },
                    {
                        "text": "The spice vision snaps back against a stubborn blank spot beneath the cedars, sending a violent shudder through your pre-worm segments that drives Moneo two paces backward.",
                        "next": "b4_a01_e03",
                    },
                    {
                        "text": "Your prescient sweep reveals not merely rebels in the timber, but Fish Speaker sentries deliberately delaying their alarm horns as though bound by an older command.",
                        "next": "b4_a01_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e02",
        "title": "Cedar Shadows of the Forbidden Forest",
        "prose": (
            "Three kilometers below the Citadel parapet, damp needles muffle six pairs of stolen Fish Speaker boots moving single-file through the Forbidden Forest. "
            "Siona Atreides leads the column with dark hair bound beneath matte stillcloth, her jaw tight with inherited Atreides stubbornness. "
            "Behind her, nervous students clutch Ixian lock-shunts and dry oilcloth packs while moonlight silvers the sheer perimeter wall of the Sareer. "
            "Far off at the outer kennels, heavy iron chains rattle once against cold stone."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Let the rebels reach the archive outbuilding unimpeded to measure Siona's tactical nerve.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona guides her team across a dry drainage culvert with startling economy of motion, proving that centuries of your quiet breeding program have forged a true predator.",
                        "next": "b4_a01_e06",
                    },
                    {
                        "text": "Two younger conspirators lose their footing on wet shale, clattering loudly enough to wake the outer patrol dogs and forcing Siona to hiss bitter curses.",
                        "next": "b4_a01_e05",
                    },
                    {
                        "text": "By holding back the perimeter alarms, you notice Siona testing the wind like an ancient Fremen scout—suspecting even now that the dark forest is an arranged stage.",
                        "next": "b4_a01_e07",
                    },
                ],
            },
            {
                "text": "Signal the kennel keepers by subtle relay to wake the D-wolves along the eastern ridge.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The silent lupine pack pours along the eastern contour line, herding Siona's companions away from the river bank and strictly toward the narrow vault corridor.",
                        "next": "b4_a01_e05",
                    },
                    {
                        "text": "Siona reads the sudden stillness of forest night-birds before the hounds clear the brush, pivoting her squad downhill in fierce defiance of the intended funnel.",
                        "next": "b4_a01_e07",
                    },
                    {
                        "text": "Even as the kennel bolts slide open, Moneo's coded telemetry lags by eleven seconds—a father's microscopic hesitation hidden inside flawless bureaucratic protocol.",
                        "next": "b4_a01_e06",
                    },
                ],
            },
            {
                "text": "Instruct the Citadel watch to leave the service postern unlocked while sealing the river bridge.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The rebels discover the unlatched postern and slip inside the basalt archive chamber, believing their Ixian bypass tool accomplished what your deliberate omission granted.",
                        "next": "b4_a01_e06",
                    },
                    {
                        "text": "Siona pauses outside the too-easy latch, smelling an imperial trap, and wastes precious minutes scouting the ivy-choked drainage arches while pursuit tightens behind them.",
                        "next": "b4_a01_e05",
                    },
                    {
                        "text": "Closing the river bridge forces Siona toward the high stone aqueduct instead, revealing a secondary escape route her rebels mapped without Moneo's knowledge.",
                        "next": "b4_a01_e07",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the shifting moisture currents rising off the cedar floor to track every rebel stride.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Desert-honed senses parse six distinct trails of displaced dew and crushed resin, letting you trace Siona's exact gait as clearly as footprints across sunlit erg.",
                        "next": "b4_a01_e06",
                    },
                    {
                        "text": "Rain-heavy air off the Idaho River smears the thermal scent trail, reminding you with dull bitterness how thoroughly green Rakis has blurred the clean geometry of Dune.",
                        "next": "b4_a01_e05",
                    },
                    {
                        "text": "Tracing the crushed pine needles uncovers a seventh faint track trailing twenty paces behind Siona—an unscheduled watcher wearing neither Fish Speaker boots nor rebel leather.",
                        "next": "b4_a01_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e03",
        "title": "Micro-Tremors Along the Flanks",
        "prose": (
            "Inside the vaulted High Gallery, torchlight catches the pearlescent sheen of living sandtrout plates stretching from your shoulders to the tapering tail behind the cart. "
            "A sharp involuntary ripple runs down your left flank—the unmistakable kinetic twitch of Shai-Hulud straining against human speech. "
            "Moneo freezes three paces off, every muscle locked in survival reflex as he gauges whether the man Leto or the blind, ravenous Worm rules tonight's audience."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_moneo",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Clamp human discipline over the sandtrout hide and order Moneo to speak without flinching.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your segments settle into motionless stone; Moneo releases a thin breath and delivers the full kennel report with the crisp precision that keeps him alive.",
                        "next": "b4_a01_e06",
                    },
                    {
                        "text": "The effort of reining in four tons of predatory tissue sharpens your tone to iron, making Moneo stumble over the names of the missing archive indices.",
                        "next": "b4_a01_e07",
                    },
                    {
                        "text": "Moneo complies outwardly, yet his eyes flick twice toward the granite pillar where the last Duncan Idaho died—silently measuring how many breaths remain in his own service.",
                        "next": "b4_a01_e08",
                    },
                ],
            },
            {
                "text": "Let the Worm's dry hiss resonate through the gallery to remind Moneo what sleeps beside him.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A cinnamon-sharp gust rolls off your throat as the Worm asserts dominance; Moneo drops to one knee in ancient fear, purged of petty courtly evasions.",
                        "next": "b4_a01_e07",
                    },
                    {
                        "text": "Indulging the Worm pulls your own thoughts toward heatless hunger, forcing you to grip the cart rails while Moneo stares in horrified pity at your fading humanity.",
                        "next": "b4_a01_e08",
                    },
                    {
                        "text": "Through the terror in Moneo's posture you sense something unexpected: a stubborn flash of pride that his daughter still dares to strike against such a monster.",
                        "next": "b4_a01_e06",
                    },
                ],
            },
            {
                "text": "Ask Moneo directly whether he fears the Worm more than he fears failing his daughter.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo lifts his chin with quiet Atreides dignity, replying that he serves the Golden Path precisely so his daughter might one day live beyond fear of either.",
                        "next": "b4_a01_e08",
                    },
                    {
                        "text": "The personal thrust lands like a lash; Moneo's cheek twitches and he retreats into stiff formal titles, refusing to hand you the wound of a father's confession.",
                        "next": "b4_a01_e06",
                    },
                    {
                        "text": "Moneo's carefully measured answer confirms what he dared not write on crystal: he quietly removed Siona's childhood holos from the Citadel before tonight's break-in began.",
                        "next": "b4_a01_e07",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Summon Paul and Chani's quiet steadiness inside your bloodline to quiet the pre-worm spasm.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Familiar desert calm flows from your parents' remembered voices, smoothing every segment until Moneo marvels aloud at how swiftly the human face returns beneath your cowl.",
                        "next": "b4_a01_e06",
                    },
                    {
                        "text": "The inner council answers with unexpected reproach—Paul's voice recoiling from your monstrous hide—leaving a faint tremor along your tail that Moneo tries politely not to notice.",
                        "next": "b4_a01_e08",
                    },
                    {
                        "text": "Drawing on Chani's fierce tenderness alters your cadence enough to startle Moneo, revealing for one naked instant how deeply the old Majordomo misses having a human lord.",
                        "next": "b4_a01_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e04",
        "title": "Lanterns on the Idaho Embankment",
        "prose": (
            "Down beside the mist-wreathed stone embankment of the Idaho River, Fish Speaker sentries sweep muted green glowglobes across rain-heavy sedge. "
            "A runner arrives breathless at the Citadel lift bearing wax-sealed sensor strips from the outer kennels: the D-wolves have struck warm human tracks leading out of the Forbidden Forest toward the lower dictatel vaults. "
            "Moneo receives the strip with steady fingers while river mist curls around the lower ramparts like cold smoke."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Order the Fish Speakers to hold the embankment bridges and leave the forest to the wolves.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Fish Speaker officers salute cleanly and pull their glowglobes back to the bridge arches, turning the dark timber into a stark crucible between rebel speed and lupine jaws.",
                        "next": "b4_a01_e07",
                    },
                    {
                        "text": "A young patrol captain hesitates, longing to win glory by capturing the traitors personally, forcing Moneo to rebuke her sharply before the bridge cordon locks shut.",
                        "next": "b4_a01_e08",
                    },
                    {
                        "text": "Pulling human guards off the treeline exposes an unexpected anomaly on the embankment sensors: someone greased the river-gate hinges with fine Ixian oil hours before sunset.",
                        "next": "b4_a01_e09",
                    },
                ],
            },
            {
                "text": "Dispatch an armed Fish Speaker squad into the cedars with strict orders to take Siona alive.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo's shoulders drop a millimeter in relief as disciplined Fish Speaker squads fan through the brush, armed with stun-nets meant to spare the Atreides bloodline.",
                        "next": "b4_a01_e08",
                    },
                    {
                        "text": "The heavy boots and flashing glowglobes alert the intruders immediately, scattering Siona's band deeper into the thorns where the D-wolves hunt far faster than any soldier.",
                        "next": "b4_a01_e07",
                    },
                    {
                        "text": "Watching the squad depart, you catch the silent prayer on Moneo's lips—and hear a laughing ancestor in your memory remark that mercy always dulls the knife.",
                        "next": "b4_a01_e09",
                    },
                ],
            },
            {
                "text": "Study the humidity and wind telemetry from the embankment before issuing a single word.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Barometric readings confirm an offshore river fog moving south toward the Sareer wall, promising cover for a nimble runner while blinding the kennel hounds along the limestone rim.",
                        "next": "b4_a01_e08",
                    },
                    {
                        "text": "Moneo shifts uneasily as valuable minutes tick away while you inspect dew indices, convinced your ancient detachment has grown indifferent to the theft of imperial records.",
                        "next": "b4_a01_e07",
                    },
                    {
                        "text": "The damp fog rising off the river wakes an old childhood memory of rain first falling on Arrakeen, pulling your mind abruptly into the murmuring chorus of your ancestors.",
                        "next": "b4_a01_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e05",
        "title": "Release of the D-Wolves",
        "prose": (
            "\"They call my hounds cruel because they never bark before the throat closes; yet nature herself hunts without trumpets.\" "
            "—The Stolen Journals. "
            "Iron kennel doors slam back along the cedar fringe, and twelve gaunt D-wolves pour into the dark timber on soundless paws. "
            "Engineered for endurance and silent coordination, they weave through bracken in widening arcs while Siona's rebel band breaks into a desperate run. "
            "Pine boughs whip Siona's cheeks as Topri falls behind, gasping in the wet gloom."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Let the pack run at full predator instinct to winnow Siona from weaker companions.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona sheds every ounce of naive idealism in ten terrible seconds, surging forward with ruthless animal grace while the D-wolves shear away the slowest stragglers behind her.",
                        "next": "b4_a01_e10",
                    },
                    {
                        "text": "Siona wheels back with a stolen Fish Speaker knife to slash a lead wolf's flank, nearly losing her own arm in fierce refusal to abandon her fallen comrades.",
                        "next": "b4_a01_e11",
                    },
                    {
                        "text": "As the beasts close, Siona's terror crystallizes into a hatred so clean and focused it echoes the dead Duncan ghola lying cold beneath your Citadel crypt.",
                        "next": "b4_a01_e12",
                    },
                ],
            },
            {
                "text": "Sound the sub-audible whistle once to slow the lead pair by three heartbeats.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The ultrasonic pulse makes the lead D-wolves check stride on mossy rock, buying Siona the narrow margin she needs to vault the broken culvert wall with her satchel intact.",
                        "next": "b4_a01_e11",
                    },
                    {
                        "text": "The sudden break in pursuit alerts Siona's sharp instinct; she glances back toward the lit Citadel crest, realizing with seething humiliation that the Worm is toying with her.",
                        "next": "b4_a01_e10",
                    },
                    {
                        "text": "Even three seconds of mercy ripples upward through Moneo's telemetry console, confirming to the Majordomo that you secretly cherish his daughter's rebellion far more than his obedience.",
                        "next": "b4_a01_e12",
                    },
                ],
            },
            {
                "text": "Observe the hunt through distant acoustic relays without nudging beast or rebel.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Unmediated by imperial interference, the chase unfolds as pure ecological selection: four rebels fall in the ferns while Siona adapts her stride to the forest floor.",
                        "next": "b4_a01_e10",
                    },
                    {
                        "text": "Standing wholly aloof chills even your own ancient conscience; ancestral whispers inside your skull accuse you of becoming the very beast your sandtrout hide anticipates.",
                        "next": "b4_a01_e12",
                    },
                    {
                        "text": "The cold audio feed picks up Siona screaming a forbidden name—Dar-es-Balat—proving her network already knows where your hidden ridulian archives are slated to be buried.",
                        "next": "b4_a01_e11",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Attune your pre-worm senses to the D-wolves' footfalls to test whether Siona moves like true desert prey.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Through rhythmic vibration you feel Siona break step across loose gravel just as old Fremen walked the open erg, throwing off the pack's coordinated flank by pure blood-memory.",
                        "next": "b4_a01_e11",
                    },
                    {
                        "text": "The scent of spilled blood in the timber wakes the ancient Worm beneath your skin, sending a scalding ripple down your spine that nearly shatters your composure before Moneo.",
                        "next": "b4_a01_e10",
                    },
                    {
                        "text": "Listening to the lupine strides reveals one wolf turning aside from an invisible scent pocket—the exact spot where Siona's boots vanish into cold mist beside the old crypt vents.",
                        "next": "b4_a01_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e06",
        "title": "The Dictatel Vault at Citadel Base",
        "prose": (
            "Inside the low basalt archive chamber tucked into the Citadel's northern root, stale spice-scented air clings to shelves of brushed titanium. "
            "Siona cracks a plaz strongbox with an Ixian resonant wedge and lifts out thin sheets of ridulian crystal paper alongside rolled structural surveys of the Royal Road. "
            "Across the room, a dark Ixian dictatel hums softly on standby, its sapphire lens drinking in every whisper of her panicked crew as distant branches snap outside."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Allow Siona to take the ridulian journals along with the Royal Road bridge surveys.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona stuffs both the personal journals and the structural bridge charts into her oilcloth satchel, carrying away the exact intellectual poison needed to ripen her hatred into purpose.",
                        "next": "b4_a01_e11",
                    },
                    {
                        "text": "Her companion Ulot urges her to burn the personal journals as useless Tyrant ravings, forcing Siona to fight her own cell just to keep the crystal sheets.",
                        "next": "b4_a01_e13",
                    },
                    {
                        "text": "As her fingers sweep the strongbox, the dictatel catches a hidden Ixian micro-seal stamped beneath her lock-wedge—proving Ixian technicians quietly armed her raid from off-world.",
                        "next": "b4_a01_e12",
                    },
                ],
            },
            {
                "text": "Trigger the dictatel's archival playback so your ancient voice fills the dark basalt vault.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your recorded voice rolls from the dark speaker in quiet sorrow, freezing two rebels in terror while Siona stares straight into the sapphire lens with blazing, unbowed defiance.",
                        "next": "b4_a01_e11",
                    },
                    {
                        "text": "Siona smashes the dictatel casing with her heavy wrench, cutting your voice mid-sentence and scattering sapphire shards across the floor before bolting into the wet pines.",
                        "next": "b4_a01_e13",
                    },
                    {
                        "text": "The sudden playback draws an unintended listener at the crypt doorway—a Fish Speaker novice who overhears your private confession about the dead Duncan ghola before seals slam shut.",
                        "next": "b4_a01_e12",
                    },
                ],
            },
            {
                "text": "Lock the inner vault louvers remotely to trap the weaker rebels while leaving the drain open.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Heavy stone baffles drop with a dull thud; Siona spots the low runoff grating instantly and wriggles free with the satchel while the slower conspirators scramble blindly.",
                        "next": "b4_a01_e13",
                    },
                    {
                        "text": "Trapped inside the dimming chamber, the remaining students smash archival shelves in desperate fury, destroying three centuries of regional spice ledgers before Fish Speakers breach the seal.",
                        "next": "b4_a01_e11",
                    },
                    {
                        "text": "Reviewing the vault's acoustic trace reveals that one captured rebel whispers Bene Gesserit prana-bindu calming prayers—exposing Sisterhood spies tucked inside Siona's youthful movement.",
                        "next": "b4_a01_e12",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Probe the crystal sheets Siona touches to glimpse which future scholar first decodes them.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For a dizzying flash you glimpse bright sands fifteen centuries ahead, archaeologists lifting intact ridulian cases from Dar-es-Balat while humanity blooms across uncounted galaxies.",
                        "next": "b4_a01_e11",
                    },
                    {
                        "text": "The moment Siona's palm closes over the crystal folio, your vision snaps white and empty—her genetic shield erasing even the ink your own flippers dictated.",
                        "next": "b4_a01_e13",
                    },
                    {
                        "text": "Between the shimmering futures of Dar-es-Balat flickers an older memory: Duncan Idaho's bewildered eyes reading those very pages beside a raining river gorge.",
                        "next": "b4_a01_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e07",
        "title": "Blood on the Pine Needles",
        "prose": (
            "A thin human scream rips across the Forbidden Forest and breaks off beneath the wet crunch of lupine jaws. "
            "Up on the high balcony, desert-sharp hearing carries the ragged gasp of Siona's lungs as she refuses to slow her stride, clutching the leather pouch of Stolen Journals tight against her ribs. "
            "Two of her closest friends lie cooling on the soaked pine needles while the D-wolves pivot silently to cut off the orchard trail."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Endure the weight of those young deaths in silence as the unavoidable price of survival.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You fold your flippers across your chest and accept the blood-debt without flinching, knowing every grief Siona swallows tonight steels her against the coming millennia.",
                        "next": "b4_a01_e13",
                    },
                    {
                        "text": "Your stony calm provokes a storm of bitter protests inside Other Memory, where Paul Muad'Dib reminds you how swiftly necessity curdles into monstrous habit.",
                        "next": "b4_a01_e12",
                    },
                    {
                        "text": "Below in the mud, Siona pauses for one defiant second to smear her friend's blood across her brow—an oath of kanly older than your entire empire.",
                        "next": "b4_a01_e14",
                    },
                ],
            },
            {
                "text": "Order the kennel handlers to call off the pack before another student falls in the dark.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A sharp recall tone echoes off the Sareer cliff; the D-wolves peel back into the ferns, sparing one bruised survivor while Siona vanishes toward the irrigation culverts.",
                        "next": "b4_a01_e13",
                    },
                    {
                        "text": "Two blood-maddened hounds ignore the first whistle, forcing Fish Speaker handlers to burn them down with stun-beams while the forest erupts in chaotic green light.",
                        "next": "b4_a01_e14",
                    },
                    {
                        "text": "Sparing the wounded student hands Moneo a living witness who whispers that a dead Duncan ghola's old notes first pointed their cell toward the archive postern.",
                        "next": "b4_a01_e12",
                    },
                ],
            },
            {
                "text": "Have Fish Speaker medics recover the fallen rebels for quiet burial outside Onn.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo executes the quiet recovery before dawn breaks, honoring old Fremen water-respect in private while keeping the city plazas undisturbed by public executions.",
                        "next": "b4_a01_e14",
                    },
                    {
                        "text": "Rumor spreads through the barracks anyway; Fish Speakers murmur that hiding rebel corpses looks like weakness rather than the blazing certainty of their God Emperor.",
                        "next": "b4_a01_e13",
                    },
                    {
                        "text": "Examining the fallen rebels' pockets reveals small Ixian timepieces synchronized to the precise landing window of the Tleilaxu shuttle carrying a new Duncan ghola.",
                        "next": "b4_a01_e12",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the crimson thread of Siona's grief forward to see whether it breaks or tempers her.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Where your sight can touch the walls around her void, every surrounding eddy bends toward fierce resilience—her grief does not crush her, it hardens her into diamond.",
                        "next": "b4_a01_e13",
                    },
                    {
                        "text": "The spice trance collapses into static the instant you fix upon her tears, leaving an aching headache behind your brow and the unmistakable smell of ozone.",
                        "next": "b4_a01_e14",
                    },
                    {
                        "text": "Around Siona's blind spot you catch a haunting collateral echo: the same sorrow mirrored in Duncan Idaho's eyes three hundred iterations ago beneath these walls.",
                        "next": "b4_a01_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e08",
        "title": "The Sareer Wall and the Unseen Scent",
        "prose": (
            "Breathing hard through cedar mist, Siona races beside the tall perimeter barrier separating green irrigated Rakis from the golden wasteland of the Sareer. "
            "Dry desert dust blows down over the stonework and sticks to the sweat along her cheekbone. "
            "Above on the Citadel rampart, you sweep your prescient web across the boundary—and feel an electric thrill strike through thirty-five centuries of weariness as Siona's silhouette slips wholly out of oracular sight."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Savor the astonishing blank space in your vision without attempting to force sight upon her.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For the first time in centuries, surprise tastes sweeter than melange; you watch the blank ripple glide along the Sareer wall, thanking silent fate that humanity can hide again.",
                        "next": "b4_a01_e13",
                    },
                    {
                        "text": "Your audible sigh of joy confuses Moneo beside the lift, who mistakes your exultation over his daughter's invisibility for a terrifying new madness taking hold.",
                        "next": "b4_a01_e15",
                    },
                    {
                        "text": "Accepting the blind spot sharpens your mundane eyes instead: dry wind off the Sareer lifts dust from Siona's coat, revealing how naturally her lungs drink desert air.",
                        "next": "b4_a01_e14",
                    },
                ],
            },
            {
                "text": "Drive melange-fueled prescience straight against the void to test the absolute limits of her shield.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your oracle crashes against an impenetrable silver hush; though you can infer her vector from shaken branches and running wolves, Siona herself remains gloriously unmapped.",
                        "next": "b4_a01_e13",
                    },
                    {
                        "text": "Forcing the trance triggers a harsh cinnamon flush across your cheeks and makes the Worm thrash inside your segments, buckling two stone pavers beneath the royal cart.",
                        "next": "b4_a01_e14",
                    },
                    {
                        "text": "Pushing at her shield reveals a second, distant blind spot descending from orbit—not biological like Siona, but cold, metallic, and unmistakably stamped with Ixian craft.",
                        "next": "b4_a01_e15",
                    },
                ],
            },
            {
                "text": "Watch the wind spill dry sand over the parapet onto Siona and judge her desert blood.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona neither coughs nor wipes her eyes as Sareer grit sweeps past; she instinctively turns her shoulder into the dry gust, carrying old Fremen reflexes in her bones.",
                        "next": "b4_a01_e14",
                    },
                    {
                        "text": "Siona spits angrily into the blowing sand, cursing your preserved desert as a tyrant's toy while Fish Speaker spotlights begin sweeping the lower wall.",
                        "next": "b4_a01_e15",
                    },
                    {
                        "text": "The dry wind carries faint spice traces off the Sareer ridge, reminding you that no living wild worm survives there yet—only the waiting pearl sleeping inside your own body.",
                        "next": "b4_a01_e13",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Map every branch and raindrop around Siona's negative space to confirm true genetic immunity.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "By reading the intact lattice surrounding her absence, you confirm what three thousand years sought: her invisibility is clean, heritable, and immune even to hunter-seeker oracles.",
                        "next": "b4_a01_e13",
                    },
                    {
                        "text": "Tracing the negative outline strains your concentration until Fish Speaker guards rush forward in alarm, misreading your rigid silence as a seizure of the Worm.",
                        "next": "b4_a01_e15",
                    },
                    {
                        "text": "The perimeter lattice confirms Siona's shield, yet also reveals that her immunity leaves a faint shadow across Moneo's own future—foreshadowing a high bridge swaying in rain.",
                        "next": "b4_a01_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e09",
        "title": "Council of the Inner Dead",
        "prose": (
            "While boots and lupine claws tear across the forest floor below, the parliament inside your skull rouses like dry surf beating on basalt. "
            "Paul Muad'Dib stands beside Chani in remembered stillsuit gray, grieving the weight of your three-millennium empire. "
            "Ghanima's sharp laughter cuts across Alia's haunted warning, while ancient Harum holds the golden treaty that keeps a million ancestral tongues from swallowing your sovereign mind into Abomination."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Grant Chani the floor to judge whether anything of Sietch Tabr still breathes inside you.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's clear desert gaze cuts through imperial vanity without cruelty, reminding you that love of water-discipline began as protection of life rather than worship of power.",
                        "next": "b4_a01_e14",
                    },
                    {
                        "text": "Chani recoils from the cold arithmetic of D-wolves hunting young Atreides kin, leaving an icy silence across your inner council that even Harum struggles to bridge.",
                        "next": "b4_a01_e15",
                    },
                    {
                        "text": "In the quiet after Chani speaks, Alia's shadow whispers that you keep your mother's memory close only to soften the loneliness waiting on the orbital manifest.",
                        "next": "b4_a01_e16",
                    },
                ],
            },
            {
                "text": "Invoke Harum's stern treaty to silence every arguing ancestor behind iron mental discipline.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ancient Egyptian cadence rings through the inner crowd; a million voices bow in ordered ranks, restoring razor clarity before the dawn tribunal and orbital dispatches.",
                        "next": "b4_a01_e15",
                    },
                    {
                        "text": "Several unruly desert ancestors slam back against Harum's mental wall, leaving a metallic taste of cinnamon bile on your tongue as your eyelids snap open.",
                        "next": "b4_a01_e14",
                    },
                    {
                        "text": "Imposing Harum's rigid silence quiets the dead, yet leaves an uneasy echo of Baron Harkonnen's old mockery humming at the margins—a warning against unchecked absolutism.",
                        "next": "b4_a01_e16",
                    },
                ],
            },
            {
                "text": "Listen to Alia's cautionary whisper about the danger of facing an unseen adversary alone.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's hard-won clarity alerts you to how easily pride blinds an oracle, turning your attention directly toward the encrypted Ixian and Tleilaxu manifests arriving from orbit.",
                        "next": "b4_a01_e16",
                    },
                    {
                        "text": "Opening space to Alia's voice invites the restless tremor of her old Abomination, forcing you to burn precious focus walling off darker ancestral appetites.",
                        "next": "b4_a01_e15",
                    },
                    {
                        "text": "Alia laughs softly at your sudden caution, pointing out that the only adversary you truly crave is one clever enough to pry the Golden Path from your claws.",
                        "next": "b4_a01_e14",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Harmonize Paul, Chani, and Harum into one council to weigh the night's sacrifice.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three towering memories lock into rare equilibrium inside your chest, uniting desert mercy with pharaonic resolve so you greet the coming sunrise unbroken in mind.",
                        "next": "b4_a01_e14",
                    },
                    {
                        "text": "Paul breaks harmony first, unable to endorse a peace enforced by Fish Speaker zealots, fracturing the meditation into overlapping echoes of Arrakeen's vanished wind.",
                        "next": "b4_a01_e15",
                    },
                    {
                        "text": "The blended council unlocks a forgotten Bene Gesserit cipher from Lady Jessica's youth—illuminating an unexpected clause buried inside the Guild-Ixian diplomatic dispatch.",
                        "next": "b4_a01_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e10",
        "title": "Moneo Before the Worm",
        "prose": (
            "\"To serve a god who remembers your earliest grandfathers is to stand naked inside every breath you draw.\" "
            "—Conversations with the Majordomo, Dar-es-Balat. "
            "Inside the cool stone crypt beneath the Citadel, cinnamon spice-scent thickens around your shadowed hood. "
            "Moneo stands rigidly at attention, reporting four dead intruders in the Forbidden Forest and a missing folio of ridulian crystal pages. "
            "He has not yet spoken his daughter's name, though sweat beads faintly at his gray temple."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Speak Siona's name calmly and ask Moneo whether he believes she reached Onn alive.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo swallows once, steadies his gaze against yours, and answers truthfully that Siona has always been swifter than her companions—and far harder to break.",
                        "next": "b4_a01_e17",
                    },
                    {
                        "text": "Hearing his daughter's name from your hood drains the color from Moneo's cheeks; he drops to one knee pleading for his own life to stand forfeit for hers.",
                        "next": "b4_a01_e18",
                    },
                    {
                        "text": "Moneo's swift confirmation reveals that he already received a coded bird-note from Onn's market quarter before stepping into the Citadel lift to face you.",
                        "next": "b4_a01_e19",
                    },
                ],
            },
            {
                "text": "Shift your massive coils closer until the stone floor vibrates beneath Moneo's boots.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The pre-worm bulk glides forward like an avalanche; Moneo stands his ground without stepping back, earning a rare, quiet flash of Atreides respect behind your ancient eyes.",
                        "next": "b4_a01_e18",
                    },
                    {
                        "text": "Moneo flinches involuntarily as your ribbed flank brushes his sleeve, and the raw animal smell of his terror pulls the Worm dangerously close to the surface.",
                        "next": "b4_a01_e19",
                    },
                    {
                        "text": "Even under four tons of looming threat, Moneo refuses to disclose Siona's cellar refuge—proving that thirty years of court service never erased the rebel he once was.",
                        "next": "b4_a01_e17",
                    },
                ],
            },
            {
                "text": "Remind Moneo of his own youthful rebellion and how the desert once remade him.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A wistful shadow softens Moneo's lined face; he remembers his own terrifying night in the Sareer and understands without words what crucible waits ahead for Siona.",
                        "next": "b4_a01_e19",
                    },
                    {
                        "text": "Moneo stiffens against the memory, insisting bitterly that he surrendered his pride to save humanity whereas Siona burns with an anger no desert sermon can tame.",
                        "next": "b4_a01_e17",
                    },
                    {
                        "text": "Recalling Moneo's youth exposes an unspoken fracture between father and daughter: Siona despises Moneo's submission far more fiercely than she hates your physical throne.",
                        "next": "b4_a01_e18",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch a resonant Atreides command straight into Moneo's chest to strip away courtly evasion.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three thousand years of harmonic mastery strike Moneo's nerve-lattice cleanly; he speaks without shield, confessing he left Siona's path through the culvert unguarded.",
                        "next": "b4_a01_e18",
                    },
                    {
                        "text": "Moneo bites his own lip bloody to resist total vocal compulsion, glaring back with brief, startling Atreides fury that proves the old breeding line still carries teeth.",
                        "next": "b4_a01_e17",
                    },
                    {
                        "text": "Under the Voice, Moneo admits something far stranger than parental shelter: he has been secretly reading copies of your old desert poems to keep himself human.",
                        "next": "b4_a01_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e11",
        "title": "The Ridulian Pages of Dar-es-Balat",
        "prose": (
            "You illuminate a palm-sized Ixian holo-slate showing archival mirrors of the sheets Siona carried into the night: dense lines of archaic script dictated for eyes not yet born. "
            "Every confession of your loneliness, every indictment of stagnant empire, now rides in a rebel girl's soaked satchel. "
            "Moneo hovers beside the slate, asking in a taut whisper whether Fish Speaker pickets should close every ferry along the Idaho River before sunrise."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Forbid any ferry blockade and let Siona read every candid line she stole.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo stares in quiet wonder as you dismiss the river cordon, grasping at last that the stolen crystal pages are a lesson aimed directly at Siona's conscience.",
                        "next": "b4_a01_e19",
                    },
                    {
                        "text": "Moneo argues sharply that unchecked distribution will inflame the Sisterhood and Ixian spies in Onn, warning that candor from a god invites mockery before rebellion.",
                        "next": "b4_a01_e18",
                    },
                    {
                        "text": "Leaving the ferries open ensures Siona reaches her cellar undisturbed—yet a Bene Gesserit observer posing as a grain clerk notes the odd lack of pursuit with sudden interest.",
                        "next": "b4_a01_e20",
                    },
                ],
            },
            {
                "text": "Order selective checkpoints on the bridges while keeping the Fish Speaker barracks ignorant of what vanished.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tightly compartmentalized bridge checkpoints preserve the appearance of imperial vigilance across the river while preventing idle panic or loose rumor from contaminating the coming Siaynoq ceremonies.",
                        "next": "b4_a01_e18",
                    },
                    {
                        "text": "Ambiguous orders frustrate the Fish Speaker officers on bridge duty, causing clumsy searches of vegetable carts that sour Onn's merchants before the new ghola arrives.",
                        "next": "b4_a01_e20",
                    },
                    {
                        "text": "Keeping the contents secret only whets curiosity: a clever Fish Speaker archivist quietly copies the vault inventory log, guessing that the missing sheets hold heresy.",
                        "next": "b4_a01_e19",
                    },
                ],
            },
            {
                "text": "Compare your secret journals aloud with Princess Irulan's ancient court histories of Paul Muad'Dib.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You remark dryly that Irulan hid the man inside myth whereas you hide the myth inside honest confession; Moneo smiles faintly, eased by the philosophical detour.",
                        "next": "b4_a01_e19",
                    },
                    {
                        "text": "Moneo bristles at literary philosophy while rebel cells hold Citadel blueprints, reminding you politely that structural diagrams of the Royal Road are not harmless poetry.",
                        "next": "b4_a01_e18",
                    },
                    {
                        "text": "Invoking Irulan's chronicles stirs a sharp realization: whoever reads your stolen hand tonight will recognize the lonely human voice buried beneath four tons of sandtrout.",
                        "next": "b4_a01_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e12",
        "title": "The Cold Slab of the Previous Duncan",
        "prose": (
            "In a quiet basalt alcove below the crypt rests the shrouded body of the most recent Duncan Idaho ghola, broken three weeks past when he hurled himself at your royal cart with a stolen lasgun. "
            "Again and again across thirty-five centuries, Tleilaxu axolotl tanks return your oldest friend intact in youth and fiercely loyal to a vanished House Atreides. "
            "Tomorrow morning a fresh Duncan steps off the Guild shuttle—still unscarred by what you have become."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Rest one vestigial hand beside the shroud and mourn the friend your empire keeps killing.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Grief older than cities softens your ancient voice; Moneo bows his head at the alcove threshold, witnessing the rare, fragile boy who still loves Duncan Idaho.",
                        "next": "b4_a01_e20",
                    },
                    {
                        "text": "Even in mourning, your monstrous shadow covers the entire slab—reminding Moneo bitterly that your affection for Duncan has never kept a single ghola from dying.",
                        "next": "b4_a01_e19",
                    },
                    {
                        "text": "Touching the cold linen uncovers a faint scrap of Siona's wax-marked cipher tucked beneath Duncan's collar—proof the previous ghola aided her rebels before his final charge.",
                        "next": "b4_a01_e21",
                    },
                ],
            },
            {
                "text": "Instruct Moneo to inspect the incoming ghola's Tleilaxu seals for hidden assassination triggers.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo logs the biometric baselines and neural-resonance checks without delay, ensuring the new Duncan enters service free of crude Tleilaxu conditioning hooks.",
                        "next": "b4_a01_e20",
                    },
                    {
                        "text": "Moneo warns that intrusive probing at the landing field will immediately alienate the proud Swordmaster, sowing fresh hostility before you even exchange greetings.",
                        "next": "b4_a01_e21",
                    },
                    {
                        "text": "Checking the Tleilaxu manifest reveals an unusual surcharge paid not in melange but in Ixian circuit-glass—hinting at quiet coordination between two rival powers.",
                        "next": "b4_a01_e19",
                    },
                ],
            },
            {
                "text": "Reflect aloud that Duncan remains your necessary anchor to pre-imperial honor and moral outrage.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo nods slowly, recognizing why you keep summoning an honest man out of the dead past to measure how far your Peace has bent human dignity.",
                        "next": "b4_a01_e19",
                    },
                    {
                        "text": "Moneo ventures a rare rebuke, whispering that using an honorable ghost as a whetstone for tyranny feels crueler than the D-wolves prowling outside.",
                        "next": "b4_a01_e21",
                    },
                    {
                        "text": "Your reflection echoes down the damp stone corridor where a Fish Speaker sentinel listens silently, suddenly wondering why her God prefers an ancient rebel over loyal priests.",
                        "next": "b4_a01_e20",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Walk back through three hundred buried Duncans to recall the first Swordmaster on Caladan.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sea-salt wind off Castle Caladan fills your memory: young Duncan laughing with a practice blade in Paul's courtyard, gifting you the exact cadence needed to greet tomorrow's ghola.",
                        "next": "b4_a01_e20",
                    },
                    {
                        "text": "Too many dying Duncans crowd the corridor of memory at once—betrayed, weeping, defiant—sending a cold shudder through your hide that sends Moneo reaching for his chair.",
                        "next": "b4_a01_e19",
                    },
                    {
                        "text": "Among the hundred past lives surfaces a startling pattern: every Duncan who met a woman of Siona's temper turned from passive bodyguard into decisive regicide.",
                        "next": "b4_a01_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e13",
        "title": "The Crossing at the Old Water-Gate",
        "prose": (
            "Smeared in cedar resin and dried D-wolf spittle, Siona drops through a crumbling irrigation culvert where the Forbidden Forest meets the outer fig orchards of Onn. "
            "Water laps cold against her shins as she checks the intact wax seals around the stolen ridulian sheets and Royal Road charts. "
            "Her chest heaves in the dark tunnel while she whispers the names of her dead friends, binding every breathless vow to the downfall of the Worm."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Keep all Fish Speaker scouts away from the orchard culvert so Siona escapes cleanly.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona climbs out between wet fig trunks under low mist, carrying her intact satchel into Onn with the fierce exhilaration of a survivor who outran a god's hounds.",
                        "next": "b4_a01_e22",
                    },
                    {
                        "text": "The eerie absence of patrol boats along the canal sharpens Siona's suspicion, convincing her that an unseen watcher inside her father's office bought her escape with disgrace.",
                        "next": "b4_a01_e21",
                    },
                    {
                        "text": "As she slips past the orchard boundary marker, her path crosses within fifty meters of the morning shuttle road carrying the newly awakened Duncan Idaho ghola.",
                        "next": "b4_a01_e20",
                    },
                ],
            },
            {
                "text": "Have a lone Fish Speaker courier leave an unsigned stillsuit water-flask near the culvert exit.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona inspects the weathered desert flask with trembling hands, drinks two careful swallows by instinct, and carries the quiet riddle of Fremen mercy into her cellar hideout.",
                        "next": "b4_a01_e21",
                    },
                    {
                        "text": "Enraged by what she reads as the Tyrant's condescending charity, Siona hurls the water-flask against the stone sluice wall and runs on with a parched, defiant throat.",
                        "next": "b4_a01_e22",
                    },
                    {
                        "text": "The Fish Speaker courier who placed the flask pauses beside the morning caravan road, glimpsing the newly landed Duncan ghola and whispering a silent prayer to Siaynoq.",
                        "next": "b4_a01_e20",
                    },
                ],
            },
            {
                "text": "Monitor the orchard drainage grates silently to identify which rebel safe-house opens for her.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Acoustic taps along the old cistern trace Siona cleanly to a quiet carpenter's cellar in Onn without alarming a single neighbor or tipping off rival conspirators.",
                        "next": "b4_a01_e22",
                    },
                    {
                        "text": "Siona spots the wet glint of an acoustic bead wedged inside the grating, crushes it beneath her heel, and vanishes into the tangled alleys of Festival City.",
                        "next": "b4_a01_e21",
                    },
                    {
                        "text": "Before the grate sensor dies, it records a hushed password spoken by her cellar host—the exact old Caladan battle-cry Duncan Idaho taught his house guards.",
                        "next": "b4_a01_e20",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Judge the discipline of Siona's breathing through the damp stone culvert as an elder of the erg.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even soaked in canal water, Siona regulates her inhalations with unconscious Fremen water-economy, proving the harsh desert spirit sleeps intact beneath three thousand green years.",
                        "next": "b4_a01_e21",
                    },
                    {
                        "text": "The stench of stagnant orchard silt overwhelms your desert nostalgia, reminding you how painfully far Rakis has drifted from the dry purity of Sietch Tabr.",
                        "next": "b4_a01_e22",
                    },
                    {
                        "text": "Measuring her steady pulse confirms she has already begun plotting an alliance with whoever steps off the Tleilaxu shuttle bearing Duncan Idaho's remembered face.",
                        "next": "b4_a01_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e14",
        "title": "A Pinch of Dry Sand from the Sareer",
        "prose": (
            "\"They wonder why I keep a desert inside stone walls when water could bloom across the globe; they forget that a fish cannot remember the dry wind that forged its lungs.\" "
            "—The Stolen Journals. "
            "On the high southern terrace, you press your vestigial hand into an alabaster urn filled with scorching, unwatered Sareer sand. "
            "Orbital weather towers hold back every cloud over those golden dunes so the last living sandworm never forgets the dry music of Arrakis."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Let the dry quartz sift over your pale knuckles and honor Stilgar's vanished desert world.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dry warmth prickles across your living sandtrout hide, grounding your mind in old Naib discipline before you turn to inspect the royal cart and morning dispatches.",
                        "next": "b4_a01_e23",
                    },
                    {
                        "text": "Inside memory, Stilgar's gruff ghost scorns your walled sandbox, insisting that a caged desert ringed by canals is no more free than a tame hawk on brass wire.",
                        "next": "b4_a01_e21",
                    },
                    {
                        "text": "Sifting the pale grains reveals a tiny flake of blue spice-crust blown off the distant dune ridge—silent witness that dormant life waits beneath the dry floor.",
                        "next": "b4_a01_e22",
                    },
                ],
            },
            {
                "text": "Order the weather satellites to widen the Sareer's dry rim by another ten kilometers.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Weather technicians adjust the orbital mirrors at once; the distant cloud bank shears cleanly back, widening the stark desert arena where Siona's coming trial must unfold.",
                        "next": "b4_a01_e22",
                    },
                    {
                        "text": "Provincial irrigators along the outer border file anxious petitions through Moneo, protesting that sudden dry heat will wither three seasons of young olive trees.",
                        "next": "b4_a01_e23",
                    },
                    {
                        "text": "Extending the arid band scorches an old smugglers' cistern along the Sareer wall, inadvertently flushing out Siona's secret cache of spare Ixian climbing pins.",
                        "next": "b4_a01_e21",
                    },
                ],
            },
            {
                "text": "Weigh whether humanity's melange addiction must starve entirely before the Scattering begins.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Clarity sharpens like flint: by choking the empire's spice supply to a precious trickle, you force Guild, Sisterhood, and Ixians alike to hunger for escape beyond your grasp.",
                        "next": "b4_a01_e22",
                    },
                    {
                        "text": "Chani's remembered voice aches inside your ribs at the thought of planets trembling in spice withdrawal, questioning whether salvation truly requires universal famine.",
                        "next": "b4_a01_e21",
                    },
                    {
                        "text": "Calculating your own private melange hoard beneath the Sareer floor reminds you how desperately both the Guild and Bene Gesserit will bargain once your royal cart rolls south.",
                        "next": "b4_a01_e23",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Wake the dormant sandtrout memory in your skin to smell how deeply Rakis still yearns for worms.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Every living plate across your flanks hums in dry anticipation; you feel the exact day centuries after your death when ten thousand sandtrout will reclaim Rakis into Dune.",
                        "next": "b4_a01_e23",
                    },
                    {
                        "text": "Waking the sandtrout hunger sends a searing wave of thirst down your gullet, forcing you to seal your nostrils against the damp orchard wind rising from the river.",
                        "next": "b4_a01_e22",
                    },
                    {
                        "text": "In the deep chemical resonance of your own hide you sense the paradox clearly: the water that kills you will liberate the very worms your empire destroyed.",
                        "next": "b4_a01_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e15",
        "title": "Fish Speaker Tribunal at Dawn",
        "prose": (
            "Before the Citadel lift doors, two young Fish Speaker officers kneel on damp slate in blue-and-gold tunics streaked with cedar mud. "
            "Their faces burn with ecstatic devotion as they report the recovery of four dead rebels and beg immediate leave to put the surrounding hamlets of Tuono to the torch. "
            "Beside your royal cart, Moneo watches their eager, unlined cheeks with a cold shiver of revulsion he barely conceals."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Forbid any reprisal against Tuono and remind the officers why women hold your peace.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The officers bow low in chastened awe as you instruct them that male armies burn villages while Fish Speakers preserve hearth and harvest; Moneo exhales in quiet gratitude.",
                        "next": "b4_a01_e23",
                    },
                    {
                        "text": "Obeying outwardly, the senior commander rises with wounded pride glittering behind her eyes, privately convinced that softer priests are whispering poison into her God's ear.",
                        "next": "b4_a01_e24",
                    },
                    {
                        "text": "Your stern restraint calms the barracks, yet an observant officer notices you never asked for the fugitive woman's description—and silently memorizes that omission.",
                        "next": "b4_a01_e22",
                    },
                ],
            },
            {
                "text": "Approve orderly house-to-house questioning across Tuono while strictly forbidding lethal weapons, arrests, or burning.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Disciplined sweeps through Tuono rattle rebel sympathizers without creating martyrs, keeping pressure crisp enough to sharpen Siona's resolve without exposing her safe-house.",
                        "next": "b4_a01_e23",
                    },
                    {
                        "text": "Overzealous cadets overturn looms and frighten elders in Tuono's market square, driving angry village youths straight into the waiting recruitment network of Siona's rebels.",
                        "next": "b4_a01_e24",
                    },
                    {
                        "text": "During the inspections, a sharp-eyed Fish Speaker discovers an Ixian cipher crystal hidden in an innkeeper's flour jar—linking local insurgents to the arriving embassy.",
                        "next": "b4_a01_e22",
                    },
                ],
            },
            {
                "text": "Ask the kneeling officers whether they love the God Emperor more than they love obedience.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The philosophical riddle catches both commanders off balance, turning blind bloodlust into earnest contemplation as they vow to master their fury before Siaynoq.",
                        "next": "b4_a01_e22",
                    },
                    {
                        "text": "The younger officer bursts into ecstatic tears, swearing she would leap from the Citadel cliff on a single syllable—disturbing even Moneo with the brittle edge of fanaticism.",
                        "next": "b4_a01_e24",
                    },
                    {
                        "text": "Lady Jessica's dry voice echoes in your memory, noting how easily religious theater replaces real thinking—and warning that one of these devout soldiers may one day shoot on command.",
                        "next": "b4_a01_e23",
                    },
                ],
            },
            {
                "text": "[VOICE] Lock both officers into sudden stillness with a Bene Gesserit cadence tempered across three millennia.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A single low harmonic strips fanatic adrenaline straight from their bloodstreams; both commanders rise with clear, sober eyes and salute Moneo's restrained patrol charter.",
                        "next": "b4_a01_e23",
                    },
                    {
                        "text": "The sheer ancient weight of your Voice drops one officer fainting onto the damp slate, forcing Moneo to summon medics while whispering that mortals shatter easily.",
                        "next": "b4_a01_e22",
                    },
                    {
                        "text": "Even while pinned under vocal compulsion, the senior commander's gaze locks onto the distant sunrise over the Sareer—already dreaming of the holy martyrdom her order craves.",
                        "next": "b4_a01_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e16",
        "title": "The Tleilaxu Manifest and the Ixian Crate",
        "prose": (
            "Green orbital relays flicker across the crypt console as a Spacing Guild Heighliner settles into high orbit above Rakis. "
            "Two priority clearances demand your seal before dawn: a Bene Tleilax shuttle bringing a freshly awakened Duncan Idaho ghola down to the Citadel field, and an Ixian diplomatic barge carrying an ambassador shaped inside a shielded no-globe beyond your oracular reach. "
            "Cinnamon incense curls motionless in the sealed chamber while empires press gently against your walls."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Grant landing clearance to both vessels immediately to watch how rival powers collide.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Both landing beacons flare emerald over Onn's field; within hours a resurrected Swordmaster and an unreadable Ixian envoy will enter your court on intersecting paths.",
                        "next": "b4_a01_e24",
                    },
                    {
                        "text": "Moneo objects tightly that welcoming an unscreened Ixian envoy and a volatile Tleilaxu ghola on the same morning doubles every security risk around the Citadel.",
                        "next": "b4_a01_e23",
                    },
                    {
                        "text": "Authorizing simultaneous docking exposes a quiet signal burst bouncing between the Ixian barge and Onn's lower market—proof that rebel runners already anticipate the ambassador's arrival.",
                        "next": "b4_a01_e17",
                    },
                ],
            },
            {
                "text": "Hold the Ixian diplomatic barge in high orbit until Fish Speakers audit every crate.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Customs frigates intercept the Ixian tender smoothly, forcing the embassy to disclose its passenger manifest and revealing the gentle, unfamiliar name of Hwi Noree.",
                        "next": "b4_a01_e23",
                    },
                    {
                        "text": "The Ixian ambassador transmits an impeccably polite protest citing ancient CHOAM covenants, embarrassing Moneo's protocol office while the Guild Steersmen murmur in dark spice-gas tanks.",
                        "next": "b4_a01_e24",
                    },
                    {
                        "text": "Delaying the Ixian barge gives Siona uninterrupted candlelight hours in Onn to read through the stolen journals before the city's attention shifts toward the Festival.",
                        "next": "b4_a01_e17",
                    },
                ],
            },
            {
                "text": "Accept the Tleilaxu ghola quietly while demanding the Guild reveal what Ix hid inside its globe.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Terrified of spice-ration reductions, the Guild representative confesses that Ix constructed a mechanical chamber utterly opaque to prescience—an invention you secretly prayed they would perfect.",
                        "next": "b4_a01_e24",
                    },
                    {
                        "text": "The Guild Navigator hides behind diplomatic riddles, refusing to implicate Ixian engineers while Tleilaxu handlers smirk at the first crack in your omniscient aura.",
                        "next": "b4_a01_e23",
                    },
                    {
                        "text": "Pressing the Guild about hidden chambers echoes straight back to the Stolen Journals now lying open under Siona's trembling candle flame in Onn.",
                        "next": "b4_a01_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e17",
        "title": "Reading the Stolen Hand by Candlelight",
        "prose": (
            "In a lime-washed cellar beneath a carpenter's shop in Onn, Siona spreads the stolen ridulian sheets across sawdust and leans close to a guttering tallow flame. "
            "She expected troop tables, poison accounts, and spice ledgers; instead she deciphers cramped Atreides script lamenting three thousand years of solitude and begging future centuries to outgrow every tyrant. "
            "Her knuckles turn white against the table edge as fury collides with unwelcome pity."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Let the unvarnished candor of your written words work silently inside Siona's mind.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona reads until wax pools over her wrist; though she swears louder than ever to destroy you, the blind hatred in her chest deepens into strategic resolve.",
                        "next": "b4_a02_e01",
                    },
                    {
                        "text": "Disgusted by what she calls the self-pity of a four-ton butcher, Siona slams the blueprints down over your philosophical lines and focuses solely on bridge cable stress.",
                        "next": "b4_a02_e02",
                    },
                    {
                        "text": "Flipping to the back folio, Siona discovers an unnumbered passage naming an Ixian ambassador not yet landed—sending a chill straight down her spine before dawn.",
                        "next": "b4_a02_e03",
                    },
                ],
            },
            {
                "text": "Have Moneo quietly circulate rumors that the stolen sheets were deliberate imperial forgeries.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Whispered doubts in Onn's teahouses shield the court from immediate scandal while pushing Siona to verify your bridge diagrams through direct contact with the new Duncan ghola.",
                        "next": "b4_a02_e01",
                    },
                    {
                        "text": "Siona recognizes your archaic Atreides turn of phrase instantly and laughs bitterly at her father's clumsy cover story, sharing copied extracts with Museum Fremen elders.",
                        "next": "b4_a02_e02",
                    },
                    {
                        "text": "The forged-journal rumor catches the ear of an Ixian attaché arriving at Festival City, convincing her that the Tyrant fears his own private heart being read.",
                        "next": "b4_a02_e03",
                    },
                ],
            },
            {
                "text": "Leave a single blank margin note in the archive index pointing toward the Museum Fremen.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona traces the marginal clue to the hollow desert pageant gathering outside Tuono, determined to learn whether any real desert blood still survives beneath theatrical robes.",
                        "next": "b4_a02_e02",
                    },
                    {
                        "text": "Her rebel courier warns that the Museum Fremen are soft salaried actors who will betray her for silver, triggering a fierce quarrel inside the damp cellar.",
                        "next": "b4_a02_e01",
                    },
                    {
                        "text": "The desert reference reminds Siona that her own father once walked those arid stones, raising the unbearable question of what Moneo saw when he bent the knee.",
                        "next": "b4_a02_e03",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Recall the exact grief you dictated onto those crystal sheets to judge Siona's heart.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Remembering your own mortal hands writing those early pages clarifies why Siona must hate you: only someone who refuses your sorrow can smash the cage you built.",
                        "next": "b4_a02_e01",
                    },
                    {
                        "text": "Replaying three thousand years of dictated loneliness threatens to drown your morning focus, pulling a heavy groan from your throat just as the Ixian barge clears atmosphere.",
                        "next": "b4_a02_e03",
                    },
                    {
                        "text": "Beneath the recalled ink glimmers Chani's quiet whisper from Sietch Tabr, reminding you that truth written for strangers always wounds the living family standing nearest.",
                        "next": "b4_a02_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e18",
        "title": "The Worm's Quiet Warning to Moneo",
        "prose": (
            "Inside the dim crypt beneath the Citadel, your massive pre-worm coils tighten slowly until granite flagstones groan under four metric tons of shifting weight. "
            "Moneo freezes mid-sentence as the blue-within-blue of your eyes flattens into a cold, ancient glaze—the unmistakable herald of the blind predatory Worm rising to swallow human reason. "
            "Sharp spice-musk floods the stone air while Moneo clutches the back of an iron chair and waits for mercy or death."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Wrestle the Worm down through slow prana-bindu breath and dismiss Moneo with gentle steadiness.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Human focus floods back behind your brow; Moneo bows deeply, shaken yet profoundly loyal, and hurries upstairs to greet the arriving embassy and Museum Fremen delegation.",
                        "next": "b4_a02_e02",
                    },
                    {
                        "text": "The sheer violence of clamping down the spasm leaves your voice raspy as grinding sandstone, making Moneo doubt how many seasons your human self can still survive.",
                        "next": "b4_a02_e03",
                    },
                    {
                        "text": "As Moneo backs through the crypt arch, his hand unconsciously touches a hidden lapel sigil—the emergency signal prepared in case the Worm ever loses Leto forever.",
                        "next": "b4_a02_e04",
                    },
                ],
            },
            {
                "text": "Tell Moneo candidly that his own terror is the scent that wakes the Worm.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo forces his heartbeat down with iron Atreides willpower, locking eyes with yours until the predatory glaze clears and you reward him with a dry, approving nod.",
                        "next": "b4_a02_e03",
                    },
                    {
                        "text": "Moneo snaps back with startling raw honesty that any sane mortal fears four tons of coiled hunger, risking death to defend his own humanity before the throne.",
                        "next": "b4_a02_e04",
                    },
                    {
                        "text": "Speaking aloud of fear reminds Moneo of the one mortal arriving today who was bred to feel no revulsion toward your form—the enigmatic envoy from Ix.",
                        "next": "b4_a02_e02",
                    },
                ],
            },
            {
                "text": "Direct Moneo to prepare the grand Siaynoq gallery so ceremony anchors the Worm.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Giving Moneo concrete ritual labor steadies both master and servant; banners, spice-braziers, and Fish Speaker choirs immediately assemble along the great basalt nave.",
                        "next": "b4_a02_e04",
                    },
                    {
                        "text": "Moneo warns under his breath that packing thousands of ecstatic Fish Speakers into one nave while the Worm sits restless invites tragedy at the smallest spark.",
                        "next": "b4_a02_e03",
                    },
                    {
                        "text": "Preparing the ritual nave pulls Moneo's guards away from the Museum Fremen tents, giving Siona an unguarded doorway to slip closer to Festival City.",
                        "next": "b4_a02_e02",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Reassert total prana-bindu control across every sandtrout nerve-ring in a single exhalation.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Bene Gesserit nerve-mastery snaps down the entire seven-meter spine like lightning; every ripple dies instantaneously, leaving Moneo speechless before your terrifying self-command.",
                        "next": "b4_a02_e03",
                    },
                    {
                        "text": "Forcing metabolic stillness across four tons of symbiote flesh vents an audible hiss of hot spice vapor from your gills, scorching the hem of Moneo's cloak.",
                        "next": "b4_a02_e04",
                    },
                    {
                        "text": "That instantaneous nerve-lock reveals an ominous truth inside your own cells: each decade the Worm's reflexes grow swifter while your human counterweight grows thinner.",
                        "next": "b4_a02_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e19",
        "title": "Memory of the First Stillsuit",
        "prose": (
            "\"Nothing degrades a fierce people faster than dressing their grandchildren in costumes of the courage they no longer need.\" "
            "—The Stolen Journals. "
            "Down along the irrigated valley road below the Sareer wall, Museum Fremen marshal their ceremonial caravan for the morning pageant. "
            "Their gleaming gray stillsuits carry sewn decorative tubes that reclaim not a drop of sweat, while inside your memory Stilgar's calloused thumb still checks your childhood noseplugs in Sietch Tabr."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_OtherMemory",
        "npc": "char_stilgar",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Attend the Museum Fremen pageant in person to show Rakis how far it has softened.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your royal cart rolls down toward the meadow encampment where actors in spotless stillsuits kneel nervously, suddenly stripped of theatrical vanity beneath eyes that remember real Arrakis.",
                        "next": "b4_a02_e03",
                    },
                    {
                        "text": "Moneo cautions that mocking the Museum Fremen elders publicly will humiliate harmless keepers of folklore whose songs still quiet the provincial peasantry.",
                        "next": "b4_a02_e04",
                    },
                    {
                        "text": "Approaching the meadow caravan exposes one silent young woman standing among the water-bearers whose boots carry damp pine needles from the Forbidden Forest.",
                        "next": "b4_a02_e05",
                    },
                ],
            },
            {
                "text": "Leave the performers to their soft theater and turn your attention toward the arriving Ixians.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dismissing stale nostalgia frees your morning schedule for the far deadlier test waiting inside the Ixian delegation's sealed pavilion in Festival City.",
                        "next": "b4_a02_e04",
                    },
                    {
                        "text": "Inside Other Memory, Stilgar's old voice chides you for abandoning the desert's last living descendants to become court jesters while off-world technocrats crowd your hall.",
                        "next": "b4_a02_e03",
                    },
                    {
                        "text": "Turning away from the valley road lets a newly arrived Duncan Idaho witness the Museum Fremen alone—igniting instant, bewildered outrage in the resurrected Swordmaster.",
                        "next": "b4_a02_e05",
                    },
                ],
            },
            {
                "text": "Send the Museum Fremen elders an authentic pre-imperial crysknife from the Citadel crypt.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "When the unfixed milk-white tooth is drawn before the caravan, the oldest teller weeps in sudden comprehension, realizing how thin their songs have grown beside the real blade.",
                        "next": "b4_a02_e03",
                    },
                    {
                        "text": "Frightened by the lethal heirloom, the pageant masters lock the crysknife inside a velvet case instead of drawing blood, confirming your bleakest verdict on their decline.",
                        "next": "b4_a02_e05",
                    },
                    {
                        "text": "Word of the ancient crysknife reaches the newly awakened Duncan Idaho, stinging his memory of Sietch Tabr and hardening his suspicion of your divine theater.",
                        "next": "b4_a02_e04",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Walk briefly inside Stilgar's remembered sandals to measure what real water-discipline felt like.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dry cave darkness, bitter spice coffee, and the iron weight of tribal duty flood your senses, sharpening your resolve to shatter imperial comfort before humanity forgets how to endure.",
                        "next": "b4_a02_e03",
                    },
                    {
                        "text": "Stilgar's fierce loyalty collides painfully with your knowledge that you deliberately drowned his desert, leaving an ache in your throat no court ceremony can soothe.",
                        "next": "b4_a02_e05",
                    },
                    {
                        "text": "Deep inside Stilgar's memory surfaces the forgotten ritual cadence of Siaynoq—reminding you how eerily your Fish Speaker liturgy mirrors the old desert water-oaths.",
                        "next": "b4_a02_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e20",
        "title": "Footsteps of the New Ghola",
        "prose": (
            "Morning sun washes the lower Citadel courtyard where a fresh Duncan Idaho ghola steps down from the Tleilaxu transport, wearing an archaic black-and-red Atreides jacket stitched to ten-thousand-year-old patterns. "
            "His dark curls stir in damp mountain breeze as he stares in dazed disbelief at green cedars, stone canals, and armed women patrolling where desert Fedaykin once stood. "
            "Beside the lift gate, Moneo watches the young Swordmaster's hands twitch unconsciously toward an empty scabbard."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Summon Duncan straight to the High Gallery so he meets your monstrous shape without cushioning.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan marches into the gallery with taut Swordmaster poise; though horror flashes across his eyes at your seven-meter frame, his Atreides loyalty holds steady under shock.",
                        "next": "b4_a02_e04",
                    },
                    {
                        "text": "Confronted abruptly by four tons of sandtrout hide, Duncan recoils with hand on hilt, shouting that no son of Paul Muad'Dib could wear such an abomination.",
                        "next": "b4_a02_e05",
                    },
                    {
                        "text": "During the tense lift ascent, Moneo drops one quiet word about the dead rebels in the forest—planting the first seed of curiosity that will draw Duncan toward Siona.",
                        "next": "b4_a02_e06",
                    },
                ],
            },
            {
                "text": "Have Moneo walk Duncan through the gardens first and brief him gently on three thousand years.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo guides the bewildered ghola past humming cedar groves and quiet fountains, easing the vertigo of thirty-five centuries so Duncan arrives prepared to listen.",
                        "next": "b4_a02_e05",
                    },
                    {
                        "text": "Duncan grows impatient with Moneo's courtly deference, snapping that he did not wake from death to admire ornamental hedges while women carry imperial lasguns.",
                        "next": "b4_a02_e04",
                    },
                    {
                        "text": "Strolling along the outer balustrade lets Duncan catch sight of the arriving Ixian ambassador crossing the plaza—stopping the Swordmaster dead in his tracks with quiet wonder.",
                        "next": "b4_a02_e06",
                    },
                ],
            },
            {
                "text": "Send Duncan a live practice blade and a sparring partner from the Fish Speaker elite.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Steel rings bright across the wet slate as Duncan wakes his muscle memory in seconds, discovering with startled respect that your Fish Speaker captain matches Ginaz speed.",
                        "next": "b4_a02_e04",
                    },
                    {
                        "text": "Humiliated when a smiling Fish Speaker disarms his rust-stiff lunge, Duncan stalks off the practice square nursing bruised pride and fierce resentment toward your new order.",
                        "next": "b4_a02_e06",
                    },
                    {
                        "text": "Watching the bout from the balcony reveals an unexpected flaw in the Tleilaxu weave: Duncan's reflexes are slightly faster than the original Swordmaster's—a subtle off-world alteration.",
                        "next": "b4_a02_e05",
                    },
                ],
            },
            {
                "text": "[MENTAT] Audit every micro-expression of the arriving Duncan against records of his three hundred predecessors.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hyper-analytical projection isolates two tiny vocal hesitations and a heightened adrenal baseline, proving the Tleilaxu sharpened this ghola's combat instincts without installing crude kill-triggers.",
                        "next": "b4_a02_e05",
                    },
                    {
                        "text": "Reducing your oldest friend to statistical variance leaves a bitter metallic aftertaste, reminding you how dangerously close Mentat coldness drifts toward treating living souls as parts.",
                        "next": "b4_a02_e04",
                    },
                    {
                        "text": "Your biometric cross-check flags one startling anomaly in the shuttle telemetry: the Ixian diplomatic tender adjusted orbit deliberately to match this exact Duncan's awakening hour.",
                        "next": "b4_a02_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e21",
        "title": "The Father's Silence in the Garden",
        "prose": (
            "Beneath the shadowed cedar colonnade outside Festival City, Moneo meets Siona for three stolen minutes while Fish Speaker watches change shift. "
            "Neither speaks the names of the students left bleeding in the Forbidden Forest. "
            "Father and daughter circle like wary desert hawks across damp gravel, separated by one impossible gulf: Moneo believes your Peace shields mankind from extinction, while Siona sees only a bloated god choking the breath from every world."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Allow father and daughter their brief shadowed meeting without sending a single spy.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo grips Siona's shoulder once with trembling restraint and urges her simply to survive the coming Festival; Siona slips away unharmed, carrying her father's haunted warning.",
                        "next": "b4_a02_e05",
                    },
                    {
                        "text": "Siona throws off Moneo's hand and calls him the Worm's favorite house-hound, leaving the aging Majordomo standing alone in the damp colonnade with gray, hollowed cheeks.",
                        "next": "b4_a02_e06",
                    },
                    {
                        "text": "Leaving the colonnade unwatched allows Siona to press a folded ridulian ribbon into a passing Fish Speaker's basket—an audacious signal aimed straight at the coming Siaynoq.",
                        "next": "b4_a02_e07",
                    },
                ],
            },
            {
                "text": "Ring the Citadel bell early so Moneo must break off mid-sentence and return to duty.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bronze notes shiver across the garden roof; Moneo turns sharply back toward the Citadel lift, reminding Siona with stinging force that even her father's heartbeat belongs to the throne.",
                        "next": "b4_a02_e06",
                    },
                    {
                        "text": "Siona glares straight up at the distant granite tower and refuses to hide until Moneo physically shoves her behind a cypress hedge before the Fish Speaker column turns the corner.",
                        "next": "b4_a02_e07",
                    },
                    {
                        "text": "Cutting their farewell short makes Moneo drop his folded schedule slate on the gravel—which Siona snatches up before fleeing, gaining exact timings for the Festival procession.",
                        "next": "b4_a02_e05",
                    },
                ],
            },
            {
                "text": "Send a Fish Speaker herald down the colonnade announcing that Siona is summoned to court.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Instead of arresting her, the formal court summons forces Siona into daylight beneath Moneo's strained gaze, shifting her rebellion from wet forest ambush into open imperial duel.",
                        "next": "b4_a02_e07",
                    },
                    {
                        "text": "Siona bolts over the low garden wall before the herald finishes speaking, shouting that she will answer no summons from a creature that sends wolves against children.",
                        "next": "b4_a02_e05",
                    },
                    {
                        "text": "The herald's public announcement draws an intrigued glance from the Ixian diplomatic retinue arriving across the square, alerting them to Siona's privileged place in your design.",
                        "next": "b4_a02_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e22",
        "title": "The Blind Spot in the Spice Haze",
        "prose": (
            "Alone on the high observation deck, you inhale concentrated orange melange vapor until time dissolves into shimmering filaments stretching across ten thousand worlds. "
            "Spacing Guild Navigators flicker like pale glass fish inside their spice tanks; Bene Gesserit schemers trace bright brass webs across Wallach IX. "
            "Yet right here on Rakis two glorious, terrifying voids sit wholly invisible to your oracle: Siona Atreides in the city below, and an Ixian ambassador stepping into daylight."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Welcome both blind spots with open wonder as proof that fate's iron cage is cracking.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "An almost boyish lightness fills your colossal chest; for the first time in centuries tomorrow holds genuine surprise, and you roll toward the morning court eager to meet it.",
                        "next": "b4_a02_e06",
                    },
                    {
                        "text": "Ancestral voices clamor inside your skull at your reckless joy, warning that welcoming an Ixian weapon into your own heart risks undoing thirty-five centuries of agony.",
                        "next": "b4_a02_e07",
                    },
                    {
                        "text": "Letting your oracular guard fall softens the tension around your cowl—an opening the arriving Ixian ambassador Hwi Noree will read with devastating compassion at first glance.",
                        "next": "b4_a02_e08",
                    },
                ],
            },
            {
                "text": "Focus your remaining prescience on the Bene Gesserit and Guild webs tightening around Rakis.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mapping every visible faction exposes the Sisterhood's covert spice scouts and the Guild's nervous shipping tallies, arming you with clean leverage for the coming Festival audiences.",
                        "next": "b4_a02_e07",
                    },
                    {
                        "text": "The more closely you tighten your surveillance on Wallach IX, the darker the two local voids burn beside you—mocking the limits of imperial omniscience.",
                        "next": "b4_a02_e08",
                    },
                    {
                        "text": "Tracking the Sisterhood's courier threads reveals that Reverend Mothers have already noticed Siona's rebel bloodline and quietly begun hunting for the same genetic key.",
                        "next": "b4_a02_e06",
                    },
                ],
            },
            {
                "text": "Purge the spice trance abruptly and rely solely on mortal eyes and memory today.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Crisp morning air sweeps the cinnamon haze from your deck; stepping away from the oracle restores grounded presence before you greet Duncan, Moneo, and the Ixian embassy.",
                        "next": "b4_a02_e08",
                    },
                    {
                        "text": "Cutting the trance mid-sweep leaves a sudden vertigo echoing Paul Muad'Dib's ancient blindness, reminding you how fiercely addiction to certainty grips every Atreides oracle.",
                        "next": "b4_a02_e06",
                    },
                    {
                        "text": "Looking down with unenhanced eyes shows smoke rising cleanly from Festival City's braziers—and a lone silver Ixian palanquin glinting already along the Royal Road.",
                        "next": "b4_a02_e07",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the bright rim around the Ixian blind spot to feel the emotional gravity of what approaches.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You cannot see her face, yet every probability bending near her carries uncanny tenderness—a living snare crafted by Ixian minds to break a lonely god through love alone.",
                        "next": "b4_a02_e07",
                    },
                    {
                        "text": "Probing the no-globe's perimeter snaps back with blinding brilliance, driving tears from your spice-blue eyes as you realize Ix built an arrow aimed directly at your human core.",
                        "next": "b4_a02_e08",
                    },
                    {
                        "text": "Even around the unmapped ambassador, one jagged collateral thread flares bright: Duncan Idaho's hand resting softly beside hers inside a quiet garden shadow.",
                        "next": "b4_a02_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e23",
        "title": "Orders for the Royal Cart",
        "prose": (
            "Dawn ignites the granite terraces in hammered bronze while Ixian technicians test the silent suspensor coils beneath your armored royal cart. "
            "Moneo approaches with three ribboned dispatches ready for your thumbprint: the formal oath-taking of the new Duncan Idaho ghola, the Museum Fremen festival procession, and the Ixian embassy's request for immediate audience. "
            "Cool morning air blows down off the dry Sareer wall, carrying faint cedar smoke from Onn."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Put Duncan Idaho's oath-taking first so the new Swordmaster stands beside your cart.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo seals the dispatch briskly; within minutes the newly awakened Duncan will stand before your hood, anchoring the morning's court in three millennia of Atreides memory.",
                        "next": "b4_a02_e01",
                    },
                    {
                        "text": "Moneo frets quietly that thrusting an unacclimated ghola straight into public Fish Speaker ceremonies invites an awkward scene before the foreign ambassadors.",
                        "next": "b4_a02_e07",
                    },
                    {
                        "text": "Elevating Duncan's oath first catches the sharp attention of the Ixian technician kneeling by your cart's suspensor housing—who silently notes how deeply old loyalties still move you.",
                        "next": "b4_a02_e08",
                    },
                ],
            },
            {
                "text": "Roll the royal cart directly down the Royal Road toward the Festival City audiences.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Suspensor pads hum smoothly over dressed granite as Fish Speaker banners unfurl along the cliff road, carrying your seven-meter silhouette down into the heart of Siaynoq.",
                        "next": "b4_a02_e08",
                    },
                    {
                        "text": "Rolling early catches the honor guard half-formed along the bridge approaches, forcing Moneo to bark rare sharp orders while wind whips dry dust over the ramparts.",
                        "next": "b4_a02_e07",
                    },
                    {
                        "text": "Descending in open daylight lets Siona study your cart's exact weight and wheel clearance from a hillside terrace—comparing living steel against the blueprints in her pouch.",
                        "next": "b4_a02_e01",
                    },
                ],
            },
            {
                "text": "Inspect the Ixian suspensor fittings yourself and question Moneo about the incoming embassy.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sharp inspection confirms every coil is clean of sabotage while Moneo briefs you on Ixian diplomatic protocols and the uncanny warmth attributed to Ambassador Hwi Noree.",
                        "next": "b4_a02_e07",
                    },
                    {
                        "text": "The kneeling Ixian engineer pales beneath your scrutiny, swearing by guild honor that no hidden sensor sits inside your cart's alloy frame.",
                        "next": "b4_a02_e08",
                    },
                    {
                        "text": "Probing the Ixian hardware reveals a subtle new damping alloy never logged in previous tributes—silent proof that Ixian science is racing ahead faster than your spies reported.",
                        "next": "b4_a02_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a01_e24",
        "title": "The Predator's Promise at Sunrise",
        "prose": (
            "\"Grant me one adversary worthy of my cage, and I shall surrender three thousand years with a smile.\" "
            "—The Stolen Journals. "
            "Full sunrise turns the sheer rim of the Sareer to hammered copper while mist lifts cleanly off the Idaho River gorge. "
            "Below you, a resurrected Duncan Idaho climbs toward your court, Siona Atreides sharpens her stolen truth in Onn's cellars, and an unseen Ixian envoy waits behind painted curtains as the sacred drums of Siaynoq begin to pulse."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Raise your hood to greet the copper dawn and swear anew to drive mankind into the Scattering.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Thirty-five centuries of purpose lock straight down your pre-worm spine; Fish Speaker horns answer from the ramparts as you descend to test Duncan, Siona, and the new age.",
                        "next": "b4_a02_e01",
                    },
                    {
                        "text": "A stray gust of damp valley mist brushes your face, making your living sandtrout plates recoil with sharp discomfort just as the festival drums echo up the cliff.",
                        "next": "b4_a02_e02",
                    },
                    {
                        "text": "Even as you reaffirm the Golden Path, a sudden longing for mortal gentleness pierces your ancient certainty—anticipating the soft voice waiting inside the Ixian pavilion.",
                        "next": "b4_a02_e08",
                    },
                ],
            },
            {
                "text": "Whisper a quiet vow to preserve Duncan's human honor even as you break his illusions.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Memories of old Caladan steady your voice before the courtyard doors open, reminding you that Duncan's outraged conscience remains your truest mirror across all generations.",
                        "next": "b4_a02_e01",
                    },
                    {
                        "text": "Moneo hears your quiet murmur and shakes his head sadly, having buried too many brave Duncans to believe this latest ghola will bend without shattering.",
                        "next": "b4_a02_e08",
                    },
                    {
                        "text": "Honoring Duncan's old-world Atreides fire silently guarantees his collision with the hollow Museum Fremen pageant—and with the rebellious young Atreides woman already waiting in Onn.",
                        "next": "b4_a02_e02",
                    },
                ],
            },
            {
                "text": "Look south across the dry Sareer and summon the discipline of old Dune for the trials ahead.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Heat already shimmers off the walled dunes, filling your lungs with dry stillness as the royal cart glides smoothly toward the crowded valley ceremonies below.",
                        "next": "b4_a02_e02",
                    },
                    {
                        "text": "Below the dry wall, green orchards stretch unbroken to the horizon—silent proof that only your own death can restore wild Shai-Hulud to Rakis.",
                        "next": "b4_a02_e08",
                    },
                    {
                        "text": "Watching the copper Sareer sunrise reveals faint, purposeful footprints crossing the outer wind-crest where Siona's rebel scouts have already begun testing the dry desert approaches.",
                        "next": "b4_a02_e01",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Weigh the convergence of Duncan, Siona, and the Ixian envoy on the threshold of Siaynoq.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "All three converging fates shimmer at the edges of your vision—a Swordmaster from the past, an invisible rebel, and an impossible tenderness—promising the final act has begun.",
                        "next": "b4_a02_e08",
                    },
                    {
                        "text": "Two blinding gaps tear straight across the sunrise vision, leaving you dizzy atop the parapet as the old empire's certainties peel away like dry skin.",
                        "next": "b4_a02_e01",
                    },
                    {
                        "text": "Between the shimmering gaps flashes one brief, devastating image: a high steel bridge groaning over boiling water while rain washes away three thousand years of chains.",
                        "next": "b4_a02_e02",
                    },
                ],
            },
        ],
    },
]

