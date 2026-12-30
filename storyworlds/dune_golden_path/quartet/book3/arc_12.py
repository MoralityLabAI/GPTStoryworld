"""Book III (Children of Dune) · Arc 12: Alia's Final Heartbeat, Harq al-Ada, Jessica's Blessing & The 3,500-Year Oath.

23 bespoke SweepWeave 0.1.9 encounters (b3_a12_e01 .. b3_a12_e23).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b3_a12_e01",
        "title": "The Broken Bronze Threshold",
        "prose": (
            "\"Religion and law among our masses must be one and the same; an act of disobedience must be a sin, and require religious penalties.\" "
            "—from the Sayings of Muad'Dib, spoken last by the blind Preacher before his fall. "
            "Splintered bronze doors still smoke behind your heels as cinnamon dust curls across the mosaic floor of Alia's Great Audience Hall. "
            "Beneath your torn stillsuit, living sandtrout plates shimmer like damp pearl over nine-year-old muscle. "
            "Awakened by your secret word, Ghanima flanks your left while St. Alia retreats up the dais, her green eyes blazing with an old Baron's mockery."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Advance slowly up the porphyry steps and address Alia by her childhood desert name before the Baron can seize her tongue.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The intimate Sietch Tabr syllable pierces straight through Alia's theatrical sneer, making her fingers loosen on the ceremonial crysknife while trembling awe hushes the armed temple wardens along the pillars.",
                        "next": "b3_a12_e09",
                    },
                    {
                        "text": "A coarse bass chuckle erupts violently from Alia's slender throat as the Baron shoves her consciousness aside, hurling gilded braziers down the steps to scatter your advancing escort across the tiles.",
                        "next": "b3_a12_e10",
                    },
                    {
                        "text": "Even while Alia recoils from your tenderness, Ghanima whispers beside your ear that pity inside this hall merely hands Vladimir Harkonnen precious heartbeats to summon hidden snipers above the gallery.",
                        "next": "b3_a12_e11",
                    },
                ],
            },
            {
                "text": "Shatter the Regency throne's obsidian plinth with one sandtrout-clad fist to break the priests' illusion of Alia's divinity.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Black volcanic glass explodes into glittering powder beneath your small shimmering palm, driving half the Qizarate courtiers to their knees in terror as raw sandtrout speed rewrites every equation in the room.",
                        "next": "b3_a12_e10",
                    },
                    {
                        "text": "Shards nick Ghanima's cheek and harden Alia's fury into cruel spectacle; she points a crimson sleeve at your gleaming skin and screams to the packed nave that a desert demon wears Leto's face.",
                        "next": "b3_a12_e11",
                    },
                    {
                        "text": "Watching terrified priests worship brute metamorphosis instead of desert truth leaves a bitter taste on your tongue—proof that smashing one false god's altar instantly drafts blueprints for the next.",
                        "next": "b3_a12_e09",
                    },
                ],
            },
            {
                "text": "Offer Alia sanctuary behind Sietch Tabr's moisture seals if she lays down the Regent's ring without further blood.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mention of Tabr's cool spice-scented shadows stills Alia's frantic breathing for three long seconds, reminding the watching Fremen Naibs that mercy can still speak in Muad'Dib's surviving son.",
                        "next": "b3_a12_e11",
                    },
                    {
                        "text": "Alia spits contemptuously onto the cracked mosaic, mocking your offer as a boy's nursery fable while her loyal guards tighten their formation around the narrow stair leading toward the high balcony.",
                        "next": "b3_a12_e09",
                    },
                    {
                        "text": "Behind Alia's painted mask you detect the Baron calmly calculating escape routes through Tabr's caves, confirming that exile without exorcism would only move the rot back into the deep desert.",
                        "next": "b3_a12_e10",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Project Harum's ancient pharaoh-authority directly into Alia's open pre-born mind to silence the swarming ancestral chorus.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A bronze tide of millennia-old order floods between your linked skulls, pinning Vladimir Harkonnen's howling shade against the dark rear wall while Alia gasps in stunned, fragile lucidity on the dais.",
                        "next": "b3_a12_e09",
                    },
                    {
                        "text": "The Baron claws wildly back through shared Atreides bloodlines, unleashing an ancestral shriek so sharp that both you and Alia stagger backward clutching bleeding noses beneath the echoing dome.",
                        "next": "b3_a12_e10",
                    },
                    {
                        "text": "Holding Harum's stern council steady inside Alia's head reveals a terrifying symmetry: the same inner parliament keeping you sane could crush a weaker will into cold imperial stone.",
                        "next": "b3_a12_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e02",
        "title": "The Trial of Abomination",
        "prose": (
            "Tall incense smoke drifts blue across the arched Bene Gesserit alcove as Lady Jessica steps clear of the velvet hangings, her face sculpted from cold alabaster grief. "
            "Before her, St. Alia paces along the carved parapet like a cornered jackal, robes heavy with silver spice-thread while Stilgar's rebel fedaykin seal every doorway with bare crysknives. "
            "Jessica pronounces the Sisterhood's oldest taboo—Abomination—and looks across the silent floor to see whether you will claim judgment by Fremen law, Bene Gesserit rite, or your own strange authority."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Stand beside Jessica and pronounce the formal Bene Gesserit trial of possession before the assembled Naibs and priests.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear child's voice locks seamlessly with Jessica's Reverend Mother cadence, stripping Alia's holy title away in public sight as even hardened Qizarate clerks recoil from the forbidden verdict.",
                        "next": "b3_a12_e10",
                    },
                    {
                        "text": "Stilgar bristles beside the door pillars, muttering harshly that Wallach IX witches have no jurisdiction over Muad'Dib's sister inside a hall built upon Fremen bones and desert sacrifice.",
                        "next": "b3_a12_e11",
                    },
                    {
                        "text": "Yielding ritual authority to Jessica wins immediate order in the hall, yet you catch her quiet calculating glance measuring whether the Sisterhood can now reassert control over Atreides heirs.",
                        "next": "b3_a12_e12",
                    },
                ],
            },
            {
                "text": "Reject the Sisterhood's courtroom outright and declare that only the Atreides bloodline may judge its own haunted daughter.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica inclines her copper-streaked head in reluctant respect while Stilgar strikes his fist against his breastplate, honoring an heir who refuses to sell Fremen justice to off-world convents.",
                        "next": "b3_a12_e11",
                    },
                    {
                        "text": "Jessica warns sharply that ancestral pride already doomed one Atreides regent, her tight fingers betraying deep dread that your untaught pre-born mind is slipping beyond every human safeguard.",
                        "next": "b3_a12_e12",
                    },
                    {
                        "text": "Claiming sole dynastic judgment silences the Sisterhood's emissaries, yet Alia laughs bitterly through Baron-twisted lips—pointing out that absolute family judges inevitably become absolute tyrants.",
                        "next": "b3_a12_e10",
                    },
                ],
            },
            {
                "text": "Invite Alia to speak her own defense without priest or witch whispering beside her ear.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Given unguarded space beneath the tall dome, Alia's own terrified voice briefly breaks through the Baron's armor, confessing how lonely it was guarding an empire after Paul walked blind into the dunes.",
                        "next": "b3_a12_e12",
                    },
                    {
                        "text": "Alia twists your courtesy into venomous theater, accusing Jessica of abandoning a terrified infant to the Water of Life while fleeing comfortably back to the green rains of Caladan.",
                        "next": "b3_a12_e10",
                    },
                    {
                        "text": "Letting Alia accuse her mother fractures Jessica's immaculate composure for one raw instant, exposing the old maternal guilt that both the Baron and the Sisterhood have exploited for years.",
                        "next": "b3_a12_e11",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch your harmonic command strictly to Alia's buried childhood memories, sealing the Baron's vocal cords in resonant stillness.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Layered tones forged across ten thousand remembered matriarchs lock Alia's jaw against the Baron's snarl; Jessica stares in breathless astonishment at a Voice mastery far older than any living Reverend Mother.",
                        "next": "b3_a12_e10",
                    },
                    {
                        "text": "Alia's own Bene Gesserit conditioning violently rejects your pitch modulation, snapping her neck sideways with a jagged hiss that shatters a crystal oil lamp along the stone stair.",
                        "next": "b3_a12_e11",
                    },
                    {
                        "text": "Silencing Alia by sheer vocal architecture settles the hall instantly, yet Jessica's pale recoil warns you that wielding perfect compulsion against family marks your first step away from mortal restraint.",
                        "next": "b3_a12_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e03",
        "title": "The Baron Inside Her Throat",
        "prose": (
            "Near the high rose-quartz clerestory where dust motes burn crimson in late afternoon light, St. Alia's slender shoulders hunch forward into a bloated, unmistakable Giedi Prime swagger. "
            "When she speaks, her woman's timbre drops into Baron Vladimir Harkonnen's greased, rumbling delight. "
            "He mocks your father's blind death on the steps below and slides a seductive grandfather's bargain across the tiles: spare this fragile vessel, share the spice monopoly, and together blood of Harkonnen and Atreides will rule forever."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Name Vladimir Harkonnen aloud as a parasite wearing stolen flesh, shattering his masquerade before Alia's trembling temple guard.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hearing the hated Giedi Prime name echo off Arrakeen's holy vault breaks the last Qizarate obedience; temple guards drop their ceremonial pikes in horrified revulsion at the phantom possessing their saint.",
                        "next": "b3_a12_e11",
                    },
                    {
                        "text": "The Baron throws Alia's head back in booming laughter, daring any frightened Fremen to strike down Muad'Dib's sister while he flaunts his victory over the proud Atreides dynasty.",
                        "next": "b3_a12_e12",
                    },
                    {
                        "text": "Unmasking the Baron strips his disguise away, yet his sly parting grin reminds you that his own chromosomes still coil silently inside your personal memory corridors waiting for any lapse in vigilance.",
                        "next": "b3_a12_e13",
                    },
                ],
            },
            {
                "text": "Bait the Baron's vanity by asking how a master schemer let two desert children outmaneuver him across three worlds.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stung pride makes the Baron overreach immediately, lunging clumsily in Alia's lighter frame until she trips over her own hem and loses her poisoned knife across the bright stone.",
                        "next": "b3_a12_e12",
                    },
                    {
                        "text": "Instead of blustering, Vladimir Harkonnen narrows Alia's eyes with icy lucidity, whispering back that a nine-year-old wearing worm skin has already embraced a cruelty darker than Giedi Prime ever imagined.",
                        "next": "b3_a12_e13",
                    },
                    {
                        "text": "Watching the Baron fumble inside a woman's prana-bindu muscles proves his grip is frantic rather than absolute—yet every word you trade with him pulls Alia deeper beneath his shadow.",
                        "next": "b3_a12_e11",
                    },
                ],
            },
            {
                "text": "Pretend to weigh his spice-monopoly alliance long enough to let Alia's trapped awareness hear his contempt for her.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Flushed with imagined triumph, the Baron dismisses Alia aloud as a broken hollow gourd—sparking such fierce revulsion inside her chest that her own hand suddenly wrenches backward toward her ribs.",
                        "next": "b3_a12_e13",
                    },
                    {
                        "text": "Even feigning interest in a Harkonnen pact sends a shudder of disgust through Stilgar's watching warriors, forcing you to burn precious trust before the Baron even finishes chuckling.",
                        "next": "b3_a12_e11",
                    },
                    {
                        "text": "Playing the cold pragmatist alarms your own inner council as much as your enemies, blurring the thin razor boundary between outwitting a monster and borrowing his appetite for total control.",
                        "next": "b3_a12_e12",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Summon Duke Leto's quiet honor and Paul's grief together to starve Vladimir Harkonnen's echo inside the shared lineage.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The austere cadence of Caladan's dead Duke rings effortlessly through your boyish throat, collapsing the Baron's smug swagger until Alia sinks to one knee weeping tears that belong wholly to herself.",
                        "next": "b3_a12_e11",
                    },
                    {
                        "text": "Summoning dead fathers against a dead grandfather turns your own skull into a roaring amphitheater, forcing you to bite your lip bloody before Harum's calm discipline seals the mental doors shut.",
                        "next": "b3_a12_e12",
                    },
                    {
                        "text": "Banishing the Baron with your grandfather's shade leaves Alia shuddering in sudden empty quiet—aware for the first time that the only peace left to her lies beyond the high stone rail.",
                        "next": "b3_a12_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e04",
        "title": "Crysknife Before the Altar",
        "prose": (
            "Panic ripples through the tiered colonnade as Alia's inner ring of red-robed Qizarate wardens level dart-rifles and concealed maula pistols across the shattered incense braziers. "
            "They roar that the Preacher's blood cries for vengeance and denounce your shimmering sandtrout skin as desert sorcery. "
            "Blood from Duncan Idaho's tragic provocation still crusts Stilgar's dark knuckles as the old Naib plants himself squarely between the priests and Ghanima, awaiting one signal from your hand."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Command Stilgar to hold his blades and walk unarmed into the priests' line of fire to break their fanaticism.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Poisoned needles flatten harmlessly against your living sandtrout hide like hail on desert flint; stunned acolytes cast down their weapons crying that Shai-Hulud's own armor guards Muad'Dib's son.",
                        "next": "b3_a12_e12",
                    },
                    {
                        "text": "A desperate warden aims instead toward unarmored Ghanima, forcing Stilgar to hurl his crysknife across twenty paces in a blur of steel that stains the marble altar bright scarlet.",
                        "next": "b3_a12_e13",
                    },
                    {
                        "text": "Surviving their darts without shedding blood saves twenty lives today, yet the terrified worship flooding their eyes confirms how effortlessly a miracle replaces freedom with mindless obedience.",
                        "next": "b3_a12_e14",
                    },
                ],
            },
            {
                "text": "Unleash Stilgar's rebel fedaykin to sweep the Qizarate altar clean before Alia's priests can rally the outer square.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Old Tabr battle-cries shatter the temple acoustics as Stilgar's desert veterans disarm the palace priests in six brutal heartbeats, reclaiming Arrakeen's heart with disciplined water-saving speed.",
                        "next": "b3_a12_e13",
                    },
                    {
                        "text": "Temple zealots detonate a spice-oil censer across the aisle rather than yield, choking the dais in stinging amber smoke while Alia slips higher up the winding balcony stairs.",
                        "next": "b3_a12_e14",
                    },
                    {
                        "text": "Watching Stilgar wipe Qizarate blood from his blade reminds you sorrowfully that every rebellion fought with crysknives merely trains the next generation to mistake slaughter for faith.",
                        "next": "b3_a12_e12",
                    },
                ],
            },
            {
                "text": "Expose the murdered Preacher's true lineage to the kneeling wardens so their own liturgy turns against Alia's priesthood.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A collective groan rolls through the nave as senior priests realize their own assassin just pierced Paul Muad'Dib's heart; grief snaps their loyalty to Alia in a single devastated instant.",
                        "next": "b3_a12_e14",
                    },
                    {
                        "text": "Hardline inquisitors scream heresy even louder to drown your words, insisting that the real Messiah ascended into the dunes and that your claim is a Corrino trick to topple the Temple.",
                        "next": "b3_a12_e12",
                    },
                    {
                        "text": "Naming your dead father ends the skirmish immediately, yet Stilgar bows his gray head in bitter silence—knowing you have just transformed Paul's desperate heresy back into an eternal relic.",
                        "next": "b3_a12_e13",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop your timbre into the exact desert cadence of Muad'Dib at Arrakeen and order every Qizarate weapon onto the stone.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Your boyish chest resonates with Paul's unmistakable battle-huskiness; every dart-rifle clatters simultaneously onto the porphyry floor while tearful veterans whisper that the blind Prophet speaks again through his son.",
                        "next": "b3_a12_e12",
                    },
                    {
                        "text": "Channeling your father's exact vocal resonance drags a sudden flood of Paul's dying agony across your nerves, making you sway half a step before Stilgar's weathered hand steadies your shoulder.",
                        "next": "b3_a12_e13",
                    },
                    {
                        "text": "Borrowing a dead father's Voice pacifies the hall without a drop of water spilled, yet Ghanima's sharp sidelong glance warns that impersonating ghosts is the exact trap that swallowed Alia whole.",
                        "next": "b3_a12_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e05",
        "title": "Mother and Daughter at the Precipice",
        "prose": (
            "\"We are trapped in the myth of our own making; only the surgeon who dares cut living tissue may save the patient from gangrene.\" "
            "—from The Stolen Journals, Fragment IV. "
            "Sunlight breaks crimson across the open upper gallery where Lady Jessica confronts Alia ten paces from the sheer granite drop overlooking Arrakeen's roaring square. "
            "Jessica holds out empty, unshaking palms and urges her daughter to submit to the Sisterhood's lethal trial of possession. "
            "Alia weeps bright blue-rimmed tears as Baron Harkonnen sneers behind her teeth, daring Jessica to strike her own child."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Step gently between Jessica and Alia, acknowledging Jessica's share in the prenatal ordeal that left Alia defenseless.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Truth spoken without malice pierces both women at once; Jessica closes her eyes in stark penitence while Alia's ragged sobbing briefly drowns out the Baron's spiteful hiss along the gallery wind.",
                        "next": "b3_a12_e13",
                    },
                    {
                        "text": "Jessica stiffens defensively, insisting that survival inside Sietch Tabr demanded drinking the Water of Life regardless of cost, while the Baron gleefully feeds on the widened rift between mother and grandson.",
                        "next": "b3_a12_e14",
                    },
                    {
                        "text": "Naming the ancient wound heals nothing on the stone ledge, yet it strips the Sisterhood's cold rhetoric bare and leaves Jessica mourning a daughter rather than cataloging a failed experiment.",
                        "next": "b3_a12_e15",
                    },
                ],
            },
            {
                "text": "Tell Jessica firmly to stand aside because mercy now means granting Alia one final choice free of Bene Gesserit chains.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Something ancient in your stillness compels Jessica back two slow paces along the marble rail, leaving Alia open air and sovereign silence in which to wrestle her inner conqueror alone.",
                        "next": "b3_a12_e14",
                    },
                    {
                        "text": "Jessica grips your shimmering forearm in sudden alarm, warning that yielding even one clear breath to an Abomination invites Vladimir Harkonnen to pull you both over the shattered parapet.",
                        "next": "b3_a12_e15",
                    },
                    {
                        "text": "Granting Alia autonomy at the edge of death honors human dignity, yet you already know in your cold prescient bones that the only dignity left to her requires choosing how she falls.",
                        "next": "b3_a12_e13",
                    },
                ],
            },
            {
                "text": "Warn Alia calmly that the trial of possession is already finished and offer her a swift, painless Fremen blade instead.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stark desert honesty steadies Alia far better than pity; she stares down at the milk-white crysknife in quiet recognition, preferring clean Fremen steel to a Wallach IX interrogation cell.",
                        "next": "b3_a12_e15",
                    },
                    {
                        "text": "Jessica gasps in horrified maternal recoil at hearing a nine-year-old boy offer his aunt death so serenely, while Alia snarls that your sandtrout hide has already frozen your human heart.",
                        "next": "b3_a12_e13",
                    },
                    {
                        "text": "Offering quick steel saves Alia from public disgrace, yet the Baron's startled silence reveals his true terror: a quick blade kills his stolen body before he can bargain for a second host.",
                        "next": "b3_a12_e14",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the narrow temporal thread where Alia's selfhood surfaces one last time and guide Jessica's footstep onto that silent mark.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Guided by your faint gesture, Jessica shifts into the slant of golden light where Alia remembers her mother's nursery voice; the Baron's grip fractures cleanly along the fault line of ancient love.",
                        "next": "b3_a12_e13",
                    },
                    {
                        "text": "Forcing the future down a single hairline thread makes Jessica recoil from your icy precision, trembling at how effortlessly you choreograph her daughter's last heartbreak like pieces on a tactical board.",
                        "next": "b3_a12_e14",
                    },
                    {
                        "text": "Even as the prescient thread snaps true and restores Alia's eyes for a breath, you feel the crushing weight of omniscience—knowing every tear beforehand never spares the soul from watching it fall.",
                        "next": "b3_a12_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e06",
        "title": "Ghanima's Mirror of Mercy",
        "prose": (
            "Dust-heavy wind pours through the shattered clerestory arches as Ghanima steps beside you, still shaking off the last pale mist of her self-imposed grief-hypnosis. "
            "Her small brown fist grips a bare crysknife pointed rigidly downward, refusing to threaten the aunt whose descent into Abomination mirrors the very shadow both twins outran inside Sietch Tabr. "
            "Princess Irulan watches from the doorway in breathless tension as Ghanima whispers that if you kill Alia without grief, you will become a creature no sister can ever love."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Clasp Ghanima's free hand with your sandtrout-sheathed fingers and promise never to erase the memory of who Alia once was.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima presses her warm palm bravely against your pale translucent scales, drawing strength from the brother still living inside the carapace while Irulan bows her head at the twins' unbroken bond.",
                        "next": "b3_a12_e14",
                    },
                    {
                        "text": "Alia jeers harshly from the gallery rim that twin sentimentality cannot hide the monster beneath your skin, making Ghanima flinch as she feels the cool alien pulse beneath your wrist.",
                        "next": "b3_a12_e15",
                    },
                    {
                        "text": "Vowing to remember Alia's tenderness comforts Ghanima today, yet deep in your ancestral corridors you realize three thousand years of memory will stretch every human promise into ghostly echo.",
                        "next": "b3_a12_e16",
                    },
                ],
            },
            {
                "text": "Remind Ghanima gently that she must carry the mortal Atreides name forward precisely because you cannot afford mortal mercy.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima's dark eyes widen in sudden devastating clarity; she sheaths her crysknife and accepts the quiet division of their destinies—hers to remain warm flesh, yours to shoulder the long inhuman watch.",
                        "next": "b3_a12_e15",
                    },
                    {
                        "text": "Refusing to yield her brother to cold prophecy, Ghanima strikes your armored chest in fierce sisterly outrage, demanding to know why the Golden Path always bills the living for the sins of the dead.",
                        "next": "b3_a12_e16",
                    },
                    {
                        "text": "Irulan records the quiet division of the twins with aching wonder, recognizing that Leto's greatest sacrifice is not enduring the sandtrout hide—it is surrendering the ordinary humanity his sister keeps.",
                        "next": "b3_a12_e14",
                    },
                ],
            },
            {
                "text": "Ask Ghanima to speak the old Tabr lullaby Chani sang to infant Alia before the Baron ever found a voice.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima's clear contralto floats across the blood-streaked stone like dry desert dusk; Alia drops to both knees clutching her silver robe, momentarily freed from the Giedi Prime parasite by Chani's remembered warmth.",
                        "next": "b3_a12_e16",
                    },
                    {
                        "text": "The Baron twists Alia's throat into a grating snarl that shreds the melody mid-verse, spitting that dead concubines' songs hold zero power over the throne of a million worlds.",
                        "next": "b3_a12_e14",
                    },
                    {
                        "text": "Hearing Chani's cadence flow from Ghanima's nine-year-old lips brings sudden salt water to Irulan's lashes—proving that even inside pre-born memory, love remains sharper than any knife in the Imperium.",
                        "next": "b3_a12_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e07",
        "title": "Irulan's Ledger of the Regency",
        "prose": (
            "While rebel Fremen wrench the last temple pikes from Alia's shaken guards along the lower colonnade, Princess Irulan stands beside a shattered marble lectern with a narrow silver stylus poised over ridulian crystal. "
            "Trained by both Wallach IX and Shaddam IV's court, she knows Landsraad envoys and Spacing Guild spies already wait beyond the outer gates to brand this reckoning an unlawful palace assassination. "
            "She catches your eye across the smoke and asks what official truth the Imperial Archive shall carry from this balcony."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Direct Irulan to record Alia's possession in full clinical detail so no future priesthood can sanctify her madness.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's stylus glides across the crystal slate in swift Corrino shorthand, anchoring the Regency's collapse in verifiable medical witness rather than miracle or whispering court propaganda.",
                        "next": "b3_a12_e15",
                    },
                    {
                        "text": "Jessica whispers warningly from the balustrade that exposing the Sisterhood's deepest genetic failure before Landsraad historians will bring furious Bene Gesserit retaliation upon Arrakeen.",
                        "next": "b3_a12_e16",
                    },
                    {
                        "text": "Documenting Alia's possession cleanly dismantles the Qizarate saints' cult today, yet Irulan pauses mid-sentence—quietly noting that raw clinical truth rarely survives an emperor's own future mythmaking.",
                        "next": "b3_a12_e09",
                    },
                ],
            },
            {
                "text": "Seal the darkest truth of the Baron inside family memory and let the archive record simply that the Regency ended in grief.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan closes her gold clasp in quiet gratitude, preserving a veil of dignity over the broken woman she once sheltered beside Chani's children while keeping the Landsraad council calm.",
                        "next": "b3_a12_e16",
                    },
                    {
                        "text": "Angry Fremen naibs overhearing the soft decree mutter bitterly that hiding royal corruption beneath court etiquette is exactly how Muad'Dib's clean desert justice rotted in the first place.",
                        "next": "b3_a12_e09",
                    },
                    {
                        "text": "Burying Vladimir Harkonnen's name spares Jessica public shame, yet sealing the archive hands future gossip-mongers a far darker canvas on which to paint Atreides secrecy.",
                        "next": "b3_a12_e15",
                    },
                ],
            },
            {
                "text": "Tell Irulan that written imperial chronicles end today because your own living memory will outlast every paper archive.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A sudden chill stills Irulan's practiced hand as she recognizes the literal scale of your boast—not an emperor's vanity, but the quiet announcement of a three-thousand-year living witness.",
                        "next": "b3_a12_e09",
                    },
                    {
                        "text": "Irulan lifts her chin with proud Corrino stubbornness, replying that historians write precisely because no ruler—mortal or worm—should ever hold sole copyright over human memory.",
                        "next": "b3_a12_e15",
                    },
                    {
                        "text": "Dismissing imperial scribes leaves Irulan looking sideways toward Prince Farad'n's approaching banner—silently sensing that your reign will still need a contrarian chronicler to keep truth breathing.",
                        "next": "b3_a12_e16",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-index every corrupted Qizarate ledger Javid kept so Irulan can expose the priesthood's embezzlement in one stroke.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Rapid-fire figures pour from your memory of Jacurutu's stolen spice accounts; Irulan maps the exact bribery chains in minutes, collapsing the priesthood's political shield across twelve Great Houses before sunset.",
                        "next": "b3_a12_e15",
                    },
                    {
                        "text": "Untangling Javid's hidden water-brokers accidentally implicates two senior Naibs who funded Tabr's grain reserves, forcing Irulan to redact names rapidly lest rebellion flare anew inside the Keep.",
                        "next": "b3_a12_e16",
                    },
                    {
                        "text": "Watching a nine-year-old dismantle an imperial treasury faster than a master Mentat makes Irulan lower her stylus in sober realization: the Imperium's bureaucracy has met a mind it can never again deceive.",
                        "next": "b3_a12_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e08",
        "title": "Alia's Final Heartbeat at the High Balcony",
        "prose": (
            "\"At the last precipice, even the possessed remember the shape of their own name; that single unowned heartbeat is the whole measure of a soul.\" "
            "—from The Qizarate Book of the Broken Knife, Suppressed Folio. "
            "Warm desert wind whips St. Alia's crimson mantle along the sheer granite edge three hundred meters above the hushed Great Square. "
            "Jessica stands frozen with tears cutting tracks through palace dust as the Baron's ugly snarl abruptly collapses from Alia's features. "
            "For one luminous, agonizing heartbeat, your aunt's true green eyes meet yours in naked, sovereign clarity—begging you not to let the monster reclaim her breath."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Nod once in grave, unblinking respect and let Alia step from the balcony as her own mistress before the Baron returns.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia breathes a single whispered thank-you into the cinnamon wind and steps cleanly over the sunlit stone, dying wholly as Paul's little sister while Jessica crumples silently against the carved parapet.",
                        "next": "b3_a12_e16",
                    },
                    {
                        "text": "Jessica lunges forward too late with an anguished cry that echoes across the square, rounding on you with blazing emerald eyes for granting her daughter permission to leap without fighting.",
                        "next": "b3_a12_e09",
                    },
                    {
                        "text": "Watching Alia's crimson cloak vanish into dry bright air confirms a bitter truth inside your chest: she won her only victory over Abomination at the precise instant she abandoned living.",
                        "next": "b3_a12_e10",
                    },
                ],
            },
            {
                "text": "Leap across the balcony at sandtrout speed to catch her wrist and pull her back from the sheer granite drop.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your pearlescent fingers lock onto Alia's wrist mid-fall, hauling her back onto the warm stone just long enough for Jessica to cradle her shaking daughter in one desperate final embrace before Alia chooses silence.",
                        "next": "b3_a12_e09",
                    },
                    {
                        "text": "The Baron surges wildly back into Alia's eyes the instant her boots touch stone, slashing wildly at your face until she rips her own sleeve free and hurls herself backward over the sill.",
                        "next": "b3_a12_e10",
                    },
                    {
                        "text": "Catching her wrist proves your sandtrout strength can defy gravity itself, yet Jessica's devastated gaze admits what neither of you dared say—no physical grip could ever hold back the storm inside her skull.",
                        "next": "b3_a12_e16",
                    },
                ],
            },
            {
                "text": "Speak a quiet Fremen water-blessing aloud so Alia hears her tribe forgive her before the stone square receives her body.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "At the ancient Tabr cadence of shared water, Alia closes her eyes with a faint girl's smile and lets the dry erg breeze carry her away from the Baron's prison forever.",
                        "next": "b3_a12_e10",
                    },
                    {
                        "text": "Outraged temple zealots gazing up from the plaza misread your ritual gesture as a curse, roaring through the courtyard until Stilgar's rebel drums beat their panic down into awed submission.",
                        "next": "b3_a12_e16",
                    },
                    {
                        "text": "Giving water to the dead restores Fremen honor to a haunted Regent, yet you feel Alia's liberated voice immediately fold into your own ancestral library—never truly gone from your endless watch.",
                        "next": "b3_a12_e09",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Hold open a serene inner sanctuary between your minds so Alia walks into death accompanied by Chani and Paul's warmth.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Through your bridged awareness, Alia hears Paul's laughter and Chani's quiet desert greeting one last time; freed of every shadow, she steps off the high ledge in luminous, unbroken peace.",
                        "next": "b3_a12_e16",
                    },
                    {
                        "text": "Opening your mind completely at the instant of Alia's fall floods your nerves with the terrifying rush of air and shattered stone, dropping you onto one knee gasping while Jessica catches your shoulders.",
                        "next": "b3_a12_e09",
                    },
                    {
                        "text": "Carrying Alia's final uncorrupted heartbeat safely past Vladimir Harkonnen's reach seals an austere covenant inside you: whatever tyrant you must become, you will never surrender your own helm to ghosts.",
                        "next": "b3_a12_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e09",
        "title": "The Surrender of the Sardaukar",
        "prose": (
            "Below the blood-streaked Temple stairs, two full legions of Salusa Secundus Sardaukar stand locked in burnished gray ranks around Prince Farad'n Corrino, silver hawk banners snapping against rising desert grit. "
            "Princess Irulan watches anxiously from the portico beside Stilgar's bruised fedaykin—knowing one stray lasgun shot will ignite civil war across the Imperium. "
            "You leap straight from the upper parapet in an impossible sandtrout-cushioned arc, landing silently three paces before Farad'n and demanding every Sardaukar legion on Arrakis."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Demand Farad'n strip his Sardaukar banners publicly and place every Corrino legion directly under your personal command.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Trained by Jessica to recognize unstoppable reality, Farad'n lowers his ceremonial baton cleanly; five thousand elite veterans ground their arms in crisp unison before a nine-year-old boy gleaming like pearl.",
                        "next": "b3_a12_e17",
                    },
                    {
                        "text": "A gray-bearded Bashar snarls refusal and reaches for his kindjal until Farad'n steps squarely across his blade, buying peace only after tense seconds that leave Stilgar's knife half-drawn.",
                        "next": "b3_a12_e18",
                    },
                    {
                        "text": "Absorbing the Emperor's deadliest troops without a skirmish dazzles Irulan, yet Stilgar studies the armored ranks uneasily—wondering whether an Atreides who commands Sardaukar still remembers Sietch Tabr.",
                        "next": "b3_a12_e19",
                    },
                ],
            },
            {
                "text": "Offer Farad'n an honorable constitutional disarming witnessed by Irulan so House Corrino bows without humiliation.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan steps forward to countersign the smooth transfer of arms while Farad'n bows with composed dignity, dissolving a century of Atreides-Corrino blood feud beneath Arrakeen's dust-stained sky.",
                        "next": "b3_a12_e18",
                    },
                    {
                        "text": "Grizzled Fremen raiders on the upper terrace spit angrily into the dust, resenting any courtly courtesy shown to the golden-lion house whose legions once slaughtered their mothers in the southern sietches.",
                        "next": "b3_a12_e19",
                    },
                    {
                        "text": "Sparing Corrino pride stabilizes the Landsraad overnight, yet Farad'n's cool, observant gaze tells you Jessica's student is already testing how much autonomy survives inside your promised peace.",
                        "next": "b3_a12_e17",
                    },
                ],
            },
            {
                "text": "Demonstrate your inhuman sandtrout speed across the courtyard and ask the Sardaukar Bashars whether steel still means anything against you.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You blur past three spear lines and lift a heavy plasteel barricade one-handed; superstition breaks the fiercest infantry in the galaxy faster than any artillery barrage ever could.",
                        "next": "b3_a12_e19",
                    },
                    {
                        "text": "Farad'n does not flinch an inch as your dust-wake whips his tunic, replying dryly that overwhelming force can break an army's knees without ever teaching free minds how to obey.",
                        "next": "b3_a12_e17",
                    },
                    {
                        "text": "Terrifying the Sardaukar into kneeling secures the capital instantly, yet Irulan notices Stilgar slowly sheathing his crysknife with mournful eyes—aware that fear has replaced desert honor in the square.",
                        "next": "b3_a12_e18",
                    },
                ],
            },
            {
                "text": "[VOICE] Speak the forgotten Salusa Secundus dismissal litany in Shaddam IV's exact imperial cadence to stand down every legion.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Conditioned muscle memory overrides every officer's hesitation; crimson plumes dip smoothly across the plaza as Irulan gasps at hearing her dead father's exact cadence issue from your boyish throat.",
                        "next": "b3_a12_e17",
                    },
                    {
                        "text": "A fanatical junior captain recoils from the ghostly imperial cadence and snaps off a stray stun-bolt that glances harmlessly off your sandtrout shoulder before Farad'n personally disarms him.",
                        "next": "b3_a12_e18",
                    },
                    {
                        "text": "Borrowing Shaddam Corrino's ancestral timbre disarms two legions without bloodshed, yet Farad'n studies you with quiet chill—realizing every dynasty in human history now speaks through one child's mouth.",
                        "next": "b3_a12_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e10",
        "title": "Naming the Royal Scribe Harq al-Ada",
        "prose": (
            "\"It is said of Harq al-Ada that he saw the Emperor not as a god nor as a monster, but as the crucible in which mankind forgot how to sleep.\" "
            "—from The Analysis of History by Harq al-Ada. "
            "Inside the quiet, sandalwood-scented vestibule beyond the dais, Prince Farad'n stands stripped of his Sardaukar legions and throne-claim, holding only the calm prana-bindu poise Lady Jessica forged in him on Salusa Secundus. "
            "Irulan places an unmarked ridulian slate upon the low table as you prepare to confer the name that will outlive Corrino royalty: Harq al-Ada, Breaker of Habit."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Name Farad'n Royal Scribe Harq al-Ada and charge him to record your coming tyranny without flattery or mercy.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n accepts the blank ridulian tablet with a sharp, luminous smile, honoring the paradox instantly while Jessica exhales softly—relieved that her finest student still has work worthy of his mind.",
                        "next": "b3_a12_e18",
                    },
                    {
                        "text": "Irulan warns quietly that commissioning an uncensored critic inside the palace invites rebellion among Landsraad lords who still dream of restoring House Corrino to the Lion Throne.",
                        "next": "b3_a12_e19",
                    },
                    {
                        "text": "Naming a disarmed Corrino prince Breaker of Habit delights Farad'n, yet you conceal the deeper irony: his honest chronicles will become the exact yeast that ferments future rebellion against your peace.",
                        "next": "b3_a12_e20",
                    },
                ],
            },
            {
                "text": "Bind Harq al-Ada strictly to court protocol so his writings calm the Landsraad while concealing the sandtrout metamorphosis.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n inclines his head with crisp diplomatic discipline, drafting smooth edicts that reassure nervous CHOAM directors while Irulan nods approvingly at the sudden return of imperial order.",
                        "next": "b3_a12_e19",
                    },
                    {
                        "text": "Jessica frowns over the polished drafts, reminding you sharply that she trained Farad'n to think like a Bene Gesserit scholar rather than serve as a decorative palace apologist.",
                        "next": "b3_a12_e20",
                    },
                    {
                        "text": "Caging Farad'n inside official court prose quiets the Great Houses today, yet his crisp sidelong glance warns that a true Breaker of Habit will simply hide his sharpest truths between the lines.",
                        "next": "b3_a12_e18",
                    },
                ],
            },
            {
                "text": "Ask Jessica to remain Farad'n's philosophical counterweight so Sisterhood discipline tempers his new Atreides duties.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica places a steady hand upon Farad'n's shoulder, binding teacher and prince into a quiet intellectual bridge between the dying Sisterhood breeding plan and your unfathomable new dynasty.",
                        "next": "b3_a12_e20",
                    },
                    {
                        "text": "Farad'n gently declines perpetual tutelage, reminding both of you that a scribe who writes for posterity must eventually outgrow even the Reverend Mother who taught him how to breathe.",
                        "next": "b3_a12_e18",
                    },
                    {
                        "text": "Pairing Jessica with Harq al-Ada pleases Wallach IX's hidden observers, yet Irulan murmurs that neither the Sisterhood nor your grandmother truly grasps how soon your lifespan will outpace their schemes.",
                        "next": "b3_a12_e19",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Reveal to Farad'n a single shard of the distant Scattering so he understands why habit itself must be shattered.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "A razor-thin sentence describing humanity's future extinction drains all color from Farad'n's face; steadying his breath with prana-bindu control, he swears fealty to Harq al-Ada's true hidden mission.",
                        "next": "b3_a12_e18",
                    },
                    {
                        "text": "Jessica steps between you and her pupil in sharp anger, accusing you of scorching a sane young man's mind with the same oracular poison that destroyed Paul Muad'Dib.",
                        "next": "b3_a12_e19",
                    },
                    {
                        "text": "Sharing that sliver of prescient horror secures Farad'n's lifelong loyalty, yet you sense a poignant cost—never again will he write of ordinary gardens without hearing distant extinction humming beneath the grass.",
                        "next": "b3_a12_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e11",
        "title": "The Dynastic Compact of Ghanima",
        "prose": (
            "Cool evening breeze enters the high mosaic solar where Ghanima sits across from Prince Farad'n, her dark Atreides features calm beyond her nine years. "
            "Princess Irulan unfolds the marriage parchment that binds House Corrino's heir to your twin sister as royal consort—while you remain Emperor beside her in ceremonial name so no rival can split the throne. "
            "Lady Jessica watches with aching comprehension as Ghanima looks to you, silently asking how much human freedom she is allowed to keep inside this political weave."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Grant Ghanima full sovereignty over her private hearth and children, promising your imperial throne will never touch her bedchamber.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima's tense shoulders soften as she seals the compact with quiet warmth toward Farad'n; Irulan smiles wistfully, glad one royal princess will enjoy the private love denied to her own youth.",
                        "next": "b3_a12_e19",
                    },
                    {
                        "text": "Jessica warns dryly that an unmonitored Atreides-Corrino bloodline invites Bene Gesserit breeders back into the nursery unless firm imperial wards guard every future child.",
                        "next": "b3_a12_e20",
                    },
                    {
                        "text": "Giving Ghanima a free mortal marriage feels generous today, yet even as you speak, your cold breeding calculus already counts the hundred generations needed to birth an invisible descendant.",
                        "next": "b3_a12_e21",
                    },
                ],
            },
            {
                "text": "Declare openly that Ghanima's descendants will form your own sacred breeding line, superseding Wallach IX's ancient Kwisatz Haderach program.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica goes rigid as stone while realizing the Sisterhood's ninety-generation monopoly just passed cleanly into her grandson's shimmering hands; Farad'n bows soberly to the magnitude of his genetic duty.",
                        "next": "b3_a12_e20",
                    },
                    {
                        "text": "Ghanima flashes fierce Fremen indignation across the table, refusing to let even her beloved twin reduce her future sons and daughters to numbered entries inside an imperial studbook.",
                        "next": "b3_a12_e21",
                    },
                    {
                        "text": "Claiming mastery over human genetics stuns Irulan into speechless dread—she hears the quiet, polite voice of a nine-year-old speaking with the detached patience of a thousand-year gardener.",
                        "next": "b3_a12_e19",
                    },
                ],
            },
            {
                "text": "Elevate Irulan as keeper of the royal nursery so her penitent devotion shelters Ghanima's line from palace venom.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears shine openly in Irulan's cool eyes as she accepts the guardianship, turning years of quiet guilt over Chani into fiercely protective vigilance over the next Atreides cradle.",
                        "next": "b3_a12_e21",
                    },
                    {
                        "text": "Jessica questions whether placing a former Corrino conspirator beside Farad'n's children hands the Sisterhood an unseen conduit straight into your imperial household.",
                        "next": "b3_a12_e19",
                    },
                    {
                        "text": "Honoring Irulan's quiet redemption heals an old house wound, yet Ghanima notes privately that even love inside this palace must now wear armor to survive the centuries ahead.",
                        "next": "b3_a12_e20",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace Ghanima's unborn bloodline across three millennia to confirm the distant wild spark that will one day evade every oracle.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Far beyond three thousand quiet years, your oracle sight strikes a sudden exhilarating void—a future daughter hidden completely from vision; you bless Ghanima's union with tears of fierce, secret joy.",
                        "next": "b3_a12_e19",
                    },
                    {
                        "text": "Staring so deep into unborn generations leaves your pupils bleached pale silver for ten heartbeats, frightening Irulan and making Jessica whisper a protective Sisterhood litany beneath her breath.",
                        "next": "b3_a12_e20",
                    },
                    {
                        "text": "Knowing that Ghanima's mortal warmth will someday breed the shield that frees humanity from tyrants like you makes every sacrifice in this room suddenly bearable—and infinitely lonelier.",
                        "next": "b3_a12_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e12",
        "title": "Jessica's Horrified Blessing",
        "prose": (
            "\"We bred for a god who could bridge space and time, and never once paused to ask whether a mother's heart could bear touching the bridge.\" "
            "—from The Bene Gesserit Azhar Book, Secret Gloss. "
            "In a bare stone cell smelling of dry cedar and melange, Lady Jessica lifts your small forearm toward the narrow window slit and presses her trained fingers directly against the living sandtrout membrane fused seamlessly over your veins. "
            "Her Reverend Mother poise breaks in a single ragged intake of breath as Stilgar waits silently outside the curtain; horrified yet awed, she asks whether any human boy remains inside."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Hold Jessica's trembling palm against your pearlescent skin and tell her bluntly that your humanity is the price of mankind's survival.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica whispers a trembling, horrified blessing across your shimmering brow—grieving the grandson she lost in the desert even as her trained intellect bows before the terrible necessity of your skin.",
                        "next": "b3_a12_e20",
                    },
                    {
                        "text": "Pulling her fingers sharply away as if burned by dry ice, Jessica refuses to bless a metamorphosis she calls monstrous, warning that even survival loses meaning once men stop being human.",
                        "next": "b3_a12_e21",
                    },
                    {
                        "text": "Accepting her weeping blessing seals your loneliness completely; behind her green eyes you glimpse the quiet terror of a woman realizing she birthed the lineage that ends human innocence.",
                        "next": "b3_a12_e22",
                    },
                ],
            },
            {
                "text": "Remind Jessica tenderly of Paul's boyhood on Caladan so she knows the boy who loves rain and oceans still lives beneath the cilia.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Speaking of Caladan's kelp-salt cliffs melts the frost from Jessica's gaze; she folds you briefly against her black robe, blessing the tender human heart locked inside four thousand years of coming armor.",
                        "next": "b3_a12_e21",
                    },
                    {
                        "text": "Hearing dead Paul's private memories fall from a sandtrout-clad child overwhelms Jessica instead of comforting her, leaving her whispering that ghosts should never borrow a grandson's warm mouth.",
                        "next": "b3_a12_e22",
                    },
                    {
                        "text": "Even while resting your cheek against your grandmother's wool sleeve, tiny sandtrout cilia recoil faintly from the damp salt of her tears—reminding you both how soon water itself will burn you.",
                        "next": "b3_a12_e20",
                    },
                ],
            },
            {
                "text": "Ask Jessica to carry word to Wallach IX that the Sisterhood will survive only if it surrenders its hunger to rule from shadow.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica straightens into regal Bene Gesserit poise, accepting the harsh diplomatic warning as a grim treaty that may at least spare her sisters from outright imperial extermination.",
                        "next": "b3_a12_e22",
                    },
                    {
                        "text": "Pride flashes in Jessica's emerald eyes as she replies that the Sisterhood outlasted Corrino empires before Arrakis was ever named and will still be reading signs long after your shell turns to dust.",
                        "next": "b3_a12_e20",
                    },
                    {
                        "text": "Delivering an ultimatum to Wallach IX through your own grandmother cuts the last soft cord between family and state, leaving Stilgar listening outside the curtain in sober, hushed awe.",
                        "next": "b3_a12_e21",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Let Duke Leto's quiet voice speak one parting sentence through your inner council to ease Jessica's lifelong grief.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "At the unmistakable gentleness of her dead Duke's private Caladan phrase, Jessica falls softly to her knees weeping clean tears and seals her horrified, loving blessing upon your living carapace.",
                        "next": "b3_a12_e20",
                    },
                    {
                        "text": "Jessica recoils violently with Reverend Mother terror, striking the cedar wall and demanding you never again summon her dead beloved like a conjurer's trick inside a pre-born skull.",
                        "next": "b3_a12_e21",
                    },
                    {
                        "text": "Letting your grandfather comfort her grants Jessica peace before her return to Caladan, yet you feel the dangerous pull of ancestral voices murmuring inside your skull—warning how gently possession begins.",
                        "next": "b3_a12_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e13",
        "title": "Stilgar's Crysknife at Your Feet",
        "prose": (
            "Woodsmoke from the rebels' desert bivouac clings to Naib Stilgar's patched jubba as he kneels inside the scarred audience chamber, memory of Duncan Idaho's forced duel weighing gray beneath his sunken eyes. "
            "With trembling reverence he lays his unshielded milk-white crysknife flat across the cracked porphyry tiles where your inhumanly heavy heels have scored faint lines in stone. "
            "Princess Irulan watches silently from the doorway while old Stilgar asks whether Fremen freedom survived the death of Alia's Regency—or merely traded one imperial collar for another."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Lift Stilgar gently to his feet and return his crysknife, telling him his long desert watch has finally earned peace.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar blinks back rare moisture as your small shimmering hands close his weathered fingers around the warm ivory hilt, restoring Sietch Tabr's proudest Naib from broken executioner back to elder guardian.",
                        "next": "b3_a12_e21",
                    },
                    {
                        "text": "The grizzled Naib shakes his head stubbornly before rising, insisting that a Fremen who slew Duncan Idaho to save Tabr's children cannot simply retire while canals drown the last wild dunes.",
                        "next": "b3_a12_e22",
                    },
                    {
                        "text": "Honoring Stilgar's faithful service brings quiet relief to Irulan's face, yet your prescient sight already sees his descendants degenerating into costumed Museum Fremen playing war dances for palace visitors.",
                        "next": "b3_a12_e17",
                    },
                ],
            },
            {
                "text": "Accept Stilgar's blade as formal oath-bond and name him first Chancellor of the Transition until your new order holds firm.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Trained for decades to shoulder whatever burden Muad'Dib's house lays upon him, Stilgar bows his scarred forehead and steadies the wavering southern sietches under one trusted desert name.",
                        "next": "b3_a12_e22",
                    },
                    {
                        "text": "Irulan warns softly after Stilgar departs that binding a straight-speaking tribal Naib to palace ledgers repeats Paul's worst error—crushing an honorable sandrider beneath imperial paperwork.",
                        "next": "b3_a12_e17",
                    },
                    {
                        "text": "Taking Stilgar's crysknife secures instant compliance across the rebel fedaykin, yet the quiet flicker of resignation in his dark eyes confirms you just finished converting a free friend into a creature.",
                        "next": "b3_a12_e21",
                    },
                ],
            },
            {
                "text": "Tell Stilgar frankly that the old Fremen way is dying with the desert and beg him to forgive what you must do to Arrakis.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stark honesty pierces far deeper than imperial flattery; Stilgar draws a slow steadying breath and murmurs that at least Chani's son speaks truth without hiding behind Qizarate velvet.",
                        "next": "b3_a12_e17",
                    },
                    {
                        "text": "Hearing you concede the death of the open erg brings fierce desert fire back into Stilgar's sunken eyes; he swears aloud that if water kills Shai-Hulud, his tribes will break every canal themselves.",
                        "next": "b3_a12_e21",
                    },
                    {
                        "text": "Asking an old warrior to forgive the coming greening leaves Irulan silent in the archway—aware that you are already mourning a desert world while simultaneously preparing to starve the galaxy of its spice.",
                        "next": "b3_a12_e22",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Recite the ancient pre-jihad water-oath of Sietch Tabr word for word, swearing that a final reserve of pure desert shall never vanish.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The forgotten sandrider litany rings with uncanny authenticity from your throat; Stilgar strikes chest and brow in ecstatic reverence, envisioning a walled desert sanctuary surviving even through green centuries ahead.",
                        "next": "b3_a12_e21",
                    },
                    {
                        "text": "Even while moved by the sacred Tabr oath, Stilgar frowns sharply at the phrase 'final reserve', realizing a single walled Sareer is merely a museum cage compared to the unbounded erg of his youth.",
                        "next": "b3_a12_e22",
                    },
                    {
                        "text": "Promising one preserved desert patch comforts Stilgar's aching conscience today, yet only you know the austere truth: that solitary dry basin will become the Citadel terrace from which the last Worm rules.",
                        "next": "b3_a12_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e14",
        "title": "The Spice-Chokehold of the Guild",
        "prose": (
            "Orange melange vapor seeps from the sealed breathing collars of three Spacing Guild emissaries and two gaunt CHOAM factors crowding the repaired bronze dais. "
            "Their spies have already counted the dying sandworm blooms along the greening shield wall; panic trembles beneath their polite diplomatic bow as Irulan reads the imperial reserve ledgers aloud. "
            "They come hoping to strike a quiet cartel bargain with a nine-year-old boy—unaware that your crystalline eyes have already priced every Heighliner in the known universe."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Inform the Guild factors calmly that every remaining gram of melange now belongs solely to your personal imperial hoard.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The senior Guild representative's amber visor fogs instantly with shock as he grasps the hydraulic trap: without wild worms, your private stockpiles reduce the proud Spacing Guild to begging servants overnight.",
                        "next": "b3_a12_e22",
                    },
                    {
                        "text": "CHOAM directors stiffen in outraged defiance, threatening immediate orbital embargo over Arrakeen until Irulan calmly reminds them that starving Arrakis kills their own Navigators inside sixty days.",
                        "next": "b3_a12_e17",
                    },
                    {
                        "text": "Clamping an iron hand upon interstellar travel guarantees three thousand years of enforced stillness, yet you already hear Ixian engineers humming quietly in dark workshops—plotting the machines you secretly want them to invent.",
                        "next": "b3_a12_e18",
                    },
                ],
            },
            {
                "text": "Offer the Guild and CHOAM a measured ecological treaty that halts northern canal expansion in exchange for disarmament.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Relief washes transparently across the Guild envoys' guarded postures as they rush to countersign your water-ration charter, binding interstellar commerce peacefully to your young regency's first decree.",
                        "next": "b3_a12_e17",
                    },
                    {
                        "text": "Hardline Arrakeen planters outside the chambers protest loudly that halting the canals betrays Liet-Kynes's green paradise just to appease pale spice addicts hiding in orbital tanks.",
                        "next": "b3_a12_e18",
                    },
                    {
                        "text": "Granting the Guild breathing room stabilizes the spice price through autumn, yet Irulan notes sharply that cozy commercial treaties breed the exact stagnant complacency your Golden Path exists to shatter.",
                        "next": "b3_a12_e22",
                    },
                ],
            },
            {
                "text": "Challenge the Guild emissaries openly to fund Ixian navigation machines if they truly wish to escape Arrakis forever.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The audacious heresy jolts the Guild envoy backward half a step, planting a luminous dangerous seed in his terrified mind—that breaking the Butlerian taboo may be the Guild's only exit from extinction.",
                        "next": "b3_a12_e18",
                    },
                    {
                        "text": "Shocked CHOAM delegates hiss the ancient Butlerian prohibition against thinking machines, accusing you of inviting religious revolt across every devout planet in the Landsraad.",
                        "next": "b3_a12_e22",
                    },
                    {
                        "text": "Whispering of mechanical navigation while seizing their spice supply looks like contradiction to Irulan, yet every word serves one long design: forcing humanity to outgrow both melange and single-planet chains.",
                        "next": "b3_a12_e17",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Mirror the exact blind fog of a Guild Navigator's tank back into their minds, revealing your total command over interstellar sight.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "You name the exact coordinates of three secret Guild spice-caches before the envoys can blink; trembling behind orange breath-masks, they drop to one knee and yield every orbital route to your seal.",
                        "next": "b3_a12_e22",
                    },
                    {
                        "text": "Pushing your prescient beam directly against the Navigators' muted orbital veil sparks a blinding migraine behind your temples, forcing you to steady your shimmering palm against the bronze rail.",
                        "next": "b3_a12_e17",
                    },
                    {
                        "text": "Demonstrating supreme oracle dominance wins immediate surrender from the Guild, yet it also confirms their gravest fear—driving them secretly toward Tleilaxu tanks and Ixian no-rooms to hide from your eyes.",
                        "next": "b3_a12_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e15",
        "title": "Exorcising the Ghost of Giedi Prime",
        "prose": (
            "Before St. Alia's broken body is sealed inside its water-shroud for Sietch Tabr's deathstills, silence settles over the empty stone chapel where Lady Jessica keeps private vigil. "
            "Inside your own crowded genetic corridor, a sudden greasy wave of glee surges forward—Baron Vladimir Harkonnen's surviving memory-echo rising from your shared chromosomes to boast that every god-tyrant is merely a Harkonnen wearing finer philosophy. "
            "Behind your ribs, ancient Pharaoh Harum steps calmly forward among your inner council to answer him."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Turn Harum's austere inner council squarely against the Baron's shade and wall him inside silent ancestral quarantine forever.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ten thousand disciplined ancestors lock shields behind Harum's serene authority, thrusting Vladimir Harkonnen's sneer back into voiceless obsidian darkness while your outward breathing never misses a beat beside Jessica.",
                        "next": "b3_a12_e17",
                    },
                    {
                        "text": "The Baron lashes venomously across your optic nerves before the mental gates slam shut, leaving a sudden pale tremor across your lips that makes Jessica start forward in tense alarm.",
                        "next": "b3_a12_e18",
                    },
                    {
                        "text": "Imprisoning the Baron proves your inner coalition is far stronger than Alia's lonely fortress, yet locking any ancestor away reminds you that vigilance must never sleep for three thousand five hundred years.",
                        "next": "b3_a12_e19",
                    },
                ],
            },
            {
                "text": "Study Vladimir Harkonnen's cold predatory cunning without flinching so you understand every cruelty your coming reign must never imitate.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Treating the Baron strictly as a clinical specimen of feudal rot strips away his demonic glamour, letting you distill pure strategic clarity without yielding a single drop of sovereign selfhood.",
                        "next": "b3_a12_e18",
                    },
                    {
                        "text": "Lingering too close to his mocking amusement briefly colors your tone with dry Giedi Prime cynicism, earning a sharp, horrified glance from Jessica across Alia's candlelit bier.",
                        "next": "b3_a12_e19",
                    },
                    {
                        "text": "Dissecting your monstrous grandfather reveals an uncomfortable kinship: he crushed men for pleasure while you will crush stagnation for survival—and future historians may struggle to tell the pain apart.",
                        "next": "b3_a12_e17",
                    },
                ],
            },
            {
                "text": "Confess openly to Jessica beside Alia's bier that the Baron's voice still echoes inside your blood, asking for her witness.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your candid humility tears through Jessica's Reverend Mother dread; she lays two steady fingers against your temple and joins her iron prana-bindu focus to yours until the chapel grows completely still.",
                        "next": "b3_a12_e19",
                    },
                    {
                        "text": "Hearing Vladimir Harkonnen still knocks at your own inner door turns Jessica's face bloodless with terror, convincing her for one awful moment that the Sisterhood's worst nightmare has doubled.",
                        "next": "b3_a12_e17",
                    },
                    {
                        "text": "Sharing the secret with your grandmother wins an honest ally beside Alia's shroud, yet you know Jessica will carry that fearful knowledge all the way back to Caladan's stormy shores.",
                        "next": "b3_a12_e18",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Convene the full parliamentary treaty of Harum, Paul, and Chani to bind every predatory ancestor beneath one unbroken Atreides oath.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Ancient river-king, blind desert prophet, and fierce Sietch Tabr warrior join hands inside your mind's deep hall; the Baron's laughter shrivels into harmless dust beneath their balanced sovereign harmony.",
                        "next": "b3_a12_e17",
                    },
                    {
                        "text": "Balancing three titanic personalities simultaneously against the Baron strains your nine-year-old temples to the brink of blackout, leaving beads of dark spice-sweat glistening along your pearlescent hairline.",
                        "next": "b3_a12_e18",
                    },
                    {
                        "text": "Forging an enduring inner parliament saves you completely from Alia's Abomination, yet you suddenly sense how crowded eternal life will become—never truly alone, yet never again merely one mortal soul.",
                        "next": "b3_a12_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e16",
        "title": "The Preacher's Shroud on the Steps",
        "prose": (
            "Violet dusk settles softly over Arrakeen's swept plaza where the blind Preacher fell beneath a zealous priest's blade only hours ago. "
            "Wrapped now in coarse unbleached desert linen inside an unmarked side cloister, Paul Muad'Dib's slender body smells faintly of deep-erg sand and dry creosote. "
            "Naib Stilgar grips his hood in raw, quiet grief while Lady Jessica stands dry-eyed beside the stone slab, waiting for you to decide whether the universe shall ever learn whom the Temple murdered."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Return your father's unmarked body silently to the deep erg so the Preacher's final heresy dies clean of shrine and priesthood.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica whispers a quiet benediction over her son's scarred brow while Stilgar lifts the light linen shroud gently into his weathered arms, honoring Usul with the desert anonymity he begged for.",
                        "next": "b3_a12_e18",
                    },
                    {
                        "text": "Rumors already racing through Arrakeen's alleys refuse to stay buried; angry pilgrims batter at the outer cloister gates demanding to kiss the golden sandals of the martyr they suspect was Muad'Dib.",
                        "next": "b3_a12_e19",
                    },
                    {
                        "text": "Hiding your father's body protects his last honest words from Qizarate relic-sellers today, yet both you and Jessica know mystery feeds legends twice as fiercely as marble tombs ever could.",
                        "next": "b3_a12_e20",
                    },
                ],
            },
            {
                "text": "Proclaim aloud that Paul Muad'Dib returned to denounce his own empire and died trying to wake mankind from blind worship.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear ringing proclamation breaks the Qizarate monopoly in a single evening; stunned crowds weep openly across the square as they finally hear the Prophet himself condemning blind fanaticism.",
                        "next": "b3_a12_e19",
                    },
                    {
                        "text": "Stilgar bows his head in stunned heartbreak, struggling to reconcile the proud desert messiah who led his youth with a ragged blind heretic slain on his own sister's temple steps.",
                        "next": "b3_a12_e20",
                    },
                    {
                        "text": "Telling the unvarnished truth honors Paul's desperate courage, yet Jessica's weary sigh proves painfully prophetic—within an hour, opportunistic clerics are already rewriting his heresy into a new sacred scripture.",
                        "next": "b3_a12_e18",
                    },
                ],
            },
            {
                "text": "Keep vigil alone beside Paul's shrouded face for one silent hour to tell your father why you walked past the brink he feared.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica and Stilgar withdraw quietly beyond the cedar screen; laying one shimmering hand beside Paul's cold cheek, you forgive his mortal refusal and lift the weight he dropped in the dunes.",
                        "next": "b3_a12_e20",
                    },
                    {
                        "text": "Even inside quiet solitude, Paul's memory-echo within your own mind argues stubbornly against the sandtrout hide, mourning the boy who chose three millennia of monstrous solitude over one mortal life.",
                        "next": "b3_a12_e18",
                    },
                    {
                        "text": "Leaving the cloister dry-eyed while dawn nears, you realize you have finally outgrown your father's towering shadow—stepping forward where Paul Muad'Dib turned back in love and terror.",
                        "next": "b3_a12_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e17",
        "title": "Retreat of the Last Wild Makers",
        "prose": (
            "\"They went south like grey Leviathans fleeing a rising tide, and with their passing the oldest freedom of Arrakis withdrew into one boy's skin.\" "
            "—from The Oral History of the Sareer, Book I. "
            "Far beyond Arrakeen's humid poplar belts and brimming concrete qanats, you stand beside Naib Stilgar along a wind-bitten red ridge at violet twilight. "
            "Low damp clouds bruise the northern horizon while far out across the shrinking deep erg, three vast wild sandworms breach in silver-ringed arcs—retreating desperately toward the dry southern waste as rain scent poisons their ancient sea."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Watch the retreating makers in dry-eyed stillness with Stilgar, promising that their species shall sleep safely inside your own living body.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar stares from the distant breaching giants to the pale pulsing cilia gripping your small throat, understanding with hushed tribal awe that Shai-Hulud is not vanishing—merely folding into one living ark.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Grief breaks old Stilgar's reserve as damp twilight wind brushes his scarred cheeks; he refuses to equate one half-human emperor with the roaring wild sovereigns that shaped Fremen souls for millennia.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Promising to carry the makers' seed across three green millennia comforts Stilgar slightly, yet the faint stinging ache along your sandtrout flanks confirms how cruelly the coming wet centuries will hurt you.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
            {
                "text": "Order the southern qanat locks sealed permanently tonight so one untouched corridor of wild dunes survives for the retreating giants.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Relief lights Stilgar's weathered face as courier ornithopters lift instantly toward the pump stations, carving out a sacred arid reserve where the old desert wind will still sing unbroken.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Imperial ecologists warn urgently by comlink that halting the southern moisture cycle now destabilizes northern rainfall and risks dust-famines across three hundred newly planted Fremen settlements.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Saving one wild desert strip delights Fremen traditionalists, yet Jessica later remarks shrewdly that keeping the last dry dunes under your sole lock only sharpens your eventual spice stranglehold.",
                        "next": "b3_a12_e24",
                    },
                ],
            },
            {
                "text": "Let the green rain finish Liet-Kynes's dream without mercy so mankind learns through bitter spice-hunger never to rely on one fragile world.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You watch the distant worm-sign sink beneath rolling dunes without lifting a hand, committing Arrakis decisively to the green transformation that will turn melange into history's sharpest evolutionary whip.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Stilgar drops to one knee clutching dry crimson sand between scarred knuckles, murmuring bitterly that Liet-Kynes never dreamed his green paradise would turn Arrakis into a soft, forgetful garden.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Allowing the wild makers to vanish while your own flesh locks in their biology creates a chilling monopoly: when the last dune greens over, only your dying body will ever return worms to Rakis.",
                        "next": "b3_a12_e24",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Strike the sandstone ledge with a slow maker-rhythm to bid Shai-Hulud farewell in the oldest tongue of the deep bled.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Miles away across darkening crimson troughs, the largest grandfather worm pauses its flight and lifts its silver-rimmed maw toward your ridge in thundering resonant answer before vanishing into the deep south.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Answering tremors race through the ridge rock directly into your sandtrout-fused soles, flooding your nine-year-old mind with vast alien desert nostalgia so fierce you nearly lose human speech.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Hearing wild Shai-Hulud answer your skin as kin reduces Stilgar to hushed reverence—the exact moment Fremen legend ceases calling you Muad'Dib's boy and begins whispering of the Worm Who Is God.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e18",
        "title": "Tightening of the Living Carapace",
        "prose": (
            "Night dew mists the highest terrace of Arrakeen's Keep, stinging like fine glass needles wherever humid vapor touches the pale living skin fused across your chest and hands. "
            "Inside your veins, microscopic sandtrout cilia drink excess water and weave tougher, denser plates over human bone. "
            "Lady Jessica and Princess Irulan wait quietly inside the lantern-lit archway behind you while you confront the quiet somatic truth: already human touch feels muffled, and within a lifetime no mortal embrace will ever reach your heart."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_DesertWay",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Welcome the tightening symbiosis completely, letting the sandtrout seal away mortal fragility so your body endures three thousand five hundred years.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Warm cinnamon resilience surges smoothly beneath your ribs as the living membrane locks permanently into metabolic harmony, arming your young spirit for the long lonely millennia awaiting beyond the parapet.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "A violent spasm of cellular fusion forces a hoarse, inhuman hiss from your throat, bringing Jessica rushing into the mist only to halt abruptly at the sight of scales knitting over skin.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Accepting the sealing skin ends your fear of poison and daggers forever, yet standing alone in the damp night breeze you feel the first chill of eternity—knowing everyone you love will grow old and die.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
            {
                "text": "Slow the cellular knitting through fierce Bene Gesserit prana-bindu control to preserve your human hands and voice as long as flesh allows.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Disciplined nerve control holds the pearlescent tide back along your wrists and jaw; Jessica recognizes her own prana-bindu mastery at work and watches with fierce, bittersweet maternal pride.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Fighting the symbiotic hunger burns fierce dry fever across your bloodstream, leaving your knuckles raw and stinging while the sandtrout insistently reclaim every millimeter you surrender in sleep.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Preserving your boyish face buys precious decades of ordinary speech with Ghanima and Farad'n, yet Irulan notices how tightly your jaw clenches—aware you are merely delaying an irreversible tidal wave.",
                        "next": "b3_a12_e24",
                    },
                ],
            },
            {
                "text": "Step back into the warm lantern light to press your still-human forehead briefly against Irulan's hand in quiet farewell to ordinary touch.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan does not flinch from the strange silken firmness beneath your brow; she cradles your face with steady maternal tenderness, granting the future God Emperor one unhurried moment of simple human warmth.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Even gentle skin-oil on Irulan's fingers triggers an involuntary reflex across your cheek scales, making both of you pull apart sadly as biology draws its hard new border between you.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Cherishing one quiet touch before the carapace hardens leaves Jessica silently weeping in the archway—realizing the cruelest weapon of the Golden Path is not tyranny over strangers, but hunger for lost tenderness.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Attune your inner water-discipline directly to the sandtrout colony so symbiosis serves your sovereign will rather than dulling awareness.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Deep desert equilibrium settles cleanly between human mind and sandtrout hide; the stinging dew quiets instantly as millions of tiny linked organisms bow to one lucid, unyielding Atreides consciousness.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Merging your nervous awareness so fully with the colony pulls a sudden wave of ancient worm-dreaming across your thoughts, making the palace lanterns flicker like distant pale stars above silent sand.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Mastering the symbiosis turns transformation into chosen art rather than blind mutation—ensuring that even when you weigh four tons upon a royal cart, a poet's aching memory still breathes inside.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e19",
        "title": "The First Decree of the Fish Speakers",
        "prose": (
            "Torches crackle along the basalt parade ground where disarmed Sardaukar veterans and restive Fremen fedaykin eye one another across stacked spears. "
            "Naib Stilgar stands beside Princess Irulan studying the tense male ranks—trained for generations to measure honor through raids, duels, and blood-feuds that once torched sixty-one billion lives. "
            "Watching their stiff predatory postures, a radical architecture crystallizes behind your eyes: dismantling all male standing armies forever and raising instead a disciplined sisterhood of daughters and mothers to keep your peace."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Issue your first military edict dissolving male standing legions and summoning young women from every sietch to form an order of peacekeepers.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan catches the deep sociological brilliance of your edict at once, recognizing that an army rooted in preservation rather than adolescent rivalry can hold a million worlds without igniting another Jihad.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Shocked muttering ripples through both Sardaukar officers and Fremen warriors alike; Stilgar frowns deeply at the hearth-breaking decree, wondering aloud what wounded pride will do to idle fighting men.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Naming your coming legions the Fish Speakers plants the exact seed of your three-millennia Peace—yet even as you draft their vows, you foresee how fierce devotion can turn protectors into zealots.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
            {
                "text": "Blend disarmed Sardaukar instructors with loyal Fremen veterans under Stilgar to build a restrained mixed gendarmerie.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar nods in sober relief at an order he understands; old enemies salute beneath one hawk-and-lion banner, quieting immediate unrest throughout Arrakeen's garrison quarters before dawn.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Within minutes a drunken duel flares between a Corrino centurion and a Tabr scout behind the barracks wall, proving how easily traditional male regiments slide back toward private blood-score.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Keeping conventional soldiers buys calm this winter, yet Irulan privately notes that armed fraternities always grow bored in peacetime and eventually turn their blades against either citizens or throne.",
                        "next": "b3_a12_e24",
                    },
                ],
            },
            {
                "text": "Strip all off-world garrisons of heavy weapons completely and return the Fremen legions to civilian water-stewardship across the sietches.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tired fedaykin who spent twelve bloody years burning distant skies weep openly as they stack their maula rifles and turn homeward toward wives, orchards, and the quiet dust of Tabr.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Irulan cautions sharply that disarming the Imperium completely without raising a replacement force invites opportunistic Great Houses and Tleilaxu raiders to test Arrakis within a single standard year.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Sending soldiers home honors Chani's dream of ordinary peace, yet your cold prescient calculus warns that an unarmed empire cannot survive long enough to teach humanity the lesson of the Golden Path.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
            {
                "text": "[VOICE] Address the torchlit courtyard with the calm authority of ten thousand remembered mothers, turning martial swagger into quiet guardianship.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Warm resonant harmonics flow across the basalt square like desert dusk after storm; seasoned warriors lower their eyes in sudden humbled stillness while young Fremen daughters step forward unbidden to swear your new covenant.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Bending two thousand armed minds at once strains your vocal cords until copper taste touches your tongue, while Irulan watches with chill awe at a Voice power surpassing Wallach IX's highest Reverend Mothers.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Birthing the Fish Speakers with one resonant speech secures peaceful discipline across the Imperium, yet you already hear the distant ecstatic cry of 'Siaynoq!' echoing down thirty-five centuries toward a rain-slick bridge.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e20",
        "title": "Irulan's Final Chronicle of the Twins",
        "prose": (
            "Amber oil light glows across stacks of ridulian scrolls inside the quiet archive where Princess Irulan spent two decades chronicling a blind Messiah's rise and fall. "
            "With Alia gone and Ghanima safely betrothed to Farad'n, Irulan lays her golden imperial signet gently beside her stylus and studies your luminous, unblinking eyes. "
            "Lady Jessica waits silently near the colonnade as Irulan asks what title she should inscribe at the head of your reign—remembering the laughing child she once tucked beneath quilts in Sietch Tabr."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Tell Irulan to write simply of the Tyrant who loved humanity fiercely enough to let every planet hate his name.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's steady fingers tremble once before setting ink to crystal, honoring the terrible honesty of a boy who asks history for condemnation rather than the hollow hymns that choked his father.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Jessica protests softly from the doorway that inviting universal hatred corrupts both ruler and ruled alike, urging Irulan to record mercy and statesmanship rather than deliberate infamy.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Dictating your own infamy in advance brings sad wonder to Irulan's amber gaze—she realizes no emperor in Corrino history ever planned his own eventual overthrow with such patient, loving precision.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
            {
                "text": "Ask Irulan to preserve the human story of two Tabr twins playing in the dusk before politics swallowed their childhood.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A tender, genuine smile warms Irulan's tired face; she begins writing of laughter beneath Tabr's carpets and spice-candy crumbs, giving future millennia one quiet window into the boy inside the worm.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Writing of innocent childhood while sandtrout plates glimmer along your collar proves too bittersweet for Irulan, who pauses to dab away a quiet tear before sealing the crystal folio.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Preserving your mortal boyhood delights Jessica in the colonnade, yet you smile sadly—knowing future scholars will dismiss Irulan's tender anecdotes as pious palace invention once your body grows monstrous.",
                        "next": "b3_a12_e24",
                    },
                ],
            },
            {
                "text": "Pass Irulan's stylus gently to Farad'n's new office and invite her to retire in honor beside Jessica on Caladan's green coast.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan inclines her silver-gold head with deep Corrino grace, choosing instead to stay beside Ghanima and Harq al-Ada until her pen naturally runs dry—grateful at last to serve out of choice rather than coercion.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Mistaking your gentle kindness for quiet dismissal, Irulan stiffens briefly with wounded imperial pride before your patient gaze reassures her that her long redemption is wholly seen and honored.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Freeing Shaddam IV's eldest daughter from palace captivity closes a twenty-eight-year circle of grief, leaving Jessica marveling at how mercy and mercilessness share the same quiet chamber inside your heart.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e21",
        "title": "Farewell to Caladan's Daughter",
        "prose": (
            "Dawn wind lifts dust curls across Arrakeen's private shuttle apron where a silver Caladan lighter idles with blue drive-coils humming softly. "
            "Lady Jessica pauses halfway up the boarding ramp beside old Naib Stilgar's honor guard, black Bene Gesserit cloak snapping against the pale morning sky. "
            "Everything the Sisterhood bred for ninety generations stands before her in a nine-year-old child sheathed in living desert armor—beyond her mastery, beyond Wallach IX's plans, and yet still bearing Duke Leto's dark, haunting eyes."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Golden_Path",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Send Jessica home to Caladan's rain-washed cliffs with Gurney's memory and your promise never to summon her back to blood.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica touches two fingers softly to her lips and then toward your shimmering brow—a quiet Caladan blessing free of Sisterhood intrigue—before vanishing into the silver hatch bound for ocean rain.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Even at the shuttle door, Jessica warns one last time that leaving Arrakis without a Bene Gesserit counterweight leaves you wholly alone inside an absolute throne no mind can safely bear.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Watching the silver lighter climb into violet sky tears one final mortal seam open inside you; Stilgar stands beside you in hushed sympathy, knowing you will never look upon her living face again.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
            {
                "text": "Charge Jessica with warning Wallach IX that your coming Peace will ration their melange until they learn humility.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica absorbs the stark political message with cool Reverend Mother composure, bowing once to the new Emperor of the Known Universe while silently computing how her Sisterhood must adapt to survive.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Cold flash of old rebellion lights Jessica's green eyes; she reminds you sharply that she broke Wallach IX's orders once out of love for a Duke, and no grandson should mistake her for a mere courier.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Turning your final farewell into a warning for Wallach IX preserves crisp imperial authority, yet as the ramp seals shut you feel the bitter emptiness of letting strategy steal your last goodbye.",
                        "next": "b3_a12_e24",
                    },
                ],
            },
            {
                "text": "Ask Jessica to teach Caladan's quiet ocean memory to Gurney and the old retainers so something green and unafraid outlives this desert.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica smiles through unshed salt water, promising to keep the sea-wind lamps lit atop Castle Caladan's keep for the boy who traded green surf for three millennia of dry sand.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Stilgar mutters darkly under his breath beside the apron blast-wall that oceans make men soft and forgetful, earning one crisp amused glance from Jessica before the boarding hatch swings closed.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Entrusting Caladan's memory to your grandmother anchors one living harbor in your thoughts—even though your prescient sight already knows three thousand years will sweep castle, sea-wall, and retainers to dust.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
            {
                "text": "[VOICE] Speak a single warm cadence pitched solely to the proud concubine who defied the Sisterhood out of love, thanking her for choosing life.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Your luminous, uncoercive harmonic dissolves twenty-eight years of guilt over Paul, Alia, and the Jihad; Jessica descends two steps to kiss your pearlescent crown in trembling, fearless grace before departing.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Recognizing Bene Gesserit Voice aimed even lovingly at her own heart makes Jessica stiffen instinctively, flashing a stern warning glance that reminds you never to play music upon your grandmother's nerves.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Honoring Jessica's ancient disobedience closes the Sisterhood's breeding chapter with poetic symmetry: humanity will survive Kralizec only because one woman once broke the rules for love.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e22",
        "title": "The Hidden Horizon of Kralizec",
        "prose": (
            "Above Arrakeen's quiet predawn roofs, you stand alone upon the highest wind-scoured spire and open your prescient sight past the dying dunes, past the Guild's frantic negotiations, straight into the cold silver void your father fled. "
            "There waits Kralizec—the Typhoon Struggle—where autonomous Ixian hunter-seekers scour every predictable world until human breath vanishes from the cosmos forever. "
            "Only one narrow gleaming ridge crosses that abyss: three thousand five hundred years of unbearable stagnation until humanity explodes beyond every oracle's reach."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Accept the terrible arithmetic of Kralizec completely and lock your will onto starving mankind into an unstoppable future Scattering.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every competing future collapses into one crystal ridge beneath your gaze; you embrace the role of humanity's last necessary predator so no thinking machine or single prophet can ever cage the species again.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Staring straight into the metallic extinction wave floods your nine-year-old chest with icy nausea, reminding you how many billions of ordinary peaceful lives must chafe beneath your long enforced stillness.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Choosing the Predator's Peace resolves every doubt in your bones, yet an austere paradox remains: to make men love wild chaos forever, you must first become the most suffocating order they ever endured.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
            {
                "text": "Vow instead to smash Ixian and Tleilaxu laboratories ruthlessly now so Kralizec's hunting machines are never forged at all.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Immediate fleet orders draft themselves cleanly in your head, sealing off Ixian shipyards and Tleilaxu tanks under iron orbital quarantine before forbidden automata can ever spark to life.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Even as you map the preemptive crackdown, your oracle sight shows suppressed invention merely festering deeper underground—proving a permanent police state only delays extinction by a few fragile centuries.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Choosing eternal surveillance over wild Scattering tempts every cautious ruler inside your ancestral library, warning how easily protective fear freezes living humanity into a glass museum.",
                        "next": "b3_a12_e24",
                    },
                ],
            },
            {
                "text": "Close the prescient eye deliberately and trust human improvisation to outlive dark forecasts without any emperor scripting their destiny.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shutting off the blinding silver glare restores the crisp morning scent of cinnamon dust and cold stone; choosing humility feels like drawing fresh mountain air after years inside a locked vault.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Dark warnings from a thousand ancestral strategists clamor instantly behind your eyes, accusing you of repeating Paul's tender cowardice while the extinction clock ticks silently toward zero.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Refusing prescient tyranny honors free will in its purest sense—yet even as you lower your hands from the parapet, the sandtrout carapace around your ribs hums quietly, refusing to let you stay ordinary.",
                        "next": "b3_a12_e24",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Hold your oracle gaze fixed just at the boundary of future no-rooms and unseen bloodlines, choosing blindness as your highest gift.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "At the farthest horizon beyond three thousand five hundred years, bright blank gaps shimmer across the starry web—worlds and Atreides daughters forever invisible to your eye, proving the Golden Path truly opens freedom.",
                        "next": "b3_a12_e23",
                    },
                    {
                        "text": "Stretching oracle vision across thirty-five centuries bleeds salt tears across your cheeks as you witness your own lonely death upon a burning bridge over rushing water—and still refuse to blink away.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Welcoming the future void where even your own sight fails transforms prescience from a prison into a doorway—confirming that the greatest oracle must dedicate his reign to making oracles obsolete.",
                        "next": "b3_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a12_e23",
        "title": "The Three-Thousand-Year Oath",
        "prose": (
            "\"I am the predator who teaches the flock how to scatter beyond the reach of any single night; remember my cruelty only long enough to never need another god.\" "
            "—from The Stolen Journals, Opening Entry. "
            "First amber dawn spills over the shattered bronze spire of Arrakeen's Keep as Stilgar, Irulan, Ghanima, Farad'n, and silent Fremen witnesses gather beneath the pale desert sky. "
            "Far southward, the last faint vibration of wild Shai-Hulud fades beneath cooling sand while living sandtrout plates seal shut around your small ribs. "
            "Before every memory coiled inside your skull, you speak the Oath of the Golden Path and commit the Imperium to its final horizon."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Swear the full three-thousand-five-hundred-year Oath of the Golden Path, binding flesh and empire to the living Worm's metamorphosis.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear nine-year-old voice carries across the sunlit battlements like ringing desert flint; Ghanima bows in quiet grief, Farad'n raises his stylus, and the long reign of the God Emperor begins.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "A hushed shiver passes across Stilgar's watching tribesmen as your pearlescent hands catch morning fire, realizing in sudden solemn chill that the boy before them has stepped forever outside human time.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Sealing the millennia-long vow closes every mortal exit behind you—trading friendship, touch, and ordinary death for one fierce, unspoken hope that distant stars will someday overflow with free, unseen children.",
                        "next": "b3_a12_e24",
                    },
                ],
            },
            {
                "text": "Swear a constitutional compact with Harq al-Ada and Ghanima, tempering imperial power through honest history and shared mortal counsel.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n and Ghanima step cleanly to either side of your stone dais while Irulan inscribes the first balanced charter of the new era, wedding Corrino law to Atreides restraint beneath golden sunrise.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Old desert warriors mutter softly behind Stilgar's back that written charters crumble faster than dry mud unless backed by a single terrifying will strong enough to break Great Houses in half.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Binding yourself to shared mortal counsel honors Jessica's proudest hopes for her grandchildren—even as the living sandtrout plates along your collarbone remind you how swiftly mortal counselors turn to dust.",
                        "next": "b3_a12_e24",
                    },
                ],
            },
            {
                "text": "Dedicate your reign first to the living desert and free sietches, swearing never to let palace pride silence Fremen water-discipline.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar strikes his crysknife hilt against his breastplate in fierce proud salute, leading every Tabr veteran along the wall in the low desert chant that first crowned Muad'Dib under twin moons.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Farad'n listens with polite archival skepticism, well aware that a single arid sanctuary cannot stop the northern rainclouds already sweeping green across Arrakis's ancient dust-seas.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Honoring the Fremen spirit at dawn preserves their proud dignity in living memory, even as your deep prescient vision watches the free desert tribes slowly dissolve into myth across coming centuries.",
                        "next": "b3_a12_e24",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Speak Secher Nbiw aloud into the rising dawn, harmonizing Harum's inner council, the desert makers, and the far unseen Scattering.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "The ancient syllables resonate through stone, sandtrout skin, and ten thousand silent ancestors simultaneously; every witness on the battlement falls utterly still as the true Secher Nbiw ignites across the Imperium.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "Speaking the golden convergence aloud sends a scorching flash of three millennia's sorrow straight across your ribs, leaving Ghanima gripping your shoulder fiercely while your shimmering gaze holds the bright eastern sun.",
                        "next": "b3_a12_e24",
                    },
                    {
                        "text": "At that luminous dawn threshold, Paul's tragedy, Alia's fall, and Jessica's terror align into one austere equilibrium—launching Book III's final reckoning straight toward the hidden horizons awaiting beyond this gate.",
                        "next": "b3_a12_e24",
                    },
                ],
            },
        ],
    },
]
