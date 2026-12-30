"""Book IV (God Emperor of Dune) · Arc 09: Above the Idaho River Gorge (b4_a09_e01 .. b4_a09_e24)."""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b4_a09_e01",
        "title": "The Basalt Rim Above Tuono",
        "prose": (
            '"A bridge is merely an agreement between stone and gravity; break the terms and the river keeps the profit." '
            "— The Stolen Journals, Dar-es-Balat. "
            "Three hundred meters below the wet basalt lip, the Idaho River hammers white foam against black boulders. "
            "Siona wedges her boot heel behind an iron piton while cold mist rolls unchecked across the gorge. "
            "Beside her, Duncan squints along the dark suspension cables toward Tuono Village, measuring wind shear as the first hard raindrops strike their cloaks."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Anchor the climbing line to fractured basalt and map the leeward blind ledges before rain obscures the gorge.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona tests the piton ring with a desert climber's economy of weight, nodding once as Duncan notes three dry firing alcoves cut beneath the overhang.",
                        "next": "b4_a09_e09",
                    },
                    {
                        "text": "Wet lichen slips beneath her sole and kicks pebbles down the cliff face; Duncan catches her collar before the clatter carries toward the valley road.",
                        "next": "b4_a09_e10",
                    },
                    {
                        "text": "Your harness hangs where a Fish Speaker sentry should already stand, proving the Tyrant left this ledge unguarded as cleanly as an open throat.",
                        "next": "b4_a09_e11",
                    },
                ],
            },
            {
                "text": "Hold the high crest in plain wind so you can read the Royal Road approaches and gauge imperial escort spacing.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold air clears your sightlines across the spruce switchbacks, showing how thin the vanguard column stretches whenever rain threatens the God Emperor's route.",
                        "next": "b4_a09_e10",
                    },
                    {
                        "text": "Siona snaps at the silhouette you make against bruised clouds, dragging you low behind a juniper stump while muttering about careless court habits.",
                        "next": "b4_a09_e11",
                    },
                    {
                        "text": "Every mile marker on the Royal Road gleams freshly painted despite the gathering storm, as though the procession expects witnesses high on the canyon rim.",
                        "next": "b4_a09_e09",
                    },
                ],
            },
            {
                "text": "Pause at the cliff edge and remind Siona that killing the Worm here will drown half the known universe in chaos.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona's jaw tightens as she stares at the boiling river, conceding in a fierce whisper that chaos is still cleaner than three millennia of cages.",
                        "next": "b4_a09_e11",
                    },
                    {
                        "text": "Her eyes flash with Sareer bitterness as she hisses that only a man who never wore the Worm's leash dares sermonize above the drop.",
                        "next": "b4_a09_e09",
                    },
                    {
                        "text": "Duncan listens without taking a side, noticing how Siona's hand drifts instinctively to the water seal at her neck whenever she speaks of freedom.",
                        "next": "b4_a09_e10",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Taste the canyon draft for moisture pressure and read how the gorge channels wet air straight into the bridge cables.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Old desert instinct maps the falling barometer in a single breath, confirming the squall will peak exactly when the royal wheels strike midspan.",
                        "next": "b4_a09_e09",
                    },
                    {
                        "text": "The raw abundance of wild water offends deep Fremen reflexes inside you, making Siona glance sideways at the sudden tension along your throat.",
                        "next": "b4_a09_e11",
                    },
                    {
                        "text": "You scent ozone drifting down from unpowered ridge dampeners and realize the storm was never weather at all, merely an imperial seal broken on schedule.",
                        "next": "b4_a09_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e02",
        "title": "Nayla's Devout Carrying Case",
        "prose": (
            "Behind a wet boulder screen, thick-necked Nayla unlatches a matte plasteel case with hands that tremble like a novitiate lifting sacramental bread. "
            "Inside lies the modified Ixian heavy lasgun, its focusing housing wrapped in oiled waterproof cloth. "
            "Nayla murmurs a quiet phrase from Siaynoq as she seats the power cell. "
            "Siona watches from three paces away, mouth curled in revulsion at a fanatic who prepares regicide as though polishing an altar."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Inspect the Ixian power cell seals yourself so neither fanaticism nor damp air misfires the beam on the ridge.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nayla yields the housing without complaint once Siona nods, letting you verify clean contacts, sealed cooling louvers, and a full charge indicator beneath rain-beaded glass.",
                        "next": "b4_a09_e10",
                    },
                    {
                        "text": "Siona bristles at your caution, snapping that Nayla checked the lasgun twice before dawn and hesitation serves no one on an open cliff.",
                        "next": "b4_a09_e11",
                    },
                    {
                        "text": "The serial stamp on the emitter matches Citadel quartermaster stock rather than black-market Ixian smuggling, revealing whose treasury bought the executioner's instrument.",
                        "next": "b4_a09_e12",
                    },
                ],
            },
            {
                "text": "Challenge Nayla's blissful calm and force her to state whether she obeys Siona's rebellion or the God Emperor's command.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nayla lifts clear, frightening eyes and answers that Lord Leto bade her obey Siona without reserve, leaving no fracture in her terrible serenity.",
                        "next": "b4_a09_e11",
                    },
                    {
                        "text": "Siona steps between you and the Fish Speaker, warning fiercely that breaking Nayla's trance now could turn an obedient gunner into a weeping zealot.",
                        "next": "b4_a09_e12",
                    },
                    {
                        "text": "Watching Nayla smile through cold rain, you realize the Emperor turned absolute faith into a precision latch that opens only for his own destruction.",
                        "next": "b4_a09_e10",
                    },
                ],
            },
            {
                "text": "Keep silence and let Siona command her zealot directly, observing how power reshapes the rebel when someone kneels to her.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona issues clipped, spare directives that Nayla obeys instantly, proving the rebel daughter carries more of Moneo's command cadence than she cares to admit.",
                        "next": "b4_a09_e12",
                    },
                    {
                        "text": "The disgust on Siona's face deepens each time Nayla bows her broad shoulders, souring the air between them into brittle, barely contained contempt.",
                        "next": "b4_a09_e10",
                    },
                    {
                        "text": "You catch Siona checking the cliff path behind Nayla's back, already calculating whether the Fish Speaker must die once the bridge falls.",
                        "next": "b4_a09_e11",
                    },
                ],
            },
            {
                "text": "[MENTAT] Trace the lasgun's modified dispersion collar and calculate why its beam was tuned for plasteel cables instead of armored flesh.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The beam geometry yields instantly: wide-band thermal shear slices braided suspension struts cleanly while minimizing stray reflection off the royal cart's Ixian shields.",
                        "next": "b4_a09_e10",
                    },
                    {
                        "text": "Siona scowls when you point out the collar's precision engineering, resenting any hint that her ambush follows specifications drafted in someone else's workshop.",
                        "next": "b4_a09_e12",
                    },
                    {
                        "text": "Your computation exposes a chilling truth: Moneo's own armory artisans milled that dispersion ring, meaning the Majordomo weighed his daughter's weapon before she touched it.",
                        "next": "b4_a09_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e03",
        "title": "Blood on the Climbing Rope",
        "prose": (
            "Duncan wraps a slick hemp hauling line twice around his forearm, wincing silently as wet hemp bites the pale scabs left by his climb up the Citadel cliff. "
            "Every movement carries the coiled economy of a Swordmaster from an older, sharper empire. "
            "Below, the high suspension span gleams like wet bone across the canyon throat. "
            "He glances from the lasgun tripod to Siona's drenched cloak, weighing a soldier's clean kill against the sour smell of an orchestrated sacrifice."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Bind Duncan's split palms with dry oilcloth from the ration pack before the wet rope tears his grip wide open.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Duncan allows the wrap with a brief, crooked smile, his pulse steadying as old Caladan reflexes settle beneath the damp wool of his sleeve.",
                        "next": "b4_a09_e11",
                    },
                    {
                        "text": "He pulls his wrist back after one turn, muttering that a ghola who bleeds easily deserves neither a cliff wall nor an emperor's head.",
                        "next": "b4_a09_e12",
                    },
                    {
                        "text": "As the cloth binds his knuckles, you notice Siona watching his scarred fingers with possessive fierceness, already claiming the dead man's loyalty as her own.",
                        "next": "b4_a09_e13",
                    },
                ],
            },
            {
                "text": "Ask Duncan bluntly whether a ghola bred by the Tyrant can ever be sure his rebellion is truly his own.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Duncan exhales into the mist and replies that even a bred blade cuts real meat, and he will settle the philosophy after the worm drowns.",
                        "next": "b4_a09_e12",
                    },
                    {
                        "text": "Anger flashes across his dark face as he shifts his stance on the wet shale, daring you to call his dead predecessors puppets to his face.",
                        "next": "b4_a09_e13",
                    },
                    {
                        "text": "Siona laughs softly under her breath, reminding you both that every previous Duncan asked the same riddle right before Leto crushed his spine.",
                        "next": "b4_a09_e11",
                    },
                ],
            },
            {
                "text": "Assign Duncan to the lower basalt shelf where his crysknife can silence any Fish Speaker outrider who climbs the scree.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Duncan drops three meters onto the slick ledge without a pebble rolling, vanishing into grey shadow with his blade loose in its waterproof sheath.",
                        "next": "b4_a09_e13",
                    },
                    {
                        "text": "He hesitates a beat, eyeing Nayla's broad back above the lasgun, reluctant to leave Siona alone with a Fish Speaker whose eyes burn like lanterns.",
                        "next": "b4_a09_e11",
                    },
                    {
                        "text": "From the lower shelf he gains a clear angle onto the royal canopy below, which means he will be the first to see who rides beside Leto.",
                        "next": "b4_a09_e12",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Match Duncan's breathing rhythm and read the micro-tremor in his sword-arm before the rain numbs his fine motor balance.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Prana-bindu discipline locks you into his exact tempo; Duncan catches the unspoken calibration and relaxes into lethal, unhurried readiness along the cliff.",
                        "next": "b4_a09_e11",
                    },
                    {
                        "text": "Sensing the Bene Gesserit edge in your scrutiny, Duncan stiffens and shifts his center of gravity away, mistrusting any art that smells of Wallach IX.",
                        "next": "b4_a09_e13",
                    },
                    {
                        "text": "The tremor in his left wrist is not cold at all—it spikes only when he looks toward Tuono, betraying an unspoken terror for someone riding below.",
                        "next": "b4_a09_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e04",
        "title": "Silence of the Weather Towers",
        "prose": (
            "Across the western shoulder of the canyon stand three bronze weather-control spires, built a thousand years ago to keep rain off the Royal Road. "
            "Tonight their collector rings show neither amber pilot lights nor ionized hum. "
            "Fat drops bead on Duncan's brow and trace his cheek like cold sweat. "
            "On green Rakis, water never falls along the God Emperor's path by accident; either the Fish Speaker grid has rotted from within, or Leto turned the sky loose himself."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Treat the dead weather towers as a tactical trap and prepare an immediate retreat route across the upper ridge.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan maps two shale chimneys leading back toward Tuono's orchards, agreeing that any ambush blessed by suspiciously helpful weather demands an exit before the first shot.",
                        "next": "b4_a09_e12",
                    },
                    {
                        "text": "Siona spits into the wet grass and refuses to discuss retreat, swearing that if Leto unchained the rain to mock them she will drown him in it.",
                        "next": "b4_a09_e13",
                    },
                    {
                        "text": "Checking the relay road through binoculars reveals no sabotage marks on the bronze doors—only an imperial signet locking the main breaker cleanly open.",
                        "next": "b4_a09_e14",
                    },
                ],
            },
            {
                "text": "Read the gathering storm as proof that Rakis's artificial climate is collapsing and press the ambush while rain blinds the guards.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Thickening mist wraps the gorge pillars in silver veil, masking your silhouettes while rain patters loudly enough to swallow every whisper on the rim.",
                        "next": "b4_a09_e13",
                    },
                    {
                        "text": "Duncan warns that driving rain scatters lasgun wattage and turns shale into grease, demanding twice the beam duration to sever the main bridge cables.",
                        "next": "b4_a09_e14",
                    },
                    {
                        "text": "Down on the road, Moneo does not even raise a hand to summon weather repair crews, accepting the downpour as calmly as a funeral bell.",
                        "next": "b4_a09_e12",
                    },
                ],
            },
            {
                "text": "Weigh the terrifying possibility that the God Emperor shut down the spires himself to invite his own drowning at the bridge.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silence settles across the ledge as Duncan follows your logic to its cold bottom: a tyrant tired of eternity chooses the hands that kill him.",
                        "next": "b4_a09_e14",
                    },
                    {
                        "text": "Siona rejects the notion violently, snarling that Leto's vanity never stops boasting even when his own empire finally slips through his sandtrout fingers.",
                        "next": "b4_a09_e12",
                    },
                    {
                        "text": "Even if Leto unlocked the clouds to die, he cannot see Siona's exact heartbeat—which means the storm is his invitation, yet the hour remains hers.",
                        "next": "b4_a09_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e05",
        "title": "Moneo's Unsent Sweep Order",
        "prose": (
            '"A servant who knows the master\'s final hour serves best by forgetting how to shout." '
            "— Tuono Road Ledger, Clerk's Marginalia. "
            "Far below the misted crags, Majordomo Moneo halts his escort beside a milestone slick with rain. "
            "Through raised field glasses he studies the exact basalt overhang where his daughter's boots have scraped pale dust onto wet lichen. "
            "A Fish Speaker captain waits at his elbow for the signal to sweep the cliffs. "
            "Moneo lowers the lenses slowly and orders the column forward."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Honor Moneo's silent complicity and hold absolute stillness until the vanguard captain abandons his glance toward the ridge.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Not a stone shifts on the overhang; below, the Fish Speaker captain salutes Moneo's gesture and wheels her outriders toward the bridge approach without looking up again.",
                        "next": "b4_a09_e13",
                    },
                    {
                        "text": "Siona digs her fingernails into wet moss, furious that her father's mercy feels heavier on her shoulders than any arrest warrant he ever signed.",
                        "next": "b4_a09_e14",
                    },
                    {
                        "text": "Moneo turns his collar up against the squall and walks straight back toward the royal cart, accepting that saving his daughter's ambush seals his own plunge.",
                        "next": "b4_a09_e15",
                    },
                ],
            },
            {
                "text": "Shift the ambush team ten paces north in case Moneo's restraint is merely a lure to draw Fish Speakers behind your backs.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Duncan guides Nayla and Siona smoothly into a deeper cleft with clear flanking sightlines, cutting off any hidden rope descent from the eastern ridge.",
                        "next": "b4_a09_e14",
                    },
                    {
                        "text": "Moving the heavy tripod scrapes wet iron against rock; Siona glares daggers while every breath on the shelf freezes for twenty agonizing seconds.",
                        "next": "b4_a09_e15",
                    },
                    {
                        "text": "No flanking patrol ever crests the rim—confirming that Moneo truly stood alone with his knowledge and chose his daughter's future over his own breath.",
                        "next": "b4_a09_e13",
                    },
                ],
            },
            {
                "text": "Point out Moneo's drooping shoulders to Siona so she understands her father is knowingly walking to die beside his God.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Siona watches the old man's slow stride through the rain, and for one fierce heartbeat grief cracks the granite mask she wore out of the Sareer.",
                        "next": "b4_a09_e15",
                    },
                    {
                        "text": "She whips her head away and whispers bitterly that Moneo chose the Worm over his own children thirty years ago and may share its river now.",
                        "next": "b4_a09_e13",
                    },
                    {
                        "text": "Duncan notices that Siona silently adjusts her lasgun aim-point two meters aft of the royal vanguard, though neither of them dares speak why.",
                        "next": "b4_a09_e14",
                    },
                ],
            },
            {
                "text": "[MENTAT] Reconstruct Moneo's escort spacing and deduce the exact five-second margin he left open before the royal cart enters midspan.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Speed, axle weight, and vanguard separation click into crystal clarity: Moneo intentionally slowed the outriders so the bridge clears of everyone except the royal party.",
                        "next": "b4_a09_e13",
                    },
                    {
                        "text": "Siona refuses to accept your timing window at first, bristling that an old bureaucrat could choreograph her revolution from three hundred meters below.",
                        "next": "b4_a09_e15",
                    },
                    {
                        "text": "Your numbers leave one devastating remainder: Moneo cleared the span for every guard's safety except his own and Hwi Noree's, proving he intends no survivors aboard.",
                        "next": "b4_a09_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e06",
        "title": "The Blind Spot on the Ledge",
        "prose": (
            "Crouched behind a jagged spur of basalt, Siona rests her cheek against cold stone and savors the quiet darkness inside her blood. "
            "Since the spice ordeal in the Sareer, no prescient gaze can trace her silhouette or predict the tilt of her fingers. "
            "Yet beside her sits Duncan—unshielded, bright as a lantern in the Worm's memory—and Nayla, whose loyalty echoes straight from the Citadel throne. "
            "Invisibility alone cannot erase the footprints of the company she keeps."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Give Siona sole control of the final firing cue so the exact moment of severance stays hidden in her blind spot.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona raises two fingers in the rain, accepting the burden cleanly; even if Leto sees Duncan's breath and Nayla's beam, the instant itself belongs to darkness.",
                        "next": "b4_a09_e14",
                    },
                    {
                        "text": "Duncan argues that a split-second misjudgment in squall glare could miss the primary cable, resenting how easily Siona sweeps away tactical protocol.",
                        "next": "b4_a09_e15",
                    },
                    {
                        "text": "You sense a paradox tightening around the canyon: by making Siona the sole hidden hinge, you fulfill the very test Leto bred her lineage to pass.",
                        "next": "b4_a09_e16",
                    },
                ],
            },
            {
                "text": "Tie the signal to a pre-set bridge marker instead of Siona's impulse so discipline overrides rebel rage when the cart arrives.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan taps the third suspension pylon on his sketch, locking gunner and spotter to an objective visual gate that leaves no room for panicked hesitation.",
                        "next": "b4_a09_e15",
                    },
                    {
                        "text": "Siona hisses that fixed marks are precisely what an oracle sees coming three weeks early, warning you are handing the Worm his map back.",
                        "next": "b4_a09_e16",
                    },
                    {
                        "text": "Nayla nods happily at the fixed pylon rule, unaware that her eager obedience reveals how cleanly mechanical plans bend back into imperial predictability.",
                        "next": "b4_a09_e14",
                    },
                ],
            },
            {
                "text": "Keep Duncan physically close to Siona's shoulder, betting her genetic shadow blurs the edges of whatever fate touches her.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan shifts beside her in the basalt notch; his steady warmth anchors Siona's restless glare while her quiet shadow wraps their shared silence.",
                        "next": "b4_a09_e16",
                    },
                    {
                        "text": "Siona tenses at the sudden proximity, muttering that she needs no stud-ghola breathing down her neck while she lines up the end of an empire.",
                        "next": "b4_a09_e14",
                    },
                    {
                        "text": "Watching the rebel heir and the ancient Swordmaster share one narrow rock shelf, you glimpse the exact mating the Tyrant's breeding ledgers always sought.",
                        "next": "b4_a09_e15",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Quiet your own pulse to Fremen water-stillness so no stray rhythmic pattern betrays your perch to oracle or outrider alike.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your breathing drops to desert-trance cadence, blending into wet rock and rushing river until even Duncan has to glance twice to confirm you still sit beside him.",
                        "next": "b4_a09_e14",
                    },
                    {
                        "text": "Siona catches the ancient sietch discipline in your posture and bristles, haunted by how effortlessly the Tyrant's old ghosts echo through every shadow on Rakis.",
                        "next": "b4_a09_e16",
                    },
                    {
                        "text": "In that deepened stillness you realize the blind spot is not merely defensive—it is the first true silence the universe has heard in three thousand years.",
                        "next": "b4_a09_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e07",
        "title": "Catechism of the Trigger Finger",
        "prose": (
            "Rainwater runs off Nayla's broad forehead into her smiling eyes as she levels the lasgun tripod across wet shale. "
            "She whispers that the God Emperor Himself guided her boots up this ridge to test Siona's resolve, and that firing upon His bridge is the purest worship of her life. "
            "Duncan's thumb slides half a centimeter along his crysknife pommel. "
            "Nothing he faced in ten thousand years of Harkonnen butcheries ever chilled him like a killer who weeps with joy."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Stay Duncan's knife hand and remind him that killing Nayla now leaves nobody trained to hold the heavy emitter steady.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Duncan breathes hard through his teeth and lets his palm fall from the crysknife, yielding to cold arithmetic even while disgust twists his mouth.",
                        "next": "b4_a09_e15",
                    },
                    {
                        "text": "He shakes off your touch and murmurs that trusting a madwoman behind a high-wattage beam is how armies get burned from behind.",
                        "next": "b4_a09_e16",
                    },
                    {
                        "text": "Nayla notices neither the threat nor the reprieve, her rapturous gaze fixed wholly on Siona's silhouette as though Duncan were merely weather.",
                        "next": "b4_a09_e09",
                    },
                ],
            },
            {
                "text": "Have Duncan take the lasgun grip himself and order Nayla back to the ridge path as a disposable lookout.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Nayla surrenders the tripod only when Siona confirms the order, retreating to the slick pass while Duncan settles his disciplined eye behind the wet optic.",
                        "next": "b4_a09_e16",
                    },
                    {
                        "text": "Siona countermands you sharply, insisting she will not leave a Fish Speaker loose behind their backs where one blown whistle summons a garrison.",
                        "next": "b4_a09_e09",
                    },
                    {
                        "text": "As Duncan touches the emitter cradle, he discovers the grip was custom-molded to Nayla's massive hands—making steady cable-tracking twice as hard for anyone else.",
                        "next": "b4_a09_e15",
                    },
                ],
            },
            {
                "text": "Use Nayla's religious certainty as a shield, letting her bear the full psychic weight of striking down a living god.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Siona's shoulders loosen fractionally along the wet shale as she realizes Nayla's blind faith will never flinch when the royal cart rolls beneath the bright crosshairs.",
                        "next": "b4_a09_e09",
                    },
                    {
                        "text": "Duncan turns his head in bitter contempt, spitting onto the basalt and swearing that using fanatics to build freedom merely breeds fresh priests.",
                        "next": "b4_a09_e15",
                    },
                    {
                        "text": "Nayla glows with serene triumph at being kept on the trigger, already imagining the martyr's hymn Fish Speakers will sing over her ashes.",
                        "next": "b4_a09_e16",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Close inside Nayla's reach in one silent stride, testing her prana-bindu balance so you can drop her instantly if she turns.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You map her weight distribution in a single heartbeat: immense shoulder strength, slow lateral pivot, leaving an open nerve strike behind her jaw if she breaks.",
                        "next": "b4_a09_e15",
                    },
                    {
                        "text": "Nayla's broad neck pivots with startling Fish Speaker speed at the rustle of your cloak, forcing Duncan's hand straight back onto his blade.",
                        "next": "b4_a09_e09",
                    },
                    {
                        "text": "Even at arm's length her pulse beats slow and joyous—confirming she expects no betrayal because her God already promised her this exact cliff.",
                        "next": "b4_a09_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e08",
        "title": "First Groan of the Plasteel Cables",
        "prose": (
            "A squall tears down the canyon funnel and the high suspension span answers with a deep metallic moan that climbs through the soles of your boots. "
            "Rain streams off the braided plasteel cables in grey curtains, dropping three hundred meters to vanish into the white teeth of the Idaho River. "
            "Far down the approach road, Moneo pauses to listen to that iron tremor. "
            "Even a structure built to outlast empires complains when storm wind and human treason load its spine at once."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Listen to the cable groan as an acoustic gauge and note which windward anchor pylon carries the sharpest resonant strain.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan isolates the northern main hanger immediately—its higher pitch betrays galvanic fatigue that will snap clean under half a second of lasgun heat.",
                        "next": "b4_a09_e16",
                    },
                    {
                        "text": "The storm roar drowns the subtle iron overtones before you finish triangulation, leaving Siona impatiently tapping the heavy lasgun stock against slick basalt rock.",
                        "next": "b4_a09_e09",
                    },
                    {
                        "text": "Down by the approach gate, Moneo cocks his head at the same metallic note—confirming the Majordomo knows that worn northern pylon better than his own ribs.",
                        "next": "b4_a09_e10",
                    },
                ],
            },
            {
                "text": "Wait through the gust without firing any range-finder pulse, letting the bridge's own thunder mask your final deployment.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Under cover of the booming iron resonance, Nayla cinches the tripod cleats tight and Siona shifts to the forward sighting stone completely unheard.",
                        "next": "b4_a09_e09",
                    },
                    {
                        "text": "Wind-driven sleet stings bare cheeks and fogs Siona's rain-streaked binoculars, costing precious visibility while the royal vanguard edges steadily closer toward the stone tollgate.",
                        "next": "b4_a09_e10",
                    },
                    {
                        "text": "The raw fury of river and rain makes Duncan laugh softly in wonder—for the first time in three millennia, Rakis sounds untamed.",
                        "next": "b4_a09_e16",
                    },
                ],
            },
            {
                "text": "Watch Moneo's posture on the road below to judge whether the bridge's groan prompts him to halt the royal carriage.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo stands bareheaded in the rising rain, letting the iron rumble wash over him before waving the escort steady toward the bridge mouth.",
                        "next": "b4_a09_e10",
                    },
                    {
                        "text": "A curl of valley fog hides the Majordomo for ten tense heartbeats, leaving Duncan swearing softly as the convoy's amber lamps flicker beneath wet spruce.",
                        "next": "b4_a09_e16",
                    },
                    {
                        "text": "You see Moneo touch his chest as though quieting an old panic—not fear of bridge failure, but fear that Siona might lose her nerve before the center span.",
                        "next": "b4_a09_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e09",
        "title": "Geometry of the Anchor Struts",
        "prose": (
            '"Never shoot an immortal through the breastplate when gravity will do the work for nothing." '
            "— Duncan Idaho, Tactical Margin Note, Tuono Approach. "
            "Kneeling under an overhang that sheds thin sheets of rainwater, Duncan scratches tension vectors onto a palm of wet slate with a piton tip. "
            "If Nayla slices the leeward support alone, the armored royal cart may limp backward off the deck. "
            "Only a diagonal cut across the windward primary cables will cant the iron roadbed sharply enough to dump four tons of Worm into the boiling Idaho."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Adopt Duncan's diagonal cable cut so torsional whip snaps the center deck sideways before the cart's suspensors can stabilize.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Siona traces the slate diagram once with a damp fingertip and approves the cut; Nayla adjusts her elevation screw two notches with quiet mechanical grace.",
                        "next": "b4_a09_e17",
                    },
                    {
                        "text": "Nayla warns that sweeping diagonally across two braided risers risks overheating the dispersion ring in heavy mist, narrowing their firing margin to three seconds.",
                        "next": "b4_a09_e18",
                    },
                    {
                        "text": "Duncan realizes mid-calculation that torsional whip will spill every passenger clean out of the canopy—leaving zero chance for anyone beside Leto to leap clear.",
                        "next": "b4_a09_e19",
                    },
                ],
            },
            {
                "text": "Aim for the southern expansion joint instead so the bridge drops straight down without whipping lethal cable shrapnel toward the road.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Duncan concedes the cleaner drop preserves the tollhouse outriders and village scouts below while still pitching the royal carriage straight toward the rapids.",
                        "next": "b4_a09_e18",
                    },
                    {
                        "text": "Siona wipes his clean line off the slate with her sleeve, arguing that a vertical drop lets Leto's massive suspensor sled arrest its fall against the cliff.",
                        "next": "b4_a09_e19",
                    },
                    {
                        "text": "Even while debating angles, Duncan keeps glancing back at the Tuono approach—calculating how long an unarmed passenger would need to jump from a slow fall.",
                        "next": "b4_a09_e17",
                    },
                ],
            },
            {
                "text": "Demand a direct lasgun sweep across the royal cart's underbelly first so Ixian suspensors die before the bridge snaps.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Siona grins fiercely at the brutal redundancy, agreeing that crippled suspensors guarantee the Worm drinks river water before his sandtrout can recoil.",
                        "next": "b4_a09_e19",
                    },
                    {
                        "text": "Duncan grabs your wrist sharply, reminding you that firing on the chassis itself could trigger a Holtzman-style capacitor flash if Ix hid a shield inside.",
                        "next": "b4_a09_e17",
                    },
                    {
                        "text": "Nayla murmurs softly through the rain that Lord Leto forbade all Holtzman shields on His wedding cart—a casual confession that makes Duncan freeze in sudden suspicion.",
                        "next": "b4_a09_e18",
                    },
                ],
            },
            {
                "text": "[MENTAT] Integrate wind load, wet-steel friction, and royal cart tonnage to locate the single pin where one brief pulse collapses the span.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Three equations snap shut in your mind: melting the windward saddle bolt drops the entire center bay in four heartbeats without touching the carriage hull.",
                        "next": "b4_a09_e17",
                    },
                    {
                        "text": "Duncan stares at the tiny pin you circle on the slate, warning that hitting a twenty-centimeter bolt through rain demands steadier nerves than any zealot owns.",
                        "next": "b4_a09_e19",
                    },
                    {
                        "text": "Your stress profile exposes an impossible architectural coincidence—that exact saddle bolt was left unarmored when Ixian crews refurbished the Tuono bridge last autumn.",
                        "next": "b4_a09_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e10",
        "title": "The Sareer Still Burning in Her Veins",
        "prose": (
            "Cold rain turns Siona's dark hair to slick ropes against her temples, yet beneath her breastbone she still feels the dry spice fever of the Sareer. "
            "Whenever she blinks, the wet spruce gorge vanishes behind silver machines hunting terrified human packs across dead worlds—the Kralizec the Tyrant forced her to drink. "
            "She presses her palms hard against the wet basalt to prove the cliff is real. "
            "Killing Leto has never felt more urgent, nor more terrifyingly incomplete."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Steady Siona's breathing and affirm that her vision of Kralizec makes killing the Tyrant an act of survival, not petty vengeance.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Siona exhales a long plume of mist, her pupils narrowing from haunted desert distance back to the wet iron cables gleaming across the gorge.",
                        "next": "b4_a09_e18",
                    },
                    {
                        "text": "She pulls her shoulders away, whispering harshly that she will not recite the Worm's holy excuses while holding the knife against his throat.",
                        "next": "b4_a09_e19",
                    },
                    {
                        "text": "In the quiet after her breath steadies, you realize she already speaks of humanity's scattering in Leto's cadence without ever hearing the echo.",
                        "next": "b4_a09_e20",
                    },
                ],
            },
            {
                "text": "Urge Siona to purge the Sareer hallucination from her mind and remember the slaughtered rebels whose blood bought tonight's ledge.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Familiar grief burns away the metallic nightmare; Siona recites her dead companions' names beneath the rain and locks her jaw with clean human fury.",
                        "next": "b4_a09_e19",
                    },
                    {
                        "text": "Memory of the D-wolves in the forest shakes her fingers against the binocular housing until she has to wedge her elbows hard into the rock.",
                        "next": "b4_a09_e20",
                    },
                    {
                        "text": "Duncan watches her eyes darken and understands that rage will pull the trigger cleanly, though rage alone will never know what to build tomorrow.",
                        "next": "b4_a09_e18",
                    },
                ],
            },
            {
                "text": "Ask Siona quietly what her father Moneo saw when the Worm first broke him in the desert twenty years ago.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Siona lowers her gaze toward the wet road below, admitting in a cracked murmur that Moneo stayed beside the monster only because someone had to guard the cage.",
                        "next": "b4_a09_e20",
                    },
                    {
                        "text": "Her voice snaps like dry cedar as she swears she is nothing like her broken father and will never bend her knee to an oracle.",
                        "next": "b4_a09_e18",
                    },
                    {
                        "text": "Yet even as she denies him, her eyes trace the exact posture of Moneo's cape down by the tollhouse, recognizing the same terrible burden.",
                        "next": "b4_a09_e19",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Probe the ragged edge where your oracle sight goes blind around Siona, measuring the dark horizon opening beyond tonight.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Where ten thousand prescient corridors once narrowed to ash, Siona's presence tears open a storm-dark gulf full of unmapped stars and roaring human ships.",
                        "next": "b4_a09_e18",
                    },
                    {
                        "text": "The sudden void hits like vertigo on a cliff lip, forcing you to grip wet shale while Siona stares sharply at the dilation of your eyes.",
                        "next": "b4_a09_e20",
                    },
                    {
                        "text": "You glimpse one final illuminated shard before her darkness closes over the bridge: Leto's joy at finally meeting a future he cannot read.",
                        "next": "b4_a09_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e11",
        "title": "Nayla's Ecstatic Vigil",
        "prose": (
            "Thunder rolls along the eastern peaks, rattling pine needles onto the wet basalt shelf. "
            "Nayla pushes back her waterproof cowl so the cold downpour streams over her broad face and shaved temples. "
            "Her lips move through a silent Fish Speaker litany while her massive palms cradle the lasgun housing like an infant blessed at Siaynoq. "
            "Siona watches with tight fists, trapped between the necessity of a steady gunner and the nausea of watching devotion turn murder into liturgy."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Order Nayla to raise her hood and silence her chanting before a wet echo carries down to the bridge guards.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nayla obeys instantly, drawing the dark wool over her brow until only her luminous, terrifyingly calm eyes remain visible above the lasgun sight.",
                        "next": "b4_a09_e19",
                    },
                    {
                        "text": "She waits half a heartbeat for Siona's confirming nod before touching her cowl, reminding everyone on the cliff whose authority alone moves her.",
                        "next": "b4_a09_e20",
                    },
                    {
                        "text": "Silencing her lips does nothing to cool her pulse; through the quiet rain you still hear the fierce devotion hammering beneath her soaking breastplate.",
                        "next": "b4_a09_e21",
                    },
                ],
            },
            {
                "text": "Let Nayla keep her ecstatic trance untouched so her trigger finger never trembles when she sees the God Emperor's face below.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona turns her eyes away from the smiling gunner and concedes that only religious rapture could hold a Fish Speaker steady while she burns her own Lord.",
                        "next": "b4_a09_e20",
                    },
                    {
                        "text": "Duncan mutters darkly that ecstasy makes sloppy shooters who aim at heaven instead of steel, tightening his grip on the sighting binoculars.",
                        "next": "b4_a09_e21",
                    },
                    {
                        "text": "Watching Nayla drink the rain like grace, Siona suddenly realizes she hates Fish Speaker obedience even more than she hates the Tyrant's lash.",
                        "next": "b4_a09_e19",
                    },
                ],
            },
            {
                "text": "Remind Siona that once the bridge falls, Fish Speaker legions across a million worlds will tear themselves apart without their god.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona answers coldly that a shattered army cannot police the human starlanes, and hunger for fresh worlds will soon outpace their grief.",
                        "next": "b4_a09_e21",
                    },
                    {
                        "text": "Nayla's serene smile widens slightly at your words, confirming she expects neither peace nor mercy after tonight—only the terrible cleansing promised in scripture.",
                        "next": "b4_a09_e19",
                    },
                    {
                        "text": "Duncan looks from the rebel to the zealot and hears the same ruthless imperial certainty speaking through two mouths that believe themselves enemies.",
                        "next": "b4_a09_e20",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop your pitch into Fish Speaker parade cadence and bind Nayla's trigger reflex strictly to Siona's spoken word, never impulse.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The calibrated low harmonics cut straight through Nayla's trance; her broad shoulders snap rigid and her thumb lifts cleanly off the firing stud until commanded.",
                        "next": "b4_a09_e19",
                    },
                    {
                        "text": "Siona whips around at the Bene Gesserit resonance in your throat, her face hardening with instant ancestral mistrust of every vocal leash.",
                        "next": "b4_a09_e21",
                    },
                    {
                        "text": "Nayla shudders with awe rather than fear, whispering that your voice carries the very brass echo of the God Emperor's Citadel chamber.",
                        "next": "b4_a09_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e12",
        "title": "Shadow of the Ixian Cart",
        "prose": (
            "Twin amber headlamps pierce the rain-swept spruce bends two kilometers south of the gorge. "
            "Through misted lenses, the armored Ixian royal cart emerges like a dark beetle gliding on whispering suspensors, flanked by wet cloaks of the Fish Speaker honor guard. "
            "At its starboard quarter walks Moneo, rain plastering silver strands across his brow, while beneath the transparent storm cowl a vast pale silhouette shifts beside a slender companion."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Clock the royal cart's crawl along the switchbacks to compute its exact arrival window at the midspan cable saddle.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "At six meters per second on wet pavement, the heavy chassis will cross the expansion joint in eleven minutes—giving you time to check every seal twice.",
                        "next": "b4_a09_e20",
                    },
                    {
                        "text": "A sudden bank of gorge cloud swallows the headlamps mid-turn, forcing Duncan to estimate velocity by the muffled thrum of suspensor turbines.",
                        "next": "b4_a09_e21",
                    },
                    {
                        "text": "The cart slows even further as rain thickens, moving with a ceremonial patience that makes the wedding march look unmistakably like a funeral cortege.",
                        "next": "b4_a09_e22",
                    },
                ],
            },
            {
                "text": "Focus the optics on the storm cowl to confirm whether Leto rides exposed beneath rain-slick plasglass or sealed in dry armor.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The top canopy is half retracted despite the downpour, exposing the sandtrout carapace to stray mist—proof the Tyrant courts water with reckless calm.",
                        "next": "b4_a09_e21",
                    },
                    {
                        "text": "Driving rain streaks the magnification glass into smeared gold halos, leaving Siona cursing softly under her breath as she wipes the wet eyepiece against dry wool.",
                        "next": "b4_a09_e22",
                    },
                    {
                        "text": "Beside the colossal worm-cowl sits Hwi Noree in pale wedding silk, her head tilted upward toward the storm clouds with heartbreaking serenity.",
                        "next": "b4_a09_e20",
                    },
                ],
            },
            {
                "text": "Track the Fish Speaker outriders ahead of Moneo to verify whether they carry portable lasguns or short-range communication beacons.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Only ceremonial staves and wet rain cloaks appear on the vanguard flank; the entire escort walks lightly armed as though entering a temple.",
                        "next": "b4_a09_e22",
                    },
                    {
                        "text": "Two flank scouts pause beside a culvert with coiled climbing wire, sending a brief jolt of alarm through Siona's perch until Moneo waves them on.",
                        "next": "b4_a09_e20",
                    },
                    {
                        "text": "The absence of heavy countermeasures tells a starker story than any spy report: the Majordomo deliberately stripped the escort before leaving Tuono's outskirts.",
                        "next": "b4_a09_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e13",
        "title": "The Question of Hwi Noree",
        "prose": (
            '"A weapon honed on hatred dulls the instant it recognizes kindness in the target\'s shadow." '
            "— Ghola Fragment, Uncatalogued, Attributed to Duncan Idaho. "
            "Through the wet binoculars Duncan spots the fragile pale figure seated beside Leto's colossal cowl inside the approaching canopy and goes rigid. "
            "Hwi Noree's gentle face turns toward the canyon mist, utterly unarmed. "
            "The memory of her warm hands in the Citadel dark slams into Duncan's ribs, turning a clean regicide into a knife pressed directly against his own heart."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Tell Duncan straight that Hwi chose the wedding road freely and aborting now hands humanity back to eternity.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Duncan swallows hard against the rain, his knuckles white on the binoculars as he admits in a hollow voice that Hwi always knew the Worm's marriage led into fire.",
                        "next": "b4_a09_e21",
                    },
                    {
                        "text": "He rounds on you with terrible eyes, snarling that only monsters weigh an innocent woman's breath like dry ledger tallies on an imperial slate.",
                        "next": "b4_a09_e22",
                    },
                    {
                        "text": "Siona hears the raw catch in Duncan's throat and finally understands what passed between the ghola and the Ixian bride behind Citadel walls.",
                        "next": "b4_a09_e23",
                    },
                ],
            },
            {
                "text": "Offer to signal a warning flare across the tollgate so Hwi and Moneo can disembark before Nayla slices the span.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Gratitude flares across Duncan's wet face for one fragile heartbeat before his Swordmaster reason admits that warning Hwi warns the Worm's whole escort too.",
                        "next": "b4_a09_e22",
                    },
                    {
                        "text": "Siona slams her palm onto your flare pouch, hissing that she did not crawl through Sareer sand and dead friends to spare an Ixian honey-trap.",
                        "next": "b4_a09_e23",
                    },
                    {
                        "text": "Even if a warning shot rang down the canyon, Hwi would never step off that carriage while Leto rides alone toward the boiling river.",
                        "next": "b4_a09_e21",
                    },
                ],
            },
            {
                "text": "Remind Duncan bitterly that Hwi Noree was engineered inside an Ixian no-globe precisely to make Atreides men hesitate.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Cold discipline slams back down over Duncan's grief; he lowers the lenses and murmurs that Ix built a perfect mirror, yet Leto still has to fall.",
                        "next": "b4_a09_e23",
                    },
                    {
                        "text": "Duncan's jaw clenches until a vein jumps at his temple, declaring that whatever tank bore Hwi, her tenderness was realer than anything on Rakis.",
                        "next": "b4_a09_e21",
                    },
                    {
                        "text": "You watch Duncan trade his last shred of mortal softness for the iron detachment of an executioner—a scar that will outlive the bridge tonight.",
                        "next": "b4_a09_e22",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Place two steady fingers against Duncan's wrist pulse and channel his trembling grief straight into lethal battlefield focus.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Shared prana-bindu discipline steadies his erratic heartbeat within four breaths; Duncan blinks rain from his lashes and locks back onto the bridge geometry with tragic clarity.",
                        "next": "b4_a09_e21",
                    },
                    {
                        "text": "He jerks his forearm clear with sudden resentment, snapping that no nerve-trick can talk a man out of mourning the one gentle soul in an iron age.",
                        "next": "b4_a09_e23",
                    },
                    {
                        "text": "As his pulse aligns with yours, Duncan whispers that he will let the cables burn—and never forgive either Siona or himself when the cart tips.",
                        "next": "b4_a09_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e14",
        "title": "Water Discipline in a Downpour",
        "prose": (
            "Rain batters Siona's cheekbones and runs straight into the corner of her mouth; she wipes it away with a sharp reflex older than any surviving sietch. "
            "Three thousand five hundred years ago, her ancestors killed men over a liter of reclaimed moisture beneath the blinding sky of Arrakis. "
            "Tonight water falls unrationed from bruised clouds, pooling in every basalt hollow, turning the very element that once meant life into the poison waiting below for the last Maker."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Point down to the swollen river and remind Siona that the Tyrant's death will eventually return Rakis to real desert.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Siona's fierce eyes soften slightly as she imagines sandtrout returning to dry dunes—not museum Fremen pageantry, but harsh, honest desert reclaiming its bones.",
                        "next": "b4_a09_e22",
                    },
                    {
                        "text": "She scoffs under her breath that she cares little for worms or sand; green orchards and dry ergs alike belong to living mortals, not dead prophecies.",
                        "next": "b4_a09_e23",
                    },
                    {
                        "text": "You notice how instinctively she tightens her collar against stray droplets—her body remembers desert thrift even while her tongue curses the Worm who preserved it.",
                        "next": "b4_a09_e24",
                    },
                ],
            },
            {
                "text": "Scoff at ancient Fremen water taboos and embrace the storm as humanity's final liberation from Arrakis's arid curse.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Siona tilts her face into the squall with a sudden fierce laugh, welcoming the cold rain that erodes the last relic of Muad'Dib's desert throne.",
                        "next": "b4_a09_e23",
                    },
                    {
                        "text": "Duncan frowns sharply at the bravado, remembering Sietch Tabr's quiet honor and warning that contempt for harsh soil produces soft tyrants fast.",
                        "next": "b4_a09_e24",
                    },
                    {
                        "text": "Below in the mist, Moneo lifts an open palm to catch the same rainwater—mourning an ancient desert neither his daughter nor the green empire will ever truly understand.",
                        "next": "b4_a09_e22",
                    },
                ],
            },
            {
                "text": "Check the waterproof seals on your rations and lasgun optics, keeping practical desert care alive amidst the soaking squall.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Dry seals and wiped lenses keep every tool battle-ready; Siona respects the quiet thrift without saying a word and tightens her own binocular straps.",
                        "next": "b4_a09_e24",
                    },
                    {
                        "text": "Nayla watches your methodical inspection with serene amusement, remarking that Lord Leto taught the Fish Speakers that exact knot when sealing spice vaults.",
                        "next": "b4_a09_e22",
                    },
                    {
                        "text": "The habit of sealing against moisture in a flood exposes an ironic bond: rebels, Majordomo, and God Emperor all speak the same dead desert grammar.",
                        "next": "b4_a09_e23",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the river's silt load and flash-crest height to verify the current will sweep Leto's burning body beyond immediate rescue.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Mud-brown foam churning three meters above summer marks confirms the answer: once the sandtrout hide hits that torrent, no Fish Speaker winch can haul it dry.",
                        "next": "b4_a09_e22",
                    },
                    {
                        "text": "Measuring lethal water with a sandrider's eye twists something ancient in your gut, drawing a sharp sideways glance from Siona at your pale stillness.",
                        "next": "b4_a09_e24",
                    },
                    {
                        "text": "Downstream where the rapids bend into gravel flats, you spot dry white cobbles waiting just above the waterline—a shallow shelf where a dying giant might drag ashore.",
                        "next": "b4_a09_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e15",
        "title": "The Fish Speaker Scout Below",
        "prose": (
            "Sixty meters below your perch, a lone Fish Speaker outrider halts beside the stone tollhouse and tilts her rain-slick hood upward. "
            "Her nostrils flare—catching the faint bite of ionized ozone left when Nayla briefly charged the lasgun capacitor. "
            "Her hand drops to the brass whistle cord at her collarbone. "
            "One sliding pebble, one careless breath on this wet shale rim, and the alarm will peel across the gorge before the royal cart ever touches iron."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Freeze completely in shadow and let the roaring rapids drown every sound until the scout blames lightning for the ozone tang.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Four heartbeats stretch like seasons until thunder cracks upstream; satisfied by the storm smell, the scout releases her whistle cord and jogs back toward the vanguard.",
                        "next": "b4_a09_e23",
                    },
                    {
                        "text": "Water drips off Nayla's elbow onto a tin ration lid with a tiny metallic tick, freezing Duncan's spine while the scout stares upward ten seconds longer.",
                        "next": "b4_a09_e24",
                    },
                    {
                        "text": "Before turning away, the scout glances briefly toward Moneo down the road and receives a sharp dismissive wave—confirming she saw something and was ordered blind.",
                        "next": "b4_a09_e17",
                    },
                ],
            },
            {
                "text": "Signal Duncan to drop down the wet scree with his crysknife and silence the outrider before she lifts the brass whistle.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Duncan slides down a mossy seam like rain itself, wraps one arm over her mouth, and drags her unconscious into a stone culvert without spilling a drop of blood.",
                        "next": "b4_a09_e24",
                    },
                    {
                        "text": "Siona catches Duncan's heel before he drops, warning fiercely that a missing sentry triggers a search sweep far faster than a stray whiff of storm ozone.",
                        "next": "b4_a09_e17",
                    },
                    {
                        "text": "Watching Duncan choose a sleeper hold instead of a kill stroke reminds Siona that the old Atreides code still refuses unnecessary slaughter even on regicide night.",
                        "next": "b4_a09_e23",
                    },
                ],
            },
            {
                "text": "Have Nayla call down a routine Fish Speaker clearance password from the cliff overhang to wave her sister scout away.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Nayla calls a crisp Citadel security phrase through cupped hands; recognizing a senior watcher's voice, the outrider salutes smartly and trots away from the tollhouse.",
                        "next": "b4_a09_e17",
                    },
                    {
                        "text": "Siona's face burns with fury at exposing their perch aloud, certain the garrison will report Nayla's presence to the convoy's tactical officers within minutes.",
                        "next": "b4_a09_e23",
                    },
                    {
                        "text": "The scout obeys Nayla's signal without questioning why a senior Fish Speaker kneels in rain above a bridge—proving how blindly imperial hierarchy digs its own grave.",
                        "next": "b4_a09_e24",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Toss a wet shale shard fifty meters upstream with pinpoint velocity, pulling the scout's eyes and footsteps away from the overhang.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your flicked stone clatters cleanly against a drowned culvert pipe far upriver; the outrider sprints toward the splash, leaving your cliff face completely unobserved.",
                        "next": "b4_a09_e23",
                    },
                    {
                        "text": "Duncan admires the effortless precision of the throw yet tightens his stance, uneasy whenever prana-bindu economy flashes out of your wrists without warning.",
                        "next": "b4_a09_e17",
                    },
                    {
                        "text": "The trick buys clean silence, yet you glimpse Moneo far back on the bend smiling faintly—the old man knew a wet stone never bounces that straight by chance.",
                        "next": "b4_a09_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e16",
        "title": "Moneo's Secret Catechism",
        "prose": (
            "Down beside the rain-polished carriage wheels, Moneo pulls his sodden hood closer and leans toward the senior Fish Speaker lieutenant. "
            "With measured grandfatherly calm he instructs the honor guard to keep twenty paces behind the royal cart once it mounts the suspension deck, citing bridge oscillation in high wind. "
            "His hands do not tremble as he speaks. "
            "Every word sounds like prudent imperial protocol, yet every pace he opens clears innocent soldiers away from the coming plunge."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_OtherMemory",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Read Moneo's spacing order as a final benediction on the ambush and lock every sniper role onto the isolated royal cart.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The honor guard drops neatly back toward the tollhouse stones, leaving the armored carriage utterly solitary as its headlamps touch the wet bridge apron.",
                        "next": "b4_a09_e24",
                    },
                    {
                        "text": "Siona curses softly through clenched teeth, hating that her father's quiet heroism turns her triumphant kill into a debt she can never repay.",
                        "next": "b4_a09_e17",
                    },
                    {
                        "text": "Moneo takes his solitary place beside the royal step, proving that the man who served the Tyrant longest understood sacrifice far deeper than any rebel pamphlet.",
                        "next": "b4_a09_e18",
                    },
                ],
            },
            {
                "text": "Suspect Moneo's widened gap is meant to let the rear Fish Speakers form a clean counter-fire line if the bridge holds.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan shifts two basalt blocks into a hasty breastwork beside the lasgun tripod, ensuring stray return beams from the tollhouse cannot rake their ridge.",
                        "next": "b4_a09_e17",
                    },
                    {
                        "text": "Nayla looks faintly scandalized that anyone could suspect Majordomo Moneo of tactical deceit on a holy road, muttering softly beneath her hood.",
                        "next": "b4_a09_e18",
                    },
                    {
                        "text": "The rear honor guard does not even unshoulder its stunners in the downpour—confirming your caution guards against a counterattack Moneo already forbade them to mount.",
                        "next": "b4_a09_e24",
                    },
                ],
            },
            {
                "text": "Reflect silently on the ancestral Atreides chain linking Paul, Leto, Moneo, and Siona across three and a half millennia of hard duty.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ancient voices inside memory grow hushed as father walks below and daughter sights above, both bearing the exact cruel geometry of Atreides love.",
                        "next": "b4_a09_e18",
                    },
                    {
                        "text": "Siona catches your distant stare and snaps her fingers before your eyes, refusing to let old ghosts steal focus while the carriage enters range.",
                        "next": "b4_a09_e24",
                    },
                    {
                        "text": "In that quiet lineage echo, you realize Moneo is not betraying Leto to save Siona—he is delivering the last piece of the Golden Path intact.",
                        "next": "b4_a09_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e17",
        "title": "Harmonics of the High Span",
        "prose": (
            '"When suspended steel sings above a gorge, it is no longer a road; it is a drawn wire awaiting a single spark." '
            "— Ixian Structural Survey of the Tuono Bridge. "
            "Wind pours through the Idaho canyon like breath over a brass reed, and the colossal braided cables begin to vibrate with a sustained metallic groan. "
            "Loose pebbles dance along your basalt ledge in sympathy. "
            "Sheets of cold rain whip sideways across the iron deck while Duncan measures the rhythmic sway of the hanging tower against the rising flood."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Time the lasgun cut to the exact trough of the wind oscillation so stored tension tears the bridge deck apart on impact.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Duncan counts the four-second structural sway aloud against the roaring canyon wind, synchronizing Nayla's heavy emitter sweep cleanly with the iron bowstring's peak mechanical load.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "A sudden cross-gust throws the cable rhythm ragged for six seconds, forcing Duncan to scrap his beat count and watch the tower lights by eye.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "As the plasteel howls louder, you recall Hwi's gentle question in the Citadel garden about how even iron tires of holding up a god forever.",
                        "next": "b4_a06_e01",
                    },
                ],
            },
            {
                "text": "Hold fire until the squall slackens slightly so blown rain cannot refract the beam away from the primary load hangers.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Patience rewards you as a brief pocket of clear air opens mid-canyon, revealing every wet steel bolt gleaming like silver in the royal headlamps.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "Siona hisses that waiting lets the armored cart pass the crown of the span, demanding Nayla burn straight through the mist rather than lose the drop.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "Waiting inside that roaring hollow reminds Duncan sharply of quieter hours beneath Citadel stone before duty turned every gentle memory into collateral.",
                        "next": "b4_a06_e01",
                    },
                ],
            },
            {
                "text": "Have Nayla widen the Ixian beam aperture two clicks so raw thermal blast swallows any wind-driven sway in the cables.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "The broad crimson setting drains the Ixian power cell faster yet guarantees a blistering two-meter shear swath across steel cables and hanger struts alike.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "Duncan warns sharply that widening the arc throws blinding steam across the gorge, risking friendly burns on the cliff edge if mist reflects back.",
                        "next": "b4_a06_e01",
                    },
                    {
                        "text": "Nayla twists the brass collar with fierce delight, whispering that Ixian craft was forged precisely to deliver clean thunder on this wet night.",
                        "next": "b4_a11_e02",
                    },
                ],
            },
            {
                "text": "[MENTAT] Deduce the bridge's harmonic node from its bass E-flat pitch and place the cut so cables whip clear of shore.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Acoustic resonance hands you the exact weak link twenty meters south of the tower saddle; one clean severance will cascade across every cable like dominoes.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "Siona watches your silent arithmetic with grudging awe, muttering that Ixian machines and Mentat skulls alike make slaughter look far too tidy.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "Your harmonic proof reveals how fragile the entire Tuono span always was—built by Ixian engineers who left one fatal resonance ringing for three centuries.",
                        "next": "b4_a06_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e18",
        "title": "Siona's Quiet Hatred of Her Father",
        "prose": (
            "Through rain-flecked binoculars Siona watches Moneo's thin shoulders beside the gleaming black flank of the royal cart. "
            "Water plasters his gray hair against his skull, yet he walks without stumbling, eyes fixed straight along the shining bridge rails. "
            "Her throat tightens with an old rebel rage that suddenly tastes like ash. "
            "For years she swore her father was a coward chained to a worm; tonight she faces the unbearable truth that he chose this bridge long before she did."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Give Siona one quiet breath to grieve her father without shaming her, letting love and resolve stand together on the rim.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "A single hot tear mixes invisibly with the cold canyon rain on Siona's cheek; she lowers the glasses, nods once, and rises back into iron command.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "She stiffens beneath the gentleness, snapping that grief is a luxury for daughters who never watched their comrades torn apart in the Emperor's forest.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "Even through the wet veil of the gorge, your thoughts drift back to the quiet Citadel garden where gentleness once dared ask what a tyrant owed his blood.",
                        "next": "b4_a06_e02",
                    },
                ],
            },
            {
                "text": "Harden Siona's anger against Moneo's lifelong servitude so no last-second daughterly hesitation stays her hand above the span.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Siona's breathing turns flinty and dry as desert shale; she recalls every rebel execution Moneo signed and locks her gaze squarely on the main cables.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "Duncan steps quietly between you and Siona, warning in a low growl that breaking a woman's heart to stiffen her aim leaves poison in the victory.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "Yet Siona's drenched lips silently mouth her father's name anyway through the squall, reminding everyone on the ledge that rebellion never cleanly severs Atreides blood.",
                        "next": "b4_a06_e02",
                    },
                ],
            },
            {
                "text": "Tell Siona that Moneo is riding to the midspan precisely to shield her secret from the Fish Speakers after the plunge.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Understanding strikes Siona like cold iron: if Moneo dies beside Leto, no interrogation chamber will ever wrest her name out of his memory.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "She shakes her head fiercely, refusing to owe her survival to the Majordomo's quiet martyrdom when she wanted to tear freedom from his hands.",
                        "next": "b4_a06_e02",
                    },
                    {
                        "text": "That quiet knowledge settles into her bones like desert weight—after tonight, she must carry both the rebellion's wrath and her father's silence.",
                        "next": "b4_a11_e03",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Speak the old Fremen farewell for water given to the tribe, honoring Moneo's dry courage before the river claims him.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The ancient Chakobsa cadence cuts cleanly through the rain; Siona closes her eyes for two heartbeats and whispers the response her father taught her in childhood.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "Nayla hears the archaic desert words and shivers in religious awe, mistaking a daughter's private farewell for a Fish Speaker blessing on the kill.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "In that quiet tribal blessing, hatred dissolves into terrible clarity: Moneo gives his water to humanity's scattering just as Fremen once gave theirs to the sietch.",
                        "next": "b4_a06_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e19",
        "title": "The Lasgun Lens in Driving Rain",
        "prose": (
            "Wind-driven rain slashes sideways across the basalt notch, spattering droplets across the coated emitter crystal. "
            "Nayla shields the Ixian barrel with the broad flare of her waterproof cloak and wipes the lens tenderly with dry chamois. "
            "Turning her calm, beaming face up to Siona, she asks in an unhurried liturgical murmur whether she should sweep the open royal cab directly or cut only the suspension cables beneath it."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Forbid any beam near the royal cab and restrict Nayla strictly to the load-bearing suspension struts and cables.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Siona confirms the order sharply, letting the Idaho River execute the Worm while keeping Ixian beams away from the people riding beside his carapace.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "Nayla nods obediently yet looks almost disappointed, having imagined a cleaner pillar of crimson fire sealing her Lord's passing across the dark gorge.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "Duncan exhales slowly in the dark rain, knowing the bridge fall still condemns the carriage yet grateful no burning beam will touch Hwi's face.",
                        "next": "b4_a06_e03",
                    },
                ],
            },
            {
                "text": "Authorize a brief sweep across the carriage roof after the cables part so the Worm cannot leap onto the north abutment.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Siona locks her jaw and agrees: four tons of sandtrout muscle can bridge ten meters in panic unless fire drives him straight down into the rapids.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "Duncan grabs Siona's drenched sleeve with iron fingers, swearing he will knock the tripod down the cliff before letting Nayla burn Hwi alive.",
                        "next": "b4_a06_e03",
                    },
                    {
                        "text": "Nayla waits serenely between the two arguing Atreides heirs, her thumb steady beside the emitter stud as though watching children debate thunder.",
                        "next": "b4_a11_e03",
                    },
                ],
            },
            {
                "text": "Rig a dry cloak baffle over the emitter barrel so driving rain cannot bloom or scatter the initial cutting arc.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your improvised baffle sheds rainwater cleanly off the coated glass, restoring razor-sharp collimation across the three hundred meters of mist to the main cables.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "The heavy wet fabric narrows Nayla's lateral traverse by four degrees, forcing Duncan to shift the entire tripod leg three inches north on slippery shale.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "Even while fussing over lens focus, you catch the haunting quiet beneath Duncan's ribs—each dry bead wiped off glass brings Hwi one meter closer to the fall.",
                        "next": "b4_a06_e03",
                    },
                ],
            },
            {
                "text": "[MENTAT] Calculate thermal bloom through raindrop density and dial Nayla's pulse modulation so the beam shears steel without igniting stray vapor.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Staggered micro-pulses punch cleanly through falling sheets of water without blinding steam flash, turning a clumsy storm shot into surgical structural severance.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "Nayla marvels softly at the quick twist of her emitter dials, thanking you with disconcerting reverence as though you were a senior Citadel armorer.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "As the dial clicks home, Duncan catches your eye in silent acknowledgment—precision is the last mercy left on this ridge, and even precision cannot save everyone.",
                        "next": "b4_a06_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e20",
        "title": "Duncan's Swordmaster Stillness",
        "prose": (
            "Duncan lays one scarred hand on Siona's drenched shoulder and feels the fine, coiled shiver running down her spine. "
            "It is not cowardice—he knows that vibration from a hundred Caladan duels and Fedaykin night raids. "
            "It is the tremor of a human animal stepping across a threshold from which no crown, church, or familiar sky returns intact. "
            "Rain streams off his jaw as he studies her fierce profile, realizing this angry girl is the only future left alive."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Meet Duncan's steady gaze and swear that whatever breaks loose after tonight, humanity will never again bow to a single oracle.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan nods once with old House Atreides gravity, his fingers firming briefly on Siona's shoulder as ancient loyalty transfers from dead dukes to a free horizon.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "Siona shrugs his hand away half a beat too fast, refusing solemn oaths on a wet cliff while the Worm still breathes below them.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "Yet even as he swears against oracles, Duncan remembers Hwi's soft plea inside the Citadel garden that freedom without compassion merely builds smaller prisons.",
                        "next": "b4_a06_e04",
                    },
                ],
            },
            {
                "text": "Ask Duncan quietly what he intends to do with Siona—and himself—once the Fish Speaker empire fractures by dawn.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A faint crooked grin breaks across Duncan's rain-dark face as he murmurs quietly that surviving tomorrow's reckoning has always been a Swordmaster's second-hardest trick.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "Siona cuts in sharply that she has no intention of being guarded, managed, or courted by a resurrected relic once the bridge hits the water.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "The unspoken tension between their fierce pride and mutual need tells you more about the next thousand years than every ledger in Dar-es-Balat.",
                        "next": "b4_a06_e04",
                    },
                ],
            },
            {
                "text": "Keep silence and share the pre-battle stillness, letting breath, rain, and vibrating steel align the three of you on the lip.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona's tremor subsides beneath Duncan's quiet presence; for ten seconds the wet cliff feels stripped of history, leaving only muscle, rain, and clean resolve.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "Nayla breaks the stillness with a soft ecstatic sigh as the carriage headlamps finally strike the first suspension tower, setting Duncan's teeth on edge.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "In that wordless hush you hear both the approaching roar of the bridge plunge and the quiet echo of an older tenderness waiting to be answered.",
                        "next": "b4_a06_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e21",
        "title": "The Worm's Smell on the Wind",
        "prose": (
            "Even through crushed spruce resin, wet basalt, and the cold mineral stink of the swollen Idaho River, an unmistakable dry fragrance climbs the canyon thermals. "
            "Cinnamon—sharp, warm, and ancient as the deep erg. "
            "Siona's nostrils flare involuntarily as the scent strikes her throat. "
            "Down below, beneath rainclouds that would kill any creature of his kind, the last sandworm in the universe rolls steadily closer to open boiling water."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Inhale the spice scent deeply and acknowledge the sheer ecological gravity of ending the last living Maker on Rakis.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A strange desert awe hushes the rim; even Siona admits beneath her breath that something older than kings is about to return to the sand.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "Duncan wipes wet ash-colored mist off his mouth and mutters that cinnamon always smelled like blood and chains to men who served outside the dunes.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "You remember Reverend Mother Anteac's desperate plea for melange rations and realize every Bene Gesserit chapterhouse will feel this cinnamon gust vanish at dawn.",
                        "next": "b4_a06_e05",
                    },
                ],
            },
            {
                "text": "Remind Siona that the spice hoard hidden beneath the Sareer will turn whoever survives tonight into the new choke-point of empire.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Siona's eyes narrow sharply over the bridge rails as she vows no Guild navigator or Sisterhood envoy will ever replace Leto's leash with their own.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "She waves your politics away with wet gloved fingers, snapping that you can argue spice monopolies after the armored cart hits the foam.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "The sweet spice musk drifting upward reminds you of how completely the Sisterhood and Guild underestimated a dying Tyrant's final ecological joke.",
                        "next": "b4_a06_e05",
                    },
                ],
            },
            {
                "text": "Watch for any subtle flinch in the royal cart's pace as wind-borne river spray finally strikes the Worm's exposed hide.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Blue wisps curl faintly where cold raindrops kiss the sandtrout folds, yet the carriage never slows—proving Leto rides toward his death with eyes wide open.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "Spray obscures the canopy just as the cart clears the tollgate, making Siona lean perilously over the lip to catch a clear outline.",
                        "next": "b4_a06_e05",
                    },
                    {
                        "text": "Not even the stinging burn of wild rainwater turns him back, exposing the terrifying patience of a creature who waited thirty-five centuries for one clean sunset.",
                        "next": "b4_a11_e06",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Track the spice thermal signature through the storm gust to sense the exact moment sandtrout plates tense before water.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Old Maker intuition reads the metabolic surge half a kilometer down: the giant beneath that cowl is not preparing to flee—he is unsealing his own membranes.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "The sudden intimate resonance with a dying Shai-Hulud makes your stomach drop, startling Duncan as your knees briefly lock against the wet stone.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "Within that cinnamon updraft you sense ten thousand dormant sandtrout already straining toward freedom—waiting for the river to crack their ancient prison open.",
                        "next": "b4_a06_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e22",
        "title": "Nayla's Final Oath of Obedience",
        "prose": (
            '"She fired without weeping, for weeping belongs to those who doubt their Lord\'s design." '
            "— Testimony of the Tuono Fish Speaker Garrison, Post-Scattering. "
            "Forked lightning briefly paints the suspension towers white against black storm clouds. "
            "Nayla braces her heavy boots into a shale cleft, knuckles pale around the lasgun cradle, eyes burning with terrible incandescent joy. "
            "She looks up at Siona awaiting the single word that will weld absolute Fish Speaker obedience to the supreme sacrilege of history."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Command Nayla to lock her sights squarely on the primary north hanger and ignore everything except Siona's hand drop.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Nayla settles into granite immobility behind the wet tripod, reticle steady on the gleaming iron saddle while cold rain pours unnoticed over her smiling cheeks.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "Siona snarls that she gives the final orders on this cliff, cutting across your cadence to repeat the exact command in her own stark voice.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "Watching absolute Fish Speaker devotion obey a hated rebel without blinking recalls bitterly how easily Sisterhood doctrines and imperial hymns alike harvest human will.",
                        "next": "b4_a06_e06",
                    },
                ],
            },
            {
                "text": "Warn Siona softly that once Nayla fires, she will turn that ecstatic faith against Duncan if he tries saving anyone.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Siona flicks a sharp glance from Nayla's blazing eyes to Duncan's tense back, quietly unlatching her own utility knife beneath her wet cloak.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "Duncan catches your whisper and shifts half a pace behind Nayla's blind shoulder, ready to break her grip the instant the cables snap.",
                        "next": "b4_a06_e06",
                    },
                    {
                        "text": "Nayla hears neither warning nor steel—already sealed inside the blissful certainty that tonight completes the sole mission for which she drew breath.",
                        "next": "b4_a11_e06",
                    },
                ],
            },
            {
                "text": "Ask Nayla in the lightning flash what awaits her soul after she drops the God Emperor into the boiling rapids.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Nayla answers without shifting her sights: whatever Lord Leto chooses to do with her dust is already heaven, leaving Siona shivering in cold disgust.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "Siona hisses sharply at you to stop feeding the zealot's religious madness while the heavy royal carriage wheels roll directly beneath their steady crosshairs.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "That quiet, joyous emptiness inside Nayla's fearless answer explains far more about the deep horrors of Leto's Peace than three hundred banned rebel pamphlets.",
                        "next": "b4_a06_e06",
                    },
                ],
            },
            {
                "text": "[VOICE] Strike the exact Bene Gesserit kill-switch cadence in Nayla's conditioned obedience so she freezes completely after her first cable cut.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Sub-vocal harmonics slip straight beneath Fish Speaker liturgy; Nayla's breath hitches once and locks her firing reflex to a single disciplined burst—no rampage after.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "Both Siona and Duncan stiffen at the unmistakable Sisterhood pitch in your throat, reminding you that wielding the Voice costs trust even when it saves lives.",
                        "next": "b4_a06_e06",
                    },
                    {
                        "text": "Nayla obeys the harmonic latch with eerie delight, believing the ancient cadence itself proves the God Emperor speaks directly through the cliff rain.",
                        "next": "b4_a11_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e23",
        "title": "Moneo Steps Onto the Iron Deck",
        "prose": (
            "Below the wet basalt rim, the armored Ixian royal cart rolls past the stone tollgate and mounts the vibrating plasteel deck of the Idaho suspension span. "
            "Rain drums louder than hoofbeats across the carriage plates as the bridge dips subtly under four tons of living sandtrout hide. "
            "Moneo steps out beside the forward axle, resting one gloved hand lightly against the God Emperor's chassis as though steadying an ancient horse over dark water."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Track the cart's exact distance past the north expansion joint until no reverse gear can pull its mass back to solid ground.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Forty meters onto the iron span, the carriage crosses the point of no recovery; Duncan raises three fingers in the rain and counts down smoothly.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "The suspensors hum louder as the deck pitches slightly in a heavy gust, testing Nayla's discipline while she holds fire for Siona's exact cue.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "Watching Moneo's calm gloved hand on the carriage rail evokes Hwi's quiet compassion in the Citadel garden—two mortals guarding a lonely god into night.",
                        "next": "b4_a06_e07",
                    },
                ],
            },
            {
                "text": "Study the open storm cowl to see whether Leto turns his ancient face upward toward the sniper cliffs before midspan.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The huge hood tilts slowly toward your wet cliff—not searching in alarm, but smiling into Siona's dark blind spot with unmistakable, heartbreaking relief.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "Siona catches that calm upward turn through her binoculars and goes icy cold, hating that the Tyrant greets his ambush like a long-awaited guest.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "Beside him, Hwi Noree lays her slender palm over the sandtrout shoulder in silent comfort, making Duncan's breath catch audibly through the rain.",
                        "next": "b4_a06_e07",
                    },
                ],
            },
            {
                "text": "Check the rear Fish Speaker honor guard at the tollgate once more to confirm they remain clear of the span.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every escort cloak stands huddled back behind the stone pillars just as Moneo ordered, leaving only the royal cart and its chosen companions over the abyss.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "One young Fish Speaker steps two paces onto the apron to retrieve a fallen pennant before her captain yanks her collar sharply back to safety.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "Even at the threshold of slaughter, Moneo's quiet mercy shields his soldiers from falling steel—a final act of stewardship nobody on the rim forgets.",
                        "next": "b4_a06_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a09_e24",
        "title": "Breath Held Above the Idaho Gorge",
        "prose": (
            "The armored royal cart reaches the midspan crown where the braided suspension cables groan deepest beneath rising rain. "
            "Three hundred meters down, the white torrent of the Idaho River roars like a furnace hungry for spice-burn. "
            "Duncan's fingers fall from two to one; Nayla's broad thumb rests against the Ixian firing stud in absolute bliss. "
            "Siona's breath fogs her wet binoculars for one final heartbeat before she drops her hand to shatter three thousand five hundred years."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Drop your hand beside Siona's and unleash the crimson lasgun across the groaning cables to break the Tyrant's Peace forever.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Siona snaps her wrist downward and Nayla squeezes home; blinding crimson light tears straight through driving rain toward the singing steel of the Idaho span.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "The recoil whine echoes off wet basalt as steam explodes along the main cable saddle, wrenching the entire center bay toward the boiling rapids below.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "In the blinding instant before iron parts, Duncan's eyes close against the remembered warmth of Hwi's hand—the price paid for an open universe.",
                        "next": "b4_a06_e08",
                    },
                ],
            },
            {
                "text": "Let Siona deliver the killing signal wholly alone so humanity's blind spot—not ancient Atreides prescience—strikes the decisive blow.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Siona stands unassisted in the rain and speaks one clipped word; Nayla's ecstatic beam ignites the storm, cutting three millennia clean in half.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "Duncan watches Siona claim the moment with terrified pride, knowing the girl who just doomed her own father has crossed into legend without flinching.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "Stepping back leaves your conscience clean of the trigger yet heavy with memory, echoing the quiet moral choices already weighed back in the Citadel garden.",
                        "next": "b4_a06_e08",
                    },
                ],
            },
            {
                "text": "Call out Moneo's name into the canyon thunder as the beam ignites so father and daughter share one final unspoken witness.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Storm wind carries the cry down the chasm just as crimson fire shears steel; far below on the tipping iron deck, Moneo lifts his head and cries Siaynoq.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "Siona shoots you a fierce, wounded glare through the crimson flash, unwilling to share her father's last second with anyone else on the wet rock.",
                        "next": "b4_a06_e08",
                    },
                    {
                        "text": "The cables part with a deafening gunshot crack, launching carriage, Majordomo, bride, and God Emperor downward toward the blue smoke of the river.",
                        "next": "b4_a11_e01",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Hold desert stillness through the crimson flash and read the exact breaking wave where Shai-Hulud returns to water and wild future.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "As molten plasteel rains sparks into the gorge, your desert senses witness the Golden Path snapping free at last—wild, blind, unmapped, and fiercely alive.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "The shockwave of parting cables slams up the basalt chimney, nearly knocking Nayla backward while Duncan catches the tripping tripod before it plunges.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "Even through the roar of falling steel and boiling water, a quiet ember of Hwi's human pity remains behind your ribs—a reminder of what survival must never lose.",
                        "next": "b4_a06_e08",
                    },
                ],
            },
        ],
    },
]
