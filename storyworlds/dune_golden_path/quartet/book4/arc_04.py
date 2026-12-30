"""Book IV (God Emperor of Dune) · Arc 04: Kralizec, the Siona Shield, and Duncan's Cliff Ascent.

24 bespoke SweepWeave 0.1.9 encounters (b4_a04_e01 .. b4_a04_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b4_a04_e01",
        "title": "The Blue-Within-Blue Abyss",
        "prose": (
            "\"To know the predator is to wear its fang inside your marrow; no sermon teaches what raw melange writes across an unwilling nerve.\" "
            "—from The Stolen Journals. "
            "Cold starlight pools over the dry Sareer while Siona convulses beside your immense, cinnamoned flank. "
            "Minutes after swallowing your spice essence, her breath turns ragged and her pupils dilate into twin inkwells. "
            "Beneath the wind-scrubbed dunes, the Golden Path opens like a split bone, pulling her defiant mind down into the dark century where humanity's final silence waits."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Steady Siona's shoulder against your ribbed hide and let the spice torrent unfold without verbal commentary.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your silent mass anchors her shivering ribs against the freezing sand; without imperial lectures to resent, Siona surrenders to the vision's gravity and begins naming the cold stars aloud.",
                        "next": "b4_a04_e09",
                    },
                    {
                        "text": "Siona recoils from your leathery segments with a dry sob, clawing handfuls of grit as though she could bury both your silence and the silver sky tearing open overhead.",
                        "next": "b4_a04_e10",
                    },
                    {
                        "text": "While you withhold every guiding syllable, Siona's pulse locks onto an unseen cadence beneath the trance, hinting that her bloodline already resists being herded by even wordless prophecy.",
                        "next": "b4_a04_e11",
                    },
                ],
            },
            {
                "text": "Speak softly in ancient Fremen desert cadence so she links the terror to Arrakis's vanished dunes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The old chakobsa syllables settle through her clenched jaw like cool cavern air, binding her horror at coming extinction to the fierce water-discipline of ancestors she barely remembers.",
                        "next": "b4_a04_e10",
                    },
                    {
                        "text": "She spits sand across your silver-gray cowl, furious that the Tyrant who drowned Arrakis under green orchards dares invoke dead desert tongues while burning her mind with spice.",
                        "next": "b4_a04_e11",
                    },
                    {
                        "text": "Her lips repeat one forgotten Fremen oath before she catches herself, exposing how deeply Moneo's guarded stories still echo inside the daughter who claims to despise every palace memory.",
                        "next": "b4_a04_e09",
                    },
                ],
            },
            {
                "text": "Demand she confess whether her rebel comrades ever contemplated the price of destroying your Peace.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Choked by melange fire, Siona gasps that none of her dead friends saw past tomorrow's barricade, grudgingly conceding that tyranny may have concealed a far crueler predator beyond the stars.",
                        "next": "b4_a04_e11",
                    },
                    {
                        "text": "Rage cuts clean through her spice paralysis; she shouts that a monster who cages ten thousand worlds cannot claim moral innocence merely because darker monsters lurk beyond his wall.",
                        "next": "b4_a04_e09",
                    },
                    {
                        "text": "Her vehement refusal to name a single rebel conspirator even under toxic melange saturation warns you that Siona guards secrets stronger than fear and deeper than youthful pride.",
                        "next": "b4_a04_e10",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Synchronize your spice trance with Siona's optic nerve to witness the exact frontier her terror touches.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your shared vision snaps into crystalline alignment, revealing metallic flocks sweeping across hollow worlds while a tiny, unlit spark inside Siona's skull quietly refuses to register on the oracle map.",
                        "next": "b4_a04_e09",
                    },
                    {
                        "text": "Forcing resonance against her raw, untrained psyche jars your own prescient web, throwing sparks of ancestral dread through your segments until you withdraw before the Worm surges awake.",
                        "next": "b4_a04_e11",
                    },
                    {
                        "text": "At the exact instant her consciousness meets yours, a razor-thin seam of static severs the link—the first proof that your own sight cannot hold this Atreides daughter forever.",
                        "next": "b4_a04_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e02",
        "title": "Silver Swarms of Kralizec",
        "prose": (
            "Siona arches off the freezing sand, fingers raking empty night air as the spice vision sharpens into lethal silver geometry. "
            "In her mind's eye, clouds of autonomous hunter-seekers—sleek, tireless, self-correcting machines born of Ixian craft and prescient tracking—pour through dark canyons and pressurized domes alike. "
            "No cave hides a heartbeat; no prayer deflects their needles. "
            "She whispers the ancient word Kralizec as the last refuge of humankind falls silent beneath metallic wings."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Name the hunters clearly as prescient machines that pursue any species trapped inside one predictable sky.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hearing the horror given cold clinical names breaks Siona's panic into terrible clarity; she stares upward at the unblinking stars and sees why stagnation is simply slow suicide.",
                        "next": "b4_a04_e10",
                    },
                    {
                        "text": "Siona hammers her bruised knuckles against the sand, accusing you of feeding Ixian workshops under your own Peace while blaming unborn machines for the chains you forged yourself.",
                        "next": "b4_a04_e11",
                    },
                    {
                        "text": "Your indictment of Ixian autonomy flickers across her memory of smugglers and no-room rumors, quietly planting a dangerous realization that machines might also blind a god.",
                        "next": "b4_a04_e12",
                    },
                ],
            },
            {
                "text": "Let her watch the last cellar fall without interruption until grief burns away every naive comfort.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "When the imaginary children in the vision cease crying, Siona goes terrifyingly still, absorbing a grief older than the Imperium until her face sets like desert iron.",
                        "next": "b4_a04_e11",
                    },
                    {
                        "text": "The unrelenting slaughter pushes her trembling lungs near collapse, forcing you to curl your great tail downwind before Sareer cold finishes what the spice-borne machines began.",
                        "next": "b4_a04_e12",
                    },
                    {
                        "text": "She survives the final silence by severing her pity at the root, emerging colder and far more ruthless than you expected—a rebel now willing to pay any price.",
                        "next": "b4_a04_e10",
                    },
                ],
            },
            {
                "text": "Ask Siona what single defense could outlive a hunter that predicts every movement before muscles twitch.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through chattering teeth she whispers that only the unseen can escape an all-seeing blade—her own mind arriving at the exact necessity behind thirty-five centuries of breeding.",
                        "next": "b4_a04_e12",
                    },
                    {
                        "text": "She lashes back that any empire relying on one prophet's riddle deserves to burn, refusing to play student to a worm who treats human terror as curriculum.",
                        "next": "b4_a04_e10",
                    },
                    {
                        "text": "The question lights a calculating glint inside her spice-blue eyes: if invisibility defeats the silver swarms of Kralizec, then the same invisibility can ambush the God Emperor himself.",
                        "next": "b4_a04_e11",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Peel back the outer layer of Arafel so Siona sees how one single oracle makes every world legible.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "For three heartbeats the universe unfolds like glass etched with golden threads, letting Siona grasp why your empire had to become an unbearable dam before humanity could burst outward.",
                        "next": "b4_a04_e10",
                    },
                    {
                        "text": "The sheer density of the vision overwhelms her mortal cortex, triggering violent dry heaves that stain the Sareer sand and leave her cursing your inhuman vantage point.",
                        "next": "b4_a04_e12",
                    },
                    {
                        "text": "Even as you reveal the golden lattice, you notice with sudden vertigo that Siona's own thread halts abruptly at dawn, as if black velvet swallowed the needle.",
                        "next": "b4_a04_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e03",
        "title": "The Extinction Ledger",
        "prose": (
            "Midnight wind sweeps loose powder across Siona's stillsuit-free tunic while the spice vision drags her from dead world to dead world. "
            "She sees tranquil villages grown too tame to migrate, planetary governors waiting for imperial barges that never arrive, and silver-bodied seekers humming down marble halls with patient precision. "
            "Every road stays mapped; every bloodline stays catalogued in one ledger. "
            "Lying curled beside your vast shimmering rings, Siona weeps not for herself, but for a species bred into easy prey."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Explain how your enforced stillness creates an intolerable hunger that will hurl humanity past every charted frontier.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona listens with reddened eyes as the cruel arithmetic clicks together: a caged species remembers how to run only when the cage finally breaks into a million unmapped directions.",
                        "next": "b4_a04_e11",
                    },
                    {
                        "text": "She rejects your grand equation in a hoarse whisper, insisting that a jailer who starves prisoners for millennia cannot claim credit for their desperate flight when the doors shatter.",
                        "next": "b4_a04_e12",
                    },
                    {
                        "text": "As you speak of the coming explosion beyond known space, Siona realizes Moneo knew part of this awful bargain all along—transforming her contempt for her father into bitter pity.",
                        "next": "b4_a04_e13",
                    },
                ],
            },
            {
                "text": "Remind her that her own rebellious hatred is the exact muscle your Peace was engineered to strengthen.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The paradox stills her trembling hands; recognizing herself as both rebel and instrument forces Siona to abandon childish slogans for a harder, colder discipline of survival.",
                        "next": "b4_a04_e12",
                    },
                    {
                        "text": "Claiming ownership over her fury ignites white-hot loathing in her chest; she swears she will carve an ending you never rehearsed inside your bloated thousand-year journals.",
                        "next": "b4_a04_e13",
                    },
                    {
                        "text": "Your admission hands Siona a sharper weapon than anger: if you truly need her defiance alive, then you cannot lightly crush her conspirators when she returns to the Citadel.",
                        "next": "b4_a04_e11",
                    },
                ],
            },
            {
                "text": "Show her the withered orchards beyond the Sareer wall where green comfort erased desert toughness.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona looks toward the dark northern horizon and shudders, understanding at last why the last wild desert survived behind a high wall as an iron reminder of human frailty.",
                        "next": "b4_a04_e13",
                    },
                    {
                        "text": "She sneers through cracked lips that Museum Fremen dance like wooden dolls only because you stripped real water-law from Rakis and hoarded the last sandworm flesh for yourself.",
                        "next": "b4_a04_e11",
                    },
                    {
                        "text": "Her gaze lingers on the moisture-heavy northern sky, quietly filing away the fatal vulnerability of any creature whose sandtrout skin cannot endure the rain you summoned back to Dune.",
                        "next": "b4_a04_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Calculate aloud the exact collapse rate of single-empire civilizations once mechanical prescience matures.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your stark statistical cascade strips away mysticism; Siona tracks each probability curve through spice-heightened clarity and whispers that no single throne can ever again be suffered to exist.",
                        "next": "b4_a04_e11",
                    },
                    {
                        "text": "She presses both hands over her ears against your relentless numbers, raging that reducing billions of living souls to extinction curves proves the human boy inside you died long ago.",
                        "next": "b4_a04_e13",
                    },
                    {
                        "text": "Running the calculus beside her exposes an uncomputed variable: your own projections assume predictable assassins, whereas Siona's emerging mind already breaks the statistical manifold you just recited.",
                        "next": "b4_a04_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e04",
        "title": "Drinking the Worm's Moisture",
        "prose": (
            "Dry Sareer air steals moisture with surgical malice until Siona's tongue swells against her teeth and her pulse hammers like a trapped moth. "
            "There is no water-bag left in the barren basin, only the small reserve flask concealed inside your royal cowl and the dew-cooled silver rim along your cart's abandoned saddle-pack. "
            "Half-delirious from spice and thirst, Siona crawls three agonizing paces across ridged sand, staring up at the ancient face framed inside four tons of pre-worm flesh."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Lower your cowl gently and ration measured drops onto her cracked lips using Fremen water-law.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona swallows each bitter drop with eyes locked on yours, forced to admit that even the Tyrant remembers the fierce tenderness of Stilgar's vanished sietches when death draws close.",
                        "next": "b4_a04_e12",
                    },
                    {
                        "text": "She drinks because thirst leaves no choice, yet tears her mouth away the instant strength returns, swearing that charity from a captor tastes worse than dust and blood.",
                        "next": "b4_a04_e13",
                    },
                    {
                        "text": "As your face lowers within arm's reach, Siona studies the fragile human skin circling your eyes, memorizing precisely how small and mortal the boy behind the cowl still looks.",
                        "next": "b4_a04_e14",
                    },
                ],
            },
            {
                "text": "Point toward a wind-shadowed rock hollow where desert discipline can condense dawn dew without your aid.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pride drags Siona to her feet; scraping a shallow windtrap with trembling nails, she earns two thimblefuls of gray condensation and discovers old Arrakis waking in her sinews.",
                        "next": "b4_a04_e13",
                    },
                    {
                        "text": "Her numb fingers fumble the limestone pebbles until blood flecks the chalky dust, convincing her that you dragged her into the Sareer solely to watch an Atreides beg.",
                        "next": "b4_a04_e14",
                    },
                    {
                        "text": "By forcing her to harvest water unaided, you inadvertently teach her to survive away from palace cisterns—an endurance she will soon put to use hiding above a cold gorge.",
                        "next": "b4_a04_e12",
                    },
                ],
            },
            {
                "text": "Withhold water until she speaks plainly what the spice showed her beneath the black horizon.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Her raw whisper names the silver seekers, the empty citadels, and the suffocating stillness—every truth forced through dry lips before you finally grant her the flask.",
                        "next": "b4_a04_e14",
                    },
                    {
                        "text": "Siona collapses face-first into the dune rather than trade confession for moisture, forcing you to intervene anyway while her silent defiance burns deeper than any spoken curse.",
                        "next": "b4_a04_e12",
                    },
                    {
                        "text": "She buys her water with half-truths, omitting the cold tactical clarity that blossomed inside the trance—a deliberate deception your ancient ears sense only a heartbeat too late.",
                        "next": "b4_a04_e13",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the subterranean salt-crust ripples and guide her to a buried Fremen catchbasin sealed since Paul's reign.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Beneath three inches of baked shale lies an intact plastone seal from Muad'Dib's era; tasting three-thousand-year-old desert water humbles Siona into solemn wonder before living history.",
                        "next": "b4_a04_e12",
                    },
                    {
                        "text": "Even while drinking from the ancient basin, Siona bristles at the realization that every grain of the Sareer remains your curated museum, leaving her nowhere truly outside your grasp.",
                        "next": "b4_a04_e14",
                    },
                    {
                        "text": "Uncovering the hidden cistern reveals an unmarked smugglers' water-tally scratched inside the rim, proving outsiders have quietly crossed your forbidden Sareer perimeter without Moneo's knowledge.",
                        "next": "b4_a04_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e05",
        "title": "The Ancestral Flood Denied",
        "prose": (
            "As the spice essence reaches peak concentration in Siona's blood, the desert night echoes with ghostly pressure. "
            "Inside your own colossal mind, a million ancestral voices—Paul, Chani, Jessica, Harum, even the coiled phantom of old Baron Harkonnen—lean forward to witness whether this daughter can carry the Atreides burden without drowning. "
            "Siona clasps her temples as borrowed memories brush the rim of her skull, fighting with ferocious solitary will to stay strictly, stubbornly herself."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_siona",
        "ally": "char_alia",
        "options": [
            {
                "text": "Praise her fierce refusal to let ancestral ghosts overwrite the single mortal life she owns.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet approval steadies her breathing; remembering Alia's tragic ruin, you recognize that humanity's future requires stubborn individuals who refuse to surrender their skulls to the dead.",
                        "next": "b4_a04_e13",
                    },
                    {
                        "text": "Siona snarls that she needs no blessing from a parliament of ghosts stuffed inside worm-flesh, bracing her spine against the dunes until the haunting murmur finally recedes.",
                        "next": "b4_a04_e14",
                    },
                    {
                        "text": "As you honor her ego sovereignty, a sour whisper from Baron Harkonnen ripples through your own depths, mocking how eagerly you cultivate the very blade destined to sever your reign.",
                        "next": "b4_a04_e15",
                    },
                ],
            },
            {
                "text": "Warn her how Abomination consumed Saint Alia when pride mistook ancestral power for personal strength.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The dark cautionary tale of her distant aunt sobers Siona immediately; she stops fighting the wind wildly and anchors her mind inside the cold, solid rhythm of her own heartbeat.",
                        "next": "b4_a04_e14",
                    },
                    {
                        "text": "Invoking Alia's downfall makes Siona laugh bitterly, asking what grotesque name historians will invent for a god who wears sandtrout armor and claims victory over madness.",
                        "next": "b4_a04_e15",
                    },
                    {
                        "text": "Mentioning Alia stirs an unbidden tremor along your flank—revealing to Siona's razor gaze that the Tyrant's own inner council is never completely at peace beneath his serene mask.",
                        "next": "b4_a04_e13",
                    },
                ],
            },
            {
                "text": "Hold absolute stillness and measure whether her genetic resistance springs from will or deeper mutation.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Observing without interference confirms a staggering truth: Siona repels ancestral intrusion not merely by stubborn courage, but through an innate neural opacity woven across three millennia of blood.",
                        "next": "b4_a04_e15",
                    },
                    {
                        "text": "Your cold clinical stare feels to Siona like a Tleilaxu breeder inspecting livestock, hardening her resolve to shatter your genetic ledger the moment she escapes this dry basin.",
                        "next": "b4_a04_e13",
                    },
                    {
                        "text": "While you catalogue her bloodline like a specimen, Siona mirrors your detachment right back, studying your dilated nostrils and realizing your patience thins whenever dawn approaches.",
                        "next": "b4_a04_e14",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Channel Paul Muad'Dib's calm desert voice to reassure Siona without seizing a single nerve.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The gentle, unmistakable timbre of the blind Preacher drifts across the dunes, bringing stunned tears to Siona's cheeks as she realizes your father wept over this same merciless road.",
                        "next": "b4_a04_e13",
                    },
                    {
                        "text": "Hearing a dead emperor speak through his son's gargantuan throat sickens Siona; she presses her palms hard against her temples and orders the ghost back into its grave.",
                        "next": "b4_a04_e15",
                    },
                    {
                        "text": "Letting Paul surface even briefly opens a painful rift inside your own memory-choir, reminding you how fiercely your father refused the metamorphosis you now force Siona to justify.",
                        "next": "b4_a04_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e06",
        "title": "Dawn Over the Sareer Wall",
        "prose": (
            "Rose-gold light spills across the high retaining parapet that separates the barren Sareer from the irrigated rivers and wheatfields of green Rakis. "
            "Siona sits knees-drawn in the chilled dust, hair matted with salt and cinnamon-scented sweat, staring at the barrier wall as if seeing prison architecture for the first time. "
            "The violent shaking has ceased, leaving behind an eerie quiet. "
            "Your vast segments hiss softly over cooling grains as the morning glare illuminates what the night forged."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Tell Siona that the desert behind the wall will one day reclaim all Rakis when your flesh dissolves.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Her gaze sweeps the bone-dry erg with sudden awe, grasping that your death will unleash ten thousand sandtrout to wake Shai-Hulud once more across a reborn Arrakis.",
                        "next": "b4_a04_e14",
                    },
                    {
                        "text": "Siona mutters that promising future dunes does not restore the vanished Fremen or absolve a ruler who turned his own death into an ecological ransom note.",
                        "next": "b4_a04_e15",
                    },
                    {
                        "text": "Mentioning your body's eventual dissolution freezes her eyes in sharp calculation—she now knows your death is not merely permitted by the Golden Path, but required by it.",
                        "next": "b4_a04_e16",
                    },
                ],
            },
            {
                "text": "Summon the Fish Speaker recovery skiff early so she need not endure another hour of Sareer heat.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Though too proud to thank you, Siona steadies her cracked breath as the distant ornithopter speck clears the wall, sensing a rare grain of mercy beneath your stony armor.",
                        "next": "b4_a04_e15",
                    },
                    {
                        "text": "She scowls at the approaching aircraft, accusing you of orchestrating her rescue like theater so loyal Fish Speakers will praise the God Emperor's forgiving benevolence.",
                        "next": "b4_a04_e16",
                    },
                    {
                        "text": "Calling the skiff early brings Nayla's zealous escort straight into Siona's path, silently binding the fanatical Fish Speaker to watch over her future commander with breathless awe.",
                        "next": "b4_a04_e14",
                    },
                ],
            },
            {
                "text": "Order her to walk the final kilometer beside your crawling bulk without leaning on your cart or escort.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every blistered stride through deep loose sand burns away remaining hysteria; by the time the iron Sareer gates loom ahead, Siona walks with the balanced glide of an old desert Fedaykin.",
                        "next": "b4_a04_e16",
                    },
                    {
                        "text": "Staggering twice in the baking heat, she refuses every outstretched hand, arriving at the retaining gate half-delirious and nursing a hatred refined to pure, diamond-hard spite.",
                        "next": "b4_a04_e14",
                    },
                    {
                        "text": "Walking flank-to-flank lets Siona study your turning radius and the sluggishness of your tail on steep slopes—tactical measurements she files silently beneath her bruised pride.",
                        "next": "b4_a04_e15",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the wind-veered thermal plume to guide Siona along the shaded slip-face back toward the gate.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Following the cool leeward shadow saves half her remaining water; Siona matches your rhythmic cadence across the dune crest, briefly united with you in the oldest grammar of Dune.",
                        "next": "b4_a04_e14",
                    },
                    {
                        "text": "She resents how effortlessly your enormous form reads terrain that nearly killed her, kicking sand across your slip-face trail as though erasing a debt she never consented to owe.",
                        "next": "b4_a04_e16",
                    },
                    {
                        "text": "While tracking the leeward ridge, your eyes catch fresh boot-scuffs near an old drainage culvert—proof that unauthorized scouts have been measuring the Sareer perimeter from outside.",
                        "next": "b4_a04_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e07",
        "title": "The Shattered Rebels' Illusion",
        "prose": (
            "Morning heat shimmers off the iron Sareer sluice-wall as Siona rubs salt crusts from her knuckles and stares at the faint blue tinge lingering in the whites of her eyes. "
            "Days ago she stole your journals believing one clean assassination would restore the bright, free houses of ancient legend. "
            "Now Kralizec's silver hunter-seekers still hum inside her skull. "
            "She looks up at your hooded, ancient face—neither defeated nor converted, caught between loathing the Worm and fearing the empty universe beyond him."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Tell her plainly that rebel martyrs who topple one tyrant merely invite hungrier wolves unless humanity scatters.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona lowers her gaze to the sand, swallowing the bitter truth that her slain comrades died chasing a fairytale empire that would crumble the instant the Great Peace cracked.",
                        "next": "b4_a04_e15",
                    },
                    {
                        "text": "She throws back her sunburned chin and retorts that even a bloody chaos of free wolves is preferable to sheep fattening gently beneath an immortal worm's gilded staff.",
                        "next": "b4_a04_e16",
                    },
                    {
                        "text": "Your warning about power vacuums sharpens her ambition rather than softening it: she begins calculating who besides herself—perhaps an antique sword-master—could survive the storm after you.",
                        "next": "b4_a04_e09",
                    },
                ],
            },
            {
                "text": "Acknowledge the courage of her fallen friends in the forest hunt without excusing their fatal blindness.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Speaking the names of her dead companions with genuine solemnity cracks Siona's brittle armor for one heartbeat, letting grief breathe without turning into mindless fanaticism.",
                        "next": "b4_a04_e16",
                    },
                    {
                        "text": "She violently rejects your eulogy for youths torn apart by your own D-wolves, snapping that a god who mourns his victims while ordering the hunt is the vilest hypocrite alive.",
                        "next": "b4_a04_e09",
                    },
                    {
                        "text": "Your exact recall of each fallen rebel's final gesture reveals how thoroughly your spies penetrated her cell—proving she must rebuild any future plot out of sight and earshot.",
                        "next": "b4_a04_e15",
                    },
                ],
            },
            {
                "text": "Challenge her to swear whether she now accepts the Golden Path even while continuing to hate its keeper.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Her jaw locks; after three tense breaths she declares that the Golden Path is real and terrible, yet swears she will still seek the hour when your reign finally ends.",
                        "next": "b4_a04_e09",
                    },
                    {
                        "text": "Siona refuses to utter the sacred phrase aloud, terrified that speaking your vocabulary will lasso her soul back inside the imperial cathedral she swore to burn.",
                        "next": "b4_a04_e15",
                    },
                    {
                        "text": "The cold separation she draws between preserving the Path and destroying the Tyrant delights you silently—and blinds you for a moment to how swiftly she intends to act.",
                        "next": "b4_a04_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e08",
        "title": "The First Shadow in the Oracle",
        "prose": (
            "Before the bronze Sareer portal groans open, Siona turns back toward the bleached dunes to shake sand from her collar. "
            "Out of thirty-five centuries of reflex, you cast your prescient net across the next hundred heartbeats—mapping Moneo's posture, the Fish Speaker guard rotation, even the thermal drift of hawk wings above the Citadel. "
            "Every thread gleams clear except one. "
            "Where Siona stands, your sight hits pure, velvety dark, and joy explodes inside your ancient chest."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Mask your exultation behind royal lethargy so neither Siona nor waiting guards sense the miracle.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Drooping your eyelids like a drowsy idol conceals the triumph singing through every segment, buying precious days before Bene Gesserit spies or Ixian envoys guess what just dawned.",
                        "next": "b4_a04_e16",
                    },
                    {
                        "text": "For all your ancient discipline, one irrepressible sigh of relief escapes your hooded lips, making Siona narrow her eyes and wonder what secret victory you just harvested from her pain.",
                        "next": "b4_a04_e09",
                    },
                    {
                        "text": "Hiding the discovery keeps Siona oblivious to her own armor for now, yet forces you to navigate every future conversation with her using mortal eyesight alone.",
                        "next": "b4_a04_e10",
                    },
                ],
            },
            {
                "text": "Laugh aloud across the barren basin and salute Siona as the first truly free human since Muad'Dib.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your thunderous laughter startles desert hawks off the parapet while bewilderment washes across Siona's dusty face—her first dizzy hint that she has broken a cage older than empires.",
                        "next": "b4_a04_e09",
                    },
                    {
                        "text": "Siona stiffens in cold fury, mistaking your ecstatic mirth for cruel mockery over her ruined night and vowing never to forgive the sound of a worm celebrating her ordeal.",
                        "next": "b4_a04_e10",
                    },
                    {
                        "text": "Proclaiming her freedom within earshot of the bronze gate carries straight to Moneo's strained ears, sending a shiver of terror through the Majordomo who knows what happens when prophets go blind.",
                        "next": "b4_a04_e16",
                    },
                ],
            },
            {
                "text": "Probe the margins around her blank silhouette to measure how wide her invisibility casts its shadow.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Testing the halo around her figure reveals something staggering: every pebble she kicks and every face she turns toward blurs into the same protective fog—an expanding shelter for humankind.",
                        "next": "b4_a04_e10",
                    },
                    {
                        "text": "Pressing hard against the void gives you a sharp, unfamiliar vertigo, proving that your three-millennia monopoly on certainty has finally fractured at its root.",
                        "next": "b4_a04_e16",
                    },
                    {
                        "text": "As your inner gaze circles the blind spot, you notice one unsettling corollary: anyone who conspires beside Siona—even a freshly awakened Duncan ghola—will vanish into her shadow too.",
                        "next": "b4_a04_e09",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your oracle ten centuries forward to trace Siona's hidden seed fanning across the unmapped Scattering.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Across distant millennia your inner sight dissolves into glorious, impenetrable fog—no silver hunter-seekers, no unified throne, only billions of unseeable descendants thriving beyond any oracle's reach.",
                        "next": "b4_a04_e09",
                    },
                    {
                        "text": "Reaching too far into the blossoming dark jolts your nervous system like a severed bridge cable, leaving your ancient heart aching with sudden, unexpected mortal loneliness.",
                        "next": "b4_a04_e16",
                    },
                    {
                        "text": "Even in that distant triumph, one dark gap much closer at hand refuses to clear—signaling that the price of eternity will be collected far sooner than Moneo fears.",
                        "next": "b4_a04_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e09",
        "title": "The Hole in Tomorrow",
        "prose": (
            "\"How sweet is blindness to one who has been cursed to watch every sparrow fall for thirty-five hundred years.\" "
            "—from The Stolen Journals. "
            "Inside the cool stone vestibule beneath the Citadel tower, Siona washes Sareer dust from her forearms in a hammered bronze basin while you rest upon your rolling Ixian cart. "
            "When she steps behind a fluted column to dry her cheeks, your prescience finds nothing at all—not a shadow, not a probability branch, not even a whisper of her next step."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Tell Siona openly that she has vanished from your prescient vision and now carries humanity's shield.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Water drips unheeded from her wrists onto the mosaic floor as wonder eclipses disbelief; she touches her own throat, realizing no prophet or hunting machine will ever map her bloodline.",
                        "next": "b4_a04_e17",
                    },
                    {
                        "text": "Siona suspects a subtle psychological snare and demands proof, refusing to trust any miracle announced by an emperor whose entire reign rests on manipulating belief.",
                        "next": "b4_a04_e18",
                    },
                    {
                        "text": "Handing her explicit knowledge of her own invisibility accelerates history immediately: behind her calm expression, Siona begins plotting how to weaponize your blindness against the royal procession.",
                        "next": "b4_a04_e19",
                    },
                ],
            },
            {
                "text": "Keep her invisibility unmentioned and converse lightly about the Citadel's orchards while savoring true uncertainty.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For the first time in centuries you listen to a mortal woman without already knowing her final syllable, discovering a poignant human warmth beneath Siona's guarded replies.",
                        "next": "b4_a04_e18",
                    },
                    {
                        "text": "Your casual banter about blossoms and rainfall grates fiercely against her fresh desert trauma; Siona snaps that a monster playing gracious host insults everyone who died outside his walls.",
                        "next": "b4_a04_e19",
                    },
                    {
                        "text": "Because you do not warn her, Siona notices your eyes actually tracking her footsteps across the tile—deducing on her own that your uncanny omniscience has suddenly failed.",
                        "next": "b4_a04_e17",
                    },
                ],
            },
            {
                "text": "Assign her immediate quarters near the high battlements where your Fish Speakers can monitor her movements.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Placing her under visible guard satisfies imperial security without suffocating her spirit, letting you observe through mortal sentries what your oracle can no longer chart.",
                        "next": "b4_a04_e19",
                    },
                    {
                        "text": "Siona laughs darkly at the gilded cage, promising that not even an army of adoring Fish Speakers can keep an Atreides locked inside a tower once her eyes are open.",
                        "next": "b4_a04_e17",
                    },
                    {
                        "text": "Quartering her along the upper rim places her directly above the sheer basalt face where a stubborn Duncan Idaho ghola is already testing the cliff handholds.",
                        "next": "b4_a04_e18",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the indirect ripples around Siona's blind spot—where people glance and doors swing—without seeing her.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Like tracking wind through bending reeds, you infer her movements from Fish Speaker heartbeats and shifting shadows, marveling at the elegance of an anti-oracle gene you cannot pierce.",
                        "next": "b4_a04_e17",
                    },
                    {
                        "text": "Trying to outflank your own masterpiece through indirect triangulation frustrates your inner council, reminding you that hoarding control would betray the Golden Path at its very threshold.",
                        "next": "b4_a04_e19",
                    },
                    {
                        "text": "The indirect ripples betray a startling convergence: three Fish Speaker guards stare down the outer precipice in shock, hinting that someone reckless is scaling the vertical Citadel stone.",
                        "next": "b4_a04_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e10",
        "title": "Testing the Hidden Seed",
        "prose": (
            "Beneath the shadowed colonnade overlooking the Sareer, you devise a quiet parlor experiment no Bene Gesserit Truthsayer could replicate. "
            "Three smooth desert pebbles rest upon a low slate plinth between your rolling cart and Siona. "
            "You shut your ancient eyelids and ask her to lift whichever stone she chooses and move three paces along the stone gallery. "
            "Inside the vast luminous theater of your mind, the corridor remains completely vacant—not a whisper of hand, breath, or footstep."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_siona",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Open your eyes in genuine delight and admit you had no idea which pebble she lifted.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona opens her palm to show the black basalt pebble, stunned by the unfeigned wonder softening your colossal face as she grasps what her invisible shadow means.",
                        "next": "b4_a04_e18",
                    },
                    {
                        "text": "Unconvinced by theatrical humility, Siona tosses the pebble over the parapet and snaps that a tyrant who feigns blindness merely wants his enemies to grow careless.",
                        "next": "b4_a04_e19",
                    },
                    {
                        "text": "Your candid confession hands Siona the single most dangerous tactical fact in the Imperium: from this morning onward, she can choose an ambush site you cannot foresee.",
                        "next": "b4_a04_e20",
                    },
                ],
            },
            {
                "text": "Deduce her chosen stone solely from tiny shifts in air scent and dust motes without prescience.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Naming the pale quartz chip by dust-scent and muscle cadence reminds Siona that three millennia of Bene Gesserit observation remain lethal even when your oracle goes dark.",
                        "next": "b4_a04_e19",
                    },
                    {
                        "text": "Siona's shoulders tighten in dismay; mistaking mundane sensory acuity for unbroken prophecy, she suspects your desert trial only bound her tighter inside your web.",
                        "next": "b4_a04_e20",
                    },
                    {
                        "text": "Demonstrating ordinary sensory brilliance teaches her a crucial counter-lesson: hiding from your prescience is not enough—she must also stay downwind of your eyes and spies.",
                        "next": "b4_a04_e18",
                    },
                ],
            },
            {
                "text": "Explain how the Bene Gesserit tried to breed obedience while you bred a wild shoot invisible to gods.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Comparing Wallach IX's tame breeding ledgers to your untamed Siona gene draws a reluctant spark of fierce pride across her jaw—she was never meant to kneel.",
                        "next": "b4_a04_e20",
                    },
                    {
                        "text": "She bristles at being described as anyone's breeding triumph, insisting she owes neither the Sisterhood nor the Worm a single drop of her blood or future children.",
                        "next": "b4_a04_e18",
                    },
                    {
                        "text": "Mentioning the Sisterhood's jealousy alerts Siona that Wallach IX would eagerly hunt her bloodline too, reinforcing her conviction that no grand order can be trusted.",
                        "next": "b4_a04_e19",
                    },
                ],
            },
            {
                "text": "[MENTAT] Measure the exact latency between Siona's unseen motion and the disturbance of ordinary physical witnesses.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your analytical sweep confirms the occlusion is absolute: even your own memories of watching her only solidify after light strikes your retinas, proving the Golden Path's armor holds.",
                        "next": "b4_a04_e18",
                    },
                    {
                        "text": "Your intense clinical scrutiny makes Siona feel pinned beneath a glass lens; she slams all three pebbles back onto the plinth and storms toward the sunlit balcony.",
                        "next": "b4_a04_e20",
                    },
                    {
                        "text": "The measurement uncovers an unexpected ripple across the outer terrace: a distant shout rises from below the cliff wall where Fish Speakers just spotted an unauthorized climber.",
                        "next": "b4_a04_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e11",
        "title": "Moneo's Trembling Recognition",
        "prose": (
            "At the vaulted bronze lift connecting the Sareer road to the upper Citadel, Majordomo Moneo waits with folded sleeves and eyes dark from sleepless dread. "
            "For two days he expected the dry desert to return his daughter's sun-bleached bones, just as it claimed so many Atreides youths before her. "
            "Instead Siona steps past him smelling of cinnamon and cold rock, alive and fiercely changed, while Moneo freezes at the unmistakable radiance glowing behind your ancient eyelids."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Assure Moneo softly that his daughter passed the test and now stands beyond every danger he feared.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A tear slips down Moneo's lined cheek before imperial habit reclaims his face; he bows deeply, whispering gratitude that the Golden Path finally spared his own child.",
                        "next": "b4_a04_e19",
                    },
                    {
                        "text": "Even through fatherly relief, Moneo watches Siona's stony glare with aching sorrow, realizing she survived the Sareer only to become an instrument far deadlier than before.",
                        "next": "b4_a04_e20",
                    },
                    {
                        "text": "Hearing you promise Siona's safety forces a chilling realization onto Moneo's face: if his daughter has completed the breeding goal, then your own remaining days are numbered.",
                        "next": "b4_a04_e21",
                    },
                ],
            },
            {
                "text": "Tell Moneo bluntly that he must never again speak to Siona as though she were a reckless child.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo straightens his gray tunic and meets Siona's blue-tinged stare as an equal for the first time, acknowledging with solemn respect that she has outgrown his shelter.",
                        "next": "b4_a04_e20",
                    },
                    {
                        "text": "Stung by public rebuke in front of his estranged daughter, Moneo swallows bitter humiliation while Siona turns away, refusing either his apology or his sudden deference.",
                        "next": "b4_a04_e21",
                    },
                    {
                        "text": "Your stern command quietly elevates Siona inside the Citadel's unspoken hierarchy—a shift Moneo immediately registers as a looming threat to the newest Duncan ghola's fragile loyalties.",
                        "next": "b4_a04_e19",
                    },
                ],
            },
            {
                "text": "Ask Moneo why his fingers twitch with alarm—and what disturbance is unfolding along the outer cliff.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo exhales sharply and reports that the new Duncan Idaho has defied every guard cordon and begun climbing the sheer outer rock face of the Citadel bare-handed.",
                        "next": "b4_a04_e21",
                    },
                    {
                        "text": "Flustered by being caught hiding a security lapse, Moneo stammers through his briefing, blaming Fish Speaker awe for failing to haul the stubborn antique ghola down immediately.",
                        "next": "b4_a04_e19",
                    },
                    {
                        "text": "As Moneo describes Duncan's reckless ascent, Siona's head snaps up with electric attention—a man insane enough to climb a god's cliff bare-handed is a weapon worth knowing.",
                        "next": "b4_a04_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e12",
        "title": "Fingernails on Black Basalt",
        "prose": (
            "\"Old soldiers distrust elevators built by gods; give a sword-master an impossible cliff and he will read the stone until it bleeds him back.\" "
            "—from The Oral History of the Fish Speakers. "
            "Far beneath the Citadel's cantilevered balcony, Duncan Idaho clings like a stubborn beetle to the sheer thousand-meter basalt wall. "
            "Refusing suspensors and royal escorts alike, he wedges scarred fingers into hairline fractures above a lethal drop while thermal updrafts whip his dark curls against the cliff."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Forbid the Fish Speakers from lowering rescue cables and let Duncan prove his antique Atreides grit.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your decree silences the panicked parapet guards; sensing he will not be humiliated by mechanical mercy, Duncan finds a jagged basalt seam and hauls himself another three meters skyward.",
                        "next": "b4_a04_e20",
                    },
                    {
                        "text": "Moneo grips the stone railing white-knuckled as loose shale clatters past Duncan's boot, muttering that wasting another priceless ghola on cliff-pride serves neither the Court nor sanity.",
                        "next": "b4_a04_e21",
                    },
                    {
                        "text": "Watching you indulge Duncan's deadly stubbornness shows Siona how fiercely you still cherish this relic of Caladan—confirming Duncan is the one emotional lever nobody else possesses.",
                        "next": "b4_a04_e22",
                    },
                ],
            },
            {
                "text": "Have Moneo dispatch an ornithopter to hover downwind in case updrafts tear Duncan off the face.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The distant aircraft keeps a respectful hundred-meter buffer, calming Moneo's frayed nerves without breaking Duncan's fierce concentration on the black volcanic ledges below the rim.",
                        "next": "b4_a04_e21",
                    },
                    {
                        "text": "The thrum of ornithopter wings infuriates Duncan; mistaking caution for imperial condescension, he lunges recklessly for an overhanging crack and shreds two fingernails against raw obsidian.",
                        "next": "b4_a04_e22",
                    },
                    {
                        "text": "Deploying the craft exposes an unexpected quirk in your orders: Nayla's Fish Speaker pilot delays obeying Moneo until Siona gives an almost imperceptible nod from the shadow.",
                        "next": "b4_a04_e20",
                    },
                ],
            },
            {
                "text": "Lean your great hooded frame over the parapet and call down to remind him why cliffs exist.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your resonant baritone rolls down the basalt face like warm desert thunder, making Duncan bare his teeth in fierce, joyful defiance as he surges upward toward his ancient master.",
                        "next": "b4_a04_e22",
                    },
                    {
                        "text": "Hearing the monstrous god taunt him from above shakes loose Duncan's fragile poise; his boot slips six inches on dry lichen before he arrests the fall with bleeding palms.",
                        "next": "b4_a04_e20",
                    },
                    {
                        "text": "Your mocking tribute echoes across the balcony, revealing to Moneo that you actively want Duncan furious—sharpening the old sword-master's rebellion to match Siona's unseen steel.",
                        "next": "b4_a04_e21",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Read every micro-spasm in Duncan's calves and forearms from three hundred meters to judge his true endurance.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through prana-bindu acuity you read his breathing intervals and tendon load flawlessly, smiling as you verify that this ghola carries the unbroken muscle-memory of House Atreides's finest blade.",
                        "next": "b4_a04_e20",
                    },
                    {
                        "text": "Your piercing assessment also measures how badly three thousand years of Atreides breeding have outpaced Duncan's antique reflexes—a humbling gap that will soon wound his fierce warrior pride.",
                        "next": "b4_a04_e22",
                    },
                    {
                        "text": "While your gaze locks onto Duncan's climbing rhythm, Siona slips five paces sideways across the flagstones, vanishing completely from both your peripheral sight and your oracle field.",
                        "next": "b4_a04_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e13",
        "title": "The Crimson Handholds",
        "prose": (
            "Two-thirds up the sheer volcanic bastion, dark crimson smears bloom across every narrow ledge Duncan Idaho touches. "
            "Serrations in the black glass have opened his knuckles and palms to the tendon, yet his jaw stays locked in silent Ginaz concentration while wind gusts howl off the green Rakis plains. "
            "Below on the ceremonial ramparts, Fish Speaker officers watch in breathless dread, torn between awe for the immortal's favorite warrior and terror that the cliff will claim another ghola."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Order the Fish Speakers to remain silent so their shouts do not shatter Duncan's precarious focus.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Instant stillness wraps the upper ramparts; freed from distracting cries below, Duncan hooks two raw fingers over a basalt cornice and swings his dusty boots onto solid purchase.",
                        "next": "b4_a04_e21",
                    },
                    {
                        "text": "The sudden eerie hush unnerves Duncan more than shouting guards, making him glance upward into your pale hooded eyes and hesitate dangerously on a crumbling volcanic seam.",
                        "next": "b4_a04_e22",
                    },
                    {
                        "text": "Your protective silence tells watching Fish Speakers more than any edict: even when Duncan defies your lifts and guards, you refuse to let anyone humiliate your favorite ghost.",
                        "next": "b4_a04_e23",
                    },
                ],
            },
            {
                "text": "Ask Siona beside you whether she sees reckless vanity or ancient Atreides loyalty in those bloody streaks.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona watches the scarlet marks climbing the dark stone and answers softly that Duncan refuses to belong to a machine-made empire—recognition flashing unmistakably across her sunburned brow.",
                        "next": "b4_a04_e22",
                    },
                    {
                        "text": "She sneers that any warrior willing to shed blood merely to prove pride beneath a tyrant's balcony is still trapped in the feudal illusions that ruined the old Imperium.",
                        "next": "b4_a04_e23",
                    },
                    {
                        "text": "Inviting Siona's judgment turns her scrutiny directly onto Duncan's endurance—you watch her silently measure whether those bleeding hands could pull a lasgun trigger when history turns.",
                        "next": "b4_a04_e21",
                    },
                ],
            },
            {
                "text": "Remark dryly to Moneo that Tleilaxu tanks still cannot breed out the stubbornness of Caladan.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo permits himself a brief, weary smile, remembering a dozen earlier Duncans whose identical jawlines defied your Peace with the exact same suicidal integrity.",
                        "next": "b4_a04_e23",
                    },
                    {
                        "text": "Moneo bristles gently, warning that romanticizing Tleilaxu flesh overlooks whatever hidden compulsion the Masters might have buried inside this latest ghola's rebellious muscles.",
                        "next": "b4_a04_e21",
                    },
                    {
                        "text": "Your casual mention of earlier Duncans widens Siona's eyes beside the railing—reminding her how many times you have watched this same friend live, rebel, and die at your side.",
                        "next": "b4_a04_e22",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Project a steady rhythmic cadence across the courtyard stone so Duncan catches a calming breath between ledges.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your subtle prana-bindu pacing travels through the basalt vibration; without knowing why, Duncan steadies his tearing lungs and clears the overhanging glass shelf with clean, lethal precision.",
                        "next": "b4_a04_e21",
                    },
                    {
                        "text": "Sensing unnatural rhythm humming through the cliff wall triggers Duncan's distrust of imperial tricks; he deliberately breaks stride, forcing himself higher on raw fury rather than shared poise.",
                        "next": "b4_a04_e23",
                    },
                    {
                        "text": "Matching your cadence to Duncan's muscles draws your attention outward for five full seconds—just long enough for Siona to murmur an unseen signal to Nayla along the balustrade.",
                        "next": "b4_a04_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e14",
        "title": "Siona's Cold Vow at the Parapet",
        "prose": (
            "While distant wind howls up the Citadel shaft, Siona turns her back on the sunlit valley and plants both Sareer-chapped hands on the stone sill beside your armored cart. "
            "Dried desert salt still rims her collarbone, yet every trace of yesterday's panic has burned away into clear blue ice. "
            "She meets your ancient eyes without flinching, declaring that Kralizec is real—and that she will still destroy the Worm before the Golden Path devours her soul."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_Voice",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Welcome her hatred openly and warn that only an assassin who loves humanity can kill you rightly.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your serene acceptance strips away her easy villain; Siona stares at you in shaken silence, realizing your death will be not a petty revenge but a terrible historical birth.",
                        "next": "b4_a04_e22",
                    },
                    {
                        "text": "She slams her open palm against the parapet, furious that you dare script even your own murder as another chapter of imperial wisdom instead of plain human justice.",
                        "next": "b4_a04_e23",
                    },
                    {
                        "text": "Accepting her regicide vow openly confirms her deepest suspicion: you will not execute her for treason, granting her total license to walk the Citadel and gather allies.",
                        "next": "b4_a04_e24",
                    },
                ],
            },
            {
                "text": "Remind her sharply that killing a god without mastering yourself brings only a bloodier tyranny.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona's breathing slows as she weighs Paul Muad'Dib's bloody jihad against her own boiling anger, swearing privately that she will build no new throne atop your cooling dust.",
                        "next": "b4_a04_e23",
                    },
                    {
                        "text": "She retorts that three thousand years of enforced stasis is already the bloodiest tyranny imaginable, mocking your sudden sermon on restraint while Fish Speakers bow behind every arch.",
                        "next": "b4_a04_e24",
                    },
                    {
                        "text": "Your lecture about self-mastery sharpens her discipline in an unintended way: instead of reckless daggers, she begins thinking about rivers, rain, bridges, and patience.",
                        "next": "b4_a04_e22",
                    },
                ],
            },
            {
                "text": "Test her nerve by lowering your monstrous cowl inches from her face until she smells cinnamon and ozone.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona holds her ground without blinking a single lash against the looming weight of Shai-Hulud, earning a deep rumble of desert pride from the ancient sandrider inside your chest.",
                        "next": "b4_a04_e24",
                    },
                    {
                        "text": "Moneo gasps in sheer terror across the terrace as the pre-worm scent flares sharp, forcing you to draw back before primal muscle overtakes human deliberation.",
                        "next": "b4_a04_e22",
                    },
                    {
                        "text": "Standing inches from your hood lets Siona notice the tiny silver seams where your skin hates ambient humidity—a physiological cue no rebel journal ever recorded.",
                        "next": "b4_a04_e23",
                    },
                ],
            },
            {
                "text": "[VOICE] Strike a Bene Gesserit harmonic beneath her defiance to test whether compulsion still binds the Siona line.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Her muscles twitch once at your command pitch, then snap free through sheer wild Atreides stubbornness—proving the new bloodline resists vocal chains almost as fiercely as oracle sight.",
                        "next": "b4_a04_e22",
                    },
                    {
                        "text": "Attempting Voice against her freshly awakened mind ignites blistering outrage; Siona spits that you are no better than the witches of Wallach IX trying to leash free flesh.",
                        "next": "b4_a04_e24",
                    },
                    {
                        "text": "Though she shrugs off the vocal hook, the resonance leaves a faint ringing tension behind her eyes—reminding her to guard her ears whenever imperial envoys or Reverend Mothers approach.",
                        "next": "b4_a04_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e15",
        "title": "Moneo's Warning of the Worm",
        "prose": (
            "On the windswept gallery above Duncan's cliff climb, an abrupt, unmistakable ripple runs down the four-ton length of your segmented flank. "
            "Your nostrils flare wide, human syntax slipping backward beneath a tide of hot cinnamon musk and territorial Shai-Hulud fury triggered by rebellious pulses and climbing vibrations in the rock. "
            "Moneo goes chalk-pale at once—having survived forty years by reading that exact micro-tremor—and steps quickly between your rolling prow and both Siona and the ledge."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Grip the royal cart's bronze rails and force human breath back through your ancestral council before striking.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sweat beads across your pale forehead as Harum and Paul help haul the mindless worm back beneath its leash; Moneo exhales a trembling sigh and lowers his shielding forearm.",
                        "next": "b4_a04_e23",
                    },
                    {
                        "text": "Even as you master the surge, the brute violence of your straining cart cracks two flagstones beneath its wheels, reminding Siona how effortlessly one slip could crush everyone present.",
                        "next": "b4_a04_e24",
                    },
                    {
                        "text": "Moneo's instantaneous reflex to stand between you and his daughter reveals a quiet truth he hides from court gossip: his deepest loyalty remains to Siona's living breath.",
                        "next": "b4_a04_e17",
                    },
                ],
            },
            {
                "text": "Let the Worm's terrifying hiss sweep the terrace so Siona witnesses the true price of your metamorphosis.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The volcanic rasp rattling off the courtyard arches strips away every illusion of a pampered emperor; Siona sees the agony of a man slowly eaten alive by Shai-Hulud to save humankind.",
                        "next": "b4_a04_e24",
                    },
                    {
                        "text": "Fish Speakers drop to their knees in frantic awe while Moneo shouts for Siona to retreat, convinced that unleashing the predator proves the human boy inside you is nearly gone.",
                        "next": "b4_a04_e17",
                    },
                    {
                        "text": "Hearing the primal hiss reverberate straight through the basalt wall jolts Duncan fifty meters below—feeding fresh adrenaline into his torn forearms as he races toward the rim.",
                        "next": "b4_a04_e23",
                    },
                ],
            },
            {
                "text": "Command Moneo gently to stand clear and trust that the Worm never hunts the seed of the Golden Path.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo obeys with stiff courtly grace, stepping half a pace aside while your storming flank settles into an uneasy, cinnamon-scented calm beneath the vaulted shade.",
                        "next": "b4_a04_e17",
                    },
                    {
                        "text": "Moneo refuses to budge an inch, answering quietly that he has cleaned blood off palace tiles after previous Duncans pushed the Worm too far and will not gamble his child's life.",
                        "next": "b4_a04_e23",
                    },
                    {
                        "text": "Watching her obedient father defy a living god's direct order softens Siona's stony gaze toward Moneo for the first time in years—bridging a chasm neither of them expected.",
                        "next": "b4_a04_e24",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Channel the surging sandworm tremor into desert stillness, honoring Shai-Hulud without relinquishing human sovereignty.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Drawing on old Fremen maker-hook discipline from within your own cells, you ride the monstrous impulse cleanly down to stillness—drawing silent, astonished admiration from both Moneo and Siona.",
                        "next": "b4_a04_e23",
                    },
                    {
                        "text": "Balancing predator and sovereign inside one skin drains your voice to a dry whisper, leaving you briefly exhausted just as heavy footsteps scrape the cliff parapet beyond the arch.",
                        "next": "b4_a04_e17",
                    },
                    {
                        "text": "As the sandtrout hide calms, you realize a haunting irony: the Worm surged not at Siona's hatred, but at the sudden blankness where your ancient prescience could no longer touch her.",
                        "next": "b4_a04_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e16",
        "title": "The Blind Spot Beneath the Stars",
        "prose": (
            "Late afternoon shadows lengthen across the Citadel's high limestone arches, turning the distant irrigated checkerboard of Rakis deep emerald and bronze. "
            "Siona excuses herself from your rolling cart, crosses ten sunlit paces, and steps through an unguarded archway toward the cliff-side cisterns. "
            "Instantly she ceases to exist inside your vast temporal lattice. "
            "For the first time since boyhood in Sietch Tabr, you sit alone inside genuine uncertainty—exhilarated, exposed, and gloriously unable to guess what turns the corner next."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Savor the sudden silence in your oracle and refuse to send a single Fish Speaker after her.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Letting her walk unfollowed fills your ancient chest with long-forgotten peace—like breathing clean Caladan rain after thirty-five centuries trapped inside a glass room of foregone conclusions.",
                        "next": "b4_a04_e24",
                    },
                    {
                        "text": "Moneo arrives moments later and looks horrified that you left an avowed rebel wandering the upper bastion unescorted while the newest Duncan climbs the outside stone.",
                        "next": "b4_a04_e17",
                    },
                    {
                        "text": "Your deliberate restraint buys Siona twenty priceless, unrecorded minutes beside the western parapet—just long enough to greet a bleeding climber hauling himself over the rim.",
                        "next": "b4_a04_e18",
                    },
                ],
            },
            {
                "text": "Reflect on Hwi Noree's quiet gentleness and wonder whether surprise is the last mercy left to you.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Between Hwi's Ixian no-globe mystery and Siona's living blind spot, the prison of omniscience cracks open twice in one season, rekindling a bittersweet mortal ache inside your hooded frame.",
                        "next": "b4_a04_e17",
                    },
                    {
                        "text": "Ancestral voices inside your skull murmur harshly that craving surprise is a perilous vanity for an emperor whose final act still demands steel discipline along the Royal Road.",
                        "next": "b4_a04_e18",
                    },
                    {
                        "text": "Dwelling on two unseeable women—one bred to love you, one bred to slay you—illuminates an eerie symmetry: both shadows draw you inexorably toward the same cold river bridge.",
                        "next": "b4_a04_e24",
                    },
                ],
            },
            {
                "text": "Instruct Moneo to tighten perimeter watch without touching Siona's person or reading her private correspondence.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo nods appreciatively at the measured compromise, posting alert Fish Speakers along the outer stairs while respecting the strange sanctuary you have granted his daughter.",
                        "next": "b4_a04_e18",
                    },
                    {
                        "text": "Even distant perimeter patrols offend Siona's newly sharpened instincts; she spots the glint of bronze helms on the far stairwell and concludes your grace is merely a looser chain.",
                        "next": "b4_a04_e24",
                    },
                    {
                        "text": "Drawing guards toward the inner galleries inadvertently leaves the outer basalt precipice sparsely watched—clearing the exact stone lip where Duncan Idaho's torn hands emerge.",
                        "next": "b4_a04_e17",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your sight around the dark silhouette of Siona's absence to study the outer geometry of freedom.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Tracing the luminous boundary where prophecy ends reveals no collapse into chaos, only bright, unmapped eddies blooming outward across future centuries—proof that humanity can finally outrun Kralizec.",
                        "next": "b4_a04_e24",
                    },
                    {
                        "text": "Staring straight into the blank hollow makes old spice-trance habits recoil violently, sending a cold shudder through your flanks that leaves Fish Speaker attendants murmuring uneasy prayers.",
                        "next": "b4_a04_e18",
                    },
                    {
                        "text": "At the crisp margin where your vision breaks off, one vivid detail remains visible: drops of fresh human blood splashing onto pale courtyard limestone beside the western rail.",
                        "next": "b4_a04_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e17",
        "title": "Over the Lip of the Citadel",
        "prose": (
            "\"Men climb impossible cliffs for two reasons: to escape a master, or to prove to a god that their hands still belong to themselves.\" "
            "—from The Duncan Idaho Ghola Chronicles. "
            "Two shredded, crimson-slick hands clamp suddenly onto the carved marble coping of your high terrace. "
            "With a ragged grunt that tastes of salt and triumph, Duncan Idaho hauls himself over the sheer thousand-meter precipice, drops onto trembling knees across the sunlit flagstones, and locks blazing dark eyes directly onto your colossal silhouette."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Applaud softly with your vestigial hands and welcome the sword-master back to the height of the Citadel.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your genuine admiration catches Duncan off guard; breathing hard on the sun-warmed stone, he lifts his ruined chin with old Atreides dignity, refusing to apologize for defying your lifts.",
                        "next": "b4_a05_e01",
                    },
                    {
                        "text": "Duncan glares fiercely at your clapping hands, snapping that he did not tear his flesh on a kilometer of basalt to entertain a decadent worm upon a golden dais.",
                        "next": "b4_a05_e02",
                    },
                    {
                        "text": "As your quiet applause echoes across the terrace, Duncan catches Siona standing motionless behind a carved pillar—the two rebels exchanging a single electric glance you can barely interpret.",
                        "next": "b4_a09_e01",
                    },
                ],
            },
            {
                "text": "Ask Duncan calmly what he hoped to find atop a rock wall he could have ascended by lift.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan rises slowly, flexing torn fingers, and replies that he needed to know whether his muscles were still his own or merely Tleilaxu clockwork wound by imperial fingers.",
                        "next": "b4_a05_e02",
                    },
                    {
                        "text": "Your clinical tone ignites raw antique pride; he spits dust onto the royal tiles and declares that any creature who must ask why a soldier climbs has forgotten being human.",
                        "next": "b4_a09_e01",
                    },
                    {
                        "text": "While answering your question with blunt honesty, Duncan's eyes rapidly map the terrace exits, guard intervals, and the exact slope between your rolling cart and the high wall.",
                        "next": "b4_a05_e01",
                    },
                ],
            },
            {
                "text": "Wave back armed Fish Speakers and remind Moneo that this climber earned the floor by ancient right.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Lowering their gleaming staves, the Fish Speakers part in solemn silence while Duncan steadies his stance, acknowledging with a crisp Caladan nod that some trace of Duke Leto endures.",
                        "next": "b4_a09_e01",
                    },
                    {
                        "text": "Moneo steps forward tight-lipped, objecting softly that honoring theatrical recklessness undermines military discipline across the entire Citadel garrison and invites bolder provocations.",
                        "next": "b4_a05_e01",
                    },
                    {
                        "text": "Dismissing the escort leaves Duncan standing unsearched within ten paces of Siona—quietly cementing the exact partnership your Fish Speaker commanders dread most.",
                        "next": "b4_a05_e02",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Match Duncan's stance with silent prana-bindu gravity so he feels the unbroken steel still coiled beneath your silk.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Duncan freezes mid-breath as the air tightens around your royal cart; recognizing lethal combat poise inside a seven-meter titan sobers his reckless impulse into respectful, wary readiness.",
                        "next": "b4_a05_e01",
                    },
                    {
                        "text": "Feeling superhuman speed coiled inside a monstrous body deepens Duncan's dread rather than calming it, convincing him that no fair sword-duel will ever topple the Tyrant.",
                        "next": "b4_a09_e01",
                    },
                    {
                        "text": "As Duncan absorbs that sobering tactical truth, his eyes flick toward Siona in the colonnade—silently accepting that defeating a monster requires patience, stealth, and terrain rather than blades.",
                        "next": "b4_a05_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e18",
        "title": "A Sword-Master's Bleeding Palms",
        "prose": (
            "Bright red droplets gather along the pale stone beside Duncan's dusty boots as he waves away the medical basin offered by Moneo's pale attendants. "
            "His palms are cross-hatched with raw basalt cuts, every ridge of bone trembling from the sustained strain of a kilometer-high climb. "
            "He holds both ruined hands up toward your hooded face like an indictment, demanding to know what sort of empire turns human warriors into museum ornaments and compliant livestock."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Tell Duncan gently that his bleeding hands are the exact proof that humanity has not yet grown tame.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The unexpected warmth in your baritone takes the edge off Duncan's trembling fury; he finally accepts clean linen from an attendant, puzzled by a tyrant who celebrates his defiance.",
                        "next": "b4_a05_e02",
                    },
                    {
                        "text": "Duncan rejects your praise with a harsh laugh, saying he will not serve as your pet wild animal while billions outside the Citadel sleep under Fish Speaker censorship.",
                        "next": "b4_a05_e03",
                    },
                    {
                        "text": "Calling his bloody disobedience essential gives Duncan a sharp clue: you keep reviving him across centuries specifically to preserve a rebellious moral compass your own palace lost.",
                        "next": "b4_a09_e02",
                    },
                ],
            },
            {
                "text": "Remind him that old-style male armies burned sixty-one billion lives in Paul's Jihad before your Fish Speakers brought peace.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The terrible ledger of Muad'Dib's Jihad quiets Duncan's shouting; remembering Paul's grief-lined eyes, the sword-master lowers his bleeding palms and listens with dark, reluctant gravity.",
                        "next": "b4_a05_e03",
                    },
                    {
                        "text": "Duncan flares back that curing violence by suffocating human courage for thirty-five centuries is a cure far deadlier than the fever, refusing to trade honor for sterile survival.",
                        "next": "b4_a09_e02",
                    },
                    {
                        "text": "Watching Duncan recoil from your justification of Fish Speaker rule shows Siona exactly which chord to strike when she invites the antique soldier into her quiet conspiracy.",
                        "next": "b4_a05_e02",
                    },
                ],
            },
            {
                "text": "Order Moneo to leave clean water and desert salve on the balustrade so Duncan tends his wounds without bowing.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Respecting his warrior pride works where commands would fail; once attendants step back, Duncan rinses the volcanic grit cleanly from his split skin and meets your gaze on level footing.",
                        "next": "b4_a09_e02",
                    },
                    {
                        "text": "Duncan ignores the basin entirely, letting blood dry dark across his knuckles as a visible badge of rebellion against every gift offered inside your gilded tower.",
                        "next": "b4_a05_e02",
                    },
                    {
                        "text": "As Duncan steps toward the stone balustrade for the linen roll, Siona leans smoothly into his shadow—binding his bandaged wrist while whispering words your distant microphones cannot capture.",
                        "next": "b4_a05_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e19",
        "title": "Where Sight Ends, Freedom Begins",
        "prose": (
            "Across the sun-bleached terrace, Siona walks unhurriedly toward the winded, blood-streaked Duncan Idaho and lays a steady hand near his torn forearm. "
            "Instantly something staggering occurs inside your prescient vision: the bright thread that always marked Duncan's antique loyalty blurs and vanishes into Siona's velvety dark shadow. "
            "Two living figures stand in plain daylight thirty paces from your royal cart, yet to your oracle of three millennia, that patch of stone is completely, gloriously blank."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Stay utterly still on your cart and let the two unseen figures measure each other undisturbed.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your stillness honors the exact boundary where your omniscience must yield; standing shoulder to shoulder, Siona and Duncan sense an unspoken pact taking root between ancient honor and unseen future.",
                        "next": "b4_a05_e03",
                    },
                    {
                        "text": "Moneo shifts uneasily beside your cart wheel, whispering that allowing a sworn rebel and a mutinous sword-master to whisper together openly invites catastrophe on the Royal Road.",
                        "next": "b4_a05_e04",
                    },
                    {
                        "text": "Because Duncan steps inside Siona's prescient shadow, even your oldest intuition fails to catch the slip of folded cipher-parchment she tucks neatly beneath his bloodied cuff.",
                        "next": "b4_a09_e03",
                    },
                ],
            },
            {
                "text": "Introduce them formally as the past and future of House Atreides standing face to face.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hearing the lineage named aloud straightens both their spines; Duncan sees genuine Atreides fire in Siona's blue-tinged eyes, while Siona recognizes rock-solid steadiness in the scarred swordsman.",
                        "next": "b4_a05_e04",
                    },
                    {
                        "text": "Both recoil at being cast as characters inside your grand mythic play, snapping back that their names belong to themselves rather than any emperor's dynastic pageant.",
                        "next": "b4_a09_e03",
                    },
                    {
                        "text": "Your poetic pairing plants an ironic spark neither of them resists: if you truly consider them past and future, then together they hold every right to terminate the present.",
                        "next": "b4_a05_e03",
                    },
                ],
            },
            {
                "text": "Warn Duncan gently that Siona carries desert fire far more dangerous than any basalt cliff.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan studies the dry Sareer grit still dusted along Siona's cheekbones and nods solemnly, recognizing in her quiet stare the same desert hardness that once forged Paul's Fedaykin.",
                        "next": "b4_a09_e03",
                    },
                    {
                        "text": "Siona flares at being described as an elemental hazard rather than a thinking adversary, reminding Duncan sharply that the only monster threatening Rakis sits coiled inside four tons of armor.",
                        "next": "b4_a05_e03",
                    },
                    {
                        "text": "Your warning acts like bellows on embers: instead of backing away from Siona's danger, Duncan steps half a pace closer to stand squarely between her and your towering hood.",
                        "next": "b4_a05_e04",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Probe the blurred rim where Duncan's timeline enters Siona's shadow to confirm how her shield spreads.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Ecstatic confirmation floods your mind: Siona's invisibility is not merely personal, but contagious to every choice braided with hers—meaning humanity's Scattering will be forever unhuntable.",
                        "next": "b4_a05_e03",
                    },
                    {
                        "text": "Watching your oldest, most loyal friend dissolve into total blankness beside your rebel descendant sends an unexpected stab of mortal grief slicing through your triumph.",
                        "next": "b4_a09_e03",
                    },
                    {
                        "text": "Just before Duncan's line disappears behind Siona's veil, one last stray flash cuts through the static—rain hammering a high suspension cable above a roaring brown river.",
                        "next": "b4_a05_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e20",
        "title": "Moneo's Lesson in Ancient Strength",
        "prose": (
            "\"You mistake gray hair and polite bows for weakness, old soldier; three thousand years of Atreides selection did not produce clerks.\" "
            "—from Sayings of Moneo Atreides. "
            "Smarting from exhaustion and royal mockery, Duncan Idaho snaps at Moneo's cool warning and lunges forward in vintage Ginaz speed, intending to shove the old Majordomo aside. "
            "Before Duncan's boot even plants, Moneo blurs impossibly fast—catching both bleeding wrists mid-arc and pinning the astounded sword-master cleanly against the stone rail."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_moneo",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Let Moneo hold the lock for three heartbeats so Duncan grasps how swiftly humanity has evolved past his era.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shock drains the reckless heat from Duncan's face as he tests Moneo's effortless iron grip; releasing him gently, Moneo leaves the antique warrior humbled into deeper respect for this strange age.",
                        "next": "b4_a05_e04",
                    },
                    {
                        "text": "Being outclassed by a soft-spoken gray-haired clerk wounds Duncan's deepest warrior identity; he wrenches back once released, jaw clenched with silent, brooding humiliation.",
                        "next": "b4_a05_e05",
                    },
                    {
                        "text": "Siona watches her father's blinding counter-strike with stunned recalculation—realizing that if Moneo carries speed beyond Duncan Idaho, then the same lethal reflexes slumber inside her own blood.",
                        "next": "b4_a09_e04",
                    },
                ],
            },
            {
                "text": "Intervene immediately with calm authority so Moneo releases Duncan's torn wrists before fresh blood spills.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo steps back at once with a crisp bow, apologizing cleanly for aggravating Duncan's cliff wounds while Duncan flexes his aching fingers with grudging relief and quiet caution.",
                        "next": "b4_a05_e05",
                    },
                    {
                        "text": "Moneo obeys, yet his tight jaw warns you privately that shielding Duncan from consequences only encourages the hot-blooded ghola to escalate his defiance until blades are drawn.",
                        "next": "b4_a09_e04",
                    },
                    {
                        "text": "Stepping in to spare Duncan's pride earns you a flash of ancient Caladan loyalty in his eyes—complicating the cold regicide resolve Siona hoped to forge immediately.",
                        "next": "b4_a05_e04",
                    },
                ],
            },
            {
                "text": "Explain to Duncan that your breeding ledger forged faster nerves not for palace guards, but to outrun Kralizec.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan glances from Moneo's calm stance to Siona's scarred chin, grasping dimly that your three-millennia despotism has been hammering human metal against an unseen future anvil.",
                        "next": "b4_a09_e04",
                    },
                    {
                        "text": "Duncan scoffs darkly at being told he is an obsolete model outbred by his own employer, asking why you keep ordering fresh copies of an antique man from Tleilaxu tanks.",
                        "next": "b4_a05_e04",
                    },
                    {
                        "text": "Your admission reveals a profound irony to Moneo as well: Duncan's very obsolescence is what keeps his conscience stubbornly uncorrupted by three thousand years of imperial pragmatism.",
                        "next": "b4_a05_e05",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Break down every micro-beat of Moneo's counter-grip aloud so Duncan learns how modern Atreides nerves read intent.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your surgical martial critique turns humiliation into a masterclass; Duncan listens with the fierce hunger of a true sword-master, absorbing a new rhythm that honors both old Ginaz and new Dune.",
                        "next": "b4_a05_e04",
                    },
                    {
                        "text": "Moneo shifts uncomfortably as you dissect his own defensive instincts in front of a rebellious ghola, quietly regretting that you just handed Duncan the timing to counter him later.",
                        "next": "b4_a09_e04",
                    },
                    {
                        "text": "Listening silently from the pillar, Siona absorbs your timing breakdown even faster than Duncan—sharpening reflexes she intends to aim not at Moneo, but at your royal procession.",
                        "next": "b4_a05_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e21",
        "title": "The Scent of Water and Rain",
        "prose": (
            "Bruised rainclouds roll over the northern irrigation belt beyond the Sareer perimeter, driving a cool, wet gust straight across the Citadel's high terrace. "
            "One stray mist-spray strikes your exposed sandtrout flank near the bronze cart frame, raising a faint curl of bitter blue steam and forcing an involuntary wince across your ancient face. "
            "Both Duncan and Siona freeze instantly—Duncan staring in fascinated shock at the searing vapor, Siona memorizing every millimeter of your recoil."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Signal Moneo smoothly to draw the gilded rain-canopy over your cart while making no effort to hide the burn.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Accepting the hiss of moisture with serene dignity underscores the paradox of your reign: you gave green Rakis its rain even knowing water is the one venom that can unmake your skin.",
                        "next": "b4_a05_e05",
                    },
                    {
                        "text": "Moneo snaps harsh orders to the awning attendants in near panic, his terror confirming far more loudly than words that even a modest summer cloudburst threatens the God Emperor.",
                        "next": "b4_a05_e06",
                    },
                    {
                        "text": "Siona watches the pale steam evaporate from your flank and exchanges a wordless, razor-sharp glance with Duncan—the exact weakness of a four-ton immortal now etched in stone.",
                        "next": "b4_a09_e05",
                    },
                ],
            },
            {
                "text": "Endure the light mist briefly and remind them that water kills Shai-Hulud only to scatter ten thousand new seeds.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Though the stinging mist turns your pale face taut, your quiet ecological prophecy awes Duncan into silence as he realizes your eventual death will resurrect the wild worms of Arrakis.",
                        "next": "b4_a05_e06",
                    },
                    {
                        "text": "Siona recoils from the acrid cinnamon smoke curling off your hood, muttering that any ruler who turns his own biological dissolution into scripture has lost every tether to sanity.",
                        "next": "b4_a09_e05",
                    },
                    {
                        "text": "Enduring the burn deliberately reveals how high your pain threshold remains—proving to Siona that ordinary rain will never suffice; only a roaring river can finish what water begins.",
                        "next": "b4_a05_e05",
                    },
                ],
            },
            {
                "text": "Roll back beneath the dry limestone vault and speak lightly of old Caladan storms to test Duncan's nostalgia.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A sudden ache softens Duncan's battered features as he remembers ocean spray lashing Castle Caladan's seawalls, briefly easing the razor tension ringing the terrace.",
                        "next": "b4_a09_e05",
                    },
                    {
                        "text": "Duncan cuts your reminiscence short, accusing you of weaponizing dead Caladan memories to lull him back into blind Atreides obedience while your empire decays beneath clouds.",
                        "next": "b4_a05_e05",
                    },
                    {
                        "text": "Retreating beneath the dry arch gives Siona an unobstructed view of the distant Idaho River gorge gleaming silver beneath the squall—a sudden geographical whisper taking shape in her mind.",
                        "next": "b4_a05_e06",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Seal your outer sandtrout pores through metabolic discipline until the stray moisture beads harmlessly away.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your chitinous segments lock tight with a faint dry click, shedding the stray mist without a wisp of steam—reasserting ancient desert mastery before both skeptical rebels and anxious attendants.",
                        "next": "b4_a05_e05",
                    },
                    {
                        "text": "Forcing full metabolic sealing against wet air triggers an irritable, subterranean twitch through your tail, prompting Moneo to hurry everyone inward before the Worm grows restless.",
                        "next": "b4_a09_e05",
                    },
                    {
                        "text": "Even though you mask the sting effortlessly, Siona notices the rigid lock of your outer scales—deducing that sheer immersion would overwhelm any defense built merely for stray mist.",
                        "next": "b4_a05_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e22",
        "title": "The Bargain of the Blind Tyrant",
        "prose": (
            "Inside the cool, incense-scented vaulted gallery above the Sareer, dusk lanterns cast long bronze stripes across ancient murals of sandworms and vanished sietches. "
            "Siona stands alone before your rolling cart, clean desert linen folded over her still-bruised shoulders while Moneo waits discreetly beyond the heavy doors. "
            "You offer her an unthinkable royal commission: free movement throughout the Citadel, access to Fish Speaker councils, and immunity from search—knowing she will use every privilege against you."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Grant her command authority unconditionally and ask only that she never forget what she saw in the Sareer.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona accepts the bronze insignia slowly, her face sobered by the weight of an unseen world; she vows softly that Kralizec will never find humanity huddled inside one cage again.",
                        "next": "b4_a05_e06",
                    },
                    {
                        "text": "She stares at the royal emblem as though it were a viper, warning you coldly that wearing your rank does not purchase one ounce of her silence or mercy.",
                        "next": "b4_a05_e07",
                    },
                    {
                        "text": "Pinning official command authority onto an invisible rebel immediately places zealous Fish Speakers like Nayla at her disposal—turning your own sacred guard into her sharpest unseen instrument.",
                        "next": "b4_a09_e06",
                    },
                ],
            },
            {
                "text": "Attach one sly condition: she must spend evenings debating imperial history with Duncan Idaho under open skies.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A sharp, knowing frown crosses Siona's brow before curiosity wins out; she agrees to speak with the cliff-climber, sensing you are deliberately pairing two stubborn spirits for a deeper design.",
                        "next": "b4_a05_e07",
                    },
                    {
                        "text": "Siona accuses you of treating her and Duncan like prized hounds in a Bene Gesserit kennel, consenting only because she intends to turn the ghola against your own leash.",
                        "next": "b4_a09_e06",
                    },
                    {
                        "text": "Mandating their meetings under open sky guarantees neither your spies nor your own oracle can eavesdrop—accelerating their shared regicide blueprint far faster than Moneo expects.",
                        "next": "b4_a05_e06",
                    },
                ],
            },
            {
                "text": "Warn her frankly that if she betrays the Golden Path for shallow hatred, your Fish Speakers will tear her faction apart.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your flint-edged steel steadies the room; Siona recognizes clear limits rather than theatrical indulgence and bows one brisk inch, pledging her actions to survival rather than reckless bloodlust.",
                        "next": "b4_a09_e06",
                    },
                    {
                        "text": "Threatening her surviving allies hardens Siona's mouth into an unforgiving line; she takes the pass without bowing, convinced your sudden generosity is simply a snare with longer rope.",
                        "next": "b4_a05_e06",
                    },
                    {
                        "text": "Your warning about Fish Speaker wrath makes her immediately study which fanatical officers will obey the God Emperor's literal word even if that word points straight at your destruction.",
                        "next": "b4_a05_e07",
                    },
                ],
            },
            {
                "text": "[VOICE] Lay a gentle, resonant oath-cadence beneath your offer so Siona feels the genuine sorrow inside your ancient loneliness.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stripped of compulsion, your tuned cadence lays bare thirty-five centuries of isolation; Siona pauses at the gallery door, startled by a stab of reluctant pity she fiercely tries to shake.",
                        "next": "b4_a05_e06",
                    },
                    {
                        "text": "Detecting vocal artistry immediately triggers her Bene Gesserit paranoia; she claps her fingers over the insignia and leaves swiftly before empathy can blunt her necessary blade.",
                        "next": "b4_a09_e06",
                    },
                    {
                        "text": "Hearing genuine human sorrow inside the God Emperor's throat teaches Siona one haunting truth: when her moment finally arrives above the river, ending your reign will also be an act of mercy.",
                        "next": "b4_a05_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e23",
        "title": "Two Ghosts on the Parapet",
        "prose": (
            "Twilight deepens to violet across the green valleys of Rakis while bronze braziers flare along the Citadel's rim. "
            "Thirty paces past your shadowed alcove, Duncan Idaho wraps fresh linen strips around his raw, cliff-torn palms using his teeth to knot the cloth tight. "
            "Siona leans close against the parapet beside him, her desert-darkened profile angled away from every Fish Speaker post. "
            "Their low voices vanish into evening wind, and inside your oracle nothing stirs at all."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Withdraw silently into the dark gallery and leave the unseen conspirators to claim the evening air.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your royal cart glides backward without a whisper across the stone; leaving them unobserved honors the first true privacy humanity has enjoyed since Paul drank the Water of Life.",
                        "next": "b4_a05_e07",
                    },
                    {
                        "text": "Moneo steps out of the hallway shadow and sighs softly, mourning the strange evening when his sovereign began stepping aside for the very hands sharpening the blade.",
                        "next": "b4_a05_e08",
                    },
                    {
                        "text": "Unhindered beneath the purple dusk, Duncan taps his bandaged knuckles against Siona's shoulder in quiet oath—sealing a partnership that will soon draw Nayla and lasguns toward Tuono.",
                        "next": "b4_a09_e07",
                    },
                ],
            },
            {
                "text": "Read their lip angles and posture from ordinary sight to gauge whether Duncan accepts Siona's leadership.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even without prescience, three millennia of Bene Gesserit observation read the tilt of Duncan's chin clearly: the antique soldier is listening closely, testing Siona's fierce spine against his own honor.",
                        "next": "b4_a05_e08",
                    },
                    {
                        "text": "Siona catches the faint reflection of brazier light along your royal cart's bronze prow and calmly pivots her shoulder, denying even your mortal eyes another syllable of their exchange.",
                        "next": "b4_a09_e07",
                    },
                    {
                        "text": "Watching Duncan nod once as Siona gestures north toward the dark river valleys gives you a sharp chill—ordinary Mentat sight suffices to know the clock has begun ticking.",
                        "next": "b4_a05_e07",
                    },
                ],
            },
            {
                "text": "Send Moneo out with warm spiced tea for both of them as a sly reminder that courtesy still reigns.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo delivers the copper tray with exquisite diplomatic composure; Duncan accepts a steaming cup gratefully with bandaged fingers while Siona acknowledges her father's quiet grace with a brief nod.",
                        "next": "b4_a09_e07",
                    },
                    {
                        "text": "Both rebels freeze as Moneo interrupts their hushed conference; Siona leaves her cup untouched on the stone wall, furious that even the twilight terrace cannot escape palace choreography.",
                        "next": "b4_a05_e07",
                    },
                    {
                        "text": "While pouring spice tea for the pair, Moneo slips one barely audible warning to his daughter about Ixian spies in Onn—revealing he already protects her behind your back.",
                        "next": "b4_a05_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a04_e24",
        "title": "The Threshold of the Unseen",
        "prose": (
            "\"At last I hold a future I cannot read; let the ridulian crystal record that tonight the tyrant smiled in the dark.\" "
            "—from The Stolen Journals. "
            "Night locks the iron gates of the Sareer while cool starlight floods your silent study high inside the Citadel. "
            "Your Ixian dictatel inscribes the birth of Siona's genetic shield onto luminous crystal as two defiant footsteps fade down the torchlit stair—one climber with blood-stained bandages, one Atreides daughter completely erased from eternity."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Seal the ridulian crystal inside the Dar-es-Balat archive and command Moneo to prepare the Royal Road schedule.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo locks the gleaming crystal inside its nullentropy case with steady hands, bowing solemnly as the final act of three thousand five hundred years begins turning toward Tuono.",
                        "next": "b4_a05_e08",
                    },
                    {
                        "text": "Moneo hesitates beside the archive chest, begging softly to postpone the journey across the Idaho River while Siona and Duncan remain free and inscrutable inside the Citadel.",
                        "next": "b4_a05_e01",
                    },
                    {
                        "text": "As you dictate the route toward the high gorge, an exhilarating blankness spreads across every week ahead—confirming that your final march now belongs to living choice rather than script.",
                        "next": "b4_a09_e08",
                    },
                ],
            },
            {
                "text": "Dictate a frank elegy to your Stolen Journals praising Siona's desert courage and Duncan's bleeding hands.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Future archaeologists beneath Dar-es-Balat will one day read your tender tribute and realize the feared Worm loved the exact defiant virtues that finally broke his mortal shell.",
                        "next": "b4_a05_e01",
                    },
                    {
                        "text": "Listening from the doorway, Moneo clears his throat uneasily, warning that praising rebels on permanent crystal will baffle future Fish Speaker theologians long after the Great Peace ends.",
                        "next": "b4_a09_e08",
                    },
                    {
                        "text": "Speaking their names side by side into the dictatel brings one sudden realization: together they carry everything needed to scatter humanity beyond the reach of Kralizec forever.",
                        "next": "b4_a05_e08",
                    },
                ],
            },
            {
                "text": "Roll to the dark arched window and breathe the dry Sareer wind one last time before the storms arrive.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dry cinnamon dust drifts upward from the walled basin, soothing your ancient sandtrout hide with the quiet promise that real desert and wild worms will soon reclaim Rakis.",
                        "next": "b4_a09_e08",
                    },
                    {
                        "text": "Cool northern air carries the faint metallic tang of approaching seasonal rainclouds, tightening your massive flanks with primal dread of the boiling water waiting beyond the hills.",
                        "next": "b4_a05_e08",
                    },
                    {
                        "text": "Far below along the shadowy basalt trail, two torchless figures slip through the service arch toward Onn—invisible to your oracle yet crystal clear to your proud, weary heart.",
                        "next": "b4_a05_e01",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Convene Paul, Chani, and Stilgar in quiet ancestral truce to witness the moment humanity escaped prophecy.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "For the first time in three millennia, your father's grief-heavy voice softens into awe inside your mind as Chani and Stilgar salute the unseen desert heir you forged out of pain.",
                        "next": "b4_a05_e08",
                    },
                    {
                        "text": "Even in victory, older imperial ghosts clamor inside your depths against surrendering control, forcing you to seal the ancestral council firmly before Abomination's shadow can test your weariness.",
                        "next": "b4_a05_e01",
                    },
                    {
                        "text": "In that rare hush of ancestral harmony, Paul whispers one parting caution before receding: the blind spot protects humanity from extinction, yet guarantees you will never see the final blow fall.",
                        "next": "b4_a09_e08",
                    },
                ],
            },
        ],
    },
]
