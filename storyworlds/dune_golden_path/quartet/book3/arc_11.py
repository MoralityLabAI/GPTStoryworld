"""Book III (Children of Dune) · Arc 11: Unmasking Alia, Death of the Preacher, Shattering the Bronze Doors & 'Secher Nbiw'.

24 bespoke SweepWeave 0.1.9 encounters (b3_a11_e01 .. b3_a11_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b3_a11_e01",
        "title": "Steps of the Qizarate Colonnade",
        "prose": (
            "\"When a priesthood builds bronze gates higher than the desert wind, it no longer shelters a god; it cages a fear.\" "
            "—from The Preacher at Arrakeen, transcribed by Harq al-Ada. "
            "Dawn moisture pearls on imported date palms ringing the Great Square while forty thousand pilgrims press against the granite Temple stairs. "
            "Out of the cinnamon-scented haze steps the blind Preacher behind young Assan Tariq, his patched stillsuit reeking of deep-erg melange as saffron-robed spearmen tighten their steel line beneath Alia's banners."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Clear a silent corridor through the pilgrim crush using the old desert water-right hand signs.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gray-bearded veterans recognize the ancient sietch water-right instantly, parting the sweating multitude in hushed discipline until the blind prophet gains clear granite stairs beneath the gilded eaves.",
                        "next": "b3_a11_e09",
                    },
                    {
                        "text": "Off-world Qizarate zealots misread the gesture as a seditious blade signal and surge forward with iron-shod staves, bruising ribs before desert elders wedge them back into the colonnade.",
                        "next": "b3_a11_e10",
                    },
                    {
                        "text": "Watching the crowd obey old desert courtesy over temple horns, a senior scribe quietly pockets his stylus, realizing Alia's priesthood already lost command of Arrakeen's street memory.",
                        "next": "b3_a11_e11",
                    },
                ],
            },
            {
                "text": "Command the Temple marshals to ring the lower steps and record every word the heretic utters.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Temple marshals lock shields in crisp crescent formation while stenographers ready ridulian plates, framing the blind beggar as a lone madman trapped before orderly imperial authority.",
                        "next": "b3_a11_e10",
                    },
                    {
                        "text": "The ringing of steel spears provokes bitter jeers from Fremen water-carriers along the aqueduct, forcing officers to double their guard around the bronze door windlasses.",
                        "next": "b3_a11_e11",
                    },
                    {
                        "text": "Even as the marshals salute Alia's scarlet crest, two veteran officers exchange uneasy glances at the Preacher's effortless desert stride, suspecting which buried legend walks up their stairs.",
                        "next": "b3_a11_e09",
                    },
                ],
            },
            {
                "text": "Hold back among the palm shadows to map which guard captains answer Alia and which obey Stilgar.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "From the wet shade of the palms you catalog every shifted spear-grip and whispered sietch password, laying bare the exact fault line splitting the plaza garrison in two.",
                        "next": "b3_a11_e11",
                    },
                    {
                        "text": "A roving temple proctor catches your unblinking scrutiny and demands your pilgrimage seal, costing decisive moments while the Preacher climbs within earshot of the upper parapet.",
                        "next": "b3_a11_e09",
                    },
                    {
                        "text": "Your tally reveals a chilling fourth faction wearing neither saffron nor tabr-blue: silent pale men bearing Corrino coin who wait for both Prophet and Regent to bleed.",
                        "next": "b3_a11_e10",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the wind-borne spice scent on the Preacher's cloak and signal the hidden sietch scouts.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Beneath Arrakeen's damp garden reek you isolate dry pre-spice blow from the southern erg, passing a sandrider click that brings thirty masked Naibs smoothly onto the flanking stairs.",
                        "next": "b3_a11_e09",
                    },
                    {
                        "text": "The humid morning air blurs the desert scent-trail before all scouts receive the click, leaving two western arches unguarded as temple crossbows crank taut overhead.",
                        "next": "b3_a11_e10",
                    },
                    {
                        "text": "The spice crust embedded in the Preacher's collar carries the unmistakable iron salt of Jacurutu's forbidden ledges, proving father and son already met and sealed this hour in secret.",
                        "next": "b3_a11_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e02",
        "title": "Laughter Behind the Jade Screen",
        "prose": (
            "High behind the pierced jade lattice overlooking the square, St. Alia presses cold knuckles against her pulsing temples while Baron Vladimir Harkonnen's wet, theatrical chuckle rolls through her inner bloodline. "
            "Heavy incense from Javid's censer fails to drown the memory of Giedi Prime's slave-pits swelling behind her turquoise eyes. "
            "Down on the granite stairs the blind beggar pauses, and Alia feels her own mouth curving into her dead grandfather's greedy, calculating smirk."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Anchor Alia's awareness in Chani's harsh desert lullaby to shove the Baron back behind memory's wall.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For ten shimmering heartbeats the dry rhythm of Sietch Tabr seals the ancestral breach, restoring Alia's own terrified clarity as she recoils from the lattice in cold sweat.",
                        "next": "b3_a11_e10",
                    },
                    {
                        "text": "The Baron twists the desert melody into a mocking opera aria, flooding Alia's nerves with spiteful adrenaline until her fingernails score crimson crescents into her own palms.",
                        "next": "b3_a11_e11",
                    },
                    {
                        "text": "Pressing against the inner barrier reveals something far worse than domination: a starved remnant of Alia herself clings to the Baron because his cruelty shields her from loneliness.",
                        "next": "b3_a11_e12",
                    },
                ],
            },
            {
                "text": "Let the Baron's ruthless tactical calculus examine the square and spot every hidden assassin below.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Old Harkonnen cunning snaps into razor focus behind Alia's gaze, instantly exposing Stilgar's disguised Fedaykin near the water cisterns and Jessica's Salusan flank along the salt-arch.",
                        "next": "b3_a11_e11",
                    },
                    {
                        "text": "The Baron's vindictive glee overshoots cold strategy, tempting Alia to bark a premature slaughter order that makes her own royal attendants blanch and step back from her chair.",
                        "next": "b3_a11_e12",
                    },
                    {
                        "text": "As the dead grandfather delights in plotting Paul's ruin through Paul's sister, he forgets that every bitter laugh he steals drains the last loyalty left in Alia's household.",
                        "next": "b3_a11_e10",
                    },
                ],
            },
            {
                "text": "Summon the temple physicians to bring raw melange liqueur and drown the clamoring inner chorus.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The burning blue draught numbs the jagged clamor into a glittering spice haze, lending Alia a brief, fragile composure as she glides back toward the sunlit balustrade.",
                        "next": "b3_a11_e12",
                    },
                    {
                        "text": "Raw spice only widens the inner abyss, letting fifty forgotten voices howl through her skull at once until a crystal goblet shatters across the tiled floor at her slippers.",
                        "next": "b3_a11_e10",
                    },
                    {
                        "text": "The physician pouring the goblet hesitates a fraction too long, his trembling sleeve betraying that even her own apothecaries now weigh whether poison might be the kinder sacrament.",
                        "next": "b3_a11_e11",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Invoke the silent council of Harum to isolate the Baron's resonance without shattering Alia's mind.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Drawing upon the disciplined pharaoh-voice inside your shared lineage, you lay a cold ring of silence around the Baron's echo, leaving Alia weeping cleanly for the brother she remembers.",
                        "next": "b3_a11_e10",
                    },
                    {
                        "text": "The Baron snarls against the pharaonic cadence like a cornered beast, tearing loose dark memories of Jessica's betrayal until Alia slams her fists against the jade screen.",
                        "next": "b3_a11_e11",
                    },
                    {
                        "text": "Inside that fleeting stillness, you see clearly that Alia's ego has eroded too thin to rule alone; even freed from the Baron, she cannot survive the open light of judgment.",
                        "next": "b3_a11_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e03",
        "title": "The Betrothal Dais of Ghanima",
        "prose": (
            "Inside the cavernous Audience Hall, crimson silk hangs still beneath cooling vents where nine-year-old Ghanima sits straight-backed beside Prince Farad'n Corrino. "
            "Her dark eyes gleam with unnatural calm behind the self-wrought hypnotic veil she forged in the erg, locking away every shred of proof that Leto survived the Laza tigers. "
            "Beside her chair, Princess Irulan watches the girl's pale throat pulse too swiftly, sensing a coiled blade concealed within the folds of the betrothal robe."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Leave Ghanima's hypnotic seal untouched so Alia's psychic probes find only genuine, heartbroken grief.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima's shallow, sorrowful breathing remains flawless under Alia's passing stare, shielding Leto's approach outside the gates while every court spy writes down her quiet defeat.",
                        "next": "b3_a11_e11",
                    },
                    {
                        "text": "Because she truly believes her brother dead, Ghanima's hand drifts inches closer to her hidden crysknife every time Farad'n speaks, threatening premature slaughter on the dais.",
                        "next": "b3_a11_e12",
                    },
                    {
                        "text": "Watching the girl's immaculate numbness, Irulan realizes with a sudden chill that a child capable of amputating her own memory is already more terrifying than any Bene Gesserit acolyte.",
                        "next": "b3_a11_e13",
                    },
                ],
            },
            {
                "text": "Have Irulan press a dry desert pebble into Ghanima's sleeve to test whether instinct pierces the trance.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima's fingers curl instinctively around the grit of Sietch Tabr, steadying her murderous impulse against Farad'n without fracturing the protective hypnosis shielding Leto's secret.",
                        "next": "b3_a11_e12",
                    },
                    {
                        "text": "The unfamiliar desert texture sparks a violent tremor across Ghanima's eyelids, drawing a sharp, suspicious glance from Alia's priest-attendant stationed beside the golden brazier.",
                        "next": "b3_a11_e13",
                    },
                    {
                        "text": "Farad'n observes Irulan's subtle sleight-of-hand without speaking, his newly honed prana-bindu poise revealing he already knows this wedding dais sits atop a live powder keg.",
                        "next": "b3_a11_e11",
                    },
                ],
            },
            {
                "text": "Quietly warn Farad'n of the hidden blade so Jessica's Salusan compact survives the coming storm.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n shifts his ceremonial mantle a finger's width with serene dignity, signaling that he will neither flee nor draw steel against an Atreides child grieving under compulsion.",
                        "next": "b3_a11_e13",
                    },
                    {
                        "text": "Ghanima's sharpened pre-born ears catch the faint change in Farad'n's heartbeat, hardening her glazed stare until the Corrino heir looks inches from an unprovoked throat strike.",
                        "next": "b3_a11_e11",
                    },
                    {
                        "text": "Accepting the warning without flinching, Farad'n whispers an ancient Corrino proverb about captive kings, reminding Irulan that the boy Jessica trained is no longer Wensicia's pawn.",
                        "next": "b3_a11_e12",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Hum a twin cadence from Chani's womb-memory to steady Ghanima's pulse without waking the trigger.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The sub-audible harmonic bypasses her conscious lock entirely, easing the killing tension in her forearm while preserving the flawless facade of grief until Leto reaches the doors.",
                        "next": "b3_a11_e11",
                    },
                    {
                        "text": "The familiar resonance stirs Chani's fierce maternal ghost inside Ghanima's sleep, making her whisper Leto's name once before the hypnotic bar slams shut again.",
                        "next": "b3_a11_e12",
                    },
                    {
                        "text": "Irulan hears nothing but wind through the marble vaults, yet sees both Ghanima and Jessica simultaneously turn toward the massive bronze entrance as though called by one drumbeat.",
                        "next": "b3_a11_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e04",
        "title": "Stilgar's Ring of Rebel Crysknives",
        "prose": (
            "Beneath the shadowed limestone arcades flanking the Great Square, Naib Stilgar stands unmoving amid four hundred dust-stained Fedaykin from the southern sietches. "
            "His weathered cheeks still bear the salt tracks of Duncan Idaho's forced duel in Sietch Tabr, the bitter price paid to tear his oath free of Alia's crumbling Regency. "
            "Beneath rough desert burnooses, milky crysknives lie half-slipped from their sheaths, waiting for a single tremor from the Temple steps to ignite open revolution."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Instruct Stilgar to hold every blade sheathed until the Preacher publicly convicts Alia before the pilgrims.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar lowers his thumb across his crysknife pommel and passes the hush down the colonnade, ensuring Fremen steel strikes for desert law rather than faction ambush.",
                        "next": "b3_a11_e12",
                    },
                    {
                        "text": "Young hotbloods from Red Wall Sietch mutter fiercely against waiting while Alia's priests strut above, nearly breaking formation when a mounted officer splashes mud across their boots.",
                        "next": "b3_a11_e13",
                    },
                    {
                        "text": "Holding his warriors still, Stilgar realizes Duncan's cruel insults were never meant to win a street riot, only to keep one honest Naib standing when prophecy broke.",
                        "next": "b3_a11_e14",
                    },
                ],
            },
            {
                "text": "Order the rebel Fedaykin to seize the bronze door windlasses now before the priesthood seals the Keep.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three veteran squads glide silently behind the saffron pillar guards, slicing two haul-ropes unseen so the great bronze valves will shudder and jam if slammed in haste.",
                        "next": "b3_a11_e13",
                    },
                    {
                        "text": "A vigilant Qizarate sergeant spots the creeping Fedaykin too early, sounding brass gongs that bring crossbow bolts raining down across the lower marble terrace.",
                        "next": "b3_a11_e14",
                    },
                    {
                        "text": "Stilgar watches his men fight in the wet streets of Arrakeen and feels a hollow ache: even victorious, these are city soldiers now, far from the clean erg of his youth.",
                        "next": "b3_a11_e12",
                    },
                ],
            },
            {
                "text": "Send a swift runner from Stilgar's troop to link lines with Lady Jessica's Salusan escort at the arch.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The boy runner threads the pilgrim press cleanly, establishing a shared hand-code between old Fremen Fedaykin and Farad'n's disciplined troops before the plaza erupts.",
                        "next": "b3_a11_e14",
                    },
                    {
                        "text": "Ancient hatred of Sardaukar uniforms flares among Stilgar's older fighters, who spit dryly on the pavement at the thought of standing flank-to-flank with Corrino steel.",
                        "next": "b3_a11_e12",
                    },
                    {
                        "text": "Jessica's reply arrives stripped of royal flattery, bearing only one Bene Gesserit cipher that warns Stilgar the real danger to House Atreides is already racing in from the dunes.",
                        "next": "b3_a11_e13",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Spread water-discipline breathing through the ranks so no panic tremor betrays the ambush.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Four hundred chests fall into the slow, desert-still cadence of a rock-shelter ambush, turning the shadowed colonnade invisible to Alia's scanning parapet guards.",
                        "next": "b3_a11_e12",
                    },
                    {
                        "text": "City-born youths in the rear file struggle to match the dry-land breath rhythm, their muffled coughing drawing two curious temple wardens toward the eastern arcade.",
                        "next": "b3_a11_e13",
                    },
                    {
                        "text": "Stilgar breathes beside you and suddenly freezes, tasting raw spice-water on the breeze far stronger than any stillsuit carries—proof that something older than Fremen law approaches Arrakeen.",
                        "next": "b3_a11_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e05",
        "title": "Jessica Returns Through the Salt-Arch",
        "prose": (
            "\"Never mistake a mother's grief for a Reverend Mother's hesitation; the Sisterhood survives because it remembers when to cut away its own flesh.\" "
            "—from the Azhar Book, Commentary on the Abomination Crisis. "
            "Lady Jessica strides through Arrakeen's salt-encrusted northern arch flanked by Farad'n's gray-cloaked guard, reading terror-sweat across every priest's collar. "
            "High on the sunlit parapet, Alia leans over carved stone with a dazzling, hollow grin that locks mother and daughter across a gulf of ancestral dread."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Have Jessica hold Alia's gaze with stripped Bene Gesserit stillness to diagnose the possessing voice.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Across sixty meters of dusty sunlight, Jessica reads the unmistakable swagger of her own biological father in the tilt of Alia's chin, turning maternal sorrow into cold surgical resolve.",
                        "next": "b3_a11_e13",
                    },
                    {
                        "text": "Alia answers her mother's scrutiny with a shrill, mocking laugh that rallies the surrounding Qizarate priests and paints Jessica before the crowd as a cold off-world witch.",
                        "next": "b3_a11_e14",
                    },
                    {
                        "text": "In the split second before the Baron reasserts control, Alia's lower lip quivers with a four-year-old's silent plea for rescue, wounding Jessica deeper than any assassin's blade.",
                        "next": "b3_a11_e15",
                    },
                ],
            },
            {
                "text": "Direct Jessica to invoke the Sisterhood's ancient ban of Abomination aloud before the Temple courtyard.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The terrible Bene Gesserit word rolls beneath the salt-arch like grinding millstones, making veteran Fremen Sayyadinas step backward and sign the desert ward against possession.",
                        "next": "b3_a11_e14",
                    },
                    {
                        "text": "Alia's heralds blow bronze trumpets to drown the condemnation, inciting frantic pilgrims to hurl wet fruit and desert gravel toward Jessica's armored escort.",
                        "next": "b3_a11_e15",
                    },
                    {
                        "text": "Speaking the Sisterhood's sentence against her own womb-awakened child forces Jessica to confront an unspoken truth: it was her own hand that drank the raw Water of Life at Tabr.",
                        "next": "b3_a11_e13",
                    },
                ],
            },
            {
                "text": "Escort Jessica straight toward the side cloister to reach Ghanima before the betrothal rite seals.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moving in brisk prana-bindu economy, Jessica bypasses the choking plaza throng and gains the shaded cloister portal while Alia's gaze remains pinned to the approaching Preacher.",
                        "next": "b3_a11_e15",
                    },
                    {
                        "text": "Two sealed bronze grilles drop across the cloister corridor, forcing Farad'n's Salusan officers to pry the rusted catches open while screaming bells ring across the Keep.",
                        "next": "b3_a11_e13",
                    },
                    {
                        "text": "Inside the cool cloister wall, Jessica smells fresh spice-water tracked across stone where no guard walked, realizing someone far swifter than her escort already circled the Temple.",
                        "next": "b3_a11_e14",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch a single sub-vocal command across the courtyard to freeze the Temple crossbowmen on the wall.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Calibrated to the exact fear-register of nervous temple levies, the harmonic command locks twelve trigger fingers rigid on the parapet until Jessica's column clears the archway untouched.",
                        "next": "b3_a11_e13",
                    },
                    {
                        "text": "Alia catches the familiar Bene Gesserit overtone from the balcony and snaps a jarring counter-syllable, breaking the lock and loosing three wild bolts into the salt-plaster.",
                        "next": "b3_a11_e14",
                    },
                    {
                        "text": "Farad'n studies the sheer lethal precision of Jessica's Voice with quiet awe, understanding at last why the Sisterhood feared losing Atreides blood more than losing an Emperor.",
                        "next": "b3_a11_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e06",
        "title": "Assan Tariq's Trembling Sleeve",
        "prose": (
            "Halfway up the sun-warmed granite flight, the blind Preacher stops and lays a scarred, spice-browned hand upon young Assan Tariq's narrow shoulder. "
            "The boy's knees tremble beneath the crush of forty thousand silent stares, yet he stands his ground as his master tilts empty sockets precisely toward Alia's shadowed balcony. "
            "Across the sprawling plaza, gray-haired Fedaykin drop their hands from their belts in stunned recognition: no pretender ever held his head at that exact imperial angle."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Encourage Assan Tariq to announce the Preacher's full desert title so the crowd cannot unhear the truth.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The boy's clear desert voice rings across the hushed flagstones, invoking the old names of Sietch Tabr until sobbing pilgrims sink down onto their knees across the square.",
                        "next": "b3_a11_e14",
                    },
                    {
                        "text": "Two temple bailiffs lunge out to gag the boy before the syllables finish, sparking an ugly scuffle on the middle landing that nearly topples the blind man backward.",
                        "next": "b3_a11_e15",
                    },
                    {
                        "text": "The Preacher gently presses Assan Tariq's shoulder silent, reminding him softly that naming Muad'Dib only resurrects the very idol he walked back out of the sand to destroy.",
                        "next": "b3_a11_e16",
                    },
                ],
            },
            {
                "text": "Signal the blind prophet to speak plainly as a mortal heretic without invoking Muad'Dib's cursed myth.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Refusing theatrical miracles, the Preacher speaks in clipped, dry Arrakeen cadence about water stolen by gardens and faith rotted into bureaucracy, cutting straight to Fremen conscience.",
                        "next": "b3_a11_e15",
                    },
                    {
                        "text": "Hungry for signs and wonders, half the off-world pilgrims jeer at his ragged austerity, emboldening Alia's saffron priests to close the semicircular steel cordon tighter around him.",
                        "next": "b3_a11_e16",
                    },
                    {
                        "text": "Even stripping every royal cadence from his speech fails to hide him; Stilgar's knuckles turn white around his staff because only Paul Atreides ever despised his own godhead so bitterly.",
                        "next": "b3_a11_e14",
                    },
                ],
            },
            {
                "text": "Urge Assan Tariq to guide the Preacher down into Stilgar's waiting ring before temple blades close.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The boy tugs urgently at the patched sleeve toward the shaded colonnade, winning a precious corridor of breathing room as veteran Fedaykin edge out to shelter them.",
                        "next": "b3_a11_e16",
                    },
                    {
                        "text": "The Preacher plants his worn sandals firmly on the hot stone and refuses to retreat a single pace, insisting this final debt to his sister must be paid in open noon.",
                        "next": "b3_a11_e14",
                    },
                    {
                        "text": "Touching his guide's frightened cheek, Paul murmurs that he already walked away from one terrible road nine years ago and will not flee the smaller death awaiting him here.",
                        "next": "b3_a11_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e07",
        "title": "The Baron's Whispered Warrant",
        "prose": (
            "Behind the gilt bronze rail of the upper gallery, Baron Vladimir Harkonnen's dead voice purrs hot inside Alia's skull, insisting that the eyeless beggar below carries Paul's cadence like a poisoned needle aimed straight at their shared throat. "
            "Alia's jeweled fingers clench around a scarlet signaling ribbon until her knuckles shine white. "
            "Twenty paces down the granite steps, two fanatical Qizarate acolytes watch her wrist intently, white crysknives already unlatched inside their wide saffron sleeves."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Have Alia drop the scarlet ribbon behind the parapet to countermand the waiting temple assassins.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia wrenches her arm downward against the Baron's howling fury, letting the scarlet silk flutter out of sight while the confused acolytes hesitate over their concealed hilts.",
                        "next": "b3_a11_e15",
                    },
                    {
                        "text": "A zealous priest-captain misinterprets the falling ribbon as a silent go-ahead and gestures his knife-bearers closer to the blind man's unguarded ribs.",
                        "next": "b3_a11_e16",
                    },
                    {
                        "text": "The Baron stops fighting her wrist and merely chuckles inside her chest, reminding her softly that once a fanatical church smells heresy, it no longer waits for its saint's permission.",
                        "next": "b3_a11_e09",
                    },
                ],
            },
            {
                "text": "Yield to the Baron's cold survival logic and let the ribbon hang visible over the sunlit stone.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The scarlet cloth catches the noon glare like fresh blood, locking the two Qizarate knife-men onto the Preacher's flank with single-minded religious precision.",
                        "next": "b3_a11_e16",
                    },
                    {
                        "text": "An alert veteran near the bottom step spots the scarlet signal against the bronze rail and bellows a warning that ripples through Stilgar's hidden troop like dry brushfire.",
                        "next": "b3_a11_e09",
                    },
                    {
                        "text": "Savoring the taste of Atreides fratricide through his granddaughter's veins, the Baron misses the cold silence descending over Alia's own inner guard—they know she is signing her own warrant.",
                        "next": "b3_a11_e15",
                    },
                ],
            },
            {
                "text": "Summon the Palace Guard openly to arrest the blind man alive and deny him a martyr's stairs.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Uniformed regulars push past the wild-eyed acolytes with padded shock-staves, aiming to drag the Preacher into quiet subterranean interrogation away from forty thousand volatile witnesses.",
                        "next": "b3_a11_e09",
                    },
                    {
                        "text": "Furious at seeing secular soldiers steal their holy vengeance, the Qizarate priests snarl back and crowd the landing tighter, turning the upper stairs into a snarling bottleneck.",
                        "next": "b3_a11_e15",
                    },
                    {
                        "text": "Inside the gallery, Javid's former lieutenants exchange calculating glances, realizing a live Preacher testifying in open court would expose every corrupt tithe they looted from the Regency.",
                        "next": "b3_a11_e16",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Flood Alia's nerve-paths with the buried memory of Paul's childhood tenderness at Sietch Tabr.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The vivid memory of Paul's hand steadying a small child against desert wind cracks the Baron's venomous grip, making Alia cry out aloud to halt the advancing priests.",
                        "next": "b3_a11_e15",
                    },
                    {
                        "text": "The Baron twists that fragile memory into searing abandonment—Paul walking blind into the sand and leaving a teenage girl to drown alone—igniting a fresh blaze of murderous rage.",
                        "next": "b3_a11_e16",
                    },
                    {
                        "text": "Hearing Alia's choked cry across the balcony, Jessica lowers her eyes in desolate clarity: the girl inside is still alive enough to watch her own hands commit the final sin.",
                        "next": "b3_a11_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e08",
        "title": "Shadow of the Sandtrout Runner",
        "prose": (
            "Beyond Arrakeen's eastern spice-dyke, a low blur of silver-pearl motion skims across green irrigation canals faster than an ornithopter diving on storm winds. "
            "Parapet spotters squint through oil-lenses in disbelief as nine-year-old Leto II clears six-meter qanat walls in effortless bounds, his human skin sealed beneath living, ciliated sandtrout. "
            "Every muscle sings with stolen desert fury while the ancient council inside his blood measures the shrinking heartbeats before his father speaks on the Temple steps."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Drive the sandtrout hide at blistering maximum velocity straight over the outer wall toward the plaza.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alkaline dust plumes explode behind your vaulting sandals as the living cilia absorb shock and fire tendons like coiled springs, carrying you inside Arrakeen's perimeter before bells can sound.",
                        "next": "b3_a11_e16",
                    },
                    {
                        "text": "A water-canal mist sprays across your lower calves mid-leap, sending sharp acid-fire rippling through the sandtrout skin and forcing a jarring stumble along the basalt coping.",
                        "next": "b3_a11_e09",
                    },
                    {
                        "text": "Vaulting past stunned Fremen irrigation tenders, you catch the terror in their wide eyes and accept the cost of Secher Nbiw: they will never again see an ordinary Atreides child.",
                        "next": "b3_a11_e10",
                    },
                ],
            },
            {
                "text": "Circle along the dry sun-baked roof-ridges to avoid open water ditches and conserve metabolic balance.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Skimming sun-scorched mudbrick terraces high above the damp gardens keeps the sandtrout membrane calm and responsive, bringing you cleanly above the Great Square's eastern gate.",
                        "next": "b3_a11_e09",
                    },
                    {
                        "text": "The longer dry detour costs crucial heartbeats as distant shouts erupt from the Temple steps, telling you the blind Preacher has already begun his fatal indictment.",
                        "next": "b3_a11_e10",
                    },
                    {
                        "text": "Looking down at green orchards choking the old dune-line, your living skin pulses with hot, alien revulsion—already the worm inside hungers to drink every canal back into dry sand.",
                        "next": "b3_a11_e16",
                    },
                ],
            },
            {
                "text": "Pause briefly on the smashed qanat sluice so Fremen scouts witness the living miracle before the storm breaks.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Word leaps across desert runners faster than ornithopter radio that Paul's lost son returns wearing Shai-Hulud's own skin, shaking loyalist morale along the entire city wall.",
                        "next": "b3_a11_e10",
                    },
                    {
                        "text": "Superstitious outpost guards cry out that a demon of the erg has risen and loose panicked lasgun sweeps that shear stone parapets dangerously close to your shadow.",
                        "next": "b3_a11_e16",
                    },
                    {
                        "text": "Seeing grown warriors drop prostrate in awe before a nine-year-old boy, you taste the same bitter poison Paul fled—except you mean to swallow it whole for three millennia.",
                        "next": "b3_a11_e09",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Fuse prana-bindu muscle timing with sandtrout cilia recoil to outpace sound across the open boulevard.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Bene Gesserit nerve-mastery locks seamlessly into pre-worm biology, turning every stride into a thirty-meter blur that leaves parapet spotters staring at empty shimmering dust.",
                        "next": "b3_a11_e16",
                    },
                    {
                        "text": "The monstrous kinetic velocity shreds ancient flagstones beneath your push-off, announcing your approach with rhythmic thunderclaps that warn Alia's inner door captains to drop the crossbars.",
                        "next": "b3_a11_e09",
                    },
                    {
                        "text": "At that inhuman speed, human faces along the avenue smear into slow, fragile clay, driving home the vast temporal gulf opening forever between you and every mortal ally.",
                        "next": "b3_a11_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e09",
        "title": "The Indictment of Abomination",
        "prose": (
            "\"Hear the desert's verdict, people of the bled: a living mind drowned by its dead ancestors is no saint, and the voice laughing behind those bronze doors reeks of Giedi Prime.\" "
            "—from The Final Sermon on the Steps, Qizarate Stenographic Roll. "
            "Without a single amplifier, the Preacher's voice rolls over forty thousand breathless pilgrims with the iron timbre of Sietch Tabr's old councils. "
            "Lifting one scarred finger toward the trembling woman on the balcony, he unmasks St. Alia before the Imperium as Abomination."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Echo the Preacher's charge from the Fremen ranks, naming the Baron Harkonnen who speaks through Alia.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The hated Harkonnen name strikes the plaza like an open desert storm, stripping away twelve years of gilded temple worship as veteran Naibs bare their blades in furious disgust.",
                        "next": "b3_a11_e17",
                    },
                    {
                        "text": "Shocked temple loyalists scream heresy and close ranks around the granite landing, drowning half the indictment under clashing bronze shields and frenzied Qizarate chants.",
                        "next": "b3_a11_e18",
                    },
                    {
                        "text": "Up on the gallery, Alia does not deny the name—her jaw drops in sudden helpless terror while the Baron's phantom rage flares visibly across her widened pupils.",
                        "next": "b3_a11_e19",
                    },
                ],
            },
            {
                "text": "Call upon the Sayyadinas and Bene Gesserit witnesses present to demand the sacred Trial of Possession.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Elderly Fremen Sayyadinas step forward clutching their water-rings in solemn assent, lending ancient desert law to the Preacher's words so no priest can dismiss them as mere sedition.",
                        "next": "b3_a11_e18",
                    },
                    {
                        "text": "Alia's high priests denounce the Bene Gesserit rite as foreign witchcraft, rallying confused city pilgrims to press dangerously close against the Preacher's thin shield of elders.",
                        "next": "b3_a11_e19",
                    },
                    {
                        "text": "Lady Jessica lowers her hood slowly beside the salt-arch, her silent corroboration sealing Alia's fate far more ruthlessly than any shouting revolutionary in the square.",
                        "next": "b3_a11_e17",
                    },
                ],
            },
            {
                "text": "Urge the crowd to look past Alia's downfall toward the deeper rot of Muad'Dib's entire imperial church.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A strange, chilling sobriety sweeps the front ranks as pilgrims hear the Preacher condemn not only his sister, but the very gold-plated cathedral they marched across stars to worship.",
                        "next": "b3_a11_e19",
                    },
                    {
                        "text": "Attacking the Qizarate faith itself outrages even anti-Alia zealots, fracturing the plaza into bitter pockets of shouting men while the assassins inch unobstructed up the stone steps.",
                        "next": "b3_a11_e17",
                    },
                    {
                        "text": "Watching forty thousand faces recoil from the truth they cannot bear, you understand why Paul chose blind heresy: no empire ever surrenders its favorite myth willingly.",
                        "next": "b3_a11_e18",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Project the shared ancestral shock of Abomination into the cadence so Alia's inner wall cracks aloud.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The resonant ancestral cadence strikes Alia's psyche like a bronze gong, tearing a jagged, two-voiced shriek from her throat that every horrified pilgrim on the steps hears clearly.",
                        "next": "b3_a11_e17",
                    },
                    {
                        "text": "Goaded into cornered panic, the Baron seizes Alia's lungs completely and roars down for immediate blood, propelling the waiting temple knife-men straight into a berserk lunge.",
                        "next": "b3_a11_e18",
                    },
                    {
                        "text": "In that raw psychic flash across the courtyard, the Preacher turns his sightless face toward your resonance and smiles faintly, recognizing at last that his son has arrived.",
                        "next": "b3_a11_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e10",
        "title": "Alia's Crimson Nod",
        "prose": (
            "Above the stunned roar of the plaza, a violent tremor runs through Alia's shoulders as Vladimir Harkonnen's frantic terror fuses completely with her own cornered pride. "
            "Every gilded banner snaps in hot noon wind while her eyes lock onto the blind man whose single word just shattered her Regency. "
            "Before Jessica can summon a syllable of Voice from the archway below, Alia dips her chin half an inch toward the waiting saffron priesthood—the ancient imperial kill-sign."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Shout the old Atreides battle-warning across the terrace to spoil the assassin's line of lunge.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The ringing Caladan warning snaps veteran heads around in unison, forcing the lunging acolyte to twist awkwardly around Assan Tariq even as steel flashes in the glare.",
                        "next": "b3_a11_e18",
                    },
                    {
                        "text": "The sudden roar of forty thousand panicked voices swallows your warning mid-air, leaving the blind prophet utterly unshielded on the top granite landing.",
                        "next": "b3_a11_e19",
                    },
                    {
                        "text": "Even hearing your shout, the Preacher deliberately relaxes his shoulders rather than sidestepping, proving to everyone with eyes trained in prana-bindu that he chose this blade.",
                        "next": "b3_a11_e20",
                    },
                ],
            },
            {
                "text": "Let Alia's public kill-sign burn into the memory of every Naib and envoy watching the balcony.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Not one Landsraad observer or Fremen Naib misses the unmistakable downward tilt of the Regent's chin, stripping Alia of every possible plea of innocence before the knife even falls.",
                        "next": "b3_a11_e19",
                    },
                    {
                        "text": "Allowing the signal to stand unchallenged costs blood on the steps and sends a wave of raw fury tearing through the square that nearly crushes innocent pilgrims underfoot.",
                        "next": "b3_a11_e20",
                    },
                    {
                        "text": "Standing frozen beneath the noon glare, you recognize the cold calculus of Secher Nbiw: a bloodless palace coup would have left Alia's myth alive, whereas public murder kills it forever.",
                        "next": "b3_a11_e18",
                    },
                ],
            },
            {
                "text": "Drive Farad'n's Salusan guards straight toward the balustrade stairs to seize Alia before she flees inside.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Disciplined gray cloaks slice cleanly across the outer colonnade, pinning Alia's personal bodyguards against the bronze doors before they can rally a countercharge.",
                        "next": "b3_a11_e20",
                    },
                    {
                        "text": "Qizarate halberdiers slam a portcullis gate down across the balcony stair, bruising Salusan shields and buying Alia precious minutes to retreat toward the Audience Hall.",
                        "next": "b3_a11_e18",
                    },
                    {
                        "text": "Watching Corrino troops climb Atreides steps to arrest Paul's sister, Jessica closes her eyes briefly at the dark irony completing forty years of imperial blood-feud.",
                        "next": "b3_a11_e19",
                    },
                ],
            },
            {
                "text": "[VOICE] Strike the lunging temple priest mid-stride with a shattering command of paralysis.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your razor-pitched harmonic locks the foremost priest's knees rigid on the granite edge, delaying the fatal rush long enough for the Preacher to finish his final warning aloud.",
                        "next": "b3_a11_e18",
                    },
                    {
                        "text": "A second fanatical acolyte deafened by desert spice-trance slips untouched past your vocal cone, driving forward with blazing eyes and white blade lifted high.",
                        "next": "b3_a11_e19",
                    },
                    {
                        "text": "Alia hears the Bene Gesserit Voice crack across her own plaza and laughs hysterically—a hollow Baron's laugh acknowledging that neither mother nor Sisterhood can hold back destiny now.",
                        "next": "b3_a11_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e11",
        "title": "A Priest's Blade in the Sun",
        "prose": (
            "Out of the kneeling front row surges a wild-eyed Qizarate acolyte screaming anathema, a milky crysknife whipping upward out of saffron linen straight toward the Preacher's unprotected ribs. "
            "There is no weirding sidestep, no raised forearm to turn the white tooth aside. "
            "Blind Paul Muad'Dib opens his thin, dust-scarred arms to the stroke with terrible quiet grace, receiving the poisoned iron squarely into his heart beneath the blazing noon sky."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Cut down the assassin before he can draw the crysknife back and preserve the Preacher's final breath.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's closest Fedaykin closes the gap in one fierce lunge, snapping the fanatic's wrist and catching the blind prophet gently before his skull strikes hot granite.",
                        "next": "b3_a11_e19",
                    },
                    {
                        "text": "Three temple guards pile into the melee shrieking for blood, trampling saffron banners across the landing while red mist sprays over stunned kneeling women below.",
                        "next": "b3_a11_e20",
                    },
                    {
                        "text": "Holding the dying man's frail weight, the Fremen elders discover a smooth, unscarred ring-mark on his thumb—confirming beyond all doubt whose heart their church just pierced.",
                        "next": "b3_a11_e21",
                    },
                ],
            },
            {
                "text": "Take the assassin alive in iron grip so the court witnesses him confess Alia's whispered order.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Two Salusan veterans twist the fanatic's blade free and clamp his jaw open before he can bite a poison tooth, dragging him trembling before the screaming crowd.",
                        "next": "b3_a11_e20",
                    },
                    {
                        "text": "Enraged Fremen pilgrims tear the prisoner straight out of the guards' hold, roaring desert blood-vengeance until neither confession nor priest remains whole on the stairs.",
                        "next": "b3_a11_e21",
                    },
                    {
                        "text": "Even pinioned beneath iron boots, the young priest beams in demented ecstasy, believing he defended Muad'Dib's holy temple by driving a knife straight through Muad'Dib himself.",
                        "next": "b3_a11_e19",
                    },
                ],
            },
            {
                "text": "Shield young Assan Tariq from the splashing steel and guide his hands to catch his fallen master.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your arm sweeps the weeping boy clear of swinging spears so Assan Tariq can cradle the Preacher's white-streaked head in the shelter of his dust-stained cloak.",
                        "next": "b3_a11_e21",
                    },
                    {
                        "text": "A stray temple stave clips your shoulder as the panic surges upward, leaving you braced awkwardly over both boy and dying prophet amid shouting steel.",
                        "next": "b3_a11_e19",
                    },
                    {
                        "text": "Looking up through scalding tears, Assan Tariq cries out the sacred name Paul forbade him to utter in life, turning a dusty beggar's murder into an earthquake across Arrakis.",
                        "next": "b3_a11_e20",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Interpose a blurred prana-bindu deflection to turn the heart-thrust just enough for Paul's parting word.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Moving faster than the blinking plaza can follow, you nudge the fanatic's elbow half an inch—not enough to cheat Paul's chosen end, yet buying three lucid breaths for his blessing.",
                        "next": "b3_a11_e19",
                    },
                    {
                        "text": "The deflected crysknife still shears deeply through ribs and lung, spraying crimson across your pearlescent wrist while the priest collapses beneath Stilgar's descending hilt.",
                        "next": "b3_a11_e20",
                    },
                    {
                        "text": "Even as his blood cools across your living sandtrout skin, Paul's blind face turns straight toward your breath with quiet sorrow, knowing his son's terrible burden begins at this heartbeat.",
                        "next": "b3_a11_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e12",
        "title": "The Last Sigh of Muad'Dib",
        "prose": (
            "\"They slew him upon the granite altar erected in his own name, and in that final irony the desert laughed last.\" "
            "—from Elegy for the Eyeless Prophet, Princess Irulan's Secret Chronicle. "
            "Dark blood spreads slowly through patched grey stillsuit cloth as Assan Tariq cradles the fallen Preacher across the sun-baked landing, sobbing to forty thousand horrified witnesses that they have killed Muad'Dib. "
            "Through whitening lips, Paul whispers one last quiet phrase into the roaring noon before his narrow chest settles forever."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Honor the fallen Emperor with the ancient Fremen water-rite right there upon the bloody stairs.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar and forty veterans kneel with bare heads and weep real moisture onto the granite, reclaiming Usul of Sietch Tabr from the bloated gilded godhead of the Qizarate.",
                        "next": "b3_a11_e20",
                    },
                    {
                        "text": "Panicked temple officers see the weeping Naibs as an omen of imminent slaughter and scream for archers on the high roof to clear the upper terrace immediately.",
                        "next": "b3_a11_e21",
                    },
                    {
                        "text": "Watching Fremen give precious water to the man who brought rain clouds to Dune, Jessica wonders bitterly whether anyone in this square truly understands what just died.",
                        "next": "b3_a11_e22",
                    },
                ],
            },
            {
                "text": "Draw Jessica close to hear Paul's dying words confirming that Leto now carries Secher Nbiw alone.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica catches her son's fading whisper through the clashing clamor—not curse, not command, only solemn warning to watch the nine-year-old boy striding across the dust.",
                        "next": "b3_a11_e21",
                    },
                    {
                        "text": "The surging mob nearly wrenches Jessica backward from the steps, forcing Farad'n's shieldmen to lock elbows around her gray cloak until the wave rolls past.",
                        "next": "b3_a11_e22",
                    },
                    {
                        "text": "For the first time since Caladan, Reverend Mother Jessica feels her prana-bindu discipline tremble, horrified that Paul died relieved to hand a darker crown to his child.",
                        "next": "b3_a11_e20",
                    },
                ],
            },
            {
                "text": "Raise the Preacher's carved desert staff above the grieving multitude and point straight at the closing doors.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The worn creosote staff becomes a lightning rod for ten years of stifled desert rage, turning weeping grief into an unstoppable tide surging upward toward the bronze valves.",
                        "next": "b3_a11_e22",
                    },
                    {
                        "text": "Temple defenders answer the rallying gesture with screaming brass horns, slamming the immense iron crossbars home before the foremost vanguard reaches the threshold.",
                        "next": "b3_a11_e20",
                    },
                    {
                        "text": "Stilgar watches the furious mob storm upward behind a dead prophet's stick and feels an icy dread: once again, Atreides grief is lighting fires no mortal hand can easily quench.",
                        "next": "b3_a11_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e13",
        "title": "Tide of Fury on the Granite Stairs",
        "prose": (
            "The Great Square detonates as grizzled desert Naibs rip off saffron temple tassels and hurl themselves against the upper phalanx, roaring the ancient war-cries of Sietch Tabr and Red Wall. "
            "Naib Stilgar locks a living wall of Fedaykin around the Preacher's fallen body to keep trampling feet from defiling Muad'Dib's blood. "
            "Above them, white-faced Qizarate captains haul wildly on braided chains, groaning the titanic ten-meter bronze doors shut to seal Alia's terrified court inside the Keep."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Form a wedge of veteran Fedaykin behind Stilgar to drive the Qizarate guards off the top landing.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Old desert fighters move with synchronized sietch brutality, snapping ceremonial spear-shafts and clearing the upper granite ledge before temple crossbowmen can reload from the battlements.",
                        "next": "b3_a11_e21",
                    },
                    {
                        "text": "Fanatical city priests lock brass bucklers across the threshold and rain scalding oil jars down the steps, blistering front-rank sleeves and halting the charge short of the bronze leaves.",
                        "next": "b3_a11_e22",
                    },
                    {
                        "text": "Watching Fremen spill Fremen blood over a stone cathedral while Alia hides behind bronze, Stilgar spits dryly and curses the day his people traded sandworms for marble stairs.",
                        "next": "b3_a11_e23",
                    },
                ],
            },
            {
                "text": "Command the rebel troops to spare surrendering acolytes and funnel the crowd clear of the bronze threshold.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Frightened young novices cast down their staves and kneel in relief as disciplined veterans shepherd weeping pilgrims back toward the shaded colonnades without further slaughter.",
                        "next": "b3_a11_e22",
                    },
                    {
                        "text": "Hardline officers inside the archway mistake mercy for hesitation, jamming thick plasteel drop-bars into the stone sockets so no battering ram in Arrakeen can budge the portal.",
                        "next": "b3_a11_e23",
                    },
                    {
                        "text": "Clearing the stone apron leaves an eerie, sunlit empty stage directly before the sealed doors—as though the plaza itself sensed who was about to land there.",
                        "next": "b3_a11_e21",
                    },
                ],
            },
            {
                "text": "Send scouts up the flanking bell-towers to sever the windlass counterweights and watch Alia's inner roof.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nimble climbers scale the sandstone ribs and slice the hemp guide-ropes clean, preventing the tower garrison from dropping iron nets onto the chaotic crowd below.",
                        "next": "b3_a11_e23",
                    },
                    {
                        "text": "Roof sentries catch the climbers halfway up the carved guttering, trading swift blade strikes along the sunlit cornices while bronze dust rains onto the shouting plaza.",
                        "next": "b3_a11_e21",
                    },
                    {
                        "text": "From the high belfry your scouts sight neither ornithopters nor legion reinforcements—only a single silver-sheathed child bounding straight over Arrakeen's gardens like a sand-devil.",
                        "next": "b3_a11_e22",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Sound the three-note maker-call on desert horns to silence the riot and announce Shai-Hulud's heir.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The resonant bass thrum of the deep erg cuts clean through screaming steel, freezing forty thousand souls in primal desert awe as every gaze snaps toward the eastern wall.",
                        "next": "b3_a11_e21",
                    },
                    {
                        "text": "Off-world pilgrims panic at the unearthly horn blast, trampling backward toward the water fountains and threatening to crush Stilgar's thin defensive cordon around the dead prophet.",
                        "next": "b3_a11_e22",
                    },
                    {
                        "text": "Even behind ten meters of cast bronze, Alia hears the deep-desert summoning note echo through her bones and clutches her ears as Vladimir Harkonnen curses the worms of Arrakis.",
                        "next": "b3_a11_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e14",
        "title": "The Boy Who Outruns Lasfire",
        "prose": (
            "Across the boiling plaza, screaming rioters suddenly stumble backward in superstitious hush as a lean nine-year-old form sheathed in shimmering pearl-gray membrane vaults thirty meters over the outer barricade in a single impossible arc. "
            "Startled temple guards empty maula pistols point-blank only to watch flattened lead discs ping harmlessly from Leto's chest. "
            "When a fanatical captain slashes downward with a milky crysknife, the sacred tooth snaps cleanly against the boy's living sandtrout forearm."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Walk calmly through the hail of maula darts without raising a hand so terror dissolves all resistance.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Unblinking silver-blue eyes and impervious pearlescent skin break the temple line faster than artillery; veteran soldiers drop their weapons and sink trembling onto the blood-flecked granite.",
                        "next": "b3_a11_e22",
                    },
                    {
                        "text": "A desperate sergeant levels an illegal compact lasgun from the upper portico, forcing you to weave sideways as molten stone spatters hot across the crowded stairs.",
                        "next": "b3_a11_e23",
                    },
                    {
                        "text": "Feeling lead bounce dull and cold off the ciliated hide, you notice how terrifyingly easy it has become to view armed men not as enemies, but as brittle insects.",
                        "next": "b3_a11_e24",
                    },
                ],
            },
            {
                "text": "Disarm the charging temple captain gently with bare palms to prove you bring judgment rather than massacre.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Catching the man's bruised wrist and setting him down unharmed beside the broken crysknife wins stunned reverence from Fremen elders who expected blind Atreides slaughter.",
                        "next": "b3_a11_e23",
                    },
                    {
                        "text": "Even tempered to a fraction of your strength, the casual shove sends the armored captain skidding ten paces across the flagstones, gasping in terrified disbelief.",
                        "next": "b3_a11_e24",
                    },
                    {
                        "text": "Kneeling beside the shattered worm-tooth, the dazed officer whispers that a boy who breaks Shai-Hulud's blade with bare skin has already crossed beyond human law.",
                        "next": "b3_a11_e22",
                    },
                ],
            },
            {
                "text": "Pause briefly beside your father's cooling body to close his sightless lids before ascending the stairs.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sandtrout-sheathed palm brushes Paul's dust-gray brow with devastating mortal tenderness, reminding Stilgar and Jessica that a grieving Atreides son still breathes beneath the alien shell.",
                        "next": "b3_a11_e24",
                    },
                    {
                        "text": "Behind the high stained lancets, Alia uses those quiet seconds of mourning to screech orders down the nave, stacking iron beams behind the already barred bronze valves.",
                        "next": "b3_a11_e22",
                    },
                    {
                        "text": "Touching your father's cooling stillsuit, you realize no tear can escape the sealed cilia across your cheeks—already your body hoards every drop of water like a living maker.",
                        "next": "b3_a11_e23",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Accelerate across the remaining stairs in a blinding burst that disarms every outer spearman mid-breath.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A silver streak whips along the granite landing and twelve ceremonial pikes clatter broken onto the stones before the startled guards can finish drawing a single startled breath.",
                        "next": "b3_a11_e22",
                    },
                    {
                        "text": "The sudden sonic snap shatters clay lamps along the portico and sends frightened pilgrims tumbling down the lower risers in a tangle of saffron robes.",
                        "next": "b3_a11_e23",
                    },
                    {
                        "text": "Watching a nine-year-old outstrip the highest Bene Gesserit prana-bindu reflexes ever recorded, Jessica grips Farad'n's arm until her nails dig through Salusan wool.",
                        "next": "b3_a11_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e15",
        "title": "Hands Upon the Living Bronze",
        "prose": (
            "Bare feet planted squarely on the blood-flecked top stair, Leto II stands alone before the sealed bronze doors of Alia's Temple—four tons of cast alloy braced from within by plasteel crossbars and granite sockets. "
            "Every whisper dies across the forty-thousand-strong square as the boy presses small, pearlescent palms flat against the ornate reliefs of Muad'Dib's hawk. "
            "Living sandtrout cilia sink tightly into the metal grain while ancestral muscle-memory coils down his spine, and the massive bronze begins to groan with a wet, tearing shriek."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_harkonnen",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Sink your sandtrout grip deep into the central bronze seam and wrench the plasteel bars inward.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cast metal buckles like warm wax beneath your tightening fingers as thick iron bolts shear one by one with pistol-cracks that echo across every rooftop in Arrakeen.",
                        "next": "b3_a11_e23",
                    },
                    {
                        "text": "Jagged bronze splinters rasp fiercely against the ciliated membrane, drawing a thin hiss of blue spice-scented vapor before the symbiote seals the shallow abrasion shut.",
                        "next": "b3_a11_e24",
                    },
                    {
                        "text": "Behind the warping valves, Baron Harkonnen's phantom voice shrieks in sudden primal panic inside Alia's skull, recognizing a physical monster no poison needle or assassin can touch.",
                        "next": "b3_a11_e17",
                    },
                ],
            },
            {
                "text": "Address Alia through the groaning metal in Paul's calm cadence, offering one last chance to unbar the gates.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your resonant summons vibrates through four tons of bronze like a struck bell, making inner guards drop their poles even while Alia screams hysterically for them to hold the crossbar.",
                        "next": "b3_a11_e24",
                    },
                    {
                        "text": "Only shrill, Baron-tinted laughter answers from inside the vault, mocking your nine-year-old silhouette before the screaming hinge-pins finally snap under your sustained lean.",
                        "next": "b3_a11_e17",
                    },
                    {
                        "text": "Offering mercy you already know she will refuse binds the listening Fremen elders to your side; none can claim the Worm-Child broke Alia's threshold without desert law.",
                        "next": "b3_a11_e23",
                    },
                ],
            },
            {
                "text": "Brace against the carved granite jambs to lever the left valve clean out of its floor-pivot.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Granite dust cascades from the fractured architrave as the lower pivot tears free in a screech of tortured stone, opening a blinding wedge of noon light into the dim nave.",
                        "next": "b3_a11_e17",
                    },
                    {
                        "text": "A loosened lintel block plunges two meters past your shoulder, smashing into powdery shards across the stairs and forcing Stilgar's advancing vanguard to shield their eyes.",
                        "next": "b3_a11_e23",
                    },
                    {
                        "text": "Breaking stone erected in Muad'Dib's honor feels strangely clean to your desert-born instincts: only living sand endures on Arrakis, never monuments forged by frightened priests.",
                        "next": "b3_a11_e24",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Channel the deep harmonic pulse of Shai-Hulud's burrowing rings straight through the sandtrout hide.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Every ciliated cell along your arms locks into one rhythmic desert wave; the four-ton alloy resonates until weld-lines split down the middle like sun-cracked clay.",
                        "next": "b3_a11_e23",
                    },
                    {
                        "text": "The seismic vibration shakes loose decorative incense lamps throughout the nave, showering hot embers across fleeing courtiers and blinding the rear guard in gray smoke.",
                        "next": "b3_a11_e24",
                    },
                    {
                        "text": "Stilgar drops one knee onto the vibrating granite step, whispering the desert prayer for a passing grandfather worm as he realizes Paul's son is no longer wholly human.",
                        "next": "b3_a11_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e16",
        "title": "Shattering the Temple Portal",
        "prose": (
            "\"No siege engine struck the Keep of Alia; a nine-year-old child laid bare hands upon four tons of bronze and threw them inward like dry palm fronds.\" "
            "—from Testimony of the Door-Breakers, Rakian Oral Archives. "
            "With a thunderclap that fractures stained plaz lancets fifty meters above, Leto II rips both massive valves clean from their iron gudgeons and hurls them skidding across the polished marble floor. "
            "Sunlit dust billows through the ruined archway as inner temple guards cast away their spears, staring in primal dread at a desert legend walking into the court."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Step through the drifting bronze dust alone and forbid Stilgar's warriors to cross the threshold behind you.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your raised hand halts four hundred furious Fedaykin at the sunlit lintel, ensuring that what unfolds inside the Audience Hall remains an Atreides reckoning rather than a mob butcher's pit.",
                        "next": "b3_a11_e24",
                    },
                    {
                        "text": "Leaving your Fremen escort at the broken doorway emboldens Alia's loyalist palace retainers along the side galleries to draw concealed stunners behind crimson drapes.",
                        "next": "b3_a11_e17",
                    },
                    {
                        "text": "Walking solo across the torn bronze leaves, you hear forty thousand pilgrims fall dead silent outside—the exact hushed awe that will calcify into three thousand years of tyranny.",
                        "next": "b3_a11_e18",
                    },
                ],
            },
            {
                "text": "Beckon Lady Jessica and Stilgar straight inside behind you as living witnesses of desert and Sisterhood law.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica and Stilgar flank your pearlescent silhouette through the jagged doorway, binding Bene Gesserit judgment and Fremen custom around the trembling court before Alia can weave another lie.",
                        "next": "b3_a11_e17",
                    },
                    {
                        "text": "Alia's inner priests hiss that foreign witches and rebel Naibs are desecrating Muad'Dib's sanctum, stiffening the trembling circle of fanatics clustered beneath the golden dais.",
                        "next": "b3_a11_e18",
                    },
                    {
                        "text": "Stepping over twisted alloy that no human muscles could have bent, Jessica studies her grandson's serene profile with deeper dread than she feels even for her possessed daughter.",
                        "next": "b3_a11_e24",
                    },
                ],
            },
            {
                "text": "Kick the fractured hawk-medallion across the flagstones toward Alia's throne to break her religious spell.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The torn bronze hawk skids with a deafening shriek right up to the crimson stairs of the regency seat, shattering the Qizarate aura of divine invincibility in one ringing gesture.",
                        "next": "b3_a11_e18",
                    },
                    {
                        "text": "The violent clatter startles Ghanima's locked trance on the betrothal bench, making her fingers dart sharply beneath her robe toward the concealed crysknife aimed at Farad'n.",
                        "next": "b3_a11_e24",
                    },
                    {
                        "text": "Every guild factor and Landsraad envoy lining the marble walls immediately begins revising secret dispatches: the old Atreides Regency is dead, and a terrifying new sovereign stands in the dust.",
                        "next": "b3_a11_e17",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Vault through the falling dust cloud and land silently at the center of the marble nave.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your bare feet touch polished stone without a sound while bronze debris still echoes behind you, freezing every armed hand across the vast hall in helpless, mesmerized stillness.",
                        "next": "b3_a11_e24",
                    },
                    {
                        "text": "Two jumpy temple guards fire needle-darts blindly into the swirling plaster cloud before dropping their weapons, grazing a marble pillar dangerously close to Irulan's shoulder.",
                        "next": "b3_a11_e17",
                    },
                    {
                        "text": "Farad'n watches that impossible, weightless landing from the betrothal bench and exhales slowly—every prana-bindu lesson Jessica taught him confirms he is looking at the next Emperor.",
                        "next": "b3_a11_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e17",
        "title": "Stride Through the Ruined Nave",
        "prose": (
            "A suffocating hush settles over the Great Audience Hall, broken only by the dry, pearlescent rustle of living sandtrout cilia adjusting across Leto's shoulders as he walks steadily over splintered bronze. "
            "Courtiers press backward against carved pillars while Prince Farad'n rises sharply beside the betrothal bench, disciplined fingers hovering inches from his ceremonial dirk. "
            "Near the shattered archway, Lady Jessica whispers a silent Bene Gesserit litany against fear, unable to tear her eyes from the unearthly aura radiating off her nine-year-old grandson."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Keep your eyes locked past Farad'n and Alia straight toward your motionless twin on the crimson bench.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ignoring drawn daggers and royal titles completely centers the entire chamber upon the silent bond between twins, letting Farad'n lower his guard and clear your direct path.",
                        "next": "b3_a12_e01",
                    },
                    {
                        "text": "Refusing to acknowledge Alia's throne first drives the Baron inside her into a spitting frenzy, prompting her to hiss orders at her last two bodyguards along the dais stairs.",
                        "next": "b3_a12_e02",
                    },
                    {
                        "text": "Irulan tracks your unwavering gaze and murmurs beneath her breath to Jessica: whatever inhuman skin encases the boy, the one mortal anchor holding him sane sits on that bench.",
                        "next": "b3_a12_e03",
                    },
                ],
            },
            {
                "text": "Acknowledge Farad'n Corrino calmly by the secret desert name Harq al-Ada before the stunned court.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n stiffens in shock at hearing his private chronicle-name spoken aloud by a living legend, then inclines his head cleanly in quiet recognition of a higher political game.",
                        "next": "b3_a12_e02",
                    },
                    {
                        "text": "Veteran Fremen lining the ruined doorway bristle sharply at hearing an Atreides heir bestow an honored desert name upon a Corrino prince standing beside Ghanima.",
                        "next": "b3_a12_e03",
                    },
                    {
                        "text": "Lady Jessica narrows her eyes as she realizes her grandson already sees past today's coup to the scribe, consort, and genetic bridge Farad'n will become for millennia.",
                        "next": "b3_a12_e01",
                    },
                ],
            },
            {
                "text": "Speak gently to Lady Jessica in Caladan dialect to reassure her that Abomination did not claim you.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The warm coastal cadence of Duke Leto's homeland brings sudden moisture to Jessica's eyes, verifying through subtle micro-tremors that a sovereign self governs the ancestral choir within you.",
                        "next": "b3_a12_e03",
                    },
                    {
                        "text": "Alia hears the intimate family tongue from the dais and screeches that mother and grandson conspired in Jacurutu to rob her of Paul's throne.",
                        "next": "b3_a12_e01",
                    },
                    {
                        "text": "Even comforted by your intact sanity, Jessica catches the faint, papery hiss of sandtrout scales breathing along your neck and knows sanity alone will not keep you human.",
                        "next": "b3_a12_e02",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Reveal a deliberate ripple of living cilia across your knuckles so every armed courtier drops steel.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The fluid silver shimmer shifts beneath overhead glowglobes like desert water over armored cartilage, draining all appetite for suicide from Alia's remaining palace blades.",
                        "next": "b3_a12_e01",
                    },
                    {
                        "text": "Terrified courtiers surge backward into ornate marble plinths, toppling perfume braziers and filling the far colonnade with choking clouds of spilled spice-oil smoke.",
                        "next": "b3_a12_e02",
                    },
                    {
                        "text": "Only Farad'n does not flinch backward from the inhuman display, earning your quiet respect—and sealing his fate inside the Golden Path's long breeding ledger.",
                        "next": "b3_a12_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e18",
        "title": "The Sleeper on the Crimson Bench",
        "prose": (
            "Three paces from the gilded betrothal bench, Leto halts before his twin sister. "
            "Ghanima gazes straight through his shimmering figure with dry, remote eyes, sealed inside the iron self-hypnosis she imposed after the Laza tiger ambush so Alia's psychic probes could read only unfeigned grief. "
            "Beneath the crimson silk folded across her lap, her small knuckles gleam bone-white around the hilt of a concealed crysknife meant to open Farad'n's throat before midnight."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Step smoothly between Ghanima and Farad'n before speaking so her reflex blade cannot strike blind.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Interposing your armored frame cleanly masks Farad'n's throat from Ghanima's locked reflex arc, giving Irulan space to ease back as tension knots tight around the bench.",
                        "next": "b3_a12_e02",
                    },
                    {
                        "text": "Your sudden shadow across her field of vision triggers a sharp feral hiss from Ghanima's hypnotized mind, pulling two inches of milky blade clear of crimson silk.",
                        "next": "b3_a12_e03",
                    },
                    {
                        "text": "Farad'n catches the dull gleam of hidden worm-tooth meant for his neck and swallows hard, realizing how narrowly your shattered bronze doors just preserved his life.",
                        "next": "b3_a12_e04",
                    },
                ],
            },
            {
                "text": "Ask Princess Irulan to describe the desert mourning-rite aloud to soften the outer wall of the trance.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's gentle, familiar tutor's cadence lowers Ghanima's spiked adrenaline just enough to keep the sleeper from lashing out violently when the key-phrase finally strikes.",
                        "next": "b3_a12_e03",
                    },
                    {
                        "text": "Alia interrupts from the high throne with a venomous taunt mocking Irulan's barren loyalty, rattling the delicate vocal bridge before Ghanima's shoulders can unclench.",
                        "next": "b3_a12_e04",
                    },
                    {
                        "text": "Watching Irulan risk her own safety beside an armed, hypnotized twin, you silently acknowledge how completely the former conspirator became the twins' fiercest shield.",
                        "next": "b3_a12_e02",
                    },
                ],
            },
            {
                "text": "Kneel down to eye level with Ghanima so she first confronts her brother rather than an armored god.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dropping onto one knee strips away imperial theatrics and brings your nine-year-old face directly opposite hers, stirring a faint, bewildered flicker behind her glazed lashes.",
                        "next": "b3_a12_e04",
                    },
                    {
                        "text": "Kneeling exposes your back toward Alia's dais for three breathless heartbeats, emboldening the possessed Regent to slide a slender poisoned stiletto out of her sash.",
                        "next": "b3_a12_e02",
                    },
                    {
                        "text": "Even crouching humbly at her height, the cool pearlescent membrane shrouding your collar prevents your sister's fingers from recognizing familiar human warmth without the key.",
                        "next": "b3_a12_e03",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Trace the exact hypnotic knot you both wove before the tigers so waking leaves zero psychic scar.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Recalling every syllable of the shared sietch conditioning down to heartbeat rhythm lets you align the exact release frequency before uttering the trigger, preventing cognitive shatter.",
                        "next": "b3_a12_e02",
                    },
                    {
                        "text": "Touching the edge of her grief-lock floods your own senses with the raw agony Ghanima endured believing you torn apart in the sand, staggering your breath for one heavy moment.",
                        "next": "b3_a12_e03",
                    },
                    {
                        "text": "Jessica senses the invisible twin harmonics threading the quiet space between both children and shivers—neither Sisterhood nor Emperor ever forged an intimacy this impenetrable.",
                        "next": "b3_a12_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e19",
        "title": "Whispering 'Secher Nbiw'",
        "prose": (
            "\"Two words from a dead tongue unlocked the twin who saved my humanity while I surrendered mine to the sand.\" "
            "—from The Stolen Journals of Leto II, Dar-es-Balat Cache. "
            "While Alia shrieks from the high throne for her dwindling guard to strike the demon down, Leto ignores every drawn blade and leans an arm's length from his motionless sister. "
            "Dropping his voice into the hushed nursery cadence of Sietch Tabr, he speaks two ancient syllables straight through the glass wall of her mind: 'Secher Nbiw.'"
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Speak 'Secher Nbiw' softly for Ghanima's ears alone so the Golden Path remains an Atreides twin pact.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The whispered ancient words strike Ghanima's hypnotic barrier like a diamond stylus on thin crystal; her pupils flare wide as nine years of suppressed twin stratagems roar back alive.",
                        "next": "b3_a12_e03",
                    },
                    {
                        "text": "Because the court hears only an indistinct murmur before Ghanima gasps upright, superstitious nobles whisper wildly that the Worm-Child just cast a forbidden Fremen possession spell.",
                        "next": "b3_a12_e04",
                    },
                    {
                        "text": "Only Jessica's Bene Gesserit hearing catches the archaic Egyptian phonemes for the Golden Path, draining every drop of color from her face as she grasps what her grandson chose.",
                        "next": "b3_a12_e05",
                    },
                ],
            },
            {
                "text": "Proclaim 'Secher Nbiw' loud enough for Alia, Jessica, and the entire vaulted court to bear witness.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The archaic syllables boom against marble domes, shattering Ghanima's trance in a breathless instant while forcing Alia backward on the throne as ancient memory translates the dread phrase.",
                        "next": "b3_a12_e04",
                    },
                    {
                        "text": "Alia screams back that the Golden Path is a tyrant's curse Paul himself refused, hurling a gilded goblet spinning down the crimson stairs toward your shoulder.",
                        "next": "b3_a12_e05",
                    },
                    {
                        "text": "Hearing the words ring aloud across the hall, Stilgar grips his staff tighter—the desert has always known what a golden road demands from the tribes who pave it.",
                        "next": "b3_a12_e03",
                    },
                ],
            },
            {
                "text": "Pair 'Secher Nbiw' with the desert water-bond oath so Ghanima wakes knowing she may remain wholly mortal.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima breaks out of hypnosis in a shuddering sob of relief and sorrow, understanding instantly that you took the living sandtrout skin alone so she could still bear mortal children.",
                        "next": "b3_a12_e05",
                    },
                    {
                        "text": "Her sudden fierce embrace presses warm human tears against your sealed pearlescent collar, making the alien cilia twitch sharply in stinging chemical shock against moisture.",
                        "next": "b3_a12_e03",
                    },
                    {
                        "text": "Standing beside the bench, Farad'n watches the sister weep over her brother's inhuman sacrifice and understands why no throne in the universe can ever break this pair.",
                        "next": "b3_a12_e04",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Anchor 'Secher Nbiw' inside Harum's ancient Pharaoh-register so both memory and purpose snap clear.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Four thousand years of sovereign memory chime cleanly inside two syllables; Ghanima wakes instantly lucid, sheathing her hidden knife and taking her battle-stance beside you without a wasted breath.",
                        "next": "b3_a12_e03",
                    },
                    {
                        "text": "The sheer pharaonic weight behind the key-phrase shakes the other pre-born in the chamber, causing Alia to drop to one knee as her own ancestral throng howls in discordant terror.",
                        "next": "b3_a12_e04",
                    },
                    {
                        "text": "Even woken completely whole, Ghanima glances once at the ancient merciless poise behind your boyish brow and whispers softly that part of Leto already belongs to the deep desert.",
                        "next": "b3_a12_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e20",
        "title": "Ghanima's Flood of Returned Memory",
        "prose": (
            "Ghanima draws a ragged, shuddering breath as the false mourning dissolves in a blinding cascade of dune-stars, dry spice wind, and the whispered fire-pact she swore with Leto before the Laza ambush. "
            "Her fingers slide cleanly off the hidden crysknife inside her sleeve to clutch Farad'n's startled forearm for balance while hot tears track through court powder down her cheeks. "
            "She looks from her brother's blazing, too-clear eyes down to the pale pearlescent hide breathing over his wrists, recognizing at once the victory and its terrible lifelong cost."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Let Ghanima claim the public voice first to announce Farad'n's truce and dismantle Wensicia's war plots.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Wiping tears clean with fierce desert composure, Ghanima turns to the court and speaks with imperial clarity, stripping Alia's pretext of Corrino betrayal before every Landsraad envoy.",
                        "next": "b3_a12_e04",
                    },
                    {
                        "text": "Shocked temple courtiers recoil as the supposed grieving bride suddenly speaks like a battle-hardened Empress, while Alia hisses from the dais that both twins are monstrous freaks.",
                        "next": "b3_a12_e05",
                    },
                    {
                        "text": "Holding Ghanima's steadying grip, Farad'n realizes he is not marrying a malleable pawn—he is stepping willingly into the shadow of an Atreides dynasty rebuilt for millennia.",
                        "next": "b3_a12_e06",
                    },
                ],
            },
            {
                "text": "Keep Ghanima close at your shoulder while warning her silently of Alia's gathering weirding leap.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Twin instincts lock seamlessly back into place after weeks apart; Ghanima pivots half a pace left to pull Irulan and Farad'n clear of the line of Alia's poised spring.",
                        "next": "b3_a12_e05",
                    },
                    {
                        "text": "Seeing both Atreides heirs united in open defiance pushes Vladimir Harkonnen past all calculation inside Alia's mind, driving her straight off the dais with bared steel.",
                        "next": "b3_a12_e06",
                    },
                    {
                        "text": "Standing hip-to-hip with your twin for the last time as near-equals in height, you savor the brief human warmth you will remember through three thousand solitary years.",
                        "next": "b3_a12_e04",
                    },
                ],
            },
            {
                "text": "Allow Ghanima to speak privately with Jessica first so grandmother and granddaughter mend the desert rift.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima steps swiftly to Jessica's side and whispers the truth of Harum's inner council, softening the Reverend Mother's terror that both grandchildren succumbed to Abomination.",
                        "next": "b3_a12_e06",
                    },
                    {
                        "text": "The brief distraction on the floor gives Alia's dying faction room to regroup along the velvet stairways, forcing Stilgar's Fedaykin to raise their crysknives once more.",
                        "next": "b3_a12_e04",
                    },
                    {
                        "text": "Embracing Ghanima tightly, Jessica glances past the girl's dark hair straight at Leto's pearlescent throat and recognizes which twin escaped the desert—and which twin became it.",
                        "next": "b3_a12_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e21",
        "title": "Alia's Desperate Weirding Strike",
        "prose": (
            "With a jagged snarl that whips horribly between a terrified young woman's soprano and Baron Harkonnen's wet, mocking baritone, St. Alia vaults clean off the crimson regency dais. "
            "A thin emerald-tipped stiletto flashes toward the unarmored crease beneath Leto's chin in a master Bene Gesserit prana-bindu lunge fast enough to slay any Swordmaster of Ginaz. "
            "Yet Leto's pearlescent hand snaps upward ahead of human nerve impulse, clamping Alia's blade-wrist mid-air like closing cast iron."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Hold Alia's trapped wrist utterly motionless without breaking bone, forcing the Baron to confront superior strength.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia strains with every fiber of Bene Gesserit muscle control yet cannot budge your arm a millimeter; the emerald stiletto trembles harmlessly and clatters down onto the flagstones.",
                        "next": "b3_a12_e05",
                    },
                    {
                        "text": "Driven frantic by sheer helplessness, Alia whips her free knee upward in a dirty Harkonnen street-blow that bruises nothing but leaves her shrieking curses across the horrified court.",
                        "next": "b3_a12_e06",
                    },
                    {
                        "text": "Feeling the fragile human bird-bones quiver inside your living armor, you realize how effortlessly you could crush her—and how fiercely you must guard against ever relishing that power.",
                        "next": "b3_a12_e07",
                    },
                ],
            },
            {
                "text": "Hurl Alia cleanly back onto the velvet dais steps so the court witnesses her total physical defeat.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A flick of your sandtrout shoulder sends St. Alia skidding backward up three marble risers in a spray of scattered rings, extinguishing the last spark of Qizarate defiance in the hall.",
                        "next": "b3_a12_e06",
                    },
                    {
                        "text": "The jarring impact splits Alia's lip and makes Lady Jessica flinch aloud, reminding every Bene Gesserit witness that brute Atreides force still echoes Caladan's ancient warlords.",
                        "next": "b3_a12_e07",
                    },
                    {
                        "text": "Sprawled amid her own torn gold banners, Alia glares upward with eyes suddenly empty of the Baron—for one terrible heartbeat she sees herself through her mother's grieving gaze.",
                        "next": "b3_a12_e05",
                    },
                ],
            },
            {
                "text": "Turn the poisoned stiletto gently aside and invite Alia to yield her knife under Sietch Tabr's kanly law.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invoking old desert honor in front of Stilgar strips the duel of palace theater; veteran Fremen murmur grim approval as the emerald point drops powerless toward the floor.",
                        "next": "b3_a12_e07",
                    },
                    {
                        "text": "The Baron spits furiously through Alia's teeth at the mention of desert law, wrenching her wrist raw inside your hold until crimson streaks her ceremonial lace.",
                        "next": "b3_a12_e05",
                    },
                    {
                        "text": "Ghanima watches you offer traditional honor to an Abomination and lowers her eyelashes silently, knowing no desert court can grant mercy to the dead ghost riding her aunt's nerves.",
                        "next": "b3_a12_e06",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Counter-lock Alia's prana-bindu nerve chain at the elbow so every muscle freezes except her eyes.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Two sandtrout-sheathed fingertips tap the precise Bene Gesserit plexus along her forearm, locking Alia upright like an alabaster statue while the emerald dagger drops ringing at her slippers.",
                        "next": "b3_a12_e05",
                    },
                    {
                        "text": "The abrupt nerve-lock triggers violent sympathetic tremors through her jaw as the Baron fights desperately to regain motor command, drawing horrified gasps from the surrounding priesthood.",
                        "next": "b3_a12_e06",
                    },
                    {
                        "text": "Jessica recognizes a nerve-hold no Reverend Mother has mastered in six centuries, realizing her nine-year-old grandson now welds the entire Sisterhood's martial heritage to an alien frame.",
                        "next": "b3_a12_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e22",
        "title": "Unmasking the Grandfather Within",
        "prose": (
            "Locked wrist-to-wrist on the dust-strewn flagstones of the Audience Hall, Leto drives his sovereign ancestral consciousness straight across the touch-point into Alia's besieged mind. "
            "Deep inside her fractured bloodline, the bloated, perfumed phantom of Baron Vladimir Harkonnen screeches as merciless light drags him out from behind Alia's trembling mask. "
            "Before Lady Jessica's stricken gaze and Naib Stilgar's appalled Fedaykin, Alia's mouth twists into her dead grandfather's unmistakable lascivious sneer, stripping away the last illusion of Qizarate holiness."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Force the Baron to speak his own name through Alia's lips so the entire hall witnesses the possession.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A greasy, unmistakable Harkonnen baritone spills straight out of Alia's narrow throat cursing House Atreides, turning even her most fanatical Qizarate priests pale with revulsion.",
                        "next": "b3_a12_e06",
                    },
                    {
                        "text": "The psychic strain bleeds crimson from Alia's nostrils while the Baron tries to drag your own lineage down into the abyss, rattling your inner council with sickening laughter.",
                        "next": "b3_a12_e07",
                    },
                    {
                        "text": "Hearing her own dead father snarl through her daughter's vocal cords, Lady Jessica turns her face sharply aside—no Bene Gesserit discipline can armor a mother against that sound.",
                        "next": "b3_a12_e08",
                    },
                ],
            },
            {
                "text": "Push past the Baron's howling shield to reach the weeping fragment of true Alia buried underneath.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through the dark tempest of ancestral spite you locate a small, shivering spark of Paul's sister and lend her enough borrowed calm to reclaim her own tear-streaked eyes.",
                        "next": "b3_a12_e07",
                    },
                    {
                        "text": "Extending compassion inside an Abomination's storm invites the Baron's barbed greed straight against your own psyche, forcing Harum's stern ancient guard to slam the breach shut.",
                        "next": "b3_a12_e08",
                    },
                    {
                        "text": "For five heartbreaking seconds Alia looks out through clear blue-on-blue eyes and whispers your name—not in hatred, only in desperate gratitude that someone finally ended her hiding.",
                        "next": "b3_a12_e06",
                    },
                ],
            },
            {
                "text": "Sever the contact coldly and leave Alia's exposed double-voice to convict her before Stilgar and Jessica.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Releasing her wrist cleanly drops Alia onto the marble stairs babbling in two clashing registers at once, sealing the court's verdict without risking further psychic contamination.",
                        "next": "b3_a12_e08",
                    },
                    {
                        "text": "Freed abruptly from your pinning gaze, the Baron regains control of Alia's legs and drives her scrambling frantically upward toward the high gallery doors.",
                        "next": "b3_a12_e06",
                    },
                    {
                        "text": "Irulan records the exact cadence of the double-voice in silent Mentat shorthand, ensuring future historians can never romanticize the fallen Regent as a misunderstood martyr.",
                        "next": "b3_a12_e07",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Convene the full Atreides and Fremen inner council to pin the Baron silent inside shared lineage.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Duke Leto, Chani, and Harum rise together behind your serene will, walling Vladimir Harkonnen into mute darkness long enough for Alia to gasp one lucid breath of her own.",
                        "next": "b3_a12_e06",
                    },
                    {
                        "text": "The sheer collective roar of ancestral judgment sends shockwaves across the hall, dropping Alia limp to the stones while your own sandtrout hide steams fiercely from metabolic heat.",
                        "next": "b3_a12_e07",
                    },
                    {
                        "text": "Inside that brief sanctuary of silence, Alia stares into your eyes and understands the bitter kindness you just granted: she will die as herself, not as a Harkonnen puppet.",
                        "next": "b3_a12_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e23",
        "title": "Stilgar's Water-Oath to the Worm-Child",
        "prose": (
            "Through the shattered bronze portal steps Naib Stilgar bearing the dead Preacher's blood-darkened creosote staff across both weathered palms. "
            "His ancient Fremen eyes move slowly from Alia's twitching, exposed mask on the risers to the pearlescent sandtrout hide gleaming across Paul Muad'Dib's living son. "
            "All around the vaulted nave, four hundred Fedaykin lower milky crysknives and press knuckles to brows, torn between primal terror of a desert jinn and desperate loyalty to Atreides blood."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Accept Paul's desert staff from Stilgar and swear to preserve Arrakis's dry heart against the creeping canals.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's lined cheeks quiver with fierce relief as he lays the worn staff into your pearlescent hands, binding every rebel sietch in the Great Square to your reign.",
                        "next": "b3_a12_e07",
                    },
                    {
                        "text": "Water-barons and city irrigation syndics lining the outer gallery turn pale at your desert oath, already calculating how swiftly your rule will starve their green Arrakeen estates.",
                        "next": "b3_a12_e08",
                    },
                    {
                        "text": "Closing living cilia around your father's dry wooden staff, you keep silent about the cruelest twist of Secher Nbiw: before the desert returns, every wild worm except you must die.",
                        "next": "b3_a12_e01",
                    },
                ],
            },
            {
                "text": "Bid Stilgar rise as guardian of Fremen law rather than kneeling to another gilded Atreides god.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your gentle desert refusal lifts the aged Naib back to his full warrior stature, restoring a measure of Sietch Tabr's proud equality amid the wreckage of Alia's temple.",
                        "next": "b3_a12_e08",
                    },
                    {
                        "text": "Younger zealots among the Fedaykin mutter uneasily when Stilgar rises unbowed, hungering for an absolute savior to replace the shattered idol on the steps.",
                        "next": "b3_a12_e01",
                    },
                    {
                        "text": "Even standing upright beside your small, armored frame, Stilgar cannot stop his hand from resting lightly near his water-rings—he already senses a ruler far older than any Naib.",
                        "next": "b3_a12_e07",
                    },
                ],
            },
            {
                "text": "Tell Stilgar frankly that the old Fremen desert is ending and only hard obedience saves humanity.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The stark honesty cuts deeper than courtly flattery; Stilgar bows his silver head in solemn grief, recognizing the same merciless necessity that once drove Liet-Kynes across the dunes.",
                        "next": "b3_a12_e01",
                    },
                    {
                        "text": "Several stubborn sietch elders step back clutching their crysknives, stung by a nine-year-old proclaiming the death of the free desert right after Muad'Dib's blood cooled.",
                        "next": "b3_a12_e07",
                    },
                    {
                        "text": "Lady Jessica catches the exact chill in your voice and closes her fingers around Ghanima's shoulder, seeing the embryo of the coming God Emperor already standing in plain view.",
                        "next": "b3_a12_e08",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Share the unspoken spice-scent of Shai-Hulud's deep sand so Stilgar recognizes the living maker within.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Opening the ciliated pores along your collar releases pure, raw pre-spice musk straight from the southern erg; Stilgar drops his forehead to the flagstones whispering the holiest Maker-prayer.",
                        "next": "b3_a12_e07",
                    },
                    {
                        "text": "The intoxicating blast of unfiltered melange overwhelms city-born nobles in the rear alcoves, sending courtiers reeling against marble walls in dizzy, weeping terror.",
                        "next": "b3_a12_e08",
                    },
                    {
                        "text": "Watching proud Naib Stilgar surrender his last independent judgment to the scent of Shai-Hulud on a boy's neck seals your heaviest sorrow: love and worship have merged into one cage.",
                        "next": "b3_a12_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a11_e24",
        "title": "Retreat Toward the High Balcony",
        "prose": (
            "Wrenching free of the hushed circle with a choked, splintered sob, Alia staggers backward up the curving spiral stone stairs leading toward the sun-blasted balcony high above Arrakeen's roofs. "
            "Dry noon wind howls through the open colonnade behind her while Vladimir Harkonnen's trapped voice shrieks obscenities inside her skull, begging her to grab a guard's blade or beg for mercy. "
            "At the foot of the stairs, Leto raises no weapon, offering his aunt one final, unforgiving choice: endure the Bene Gesserit Trial of Possession, or take a clean end by her own will."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Hold the entire court motionless at the stair-foot so Alia climbs toward her final choice alone.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "No guard pursues and no voice mocks her retreat; granted the dignity of quiet sunlight at the top of the spire, Alia steadies her shaking shoulders against the howling Baron.",
                        "next": "b3_a12_e08",
                    },
                    {
                        "text": "Lady Jessica takes one involuntary step upward crying her daughter's name before Stilgar gently catches her cloak, leaving grief hanging raw across the silent vaulted nave.",
                        "next": "b3_a12_e01",
                    },
                    {
                        "text": "Watching Alia ascend toward the glaring sky while her grandfather screams unheard inside her bones, Ghanima murmurs that this last walk is the bravest act her aunt ever chose.",
                        "next": "b3_a12_e02",
                    },
                ],
            },
            {
                "text": "Offer Alia the Bene Gesserit Trial of Possession openly in Jessica's presence as Sisterhood law demands.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia pauses halfway up the stone curve, her eyes flashing with sudden razor lucidity as she rejects the Sisterhood's long surgical cage in favor of sovereign Atreides pride.",
                        "next": "b3_a12_e01",
                    },
                    {
                        "text": "The Baron clutches wildly at the offer of survival, snarling through Alia's mouth that he will kneel before Jessica and Wallach IX if only she steps back from the open ledge.",
                        "next": "b3_a12_e02",
                    },
                    {
                        "text": "Observing Alia recoil more sharply from her mother's clinical compassion than from death itself, Farad'n begins composing the quiet epitaph that will close Book Three's chronicle.",
                        "next": "b3_a12_e08",
                    },
                ],
            },
            {
                "text": "Ascend slowly three paces behind Alia so Harum's quiet mental shield steadies her against the Baron's panic.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your steady rhythmic footsteps echo calmly up the stone spiral, lending Alia a thin lane of mental silence where Vladimir Harkonnen's frantic wheedling fades to distant static.",
                        "next": "b3_a12_e02",
                    },
                    {
                        "text": "At the sunlit threshold Alia spins back with bared teeth and hurls a shattered marble vase down the steps, warning you not to steal even her dying heartbeat.",
                        "next": "b3_a12_e08",
                    },
                    {
                        "text": "Stopping respectfully one step below the blazing parapet, you look across Arrakeen's dying dunes and feel the 3,500-year weight of the Golden Path settle finally upon your shoulders.",
                        "next": "b3_a12_e01",
                    },
                ],
            },
        ],
    },
]
