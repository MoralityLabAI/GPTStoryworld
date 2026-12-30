#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Book III (Children of Dune) · Arc 02: Alia's Baron, Jessica's Return & The Preacher.

24 bespoke SweepWeave 0.1.9 encounters (b3_a02_e01 .. b3_a02_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b3_a02_e01",
        "title": "The Laughing Voice Behind the Ribs",
        "prose": (
            '"Beware the pre-born who listens for silence, for silence in the ancestral dark is never empty—it is merely the pause before a predator speaks." —From the Secret Glosses of the Azhar Book. '
            "Inside the darkened spice-trance chamber of Arrakeen's Keep, St. Alia grips the carved onyx arms of her regent chair as blue melange incense coils against damp basalt walls. "
            "Millions of ancestral voices clamor like starving insects until a single oily, booming baritone slices cleanly through the riot: Baron Vladimir Harkonnen, laughing inside his granddaughter's skull."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Recite the Bene Gesserit Litany Against Fear aloud to wall off the Baron's booming voice.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's breathing slows into steady prana-bindu intervals as the Sisterhood discipline builds a narrow bulkhead of quiet, forcing the Baron's coarse chuckle back into the dark corridor of memory.",
                        "next": "b3_a02_e09",
                    },
                    {
                        "text": "The ancient words taste hollow on her tongue; Harkonnen mocks every syllable in Jessica's stolen cadence, turning the protective litany into a scalpel that widens the fissure in Alia's pride.",
                        "next": "b3_a02_e10",
                    },
                    {
                        "text": "Outwardly her posture stiffens into serene regency, yet beneath the quiet facade the Baron merely steps back one pace, patiently measuring which fear Jessica's arrival will soon crack open.",
                        "next": "b3_a02_e11",
                    },
                ],
            },
            {
                "text": "Strike a temporary bargain with the Baron to muzzle the screaming ancestral crowd inside her.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Blessed hush rushes across Alia's aching temples as the Baron whips the lesser ghosts into sullen obedience, rewarding her surrender with a frightening, intoxicating clarity that feels almost like peace.",
                        "next": "b3_a02_e10",
                    },
                    {
                        "text": "Even as the clamor ebbs, Alia shudders at the oily warmth spreading through her chest, realizing every moment of relief mortgages another province of her will to Giedi Prime's cruelty.",
                        "next": "b3_a02_e11",
                    },
                    {
                        "text": "Her stewards outside hear only crisp, decisive imperial orders, never guessing that the sudden strategic cunning in their Regent's directives carries the unmistakable ledger-math of a dead Harkonnen overlord.",
                        "next": "b3_a02_e09",
                    },
                ],
            },
            {
                "text": "Extinguish the spice braziers immediately and summon Duncan Idaho to witness her unguarded tremor.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold night drafts sweep the melange fumes from the chamber while Duncan's silvered eyes lock onto Alia's trembling fingers, grounding her briefly in the honest weight of mortal devotion.",
                        "next": "b3_a02_e11",
                    },
                    {
                        "text": "Before the guards can fetch her husband, pride overrides panic; Alia relights the bitter embers and waves the servants away, cursing Duncan's clinical Mentat gaze as an intolerable cage.",
                        "next": "b3_a02_e09",
                    },
                    {
                        "text": "Duncan arrives to find the braziers cold and his wife smiling warmly, yet the sharp scent of adrenal sweat tells his trained senses that a stranger already watched him enter.",
                        "next": "b3_a02_e10",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Anchor Alia's consciousness inside Paul's memory of Caladan seas to starve Harkonnen's foothold.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Salt wind and cold Atreides resolve surge through her inner chamber, drowning the Baron's theatrical snarl beneath the steady tide of a brother who refused to surrender his soul.",
                        "next": "b3_a02_e09",
                    },
                    {
                        "text": "The Baron claws fiercely at the memory of Caladan's cliffs, hissing that Paul abandoned her to a rotting priesthood, leaving Alia weeping furiously between brotherly love and furious resentment.",
                        "next": "b3_a02_e11",
                    },
                    {
                        "text": "The coastal vision holds the Baron at bay for one night, yet it also awakens Paul's sharpest terror—forcing Alia to wonder whether the blind beggar outside bears a living face.",
                        "next": "b3_a02_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e02",
        "title": "A Guild Lighter Over the Shield Wall",
        "prose": (
            "Through humid clouds that no longer belong to the ancient desert, a Guild lighter settles onto the drenched plasteel apron of Arrakeen spaceport. "
            "Lady Jessica steps down the ramp in unadorned black aba, nine years of Caladan salt wind etched cleanly around her green eyes, with Gurney Halleck pacing one half-step behind her shoulder. "
            "Below them, Qizarate priests in gold-fringed robes hold silken canopies against a light drizzle while Fremen veterans watch the soft ceremony with hard, silent disgust."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Wave away the priests' gold canopy and let the unnatural rain strike Jessica's bare face.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Old Fedaykin along the tarmac straighten in sudden recognition as Jessica rejects courtly softness, reminding the damp city that Muad'Dib's mother still weighs every wasted drop of moisture.",
                        "next": "b3_a02_e10",
                    },
                    {
                        "text": "The offended Qizarate chamberlain tightens his velvet sleeves and mutters of heresy, already dispatching whispered runner-notes to Alia's Temple that the Lady Mother returns as an unbowed rival.",
                        "next": "b3_a02_e11",
                    },
                    {
                        "text": "Gurney catches a faint smirk beneath the welcoming captain's beard; the priests expected defiance from Jessica and positioned three concealed observers to measure every eye-flick between her and Duncan.",
                        "next": "b3_a02_e12",
                    },
                ],
            },
            {
                "text": "Accept full Sisterhood protocol at the ramp to signal Wallach IX's watchful authority over Arrakeen.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Temple officials bow stiffly beneath the austere glare of an ordained Reverend Mother, conceding space and silence as Jessica asserts the ancient diplomatic immunities of the Bene Gesserit.",
                        "next": "b3_a02_e11",
                    },
                    {
                        "text": "Beside the baggage sled, Gurney's inkvine scar darkens angrily; he hates seeing his Duke's lady wear the Sisterhood's cold banner on a world bought with Atreides blood.",
                        "next": "b3_a02_e12",
                    },
                    {
                        "text": "The formal posture reassures distant Wallach IX spies on the gantry, even as it convinces Alia's suspicious household that Jessica has returned strictly as an executioner for the Sisterhood.",
                        "next": "b3_a02_e10",
                    },
                ],
            },
            {
                "text": "Step directly toward Duncan Idaho across the tarmac to read his unguarded first-second reaction.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan's iron eyes flash a fraction of a second before his diplomatic mask settles, conveying in one silent glance that Alia's Keep is compromised and his own marriage is hollow.",
                        "next": "b3_a02_e12",
                    },
                    {
                        "text": "Temple guards step briskly between them under the pretext of security escort, breaking the private exchange and forcing Duncan to retreat behind stiff, rehearsed courtesies of the Regency.",
                        "next": "b3_a02_e10",
                    },
                    {
                        "text": "Jessica grips Duncan's wrist warmly while noting the faint tremor of Mentat exhaustion under his skin; he has already begun preparing an escape plan neither of them dares name aloud.",
                        "next": "b3_a02_e11",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch a soft command to the escort captain that exposes who truly writes his orders.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Compelled by harmonic register before his mind can resist, the captain blurts priest Javid's secret checkpoint code, unmasking a shadow chain of command bypassing Stilgar and Duncan alike.",
                        "next": "b3_a02_e10",
                    },
                    {
                        "text": "The officer bites his own lip bloody to fight the vocal hook, glaring back with fanatical fury that warns Jessica how deeply Alia's priests have drilled their household against Voice.",
                        "next": "b3_a02_e12",
                    },
                    {
                        "text": "The guard obeys smoothly and steps aside, yet Gurney spots a pale Tleilaxu courier slipping away into the cargo bays, carrying news that Jessica's legendary Voice remains razor-sharp.",
                        "next": "b3_a02_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e03",
        "title": "The Blind Heretic of the Plaza",
        "prose": (
            '"Religion is the emulation of the adult by the child; when priests sell the water of the desert, they sell the soul of the race." —Recorded on the Steps of Alia\'s Temple. '
            "Beneath colossal green-veined columns, a ragged blind desert wanderer stands propped on a young boy's slender shoulder. "
            "His empty sockets scan the hushed multitude of pilgrims while his hoarse baritone tears through gilded Qizarate orthodoxy, and old Fremen clutch their crysknife hilts in terrified, half-remembered awe."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Forbid the Temple guard from striking him and listen to every syllable of his desert indictment.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar lowers his raised hand as the Preacher's stark desert parables cut through the incense haze, reminding weathered Fedaykin of nights when truth carried no gilded clerical stipend.",
                        "next": "b3_a02_e11",
                    },
                    {
                        "text": "Temple zealots hiss furiously at the restraint, shouting that tolerance of blasphemy invites rebellion across every watered province and weakens Alia's fragile hold over the Landsraad pilgrims.",
                        "next": "b3_a02_e12",
                    },
                    {
                        "text": "The blind man pauses mid-sentence and tilts his scarred head directly toward your silhouette in the crowd, whispering a private Sietch Tabr greeting no vagrant could possibly know.",
                        "next": "b3_a02_e13",
                    },
                ],
            },
            {
                "text": "Order the Qizarate lancers to disperse the square before his voice ignites a city-wide riot.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Armored lancers wedge across the marble pavement, scattering pilgrims down side alleys before the Preacher's dangerous cadence can fracture the Regency's ceremonial peace in the Great Square.",
                        "next": "b3_a02_e12",
                    },
                    {
                        "text": "Three veteran Fremen block the lancers' path with drawn blades, spitting that Arrakeen has sunk lower than Harkonnen Carthag if a blind man cannot speak the old law aloud.",
                        "next": "b3_a02_e13",
                    },
                    {
                        "text": "The boy spirit-guide slips the blind prophet cleanly into a hidden qanat doorway before a single spear lands, leaving Alia's priests grasping only rags while his words multiply in every wineshop.",
                        "next": "b3_a02_e11",
                    },
                ],
            },
            {
                "text": "Send a trusted desert scout to shadow the Preacher's boy back toward the deep erg.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your tracker follows their unhurried sand-walk past the eastern water-locks and returns pale with wonder: the blind wanderer moves through open dunes without fear of giant worms.",
                        "next": "b3_a02_e13",
                    },
                    {
                        "text": "Half a league beyond the city walls, the scout loses their trail in a sudden dust squall and discovers a single carved crysknife mark warning him never to follow again.",
                        "next": "b3_a02_e11",
                    },
                    {
                        "text": "The tracker reports that priest Javid's red-capped informants were already watching the same alley—meaning Alia's inner circle fears the blind man's identity far more than his theology.",
                        "next": "b3_a02_e12",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Probe the shimmer around the blind beggar's silhouette to see why future lines bend away.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Spice-trance clarity tears open a blinding fault line in probability: this ragged man carries the unmistakable gravity well of Muad'Dib, surviving his own desert walk to dismantle his own church.",
                        "next": "b3_a02_e11",
                    },
                    {
                        "text": "Oracle collides with oracle like two mirrors facing in darkness, throwing back a violent migraine that leaves your nose bleeding and your certainty shattered into a hundred forked paths.",
                        "next": "b3_a02_e13",
                    },
                    {
                        "text": "The blind Preacher stiffens on the steps as though struck by an unseen breeze, knowing instantly that someone of his own blood just brushed the shielded edge of his despair.",
                        "next": "b3_a02_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e04",
        "title": "Striped Predators of Salusa Secundus",
        "prose": (
            "Under the metallic grey vault of Salusa Secundus, two lean Laza tigers pace an iron paddock rimmed with wind-bent scrub. "
            "Princess Wensicia leans over the rail in Corrino crimson, smiling tightly as handlers drag cloth dummies drenched in stolen Atreides scent across the gravel and the beasts shred them in silent fury. "
            "Three paces back, young Prince Farad'n watches the slaughter with cool, unblinking distaste, weighing his mother's petty vendetta against the ruin of their fallen House."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Intercept Wensicia's smugglers before the conditioned tigers leave orbit aboard a Guild cargo liner.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your covert port agents flag a disguised biological manifest bound for Arrakeen, exposing the exact Corrino credit channels financing Wensicia's clandestine assassination syndicate across two star systems.",
                        "next": "b3_a02_e12",
                    },
                    {
                        "text": "Wensicia's Sardaukar retainers seal the freight docks early and execute two careless brokers, driving the tiger shipment deeper into blind smuggler routes no imperial customs desk can trace.",
                        "next": "b3_a02_e13",
                    },
                    {
                        "text": "Irulan's secret courier confirms the crates slipped past inspection anyway, yet the manifest carries a second hidden signature suggesting someone inside Alia's own Regency cleared their landing berth.",
                        "next": "b3_a02_e14",
                    },
                ],
            },
            {
                "text": "Leave Wensicia's plot intact so the twins can turn her ambush into a weapon against Corrino.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold statecraft prevails as you calculate how a documented Corrino assassination attempt will break Wensicia's faction forever and force Farad'n into an Atreides constitutional reckoning.",
                        "next": "b3_a02_e14",
                    },
                    {
                        "text": "Irulan recoils from the chill calculus, warning that gambling with nine-year-old children against cybernetically steered predators invites a bloody accident no dynasty can mend afterward.",
                        "next": "b3_a02_e12",
                    },
                    {
                        "text": "Even as you let the trap mature, a quiet Harkonnen parallel emerges: using children as bait for political leverage echoes the very cruelty House Atreides swore to bury on Dune.",
                        "next": "b3_a02_e13",
                    },
                ],
            },
            {
                "text": "Open a clandestine channel to Prince Farad'n through Irulan to separate son from scheming mother.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's cipher reaches Farad'n's private library without Wensicia's knowledge, planting the quiet conviction that his mother's poison-and-fang theatrics will bring Sardaukar extinction rather than restoration.",
                        "next": "b3_a02_e14",
                    },
                    {
                        "text": "Farad'n burns the message unread out of prickly Corrino honor, reluctant to accept diplomatic charity from the conquered sister who married House Atreides's messiah.",
                        "next": "b3_a02_e13",
                    },
                    {
                        "text": "The boy keeps Irulan's sealed historical monograph beneath his mattress; he does not betray his mother yet, but he begins quietly studying Bene Gesserit nerve discipline every midnight.",
                        "next": "b3_a02_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Reconstruct the tigers' sensory conditioning loop to deduce the exact trigger garment Wensicia chose.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cross-indexing Salusan dye imports with Fremen royal gift protocols isolates the bait immediately: ceremonial desert robes woven with micro-encapsulated pheromones calibrated exclusively to Leto and Ghanima.",
                        "next": "b3_a02_e14",
                    },
                    {
                        "text": "The probability tree locks onto three plausible delivery vectors—gift robes, saddle leather, or water flasks—forcing exhaustive counter-screening across Sietch Tabr while Wensicia's launch window narrows.",
                        "next": "b3_a02_e12",
                    },
                    {
                        "text": "Your Mentat projection exposes an unsettling extra variable: Wensicia's handlers used outdated Sietch Tabr spice-scent records supplied recently by an unnamed traitor inside Arrakeen's Temple.",
                        "next": "b3_a02_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e05",
        "title": "Duncan's Mentat Ledger of Treason",
        "prose": (
            "Beneath the echoing vaults of the Regent's wing, Duncan Idaho sits behind a slab of dark basalt covered in ridulian crystal slips. "
            "His Tleilaxu metal eyes catch the amber glow of a single suspensor lamp as he lays out nine months of meticulous observations: shifts in Alia's vocal cadence, secret temple accounts funneled to the smooth-tongued priest Javid, and three loyal Fremen naibs who vanished after questioning her decrees. "
            "Each datum points toward a horror he can barely speak to his own heart."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Audit Javid's hidden spice-tithe accounts together to prove Alia is protecting a corrupt court faction.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Line by line, the siphoned melange manifests expose a shadow treasury underwriting Javid's private informants, giving Duncan hard forensic ammunition he can lay before Stilgar without relying on superstition.",
                        "next": "b3_a02_e13",
                    },
                    {
                        "text": "Two hours into the audit, a temple clerk arrives with Alia's personal seal demanding the crystal slips back, proving her spies already monitor every breath inside Duncan's study.",
                        "next": "b3_a02_e14",
                    },
                    {
                        "text": "The ledgers balance too cleanly on the outer columns; Duncan grimaces as he discovers Javid is not merely skimming coin—he is purchasing pre-spice overdoses tailored for Alia's private altar.",
                        "next": "b3_a02_e15",
                    },
                ],
            },
            {
                "text": "Warn Duncan that political corruption is merely smoke hiding an ancient Bene Gesserit Abomination.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan's shoulders drop an inch in grim relief as the scattered anomalies snap into a single terrifying pattern, confirming that the woman sharing his bed is no longer wholly his wife.",
                        "next": "b3_a02_e15",
                    },
                    {
                        "text": "Loyalty wars fiercely with Mentat logic; Duncan slams his palm onto the stone desk, swearing he will not condemn Paul's little sister to Sisterhood execution on dark ancestral whispers alone.",
                        "next": "b3_a02_e13",
                    },
                    {
                        "text": "Even while accepting your diagnosis, Duncan realizes his own ghola resurrection leaves him doubly blind—he remembers dying for Duke Leto, yet he never met Baron Harkonnen face to face.",
                        "next": "b3_a02_e14",
                    },
                ],
            },
            {
                "text": "Urge Duncan to confront Alia directly tonight before Jessica's arrival hardens every palace faction.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan buckles his short blade with quiet resolve, hoping one honest hour between husband and wife can still summon the brave girl who stood beside him at Sietch Tabr.",
                        "next": "b3_a02_e14",
                    },
                    {
                        "text": "The proposal triggers instant Mentat recoil; Duncan warns that confronting a possessed Regent inside her own fortress will only sign his death warrant and leave the twins unguarded.",
                        "next": "b3_a02_e15",
                    },
                    {
                        "text": "As Duncan leaves the study to seek her chambers, he notices Alia's favorite crystal spy-lens humming faintly behind the ventilation grille—someone has already heard every word of your plan.",
                        "next": "b3_a02_e13",
                    },
                ],
            },
            {
                "text": "[MENTAT] Correlate the vanished naibs' last routes with Alia's trance schedule to isolate the inner puppet-master.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Every purge occurred within six hours of Alia's deepest spice-trance vigils, and each victim died by baroque, mocking cruelty—a behavioral fingerprint straight from Giedi Prime's dead Baron.",
                        "next": "b3_a02_e15",
                    },
                    {
                        "text": "Duncan's metal irises whir softly as the computation completes, his jaw clenching so hard his teeth grind; the certainty hurts worse than any Sardaukar blade he ever took.",
                        "next": "b3_a02_e13",
                    },
                    {
                        "text": "The timeline yields one shocking grace note: twice Alia canceled a purge order at the last second, proving a splinter of her real self still fights inside the dark.",
                        "next": "b3_a02_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e06",
        "title": "Gurney's Baliset in the Sietch Hall",
        "prose": (
            "In a high guest suite overlooking Arrakeen's canal-cut gardens, Gurney Halleck draws his calloused thumb across nine humming baliset strings, playing an old Caladan lament so softly the guards outside hear only wind. "
            "Lady Jessica sits erect on a low cushion, watching the bitter crease beside Gurney's purple inkvine scar deepen. "
            "He murmurs beneath the chords that Wallach IX's secret briefing did not merely send Jessica home to comfort a daughter—it charged her to test Alia and the nine-year-old twins for Abomination."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Confide in Gurney that Jessica will protect her grandchildren even if Wallach IX demands their deaths.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tension melts from Gurney's scarred shoulders as his melody brightens by a half-step; he swears his sword and his hidden smuggler network anew to the living Atreides line.",
                        "next": "b3_a02_e14",
                    },
                    {
                        "text": "Jessica's own Bene Gesserit training catches in her throat; she reminds Gurney grimly that once before she defied the Sisterhood for love, and sixty-one billion graves answered her disobedience.",
                        "next": "b3_a02_e15",
                    },
                    {
                        "text": "Gurney nods gratefully, unaware that Jessica has already weighed a second contingency—testing young Leto in the deep desert through harsher hands than her own if his mind wavers.",
                        "next": "b3_a02_e16",
                    },
                ],
            },
            {
                "text": "Insist that an Abomination on the Lion Throne threatens humanity more than any Sisterhood scheme.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold realism settles over the lamp-lit room as Jessica affirms that mercy toward a possessed Regent is simply cruelty postponed against ten thousand helpless worlds awaiting another Jihad.",
                        "next": "b3_a02_e15",
                    },
                    {
                        "text": "Gurney's fingers mute the strings with a sharp metallic slap; he warns Jessica bitterly that Wallach IX sees human beings as breeding stock while he remembers Alia as a fearless child.",
                        "next": "b3_a02_e16",
                    },
                    {
                        "text": "Even as Jessica defends the Sisterhood's ruthless quarantine law, her fingers tremble faintly inside her black sleeve—for the voice inside Alia belongs to the father Jessica never wished to claim.",
                        "next": "b3_a02_e14",
                    },
                ],
            },
            {
                "text": "Send Gurney incognito into the old smugglers' quarter to verify rumors of a blind desert Preacher.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gurney cases his baliset eagerly, glad for honest fieldcraft over palace intrigue, promising to learn within two nights whether the Preacher is a Tleilaxu hoax or Paul's impossible ghost.",
                        "next": "b3_a02_e16",
                    },
                    {
                        "text": "Jessica hesitates before releasing her fiercest blade from the Keep; sending Gurney into the alleys leaves her nearly alone among Alia's increasingly hostile Qizarate household guards.",
                        "next": "b3_a02_e14",
                    },
                    {
                        "text": "Before slipping out the servant stairs, Gurney pauses to ask what Jessica will do if the blind man truly is her son—and neither of them dares answer in the quiet room.",
                        "next": "b3_a02_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e07",
        "title": "The Baron's First Bargain",
        "prose": (
            "Alone before a tall mirror rimmed in beaten Arrakeen gold, Alia lifts her chin and watches her own mouth curve into an unhurried, sensual sneer that never belonged to Duke Leto's daughter. "
            "Inside her mind, Baron Vladimir Harkonnen lounges like a fat spider in velvet robes, offering exquisite relief from the howling ancestral swarm. "
            "Give him the reins only when enemies press close—Jessica's judging eyes, Stilgar's stubborn desert sermons, Duncan's cold gaze—and he will guard her crown with Giedi Prime perfection."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Smash the gold mirror with a bronze candlestick and refuse every ounce of the Baron's counsel.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silvered glass bursts across the stone floor while the stinging cut across Alia's knuckles drags her back into single, undivided flesh, silencing the Baron's smug laughter in sharp physical pain.",
                        "next": "b3_a02_e15",
                    },
                    {
                        "text": "A hundred jagged shards reflect her face back in fractured multiplicity, and the Baron applauds mockingly from inside her ribs, delighted that anger still makes her careless.",
                        "next": "b3_a02_e16",
                    },
                    {
                        "text": "Attendants rushing to sweep the glass see only imperial temper, yet priest Javid pockets one blood-flecked shard with gleaming reverence, mistaking Alia's agony for divine prophetic wrath.",
                        "next": "b3_a02_e09",
                    },
                ],
            },
            {
                "text": "Allow the Baron to dictate her defensive counter-moves against Lady Jessica's Sisterhood inspection.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Brilliant, venomous stratagems unspool across Alia's thoughts as Harkonnen maps every court corridor, poisoned wine-flagons, and pliable priest needed to trap Jessica before she reaches Sietch Tabr.",
                        "next": "b3_a02_e09",
                    },
                    {
                        "text": "Alia tries to draw a boundary around family blood, only to hear the Baron roar with belly-shaking amusement that her mother abandoned her in the womb to face the swarm alone.",
                        "next": "b3_a02_e15",
                    },
                    {
                        "text": "When Alia turns from the mirror, her walk has grown slightly heavier and her eyes linger greedily on a carved silver goblet—a tiny shift her watchful mother will spot in seconds.",
                        "next": "b3_a02_e16",
                    },
                ],
            },
            {
                "text": "Summon priest Javid instead to distract the inner clamor with temple ritual and raw spice fumes.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Javid kneels instantly beside the dais with thick melange incense and hushed flattery, weaving a gilded fog that numbs Alia's terror while tightening his own grip over palace access.",
                        "next": "b3_a02_e16",
                    },
                    {
                        "text": "The heavy spice dose loosens every lock in her mind instead of calming it; voices flood her ears until she snaps at Javid in an ancient, guttural Harkonnen curse.",
                        "next": "b3_a02_e09",
                    },
                    {
                        "text": "Javid does not flinch at the coarse slip of dialect—he smiles downward at the mosaic tiles, having recognized long ago that a divided goddess is infinitely easier to steer.",
                        "next": "b3_a02_e15",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Invoke the memory of the gom jabbar she drove into Baron Harkonnen's neck to cow him.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Phantom needle-fire flashes across the Baron's phantom throat inside memory; his booming laughter chokes into terrified wheezing as St. Alia of the Knife reclaims momentary mastery over her killer's ghost.",
                        "next": "b3_a02_e15",
                    },
                    {
                        "text": "The memory cuts both ways—reminding the Baron how a four-year-old girl humiliated him ignites a scalding hatred that vows to ruin every Atreides soul wearing his granddaughter's skin.",
                        "next": "b3_a02_e09",
                    },
                    {
                        "text": "Harkonnen retreats to the cellar of her psyche, yet Alia realizes with icy dread that hatred binds two minds almost as tightly as surrender ever did.",
                        "next": "b3_a02_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e08",
        "title": "Rain on the Water-Sellers' Pavement",
        "prose": (
            "Warm, greasy raindrops hiss across the dark flagstones of Arrakeen's old market square, turning wind-blown spice dust into cinnamon-scented mud. "
            "Off-world pilgrims tilt upturned palms toward the grey sky and weep at Muad'Dib's green paradise, while white-bearded Fremen pull stillsuit hoods tight in stony mourning for the shrinking open desert. "
            "Beneath a stone awning, a Spacing Guild factor whispers frantic melange-price figures while the Preacher's young guide slips a folded palm-leaf note past the guards."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Challenge the Guild factor openly over how imperial terraforming is strangling the sandworm cycle.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Guild envoy pales beneath his tinted lenses as desert elders crowd closer, acknowledging in hushed panic that unchecked greening will kill the last makers and collapse interstellar navigation.",
                        "next": "b3_a02_e16",
                    },
                    {
                        "text": "The factor sneers that water-rich city Fremen no longer care for wild worms while spice reserves sit stacked in CHOAM vaults, betting his syndicate can outlast Arrakis's dying sands.",
                        "next": "b3_a02_e09",
                    },
                    {
                        "text": "Stilgar watches the Guild agent hurry toward a locked dispatch booth; the Spacers already finance quiet botanical sabotage—or worse, secret Tleilaxu attempts to steal live sandtrout off-world.",
                        "next": "b3_a02_e10",
                    },
                ],
            },
            {
                "text": "Defend the greening canals as Liet-Kynes's sacred promise fulfilled for the children of Dune.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pilgrims and young town-born Fremen nod warmly at the lush promise of orchards and shaded wells, eager to trade harsh stillsuit austerity for the gentle mercy of open water.",
                        "next": "b3_a02_e09",
                    },
                    {
                        "text": "An old Fedaykin spits cleanly into a rainwater puddle, warning that paradise breaks the bone of the tribe and turns desert lions into fat lapdogs fit only for temple taxation.",
                        "next": "b3_a02_e10",
                    },
                    {
                        "text": "Unnoticed beside the spice scales, the Preacher's boy smiles sorrowfully and murmurs Kynes's forgotten warning: no planet can serve both open sea and Shai-Hulud without paying a monstrous price.",
                        "next": "b3_a02_e16",
                    },
                ],
            },
            {
                "text": "Intercept the Preacher's boy quietly before Temple informers notice the palm-leaf message.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The boy presses the dry parchment into your gloved fingers without breaking stride; inside are three ancient sietch water-marks naming the exact rock hollow where Wensicia's smugglers unloaded steel cages.",
                        "next": "b3_a02_e10",
                    },
                    {
                        "text": "Spotting your approach too quickly, the boy bolts into the crowded spice-bazaar, leaving only a half-torn scrap bearing a single warning phrase: distrust the gifts woven in royal green.",
                        "next": "b3_a02_e16",
                    },
                    {
                        "text": "As you tuck the note inside your cuff, you notice the Guild factor staring intently at the boy's retreating heels—even the Spacers suspect the blind Preacher sees what their Navigators cannot.",
                        "next": "b3_a02_e09",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Taste the rain-slicked dust and read the barometric shift threatening the deep erg's worm migrations.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Salt and dead pre-spice mass coat your tongue; you map the exact humidity wall pushing giant makers southward past Jacurutu, revealing where Alia's qanats bleed the desert dry.",
                        "next": "b3_a02_e16",
                    },
                    {
                        "text": "The ecological diagnosis horrifies even the Guild factor, who accuses you of plotting deliberate canal sabotage that would spark famine across the newly settled farming villages of the northern basin.",
                        "next": "b3_a02_e10",
                    },
                    {
                        "text": "Stilgar grips your forearm silently after hearing your wind-reading; he realizes the true war for Dune will not be decided in marble corridors, but along the retreating rim of the dry sand.",
                        "next": "b3_a02_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e09",
        "title": "Mother and Daughter Beneath the Spire",
        "prose": (
            '"The hardest mirror a mother ever lifts is the face of a child who inherited her blood without her shield." —From the Private Warnings of Lady Jessica to the Sisterhood. '
            "Inside the cavernous audience hall of Alia's Keep, banners of green and black hang sluggishly in humid, incense-choked air. "
            "Lady Jessica advances unannounced across the polished marble while Alia rises too quickly from the throne; in the half-second before Alia composes her smile, Jessica catches a coarse, gloating tilt of the jaw that freezes her Bene Gesserit blood."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Embrace Alia tenderly and whisper an offer to carry her back to Caladan's quiet shore.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For one heartbreaking heartbeat Alia buries her forehead against her mother's collarbone, trembling like a lost child who desperately wants a hand strong enough to bar the inner door.",
                        "next": "b3_a02_e17",
                    },
                    {
                        "text": "Alia stiffens violently and shoves free of the embrace, snapping in brittle fury that Jessica fled Arrakis for nine soft years and holds no right to lecture the Regent who held Paul's empire.",
                        "next": "b3_a02_e18",
                    },
                    {
                        "text": "Even as Alia's cheek softens against the black aba, Jessica feels the cold, unnatural stillness of her daughter's carotid pulse—the Baron is listening to every tender syllable and laughing.",
                        "next": "b3_a02_e19",
                    },
                ],
            },
            {
                "text": "Test Alia clinically with subtle Bene Gesserit stress-cues while keeping three paces of open floor.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every micro-flick of Alia's pupils and over-sweet deflection confirms Wallach IX's bleakest verdict: a parasitic persona now shares command of the Regent's motor cortex and vocal poise.",
                        "next": "b3_a02_e18",
                    },
                    {
                        "text": "Recognizing the Sisterhood's interrogation cadence immediately, Alia's eyes flash cold cobalt; she signals her temple guards to seal the outer bronze doors and summons wine for an unwelcome guest.",
                        "next": "b3_a02_e17",
                    },
                    {
                        "text": "Alia answers every clinical probe with uncanny grace—too much grace, borrowing Jessica's own ancestral memories of Wallach IX to mirror the test right back at her shaken mother.",
                        "next": "b3_a02_e19",
                    },
                ],
            },
            {
                "text": "Demand immediate safe-conduct to Sietch Tabr to see nine-year-old Leto and Ghanima first.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Caught off balance before her watching priests, Alia cannot refuse a grandmother's request without sparking Fremen scandal, granting Jessica an escorted ornithopter wing toward the desert cliffs.",
                        "next": "b3_a02_e19",
                    },
                    {
                        "text": "Alia smiles thinly and delays departure on pretext of sandstorms and Salusan assassins, insisting Jessica dine first inside the Keep under the watchful eyes of priest Javid's stewards.",
                        "next": "b3_a02_e17",
                    },
                    {
                        "text": "While Alia signs the travel permit smoothly, Jessica sees Duncan tap two silent fingers against his sword-belt—a warning that the escort flight crew has already been bribed to crash.",
                        "next": "b3_a02_e18",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop one razor-honed ancestral syllable aimed strictly at the dead Baron hiding behind Alia's eyes.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Alia's knees buckle an inch as Baron Harkonnen involuntarily flinches inside her skull, exposing his phantom presence unmistakably before Jessica and Duncan without a single overt accusation spoken.",
                        "next": "b3_a02_e18",
                    },
                    {
                        "text": "The Baron snarls through Alia's lips in a resonant baritone octave that chills the chamber, shattering the last polite fiction between mother and daughter into open mortal warfare.",
                        "next": "b3_a02_e17",
                    },
                    {
                        "text": "Alia recovers in a breath and laughs lightly for the baffled courtiers, yet the silver goblet in her hand bears three deep nail-grooves pressed straight into solid metal.",
                        "next": "b3_a02_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e10",
        "title": "The Assassins' Collar on the Landing Pad",
        "prose": (
            "On a stone inspection table beside Sietch Tabr's landing ledge lie two exquisite Fremen robes edged in subtle royal green, delivered under Imperial Corrino courier seal from Salusa Secundus. "
            "Princess Irulan fingers the soft desert linen with tight-lipped dread while Duncan Idaho leans low over the stitching, his metal eyes clicking through rapid optical magnification. "
            "Woven seamlessly inside the embroidered collars sit microscopic oil-beads engineered to rupture on body heat and broadcast a scent trail straight to Wensicia's conditioned Laza tigers."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Burn the Corrino robes immediately in a sealed furnace and double Stilgar's perimeter sentries.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Acrid chemical smoke curls harmlessly up the rock chimney while Stilgar posts triple Fedaykin ridges around Tabr, denying Wensicia's beasts the scent key meant to isolate the twins.",
                        "next": "b3_a02_e20",
                    },
                    {
                        "text": "Duncan frowns over the cooling ashes, pointing out that burning the bait alerts Wensicia's remote telemetry that her trap failed—ensuring her next strike arrives with deadlier subtlety.",
                        "next": "b3_a02_e18",
                    },
                    {
                        "text": "Irulan quietly preserves one singed gold thread in a crystal vial; she knows her sister Wensicia well enough to suspect the tigers have already been loosed onto Arrakeen sand.",
                        "next": "b3_a02_e19",
                    },
                ],
            },
            {
                "text": "Keep the scented garments intact and use them to trace Wensicia's hidden telemetry relay on Dune.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "By sealing the robes inside an insulated plasteel tube and sweeping local radio bands, Duncan triangulates a faint Salusan control beam pulsing from an abandoned wind-trap ridge.",
                        "next": "b3_a02_e19",
                    },
                    {
                        "text": "Stilgar objects furiously to keeping assassin-laced cloth one hour inside Sietch Tabr, warning that a single careless breeze through the moisture seals could draw predators onto sleeping children.",
                        "next": "b3_a02_e20",
                    },
                    {
                        "text": "Before Duncan finishes logging the relay bearing, nine-year-old Leto quietly enters the chamber and inspects the green hem with an uncanny, serene smile—he already intends to wear it.",
                        "next": "b3_a02_e18",
                    },
                ],
            },
            {
                "text": "Send Irulan's diplomatic condemnation straight to Alia's throne to test whether the Regent protects Corrino.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan dispatches an open Imperial indictment naming Wensicia's plot, forcing Alia to denounce Salusa Secundus publicly before the Landsraad observers or expose her own dark complicity.",
                        "next": "b3_a02_e18",
                    },
                    {
                        "text": "Alia's priests suppress the dispatch at the spaceport censor desk and accuse Irulan of fabricating Corrino treason to sow panic between Sietch Tabr and the Keep.",
                        "next": "b3_a02_e20",
                    },
                    {
                        "text": "Duncan intercepts Alia's private reply to priest Javid within the hour: the Baron inside her is delighted that Wensicia may spare him the awkwardness of killing his grandnephew himself.",
                        "next": "b3_a02_e19",
                    },
                ],
            },
            {
                "text": "[MENTAT] Chemically reverse-engineer the scent capsules to map the exact ambush canyon Wensicia selected.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Thermal volatility data aligns perfectly with the midday dry winds of the western erg, pinpointing the narrow sandstone corridor where two Laza tigers wait for the twins' afternoon walk.",
                        "next": "b3_a02_e19",
                    },
                    {
                        "text": "The solvent trace reveals an unexpected Tleilaxu stabilizer blended into the Corrino formula, warning Duncan that Wensicia's handlers purchased far subtler neural controls than simple scent-hunting.",
                        "next": "b3_a02_e18",
                    },
                    {
                        "text": "Even as Duncan proves the ambush site down to fifty paces, Irulan notices Leto and Ghanima exchanging a silent twin look that chills her—they are counting on that very canyon.",
                        "next": "b3_a02_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e11",
        "title": "Sermon Against the Golden Calf",
        "prose": (
            "Ten thousand off-world pilgrims and sullen desert Fremen pack the baking stone square below Alia's bronze Temple doors. "
            "Standing bareheaded on the seventh step, the blind Preacher lifts scarred, sun-blackened arms and denounces the gilded Qizarate hierarchy for turning Muad'Dib's terrible mystery into a vending booth for miracles and canal-water permits. "
            "Above on the shaded balcony, Alia's knuckles whiten on the parapet while Stilgar watches the restless crowd sway like dry dune-grass before a spark."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Step down to the Temple parapet and publicly challenge the Preacher's theology without armed force.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Measured rhetoric cools the rising fever in the square; pilgrims see Atreides composure rather than clerical tyranny, forcing the blind beggar to retreat into austere riddle instead of riot.",
                        "next": "b3_a02_e19",
                    },
                    {
                        "text": "The Preacher interrupts your polished defense with one stinging Fremen proverb about hollow cisterns, triggering a wave of mocking laughter from old Fedaykin that strips Alia's priests of dignity.",
                        "next": "b3_a02_e20",
                    },
                    {
                        "text": "Alia grips the marble beside you in silent terror—hearing the blind man answer her own syntax note for note convinces the Baron inside her that Paul truly walks alive.",
                        "next": "b3_a02_e21",
                    },
                ],
            },
            {
                "text": "Unleash the Temple's shock-guard to seize the Preacher alive and drag him into the cellar vaults.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Iron-armored Qizarate guards surge down the steps with shock-staves raised, breaking the pilgrims' circle and asserting unmistakable sovereign dread across every watching city district.",
                        "next": "b3_a02_e21",
                    },
                    {
                        "text": "Stilgar steps between the lancers and the blind wanderer, reminding the captain loudly that Fremen law forbids striking a desert-blinded man on sacred sand, turning arrest into standoff.",
                        "next": "b3_a02_e20",
                    },
                    {
                        "text": "The crowd parts like water and swallows the Preacher and his boy whole before the guards reach the fifth step—leaving Alia raging impotently while legends of his untouchability soar.",
                        "next": "b3_a02_e19",
                    },
                ],
            },
            {
                "text": "Signal Stilgar's desert veterans to ring the steps quietly and escort the Preacher away unharmed.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's grey-robed Fedaykin form an unspoken corridor of respect through the chanting pilgrims, averting bloodshed while preserving old desert custom against the soft arrogance of town priests.",
                        "next": "b3_a02_e20",
                    },
                    {
                        "text": "Alia's eyes narrow venomously from the balcony; seeing Stilgar shield her loudest critic convinces priest Javid and the Baron alike that the old Naib's loyalty has finally cracked.",
                        "next": "b3_a02_e21",
                    },
                    {
                        "text": "Passing Stilgar's elbow, the blind Preacher pauses and murmurs a single forgotten boy-name from Sietch Tabr's earliest raid, leaving the seasoned Naib staring after him with tears threatening his dry eyes.",
                        "next": "b3_a02_e19",
                    },
                ],
            },
            {
                "text": "[VOICE] Project a resonant Bene Gesserit counter-harmonic across the plaza to silence mob hysteria instantly.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A crystalline harmonic rolls across ten thousand chests at once, freezing raised fists and priest blades alike in stunned quiet before a single drop of Arrakeen blood stains the stairs.",
                        "next": "b3_a02_e20",
                    },
                    {
                        "text": "The blind Preacher alone resists the vocal compulsion, tilting his empty eyes upward with bitter amusement as he calls back that Voice cannot command a man who already walked into death.",
                        "next": "b3_a02_e19",
                    },
                    {
                        "text": "Beside you, Alia shudders as the disciplined resonance rattles the Baron's grip inside her skull, momentarily exposing how ragged her own vocal control has grown beneath Abomination.",
                        "next": "b3_a02_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e12",
        "title": "A Husband's Cold Recognition",
        "prose": (
            "In the candlelit training alcove where Alia once fought a lethal level-eleven seeker dummy bare-handed, Duncan Idaho intercepts his wife as she wipes sweat from her collarbone. "
            "He reaches gently for her wrist—and every ghola swordmaster instinct screams a silent alarm. "
            "Her resting pulse beats too slowly, her gaze weighs his lean body with decadent, alien amusement, and the cruel little smile tugging her lip belongs neither to St. Alia nor to House Atreides."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Hold her gaze steadily and ask gently what voice answered when she drank too deeply of spice.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears well briefly along Alia's lower lids as the human wife begs Duncan with silent eyes not to abandon her to the dark, proving a corner of her soul still endures.",
                        "next": "b3_a02_e20",
                    },
                    {
                        "text": "The Baron slams the inner door shut instantly; Alia wrenches her wrist loose and snaps that a Tleilaxu flesh-puppet has no business questioning the blood of Muad'Dib.",
                        "next": "b3_a02_e21",
                    },
                    {
                        "text": "Alia laughs softly and kisses Duncan's cheek with practiced warmth, yet as she turns away he catches her whispering a private Giedi Prime endearment meant for priest Javid.",
                        "next": "b3_a02_e22",
                    },
                ],
            },
            {
                "text": "Mask Duncan's horror behind bland Mentat obedience so the parasite believes him safely blind.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan forces his heartbeat flat and bows with courtly restraint, buying precious unguarded hours to warn Lady Jessica and arrange a covert exit before Alia's assassins close the gates.",
                        "next": "b3_a02_e22",
                    },
                    {
                        "text": "The Baron's suspicious cunning smells sudden reserve beneath Duncan's politeness; within an hour two extra temple spies shadow the ghola's footsteps through every corridor of the Keep.",
                        "next": "b3_a02_e21",
                    },
                    {
                        "text": "Hiding his grief costs Duncan dearly—he realizes that pretending love toward a hijacked shell may break his own ghola sanity faster than any blade could.",
                        "next": "b3_a02_e20",
                    },
                ],
            },
            {
                "text": "Challenge Alia to a live sparring bout against the combat dummy to expose her altered reflexes.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Wooden practice blades crack in the candlelight as Alia lunges with heavy, spiteful overreach instead of crisp Atreides economy, confirming beyond doubt that an alien mind steers her stance.",
                        "next": "b3_a02_e21",
                    },
                    {
                        "text": "Stung by pride, Alia dials the seeker dummy up to lethal speed and nearly takes Duncan's shoulder off, snarling that her husband grows soft beneath Jessica's maternal apron.",
                        "next": "b3_a02_e22",
                    },
                    {
                        "text": "Halfway through the third exchange, Alia's stance abruptly snaps back to exquisite Weirding grace—revealing that two wills are wrestling violently for control of the same blade hand.",
                        "next": "b3_a02_e20",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Read her micro-posture shift at close quarters and intercept the concealed gom jabbar needle.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Prana-bindu speed lets Duncan trap her thumb before the poisoned thimble slides onto her finger, staring silently into her startled eyes as the hidden weapon clinks onto the flagstones.",
                        "next": "b3_a02_e21",
                    },
                    {
                        "text": "She twists free with desperate strength, knocking over the brass candelabra in a shower of wax while shrieking for guards that Duncan attacked the Imperial Regent unprovoked.",
                        "next": "b3_a02_e20",
                    },
                    {
                        "text": "Duncan hands the needle back calmly without a word; Alia freezes in sick realization that the Baron slipped the poison into her sleeve without her conscious permission.",
                        "next": "b3_a02_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e13",
        "title": "The Red-Capped Priest of Jacurutu",
        "prose": (
            "In a shadow-draped side gallery smelling of lamp-oil and damp plaster, the red-capped priest Javid kneels lower than imperial etiquette requires, holding out a sealed amber flask of raw pre-spice essence smuggled from the outlawed water-stealers' sietch of Jacurutu. "
            "His eyes glitter with slick ambition as he promises unbroken visions free of Stilgar's pious disapproval. "
            "Deep behind Alia's ribcage, Baron Harkonnen purrs like a sated tomcat—he knows a corrupt flatterer when one offers to rot a rival dynasty from the inside out."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Accept Javid's contraband essence and elevate him above the older Fremen temple wardens.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Javid kisses the hem of Alia's robe in silken triumph as the Baron cheers inside her mind, trading honest desert watchmen for a court sycophant eager to isolate her completely.",
                        "next": "b3_a02_e21",
                    },
                    {
                        "text": "The raw Jacurutu distillate hits Alia's bloodstream like scalding mercury; instead of clarity, half a dozen screaming ancestral voices break loose before the Baron can lash them down again.",
                        "next": "b3_a02_e22",
                    },
                    {
                        "text": "As Javid departs smiling down the colonnade, a concealed Tleilaxu broker notes the promotion on a spice-paper ledger—every corrupted priest in Arrakeen drops the price of imperial secrets.",
                        "next": "b3_a02_e23",
                    },
                ],
            },
            {
                "text": "Seize the forbidden flask and interrogate Javid over who still trades with cursed Jacurutu.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sweat beads across Javid's smooth forehead as hard questioning pries loose two desert relay names, revealing that the legendary water-stealers' cavern is far more alive than taboos admit.",
                        "next": "b3_a02_e22",
                    },
                    {
                        "text": "Javid deflects smoothly with pious tears, insisting he merely confiscated the smuggled vial to protect St. Alia from heretical smugglers—slipping out of the trap while leaving no hard proof.",
                        "next": "b3_a02_e23",
                    },
                    {
                        "text": "Inside Alia's skull, the Baron hisses impatiently at wasting a useful tool; he nudges her hand to return Javid's temple ring, assuring her that guilty men make the most loyal dogs.",
                        "next": "b3_a02_e21",
                    },
                ],
            },
            {
                "text": "Feign gratitude toward Javid while quietly tracing his nocturnal couriers back to the deep desert.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your covert trackers map a smuggling line crossing the dry southern barrier straight toward Fondak, showing where renegade desert castaways harvest untaxed spice beyond Alia's canal network.",
                        "next": "b3_a02_e23",
                    },
                    {
                        "text": "Javid spots the amateur tail outside the perfume market and feeds your observers a fabricated rendezvous, wasting two nights while his real couriers slide untouched through the water-locks.",
                        "next": "b3_a02_e21",
                    },
                    {
                        "text": "The surveillance yields an unexpected twist: Javid's desert contacts recently exchanged veiled signals with Gurney Halleck's old smuggler crew—hinting that Jessica is building a desert crucible of her own.",
                        "next": "b3_a02_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e14",
        "title": "Farad'n Among the Training Cages",
        "prose": (
            "Wind scrapes frozen grit across the exercise courtyard of Salusa Secundus where Prince Farad'n stands beside his mother's iron tiger cages with scarred Sardaukar Bashar Tyekanik. "
            "Inside the bars, golden muscles ripple beneath neural control harnesses while Wensicia's technicians test long-range kill pulses. "
            "Farad'n shuts a battered historical treatise written by his aunt Irulan and asks quietly whether House Corrino can ever climb back to greatness through hired beasts and poisoned linen."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Encourage Farad'n's secret hunger for Bene Gesserit discipline over his mother's crude vendetta.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through Irulan's smuggled texts, Farad'n embraces breathing discipline and historical restraint, quietly vowing that if he ever commands the Sardaukar he will govern by statecraft rather than spite.",
                        "next": "b3_a02_e23",
                    },
                    {
                        "text": "Bashar Tyekanik snorts contemptuously at soft witch-philosophy, reminding the young prince that only blood and steel ever kept House Corrino seated upon the Golden Lion Throne.",
                        "next": "b3_a02_e22",
                    },
                    {
                        "text": "Farad'n nods respectfully to Tyekanik while hiding Irulan's letter inside his tunic; Wensicia assumes her son stays pliable, never guessing he already calculates how to exile her.",
                        "next": "b3_a02_e24",
                    },
                ],
            },
            {
                "text": "Feed Tyekanik false Atreides movement schedules to turn Wensicia's tiger launch into a public fiasco.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Doctored Sietch Tabr patrol logs lure Wensicia's handlers into mistiming their drop zone, buying the twins critical hours to stage their own counter-ambush across the open dunes.",
                        "next": "b3_a02_e22",
                    },
                    {
                        "text": "Tyekanik's veteran intelligence officers catch the subtle calendar discrepancy and accelerate the release anyway, forcing every player on Arrakis to move ahead of schedule.",
                        "next": "b3_a02_e24",
                    },
                    {
                        "text": "The disinformation succeeds only partially, yet watching his mother panic over faulty spycraft finally convinces Farad'n that Wensicia is playing a child's game against an Atreides storm.",
                        "next": "b3_a02_e23",
                    },
                ],
            },
            {
                "text": "Invite Lady Jessica through quiet Sisterhood backchannels to consider Farad'n as a future pupil.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Wallach IX's own breeding archives stir as Jessica weighs the startling gambit: reshaping the Corrino heir from within could mend a ten-thousand-year dynastic blood feud without another Jihad.",
                        "next": "b3_a02_e24",
                    },
                    {
                        "text": "Irulan warns sharply that stepping onto Salusa Secundus hands Jessica directly into Sardaukar chains—and Wensicia would cheerfully trade a captive Lady Mother to Alia's Keep.",
                        "next": "b3_a02_e23",
                    },
                    {
                        "text": "Unbeknownst to Wensicia, Duncan Idaho already studies the exact same orbital geometry, realizing that kidnapping Jessica to Salusa Secundus might be the only way to save her life.",
                        "next": "b3_a02_e22",
                    },
                ],
            },
            {
                "text": "[MENTAT] Map the fracture between Farad'n's ethics and Wensicia's pride to design a bloodless Corrino coup.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every household ledger and Sardaukar oath aligns cleanly: once Wensicia's Laza tigers fail publicly, Farad'n holds both the legal leverage and moral fury required to strip her of authority forever.",
                        "next": "b3_a02_e24",
                    },
                    {
                        "text": "Your projection hits one volatile wildcard—Tyekanik's stubborn personal devotion to Wensicia could trigger a bloody barracks mutiny if Farad'n moves before securing a Bene Gesserit patron.",
                        "next": "b3_a02_e22",
                    },
                    {
                        "text": "In the quiet margin of the calculation sits a gentler truth: Farad'n longs to become a chronicler rather than a butcher, the exact temper needed for a future Royal Scribe.",
                        "next": "b3_a02_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e15",
        "title": "Council of the Nine-Year-Old Elders",
        "prose": (
            '"We were born old in a room full of shouting ghosts; our survival required building a parliament where our aunt built only a cage." —From the Children\'s Chronicles of Sietch Tabr. '
            "Behind the heavy moisture seals of Tabr's inner cavern, nine-year-old Leto II and Ghanima sit cross-legged before Lady Jessica with the frightening, unblinking stillness of seasoned monarchs. "
            "Jessica listens to ancient voices flicker behind their childish features, suddenly comprehending why her grandchildren have resisted the Abomination that already consumes their aunt in Arrakeen."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Trust the twins' fragile pact of mutual witness and refuse to place them under Wallach IX tests.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ghanima softens for a rare, childish second as Jessica lowers her Reverend Mother defenses, honoring the delicate mirror by which brother and sister guard each other's sanity.",
                        "next": "b3_a02_e24",
                    },
                    {
                        "text": "Stilgar mutters uneasily behind the curtain; he loves Chani's children fiercely, yet even he recoils when a nine-year-old boy speaks with the dry tactical precision of dead emperors.",
                        "next": "b3_a02_e23",
                    },
                    {
                        "text": "Leto bows courteously to his grandmother's mercy while hiding the bleakest truth behind his blue eyes: gentle trust cannot keep him alive once Wensicia's tigers reach the erg.",
                        "next": "b3_a02_e17",
                    },
                ],
            },
            {
                "text": "Insist on probing Leto's prescient threshold harshly to prove Baron Harkonnen cannot slip inside him.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Leto meets Jessica's piercing interrogation without flinching, citing ancient Atreides and Fremen memories in balanced harmony while proving no single predatory ancestor holds his reins.",
                        "next": "b3_a02_e23",
                    },
                    {
                        "text": "Ghanima steps sharply between grandmother and brother, her voice snapping with Chani's desert ferocity as she warns Jessica that Sisterhood cruelty drove Alia straight into the dark.",
                        "next": "b3_a02_e17",
                    },
                    {
                        "text": "Jessica retreats outwardly satisfied, yet one terrifying chill lingers in her spine—Leto did not merely pass her test; he anticipated every Bene Gesserit question three sentences early.",
                        "next": "b3_a02_e24",
                    },
                ],
            },
            {
                "text": "Reveal Alia's inner collapse openly to the twins so they can fortify Sietch Tabr before she strikes.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Neither twin appears surprised; Leto quietly explains that he already smelled the Baron's laughter across the ancestral river and has prepared two separate paths to break Alia's siege.",
                        "next": "b3_a02_e17",
                    },
                    {
                        "text": "Stilgar freezes in pained disbelief as Jessica speaks the word Abomination aloud, torn between the holy aura of Muad'Dib's sister and the stark horror in Jessica's voice.",
                        "next": "b3_a02_e24",
                    },
                    {
                        "text": "Before the lamps burn low, Ghanima glances toward the outer passage—she knows Irulan heard everything through the air duct and must now choose between Corrino blood and Atreides wards.",
                        "next": "b3_a02_e23",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Share a clean ancestral resonance across grandmother and twins to forge a unified inner ward.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Three pre-born and Reverend Mother minds lock briefly in luminous stillness, weaving ancient desert discipline with Bene Gesserit steel into a shield strong enough to withstand the Baron's malice.",
                        "next": "b3_a02_e24",
                    },
                    {
                        "text": "Jessica gasps and breaks contact first as Leto's staggering glimpse of Kralizec and three thousand years of inhuman metamorphosis washes over her like molten sand.",
                        "next": "b3_a02_e17",
                    },
                    {
                        "text": "In the quiet afterglow of shared memory, both twins weep softly—not for their own approaching ordeal, but because they just beheld how completely lost poor Alia already is.",
                        "next": "b3_a02_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e16",
        "title": "The Preacher and the Mentat Ghola",
        "prose": (
            "In a narrow wind-scoured alley behind Arrakeen's spice market where dry dust still defeats the irrigation spray, Duncan Idaho steps cleanly across the blind Preacher's path. "
            "The boy guide freezes with his wooden staff raised, yet the tattered wanderer merely rests a calloused hand on the child's shoulder and turns his ruined, eyeless sockets directly toward Duncan's humming Tleilaxu metal eyes. "
            "When Duncan demands how a desert vagrant recalls the exact harbor bells of Castle Caladan, silence falls heavier than iron."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Ask the blind man point-blank why Paul Muad'Dib returned to shatter the empire he built.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A bitter half-smile breaks across the Preacher's weathered mouth; without claiming any royal title, he murmurs that gods must be torn down by the very hand that raised their altars.",
                        "next": "b3_a02_e24",
                    },
                    {
                        "text": "The wanderer denies the name Muad'Dib with sudden volcanic anger, warning Duncan that clinging to dead heroes blinds men to the monster already squatting inside Arrakeen's Keep.",
                        "next": "b3_a02_e17",
                    },
                    {
                        "text": "Duncan notices the boy guide flinch at the mention of Paul—not from ignorance, but from fierce desert loyalty sworn to protect a shattered blind man from his own legend.",
                        "next": "b3_a02_e18",
                    },
                ],
            },
            {
                "text": "Offer Duncan's sword to escort the Preacher safely to Lady Jessica before Alia's assassins strike.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Preacher lays two dry fingers briefly over Duncan's scarred forearm in unmistakable old brotherhood, yet refuses sanctuary—insisting Jessica must flee Arrakis tonight rather than mourn ghosts.",
                        "next": "b3_a02_e18",
                    },
                    {
                        "text": "Sharp footsteps echo at both ends of the alley as Javid's red-capped knife-men close in; Duncan's drawn blade buys the blind prophet just enough room to vanish into a drainage grate.",
                        "next": "b3_a02_e17",
                    },
                    {
                        "text": "Before stepping away into the blowing grit, the blind man whispers a single cryptic command meant strictly for Duncan's Mentat mind: take the Lady Mother to Salusa Secundus.",
                        "next": "b3_a02_e24",
                    },
                ],
            },
            {
                "text": "Test the Preacher with a forgotten swordmaster idiom only young Paul Atreides ever learned on Caladan.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Without hesitation, the blind man finishes the Caladan fencing couplet in exact rhythm, dissolving Duncan's last Mentat doubt into trembling, heartbroken certainty.",
                        "next": "b3_a02_e18",
                    },
                    {
                        "text": "The Preacher stays mute for five agonizing breaths before replying in harsh desert Chakobsa that the boy who fenced beside Caladan's sea died long ago beneath a Stone Burner's light.",
                        "next": "b3_a02_e24",
                    },
                    {
                        "text": "An unseen lookout perched above the mudbrick parapet catches the intimate pause between ghola and heretic—carrying fresh fuel back to Alia's poisoned supper table within the hour.",
                        "next": "b3_a02_e17",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Meet the blind man's scarred sightline in spice-trance to witness what terrified him in the erg.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "A blinding flash of shared oracle sight unveils the terrible fork Paul refused: three millennia of sandtrout tyranny versus silent human extinction, leaving him begging his son to find mercy.",
                        "next": "b3_a02_e24",
                    },
                    {
                        "text": "The blind prophet slams his prescient shield shut with brutal force, staggering back against the sandstone wall while hoarsely cursing every oracle who dares look past tomorrow.",
                        "next": "b3_a02_e17",
                    },
                    {
                        "text": "Duncan watches both silhouettes freeze in mid-wind as dust spirals around their boots—he cannot see the future they share, yet he knows suddenly that Alia's reign is already ash.",
                        "next": "b3_a02_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e17",
        "title": "Poison in the Spice-Coffee Cup",
        "prose": (
            "Beneath the tall stained-glass dome of the Keep's private refectory, amber twilight pools across an inlaid banquet table set for three. "
            "St. Alia pours bitter melange coffee from a hammered copper pot and slides the steaming cup smoothly toward Lady Jessica with an overly bright smile. "
            "Inside Alia's skull, Baron Harkonnen chuckles softly over the tasteless chaumurky swirling beneath the foam—unaware that Jessica's Bene Gesserit nose already caught the faint almond sting while Duncan's fingers rest lightly on his belt knife."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Switch the copper cups casually across the table and invite Alia to drink first to House Atreides.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's smile turns to carved ice as the Baron snarls in fury behind her eyes; unmasking the chaumurky forces open flight toward the desert before dawn breaks over Sietch Tabr.",
                        "next": "b3_a03_e01",
                    },
                    {
                        "text": "Alia knocks the copper tray clattering to the floor and summons priest Javid's black-clad guards, dropping every mask of hospitality as the Temple closes its iron claws around Arrakeen.",
                        "next": "b3_a07_e01",
                    },
                    {
                        "text": "To Duncan's stunned horror, Alia lifts the poisoned cup calmly and transmutes the toxin through Reverend Mother metabolism anyway—proving that raw physiological power now serves a Harkonnen mind.",
                        "next": "b3_a10_e01",
                    },
                ],
            },
            {
                "text": "Drink the poisoned coffee deliberately and neutralize it inside Jessica's veins to prove superior mastery.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica drains the bitter draft without blinking as her cellular chemistry converts deadly alkaloid into harmless salt, shattering the Baron's smug confidence and buying an unbroken road into inner trials.",
                        "next": "b3_a10_e01",
                    },
                    {
                        "text": "The blended Tleilaxu secondary catalyst burns hotter than standard chaumurky; Jessica masters it only after a sharp tremor that alerts Javid's guards to tighten their lockdown over her suite.",
                        "next": "b3_a07_e01",
                    },
                    {
                        "text": "Alia watches her mother set down the empty cup with quiet terror—for one clear instant Alia begs silently for rescue before Duncan sweeps Jessica out toward the desert night.",
                        "next": "b3_a03_e01",
                    },
                ],
            },
            {
                "text": "Signal Duncan to overturn the table lamps and extract Jessica immediately toward the hidden escape tunnel.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Darkness swallows the refectory as Duncan's blade clips the suspensor cords; within minutes Jessica vanishes past the irrigation arches toward the open erg where the twins' own crisis waits.",
                        "next": "b3_a03_e01",
                    },
                    {
                        "text": "Temple sentries slam down the corridor blast-doors just behind Duncan's heels, leaving Alia screaming Harkonnen curses into the smoke as priest Javid rushes in to claim total control of the Keep.",
                        "next": "b3_a07_e01",
                    },
                    {
                        "text": "Even while racing down the damp stone stairs, Jessica realizes fleeing Alia's table will not cure Abomination—only a deeper reckoning inside Other Memory can decide who rules Atreides blood.",
                        "next": "b3_a10_e01",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Catch Alia's pouring wrist at blurred speed and press the bitter rim against her own lips.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Prana-bindu precision halts Alia's hand a millimeter from her mouth; stripped of subterfuge, the Baron's panic flares wildly, thrusting Alia's inner war directly into the crucible of pre-born power.",
                        "next": "b3_a10_e01",
                    },
                    {
                        "text": "Alia twists violently free with desperate strength, scalding both wrists in spilled spice-coffee as she shrieks treason and orders Javid to purge every noble loyal to Jessica or Stilgar.",
                        "next": "b3_a07_e01",
                    },
                    {
                        "text": "In the stunned hush following the clash, Duncan drags Jessica backward through the veranda curtains toward the ornithopter pads, knowing the war for Dune now shifts to the open dunes.",
                        "next": "b3_a03_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e18",
        "title": "The Abduction Bargain in the Dark",
        "prose": (
            "Rainwater drips steadily through cracked plasteel overhead into a forgotten cistern beneath Arrakeen's terraced gardens. "
            "Gurney Halleck stands shin-deep in cold runoff beside Duncan Idaho, both grizzled Atreides veterans reading the same death sentence in Alia's palace purges. "
            "Lady Jessica will not survive another week inside her daughter's Keep, yet openly fleeing to Sietch Tabr would hand Alia a pretext to storm Stilgar's caves—leaving only one outrageous move: abducting Jessica off-world to Salusa Secundus."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Approve Duncan's staged abduction to carry Jessica swiftly to Prince Farad'n's court on Salusa Secundus.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan seals the daring smuggling flight with a Guild bribe while Gurney heads south into the desert, setting up twin pincers that leave Alia striking at empty beds while the erg awakens.",
                        "next": "b3_a03_e02",
                    },
                    {
                        "text": "Word of Jessica's sudden disappearance drives the Baron inside Alia into incandescent rage; priest Javid uses the crisis immediately to lock down Arrakeen's temples and hunt every wavering Naib.",
                        "next": "b3_a07_e02",
                    },
                    {
                        "text": "Before stepping aboard the dark shuttle, Jessica grasps Duncan's wrist and forces him to memorize an ancient Bene Gesserit counter-cipher—knowing she must soon forge Farad'n inside a deeper crucible.",
                        "next": "b3_a10_e02",
                    },
                ],
            },
            {
                "text": "Refuse any Corrino refuge and spirit Jessica south into the deep erg alongside Gurney's desert smugglers.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gurney guides Jessica through dry water-tunnels beyond the canal belt toward ancient desert sanctuaries, placing her squarely on the perilous road toward Jacurutu and Leto's looming ordeal.",
                        "next": "b3_a03_e02",
                    },
                    {
                        "text": "Duncan protests fiercely that leaving Jessica on Arrakis lets Alia's hunter-teams corner her alongside Stilgar and Ghanima, turning Sietch Tabr into a besieged tomb beneath Javid's informers.",
                        "next": "b3_a07_e02",
                    },
                    {
                        "text": "Moving through the dry dark in black stillsuits strips away palace illusions, forcing Jessica and Gurney to confront the harsh inner disciplines required to test pre-born heirs without mercy.",
                        "next": "b3_a10_e02",
                    },
                ],
            },
            {
                "text": "Keep Duncan inside Arrakeen as a covert blade while Gurney carries warnings straight to Sietch Tabr.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Splitting the two old warriors preserves eyes inside Alia's rotting bedchamber while Gurney races ahead to warn Stilgar that Javid's Temple factions are mobilizing for a purge.",
                        "next": "b3_a07_e02",
                    },
                    {
                        "text": "Gurney worries bitterly that leaving Duncan alone with a possessed wife invites martyrdom, yet Duncan smiles coldly—already calculating how his own death might break Stilgar's paralysis.",
                        "next": "b3_a03_e02",
                    },
                    {
                        "text": "Alone in the echoing cistern after Gurney leaves, Duncan sharpens his Mentat focus against Alia's subtle Voice traps, steeling himself for the high-stakes psychological duel ahead.",
                        "next": "b3_a10_e02",
                    },
                ],
            },
            {
                "text": "[MENTAT] Synchronize Jessica's abduction, Gurney's desert trek, and a decoy trail to split Alia's forces.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Three interlocking feints shatter Alia's intelligence net in one night; her ornithopters chase shadows over the northern canals while Leto and Ghanima step cleanly onto the desert board.",
                        "next": "b3_a03_e02",
                    },
                    {
                        "text": "The Baron's paranoid counter-instinct catches the decoy smell sooner than projected, prompting Alia to abandon subtle politics and hand Javid sweeping arrest warrants over Tabr's allies.",
                        "next": "b3_a07_e02",
                    },
                    {
                        "text": "Duncan admires the cold brilliance of the triple feint while sensing an eerie echo—every piece moved tonight matches a grander Mentat design drafted by a nine-year-old boy.",
                        "next": "b3_a10_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e19",
        "title": "Wensicia's Telemetry Transmitter",
        "prose": (
            "Inside a windowless command vault beneath Salusa Secundus's basalt barracks, Princess Wensicia rests two manicured fingers above a ruby-lit transmitter key. "
            "Across light-years of folded Guild space, two neural-conditioned Laza tigers crouch motionless in an Arrakeen sandstone cleft, waiting only for the release code that will send them hunting the royal-green scent woven into Leto and Ghanima's robes. "
            "Behind Wensicia's chair, Bashar Tyekanik clears his throat softly, asking one final time whether she truly intends to wake Atreides vengeance."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_harkonnen",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Jam the Salusan courier frequency at Arrakeen's relay tower to delay the tigers' hunting lock.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bursts of white noise corrupt Wensicia's narrow carrier wave for seven critical minutes, giving Leto and Ghanima just enough space along the dry wadi to turn hunter into prey.",
                        "next": "b3_a03_e03",
                    },
                    {
                        "text": "The relay burst lights up Alia's electronic monitors inside Arrakeen's Temple; priest Javid immediately traces the unauthorized interference back toward Stilgar's loyal Sietch Tabr communications wing.",
                        "next": "b3_a07_e03",
                    },
                    {
                        "text": "Even through heavy static, the tigers' secondary pheromone override engages cleanly—proving mechanical interference cannot substitute for pre-born discipline and sharpened prana-bindu reflexes.",
                        "next": "b3_a10_e03",
                    },
                ],
            },
            {
                "text": "Let Wensicia press the launch key unopposed so her documented crime ruins Corrino before the Landsraad.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The green lamp blinks once and two golden killers surge silently out of the shale hollow, igniting the terrifying desert pact that will separate Ghanima from her vanished brother.",
                        "next": "b3_a03_e03",
                    },
                    {
                        "text": "Irulan records the authenticated Corrino transmission key on crystal while her hands shake, horrified that Alia's Regency spies intercepted the exact same signal and chose not to intervene.",
                        "next": "b3_a07_e03",
                    },
                    {
                        "text": "Far away in Sietch Tabr, Leto exhales slowly as the unseen signal snaps into place; the ordeal of fangs and spice-trance now begins exactly where his inner council foresaw.",
                        "next": "b3_a10_e03",
                    },
                ],
            },
            {
                "text": "Leak Wensicia's release coordinates directly to Farad'n so the son witnesses his mother's cold bloodlust.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Farad'n bursts into the bunker seconds too late to halt the pulse, staring at his mother in icy revulsion as the quiet scholar transforms permanently into an adversary of royal intrigue.",
                        "next": "b3_a10_e03",
                    },
                    {
                        "text": "Wensicia orders the guards to confine her son to quarters while the beasts run loose across Arrakis, swearing that one dead Atreides twin will buy Farad'n a throne whether he thanks her or not.",
                        "next": "b3_a03_e03",
                    },
                    {
                        "text": "Word of the Corrino family schism reaches Alia's palace bedchamber before sunset, giving the laughing Baron fresh leverage to play Salusa Secundus against the fractured Fremen naibs.",
                        "next": "b3_a07_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e20",
        "title": "Stilgar's Torn Water-Oath",
        "prose": (
            "At dusk on Sietch Tabr's outer rock sill, old Naib Stilgar presses one gnarled palm against a sandstone fissure split wide by creeping tamarisk roots—the wet green weed slowly chewing through ancient Fremen stone. "
            "Inside his belt pouch rests a fresh wax-sealed writ from St. Alia demanding that Leto and Ghanima be delivered to Arrakeen's Keep under Qizarate escort before sunrise. "
            "Stilgar's jaw works silently between two sacred oaths: loyalty to Muad'Dib's Regent and his fierce vow to keep Chani's children alive."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Urge Stilgar to defy Alia's writ openly and hide the twins in Tabr's deepest unmapped caverns.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar tears the gilded ribbon off Alia's parchment and drops it into the wind; he seals the deeper cistern corridors around Ghanima and Irulan, choosing sietch honor over temple obedience.",
                        "next": "b3_a07_e04",
                    },
                    {
                        "text": "Old habit pulls hard at the Naib's conscience; he warns gruffly that open mutiny splits the Fedaykin tribes into civil war just when wild predators already prowl outside Tabr's ridge.",
                        "next": "b3_a03_e04",
                    },
                    {
                        "text": "Even as Stilgar bars the rock locks, he kneels beside the twins and begs them to prove by ancient desert wisdom that the darkness rotting Alia has not touched their souls.",
                        "next": "b3_a10_e04",
                    },
                ],
            },
            {
                "text": "Advise Stilgar to stall Alia's messengers with Fremen hospitality law while the twins slip into the erg.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invoking three days of ancient desert water-protocol traps Alia's red-capped couriers in ceremonial tea halls while Leto and Ghanima vanish into the twilight sand toward their fatal appointment.",
                        "next": "b3_a03_e04",
                    },
                    {
                        "text": "Priest Javid's emissary sees straight through the legal delay and dispatches coded ornithopter beacons back to the Keep, branding Stilgar a sly obstructionist ripe for replacement.",
                        "next": "b3_a07_e04",
                    },
                    {
                        "text": "The quiet delay gives Stilgar one somber midnight hour to listen to Leto's chilling ancestral parables, convincing the veteran warrior that his wards wield powers far older than his crysknife.",
                        "next": "b3_a10_e04",
                    },
                ],
            },
            {
                "text": "Remind Stilgar that Paul gave Alia the Regency and only overwhelming proof justifies breaking Fealty.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar bows his white-streaked head in aching duty, ordering an armed Fedaykin escort prepared while praying silently that Alia's madness is merely grief waiting for honest desert counsel.",
                        "next": "b3_a07_e04",
                    },
                    {
                        "text": "Duncan's warning echoes brutally in the old Naib's ears; trusting Alia's word now feels like leading two lamb-children straight into a Harkonnen slaughterhouse beneath golden banners.",
                        "next": "b3_a03_e04",
                    },
                    {
                        "text": "Refusing to break his oath lightly forces a stark test of character: Stilgar demands a face-to-face trial of truth where Voice, memory, and desert law weigh Alia's soul openly.",
                        "next": "b3_a10_e04",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Show Stilgar the dead pre-spice crust creeping up Tabr's dunes to break his deference to Arrakeen.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Crumbling damp, wormless sand between his scarred fingers awakens the true desert Naib inside Stilgar; he swears by Shai-Hulud that Arrakeen's wet priesthood will never claim Muad'Dib's children.",
                        "next": "b3_a03_e04",
                    },
                    {
                        "text": "The ecological grief shakes Stilgar deeply, yet instead of riding into the erg he fortifies Tabr's inner tunnels like an ancient fortress, daring Alia's corrupt priests to come dig him out.",
                        "next": "b3_a07_e04",
                    },
                    {
                        "text": "Recognizing desert truth spoken through a nine-year-old voice strips away Stilgar's last hesitation—he opens the old Fedaykin inner sanctum where pre-born discipline and sandrider lore unite.",
                        "next": "b3_a10_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e21",
        "title": "The Baron's Choir of Ghosts",
        "prose": (
            '"Do not pity the Abomination when she screams; pity her when the screaming stops and she begins to laugh." —From the Private Confession of St. Alia, Burned Before Dawn. '
            "Deep inside the echoing labyrinth of Other Memory, Alia's true childhood voice shrinks behind heavy bronze doors while Baron Vladimir Harkonnen swaggers across her mind's throne room. "
            "Around him gathers a hungry parliament of bitter, forgotten ancestors fed on raw spice-trance, chanting for vengeance against Jessica's cold judgments, Stilgar's stubborn desert ways, and every Atreides heir still drawing breath."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_harkonnen",
        "ally": "char_alia",
        "options": [
            {
                "text": "Yield the outer palace rituals to the Baron's parliament while hiding Alia's last spark in silence.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Velvet darkness closes around Alia's weeping core as the Baron claims her face completely, strutting into Arrakeen's council chamber beside priest Javid to sign bloody purge decrees.",
                        "next": "b3_a07_e05",
                    },
                    {
                        "text": "Even buried beneath a mountain of mocking ancestors, one fierce splinter of Atreides memory leaks a warning outward—nudging Leto and Ghanima to flee Tabr before Alia's assassins arrive.",
                        "next": "b3_a03_e05",
                    },
                    {
                        "text": "Retreating into the deepest vault of memory reveals an ancient pre-born secret: even inside possession, a disciplined inner treaty can still be forged if another ego stands strong.",
                        "next": "b3_a10_e05",
                    },
                ],
            },
            {
                "text": "Summon Duke Leto the Elder and Chani inside Other Memory to wage war against the Baron's choir.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stern Atreides resolve and Fremen steel clash thunderously against Harkonnen malice inside Alia's mind, opening a fierce internal battleground that tests every law of pre-born sovereignty.",
                        "next": "b3_a10_e05",
                    },
                    {
                        "text": "The Baron laughs uproariously and drowns out the noble ghosts with ten thousand screaming petty tyrants, leaving Alia exhausted on her marble floor while Javid locks her bedroom doors.",
                        "next": "b3_a07_e05",
                    },
                    {
                        "text": "Briefly freed by the ancestral clash, Alia hurls a secret crysknife warning from her balcony—a desperate mercy urging the desert twins to trust no one wearing Arrakeen gold.",
                        "next": "b3_a03_e05",
                    },
                ],
            },
            {
                "text": "Cut off all melange intake cold and endure violent physical withdrawal to starve the inner voices.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Agonizing spice-withdrawal cramps lock Alia's muscles for two brutal nights, yet the searing pain thins the ancestral fog enough to glimpse the stark crucible awaiting all pre-born heirs.",
                        "next": "b3_a10_e05",
                    },
                    {
                        "text": "Terrified of dying without spice, Alia's own body betrays her resolve; trembling fingers claw open Javid's hidden melange chest, handing the Baron absolute dominion over her rattled nerves.",
                        "next": "b3_a07_e05",
                    },
                    {
                        "text": "During the hours Alia lies writhing behind bolted shutters, Arrakeen's garrisons stall leaderless—giving Leto and Ghanima their one clean window to step out into the open erg.",
                        "next": "b3_a03_e05",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Convene the ancient pharaoh Harum's austere discipline to bind every screaming ancestor under law.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "A bronze stillness older than the Imperium descends across the roaring chorus; Harum's stern geometry shows how a ruling coalition can chain even Baron Harkonnen inside the crucible of self.",
                        "next": "b3_a10_e05",
                    },
                    {
                        "text": "The Baron snarls like a cornered beast and slams Alia's weaker will away from the ancient treaty, leaving her bitter and murderous while the true harmony migrates to her nephew Leto.",
                        "next": "b3_a07_e05",
                    },
                    {
                        "text": "That fleeting flash of Harum's sovereign law echoes across the genetic bond to Sietch Tabr, arming young Leto with the very inner compact he will need in the desert ahead.",
                        "next": "b3_a03_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e22",
        "title": "The Preacher's Warning at the Gate",
        "prose": (
            "As twilight dust-devils whirl across the red flagstones outside Arrakeen's southern water-gate, the tattered blind Preacher steps abruptly out of an archway and seizes a passing Atreides runner by the stillsuit collar. "
            "His grip is dry desert iron, and his voice drops from public thunder to a broken father's whisper: two golden-striped killers prowl the sandstone wadi beyond Sietch Tabr, and no ordinary child can survive the morning without surrendering his human skin."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Rush the Preacher's exact wadi warning straight to Leto and Ghanima before sunrise hits Tabr.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The messenger reaches Tabr's moisture seals breathless before dawn; hearing the blind man's warning seals the twins' pact to step straight into Wensicia's ambush on their own unforgiving terms.",
                        "next": "b3_a03_e06",
                    },
                    {
                        "text": "Alia's gate wardens stop the runner twice on suspicion of heresy, delaying the dispatch until Stilgar must lock Tabr's caverns tightly against both Temple patrols and unseen desert beasts.",
                        "next": "b3_a07_e06",
                    },
                    {
                        "text": "Leto listens to the blind man's relayed words in aching silence, realizing his own father still dreads the metamorphosis ahead and wants to test whether another path remains open.",
                        "next": "b3_a10_e06",
                    },
                ],
            },
            {
                "text": "Dismiss the Preacher's riddles as fanatic theatrics and keep the twins behind Tabr's armored seals.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar bolts every outer rock valve and posts double crysknife watches across the caves, trading open desert freedom for a tense siege under Alia's tightening Temple shadow.",
                        "next": "b3_a07_e06",
                    },
                    {
                        "text": "Walls cannot imprison nine-year-old minds that remember ten thousand escapes; before first light Leto and Ghanima slip through a dry air-chimney anyway, determined to meet the tigers head-on.",
                        "next": "b3_a03_e06",
                    },
                    {
                        "text": "Rejecting the blind prophet's terror forces a harder inner reckoning: if prescience is a trap, only honed Mentat judgment and ancestral self-command can defeat the plots encircling Tabr.",
                        "next": "b3_a10_e06",
                    },
                ],
            },
            {
                "text": "Deliver the blind man's whispered message secretly to Lady Jessica so mother finally hears son's voice.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica goes pale as ash when the runner repeats a private Caladan endearment woven into the warning, hardening her resolve to master every surviving lever of power before Arrakis burns.",
                        "next": "b3_a10_e06",
                    },
                    {
                        "text": "Grief briefly breaks Jessica's Bene Gesserit mask in front of a Temple servant—leaking word to Alia's bedchamber that the Lady Mother now believes her dead son walks the desert.",
                        "next": "b3_a07_e06",
                    },
                    {
                        "text": "Certain now that the danger in the dunes is real, Jessica dispatches Gurney's desert riders ahead toward the dry wadi, setting their collision course with Leto's disappearance into Jacurutu.",
                        "next": "b3_a03_e06",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the Preacher's warning line forward into the dry wadi to map both tigers and Jacurutu.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Oracle sight snaps razor-clear over sunlit sandstone: two Laza beasts leap, Ghanima feigns grief behind locked hypnosis, and Leto races south across forbidden sands toward the hidden water-stealers.",
                        "next": "b3_a03_e06",
                    },
                    {
                        "text": "A darker parallel vision flares beside the desert road, showing priest Javid crowning Alia's descent in blood while Stilgar shields a weeping Irulan deep inside Tabr's stone labyrinth.",
                        "next": "b3_a07_e06",
                    },
                    {
                        "text": "Seeing both futures intertwine teaches the bitter core of spice-trance wisdom—prescience locks the very walls it reveals unless pre-born will learns to break its own script.",
                        "next": "b3_a10_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e23",
        "title": "Irulan's Cipher to Wallach IX",
        "prose": (
            "In a quiet rock chamber of Sietch Tabr lit by a single spiced-oil wick, Princess Irulan holds half a coded Bene Gesserit parchment above the trembling flame. "
            "Her sister Wensicia's murderous tigers are already prowling Arrakis, Wallach IX demands cold clinical reports on the pre-born twins, and Alia's priests grow bolder every hour. "
            "Irulan gazes at the burnt edge of the vellum, torn between the Sisterhood that forged her, the ruined Corrino dynasty of her birth, and the two fiercely loved children sleeping one cavern away."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Let the entire Wallach IX cipher burn to ash and pledge Irulan's loyalty solely to Chani's twins.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Black flakes curl softly into the bronze basin as Irulan severs her last covert tether to Wallach IX, choosing fierce adoptive devotion over every grand breeding calculus in the Imperium.",
                        "next": "b3_a07_e07",
                    },
                    {
                        "text": "Destroying the dispatch leaves Irulan without Sisterhood leverage when Wensicia's ambush erupts outside Tabr's cliffs, forcing her to rely on Stilgar's blades and the twins' own terrifying daring.",
                        "next": "b3_a03_e07",
                    },
                    {
                        "text": "Freed from serving distant Reverend Mothers, Irulan turns her sharp historical eye toward training Ghanima's diplomatic poise—preparing the girl for the perilous court duels looming ahead.",
                        "next": "b3_a10_e07",
                    },
                ],
            },
            {
                "text": "Dispatch an urgent warning to Wallach IX naming Alia as Abomination while shielding Leto and Ghanima.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's measured prose draws a surgical line between Alia's possessed madness and the twins' disciplined self-mastery, mobilizing Sisterhood allies toward Jessica's Salusan gambit rather than execution.",
                        "next": "b3_a10_e07",
                    },
                    {
                        "text": "Alia's spaceport censors intercept half the coded courier pouch; though they cannot break the full cipher, priest Javid immediately marks Irulan for arrest alongside Stilgar's rebel faction.",
                        "next": "b3_a07_e07",
                    },
                    {
                        "text": "Sending word to the Sisterhood arrives too slowly to halt Corrino fangs already loose in the sand—before Wallach IX reads a line, the desert ordeal outside Tabr erupts.",
                        "next": "b3_a03_e07",
                    },
                ],
            },
            {
                "text": "Carry the unburned parchment straight to Stilgar so no secret stands between Tabr's two guardians.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar reads Irulan's candid confession by lamplight and clasps her forearm in rare Fremen trust, uniting imperial courtier and desert Naib to shelter Ghanima beneath Tabr's secret stones.",
                        "next": "b3_a07_e07",
                    },
                    {
                        "text": "Learning that Wallach IX already weighs killing Muad'Dib's children hardens Stilgar's suspicion of Jessica, deepening the fracture between old desert loyalty and Bene Gesserit strategy.",
                        "next": "b3_a03_e07",
                    },
                    {
                        "text": "Sharing the hidden Sisterhood dossier forces both guardians to study the arcane rules of Voice and Other Memory, preparing Tabr for the mind-war Alia's priests will unleash.",
                        "next": "b3_a10_e07",
                    },
                ],
            },
            {
                "text": "[VOICE] Bind the courier priest with calm vocal certainty so Irulan's counter-warning reaches Farad'n unbroken.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Pitch-perfect cadence locks the hesitant messenger into unshakable compliance, carrying Irulan's indictment straight past Alia's censors into Prince Farad'n's hands before Wensicia can cover her tracks.",
                        "next": "b3_a10_e07",
                    },
                    {
                        "text": "The compelled courier slips clear of Arrakeen's orbital checkpoints, yet his glazed stare triggers alarm in Javid's customs office—accelerating the Temple's hunt for traitors inside Tabr.",
                        "next": "b3_a07_e07",
                    },
                    {
                        "text": "Irulan watches the messenger ride out beneath the double moons, praying her quiet Voice bought the twins a future ally even as Wensicia's tigers prowl the ridge below.",
                        "next": "b3_a03_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b3_a02_e24",
        "title": "Eve of the Desert Crossing",
        "prose": (
            '"Every dynasty reaches a night when the air smells both of rain and of burning sand, and only the child who walks out alone decides which world survives sunrise." —Leto II, from the Stolen Journals of Dar-es-Balat. '
            "On the high sandstone parapet above Sietch Tabr, damp breeze carries cedar resin from Alia's northern canals mixed with the faint cinnamon musk of distant dying worms. "
            "Red Temple lamps glare across Arrakeen's shield wall, golden predators crouch unseen in the southern wadi, and the Regency's long twilight cracks open into morning."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Seal the twins' desert pact and step out toward the Laza tigers and forbidden Jacurutu at dawn.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Leto and Ghanima clasp bare palms beneath the sinking moons, binding their dangerous hypnosis gambit before descending into the open erg where fangs, spice-abyss, and sandtrout await.",
                        "next": "b3_a03_e08",
                    },
                    {
                        "text": "Jessica watches two small silhouettes vanish into the grey rocks with a chilling certainty that her grandchildren's desert crossing will shatter Alia's Keep and ignite Javid's darkest reprisals.",
                        "next": "b3_a07_e08",
                    },
                    {
                        "text": "Walking voluntarily into Wensicia's trap strips away every protective illusion—forcing young Leto to prove whether ancestral unity can outlast raw terror and lethal melange overdose.",
                        "next": "b3_a10_e08",
                    },
                ],
            },
            {
                "text": "Turn back toward Arrakeen's red lamps to confront Alia's corrupt Temple and protect Stilgar's caves.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Choosing the political battlefield rallies loyal Naibs and sharpens Duncan's covert vigilance inside the Keep, setting the stage for the bitter struggle over Alia's hijacked throne.",
                        "next": "b3_a07_e08",
                    },
                    {
                        "text": "Yet leaving the southern wadi unchallenged merely buys a single restless night—by midmorning Wensicia's beasts close around Tabr's ledges, pulling every defender back toward the dry dunes.",
                        "next": "b3_a03_e08",
                    },
                    {
                        "text": "Facing Alia's poisoned court directly demands sharper weapons than crysknives; Duncan and Jessica turn inward to master Voice, Mentat counter-games, and pre-born mental wards.",
                        "next": "b3_a10_e08",
                    },
                ],
            },
            {
                "text": "Entrust Jessica's off-world flight to Duncan while preparing the deep inner trials of the pre-born.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan slips away toward the spaceport shadow-berths with Jessica under cloak, freeing the surviving Atreides heirs to enter the severe crucible of memory, Voice, and desert metamorphosis.",
                        "next": "b3_a10_e08",
                    },
                    {
                        "text": "Alia's fury over her mother's flight breaks every remaining restraint inside Arrakeen's Keep, unleashing priest Javid's purges across the city while Stilgar draws Tabr's rock seals tight.",
                        "next": "b3_a07_e08",
                    },
                    {
                        "text": "With Jessica bound for Salusa Secundus and Gurney already riding south, only the desert itself stands between nine-year-old Leto and the terrible transformation waiting beyond Fondak.",
                        "next": "b3_a03_e08",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Invoke the silent treaty of ten thousand Atreides and Fremen lives to hold the Baron at bay.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Ancestral harmonies settle like desert starlight behind young eyes, anchoring ego sovereignty firmly enough to step straight into the high crucible where Abomination, Voice, and Mentat steel collide.",
                        "next": "b3_a10_e08",
                    },
                    {
                        "text": "The resonant shield holds across Sietch Tabr's ridge, giving Leto clear inner stillness as he adjusts his stillsuit straps and steps out onto the hunter-haunted path toward Jacurutu.",
                        "next": "b3_a03_e08",
                    },
                    {
                        "text": "Across the basin in Arrakeen's dark Keep, Alia wakes gasping from a sudden chill—the Baron snarling inside her veins that his grandnephew has already locked the door she left open.",
                        "next": "b3_a07_e08",
                    },
                ],
            },
        ],
    },
]

